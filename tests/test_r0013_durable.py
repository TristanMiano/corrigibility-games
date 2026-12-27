"""Rational checks for repeated use of a lesson and renewal choices."""

from fractions import Fraction as F
import unittest


def q(t):
    y = 1-t
    return y*max(F(0), (F(".125")*y*y-F(".11"))/F(".0196"))


def flow(t):
    return (F(".375")+F(".625")*t)*q(t)


def slope(t):
    # Derivative of B with respect to actual displacement.
    y = 1-t
    ratio = y*(F(".125")*y*y-F(".11"))/(F(".375")*y*y-F(".11"))
    return F(".375")+F(".625")*(t-ratio)


def pair(t, beta=F(".5")):
    return (1-beta)*q(t)+beta*q(0), (1-beta)*flow(t)+beta*flow(0)


def contact(beta=F(".5")):
    def gap(t):
        x, y = pair(t, beta)
        return y-slope(t)*x
    # Bracket the unique tangency in (413).
    lo, hi = F(0), F(".061")
    assert gap(lo) > 0 > gap(hi)
    for _ in range(60):
        mid = (lo+hi)/2
        if gap(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


LOW, HIGH = F(".02"), F(".045")
ALPHA, G = pair(LOW)
RHO, FEE, LAUNCH = F(".10"), F(".001"), F(".01")


class DurableLesson(unittest.TestCase):
    def test_activation(self):
        old_k, old_x = F(1), F(0)
        for i in range(1, 10):
            beta = F(i, 10)
            lo, hi = contact(beta)
            # q decreases, slope in t increases on the active interval.
            self.assertTrue(F(".375") < slope(lo) < slope(hi) < old_k)
            self.assertTrue(old_x < pair(hi, beta)[0] < pair(lo, beta)[0] < q(0))
            old_k, old_x = slope(lo), pair(lo, beta)[0]
            self.assertGreater(slope(0), F(".20"))
            self.assertLess(slope(hi), F(".50"))
            if i == 5:
                for t in (lo, hi):
                    self.assertTrue(F(".03554") < t < F(".03555"))
                    self.assertTrue(F(".38138") < slope(t) < F(".38139"))
                    self.assertTrue(F(".53696") < pair(t)[0] < F(".53697"))
                    self.assertGreater(slope(t)*q(0)-flow(0), F(".00488"))

    def test_waiting(self):
        self.assertEqual(q(LOW), F(".5025"))
        self.assertTrue(q(HIGH) < q(LOW) < q(0))
        for h, cutoff, old, new in (
            (F(0), ".001550", ".376990", ".329854"),
            (HIGH, ".002259", ".296202", ".346329"),
        ):
            x, y = pair(h)
            threshold = G+slope(LOW)*(x-ALPHA)-y
            self.assertGreater(threshold, FEE)
            actual = RHO+h*(1-ALPHA)+G-LAUNCH-FEE
            unedited = RHO+h*(1-x)+y-LAUNCH
            for a, b in zip((threshold, unedited, actual), (cutoff, old, new)):
                self.assertLess(abs(a-F(b)), F(".0000005"))
            self.assertGreater(actual, 0)
            if h:
                self.assertLess(x, ALPHA)
                self.assertGreater(actual, unedited)
                self.assertEqual(actual-unedited+FEE,
                                 (flow(LOW)-flow(h)-h*(q(LOW)-q(h)))/2)
                endpoint = flow(0)-y-slope(0)*(q(0)-x)
                stop = flow(0)-y-h*(q(0)-x)
                self.assertTrue(threshold < endpoint < stop)
                self.assertLess(abs(stop-F(".091349")), F(".0000005"))
            else:
                self.assertGreater(x, ALPHA)
                self.assertLess(actual, unedited)

    def test_infinite_sequences(self):
        for t in contact():
            x, _ = pair(t)
            prob = F(".25")/x
            self.assertLess(abs(prob-F(".46558")), F(".000005"))
            for alpha in (F(".25"), x/2):
                u = alpha/(x-alpha)
                self.assertTrue(0 < u <= 1)
                self.assertEqual(x*u/(1+u), alpha)
            # For a later bound, the activation dates zero and one suffice.
            alpha = F(".40")
            now = 2*alpha/x-1
            self.assertTrue(0 < now < 1)
            self.assertEqual(x*(now+(1-now)/2), alpha)
def cover_price(t):
    # (426) at beta=.5, t is the service weight above rho.
    return (flow(t)+(q(0)-q(t))*slope(t)-flow(0))/2


def inverse(z):
    lo, hi = F(0), F(".061")
    assert q(hi) < z < q(lo)
    for _ in range(55):
        mid = (lo+hi)/2
        if q(mid) > z:
            lo = mid
        else:
            hi = mid
    return lo, hi


class Protection(unittest.TestCase):
    def test_retention(self):
        self.assertLess(q(0)*(F(".375")-F(".0619")), F(".24"))
        self.assertGreater(F(".125")*F(".9381")**2, F(".11"))
        d2 = flow(0)-flow(LOW)-LOW*(q(0)-q(LOW))
        self.assertTrue(d2 < F(".30") < 9*d2)
        self.assertGreater(d2, F(".087"))
        for t in inverse(ALPHA):
            self.assertTrue(F(".009855") < t < F(".009857"))
            self.assertTrue(F(".000376") < cover_price(t) < F(".000377"))
            self.assertTrue(F(".000563") < flow(t)-F(".0002")-G < F(".000565"))
        self.assertGreater(F(".002"), cover_price(LOW))

    def test_partial_protection(self):
        t = F(".015")
        x, y = pair(t)
        k = cover_price(t)
        prob = (x-ALPHA)/(x-q(t))
        self.assertTrue(F(".32380") < prob < F(".32382"))
        self.assertTrue(F(".000872") < k < F(".000873"))
        self.assertEqual(prob*q(t)+(1-prob)*x, ALPHA)
        intercept = flow(t)-k-slope(t)*q(t)
        self.assertEqual(y-slope(t)*x, intercept)
        self.assertEqual(intercept+slope(t)*q(0), flow(0)+k)

    def test_price_reversal(self):
        left, right = F(".025"), F(".03")
        k = cover_price(left)
        self.assertGreater(k, cover_price(LOW))
        self.assertGreater(cover_price(LOW), F(".001"))
        self.assertLess(pair(left)[0], ALPHA)
        f = 2*cover_price(right)-k
        self.assertTrue(F(".004545") < f < F(".004546"))
        self.assertGreater(f, k)
        prob = (q(0)-ALPHA)/(q(0)-q(right))
        self.assertTrue(F(".33817") < prob < F(".33818"))
        gross = prob*(flow(right)-k-f)+(1-prob)*flow(0)
        self.assertEqual(gross, flow(0)-slope(right)*(q(0)-ALPHA))
        self.assertTrue(F(".23774") < gross < F(".23775"))
        self.assertLess(gross, G-F(".001"))
