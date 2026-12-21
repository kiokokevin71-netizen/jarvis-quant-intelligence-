#!/usr/bin/env python3
"""Normalize and validate Twelve Data OHLC candles. Standard library only.

Input JSON: {"candles":[{"datetime":"2026-12-22 10:15:00","open":1,"high":2,"low":0.5,"close":1.5}],"interval_minutes":15,"source_timezone":"Australia/Sydney","session_profile":"none"}
Naive timestamps require an explicitly confirmed provider timezone. The optional
ny_gold profile is an approximate session filter; verify it against the provider.
"""
import json, math, sys
from datetime import datetime, timedelta, timezone, time
from zoneinfo import ZoneInfo
UTC=timezone.utc

def stamp_utc(value, tz):
    if not isinstance(value,str) or not value.strip(): raise ValueError("missing datetime")
    d=datetime.fromisoformat(value.strip().replace("Z","+00:00"))
    if d.tzinfo is None:
        if not tz: raise ValueError("naive datetime requires explicit source_timezone")
        d=d.replace(tzinfo=ZoneInfo(tz))
    return d.astimezone(UTC)

def price(row,key,i):
    try: x=float(row[key])
    except Exception: raise ValueError("candle %d: invalid %s"%(i,key))
    if not math.isfinite(x) or x<=0: raise ValueError("candle %d: %s must be finite and positive"%(i,key))
    return x

def ny_gold_open(d):
    n=d.astimezone(ZoneInfo("America/New_York")); wd=n.weekday(); t=n.time().replace(tzinfo=None)
    if wd==5: return False
    if wd==6: return t>=time(18)
    if wd==4: return t<time(17)
    return not (time(17)<=t<time(18))

def normalize(payload, now=None):
    rows=payload.get("candles"); interval=int(payload.get("interval_minutes",0))
    tz=payload.get("source_timezone"); profile=payload.get("session_profile","none")
    if not isinstance(rows,list) or not rows: raise ValueError("candles must be a non-empty list")
    if interval not in (1,5,15,30,45,60,120,240,1440,10080,43200): raise ValueError("unsupported interval_minutes")
    if profile not in ("none","ny_gold"): raise ValueError("session_profile must be none or ny_gold")
    now=now or datetime.now(UTC)
    if now.tzinfo is None: raise ValueError("now must be timezone-aware")
    now=now.astimezone(UTC); out=[]; seen=set()
    rejected={"duplicate":0,"forming":0,"outside_session":0}
    for i,r in enumerate(rows):
        if not isinstance(r,dict): raise ValueError("candle %d must be an object"%i)
        d=stamp_utc(r.get("datetime",r.get("timestamp")),tz); key=d.isoformat()
        if key in seen: rejected["duplicate"]+=1; continue
        seen.add(key)
        o,h,l,c=(price(r,k,i) for k in ("open","high","low","close"))
        if h<max(o,c) or l>min(o,c) or h<l: raise ValueError("candle %d violates OHLC bounds"%i)
        # Exclude unclosed bars; confirm the provider's candle timestamp convention.
        if d+timedelta(minutes=interval)>now: rejected["forming"]+=1; continue
        if profile=="ny_gold" and not ny_gold_open(d+timedelta(seconds=1)):
            rejected["outside_session"]+=1; continue
        out.append({"timestamp":key,"open":o,"high":h,"low":l,"close":c})
    out.sort(key=lambda x:x["timestamp"])
    if len(out)<60: raise ValueError("fewer than 60 completed candles remain")
    return {"status":"ok","source_timezone":tz or "explicit offsets","interval_minutes":interval,
            "input_count":len(rows),"valid_completed_count":len(out),"rejected":rejected,"candles":out}

if __name__=="__main__":
    try: print(json.dumps(normalize(json.load(sys.stdin)),allow_nan=False))
    except Exception as e: print(json.dumps({"status":"error","error":str(e)})); sys.exit(1)
