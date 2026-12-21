# Product specification — Jarvis Quant Intelligence v1.0.0

## Product boundary
Standalone Agensi-distributed, XAUUSD-first analysis skill. Separate from the private Jarvis Android app and MT5 bridge. No broker execution, hosted service, private endpoint, credential, or external signup dependency.

## User value
Convert verified market data into a reproducible report with multi-timeframe structure, EMA 9/21/50, Wilder RSI 14, Wilder ATR 14, regime classification, conditional scenarios and risk caveats.

## Operating model
On-demand analysis only. Default H1 + M15. Optional M5/H4 only when requested and supported. No background 5-second scanning or monitoring.

## Data contract
Required candle fields: timestamp/open/high/low/close. Optional volume/provider symbol/source timestamp. Accept only verified Gold Spot / XAU vs USD; provider alias such as XAU/USD must be disclosed. Never substitute ETF/futures/miners/synthetic symbols.

## Analytical rules
- EMA alpha=2/(n+1), first-close seed unless provider convention is documented.
- RSI14 and ATR14 use Wilder smoothing.
- Structure uses confirmed 2-left/2-right pivots; breaks require candle close.
- Setup checklist has five transparent factors and is not a probability.
- Risk sizing requires verified broker contract specs; never assume lot size/tick value/leverage.

## Agensi integration
Attach actual working Agensi tools for symbol lookup, OHLCV candles and quote. Public Twelve Data tool catalogue labels are candidate capabilities, not evidence of XAUUSD support. Record actual tool IDs/schemas, symbol mapping, intervals, timestamps, delay and current tool costs after authenticated testing.

## Release gates
No fabricated values; no execution; no private infrastructure dependency; calculations validated; stale/ambiguous data stops setup assessment; both sides and invalidations shown; limitations disclosed; ZIP only contains reviewed text/code.
