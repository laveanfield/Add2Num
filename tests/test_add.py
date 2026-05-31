import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import unittest
from my_big_number import MyBigNumber

class UnitTest(unittest.TestCase):
    def setUp(self):
        self.calc = MyBigNumber()

    def test_sum0(self):
        self.assertEqual(self.calc.sum("1234", "897"), "2131")

    def test_sum1(self):
        self.assertEqual(self.calc.sum("123", "456"), "579")

    def test_sum2(self):
        self.assertEqual(self.calc.sum("9999", "1"), "10000")

    def test_sum3(self):
        self.assertEqual(self.calc.sum("1", "9999"), "10000")

    def test_sum4(self):
        self.assertEqual(self.calc.sum("12345", "0"), "12345")
    
    def test_sum5(self):
        a = "9" * 100
        b = "1"
        expected = "1" + "0" * 100
        self.assertEqual(self.calc.sum(a, b), expected)

if __name__ == "__main__":
    unittest.main(verbosity=2)