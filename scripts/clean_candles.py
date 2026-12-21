#!/usr/bin/env python3
"""Normalize and validate Twelve Data OHLC candles. Standard library only.

Input JSON:
{"candles":[{"datetime":"2026-12-22 10:15:00","open":"...","high":"...","low":"...","close":"..."}],
 "interval_minutes":15,"source_timezone":"UTC"}

Timestamps in the tested Agensi/Twelve Data feed were timezone-naive candle
OPEN times. Prefer UTC. If naive local timestamps are used, ambiguous or
nonexistent DST wall times are rejected rather than guessed. No weekend, flat
bar or holiday filter is applied without a verified calendar.
"""
import json, math, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
UTC=timezone.utc

def stamp_utc(value,tz):
    if not isinstance(value,str) or not value.strip(): raise ValueError("missing datetime")
    d=datetime.fromisoformat(value.strip().replace("Z","+00:00"))
    if d.tzinfo is not None: return d.astimezone(UTC)
    if not tz: raise ValueError("naive datetime requires explicit source_timezone")
    zone=ZoneInfo(tz)
    candidates=[]
    for fold in (0,1):
        aware=d.replace(tzinfo=zone,fold=fold)
        back=aware.astimezone(UTC).astimezone(zone).replace(tzinfo=None)
        if back==d: candidates.append(aware)
    if not candidates: raise ValueError("nonexistent local time at DST transition; request UTC or resolve from source")
    if len(candidates)==2 and candidates[0].utcoffset()!=candidates[1].utcoffset():
        raise ValueError("ambiguous local time at DST transition; request UTC or resolve from source")
    return candidates[0].astimezone(UTC)

def price(row,key,i):
    try: x=float(row[key])
    except Exception: raise ValueError("candle %d: invalid %s"%(i,key))
    if not math.isfinite(x) or x<=0: raise ValueError("candle %d: %s must be finite and positive"%(i,key))
    return x

def normalize(payload,now=None):
    rows=payload.get("candles"); interval=int(payload.get("interval_minutes",0)); tz=payload.get("source_timezone")
    if not isinstance(rows,list) or not rows: raise ValueError("candles must be a non-empty list")
    if interval not in (1,5,15,30,45,60,120,240,1440,10080,43200): raise ValueError("unsupported interval_minutes")
    now=now or datetime.now(UTC)
    if now.tzinfo is None: raise ValueError("now must be timezone-aware")
    now=now.astimezone(UTC); out=[]; seen=set()
    rejected={"duplicate":0,"forming":0}
    for i,row in enumerate(rows):
        if not isinstance(row,dict): raise ValueError("candle %d must be an object"%i)
        d=stamp_utc(row.get("datetime",row.get("timestamp")),tz); key=d.isoformat()
        if key in seen: rejected["duplicate"]+=1; continue
        seen.add(key)
        o,h,l,c=(price(row,k,i) for k in ("open","high","low","close"))
        if h<max(o,c) or l>min(o,c) or h<l: raise ValueError("candle %d violates OHLC bounds"%i)
        if d+timedelta(minutes=interval)>now: rejected["forming"]+=1; continue
        out.append({"timestamp":key,"open":o,"high":h,"low":l,"close":c})
    out.sort(key=lambda x:x["timestamp"])
    status="ok" if len(out)>=60 else "insufficient_data"
    return {"status":status,"reason":None if status=="ok" else "fewer than 60 completed valid candles remain",
      "source_timezone":tz or "explicit offsets","timestamp_semantics":"candle_open",
      "interval_minutes":interval,"input_count":len(rows),
      "valid_completed_count":len(out),"rejected":rejected,
      "session_filter_applied":False,"candles":out}

if __name__=="__main__":
    try: print(json.dumps(normalize(json.load(sys.stdin)),allow_nan=False))
    except Exception as e:
        print(json.dumps({"status":"error","error":str(e)})); sys.exit(1)
