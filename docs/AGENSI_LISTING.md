# Agensi Listing — Jarvis XAUUSD Quant Scanner

## Name
Jarvis XAUUSD Quant Scanner

## Summary
On-demand XAUUSD scanner: validates Gold Spot/USD candles, calculates EMA/RSI/ATR, reads H1/M15 structure and returns conditional long/short plans—or a clear no-trade decision.

## Description
Jarvis XAUUSD Quant Scanner turns Agensi Twelve Data market data into a disciplined gold-trading brief. Its XAU/USD symbol, M15/H1 candles and 1,000-candle M15 request have been tested by the creator through a connected Agensi account.

It validates OHLC values and timestamps, converts timezone-naive candle-open timestamps using UTC where supported (or a confirmed IANA source timezone), excludes incomplete candles, calculates EMA 9/21/50, Wilder RSI14 and ATR14, evaluates structure and volatility, then returns conditional long/short scenarios or explains why no trade qualifies.

## Features
- On-demand Gold Spot/USD retrieval using Agensi tools.
- M15/H1 market structure and trend context.
- EMA 9/21/50, Wilder RSI14 and ATR14.
- Conditional triggers, invalidation, targets and modelled risk/reward.
- Candle integrity and freshness gates with explicit no-trade states.

## Limitations
Tested quote data did not provide bid/ask or volume; its last_quote_at did not reliably update with price. Do not use this feed alone for spread-aware scalping or claim tick-level freshness. Signals are conditional analysis, not orders. No MT4/MT5 connection, execution, background monitoring or profit guarantee. Agensi tool usage may be billed according to the host's current pricing.

## Required Agensi tools
- Twelve Data symbol search.
- Twelve Data OHLCV time series.
- Twelve Data quote.

Confirm the actual runtime schema and XAU/USD availability before each release; provider capabilities can change.
