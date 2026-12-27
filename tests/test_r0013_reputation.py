"""Rational checks of public continuations and conditional protection, 732–746."""

from fractions import Fraction as F
import unittest


def effort(t, p):
    return min(F(1), max(0, (p*t*t/2-F(".11"))/F(".0196")))


def value(t, p):
    return effort(t, p)*(F(".5")-p*t*(1-F(t)/2))


P, S, BETA = F(".72"), F(".60"), F(".80")
BEST = value(S, P)
PRODUCT = F(".5")-P*S*S/2
PENALTY = PRODUCT-BEST


class Reputation(unittest.TestCase):
    def test_unavoidable_interruption(self):
        lam = BETA/(1-BETA)
        self.assertEqual(P*S*S/2, F(".1296"))
        self.assertEqual(BEST, F(".1976"))
        self.assertGreater(lam*BEST, P)
        self.assertLess(lam*value(1, P), P)
        low = (1-BETA)*(value(1, P)+P)
        self.assertEqual(low, F(".172"))
        cut = F(".55")
        self.assertEqual(effort(cut, P), 0)
        self.assertGreater(P*cut, BEST)
        self.assertGreater(low+P*cut/lam, BEST)
        continuation = 1-P*S/(lam*BEST)
        self.assertTrue(BETA**4 < continuation < BETA**3)
        p3 = (continuation-BETA**4)/(BETA**3-BETA**4)
        active = BEST/(1-BETA)
        flag = active*(p3*BETA**3+(1-p3)*BETA**4)
        self.assertEqual(BETA*(active-flag), P*S)
        self.assertEqual(active, PRODUCT+BETA*(S*active+(1-S)*flag))

    def test_active_recovery(self):
        p, lam = F(".95"), 20
        low = (value(1, p)+p)/(1+lam)
        blank = p/lam
        self.assertLess(low, blank)
        self.assertEqual(low, F(".975")/21)
        lo, hi = F(".52234"), F(".52235")
        for _ in range(45):
            mid = (lo+hi)/2
            if p*mid*mid < F(".2592"):
                lo = mid
            else:
                hi = mid
        self.assertLess(p*lo*lo, F(".2592"))
        self.assertGreater(p*hi*hi, F(".2592"))
        # Enclose X by using p*s*s/2 = .1296 at saturation.
        xl, xh = F(".6296")-p*hi, F(".6296")-p*lo
        self.assertGreater(xl-low, p*hi/lam)
        self.assertGreater(xl, blank)
        self.assertLess(xh, p*F(".48"))
        self.assertEqual(effort(F(".48"), p), 0)
        for x, s in ((xl, hi), (xh, lo)):
            self.assertGreater(x, F(".13337"))
            self.assertLess(x, F(".13338"))
            phl = (1-s)*p*s/(lam*(x-low))
            plh = (blank-low)/(x-low)
            stationary = phl/(phl+plh)
            for data, goal in zip((phl, plh, stationary, stationary+(1-stationary)*s),
                                  (".13631", ".01232", ".91709", ".96040")):
                self.assertLess(abs(data-F(goal)), F(".000005"))

    def test_new_start(self):
        for t, sign in ((F(".57727"), -1), (F(".57728"), 1)):
            self.assertGreater(sign*(4*value(t, P)-P*t), 0)
        for f, sign in ((F(".51954"), -1), (F(".51955"), 1)):
            t = BETA*f/P
            self.assertGreater(sign*(4*value(t, P)-P*t), 0)
        f = F(".54")
        self.assertEqual(P*S, BETA*f)
        active = BEST/(1-BETA)
        self.assertEqual(active, F(".988"))
        self.assertEqual(active-f, F(".448"))
        self.assertEqual(PRODUCT+BETA*(active-(1-S)*f), active)

    def test_rewrites(self):
        self.assertEqual(P*S*(1-S), PENALTY)
        self.assertEqual(PENALTY, F(".1728"))
        c = F(".12")
        self.assertTrue(c < PENALTY < c+F(".08"))
        old = (PRODUCT-c)/(1-BETA)
        new = PRODUCT/(1-BETA)-c
        self.assertEqual(old, F("1.252"))
        self.assertEqual(new, F("1.732"))
        self.assertEqual(new-old, BETA*c/(1-BETA))

    def test_distinct_controllers_and_shared_mandate(self):
        c = F(".12")
        for z, result in ((".09", False), (".096", True), (".10", True)):
            z = F(z)
            m = PRODUCT-z
            self.assertGreater(m, BEST)
            self.assertEqual(m-BEST <= BETA*min(c, z), result)
        m = PRODUCT-F(".10")
        high = PRODUCT/(1-BETA)
        other = BETA*high+max(m, PRODUCT-c)
        self.assertEqual(other, F("1.752"))
        self.assertEqual(m/(1-BETA), F("1.352"))
        self.assertLess(m+BETA*other, BEST+BETA*high)
        self.assertEqual(m-BEST, F(".0728"))


