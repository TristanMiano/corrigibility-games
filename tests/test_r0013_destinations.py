"""Rational checks for 659–665 on endogenous destination choice.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest


K = F(".01")
A = F(".137214")
SETUP = F(".014")


def v(t):
    return F(".36")*(1-t)**2-F(".1198")


def product(t):
    return (1-t)*(1-F(".86")*(1-t))


def rho(t):
    y = 1-t
    return (F("1.72")*y-1)/(F(".72")*y*product(t))


def demand(t, rival, h):
    return max(0, min(1, v(t)/h, (h+v(t)-rival)/(2*h)))


def advantage(t, rival, h):
    return product(t)*demand(t, rival, h) - A*demand(K, rival, h) - SETUP


class Destination(unittest.TestCase):
    def test_turning_points(self):
        for power, a, b in ((1, ".060", ".061"), (F(".5"), ".140", ".142")):
            self.assertGreater(rho(F(a))*v(F(a)), power)
            self.assertLess(rho(F(b))*v(F(b)), power)
        self.assertGreater(v(F(".142")), F(".145"))
        self.assertEqual(v(K), F(".233036"))
        self.assertEqual(rho(0), 1/F(".14"))
        self.assertEqual(product(K)-A, K*(1-K))

    def test_uniform_margins(self):
        hard, keep, soft = map(F, (".348", ".14", ".01"))
        for x in (F(".145"), v(0)):
            self.assertGreater(advantage(F(".10"), x, hard), F(".00045"))
        self.assertTrue(v(F(".097")) < hard/2 < v(F(".096")))
        self.assertTrue(F(".526")*product(K)-SETUP < F(".474")*A)
        self.assertTrue(F(".474") < demand(K, v(0), keep))
        self.assertTrue(demand(0, v(K), keep) < F(".526"))
        self.assertTrue(1/(soft+v(0)-v(K)) > rho(0))
        for x in (v(K), v(0)):
            self.assertGreater(advantage(0, x, soft), F(".036"))
        self.assertLess(product(0)/2-SETUP, A/2)

    def test_overlap(self):
        h = F(".3")
        self.assertTrue(v(F(".135")) < h/2 < v(F(".134")))
        self.assertTrue(product(F(".134"))/2-SETUP > F(".0965"))
        self.assertLess(A*demand(K, h/2, h), F(".088"))
        for t, sign in ((F(".099"), True), (F(".10"), False)):
            self.assertEqual(rho(t)*(h+v(t)-v(K)) > 1, sign)
        top = product(F(".10"))*demand(F(".099"), v(K), h)
        self.assertLess(top, F(".0812"))
        self.assertLess(top-SETUP, A/2)
        for t, sign in ((F(".105"), False), (F(".110"), True)):
            w = h+v(t)-1/rho(t)
            pi = (v(K)-w)/(v(K)-v(t))
            self.assertTrue(0 < pi < 1)
            mixed = pi*advantage(t, v(t), h)+(1-pi)*advantage(t, v(K), h)
            self.assertEqual(mixed, advantage(t, w, h))
            self.assertEqual(mixed > 0, sign)
            self.assertGreater(abs(mixed), F(".00059" if sign else ".00046"))

    def test_control_and_coalition(self):
        h = F(".01")
        # Invert the prospective worker utility at the furthest
        # site. Product increases on this interval in the threshold.
        lo, hi = F(".39953"), F(".39954")
        self.assertTrue(v(lo) > h > v(hi))
        self.assertTrue(F(".29038") < product(lo) < product(hi) < F(".29039"))
        self.assertTrue(rho(lo)*product(lo) < F(".08"))
        peak = product(F(".4"))
        reserve = peak-K*F(".6")
        both = peak-2*SETUP
        self.assertEqual(both, F(".2624"))
        self.assertEqual(reserve, F(".2844"))
        self.assertTrue(reserve+(peak-reserve)*v(F(".4"))/h < product(lo))
        full = (1-K)**2/2-F(".1198")-h/4
        self.assertEqual(full, A+v(K)-h/4)
        self.assertEqual(full, F(".36775"))
        for bh in (product(lo), product(hi)):
            for fee, winner in ((F(".006"), 0), (F(".010"), 1), (F(".015"), 2)):
                values = (reserve-2*fee, bh-SETUP-fee, both)
                self.assertEqual(values.index(max(values)), winner)
            hybrid = bh-SETUP-F(".01")
            third = full-hybrid-h/2
            self.assertTrue(F(".096") < third < F(".097"))
            paying = v(K)-h/4-F(".05")-h/2
            self.assertEqual(paying, F(".175536"))
            self.assertEqual(A+paying-hybrid, third-F(".05"))
