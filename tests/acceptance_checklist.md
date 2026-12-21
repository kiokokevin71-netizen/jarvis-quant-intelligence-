# Release acceptance checklist

- [ ] `SKILL.md` has valid YAML frontmatter with `name` and `description`.
- [ ] Skill does not require private Jarvis endpoints.
- [ ] Skill does not contain tokens, credentials, or broker account details.
- [ ] Skill never invokes order execution.
- [ ] Agensi skill editor has the intended Twelve Data symbol-search, OHLCV time-series, and quote tools assigned (only actual live tool entries, maximum 10).\n- [ ] Authenticated Agensi agent resolves XAUUSD / XAU-USD to a verified spot-gold instrument.\n- [ ] The selected OHLCV tool successfully returns valid bars for at least M15 and H1, or unsupported intervals are clearly disclosed.\n- [ ] Quote tool returns a timestamped quote and its symbol matches the candle series.\n- [ ] Tool IDs, exact schemas, price, data delay, and symbol mapping are recorded from actual Agensi tool responses; none are guessed.\n- [ ] Tool discovery uses only tools exposed by the host agent.
- [ ] Live / delayed / historical data status is reported accurately.
- [ ] Missing candles and stale timestamps are handled explicitly.
- [ ] EMA / RSI / ATR periods and definitions are stated.
- [ ] No broker contract specification is assumed.
- [ ] Bullish and bearish scenarios include triggers and invalidations.
- [ ] No performance, win-rate, or profit guarantee is claimed.
- [ ] ZIP contains only the standalone skill package.
