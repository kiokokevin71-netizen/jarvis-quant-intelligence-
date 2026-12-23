# Jarvis Quant Intelligence

**Version 2.4.0 | Agensi-native XAUUSD research and signal-qualification skill**

Jarvis Quant Intelligence performs an on-demand analysis of **Gold Spot / US Dollar (XAU/USD)** using market-data tools attached to the Agensi skill. It verifies the instrument, retrieves H1 and M15 history, validates candles and timestamps, calculates EMA 9/21/50, Wilder RSI 14 and Wilder ATR 14, evaluates confirmed market structure and volatility, then returns a conditional long/short scenario or a disciplined NO TRADE decision.

## Buyer outcome
- XAU/USD identity checks; no silent substitution with futures, ETFs, miners or unrelated CFDs.
- H1 directional context and M15 setup analysis.
- Candle integrity, completion, timezone, freshness and data-coverage reporting.
- EMA 9/21/50, Wilder RSI 14 and Wilder ATR 14 with documented seeding.
- Confirmed 2-left/2-right swing pivots and close-based structure breaks.
- Long and short scenarios assessed independently.
- Five-factor setup checklist per direction, defined in SKILL.md (not a probability).
- Explicit trigger, invalidation, structure targets, modelled R:R and cancellation conditions where evidence supports them.
- NO TRADE states for closed markets, stale feeds, insufficient history, conflicting structure or unqualified setups.
- Tool-cost transparency; no hidden calls or buyer API keys.

## Honest data coverage
- **Basic calculation:** at least 60 completed valid candles per timeframe.
- **Standard scan:** target at least 200 completed valid candles per timeframe.
- **Extended validation:** at least 1,000 completed valid candles per timeframe after cleaning and documented session exclusions.

The latest creator validation attempt had only 190 M15 and 201 H1 candles because subsequent requests returned busy. This is not a completed 1,000-candle validation. The skill must report actual counts and never claim extended validation passed until both timeframes independently meet 1,000 clean completed bars.

## Agensi tools
Attach compatible Agensi tools for Twelve Data symbol search, OHLC time series and quote. Live tool names, schemas, prices and returned data govern. Creator tests resolved Gold Spot/USD and retrieved M15/H1 history. Tested quote output did not provide bid/ask or volume, and last_quote_at did not reliably advance with price. Do not claim spread, liquidity, volume or tick freshness from those fields.

## Boundaries
Analysis only. No broker account connection, order execution, external API, private server, customer token, MT4/MT5 bridge, continuous polling, background alerts or profit guarantee. Independent execution requires fresh validation on the buyer's broker feed.

## Package contents
SKILL.md; scripts/clean_candles.py; scripts/indicators.py; docs/; templates/; tests/.
A valid NO TRADE is preferable to a fabricated signal.
