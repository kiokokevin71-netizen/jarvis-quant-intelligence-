"""Run: python -m unittest discover -s tests"""
import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","scripts"))
from indicators import ema,rsi_wilder,atr_wilder,confirmed_pivots,calculate
class IndicatorTests(unittest.TestCase):
 def test_ema_seed(self):
  x=ema([1,2,3,4],3); self.assertEqual(x[:2],[None,None]); self.assertAlmostEqual(x[2],2); self.assertAlmostEqual(x[3],3)
 def test_rsi(self):
  self.assertAlmostEqual(rsi_wilder(list(map(float,range(20))),14)[14],100)
  self.assertAlmostEqual(rsi_wilder([5.0]*20,14)[14],50)
 def test_atr_gap(self):
  x=atr_wilder([10,15,16,17,18,19],[9,14,15,16,17,18],[9.5,14.5,15.5,16.5,17.5,18.5],2)
  self.assertAlmostEqual(x[2],5.5)
 def test_pivots(self):
  p=confirmed_pivots([1,2,5,3,2,1],[5,4,3,4,5,6],2,2)
  self.assertEqual(p["highs"],[{"index":2,"value":5}]); self.assertEqual(p["lows"],[{"index":2,"value":3}])
 def test_bad_order(self):
  rows=[{"timestamp":"b","open":1,"high":2,"low":1,"close":1.5},{"timestamp":"a","open":1,"high":2,"low":1,"close":1.5}]
  with self.assertRaises(ValueError): calculate(rows)
if __name__=="__main__": unittest.main()
