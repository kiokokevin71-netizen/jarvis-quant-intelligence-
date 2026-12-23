import os,sys,unittest
from datetime import datetime,timezone
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","scripts"))
from clean_candles import normalize
NOW=datetime(2027,12,1,tzinfo=timezone.utc)
def run(*stamps,interval=15,**extra):
 rows=[{"datetime":s,"open":1,"high":2,"low":1,"close":1.5} for s in stamps]
 return normalize(dict(candles=rows,interval_minutes=interval,source_timezone="UTC",**extra),NOW)
class CalendarTests(unittest.TestCase):
 def kept(self,*s,**e): return [c["timestamp"][:16] for c in run(*s,**e)["candles"]]
 def test_winter_weekend_edges(self):
  self.assertEqual(self.kept("2026-12-18 21:45:00","2026-12-18 22:00:00","2026-12-20 22:45:00","2026-12-20 23:00:00"),["2026-12-18T21:45","2026-12-20T23:00"])
 def test_summer_uses_dst(self):
  self.assertEqual(self.kept("2027-07-09 20:45:00","2027-07-09 21:00:00","2027-07-11 22:00:00"),["2027-07-09T20:45","2027-07-11T22:00"])
 def test_daily_break(self):
  self.assertEqual(run("2026-12-21 22:00:00")["calendar_excluded"]["daily_break"],1)
 def test_holiday_and_opt_out(self):
  h=[["2026-12-25T00:00:00Z","2026-12-26T00:00:00Z"]]
  self.assertEqual(run("2026-12-25 10:00:00",closed_intervals=h)["calendar_excluded"]["holiday"],1)
  self.assertEqual(len(self.kept("2026-12-19 10:00:00",session_calendar="none")),1)
 def test_flat_open_bar_kept_and_unverified(self):
  r=run("2026-12-21 10:00:00"); self.assertEqual(r["valid_completed_count"],1); self.assertFalse(r["calendar_verified"])
