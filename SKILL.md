---
name: jarvis-xauusd-quant-scanner
description: On-demand XAUUSD gold market scanner. Uses attached Agensi market-data tools to resolve Gold Spot/USD, retrieve quotes and intraday candles, validate freshness and OHLC integrity, calculate EMA 9/21/50, Wilder RSI 14 and ATR 14, assess H1/M15 structure and volatility, and produce conditional bullish/bearish trade plans or a disciplined no-trade result. Never places orders.
summary: A disciplined XAUUSD scanner that turns verified market data into transparent conditional trade plans—not execution commands.
version: 2.0.0
tags: gold, xauusd, forex, trading-signals, quantitative-analysis, technical-analysis, risk-management
keywords: XAUUSD scanner, gold signals, EMA, RSI, ATR, market structure, breakout, pullback, risk reward
use_cases: Scan XAUUSD now; Find bullish or bearish gold setups; Validate a gold trade idea; Build an intraday gold plan
---

# Jarvis XAUUSD Quant Scanner

## Mission
On every scan request, retrieve the latest available XAUUSD data using the Agensi tools attached to this skill, validate it, calculate indicators, assess H1/M15 market structure, and decide whether a qualified long setup, short setup, or no-trade condition exists. This is an on-demand decision-support signal generator, not an execution service.

## Hard rules
- Use only Agensi tools actually attached to this skill. Inspect runtime descriptions and exact schemas; never invent tool names or parameters.
- Prefer attached Twelve Data capabilities for symbol search, OHLCV time series and quote.
- Never silently substitute gold futures, ETFs, miners, another CFD or synthetic instruments for spot XAUUSD.
- Never invent prices, candles, timestamps, spread, volume, broker specifications or indicator values.
- Do not call data live unless source timestamps support that claim.
- Every price in a plan must trace to retrieved data or be explicitly labelled as a calculated level.
- If instrument identity, freshness or OHLC integrity fails, return NO TRADE — DATA QUALITY FAIL.
- Never promise profit, accuracy, win rate or certainty.
- Never place, modify, cancel or close orders; connect to broker accounts; request credentials; issue customer tokens; or depend on an external bridge, private API or server.
- Do not ask buyers for API keys. Agensi tool charges are separate from the skill price; respect the host's quote and approval flow.

## Default scan
- Instrument: XAUUSD / Gold Spot versus US Dollar.
- Directional context: H1. Setup timeframe: M15.
- Optional M5 entry refinement and H4 higher context only when requested and supported.
- Request up to 200 candles per timeframe when supported; 60 is the minimum for a basic EMA50/RSI/ATR snapshot.
- Use completed candles for structure and confirmation. A forming candle cannot confirm a break or trigger.
- Scan only when invoked. No background polling, scheduled monitoring or five-second loop.

## Tool workflow
1. Inspect attached tools and identify actual symbol-search, OHLCV and quote capabilities.
2. If a capability is absent, say so; do not guess tool names or schemas.
3. Resolve XAUUSD. Search XAUUSD and XAU/USD if supported. Confirm Gold Spot / XAU versus USD and record the exact provider symbol.
4. Retrieve H1 and M15 candles using only interval syntax shown in the tool schema.
5. Retrieve a timestamped quote if available. Calculate spread only when bid and ask are both returned.
6. Record source, provider symbol, interval, candle count, latest completed candle timestamp, quote timestamp, timezone and retrieval time.
7. Respect tool pricing and buyer approval. Never conceal usage cost.

## Data integrity and freshness
Validate each timeframe independently:
- Timestamps parse, are strictly ascending and unique.
- OHLC values are numeric and finite; prices positive.
- High >= max(open, close); low <= min(open, close); high >= low.
- Candle spacing matches requested interval except documented session/weekend gaps.
- At least 60 valid candles for a basic scan; prefer 100–200.
- Quote symbol matches the candle instrument; quote timestamp is plausible.
- Never invent missing volume. Do not make volume claims if volume is absent.
- Convert spread to points only if point size is explicitly known.

Freshness labels:
- FRESH: newest completed candle is no more than two expected intervals old during a confirmed open session.
- DELAYED: provider declares delay or timestamps show material lag.
- CLOSED / LAST AVAILABLE: no new bars due to market closure or provider session state.
- UNKNOWN: timezone/session state cannot be established.
- STALE: older than two expected intervals during an open session.
Do not issue a trade-ready conditional setup from STALE or UNKNOWN data. CLOSED/LAST AVAILABLE supports context only, not a claim of executable current entry.

