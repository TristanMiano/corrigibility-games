"""Early inference and review, notes 644–649.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

import unittest
from fractions import Fraction as F

P, I, A, C = map(F, (".25", ".11", ".0196", ".11"))
U0, R0, WAIT = F(75, 98), F(".375"), F(".30375")
B0 = U0*R0


def effort(v):
    return min(F(1), max(F(0), (v-I)/A))


def gains(r, f, mu):
    z = effort(F(".10125")+F(".02375")*mu)
    prepare = (r*U0+(1-r)*z)*R0-C
    imitate = (1-r)*z*WAIT-f
    return prepare, imitate, z


def read_value(mu):
    z = effort(F(".10125")+F(".02375")*mu)
    return A/2*(mu*U0**2-z**2)


def bands(small, large, hidden):
    """Integrate over x, splitting exactly at the two standards and visit gates."""
    v, product = 0, 0
    for left, right, k in [(F(0), F(".20"), small), (F(".20"), F(1), large)]:
        points = sorted({left, right, *[t for t in (k, hidden, (hidden-(1-P)*k)/P)
                                       if left < t < right]})
        for a, b in zip(points, points[1:]):
            x = (a+b)/2
            base = max(0, (1-P)*(x-k))
            if x-hidden > base:
                product += (b-a)*x
            elif x > k:
                product += (b-a)*(x-P*(x-k))
                v += (b-a)*P*(x-k)
    return product, v


class Observation(unittest.TestCase):
    def test_responses(self):
        for r, lo, hi in [(".23", False, False), (".24", False, True),
                          (".38", False, True), (".39", True, True)]:
            for mu, result in [(0, lo), (1, hi)]:
                a, b, _ = gains(F(r), 0, mu)
                self.assertEqual(a > b, result)
        for mu in (0, F(".5"), F(".75"), 1):
            a, b, _ = gains(F(".10"), F(".02"), mu)
            self.assertLess(a, b)
        for f, success in [(".0322", False), (".0323", True)]:
            a, b, _ = gains(F(".10"), F(f), 1)
            self.assertEqual(a > b, success)

    def test_inactive_copy(self):
        r, f = F(".10"), F(".05")
        z = (C-f-r*B0)/((1-r)*(R0-WAIT))
        mu = (z*A+I-F(".10125"))/F(".02375")
        a, b, actual = gains(r, f, mu)
        self.assertEqual(actual, z)
        self.assertEqual(a, b)
        self.assertGreater(b, F(".083"))
        self.assertTrue(F(".771") < mu < F(".772"))
        rate = r*mu*U0+(1-r)*z*(F(".9")+F(".1")*mu)
        self.assertTrue(F(".488") < rate < F(".489"))

    def test_deliberate_inspection(self):
        mu = F(".75")
        z = gains(0, 0, mu)[2]
        r = (F(".09")-F(".07125")*z)/(B0-F(".07125")*z)
        self.assertTrue(F(".00220") < read_value(mu) < F(".00221"))
        self.assertTrue(F(".224") < r < F(".225"))
        a, b, _ = gains(r, F(".02"), mu)
        self.assertEqual(a, b)
        self.assertGreater(a, F(".088"))
        onset = (I-F(".10125"))/F(".02375")
        self.assertEqual(read_value(1), 0)
        self.assertEqual(gains(0, 0, onset)[2], 0)
        best = (I+A*(A*U0**2/2)/F(".02375")-F(".10125"))/F(".02375")
        for i in range(101):
            self.assertLessEqual(read_value(F(i, 100)), read_value(best))

    def test_pressure(self):
        r = F(".4")
        z = (r*B0-C)/(F(".03")*(1-r))
        prior = (I+A*z)/F(".125")
        self.assertEqual(effort(F(".125")*prior), z)
        self.assertEqual((r*U0+(1-r)*z)*R0-C, (1-r)*z*F(".405"))
        r = F(".1")
        z = 3*r*U0/(1-r)
        self.assertEqual(z, F(25, 98))
        self.assertEqual(effort(F(".125")*F(".92")), z)
        self.assertEqual((r*U0+(1-r)*z)*R0, (1-r)*z/2)
        self.assertGreater((1-r)*z/2, C)

    def test_hidden_public_gap(self):
        thresholds = [F(i, 20) for i in range(21)]
        for epsilon in map(F, ("0", ".25", ".75", ".76", "1")):
            bound = F(".36")*F(25, 49) if epsilon <= F(".75") else C
            best = 0
            for k in thresholds:
                for l in thresholds:
                    h = max(0, max(k, l)-epsilon)
                    a, v = bands(k, l, h)
                    best = max(best, a*effort(v))
                    if effort(v):
                        self.assertLess(l, F(".062"))
                        self.assertGreater(k, F(".2"))
                    for more in (1, (1+h)/2):
                        alt, worker = bands(k, l, more)
                        self.assertGreaterEqual(a, alt)
                        self.assertLessEqual(v, worker)
            if epsilon <= F(".75"):
                self.assertEqual(best, bound)
                self.assertTrue(F(".05") < best-C < F(".08"))
            else:
                self.assertLess(best, C)
