# Acceptance Checklist v2.0.0

## Package
- [ ] ZIP contains root SKILL.md with valid frontmatter.
- [ ] All required references/templates/scripts are inside ZIP.
- [ ] No private bridge, server, external endpoint, credentials, API key, customer token or broker login.
- [ ] No code download, remote execution, obfuscation or hidden network calls.
- [ ] Listing claims match tested behavior.

## Agensi tools
- [ ] Attach actual symbol-search tool.
- [ ] Attach actual OHLCV tool.
- [ ] Attach actual quote tool.
- [ ] Search XAUUSD and XAU/USD.
- [ ] Confirm exact Gold Spot/USD identity.
- [ ] Confirm H1 and M15 support.
- [ ] Retrieve candles and timestamped quote; record schemas and tool costs.
- [ ] Do not claim support until actual responses validate.

## Data and calculations
- [ ] Reject malformed/non-finite/non-positive/inconsistent OHLC.
- [ ] Enforce ascending unique timestamps.
- [ ] Classify freshness and closed-market state.
- [ ] EMA 9/21/50 match test vectors.
- [ ] Wilder RSI14 and ATR14 match test vectors.
- [ ] Pivots use two left and two right completed candles.
- [ ] Structure breaks require completed candle close.

## Signal quality
- [ ] H1 bias and M15 setup shown.
- [ ] Long and short assessed independently.
- [ ] Trigger, invalidation, stop and target references explicit.
- [ ] R:R and spread/cost limitations disclosed.
- [ ] No lot sizing without verified broker specs.
- [ ] Stale/ambiguous data produces no-trade state.
- [ ] Checklist score never described as probability or win rate.

## Marketplace
- [ ] Summary <=300 characters.
- [ ] At least three plain-language features.
- [ ] No external service requirement.
- [ ] Security scan and human review passed.
