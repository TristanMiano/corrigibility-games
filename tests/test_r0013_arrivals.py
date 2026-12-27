"""Endogenous competition for both workers and placements in 752–759."""

from fractions import Fraction as F
import unittest


def terms(t, expense=F(".01")):
    y = 1-t
    e = expense
    proposer = y*y/2-e*y+2*e*e/3
    responder = e*y/2-2*e*e/3
    a = F(".28")*proposer+F(".72")*responder
    v = F(".72")*proposer+F(".28")*responder-F(".1198")
    q = y-e
    return v, a, q, a+t*q


def check_root(t, cost, h, e):
    _, _, q, prod = terms(t, e)
    x = F(".05")*(5-cost+prod/2)/(1-F(".005")*q)
    slope = ((F("1.72")*(1-t)-1-F("1.08")*e+x)
             / (F(".72")*(1-t)-F(".58")*e))
    return prod-x*q-h*slope, x, prod-x*q


class Entry(unittest.TestCase):
    def test_no_stable_mix(self):
        h = F(".00001")
        self.assertLess(F(".05")*F("5.2904")/F(".99"), F(".268"))
        self.assertGreater(F(".14")*F(".6")**2*F(".432")*46, 1)
        self.assertLessEqual(F(".6")*F(".234")*46, F("6.46"))
        self.assertLess(F(2)*F(".86")/F(".72")+F("6.46"), 9)
        self.assertLess(11/F(".516"), 22)
        self.assertLess(2*F(".40")*22*h, F(".014")**2)
        t = F(".15")
        gap = F(".07")-F(".14")*t-F(".93")*t*t
        self.assertGreater(gap, F(".028"))
        self.assertGreater(gap, 3*h+F(".004") + F(".014"))

    def test_protection_and_authority(self):
        h = F(".00001")
        for cost in (F(0), F(".04")*h):
            self.assertLess(check_root(F(".12"), cost, h, 0)[0], 0)
            self.assertGreater(check_root(F(".16"), cost, h, 0)[0], 0)
        t = F(".16")
        gap = F(".07")-F(".14")*t-F(".93")*t*t
        self.assertGreater(gap-3*h-F(".004"), F(".019"))
        self.assertLess(3*h+F(".14")/8, F(".019"))
        self.assertGreater(F(".43")/(h/F(".36")+F(".72")), F(".59"))
        self.assertGreater(F(".59")/16, F(".03"))
        self.assertGreater(F(".3802")-F(".10")-2*h, F(".2402"))
        self.assertLess(F(".3802")-F(".32"), terms(t, 0)[0]-h)

    def test_approval_and_matching(self):
        e, h = F(".01"), F(".01")
        for cost in (F(0), F(".0034")):
            self.assertLess(check_root(F(".149"), cost, h, e)[0], F("-.00013"))
            self.assertGreater(check_root(F(".15"), cost, h, e)[0], F(".00043"))
        for cost in (F(0), F(".0004"), F(".0034")):
            lo, hi = F(".149"), F(".15")
            for _ in range(36):
                mid = (lo+hi)/2
                if check_root(mid, cost, h, e)[0] > 0:
                    hi = mid
                else:
                    lo = mid
            for t in (lo, hi):
                worker, owner, q, prod = terms(t, e)
                self.assertEqual(owner+worker+F(".1198"), (1-t)*q/2)
                self.assertTrue(F(".1353") < worker < F(".1361"))
                self.assertGreater(q*F(".72"), F(".6048"))
                self.assertGreater(terms(F(".132"))[0], worker+h)
                self.assertLess(terms(F(".146"))[0], worker+F(".30")*h)
                self.assertLess(terms(F(".17"))[0], worker-h)
                _, x, z = check_root(t, cost, h, e)
                self.assertGreater(x, t+e)
                self.assertGreater(z/2-cost, F(".0024"))
                self.assertGreater(z/2*F(".30")**2, F(".0005"))
        self.assertLess(F(".146")+F(".65")*terms(F(".146"))[1], F(".213"))
        self.assertGreater(terms(F(".132"))[3]-F(".004"), F(".2154"))

    def test_small_travel_brackets(self):
        e, h = F(".01"), F(".00001")
        for cost in (F(0), h*F(".04")):
            self.assertLess(check_root(F(".13"), cost, h, e)[0], F("-.002"))
            self.assertGreater(check_root(F(".14"), cost, h, e)[0], F(".0049"))
        self.assertGreater(terms(F(".13"))[3], F(".2184"))
        self.assertLess(terms(F(".13"))[1], F(".1067"))
        self.assertLess(F(".14")+3*h+F(".625")*(F(".1067")+3*h),
                        F(".2184")-F(".004"))