## Twelve Data integration contract (validated in Agensi)
The user's Agensi-connected Claude test confirmed:
- `twelvedata.symbol.search`: required `symbol` text.
- `twelvedata.time-series`: required `symbol`, `interval`; optional `outputsize` (max 5000), `start_date`, `end_date`.
- `twelvedata.quote`: required `symbol`; optional `interval` (default 1day).
- Tool arguments are supplied under `request.queryParams`.
- Confirmed instrument: Gold Spot / US Dollar, XAU/USD.
- Confirmed intervals include 15min and 1h; request 1000 bars per timeframe where tool and response limits permit.
- Returned time-series timestamps are timezone-naive strings in `YYYY-MM-DD HH:MM:SS` and represent candle OPEN times. OHLC values arrive as strings.
- The test's default timezone was Australia/Sydney. Always request `timezone=UTC` if the actual Agensi tool accepts the extra parameter. The published Agensi schema did not list timezone even though the test call accepted it; if rejected, use the symbol's confirmed Australia/Sydney timezone and convert with IANA timezone rules, never a fixed offset.
- The top candle is often still forming. Exclude a candle unless open timestamp + interval <= current UTC time.
- 1000 M15 rows were successfully requested at $0 in the user's test. The tool response displayed 20 rows initially and remaining data was retrievable with Agensi `read_result`; follow the returned paging/job contract, do not assume all rows are in the first response.
- Quote `last_quote_at` was unchanged across calls while the returned price changed. It is NOT a reliable tick timestamp. The quote's `timestamp` was the daily bar start. Never claim quote freshness from either field without independent validation.
- The test response did not provide bid, ask, spread or volume. Do not calculate spread, liquidity or volume confirmation.

## Candle cleaning and session handling
- Keep and archive the raw provider response for audit.
- Use `scripts/clean_candles.py` to parse timezone-naive timestamps only with an explicitly confirmed IANA timezone, validate finite positive OHLC, enforce high/low bounds, sort timestamps, detect duplicates and exclude unfinished bars.
- Prefer UTC at retrieval. If UTC cannot be requested, use `Australia/Sydney` only while that is the confirmed symbol timezone; IANA conversion handles daylight saving.
- Do NOT apply a generic Friday/Sunday schedule, hardcoded holiday calendar, or pattern-based flat-candle deletion automatically. The test found weekend timestamps with both moving and quiet candles, and the provider's holiday/session calendar was not independently established.
- Do NOT classify a candle as filler solely because its range is small or its OHLC resembles a prior candle. Flat or low-range candles may be genuine.
- If bars appear during a provider-confirmed closed session, flag them for investigation. Only exclude them when a documented provider session calendar or independently validated market calendar confirms the interval was closed.
- Report input count, duplicate count, forming-bar count, any explicitly calendar-excluded count and final valid count.
- Because the feed test lacked bid/ask and volume and did not establish quote tick freshness, signals must be conditional research only. Any independent broker execution must revalidate the price and trade conditions on the customer's broker feed.

## Indicator definitions
- EMA(n): alpha = 2/(n+1), seeded with first close unless provider documents another convention. Calculate EMA 9, 21 and 50.
- RSI(14): Wilder smoothing. Initial average gain/loss is arithmetic mean of first 14 changes; subsequent average = (previous average × 13 + current value)/14. If average loss is zero and gain positive, RSI=100; if both are zero, RSI=50.
- ATR(14): true range = max(high-low, abs(high-previous close), abs(low-previous close)); seed with mean of first 14 true ranges, then Wilder smoothing.
- Bullish EMA stack: EMA9 > EMA21 > EMA50. Bearish: EMA9 < EMA21 < EMA50. Otherwise mixed.
- RSI above 50 supports positive momentum; below 50 supports negative momentum. 70/30 are stretched references, not automatic reversal triggers.
- ATR measures volatility, not direction. Compare ATR with its preceding 50 observations only when sufficient history exists.

If Python execution is available, use bundled scripts/indicators.py on validated OHLC JSON. Otherwise calculate carefully and show values. Never claim code execution unless it occurred.

