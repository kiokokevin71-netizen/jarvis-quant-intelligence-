# Data Contract and Agensi Integration

## Instrument identity
User-facing instrument: XAUUSD (Gold Spot / US Dollar). Provider may format it as XAU/USD. Accept only an explicit Gold Spot / XAU versus USD mapping. Do not silently substitute gold futures, ETFs, miners, CFDs with a different venue, or synthetic indices.

## Candle fields
Required: timestamp, open, high, low, close. Optional: volume, provider symbol, interval, source/retrieval timestamp. Quote fields when available: price or bid/ask, timestamp, provider symbol and source.

## Tool discovery
Use only the actual tools attached to the Agensi skill's tool card. Inspect live schemas before calls. Preferred capabilities: symbol search, OHLCV time series, latest quote/tick. Public catalogue labels are not executable tool IDs or schemas. Never guess tool IDs, parameters or output fields.

## Validation
Every OHLC value must be numeric and finite; prices positive; high >= max(open,close); low <= min(open,close); high >= low. Timestamps must parse, be ordered and unique. Confirm candle interval and sufficient history. Cross-check quote and candle symbol mapping and timestamps. Do not label data live if timestamps/source status do not support it.

## Freshness
During an open session, data older than two expected candle intervals is stale for setup assessment. Market closure/provider delay can explain a gap; label it accurately. If timezone or market-open status is unknown, disclose that freshness cannot be fully confirmed.

## Failure handling
Ambiguous symbol: stop. Unsupported timeframe: disclose and continue only on supported intervals. Invalid candles: reject that series. No compatible tools: request user-supplied CSV/OHLC/chart and label analysis user-supplied. Never fabricate or substitute.

## Cost
Agensi tool use is charged separately from skill price. Disclose current quoted cost before paid calls where the host interface requires approval. Agensi supports up to 10 attached tools; this product needs at most three.
