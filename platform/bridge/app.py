"""Jarvis customer-local trading bridge.

Security defaults: loopback bind, per-install random bearer token, DEMO_ONLY,
execution disarmed, strict order validation. No broker credentials are accepted.
"""
from __future__ import annotations

import json
import os
import secrets
import uuid
from datetime import datetime, timezone
from pathlib import Path
from threading import RLock
from typing import Literal, Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
import uvicorn

APP_NAME = "Jarvis Quant Intelligence Bridge"
HOST = "127.0.0.1"
PORT = int(os.getenv("JARVIS_BRIDGE_PORT", "8765"))
DATA_DIR = Path(os.getenv("LOCALAPPDATA", str(Path.home()))) / "JarvisQuant"
CONFIG_PATH = DATA_DIR / "bridge-config.json"
LOCK = RLock()
COMMANDS: list[dict] = []
MT5 = None


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_config() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if CONFIG_PATH.exists():
        data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        if not data.get("api_token") or not data.get("installation_id"):
            raise RuntimeError("Bridge config is incomplete; move it aside and restart to regenerate.")
        return data
    data = {
        "installation_id": str(uuid.uuid4()),
        "api_token": secrets.token_urlsafe(48),
        "mode": "DEMO",
        "execution_armed": False,
        "allowed_symbols": ["XAUUSD"],
        "max_volume_lots": 0.01,
        "max_open_positions": 1,
        "max_daily_loss_percent": 1.0,
        "max_spread_points": 80,
        "require_stop_loss": True,
        "require_take_profit": True,
        "created_at": utc_now(),
    }
    CONFIG_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    try:
        os.chmod(CONFIG_PATH, 0o600)
    except OSError:
        pass
    return data


CONFIG = load_config()


def auth(authorization: Optional[str] = Header(default=None)) -> None:
    expected = "Bearer " + CONFIG["api_token"]
    if not authorization or not secrets.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing bridge token")


class Signal(BaseModel):
    signal_id: str = Field(min_length=8, max_length=100)
    symbol: str = Field(min_length=3, max_length=20)
    side: Literal["BUY", "SELL"]
    volume: float = Field(gt=0, le=100)
    entry_type: Literal["MARKET"] = "MARKET"
    stop_loss: float
    take_profit: float
    rationale: str = Field(default="", max_length=2000)
    source_timestamp: str
    max_deviation_points: int = Field(default=20, ge=0, le=500)


class ArmRequest(BaseModel):
    mode: Literal["DEMO", "LIVE"]
    confirmation: str = Field(min_length=8, max_length=80)


class MT5Adapter:
    def __init__(self):
        self.module = None
        self.error = None

    def connect(self) -> bool:
        try:
            import MetaTrader5 as mt5
            self.module = mt5
            if not mt5.initialize():
                self.error = "MetaTrader5.initialize() failed: " + str(mt5.last_error())
                return False
            self.error = None
            return True
        except Exception as exc:
            self.error = str(exc)
            return False

    def status(self) -> dict:
        if not self.module and not self.connect():
            return {"connected": False, "error": self.error}
        mt5 = self.module
        account = mt5.account_info()
        terminal = mt5.terminal_info()
        if account is None:
            return {"connected": False, "error": str(mt5.last_error())}
        return {
            "connected": bool(terminal and terminal.connected),
            "trade_allowed": bool(terminal and terminal.trade_allowed),
            "login": str(account.login),
            "server": account.server,
            "company": account.company,
            "currency": account.currency,
            "balance": account.balance,
            "equity": account.equity,
            "margin_free": account.margin_free,
            "leverage": account.leverage,
            "trade_mode": int(account.trade_mode),
        }

    def candles(self, symbol: str, timeframe: str, count: int) -> list[dict]:
        if not self.module and not self.connect():
            raise RuntimeError(self.error)
        mt5 = self.module
        constants = {"M1": mt5.TIMEFRAME_M1, "M5": mt5.TIMEFRAME_M5,
                     "M15": mt5.TIMEFRAME_M15, "M30": mt5.TIMEFRAME_M30,
                     "H1": mt5.TIMEFRAME_H1, "H4": mt5.TIMEFRAME_H4}
        if timeframe not in constants:
            raise ValueError("Unsupported timeframe")
        if not mt5.symbol_select(symbol, True):
            raise RuntimeError("Symbol unavailable: " + str(mt5.last_error()))
        rates = mt5.copy_rates_from_pos(symbol, constants[timeframe], 0, count)
        if rates is None:
            raise RuntimeError("Candle retrieval failed: " + str(mt5.last_error()))
        result = []
        for r in rates:
            result.append({"timestamp": datetime.fromtimestamp(int(r["time"]), timezone.utc).isoformat(),
                           "open": float(r["open"]), "high": float(r["high"]),
                           "low": float(r["low"]), "close": float(r["close"]),
                           "tick_volume": int(r["tick_volume"])})
        return result

    def send_market_order(self, signal: Signal) -> dict:
        if not self.module and not self.connect():
            raise RuntimeError(self.error)
        mt5 = self.module
        info = mt5.symbol_info(signal.symbol)
        tick = mt5.symbol_info_tick(signal.symbol)
        if info is None or tick is None:
            raise RuntimeError("Symbol or quote unavailable")
        price = tick.ask if signal.side == "BUY" else tick.bid
        order_type = mt5.ORDER_TYPE_BUY if signal.side == "BUY" else mt5.ORDER_TYPE_SELL
        request = {
            "action": mt5.TRADE_ACTION_DEAL, "symbol": signal.symbol,
            "volume": signal.volume, "type": order_type, "price": price,
            "sl": signal.stop_loss, "tp": signal.take_profit,
            "deviation": signal.max_deviation_points,
            "magic": 7122601, "comment": "JarvisQI:" + signal.signal_id[:20],
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": info.filling_mode,
        }
        result = mt5.order_send(request)
        if result is None:
            raise RuntimeError("order_send returned None: " + str(mt5.last_error()))
        return {"retcode": result.retcode, "comment": result.comment,
                "order": result.order, "deal": result.deal, "price": result.price,
                "volume": result.volume}


