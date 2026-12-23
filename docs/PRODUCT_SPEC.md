# Jarvis Quant Intelligence — Product Specification v2.4.0

## Definition
A self-contained Agensi marketplace skill for on-demand quantitative analysis of Gold Spot/USD (XAU/USD). It consumes only market-data tools attached through Agensi and returns a reproducible research report with explicit data-quality gates and one primary decision state.

## Scope
Resolve exact Gold Spot/USD identity; retrieve M15 and H1 OHLC history and optional quote; page through results; validate timestamps, OHLC, duplicates and forming bars; calculate EMA9/21/50, Wilder RSI14 and Wilder ATR14; identify confirmed 2-left/2-right pivots and close-based breaks; classify structure, EMA alignment and volatility separately; evaluate long and short independently; report actual tool usage and cost.

## Data sufficiency
- 60 completed valid bars per timeframe: calculation minimum.
- 200: standard scan target.
- 1,000 clean completed bars per timeframe: extended validation target.
- Extended validation is met only if BOTH M15 and H1 each have at least 1,000 valid completed candles after validation and documented calendar exclusions.
- Latest creator attempt did not meet target: 190 M15 and 201 H1; further calls returned busy. Do not describe this as completed extended validation.

## Creator-run integration observations
Agensi-connected Twelve Data tests resolved XAU/USD as Gold Spot / US Dollar and returned M15/H1 history. A 1,000-row M15 request was quoted $0.00 in one test; initial preview showed 20 rows and remaining rows were retrieved through Agensi read_result paging. Arguments used request.queryParams, but live schemas govern. Timestamps were timezone-naive YYYY-MM-DD HH:MM:SS candle OPEN times; OHLC values were strings. timezone=UTC worked in one test but was absent from published schema. Use explicit IANA timezone conversion if UTC cannot be requested. The tested quote response lacked bid/ask, spread and volume; last_quote_at did not update with price and quote timestamp represented a daily bar start. Neither proves tick freshness. Revalidate all behavior at runtime.

## Integrity
Preserve raw rows. Convert timestamps using explicit offsets or confirmed IANA timezone. Exclude a bar until open timestamp + interval <= current UTC. Validate finite positive OHLC, high/low bounds, chronological order and duplicates. Do not remove bars for being flat. Up to 60 minutes, exclude any bar whose full span overlaps the usual weekend or daily break (a disclosed assumption). Above 60 minutes and up to 4 hours, exclude bars wholly inside the assumed weekend; retain and flag partly overlapping bars unless exclusion is explicitly configured with a stated provider basis. Exclude any intraday bar overlapping a supplied, confirmed holiday interval. Daily and longer bars are not calendar-filtered. Report all counts and exclusion reasons.

## Indicators and structure
EMA uses SMA(n) seed and alpha 2/(n+1). Wilder RSI14 seeds with arithmetic mean of first 14 gains/losses. Wilder ATR14 seeds with mean of first 14 true ranges, including prior-close gaps. All use completed bars. Confirmed pivots require two left and two right completed bars. Breaks require candle close beyond prior confirmed pivot.

## Qualification
H1 is context; M15 is setup. Evaluate long and short independently. Require objective trigger, invalidation, meaningful target and defensible reward/risk. Missing spread means R:R is BEFORE UNKNOWN TRANSACTION COSTS, not spread-adjusted. No lot sizing without verified broker contract metadata.

Each direction also reports a five-factor checklist score (higher-timeframe structure, setup-timeframe structure, EMA stack, RSI momentum, ATR/stop geometry), defined in SKILL.md. Unknown factors are disclosed. The score is not a probability and never overrides a qualification gate.

## Limitations
No tested bid/ask, spread or volume. Quote freshness was not established. Session hours are assumed, not verified; no holiday list. No broker execution, account access, bridge, private server, external API key, background polling or profit guarantee. Closed-market historical context is allowed; live-entry claims are not.

## Release gate
See tests/acceptance_checklist.md. Do not claim 1,000-candle validation until evidence shows >=1,000 clean completed bars in EACH timeframe.