class OverlapTests(unittest.TestCase):
 # December: New York is UTC-5. 2026-12-18 is a Friday, 12-20 Sunday, 12-21 Monday.
 def reason(self,stamp,interval,**extra):
  r=run(stamp,interval=interval,**extra)
  if r["valid_completed_count"]: return None
  return [k for k,v in r["calendar_excluded"].items() if v][0]
 def test_30m_crossing_daily_break(self):
  self.assertEqual(self.reason("2026-12-21 21:45:00",30),"daily_break")
 def test_60m_crossing_daily_break(self):
  self.assertEqual(self.reason("2026-12-21 21:30:00",60),"daily_break")
 def test_crossing_friday_close(self):
  self.assertEqual(self.reason("2026-12-18 21:30:00",60),"weekend")
 def test_crossing_sunday_reopen(self):
  self.assertEqual(self.reason("2026-12-20 22:30:00",60),"weekend")
 def test_overlapping_holiday(self):
  h=[["2026-12-23T15:00:00Z","2026-12-23T16:00:00Z"]]
  for stamp in ("2026-12-23 14:30:00","2026-12-23 15:30:00"):
   self.assertEqual(self.reason(stamp,60,closed_intervals=h),"holiday")
  for stamp in ("2026-12-23 14:00:00","2026-12-23 16:00:00"):
   self.assertIsNone(self.reason(stamp,60,closed_intervals=h))
 def test_bar_enclosing_short_holiday(self):
  h=[["2026-12-23T15:00:00Z","2026-12-23T15:05:00Z"]]
  self.assertEqual(self.reason("2026-12-23 14:00:00",240,closed_intervals=h),"holiday")
 def test_touching_boundaries_is_kept(self):
  for stamp,interval in (("2026-12-21 21:30:00",30),("2026-12-21 21:00:00",60),("2026-12-21 23:00:00",60),
                         ("2026-12-18 21:00:00",60),("2026-12-20 23:00:00",60)):
   self.assertIsNone(self.reason(stamp,interval),stamp)
 def test_dst_change_weekends(self):
  # Spring forward 2027-03-14: close is 22:00 UTC, reopen 22:00 UTC.
  self.assertIsNone(self.reason("2027-03-12 21:00:00",60))
  self.assertEqual(self.reason("2027-03-14 21:30:00",60),"weekend")
  self.assertIsNone(self.reason("2027-03-14 22:00:00",60))
  # Fall back 2026-11-01: close is 21:00 UTC, reopen 23:00 UTC.
  self.assertEqual(self.reason("2026-10-30 20:30:00",60),"weekend")
  self.assertEqual(self.reason("2026-11-01 22:00:00",60),"weekend")
  self.assertIsNone(self.reason("2026-11-01 23:00:00",60))
 def test_4h_bar_crossing_break_is_excluded_only_when_configured(self):
  self.assertEqual(self.reason("2026-12-21 20:00:00",240,long_bar_overlap="exclude",provider_session_basis="test fixture"),"daily_break")
 def test_opt_out_keeps_everything(self):
  h=[["2026-12-18T00:00:00Z","2026-12-22T00:00:00Z"]]
  r=run("2026-12-18 21:30:00","2026-12-19 12:00:00","2026-12-21 21:30:00",interval=60,session_calendar="none",closed_intervals=h)
  self.assertEqual(r["valid_completed_count"],3)
  self.assertFalse(r["session_filter_applied"]); self.assertFalse(r["holiday_filter_applied"])
 def test_daily_bars_not_filtered(self):
  r=run("2026-12-21 00:00:00",interval=1440)
  self.assertEqual(r["valid_completed_count"],1); self.assertEqual(r["session_calendar"],"none")
  with self.assertRaises(ValueError):
   run("2026-12-21 00:00:00",interval=1440,closed_intervals=[["2026-12-21T00:00:00Z","2026-12-22T00:00:00Z"]])
 def test_never_verified(self):
  for extra in ({},{"session_calendar":"none"},{"calendar_verified":True}):
   self.assertFalse(run("2026-12-21 10:00:00",**extra)["calendar_verified"])
