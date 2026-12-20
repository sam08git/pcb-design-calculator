import unittest
from calculator import trace
class Tests(unittest.TestCase):
    def test_example(self): self.assertAlmostEqual(trace(100,1,35,1)['resistance_ohm'],0.048)
    def test_zero(self): self.assertEqual(trace(100,1,35,0)['power_w'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): trace(1,0,35,1)
