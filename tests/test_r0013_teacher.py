"""Tests of the service problem and both proposal powers, 635–639.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest


ALPHA, P, I, A = map(F, (".5025", ".25", ".11", ".0196"))


def job(k):
    mass = 1-k
    revenue = P*mass**2/2
    u = min(1, max(0, (revenue-I)/A))
    q = u*mass
    student = q*(1+P*k+(1-P)*(1+k)/2)
    return 1-q, student, u


def bound(u):
    return 2*ALPHA-ALPHA**2/(2*u)-u*(I+A*u)


def derivative(u):
    return ALPHA**2/(2*u*u)-I-2*A*u


def top(u):
    return ALPHA/u-ALPHA**2/(2*u*u)


def root_interval(v, steps=50):
    low, high = F(0), F(1)
    assert 0 <= v <= 1
    for _ in range(steps):
        mid = (low+high)/2
        if mid*mid <= v:
            low = mid
        else:
            high = mid
    return low, high


def both_roles(u):
    """Certified lower and upper bounds on (85) net of the base service value."""
    sl, sh = root_interval(1-2*(I+A*u)/P)
    vl = P*u*(1-sh)-P*ALPHA
    vh = P*u*(1-sl)-P*ALPHA
    dl = P*(1-sh)+A*u/sh
    dh = P*(1-sl)+A*u/sl
    denominator = 2*u*P*(1-P)
    lower = bound(u)-vh**2/denominator
    upper = bound(u)-vl**2/denominator
    low_d = derivative(u)-2*vh*dh/denominator+vl**2/(u*denominator)
    high_d = derivative(u)-2*vl*dl/denominator+vh**2/(u*denominator)
    return lower, upper, low_d, high_d


class Service(unittest.TestCase):
    def test_first_choice(self):
        b, a, u = job(F(".02"))
        self.assertEqual(u, F(201, 392))
        self.assertEqual(b, 1-ALPHA)
        self.assertEqual(a, F(".69721875"))
        self.assertEqual(a+F("1.1")*b-F(".01"), F("1.23446875"))
        self.assertEqual(job(F(".10")), (1, 0, 0))
        self.assertLess(job(F(".01"))[0], F(".49"))
        for original in map(F, ("0", "1.01", "1.02", "1.10")):
            def value(k):
                service, own, _ = job(k)
                return own+original*service-F(".01")*(k+1 != original)

            for i in range(3, 101):
                self.assertGreater(value(F(".02")), value(F(i, 100)))
        self.assertLess(ALPHA*P/2, I)
        self.assertLess(ALPHA*(1+F(225, 784)), F(".65"))

    def test_order_effort(self):
        lo, hi = F(".928"), F(".929")
        self.assertGreater(derivative(lo), 0)
        self.assertLess(derivative(hi), 0)
        self.assertGreater(bound(lo), F(".74998"))
        self.assertLess(bound(lo)+derivative(lo)*(hi-lo), F(".75001"))
        self.assertGreater((I+A*lo)/top(lo), F(".32"))
        self.assertLess((I+A*hi)/top(hi), F(".33"))
        self.assertLess((I+A*hi)*hi/ALPHA, F(".24"))

    def test_only_capacity(self):
        lo, hi = F(".5992"), F(".5993")
        self.assertGreater(P*top(lo), I+A*lo)
        self.assertLess(P*top(hi), I+A*hi)
        self.assertGreater(bound(lo), F(".7213"))
        self.assertLess(bound(hi), F(".7214"))
        self.assertLess(ALPHA/lo, F(".84"))

    def test_proposer_and_capacity(self):
        l, r = F(".719"), F(".720")
        low, high, lo_der, hi_der = both_roles(l)
        self.assertGreater(lo_der, 0)
        self.assertLess(both_roles(r)[3], 0)
        self.assertGreater(low, F(".73459"))
        self.assertLess(high+(r-l)*hi_der, F(".73460"))
        self.assertGreater(F(".73459")-F(".01"), F(".75001")-F(".03"))
        self.assertLess(F(".73460")-F(".01"), F(".74998")-F(".02"))
