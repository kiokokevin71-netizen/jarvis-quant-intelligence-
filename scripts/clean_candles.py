#!/usr/bin/env python3
"""Normalize and validate Twelve Data OHLC candles. Standard library only.

Input JSON:
{"candles":[{"datetime":"2026-12-22 10:15:00","open":"...","high":"...","low":"...","close":"..."}],
 "interval_minutes":15,"source_timezone":"UTC"}

Timestamps in the tested Agensi/Twelve Data feed were timezone-naive candle
OPEN times. Prefer UTC. If naive local timestamps are used, ambiguous or
nonexistent DST wall times are rejected rather than guessed.

Session calendar: a bar covers [open, open + interval). Up to 60 minutes, by
default it is excluded if that span overlaps a usual spot-gold closure: Friday 17:00 to Sunday 18:00,
or the daily 17:00-18:00 break, America/New_York (DST-aware). Touching a closure
boundary is not an overlap. This is an assumption, not a provider-verified
calendar. Holidays apply only when the caller supplies
"closed_intervals": [[start, end], ...] with explicit offsets (end exclusive).
Set "session_calendar": "none" to disable all calendar filtering, holidays
included. Bars are never removed for being flat or quiet.

Above 60 minutes and up to 4 hours, bars overlapping the assumed weekend or daily
break only PARTLY are retained by default and marked with "session_overlap",
because they may hold real trading and provider aggregation is not established.
Bars lying wholly inside the assumed weekend are excluded and counted separately
as calendar_excluded["wholly_in_assumed_weekend"]. Partly overlapping bars are
excluded only with "long_bar_overlap": "exclude" plus a non-empty "provider_session_basis"
describing how the provider's aggregation and sessions were established. The
basis is recorded, not checked. Supplied closed_intervals still exclude any
overlapping intraday bar, at every intraday interval.

Intervals of one day or more are never calendar-filtered: every such bar overlaps
a closure, and provider session boundaries for them are unverified. Supplying
closed_intervals for them is an error rather than being silently ignored.
"""
import json, math, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
UTC=timezone.utc
NEW_YORK=ZoneInfo("America/New_York")
USUAL="xauusd_usual"

def overlaps(start,end,a,b):
    """True if half-open spans [start,end) and [a,b) share any time."""
    return start<b and a<end

def ny_time(date,hour):
    return datetime(date.year,date.month,date.day,hour,tzinfo=NEW_YORK).astimezone(UTC)

def session_closure(start,end,holidays):
    """Return why the aware span [start,end) touches closed time, or None."""
    start,end=start.astimezone(UTC),end.astimezone(UTC)
    day=start.astimezone(NEW_YORK).date()-timedelta(days=3)
    last=end.astimezone(NEW_YORK).date()
    daily=False
    while day<=last:
        if day.weekday()==4:
            if overlaps(start,end,ny_time(day,17),ny_time(day+timedelta(days=2),18)): return "weekend"
        elif day.weekday()<4 and overlaps(start,end,ny_time(day,17),ny_time(day,18)):
            daily=True
        day+=timedelta(days=1)
    if any(overlaps(start,end,a,b) for a,b in holidays): return "holiday"
    return "daily_break" if daily else None

def inside_weekend(start,end):
    """True if the whole span lies within one assumed weekend closure."""
    day=start.astimezone(NEW_YORK).date()
    friday=day-timedelta(days=(day.weekday()-4)%7)
    return ny_time(friday,17)<=start and end<=ny_time(friday+timedelta(days=2),18)

def long_bar_policy(payload,interval):
    """Return (policy, basis) for the assumed calendar at this interval."""
    policy=payload.get("long_bar_overlap"); basis=payload.get("provider_session_basis")
    if not 60<interval<1440:
        if policy is not None: raise ValueError("long_bar_overlap applies only above 60 minutes and below one day")
        return ("exclude" if interval<=60 else None),None
    policy="retain" if policy is None else policy
    if policy not in ("retain","exclude"): raise ValueError("unsupported long_bar_overlap")
    if policy=="retain": return policy,None
    if not isinstance(basis,str) or not basis.strip():
        raise ValueError("long_bar_overlap exclude requires provider_session_basis")
    return policy,basis.strip()

def parse_intervals(value):
    out=[]
    for pair in value or []:
        a,b=(stamp_utc(x,None) for x in pair)
        if b<=a: raise ValueError("closed_intervals end must be after start")
        out.append((a,b))
    return out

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
    calendar=payload.get("session_calendar",USUAL)
    if calendar not in (USUAL,"none"): raise ValueError("unsupported session_calendar")
    holidays=parse_intervals(payload.get("closed_intervals"))
    if interval>=1440:
        if holidays: raise ValueError("closed_intervals is supported only for intraday intervals")
        calendar="none"
    policy,basis=long_bar_policy(payload,interval)
    if calendar!=USUAL: policy,basis=None,None
    flagged={"weekend":0,"daily_break":0}
    excluded={"weekend":0,"holiday":0,"daily_break":0,"wholly_in_assumed_weekend":0}
    for i,row in enumerate(rows):
        if not isinstance(row,dict): raise ValueError("candle %d must be an object"%i)
        d=stamp_utc(row.get("datetime",row.get("timestamp")),tz); key=d.isoformat()
        if key in seen: rejected["duplicate"]+=1; continue
        seen.add(key)
        o,h,l,c=(price(row,k,i) for k in ("open","high","low","close"))
        if h<max(o,c) or l>min(o,c) or h<l: raise ValueError("candle %d violates OHLC bounds"%i)
        if d+timedelta(minutes=interval)>now: rejected["forming"]+=1; continue
        end=d+timedelta(minutes=interval); reason=None
        if calendar==USUAL:
            if any(overlaps(d,end,a,b) for a,b in holidays) and policy=="retain": reason="holiday"
            else: reason=session_closure(d,end,holidays)
        bar={"timestamp":key,"open":o,"high":h,"low":l,"close":c}
        if reason:
            if reason=="weekend" and interval>60 and inside_weekend(d,end): reason="wholly_in_assumed_weekend"
            if policy!="retain" or reason not in flagged: excluded[reason]+=1; continue
            bar["session_overlap"]=reason; flagged[reason]+=1
        out.append(bar)
    out.sort(key=lambda x:x["timestamp"])
    status="ok" if len(out)>=60 else "insufficient_data"
    return {"status":status,"reason":None if status=="ok" else "fewer than 60 completed valid candles remain",
      "source_timezone":tz or "explicit offsets","timestamp_semantics":"candle_open",
      "interval_minutes":interval,"input_count":len(rows),
      "valid_completed_count":len(out),"rejected":rejected,
      "session_filter_applied":calendar==USUAL,"session_calendar":calendar,
      "long_bar_overlap":policy if 60<interval<1440 else None,"provider_session_basis":basis,
      "calendar_flagged":flagged,
      "holiday_filter_applied":calendar==USUAL and bool(holidays),
      "calendar_verified":False,"calendar_excluded":excluded,"candles":out}

if __name__=="__main__":
    try: print(json.dumps(normalize(json.load(sys.stdin)),allow_nan=False))
    except Exception as e:
        print(json.dumps({"status":"error","error":str(e)})); sys.exit(1)
