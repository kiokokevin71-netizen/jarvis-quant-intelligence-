# Release acceptance checklist

- [ ] `SKILL.md` has valid YAML frontmatter with `name` and `description`.
- [ ] Skill does not require private Jarvis endpoints.
- [ ] Skill does not contain tokens, credentials, or broker account details.
- [ ] Skill never invokes order execution.
- [ ] Tool discovery uses only tools exposed by the host agent.
- [ ] Live / delayed / historical data status is reported accurately.
- [ ] Missing candles and stale timestamps are handled explicitly.
- [ ] EMA / RSI / ATR periods and definitions are stated.
- [ ] No broker contract specification is assumed.
- [ ] Bullish and bearish scenarios include triggers and invalidations.
- [ ] No performance, win-rate, or profit guarantee is claimed.
- [ ] ZIP contains only the standalone skill package.
