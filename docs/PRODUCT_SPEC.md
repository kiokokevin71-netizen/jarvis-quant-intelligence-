# Jarvis XAUUSD Quant Scanner v2.0.0

## Purpose
Standalone Agensi marketplace skill performing on-demand XAUUSD market scans using Agensi-attached market-data tools and returning conditional trade plans. Value comes from systematic workflow, data-quality gates, calculations and decision rules—not a hosted service.

## Buyer outcome
Gold Spot/USD scan with H1 context, M15 setup analysis, EMA 9/21/50, Wilder RSI14, ATR14, confirmed swing structure, regime classification, conditional long/short plans and reasoned no-trade state.

## Agensi integration
Configure up to three actual tools: Twelve Data symbol search, OHLCV time series and quote/current price. Runtime definitions and actual responses govern. Verify XAUUSD/XAU/USD explicitly and confirm H1/M15 support. Do not assume commodity support from generic tool descriptions.

## Run model
On demand only. H1/M15 default; M5/H4 optional. No background polling.

## Quantitative rules
- EMA 9/21/50, alpha=2/(n+1), first-close seed unless source convention documented.
- Wilder RSI14 and ATR14.
- Confirmed 2-left/2-right pivots; no look-ahead.
- Structure breaks require completed candle close.
- Objective trigger, invalidation, structural target and R:R disclosure.
- No lot sizing without verified broker contract specifications.

## Product boundary
No order execution, broker account access, customer token issuance, private API, bridge, hosted server, external signup or push notification. Data tools are read-only; the skill returns conditional signals and research plans.

## Release gates
Actual Agensi data calls return Gold Spot/USD; H1/M15 support verified; timestamps and OHLC validate; calculations pass test vectors; stale/ambiguous data blocks trade-ready states; long and short cases assessed without forced signals; tool costs disclosed where returned.
