# Product specification — Jarvis Quant Intelligence

## Product boundary

This repository contains a separately distributable agent skill. It is intentionally isolated from `kiokokevin71-netizen/Jarvis`.

## Primary user value

Turn available market data into a structured, transparent market analysis with explicit evidence, uncertainty, invalidation, and risk caveats.

## Initial supported instrument

XAUUSD when the host environment has a valid data source for it. Other instruments may be analysed when explicitly requested and supported by a market-data tool.

## Agensi integration acceptance\n\nAgensi's public Finance catalogue lists Twelve Data capabilities for symbol search, intraday OHLCV time series, and forex/stock/crypto quotes. This is a documented candidate integration, not proof that XAUUSD is supported. Before release, attach the corresponding actual tools in the Agensi skill editor and run an authenticated smoke test for symbol resolution, M15/H1 candle retrieval, and a timestamped quote. Capture exact tool IDs, input schemas, output schemas, returned symbol, timestamps, and any tool charges. If spot gold cannot be resolved or candles cannot be retrieved, narrow the product claims or choose another verified provider/tool. Do not substitute gold ETFs or futures silently.\n\n## Data contract

The skill must inspect the actual tool schema and returned payload. It must not hardcode undocumented provider names, endpoint paths, parameter names, or response fields.

Required candle semantics:
- timestamp
- open
- high
- low
- close

Optional:
- volume
- provider symbol
- timeframe
- source timestamp / retrieval timestamp

## Acceptance criteria

1. No fabricated market values.
2. No order execution or broker/account actions.
3. Missing or stale data is clearly disclosed.
4. Indicator definitions are explicit and reproducible.
5. Risk sizing refuses to guess contract specifications.
6. Output contains both supporting and contradictory evidence.
7. Skill works without the private Jarvis server or MT5 bridge.
8. No credentials or proprietary application source are included.
