#!/usr/bin/env python3
"""Standalone EMA / Wilder RSI / Wilder ATR calculator. Standard library only.
Reads {"candles":[{"timestamp":"ISO-8601","open":1,"high":2,"low":0.5,"close":1.5}]}
from stdin and writes JSON to stdout. Does not retrieve market data.
"""
import json, math, sys

def number(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None

def validate(rows):
    if not isinstance(rows, list) or len(rows) < 2:
        raise ValueError("at least two candles required")
    out, previous = [], None
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError("candle %d must be an object" % i)
        stamp = row.get("timestamp")
        if not isinstance(stamp, str) or not stamp.strip() or (previous and stamp <= previous):
            raise ValueError("timestamps must be non-empty, unique and ascending ISO strings")
        previous = stamp
        v = {k: number(row.get(k)) for k in ("open","high","low","close")}
        if any(x is None for x in v.values()) or min(v.values()) <= 0:
            raise ValueError("candle %d has missing/non-finite/non-positive OHLC" % i)
        if v["high"] < max(v["open"],v["close"]) or v["low"] > min(v["open"],v["close"]) or v["high"] < v["low"]:
            raise ValueError("candle %d violates OHLC bounds" % i)
        out.append(dict(timestamp=stamp, **v))
    return out

def ema(values, period):
    if period < 1 or len(values) < period: return None
    a, result = 2.0/(period+1.0), values[0]
    for x in values[1:]: result = a*x + (1-a)*result
    return result

def rsi(closes, period=14):
    if period < 1 or len(closes) <= period: return None
    changes = [closes[i]-closes[i-1] for i in range(1,len(closes))]
    gains, losses = [max(x,0) for x in changes], [max(-x,0) for x in changes]
    ag, al = sum(gains[:period])/period, sum(losses[:period])/period
    for g,l in zip(gains[period:],losses[period:]):
        ag, al = (ag*(period-1)+g)/period, (al*(period-1)+l)/period
    if al == 0: return 50.0 if ag == 0 else 100.0
    return 100.0 - 100.0/(1.0+ag/al)

def atr(rows, period=14):
    if period < 1 or len(rows) <= period: return None
    tr=[]
    for i in range(1,len(rows)):
        c,p=rows[i],rows[i-1]["close"]
        tr.append(max(c["high"]-c["low"],abs(c["high"]-p),abs(c["low"]-p)))
    value=sum(tr[:period])/period
    for x in tr[period:]: value=(value*(period-1)+x)/period
    return value

def main():
    try:
        data=json.load(sys.stdin); rows=validate(data.get("candles"))
        closes=[x["close"] for x in rows]
        periods=data.get("periods",{})
        ep=periods.get("ema",[9,21,50])
        em={str(int(p)):ema(closes,int(p)) for p in ep}
        result={"status":"ok","candle_count":len(rows),"latest_timestamp":rows[-1]["timestamp"],
          "latest_close":closes[-1],"ema":em,"rsi":rsi(closes,int(periods.get("rsi",14))),
          "atr":atr(rows,int(periods.get("atr",14)))}
        if all(em.get(k) is not None for k in ("9","21","50")):
            result["ema_alignment"]="bullish" if em["9"]>em["21"]>em["50"] else "bearish" if em["9"]<em["21"]<em["50"] else "mixed"
        else: result["ema_alignment"]="insufficient_history"
        print(json.dumps(result,allow_nan=False))
    except Exception as e:
        print(json.dumps({"status":"error","error":str(e)})); sys.exit(1)

if __name__=="__main__": main()
