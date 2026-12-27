"""Rational checks for service threats, anticipating war and three votes, 640–643.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

import unittest
from fractions import Fraction as F

P, I, A, J = map(F, (".25", ".11", ".0196", ".4975"))
ALPHA = 1-J


def demand(k, z=F(1)):
    q = (1-k)*max(0, (z*P*(1-k)**2/2-I)/A)
    return z*q


def threshold_bounds(r):
    """Bracket the weak-branch standard at the original teacher vote."""
    d = (ALPHA+r)/(1-r)
    lo, hi = F(0), F(".03")
    assert demand(lo) > d > demand(hi)
    for _ in range(50):
        m = (lo+hi)/2
        if demand(m) >= d:
            lo = m
        else:
            hi = m
    return lo, hi


def marginal_bounds(r, pi=F(".1")):
    lo, hi = threshold_bounds(r)
    d = (ALPHA+r)/(1-r)
    # -q' positive and decreasing, so both products bound independently.
    small = (F(".375")*(1-hi)**2-I)/A
    large = (F(".375")*(1-lo)**2-I)/A
    s_lo = F("1.375")+F(".625")*(lo-d/small)
    s_hi = F("1.375")+F(".625")*(hi-d/large)
    return (pi*(7+F(".625")*d*d/large-s_hi),
            pi*(7+F(".625")*d*d/small-s_lo))


class Conflict(unittest.TestCase):
    def test_strength(self):
        self.assertEqual(24*F(7, 12)-12, 2)
        self.assertEqual(24*F(5, 24)-12, -7)
        self.assertLess(2-7*F(".30"), 0)
        self.assertGreater(demand(0, F(".97")), ALPHA)
        self.assertLess(demand(0, F(".96")), ALPHA)
        self.assertGreater(F("1.375")*demand(0, F(".882")), F(".01"))
        self.assertLess(F("1.375")*demand(0, F(".881")), F(".01"))
        self.assertEqual(demand(0, F(".88")), 0)
        self.assertLess(F(".6")-F(".11"), J)
        self.assertGreater(F(".6")-F(".05"), J)

    def test_selected_combat(self):
        def payoff(pi, k):
            return (ALPHA+pi)*(F("1.375")+F(".625")*k)-7*pi-F(".01")

        for pi in map(F, (".04", ".05", ".10", ".12", ".13")):
            lo, hi = threshold_bounds(pi)
            for k in [lo, hi]:
                result = payoff(pi, k)
                self.assertEqual(result > 0, pi < F(".13"))
                if pi == F(".1"):
                    self.assertLess(F(".00716"), k)
                    self.assertLess(k, F(".00717"))
                    self.assertTrue(F(".121") < result < F(".122"))
        self.assertGreater(F(".87")*F(".625")*ALPHA**2*A/F(".265"), F(".01"))

    def test_price_thresholds(self):
        for risk, left, right in [
            ("0", ".5649", ".5650"), (".04", ".5658", ".5660"),
            (".05", ".5660", ".5661"), (".10", ".5673", ".5674"),
        ]:
            low, high = marginal_bounds(F(risk))
            self.assertGreater(low, F(left))
            self.assertLess(high, F(right))

    def test_all_participants(self):
        u = F(75, 98)
        profit = A*u*u/2
        total = 1+u/2-I*u-profit
        self.assertTrue(F("1.29") < total < F("1.30"))
        self.assertGreater(total-J-F(".60"), F(".19"))
        self.assertGreater(F(".98")*total-J-F(".24"), F(".52"))
        for pi, fee, guard in [(".10", ".60", True), (".02", ".60", False),
                               (".02", ".20", True)]:
            pi, fee = map(F, (pi, fee))
            self.assertEqual(fee < pi*(total+12), guard)
            r = 0 if guard else pi
            pay_b, pay_c = J-2*r, 7*r-(1-r)*profit
            physical = (1-r)*(1+(1-P)*u/2)-7*r
            net = physical-pay_b-pay_c-(fee if guard else 0)
            self.assertEqual(net, total-J-fee+r*(fee/pi-total-12))
        self.assertGreater(F("1.3802")-F(".05"), total)
        self.assertLess(F("1.3802")-F(".10"), total)
