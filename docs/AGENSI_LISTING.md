# Agensi Listing — Jarvis Quant Intelligence

## Name
Jarvis Quant Intelligence — XAUUSD

## Summary
Evidence-led Gold Spot/USD scanner. Validates H1/M15 candles, calculates EMA/RSI/ATR, reads confirmed structure and returns conditional scenarios—or explains why no trade qualifies.

## Description
Jarvis Quant Intelligence is an on-demand quantitative research skill for Gold Spot / US Dollar (XAU/USD). It turns market data available through Agensi into a transparent gold-market report rather than inventing a signal from a few indicators.

The skill verifies the exact instrument, retrieves H1 and M15 candles, follows result pagination, checks candle timestamps and OHLC integrity, excludes unfinished bars, and reports how much clean history is actually available. It calculates EMA 9/21/50, Wilder RSI 14 and Wilder ATR 14 using documented initialization. It evaluates confirmed swing structure, close-based breaks, volatility and long/short scenarios independently, each with a five-factor checklist score (a structured summary, not a probability or win rate).

Stale data, closed-market conditions, missing history, conflicting evidence or an invalid setup can produce an explicit NO TRADE result. It does not manufacture certainty.

## Features
- Gold Spot/USD identity verification.
- H1 context and M15 setup analysis.
- Transparent candle cleaning, freshness and history coverage.
- EMA 9/21/50, Wilder RSI 14 and Wilder ATR 14.
- Confirmed pivots, close-based breaks and volatility percentiles.
- Conditional triggers, invalidation, structure targets and modelled R:R.
- Cost-aware Agensi tool workflow and auditable report.

## Data coverage
60 clean completed candles per timeframe is the calculation minimum; 200 is the standard scan target; 1,000 clean completed candles in BOTH timeframes is the extended validation target. The creator's latest run had only 190 M15 and 201 H1 candles because additional requests returned busy. Extended validation is not yet passed.

## Limitations
Tested quote response did not provide bid/ask, spread or volume. Quote timestamp fields did not establish reliable tick freshness. The skill does not claim spread-adjusted R:R, volume confirmation, liquidity analysis or tick-level live pricing. Bars up to 60 minutes overlapping the weekend or daily break are removed using assumed usual gold hours, not a provider-verified calendar. 2-hour and 4-hour bars that only partly overlap are kept and flagged by default; those wholly inside the assumed weekend are removed. No holiday list is bundled. Bars are never removed just for being flat.

Analysis only. No MT4/MT5 connection, order execution, broker credentials, hosted bridge, continuous polling or profit guarantee. Independent execution must revalidate price and conditions on the buyer's broker feed.

## Tool requirements
Compatible Agensi tools for Twelve Data symbol search, OHLC time series and optional quote. Exact live tool names, schemas, prices and responses must be inspected at runtime. Agensi tool usage charges, if any, are separate from listing price.
