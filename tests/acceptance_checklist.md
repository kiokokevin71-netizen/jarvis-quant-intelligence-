# Release Acceptance Checklist — v1.0.0

## Package and security
- [ ] Valid SKILL.md YAML frontmatter (name, description).
- [ ] ZIP contains only reviewed skill text/code; no nested ZIP, executable, .git, caches, credentials or hidden OS files.
- [ ] Each script is standalone and under Agensi's recommended 20 KB guideline.
- [ ] No remote code download, clone-and-run, private service or external paid signup dependency.
- [ ] No MT5, broker, wallet, order execution or account-funding actions.

## Quantitative engine
- [ ] EMA uses alpha=2/(n+1) and documented seed.
- [ ] RSI and ATR use Wilder smoothing and edge-case handling.
- [ ] Synthetic indicator tests pass.
- [ ] Candle validator rejects malformed/non-finite/non-positive/inconsistent OHLC.
- [ ] Pivots use 2-left/2-right and no look-ahead.
- [ ] Breaks require a completed candle close beyond confirmed swing.

## Live data
- [ ] Actual Agensi symbol search tool selected.
- [ ] Exact XAUUSD / Gold Spot USD identity confirmed; provider symbol recorded.
- [ ] Actual OHLCV tool selected and schema recorded.
- [ ] M15 and H1 supported or unsupported intervals disclosed.
- [ ] Quote is timestamped and matches the candle series.
- [ ] Freshness, timezone, delay and tool costs recorded from actual responses.
- [ ] No guessed tool IDs, schemas, prices or support claims.

## Output
- [ ] H1/M15 context, indicators, regime, scenarios and data status shown.
- [ ] Bullish and bearish evidence, trigger and invalidation shown.
- [ ] Five-factor checklist is not described as a probability.
- [ ] Position sizing refuses to guess contract specifications.
- [ ] Report matches templates/market-report.md.

## Marketplace
- [ ] Only working Agensi tools attached (maximum 10).
- [ ] Listing summary <=300 characters and at least 3 plain-language features.
- [ ] Known limitations accurately disclosed.
- [ ] Automated scan and human review passed.
