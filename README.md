# Jarvis XAUUSD Quant Scanner

Version 2.0.0 | Agensi marketplace skill | On-demand XAUUSD signal analysis

Jarvis XAUUSD Quant Scanner performs an on-demand Gold Spot/USD scan using market-data tools attached to the Agensi listing. It resolves the instrument, retrieves H1/M15 candles and a quote, validates source and timestamps, calculates indicators, classifies structure and returns conditional long/short trade plans—or a disciplined no-trade result.

## Buyer outcome
- Data-backed XAUUSD scan when compatible Agensi tools are attached.
- H1 directional context and M15 setup analysis.
- EMA 9/21/50, Wilder RSI 14 and ATR 14.
- Confirmed swing structure, close-based breaks and volatility regime.
- Conditional long/short scenarios with trigger, invalidation, targets and modelled R:R.
- Explicit data freshness, source, timestamps and tool-cost disclosure.

## Tool configuration
Attach actual Agensi tools for:
1. Twelve Data symbol search.
2. Twelve Data OHLCV time series.
3. Twelve Data quote or current price.

These public tool labels are discovery guidance, not proof that XAUUSD is supported. Runtime schemas and actual responses govern. Verify Gold Spot/USD identity and M15/H1 interval support. Never silently substitute futures, ETFs, miners or unrelated CFDs.

## Boundaries
This is not an MT4/MT5 connector or broker bridge. It does not place, modify, cancel or close orders, run continuously, send background push notifications, require external API keys, or depend on a private server. Agensi tool charges are separate from the skill price.

## Package
SKILL.md; scripts/indicators.py; references/; templates/; tests/; docs/AGENSI_LISTING.md.
A live scan is only as good as the actual provider response. Verify symbol, timestamps, interval, candle count and quote freshness on every run. A valid NO TRADE is preferable to a fabricated signal.
