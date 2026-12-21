# Changelog

## 2.1.0
- Integrated observed Agensi Twelve Data XAU/USD validation findings.
- Added timezone-aware candle normalization and incomplete-bar exclusion helper.
- Added optional, explicitly configurable approximate New York gold-session filter; default remains disabled pending provider-calendar verification.
- Added safeguards against treating flat candles as automatically invalid.
- Documented absence of bid/ask, spread and volume in the tested quote/candle responses.
- Clarified broker quote revalidation before any independent execution.

## 2.0.0
- Repositioned as an Agensi-native, on-demand XAUUSD quant scanner.
- Added conditional long/short plan workflow, data freshness gates, setup qualification and decision states.
- Clarified Agensi tool selection for symbol search, OHLCV and quotes.
- Removed broker execution, MT4/MT5 bridge, customer tokens and external service dependencies from this marketplace package.

## 1.0.0
- Built XAUUSD-first quantitative market analysis framework.
- Added multi-timeframe structure, confirmed swing logic, transparent setup scoring, data validation and freshness gates.
- Added standalone EMA/RSI/ATR calculator, data contract, market framework, report template, listing copy and synthetic test vectors.
