"""Exact loss, horizon and investment checks for 703–711."""

from fractions import Fraction as F
import unittest


def q(t):
    y = max(0, 1-t)
    return y*max(0, min(1, (F(".36")*y*y-F(".11"))/F(".0196")))


def a(t):
    return F(".14")*(1-t)*q(t)


def score(t, cost):
    return a(t)+(t-cost)*q(t)


def marginal(t):
    # Active survey, using the right derivative at the kink.
    return F(".14")+F(".86")*(t-q(t)*F(".0196")/(F("1.08")*(1-t)**2-F(".11")))


def critical(t):
    return t/(t+q(t)*(marginal(t)-t))


def roots(value, charge):
    def residual(t):
        return t+49*(value-a(t))-charge
    lo, hi = F(".4"), F("2")
    if not residual(lo) < 0 < residual(hi):
        raise ValueError("Reservation not bracketed")
    for _ in range(60):
        mid = (lo+hi)/2
        if residual(mid) > 0:
            hi = mid
        else:
            lo = mid
    return lo, hi


KINK, S, LIMIT = map(F, (".4", ".41", ".416"))
X = marginal(S)
BOUND = score(S, X)
LOSS = F(".00037")


class Renewal(unittest.TestCase):
    def test_strict_separation(self):
        l = F(".447")
        self.assertEqual(score(KINK, l), F(".0222"))
        self.assertLess(S+49*(score(KINK, l)-a(S)), 0)
        self.assertLess(score(S, l), F(".0211"))
        self.assertGreater(q(KINK), q(S))
        self.assertGreater(BOUND, F(".01347"))

    def test_mesh(self):
        eta = F(".0001")
        for scale, loss, gap in (
            (1, ".00000321", ".0002"),
            (F("9.232"), ".00000035", ".000021"),
        ):
            t = KINK-eta/scale
            diff = score(KINK, 0)-score(t, 0)
            self.assertEqual(diff, F(".032")*(KINK-t)+F(".86")*(KINK-t)**2)
            self.assertLess(diff, F(loss))
            self.assertLessEqual(eta, KINK-t+49*(a(t)-a(KINK)))
            self.assertLess(F(loss)*(1+F(".447")*(1/F(".032")+100)), F(gap))


# Further uniform inequalities.


class LossBounds(unittest.TestCase):
    def test_occupation(self):
        left, right = F(".4465"), F(".4477")
        self.assertGreater(marginal(KINK), right)
        self.assertLess(LIMIT+49*(score(KINK, left)-a(LIMIT)), 0)
        count = F(".6")-F(".000021")/(right-left)
        self.assertEqual(count, F(".5825"))
        after = score(KINK, right)-(X-right)*count
        self.assertLess(after, F(".0127"))
        self.assertGreater(BOUND-after, F(".00077"))
        self.assertGreater(BOUND-score(LIMIT, X), LOSS)
        self.assertGreater(q(LIMIT), F(".38"))
        factor = 49*F(".38")
        self.assertGreater(F(".00077")*factor, (factor+1)*LOSS)
        self.assertGreater(LOSS, F(".02")*BOUND)

    def test_horizon(self):
        self.assertEqual(critical(KINK), F(87125, 93362))
        self.assertEqual(critical(S), F(681491750000, 722397680681))
        self.assertLess(F(".9"), critical(KINK))
        self.assertGreater(F(".98"), critical(S))
        for i in range(400, 447):
            t = F(i, 1000)
            self.assertLess(critical(t), critical(t+F(".001")))
            self.assertGreater(t+9*(t-marginal(t))*q(t), 0)
        self.assertTrue(F(".188") < S+9*(S-X)*q(S) < F(".189"))

    def test_values(self):
        for support, w, t0, prob, v in (
            (0, "0", ".437396", ".113331", ".446323"),
            (BOUND-LOSS, "0", ".424570", ".270195", "1.088347"),
            (BOUND, "0", ".424226", ".274537", "1.106497"),
            (BOUND-LOSS, "1.09", ".447989", "0", "0"),
            (BOUND, "1.09", ".446831", ".004472", ".017318"),
            (BOUND, ".01", ".424416", ".272142", "1.096486"),
            (BOUND, "1.10", ".447060", ".001898", ".007348"),
        ):
            for t in roots(support, F(w)):
                for x, expected in zip((t, q(t), 50*a(t)), (t0, prob, v)):
                    self.assertLess(abs(x-F(expected)), F(".0000005"))
                self.assertLess(BOUND-t-a(t)-F(".01"), 0)

    def test_fitting_time(self):
        def slope(t):
            y = 1-t
            return F(".14")*y*(F("1.44")*y*y-F(".22"))/F(".0196")
        fee = F(".01")
        self.assertLess(fee, 49*LOSS)
        for w in (F(0), F("1.09")):
            lo, hi = roots(BOUND, w)
            later_lo, later_hi = roots(BOUND, w+fee)
            early = (50*a(hi)-fee, 50*a(lo)-fee)
            late = (50*a(later_hi), 50*a(later_lo))
            self.assertGreater(early[0], 50*a(roots(BOUND-LOSS, w)[0]))
            self.assertLess(early[1]+fee-F(".70"), 50*a(roots(0, w)[1]))
            if w == 0:
                self.assertGreater(slope(later_hi), F("1.05"))
                self.assertGreater(early[0]-late[1], F(".000010"))
            else:
                self.assertLess(slope(lo), F(".88"))
                self.assertGreater(late[0]-early[1], F(".000029"))
                self.assertEqual(q(roots(BOUND-LOSS, w)[0]), 0)
                self.assertGreater(q(later_hi), 0)


class ExactCutoff(unittest.TestCase):
    def test_zero_first_charge_trial(self):
        s = KINK
        delta = critical(s)
        k = marginal(s)
        value = score(s, k)
        lam = delta/(1-delta)
        self.assertEqual(delta, F(87125, 93362))
        self.assertEqual(s+lam*(value-a(s)), 0)
        # Specify a lower putative support by solving (403) backward.
        for t in (s+F(".000001"), s+F(".0001"), s+F(".001")):
            support = a(t)-t/lam
            self.assertTrue(0 < value-support < F(".01"))
            self.assertLess(s+lam*(support-a(s)), 0)
            self.assertGreater(score(t, k), support)
            self.assertLess(value+lam*support-F(".01"), a(t)/(1-delta))
            actual = ((1-delta)*score(t, k)+delta*q(t)*support)/(1-delta+delta*q(t))
            self.assertGreater(actual, support)
