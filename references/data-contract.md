# Data Contract and Agensi Tool Integration

## Instrument identity
User-facing instrument: XAUUSD (Gold Spot / US Dollar).  
Provider symbol: use the exact returned symbol, potentially XAU/USD.  
Accept only an explicit Gold Spot / XAU vs USD mapping. Do not substitute futures, ETF, miners, or a synthetic instrument.

## Required candle fields
- timestamp (timezone or UTC offset must be known or explicitly unavailable)
- open
- high
- low
- close

Optional fields: volume, provider symbol, interval, source timestamp, retrieval timestamp.

## Required quote fields when quote is available
- quote price or bid/ask
- timestamp
- provider symbol
- source/provider identity when returned

Never invent missing bid/ask, volume, timezone, or timestamps.

## Tool discovery
Inspect the current agent's Agensi tool list and schemas. Preferred capabilities:
- instrument/symbol lookup;
- OHLCV time-series;
- latest quote/tick.

Use exact runtime tool identifiers and exact parameter names. Public catalogue descriptions are not executable schemas. Do not put guessed IDs or guessed parameters into the skill.

## Validation
For each candle:
- numeric finite O/H/L/C;
- positive prices;
- high >= open and close;
- low <= open and close;
- high >= low.

Across candles:
- timestamp parseable, ascending and unique;
- expected interval consistent, except documented market closure;
- enough observations for the indicator requested.

Cross-check:
- quote and candle provider symbols match or have an explicitly documented mapping;
- quote time and candle time are coherent;
- newest completed candle is not stale during an open session.

## Failure handling
If symbol mapping is ambiguous, stop.
If a timeframe is unsupported, state it and continue only with explicitly available timeframes.
If candle validation fails, reject the affected series.
If the source is delayed, label delayed.
If timestamp/freshness cannot be determined, do not call the data live.
If no suitable tools are exposed, ask for a user-provided CSV/table/screenshot and label the analysis user-supplied.

## Agensi cost and permissions
Agensi tool usage is separate from the skill sale price. Show the current quoted tool cost before a paid call when the interface requires it. Do not hardcode costs. Use only the tools actually attached to the listing; the platform permits up to 10.
