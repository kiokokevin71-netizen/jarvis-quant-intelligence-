#!/usr/bin/env python3
"""Deterministic EMA, Wilder RSI/ATR, confirmed pivots and ATR percentile.
Standard library only. Input candles must already be chronological, completed,
timezone-normalized and cleaned by clean_candles.py.
"""
import json, math, sys

def _num(x):
    try: v=float(x)
    except (TypeError,ValueError): raise ValueError("price is not numeric")
    if not math.isfinite(v): raise ValueError("price is not finite")
    return v

def _validate(rows):
    if not isinstance(rows,list) or not rows: raise ValueError("candles must be a non-empty list")
    out=[]; previous=None
    for i,r in enumerate(rows):
        ts=r.get("timestamp")
        if not isinstance(ts,str) or not ts: raise ValueError("missing timestamp at row %d"%i)
        if previous is not None and ts<=previous: raise ValueError("timestamps must be strictly ascending and unique")
        previous=ts
        o,h,l,c=(_num(r[k]) for k in ("open","high","low","close"))
        if min(o,h,l,c)<=0 or h<max(o,c) or l>min(o,c) or h<l: raise ValueError("invalid OHLC at row %d"%i)
        out.append({"timestamp":ts,"open":o,"high":h,"low":l,"close":c})
    return out

def ema(values,period):
    if period<1: raise ValueError("period must be positive")
    out=[None]*len(values)
    if len(values)<period: return out
    prev=sum(values[:period])/period; out[period-1]=prev; alpha=2.0/(period+1.0)
    for i in range(period,len(values)):
        prev=alpha*values[i]+(1-alpha)*prev; out[i]=prev
    return out

def rsi_wilder(closes,period=14):
    out=[None]*len(closes)
    if period<1: raise ValueError("period must be positive")
    if len(closes)<=period: return out
    gains=[]; losses=[]
    for i in range(1,period+1):
        d=closes[i]-closes[i-1]; gains.append(max(d,0)); losses.append(max(-d,0))
    ag=sum(gains)/period; al=sum(losses)/period
    def val(g,l):
        if l==0: return 50.0 if g==0 else 100.0
        if g==0: return 0.0
        return 100.0-100.0/(1.0+g/l)
    out[period]=val(ag,al)
    for i in range(period+1,len(closes)):
        d=closes[i]-closes[i-1]
        ag=(ag*(period-1)+max(d,0))/period; al=(al*(period-1)+max(-d,0))/period
        out[i]=val(ag,al)
    return out

def atr_wilder(highs,lows,closes,period=14):
    out=[None]*len(closes)
    if period<1: raise ValueError("period must be positive")
    if len(closes)<=period: return out
    tr=[max(highs[i]-lows[i],abs(highs[i]-closes[i-1]),abs(lows[i]-closes[i-1])) for i in range(1,len(closes))]
    prev=sum(tr[:period])/period; out[period]=prev
    for i in range(period+1,len(closes)):
        prev=(prev*(period-1)+tr[i-1])/period; out[i]=prev
    return out

def confirmed_pivots(highs,lows,left=2,right=2):
    ph=[]; pl=[]
    for i in range(left,len(highs)-right):
        ix=list(range(i-left,i))+list(range(i+1,i+right+1))
        if all(highs[i]>highs[j] for j in ix): ph.append({"index":i,"value":highs[i]})
        if all(lows[i]<lows[j] for j in ix): pl.append({"index":i,"value":lows[i]})
    return {"highs":ph,"lows":pl}

def percentile_rank(values):
    """Rank the latest ATR against prior valid ATR observations (exclude itself)."""
    v=[float(x) for x in values if x is not None and math.isfinite(float(x))]
    if len(v)<2: return None
    reference,current=v[:-1],v[-1]
    return 100.0*sum(x<=current for x in reference)/len(reference)

def _last(values,rows):
    for i in range(len(values)-1,-1,-1):
        if values[i] is not None: return {"timestamp":rows[i]["timestamp"],"value":values[i]}
    return None

def calculate(candles):
    rows=_validate(candles); c=[r["close"] for r in rows]; h=[r["high"] for r in rows]; l=[r["low"] for r in rows]
    e9=ema(c,9); e21=ema(c,21); e50=ema(c,50); r14=rsi_wilder(c,14); a14=atr_wilder(h,l,c,14)
    p=confirmed_pivots(h,l,2,2)
    return {"count":len(rows),
      "method":{"ema":"SMA(n) seed; alpha=2/(n+1)","rsi":"Wilder 14; SMA seed of first 14 close changes","atr":"Wilder 14; SMA seed of first 14 true ranges, gap-aware","pivots":"strict 2-left/2-right; confirmed after right bars close","atr_percentile":"empirical <= rank over available ATR observations"},
      "latest":{"ema9":_last(e9,rows),"ema21":_last(e21,rows),"ema50":_last(e50,rows),"rsi14":_last(r14,rows),"atr14":_last(a14,rows)},
      "atr_percentile":percentile_rank(a14),"pivot_highs":p["highs"],"pivot_lows":p["lows"],
      "series":{"ema9":e9,"ema21":e21,"ema50":e50,"rsi14":r14,"atr14":a14}}

if __name__=="__main__":
    try: print(json.dumps(calculate(json.load(sys.stdin).get("candles")),allow_nan=False))
    except Exception as exc:
        print(json.dumps({"status":"error","error":str(exc)})); sys.exit(1)
