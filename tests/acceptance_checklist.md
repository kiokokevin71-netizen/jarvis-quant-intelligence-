# Acceptance Checklist v2.4.0

## Agensi integration
- [x] Creator's Agensi MCP connected.
- [x] XAU/USD resolved as Gold Spot / US Dollar.
- [x] M15 and H1 time series returned.
- [x] One 1,000-row M15 request quoted $0.00 in a creator test.
- [x] Result paging was needed beyond initial preview.
- [x] Timestamps observed as timezone-naive candle OPEN times.
- [x] UTC parameter worked in one test but was absent from published schema.
- [x] Tested quote lacked bid/ask, spread and volume; quote timestamp fields did not establish tick freshness.
- [ ] Capture raw fixtures and exact schemas for both timeframes.
- [ ] Recheck live schema, pricing, paging and timezone behavior.
- [ ] Independently verify provider XAU/USD session calendar.

## Data sufficiency
- [x] 60-candle calculation minimum documented.
- [x] 200-candle standard target documented.
- [x] 1,000 clean completed candles EACH timeframe required for extended validation.
- [x] Latest creator sample recorded honestly: 190 M15 / 201 H1; busy prevented further retrieval.
- [ ] Obtain >=1,000 clean completed M15 candles.
- [ ] Obtain >=1,000 clean completed H1 candles.
- [ ] Preserve raw data and document every exclusion.
- [ ] Verify coverage, timestamps and interval continuity.

## Candle integrity
- [x] Explicit IANA timezone required for naive timestamps.
- [x] Unfinished bars excluded by open timestamp + interval.
- [x] OHLC finite/positive and bounds validated.
- [x] Duplicate timestamps counted.
- [x] No flat-bar deletion.
- [x] Full-interval overlap with assumed closures tested, including DST weekends.
- [x] 2-hour and 4-hour partial-overlap bars retained and flagged by default.
- [x] 4-hour bars wholly inside the assumed weekend excluded and counted separately.
- [x] Five-factor setup checklist included in the packaged SKILL.md and report template.
- [ ] Verify session hours and holidays against a documented XAU/USD calendar.
- [ ] Test DST conversion on captured fixture.
- [ ] Test malformed-row accounting and all rejection counts.

## Indicator engine
- [x] SMA-seeded EMA implementation added.
- [x] Wilder RSI14 implementation added.
- [x] Wilder ATR14 implementation added.
- [x] Strict 2-left/2-right confirmed pivots added.
- [x] ATR empirical percentile rank added.
- [ ] Compare against independent trusted implementation on fixed real data.
- [ ] Validate both timeframes using >=1,000-candle fixtures.
- [ ] Test edge cases and warm-up behavior.

## Signal qualification
- [x] Long and short evaluated independently.
- [x] Closed market is historical context only, not live entry.
- [x] Missing spread cannot be called spread-adjusted R:R.
- [x] No lot sizing without broker contract metadata.
- [ ] Replay labelled setups and no-trade cases.
- [ ] Verify stale/unknown data cannot qualify a setup.

## Marketplace release
- [ ] ZIP root contains SKILL.md and all referenced files.
- [ ] No external server, bridge, customer token or API key.
- [ ] Run current Agensi automated security scan.
- [ ] Review listing metadata, tools, permissions and demo.
- [ ] Submit only after creator approval.
