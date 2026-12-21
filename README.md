# Jarvis Quant Intelligence

A standalone, analysis-only AI-agent skill designed for marketplace distribution.

**It is not the Jarvis Android app, MT5 bridge, broker connector, or trade execution engine.** It does not contain proprietary execution logic, credentials, or a dependency on Kevin's private infrastructure.

## What it does

- Retrieves supported market data through tools available in the agent environment.
- Validates OHLC candle integrity and data freshness.
- Defines a consistent EMA / RSI / ATR analysis framework.
- Evaluates market structure and volatility regimes.
- Produces conditional bullish and bearish scenarios.
- Calculates risk only when the necessary instrument specifications are verified.
- Produces a structured, auditable market-intelligence report.

## What it does not do

- Place, modify, or close trades.
- Connect to MT5 or a broker.
- Promise returns or provide guaranteed signals.
- Invent market data or assume broker contract specifications.
- Require access to the private Jarvis application or bridge.

## Marketplace packaging

The primary deliverable is `SKILL.md`. Package the skill folder as a ZIP for submission through the Agensi creator workflow. The intended Agensi data path uses Twelve Data symbol search, OHLCV time series, and quote tools. Agensi publicly lists these capabilities, but the actual tool IDs, schemas, supported XAUUSD symbol, and data freshness must be verified in an authenticated agent before the listing is advertised as live-gold capable. The skill must not assume undocumented tool names or schemas.

## Product positioning

**Jarvis Quant Intelligence — disciplined market analysis, transparent calculations, conditional trade scenarios.**

Suggested initial listing price: **$19** (a test price, not a validated market price).

## Intellectual property and licensing

No open-source licence is included intentionally. Do not add a permissive licence or publish proprietary Jarvis application/bridge code here without an explicit decision by the owner.

## Safety

Analysis only. Users must independently verify data, instrument specifications, trading costs, and suitability before making decisions.
