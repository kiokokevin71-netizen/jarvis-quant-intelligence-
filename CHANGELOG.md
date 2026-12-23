# Changelog

## 2.4.0
- Added the five-factor setup checklist to SKILL.md and the report template (previously only in references/, which is not packaged).
- Added a default usual-hours session calendar (America/New_York, DST-aware) that excludes bars up to 60 minutes overlapping weekend or daily-break closures, with exclusion counts.
- 2-hour and 4-hour bars partly overlapping those closures are retained and flagged; bars wholly inside the assumed weekend are excluded and counted separately; excluding partial overlaps needs explicit configuration with a stated provider basis.
- Added caller-supplied holiday intervals and a "none" opt-out.
- Calendar is marked unverified; extended validation cannot be claimed PASSED with it.

## 2.3.0
- Reframed product as Jarvis Quant Intelligence with a complete auditable scan contract.
- Added 60-candle calculation minimum, 200-candle standard target and 1,000-clean-candle extended validation target for EACH timeframe.
- Recorded latest creator sample honestly: 190 M15 / 201 H1; extended validation NOT PASSED.
- Added controlled busy handling, result pagination, quote-before-call cost discipline and actual tool-cost ledger.
- Clarified closed-market historical context versus live-entry eligibility.
- Prohibited guessed weekend/holiday filtering and pattern-based flat-candle deletion.
- Added ATR percentile requirements, independent long/short qualification and broker-feed caveats.
- Added deterministic indicator engine, regression tests and a clean ZIP packaging utility.\n- Hardened timezone normalization to reject ambiguous/nonexistent DST timestamps; ATR percentile excludes the current observation from its reference sample.

## 2.2.0
- Integrated creator's Agensi-connected Twelve Data observations, XAU/USD identity, M15/H1 intervals, candle-open timestamp semantics, UTC preference and quote-field limitations.
- Documented missing bid/ask/spread/volume and unreliable quote timestamp fields.
- Removed guessed session filtering.

## 2.1.0
- Added timezone-aware candle normalization and unfinished-bar exclusion.

## 2.0.0
- Repositioned as Agensi-native on-demand XAUUSD scanner.
- Removed broker execution, MT4/MT5 bridge, customer tokens and external service dependencies.
