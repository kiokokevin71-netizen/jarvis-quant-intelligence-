# Jarvis XAUUSD Quant Scanner v2.2.0

## Purpose
Standalone Agensi marketplace skill performing on-demand Gold Spot/USD scans from Agensi-attached Twelve Data tools and returning conditional trade plans.

## Verified integration evidence
User's Agensi-connected Claude tests report:
- Symbol search confirms XAU/USD, Gold Spot / US Dollar.
- Time series supports 15min and 1h; 1,000 M15 bars returned at $0 in a test, with remaining rows retrieved through read_result paging.
- Tool arguments: symbol.search requires symbol; time-series requires symbol and interval, optionally outputsize (max 5000), start_date and end_date; quote requires symbol and optionally interval. Arguments are under request.queryParams.
- Candle timestamps are naive YYYY-MM-DD HH:MM:SS strings representing candle opening time; OHLC values are strings.
- timezone=UTC worked in a test, but it is absent from the published Agensi schema. Prefer it if accepted; otherwise explicitly localize with confirmed Australia/Sydney IANA timezone.
- Quote response lacks bid/ask and last_quote_at was unchanged while quote price changed. It cannot establish tick freshness.
These are user-run integration observations, not a guarantee that provider behavior will never change.

## Processing
Request 1,000 bars for M15 and H1 where possible. Preserve raw data. Convert timestamps to UTC using explicit offsets or confirmed IANA timezone. Exclude forming candles based on open timestamp + interval. Validate OHLC, sort, deduplicate and report all exclusions. Never discard low-range bars or weekend bars without a documented and independently verified session/holiday calendar.

## Analysis
EMA 9/21/50, Wilder RSI14, ATR14; H1 context and M15 setups; confirmed pivots and close-based breaks; conditional long/short scenarios with trigger, invalidation, targets and modelled R:R.

## Limitations
No bid/ask, spread or volume in tested responses. Do not claim spread-adjusted R:R, liquidity/volume confirmation or reliable tick freshness. Any independent execution must revalidate the setup on the buyer's own broker feed. This skill does not execute trades or connect to MT4/MT5.
