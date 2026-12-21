# Acceptance Checklist v2.1.0

## Agensi connection and provider
- [x] Agensi connector successfully connected in user's Claude account (user-reported).
- [x] Twelve Data symbol search returned Gold Spot / USD (user-reported test).
- [x] Twelve Data returned XAU/USD M15 and H1 candles (user-reported test).
- [x] Quote tool returned quote fields, but no bid/ask (user-reported test).
- [ ] Capture exact tool schemas, raw response examples, and provider timestamp configuration.
- [ ] Confirm exact candle timestamp convention (opening vs closing time).
- [ ] Confirm source timezone is Australia/Sydney for this tool configuration.
- [ ] Confirm provider's gold market session calendar before enabling any session filter.
- [ ] Re-test quote freshness and source metadata; underlying venue/source was not disclosed.

## Data cleaning
- [x] Add timezone-aware timestamp normalization.
- [x] Require explicit timezone for naive timestamps.
- [x] Exclude unfinished candles based on interval and timestamp convention.
- [x] Validate positive finite OHLC and high/low bounds.
- [x] Track duplicate, forming and session-filtered bar counts.
- [ ] Test cleaner against captured raw Agensi responses.
- [ ] Determine whether weekend flat bars are provider filler using official session metadata; never delete flat bars solely because OHLC values repeat.
- [ ] Keep raw response for audit.

## Signal analysis
- [ ] EMA 9/21/50, Wilder RSI14 and ATR14 match independent test vectors.
- [ ] H1 bias and M15 setup shown.
- [ ] Long and short assessed independently.
- [ ] Trigger, invalidation, stop and target references explicit.
- [ ] Stale/ambiguous data produces no-trade state.
- [ ] No spread-adjusted R:R claim when bid/ask is unavailable.
- [ ] No volume/liquidity confirmation when volume is unavailable.
- [ ] Broker quote revalidation explicitly required before independent execution.

## Marketplace
- [ ] ZIP contains root SKILL.md and all referenced files.
- [ ] No private bridge, server, credentials, API key, customer token or broker login.
- [ ] Listing claims match actual tested behavior.
- [ ] Agensi security scan and human review passed.