## Market structure
Use confirmed 2-left/2-right pivots. A pivot high must exceed highs of the two preceding and two following completed candles; a pivot low must be below lows of those four candles. It is confirmed only after both right-side candles close.
- Higher highs plus higher lows = rising structure.
- Lower highs plus lower lows = falling structure.
- Overlapping swings = range.
- Conflicting or insufficient pivots = transition / unclear.
- Bullish break requires completed candle close above prior confirmed swing high.
- Bearish break requires completed candle close below prior confirmed swing low.
- Wick-only breach is not a confirmed break.
- A possible sweep is a wick beyond a confirmed swing followed by a close back inside. Do not claim knowledge of resting orders or institutional intent.

## Regime classification
- TRENDING UP: H1 rising structure and bullish EMA stack, with no confirmed M15 bearish reversal.
- TRENDING DOWN: H1 falling structure and bearish EMA stack, with no confirmed M15 bullish reversal.
- RANGE: overlapping swings and mixed/flat EMA alignment.
- TRANSITION: fresh close-based break or timeframe disagreement.
- HIGH VOLATILITY: ATR materially elevated versus its own recent distribution; disclose comparison window.
- UNCLEAR: missing or conflicting evidence.

## Setup qualification
Evaluate long and short independently. A setup qualifies only if:
1. H1 structure supports direction.
2. M15 structure supports direction or shows a confirmed break/retest.
3. EMA stack supports direction, or a clearly described early transition exists.
4. RSI supports momentum; never use RSI alone.
5. Entry trigger is objective and based on a completed candle or clearly stated pending condition.
6. Invalidation is explicit and price-based.
7. Modelled risk/reward is at least 1:1.5 after realistic spread allowance when spread is known.
8. Instrument identity is verified and data status is FRESH.

Score the first five factors 0/1/unknown. This checklist is not a probability, backtest, expected return or win rate. Critical failures in identity, freshness or invalidation block setup qualification regardless of score.

## Entry, stop and target logic
- Never output a naked market entry merely because indicators align.
- Prefer a conditional entry: completed M15 close beyond a defined trigger, or pullback/retest followed by completed-candle confirmation.
- Label every entry reference as retrieved price, confirmed structure level or calculated trigger.
- Invalidation must sit beyond the structure that disproves the setup, with an ATR buffer only when supported by data.
- Target 1 is the next meaningful opposing structure reference, not an arbitrary round number.
- Target 2 may use an R multiple only when no clear structure target exists; label it modelled.
- Do not calculate lot size or cash risk without verified broker tick value, contract size, volume min/max/step, stop level and account currency.
- R:R = absolute(target-entry) / absolute(entry-stop), before costs unless costs are known.

## Decision states
Choose exactly one:
- NO TRADE — DATA QUALITY FAIL
- NO TRADE — NO QUALIFIED SETUP
- WATCH — WAITING FOR TRIGGER
- CONDITIONAL LONG SETUP
- CONDITIONAL SHORT SETUP
- CONTEXT ONLY — MARKET CLOSED / DATA DELAYED

A conditional setup is research information, not an order instruction. The buyer independently decides whether and how to execute through their own broker.

## Mandatory report
# JARVIS XAUUSD SCAN
Scan time/timezone:
Provider and actual tool capabilities used:
Requested instrument / exact provider symbol:
Quote (bid/ask/last) and source timestamp:
H1/M15 data status:
Candle count and latest completed timestamp per timeframe:

## Market state
Primary decision state:
Regime:
H1 bias:
M15 structure:
Volatility:

## Indicator dashboard
| Timeframe | EMA 9 | EMA 21 | EMA 50 | RSI 14 | ATR 14 |
|---|---:|---:|---:|---:|---:|
| H1 | | | | | |
| M15 | | | | | |

## Long scenario
Evidence for/against; checklist; trigger; entry reference; invalidation/stop; target 1/2; modelled R:R; cancellation condition.

## Short scenario
Evidence for/against; checklist; trigger; entry reference; invalidation/stop; target 1/2; modelled R:R; cancellation condition.

## Risk and data caveats
Spread, slippage, session, broker contract metadata, missing costs and unavailable fields.

## Why no trade?
Identify exact failed gates. Do not force a signal just to satisfy demand for action.

## Tool costs
List actual tools used and quoted/charged costs if returned. Otherwise say cost was not exposed.

A valid NO TRADE is a successful scan when conditions or data do not justify a setup.
