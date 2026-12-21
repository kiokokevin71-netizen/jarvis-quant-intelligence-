# Acceptance Checklist v2.2.0

## Agensi / Twelve Data evidence (user-run tests)
- [x] Agensi MCP connected in Claude.
- [x] XAU/USD identified as Gold Spot / US Dollar.
- [x] M15 and H1 OHLC time series returned.
- [x] 1,000 M15 candles requested in one call at $0; response paging via read_result required.
- [x] Candle timestamps observed as timezone-naive strings representing candle OPEN time.
- [x] timezone=UTC worked in test, although not listed in published Agensi tool schema.
- [x] Quote has no bid/ask; last_quote_at did not update while price changed.
- [ ] Capture raw tool response and exact request/response schema as a regression fixture.
- [ ] Verify timezone=UTC accepted by actual Agensi runtime for both M15 and H1.
- [ ] Verify timestamp semantics and quote fields after provider/tool updates.

## Candle normalization
- [x] Explicit IANA timezone required for naive timestamps.
- [x] Incomplete bars excluded using open timestamp + interval.
- [x] OHLC numeric/finite/positive and high/low bounds validated.
- [x] Duplicate timestamps detected and counted.
- [x] No automatic session/holiday filter; calendar not verified.
- [ ] Regression-test against captured 1,000-bar M15 and H1 samples.
- [ ] Reconcile weekend bars with a provider-confirmed session/holiday calendar before filtering.

## Signal quality
- [ ] EMA 9/21/50, Wilder RSI14 and ATR14 match independent fixtures.
- [ ] Both long and short scenarios assessed.
- [ ] Freshness logic does not rely on last_quote_at alone.
- [ ] No spread, volume or liquidity claims without those fields.
- [ ] Stale/ambiguous data returns no-trade.
- [ ] Broker quote revalidation required before any independent execution.

## Marketplace release
- [ ] ZIP includes all referenced files and root SKILL.md.
- [ ] No broker bridge, server, customer token, credentials or external API.
- [ ] Security scan and human review passed.
