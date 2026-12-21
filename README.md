# Jarvis Quant Intelligence

**Version:** 1.0.0  
**Product:** XAUUSD-first, analysis-only AI-agent skill  
**Marketplace target:** Agensi

Jarvis Quant Intelligence is a standalone market-research skill inspired by the analytical workflow of the Jarvis project. It is intentionally separate from the Jarvis Android application and MT5 bridge.

## What buyers receive

- XAUUSD / Gold Spot USD instrument identity checks.
- Multi-timeframe analysis (H1 directional context + M15 setup context; M5/H4 when requested and supported).
- OHLC integrity and freshness validation.
- EMA 9/21/50, Wilder RSI 14 and Wilder ATR 14 calculations.
- Confirmed swing structure, close-based breaks and volatility-regime assessment.
- Bullish and bearish conditional scenarios with triggers and invalidations.
- A transparent five-factor setup checklist (not a probability model).
- Risk arithmetic only when broker contract specifications are verified.
- A consistent, auditable report format.

## What it does not do

- Execute trades or connect to MT5, a broker, wallet or trading account.
- Run continuously or monitor markets in the background.
- Guarantee signals, returns, win rates or profitability.
- Assume broker contract sizes, tick values, leverage or margin rules.
- Depend on a private server, private API, or external paid sign-up.

## Package layout

- `SKILL.md`: primary agent instructions and safety boundaries.
- `scripts/indicators.py`: standalone standard-library indicator calculator.
- `references/market-framework.md`: market-structure and scenario rubric.
- `references/data-contract.md`: data retrieval, symbol identity and validation contract.
- `templates/market-report.md`: report structure.
- `tests/`: synthetic calculation vectors and release checklist.
- `docs/AGENSI_LISTING.md`: listing copy and submission configuration.

## Agensi data tools

The intended integration uses Agensi-provided symbol search, OHLCV time series and quote capabilities. Agensi's current docs say tool selection is done in the submit/edit form after uploading the ZIP, tools are attached to the skill, and a skill may use up to 10 tools. The creator must select actual working entries. A public catalogue label is not proof that a specific symbol, timeframe or output schema works.

The initial target is the exact instrument **XAUUSD / Gold Spot USD**. Provider formatting may return `XAU/USD`; the agent must verify the instrument identity and disclose the mapping. No substitute instrument is silently accepted.

## Important release status

The skill package and local calculation logic are implemented. **Live XAUUSD feed compatibility is not yet verified**, because it requires selecting and running the actual Agensi data tools in Agensi's environment. Until a successful smoke test is captured, listing claims must say "XAUUSD analysis when a compatible data source is available", not "verified live XAUUSD feed".

## Intellectual property

This repository contains no Jarvis Android source, MT5 bridge code, trading credentials, private endpoints, proprietary execution rules or account details. No licence is granted by this README.
