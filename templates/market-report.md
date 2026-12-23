# JARVIS QUANT INTELLIGENCE — XAUUSD SCAN

**Scan time UTC:**  
**Provider / actual Agensi tools:**  
**Quoted and actual cost:**  
**Instrument / exact provider symbol / asset type:**  
**Market session:** OPEN / CLOSED / UNKNOWN  
**Quote fields returned:**  
**Quote freshness:** VERIFIED / NOT VERIFIED / UNAVAILABLE  

## Decision
**Primary state:** NO TRADE — DATA QUALITY FAIL / NO TRADE — INSUFFICIENT DATA / NO TRADE — NO QUALIFIED SETUP / WATCH — WAITING FOR TRIGGER / CONDITIONAL LONG SETUP / CONDITIONAL SHORT SETUP / CONTEXT ONLY — MARKET CLOSED / DATA DELAYED  
**Reason:**  

## Data audit
| Field | H1 | M15 |
|---|---:|---:|
| Requested raw rows | | |
| Rows retrieved across pages | | |
| Duplicates | | |
| Invalid rows | | |
| Forming candles excluded | | |
| Calendar exclusions and source | | |
| Final valid completed candles | | |
| Earliest open timestamp UTC | | |
| Latest completed timestamp UTC | | |
| Freshness / session | | |
| Sufficiency tier | | |

**Extended validation:** NOT MET / MET. MET requires at least 1,000 clean completed candles in EACH timeframe.

## Market context
H1 structure; M15 structure; EMA alignment per timeframe; volatility regime and percentile method; confirmed swing levels; timeframe conflicts.

## Indicator dashboard
| Timeframe | EMA 9 | EMA 21 | EMA 50 | RSI 14 | ATR 14 |
|---|---:|---:|---:|---:|---:|
| H1 | | | | | |
| M15 | | | | | |

**Seed / warm-up / calculation source / rounding:**  

## Long scenario
| Checklist factor | Met / Not met / Unknown |
|---|---|
| Higher timeframe structure agrees | |
| Setup timeframe structure agrees | |
| EMA stack agrees | |
| RSI momentum agrees | |
| ATR/stop geometry is coherent | |

**Score:** _/5 (not a probability; does not override qualification gates)

Evidence for/against; qualification gates; trigger; entry reference; invalidation; targets; modelled R:R and cost caveat; cancellation condition; QUALIFIED / WATCH / NOT QUALIFIED.

## Short scenario
Same fields as long scenario, including its own five-factor checklist and score.

## Limitations
Missing bid/ask, spread, volume, quote timestamp reliability, session calendar, broker-feed differences and contract metadata.

## Why no trade?
Name exact failed qualification gates. A no-trade outcome is valid.

## Tool-cost ledger
List every actual tool call, quoted price, approval/execution status and result. If unavailable, write COST NOT EXPOSED; never assume $0.
