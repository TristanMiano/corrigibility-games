"""E15 finite investment, pricing and errors in a stock target, 931–939.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from math import sqrt
import unittest


def quintic(x):
    z = max(0, min(1, x))
    return 1-10*z**3+15*z**4-6*z**5


class Stocks(unittest.TestCase):
    def test_critical_investment(self):
        # Numerical comparison uses the asymptotic deposit directly.
        B, u = 9/80, 7/5
        s = (u**-.5-1)/B
        predicted = (sqrt(u)-1)**2/B
        for n in (50, 200, 2000):
            e = 4/3+s/n
            z, slope = e+2, 1
            for _ in range(n):
                y = 5+z/2
                z = sqrt(y*y-100/3)
                self.assertGreater(z, y-4)
                slope *= y/(2*z)
            gain = z-2-0.3*((1+e)**2-1)
            self.assertGreater(gain, 0)
            self.assertLess(abs(slope-u), 0.3/n)
            self.assertLess(abs(n*gain-predicted), 0.7/n)

    def test_residual_margin(self):
        self.assertLess(sqrt(8)+3/4, 11/3)
        self.assertGreater((11/3-sqrt(8))**2/12, 1/20)
        # No residual output in the active tail. Compare the recursive
        # shortfall bound with the strict gap at the exceptional date.
        d = 1e-24
        B = 0
        for j in (2, 1):
            z = sqrt(6*(2**j)*d)+B/2
            B = z+sqrt(12*z)
        self.assertLess(sqrt(6*d)+B/2, 11/3-sqrt(8)-3/4)

    def test_lottery(self):
        # The strict incentive arises prior to observing a random arm.
        a, b, d = F(3, 5), F(4, 5), F(1, 20)
        R, U, E, q = F(3), 1, F(3, 19), d/a
        M = R/(1-d*a)
        h, K = M*b, M*a
        gap = U-E+d*K
        self.assertGreater(gap, U*q)
        self.assertTrue(h < (R-gap)/b < R)
        self.assertEqual(quintic(2*(gap+E-d*K)-1), 0)
        price = h/M
        benefit = (1-price)*quintic(1-2*d*(M-K))
        self.assertGreater(benefit, 0)
        self.assertLess((1-price)*M, K)

    def test_fee_lower_order(self):
        a, b = F(3, 5), F(4, 5)
        asymptote = (1-b)*10*(2*3*(1-a))**3
        for k in (50, 200, 500, 5000):
            d = F(1, k)
            M = 3/(1-d*a)
            value = (1-b)*quintic(1-2*d*M*(1-a))
            self.assertLess(abs(value/d**3-asymptote), 100*d)