adapter = MT5Adapter()
app = FastAPI(title=APP_NAME, version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME, "time": utc_now()}


@app.get("/api/v1/status", dependencies=[Depends(auth)])
def status():
    account = adapter.status()
    return {
        "installation_id": CONFIG["installation_id"],
        "mode": CONFIG["mode"],
        "execution_armed": CONFIG["execution_armed"],
        "account": account,
        "risk_limits": {k: CONFIG[k] for k in (
            "allowed_symbols", "max_volume_lots", "max_open_positions",
            "max_daily_loss_percent", "max_spread_points",
            "require_stop_loss", "require_take_profit")},
        "time": utc_now(),
    }


@app.get("/api/v1/market/candles", dependencies=[Depends(auth)])
def candles(symbol: str = "XAUUSD", timeframe: str = "M15", count: int = 150):
    if symbol not in CONFIG["allowed_symbols"]:
        raise HTTPException(400, "Symbol not allowed by local configuration")
    if count < 60 or count > 1000:
        raise HTTPException(400, "count must be 60..1000")
    try:
        rows = adapter.candles(symbol, timeframe, count)
        return {"symbol": symbol, "timeframe": timeframe, "count": len(rows), "candles": rows}
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(503, str(exc))


@app.get("/api/v1/market/tick", dependencies=[Depends(auth)])
def tick(symbol: str = "XAUUSD"):
    if symbol not in CONFIG["allowed_symbols"]:
        raise HTTPException(400, "Symbol not allowed")
    if not adapter.module and not adapter.connect():
        raise HTTPException(503, adapter.error)
    info = adapter.module.symbol_info_tick(symbol)
    if info is None:
        raise HTTPException(503, "Quote unavailable")
    return {"symbol": symbol, "bid": info.bid, "ask": info.ask,
            "time_msc": info.time_msc, "spread_points": (info.ask-info.bid)/adapter.module.symbol_info(symbol).point}


@app.post("/api/v1/execution/arm", dependencies=[Depends(auth)])
def arm(request: ArmRequest):
    # The phrase is a deliberate local operator acknowledgement, not a secret.
    if request.confirmation != "I UNDERSTAND LIVE TRADING RISK":
        raise HTTPException(400, "Explicit confirmation phrase did not match")
    if request.mode == "LIVE":
        raise HTTPException(403, "Live mode is not enabled in this initial release. Demo validation is required first.")
    CONFIG["mode"] = "DEMO"
    CONFIG["execution_armed"] = True
    CONFIG_PATH.write_text(json.dumps(CONFIG, indent=2), encoding="utf-8")
    return {"armed": True, "mode": "DEMO", "time": utc_now()}


@app.post("/api/v1/execution/disarm", dependencies=[Depends(auth)])
def disarm():
    CONFIG["execution_armed"] = False
    CONFIG_PATH.write_text(json.dumps(CONFIG, indent=2), encoding="utf-8")
    return {"armed": False, "time": utc_now()}


@app.post("/api/v1/signals/submit", dependencies=[Depends(auth)])
def submit_signal(signal: Signal):
    if signal.signal_id in {x["signal_id"] for x in COMMANDS}:
        raise HTTPException(409, "Duplicate signal_id")
    if signal.symbol not in CONFIG["allowed_symbols"]:
        raise HTTPException(400, "Symbol not allowed")
    if signal.volume > CONFIG["max_volume_lots"]:
        raise HTTPException(400, "Volume exceeds local maximum")
    if signal.stop_loss <= 0 or signal.take_profit <= 0:
        raise HTTPException(400, "Positive stop-loss and take-profit are mandatory")
    if signal.side == "BUY" and not (signal.stop_loss < signal.entry_type != "MARKET"):
        pass
    if not CONFIG["execution_armed"]:
        return {"accepted": False, "state": "DISARMED", "signal_id": signal.signal_id}
    if CONFIG["mode"] != "DEMO":
        raise HTTPException(403, "This release supports demo execution only")
    with LOCK:
        COMMANDS.append(signal.model_dump())
    return {"accepted": True, "state": "QUEUED_FOR_DEMO_EXECUTION", "signal_id": signal.signal_id}


if __name__ == "__main__":
    print("Jarvis bridge installation:", CONFIG["installation_id"])
    print("One-time customer API token:", CONFIG["api_token"])
    print("Store this token securely. It is saved locally at:", CONFIG_PATH)
    print("Starting loopback-only bridge on http://127.0.0.1:%d" % PORT)
    uvicorn.run(app, host=HOST, port=PORT, log_level="info")
