"""Founding participation, conditional protection and dispatch in 667–680 and 760–763.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest


B, R, INPUT, D, OUTSIDE = map(F, (".25", "1.6", ".5", ".4", "1.052"))
P, Z, THETA, BIG = map(F, (".5", ".35", ".2", "4"))
M = R-1
ELL = (Z-P*M)/(1-P)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def forms(bundle, price, slack):
    x, y = bundle
    a, b = price
    return [(a+t*y, b-t*x) for t in (-slack, slack)]


def effort(z):
    return min(F(1), max(F(0), (z-F(".1"))/F(".4")))


def worker(z, true=None):
    u = effort(z)
    return u*(z if true is None else true)-F(".1")*u-F(".2")*u*u


def objective(x, y, w, theta=THETA, cap=BIG, weight=0):
    z = w-INPUT
    ratio = min((x-1)/GAIN, y/SERVICE, max(0, z)/ELL)
    return min(1+cap*(x-1), x+B*y+theta*ratio)-weight*max(0, -z)


SERVICE = D/(effort(Z)*(1-P))
GAIN = M-ELL-B*SERVICE
TOP = 1+effort(Z)*(M-Z)-B*D


class Protection(unittest.TestCase):
    def test_against_two_budgets(self):
        cost = R-Z/P
        scale = effort(Z)*(R-Z)/cost
        old = (F(1), F(0))
        second = (cost-B*D/scale, D/scale)
        self.assertEqual(second, (F(".7848"), F(".4608")))
        pairs = [(old, (1, 1)), (second, (1/cost, B/cost))]
        planes = []
        for (bundle, prices), alt in zip(pairs, reversed(pairs)):
            for form in forms(bundle, prices, F(".01")):
                self.assertGreater(min(form), 0)
                self.assertEqual(dot(bundle, form), 1)
                self.assertGreater(dot(alt[0], form), 1)
                planes.append(form)
        for (x, y), prices in pairs:
            for delta in (F("-.005"), F(".005")):
                dev = x+delta*prices[1], y-delta*prices[0]
                if min(dev) >= 0:
                    self.assertEqual(dot(dev, prices), 1)
                    self.assertLess(min(dot(dev, v) for v in planes), 1)
        i, j = second
        self.assertEqual(i*R/cost, F("1.3952"))
        self.assertEqual(1-effort(Z)+scale*i, TOP)
        self.assertEqual(j*scale, D)
        self.assertTrue(1+F(".15")-B*D < OUTSIDE < TOP)

    def test_protection_versus_downside(self):
        for iz in range(0, 801):
            z = F(iz, 1000)
            u = effort(z)
            gross = u*(M-z)
            self.assertLessEqual(gross, TOP-1+B*D)
            guarded = gross-(1-u)*max(0, z/P-M)
            risk = gross-u*F(".5")*max(0, z-P*M)
            self.assertLessEqual(max(guarded, risk), F(".15"))
        self.assertEqual(effort(F(".5")), 1)
        self.assertEqual((2-F(".5"))/F(".75"), 2)
        self.assertEqual(2*F(2, 3)+B*2*F(1, 3), 1+F(".5"))

    def test_interests_and_envelopes(self):
        self.assertEqual((ELL, GAIN, SERVICE), (F(".1"), F(".18"), F("1.28")))
        good = 1+GAIN, SERVICE, INPUT+ELL
        unsecured = R+INPUT, 0, 0
        self.assertEqual(objective(*good), F("1.7"))
        self.assertEqual(objective(*unsecured), F("2.1"))
        self.assertEqual(objective(*unsecured, weight=1), R)
        self.assertEqual(objective(1, 0, M+INPUT), 1)
        cutoff = 1-(THETA-ELL)/INPUT
        self.assertEqual(objective(*unsecured, weight=cutoff), objective(*good))
        self.assertEqual(objective(*good, cap=8, theta=F(".8")), F("2.3"))
        p_bad = ELL/(ELL+INPUT)
        self.assertEqual(p_bad, F(1, 6))
        self.assertEqual(-p_bad*INPUT+(1-p_bad)*ELL, 0)
        self.assertEqual(p_bad*objective(*unsecured)+(1-p_bad)*objective(*good),
                         R+INPUT*THETA/(INPUT+ELL))
        for k in range(-50, 161):
            z = F(k, 100)
            peak = min((M-z)/(M-ELL), max(0, z)/ELL)
            bound = R-z+THETA*peak
            chord = R+INPUT-(1-THETA/(INPUT+ELL))*(z+INPUT)
            self.assertLessEqual(bound, chord)
            self.assertLessEqual(bound-max(0, -z), objective(*good))
            if ELL <= z <= M:
                scale = (M-z)/(M-ELL)
                payoff = objective(1+scale*GAIN, scale*SERVICE, INPUT+z)
                self.assertEqual(payoff, bound)
                self.assertGreaterEqual(payoff, 1)

    def test_dispatch_and_authority(self):
        self.assertEqual(worker(Z)-worker(ELL), F(".078125"))
        self.assertEqual(worker((Z+M)/2)-worker(Z), F(".09765625"))
        for z in (F(".30"), F(".38")):
            self.assertGreater(worker((z+M)/2)-worker(z), F(".09"))
        self.assertLess(worker(F(".368"))-F(".05"), F(".04"))
        self.assertEqual(F(".368")-P*M, (1-P)*F(".136"))
        self.assertTrue(F("1.05544") < TOP-F(".0005"))
        self.assertEqual(1+effort(F(".368"))*(M-F(".368"))-B*D, F("1.05544"))

    def test_voluntary_release_cost(self):
        for i in range(10, 61):
            h = F(i, 100)
            v = P*(M-h)
            self.assertLessEqual(worker(v, v+h), F(1, 15))
        h = F(2, 15)
        v = P*(M-h)
        self.assertEqual(effort(v), F(1, 3))
        self.assertEqual(worker(v, v+h)-F(".01"), F(17, 300))
        self.assertTrue(F(".02") < worker(Z)-F(17, 300) < F(".05"))
        self.assertEqual(worker(F(".22"), F(".38"))-F(".01"), F(".056"))


class BareOptima(unittest.TestCase):
    def test_diameter_boundary(self):
        for k, lo, hi in [(".05", ".1096", ".1097"), (".09", ".0165", ".0166")]:
            for b, sign in [(F(lo), 1), (F(hi), -1)]:
                debt = worker((M+Z-b)/2)-F(k)-worker(Z)
                self.assertGreater(sign*debt, 0)
        self.assertEqual(worker(F(".19"), F(".41"))-F(".01"), F(".049625"))
        self.assertEqual(worker(F(".475"))-F(".10"), F(".07578125"))
        self.assertLess(worker(F(".355"))-worker(Z), F(".0032"))
        self.assertLess(F(".41")**2/F("2.4")-F(".01"), worker(Z))

    def test_mixed_dispatch(self):
        j = M+F("1.35")/F("150.5")
        fallback = 1+F(27, 32)*(F("2.6")-1)

        def holder(x, y, w):
            return (x+B*y+w-150*max(1-x, 0)-max(INPUT-w, 0)
                    +INPUT-max(w-INPUT-ELL, F(0))/2)

        self.assertTrue(M < j < F(".61"))
        self.assertEqual(holder(1, 0, INPUT+M), fallback)
        self.assertEqual(holder(R-j, 0, INPUT+j), 1)
        self.assertEqual(holder(1+GAIN, SERVICE, INPUT+ELL), F("2.6"))
        for i in range(-50, 161):
            z = F(i, 100)
            v = holder(R-z, 0, INPUT+z)
            self.assertLessEqual(v, F("2.6")-P*(z-ELL)-150*max(z-M, 0))
            self.assertEqual(v == F("2.6"), 0 <= z <= ELL)
