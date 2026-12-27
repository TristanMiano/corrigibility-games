"""Rational enclosures of the review and teaching cutoffs in 727–731."""

import unittest
from fractions import Fraction as F


def solve(f, left, right):
    first = f(left)
    if not first*f(right) < 0:
        raise ValueError("Root is not bracketed")
    for _ in range(55):
        mid = (left+right)/2
        if f(mid)*first > 0:
            left = mid
        else:
            right = mid
    return left, right


def effort(j):
    return (F(".125")*(1-j)**2-F(".11"))/F(".0196")


def profit(j):
    return F(".0098")*effort(j)**2


def q(j):
    return (1-j)*effort(j)


def rent(j):
    return F(".375")+F(".625")*j


def product(j):
    return q(j)*rent(j)


def slope(j):
    return rent(j)-F(".625")*q(j)*F(".0196")/(F(".375")*(1-j)**2-F(".11"))


def d1(j):
    return product(j)-slope(j)*q(j)


def d2(j):
    return product(0)-product(j)-j*(q(0)-q(j))


def retained(delta):
    return solve(lambda j: d2(j)-delta, F(0), TARGET)


def tangent(j, k, delta):
    return product(j)+slope(j)*(q(k)-q(j))-product(k)-delta


TARGET = F(".02")
ALPHA = q(TARGET)
BASE = ALPHA+product(TARGET)-F(".01")


class Review(unittest.TestCase):
    def test_pure(self):
        self.assertEqual(ALPHA, F(".5025"))
        self.assertEqual(BASE, F(".68721875"))
        self.assertEqual(slope(0), F(18, 53))
        self.assertEqual(slope(TARGET), F(36311, 100060))
        self.assertEqual(d1(TARGET), F(1979649, 160096000))
        self.assertEqual(d2(TARGET), F(682197, 7840000))
        self.assertTrue(F(".01") < d1(TARGET) < F(".03") < d2(TARGET) < F(".10"))
        self.assertGreater(d2(F(".002")), F(".00673"))

    def test_two_cutoffs(self):
        for z, sign in ((".00290", 1), (".00291", -1)):
            delta = F(z)
            for k in retained(delta):
                self.assertGreater(sign*tangent(TARGET, k, delta), 0)
        for z, sign in ((".00672", 1), (".00673", -1)):
            delta = F(z)
            for j in solve(lambda j: d1(j)-delta, TARGET, F(".06")):
                for k in retained(delta):
                    self.assertGreater(sign*(slope(j)-rent(k)), 0)

    def test_partial(self):
        delta = F(".005")
        k0, k1 = retained(delta)
        # Tangent excess grows in j, falls in k, in this range.
        j0 = solve(lambda j: tangent(j, k0, delta), TARGET, F(".04"))[0]
        j1 = solve(lambda j: tangent(j, k1, delta), TARGET, F(".04"))[1]
        self.assertGreater(d1(j1), delta)
        v0, v1, y0, y1 = map(q, (k1, k0, j1, j0))
        m0, m1 = (v0-ALPHA)/(v0-y0), (v1-ALPHA)/(v1-y1)
        self.assertTrue(F(".7504245") < m0 < m1 < F(".7504255"))
        self.assertTrue(F(".419995") < y0 < y1 < F(".420005"))
        self.assertTrue(F(".750555") < v0 < v1 < F(".750565"))
        lo = ALPHA+product(k1)+slope(j1)*(ALPHA-v1)-F(".01")
        hi = ALPHA+product(k0)+slope(j0)*(ALPHA-v0)-F(".01")
        self.assertTrue(F(".6825385") < lo < hi < F(".6825395"))
        g0 = m0*profit(j1)+(1-m1)*profit(k1)-profit(TARGET)
        g1 = m1*profit(j0)+(1-m0)*profit(k0)-profit(TARGET)
        self.assertTrue(F(".0001731") < g0 < g1 < F(".0001733"))
        self.assertTrue(BASE-lo-g0 < F(".0046") < BASE-hi)

    def test_retained(self):
        for amount, value in ((".01", ".681625"), (".03", ".683026")):
            for k in retained(F(amount)):
                score = ALPHA*(1+rent(k))-F(".01")
                self.assertLess(abs(score-F(value)), F(".0000005"))
                if amount == ".01":
                    g = ALPHA*profit(k)/q(k)-profit(TARGET)
                    self.assertTrue(F(".0010626") < g < F(".0010628"))
                    self.assertTrue(BASE-score-g < F(".005") < BASE-score)

    def test_mandate(self):
        derivative = lambda u: ALPHA**2/(2*u*u)-F(".11")-F(".0392")*u
        lo, hi = solve(derivative, F(".928"), F(".929"))
        value_lo = 2*ALPHA-ALPHA**2/(2*lo)-hi*(F(".11")+F(".0196")*hi)
        value_hi = 2*ALPHA-ALPHA**2/(2*hi)-lo*(F(".11")+F(".0196")*lo)
        self.assertGreater(value_lo-F(".066"), F(".68398"))
        self.assertLess(value_hi-F(".070"), F(".68162"))
        for s in (F(".0046"), F(".005")):
            self.assertLess(BASE-s, value_lo-F(".066"))
