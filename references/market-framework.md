# Jarvis Quant Intelligence — Market Framework

## 1. Timeframe hierarchy
- H4: macro structure only when explicitly requested and data is available.
- H1: primary directional context.
- M15: primary setup/confirmation context.
- M5: optional refinement; never let it override H1 structure without explaining the conflict.

The default report uses H1 + M15. A timeframe is not supported until the data tool returns it.

## 2. Swing identification
Use a confirmed 2-left/2-right pivot:
- Pivot high at candle i when its high is strictly greater than the highs of i-2, i-1, i+1 and i+2.
- Pivot low at candle i when its low is strictly lower than the lows of i-2, i-1, i+1 and i+2.
- A pivot becomes knowable only after candle i+2 closes. Do not backdate confirmation.
- If equal highs/lows occur, mark a clustered level rather than inventing a unique pivot.

Rising sequence: higher confirmed highs and higher confirmed lows.  
Falling sequence: lower confirmed highs and lower confirmed lows.  
Range: repeated overlap with no sustained sequence.  
Transition: evidence conflicts or a break is not yet followed by continuation.

## 3. Break and sweep definitions
- Bullish break: completed candle closes above the prior confirmed swing high.
- Bearish break: completed candle closes below the prior confirmed swing low.
- Wick-only breach: not a confirmed break.
- Potential sweep: wick trades beyond a confirmed swing, then candle closes back inside. This is a descriptive pattern only; it does not prove stop-hunting or reveal order-book liquidity.

## 4. EMA / RSI / ATR interpretation
EMA9/21/50 stack indicates alignment, not a standalone signal. Consider slopes and price location.
RSI14 above 50 supports positive momentum; below 50 supports negative momentum. 70/30 are stretched references, not automatic reversal triggers.
ATR14 measures range/volatility, not direction. Compare with a recent rolling history before assigning low/normal/elevated labels.

## 5. Regime classification
Trend: structure sequence and EMA alignment broadly agree.
Range: confirmed swings overlap and EMA stack is mixed/flat.
Transition: recent close-based break or structural shift, but follow-through is not established.
Unclear: insufficient or conflicting evidence.

Do not force a regime if the available candles do not support one.

## 6. Setup-quality checklist
Award one point only when the factor is supported by returned data:
1. Higher timeframe structure agrees.
2. Setup timeframe structure agrees.
3. EMA9/21/50 alignment agrees.
4. RSI14 momentum supports the direction.
5. ATR/stop geometry is coherent.

Missing factor = unknown, not a negative point. Score is not a probability, backtest result, edge estimate or recommendation.

## 7. Scenario design
Every scenario states:
- directional hypothesis;
- evidence supporting it;
- evidence contradicting it;
- trigger that must occur;
- invalidation that disproves it;
- relevant confirmed swing/zone and timeframe;
- checklist score;
- confidence label and rationale.

If there is no trigger, scenario remains monitor-only. If invalidation has already occurred, mark invalidated.