class LongBarTests(unittest.TestCase):
 def check_retained(self,stamp,interval,reason):
  r=run(stamp,interval=interval)
  self.assertEqual(r["valid_completed_count"],1)
  self.assertEqual(r["candles"][0]["session_overlap"],reason)
  self.assertEqual(r["calendar_flagged"][reason],1)
  self.assertEqual(sum(r["calendar_excluded"].values()),0)
  self.assertEqual(r["long_bar_overlap"],"retain")
  self.assertTrue(r["session_filter_applied"]); self.assertFalse(r["calendar_verified"])
 def test_2h_and_4h_crossing_bars_retained_by_default(self):
  for interval,daily,friday,sunday in ((120,"2026-12-21 21:00:00","2026-12-18 21:00:00","2026-12-20 22:00:00"),
                                      (240,"2026-12-21 20:00:00","2026-12-18 20:00:00","2026-12-20 20:00:00")):
   self.check_retained(daily,interval,"daily_break")
   self.check_retained(friday,interval,"weekend")
   self.check_retained(sunday,interval,"weekend")
 def test_short_bars_crossing_boundary_still_excluded(self):
  for interval,stamp in ((15,"2026-12-21 21:50:00"),(30,"2026-12-21 21:45:00"),(60,"2026-12-21 21:30:00")):
   r=run(stamp,interval=interval)
   self.assertEqual(r["valid_completed_count"],0,interval)
   self.assertEqual(r["calendar_excluded"]["daily_break"],1,interval)
 def check_wholly_closed(self,stamp,**extra):
  r=run(stamp,interval=240,**extra)
  self.assertEqual(r["valid_completed_count"],0,stamp)
  self.assertEqual(r["calendar_excluded"]["wholly_in_assumed_weekend"],1,stamp)
  self.assertEqual(r["calendar_excluded"]["weekend"],0)
  self.assertEqual(sum(r["calendar_flagged"].values()),0); self.assertFalse(r["calendar_verified"])
 def test_4h_bar_inside_saturday_excluded(self):
  self.check_wholly_closed("2026-12-19 12:00:00")   # Sat 07:00-11:00 New York
 def test_4h_bar_inside_sunday_closure_excluded(self):
  self.check_wholly_closed("2026-12-20 17:00:00")   # Sun 12:00-16:00 New York
 def test_4h_bar_exactly_on_weekend_edges_excluded(self):
  self.check_wholly_closed("2026-12-18 22:00:00")   # starts at Friday close
  self.check_wholly_closed("2026-12-20 19:00:00")   # ends at Sunday reopen
 def test_4h_bar_partly_over_friday_close_is_flagged(self):
  self.check_retained("2026-12-18 20:00:00",240,"weekend")      # Fri 15:00-19:00
 def test_4h_bar_partly_over_daily_break_is_flagged(self):
  self.check_retained("2026-12-21 20:00:00",240,"daily_break")  # Mon 15:00-19:00
 def test_explicit_exclude_separates_partial_and_wholly_closed(self):
  r=run("2026-12-18 20:00:00","2026-12-19 12:00:00","2026-12-21 20:00:00","2026-12-22 12:00:00",interval=240,
        long_bar_overlap="exclude",provider_session_basis="test fixture")
  self.assertEqual(r["calendar_excluded"],{"weekend":1,"holiday":0,"daily_break":1,"wholly_in_assumed_weekend":1})
  self.assertEqual(sum(r["calendar_flagged"].values()),0)
  self.assertEqual(r["valid_completed_count"],1); self.assertFalse(r["calendar_verified"])
 def test_excluded_and_flagged_counted_separately(self):
  r=run("2026-12-18 20:00:00","2026-12-19 12:00:00","2026-12-21 20:00:00",interval=240)
  self.assertEqual(r["calendar_flagged"],{"weekend":1,"daily_break":1})
  self.assertEqual(r["calendar_excluded"],{"weekend":0,"holiday":0,"daily_break":0,"wholly_in_assumed_weekend":1})
  self.assertEqual(r["valid_completed_count"],2)
 def test_clear_bar_is_not_flagged(self):
  r=run("2026-12-21 12:00:00",interval=240)
  self.assertNotIn("session_overlap",r["candles"][0])
 def test_exclude_requires_basis(self):
  for extra in ({},{"provider_session_basis":"  "},{"provider_session_basis":True}):
   with self.assertRaises(ValueError):
    run("2026-12-21 20:00:00",interval=240,long_bar_overlap="exclude",**extra)
 def test_exclude_records_basis_and_stays_unverified(self):
  r=run("2026-12-21 20:00:00",interval=240,long_bar_overlap="exclude",provider_session_basis="test fixture")
  self.assertEqual(r["valid_completed_count"],0); self.assertEqual(r["provider_session_basis"],"test fixture")
  self.assertTrue(r["session_filter_applied"]); self.assertFalse(r["calendar_verified"])
 def test_policy_rejected_outside_long_intraday(self):
  for interval in (60,1440):
   with self.assertRaises(ValueError):
    run("2026-12-21 12:00:00",interval=interval,long_bar_overlap="retain")
 def test_supplied_holiday_wins_over_retained_weekend(self):
  h=[["2026-12-18T20:00:00Z","2026-12-18T21:00:00Z"]]
  r=run("2026-12-18 20:00:00",interval=240,closed_intervals=h)
  self.assertEqual(r["calendar_excluded"]["holiday"],1); self.assertEqual(r["valid_completed_count"],0)
 def test_opt_out_adds_no_flags(self):
  r=run("2026-12-19 12:00:00",interval=240,session_calendar="none")
  self.assertNotIn("session_overlap",r["candles"][0]); self.assertIsNone(r["long_bar_overlap"])
if __name__=="__main__": unittest.main()
