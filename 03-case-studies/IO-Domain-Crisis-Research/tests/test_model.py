import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from risk_model import *
from validation import audit
class ModelTests(unittest.TestCase):
 def test_one(self): self.assertAlmostEqual(one_off(.2,5),1)
 def test_recurring(self): self.assertEqual(recurring(5,2,3),30)
 def test_conditional(self): self.assertAlmostEqual(conditional(.2,.3,10),.6)
 def test_bounds(self):
  with self.assertRaises(ValueError): one_off(1.1,2)
 def test_credit(self):
  self.assertAlmostEqual(credit(.1,'B','planned'),.82)
  self.assertEqual(credit(1.5,'D','planned'),1.5)
 def test_tail(self): self.assertEqual(rating(.01,True),'Moderate')
 def test_gate(self): self.assertEqual(gate(['PASS','UNKNOWN']),'UNKNOWN')
 def test_missing(self): self.assertTrue(all(r['status']=='BLOCKED' for r in audit()))
