# Changelog

## 2.2.0
- Integrated the user's Agensi-connected Twelve Data test results and exact tool parameter contract.
- Documented confirmed Gold Spot/USD identity, M15/H1 intervals and 1,000-candle request.
- Standardized UTC retrieval where the tool accepts the timezone query parameter; documented Australia/Sydney fallback using IANA timezone conversion.
- Documented candle timestamps as opening times and excluded forming candles.
- Removed automatic approximate weekend/session filtering because provider calendar and holiday behavior are not independently verified.
- Documented that quote timestamp did not reliably update with quote price; no tick freshness claim, bid/ask, spread or volume claims.

## 2.1.0
- Added timezone-aware candle normalization and incomplete-bar exclusion helper.
- Documented absence of bid/ask, spread and volume in tested responses.

## 2.0.0
- Repositioned as an Agensi-native, on-demand XAUUSD quant scanner.
- Added conditional long/short plan workflow and data-quality gates.
- Removed broker execution, MT4/MT5 bridge, customer tokens and external service dependencies.
