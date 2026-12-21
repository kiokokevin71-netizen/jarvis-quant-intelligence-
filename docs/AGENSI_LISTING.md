# Agensi Listing — Jarvis Quant Intelligence

## Listing name
Jarvis Quant Intelligence

## Summary (under 300 characters)
XAUUSD-first quantitative market analysis. Validate gold data, read multi-timeframe structure, calculate EMA/RSI/ATR, compare bullish and bearish scenarios, and assess risk transparently—without executing trades.

## What it does
- Validates XAUUSD instrument identity, candle integrity and data freshness.
- Analyses H1 and M15 market structure with optional M5/H4 context.
- Calculates EMA 9/21/50, Wilder RSI 14 and ATR 14.
- Builds conditional bullish and bearish scenarios with triggers and invalidations.
- Calculates position risk only from verified broker contract specifications.
- Produces a structured market-intelligence report.

## Who it is for
- Gold traders who want a disciplined XAUUSD market brief.
- Technical analysts who want repeatable indicator definitions.
- Traders reviewing a proposed entry, stop and target.
- Quant learners who want transparent, evidence-based scenario analysis.

## Description
Jarvis Quant Intelligence helps turn market candles into a structured XAUUSD research report. It checks whether the data really represents Gold Spot / US Dollar, validates OHLC values and timestamps, then evaluates multi-timeframe structure.

It calculates EMA 9/21/50, Wilder RSI 14 and Wilder ATR 14, classifies trend/range/transition conditions, and compares conditional bullish and bearish scenarios. Every scenario includes evidence, contradictions, a trigger and an invalidation. Risk sizing is withheld when broker contract specifications are missing.

Unlike a generic prompt, the skill uses fixed calculation conventions, explicit data-quality gates, confirmed swing definitions and a consistent report format. It does not turn an indicator into an automatic buy/sell signal.

**Frameworks:** EMA, Wilder RSI, Wilder ATR, confirmed swing structure, multi-timeframe analysis, volatility regime and transparent risk arithmetic.

**Known limitations:** Live XAUUSD analysis requires a compatible market-data tool attached to the Agensi listing. Provider support, symbol mapping, intervals, latency and tool costs must be confirmed from the actual tool responses. The skill does not execute trades, monitor continuously, connect to MT5 or guarantee results.

## Example request
"Analyse XAUUSD on H1 and M15. Give me the current structure, EMA 9/21/50, RSI 14, ATR 14, and conditional bullish/bearish scenarios."

## Initial tool selection
After ZIP upload, inspect Agensi's detected/suggested tools. Select only working:
1. XAUUSD/forex/commodity symbol search or lookup.
2. Forex/commodity OHLCV time series supporting intraday intervals.
3. XAUUSD/forex latest quote.

Do not assume the public Twelve Data catalogue entries work for spot gold. Verify the actual tool entry and supported asset class/interval. Do not list unsupported or irrelevant tools. Agensi allows up to 10 tools; this product needs at most 3.

## Pricing recommendation
Start as a free beta or a low introductory one-time price until actual tool compatibility and output quality are verified. The earlier $19 suggestion is not validated by sales evidence. Do not price a product as live-data capable until the data integration passes.
