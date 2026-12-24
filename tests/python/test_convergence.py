import math
import unittest
from python.main import integrate


class ConvergenceTests(unittest.TestCase):
    def test_against_exact_solution(self):
        exact = math.exp(-2)
        for method, expected in (("Euler", 1), ("RK4", 4)):
            e1 = abs(integrate(method, 40) - exact)
            e2 = abs(integrate(method, 80) - exact)
            self.assertAlmostEqual(math.log2(e1/e2), expected, delta=.2)
            self.assertLess(e2, e1)