def survey_profit(t):
    u = effort(t, P)
    return u*(P*t*t/2-F(".11")-F(".0098")*u)


def power(m):
    return (F(".1976")-F(".18")*m)/(F(".2074")+F(".72")*m)


def gradient(m):
    return (1/(m-F(".60")) + 1/(m-F(".40"))
            -F(".18")/(F(".1976")-F(".18")*m)
            -F(".72")/(F(".2074")+F(".72")*m))


class TransfersAtReset(unittest.TestCase):
    def test_setup_rights(self):
        self.assertEqual(survey_profit(S), F(".0098"))
        self.assertEqual(P*S/BETA+survey_profit(S), F(".5498"))
        self.assertEqual(power(S), F(".0896")/F(".6394"))
        self.assertEqual(power(F(1)), F(".0176")/F(".9274"))
        self.assertTrue(F(".14013") < power(S) < F(".14014"))
        self.assertTrue(F(".01897") < power(F(1)) < F(".01898"))

    def test_three_labels(self):
        for alpha in (F(0), F(".01"), power(F(1)), F(".04522"), F(".10"), power(S)):
            k = 1-BETA+alpha*BETA
            z = (1-alpha)*BEST-alpha*survey_profit(S)
            d = z/k
            m = min(F(1), d*BETA/P)
            self.assertGreaterEqual(m, S)
            joint = value(m, P)+survey_profit(m)
            x = (z+alpha*joint)/(1-BETA)
            y = x-d
            w = joint+BETA*x
            for t, blank in [(S, x), (m, x), (F(0), y)]:
                flagged = blank-P*t/BETA
                self.assertTrue(y <= flagged <= blank <= x)
                u = value(t, P)+BETA*blank
                gain = w-u-survey_profit(t)
                self.assertGreaterEqual(gain, 0)
                v = u+alpha*gain
                self.assertTrue(y <= v <= x)
                if t == S:
                    self.assertEqual(v, x)
                if t == 0:
                    self.assertEqual(v, y)
                if t == m:
                    self.assertEqual(gain, 0)
            self.assertEqual(x*(1-BETA), BEST+P*alpha*(m-S)*(m-F(".4")))

    def test_paid_public_choice(self):
        lo, hi = F(".88548"), F(".88549")
        self.assertGreater(gradient(lo), 0)
        self.assertLess(gradient(hi), 0)
        self.assertTrue(F(".04522") < power(hi) < power(lo) < F(".04523"))
        lower = BEST+P*power(hi)*(lo-S)*(lo-F(".4"))
        upper = BEST+P*power(lo)*(hi-S)*(hi-F(".4"))
        self.assertTrue(F(".20211") < lower < upper < F(".20212"))
        self.assertGreater(lower-BEST, (1-BETA)*F(".01"))
        self.assertGreater(lower-(1-BETA)*F(".10"), PRODUCT-F(".20"))
        self.assertLess(upper, PRODUCT-F(".10"))


class ExtraAssent(unittest.TestCase):
    def test_conditional_compensation(self):
        z = F(".10")
        m = PRODUCT-z
        fee = F(".003")
        d = BETA*min(z, F(".12"))
        self.assertEqual(m-BEST, F(".0728"))
        self.assertEqual(d, F(".08"))
        costs = ((d, d), (0, 2*d))
        for law in costs:
            self.assertEqual(sum(law)/2, d)
            cap = sum(min(k, d) for k in law)/2
            # All, neither or either one of the two extra approvals.
            candidates = [
                sum((d-k)*((mask >> i) & 1) for i, k in enumerate(law))/2
                for mask in range(4)
            ]
            self.assertEqual(max(candidates), d-cap)
            self.assertEqual(m-BEST <= min(d, fee+cap), law[0] == d)
        bonus = F(".001")
        self.assertGreater(d, bonus)
        self.assertEqual(m-BEST-fee-d+(d-bonus)/2, F(".0293"))
