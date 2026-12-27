"""Exact cost, response and population brackets for 687–691."""

from fractions import Fraction as F
import unittest


BETA, OMEGA, B, D, S = map(F, (".9", ".4", ".25", ".42", ".4"))


def q(t):
    y = 1-t
    return y*min(1, (F(".36")*y*y-F(".11"))/F(".0196"))


def product(t):
    return q(t)*(F(".14")+F(".86")*t)


A = product(D)-D*q(D)
O = B+A


def price(t):
    return (product(t)-A)/q(t)


def floor(chi, theta, x, y):
    tau = (1-BETA)*theta
    return tau*(1-chi)*OMEGA/(y*(1+tau*chi/x))


def supplies(chi, m):
    s = max(S, min(m, D))
    rate = min(q(s), max(F(0), chi/OMEGA-(1-chi)*O/price(s)))
    return rate, rate/q(s), O+price(s)*rate, 1-OMEGA*rate


def stationarity(chi, theta, m):
    _, _, x, y = supplies(chi, m)
    return floor(chi, theta, x, y)-m


def bracket(residual, lo=F(0), hi=F(1)):
    if residual(lo) < 0 or residual(hi) > 0:
        raise ValueError("Root not bracketed")
    for _ in range(50):
        mid = (lo+hi)/2
        if residual(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


class Placement(unittest.TestCase):
    def test_different_continuing_charge(self):
        m, l = F(".41"), F(".42")
        self.assertGreater(product(m)-l*q(m), A)
        self.assertLess(m+9*(m-l)*q(m), m)
        self.assertEqual(m+9*(m-m)*q(m), m)
        for i in range(400, 420):
            t = F(i, 1000)
            self.assertGreater(price(t), price(t+F(".001")))
            self.assertLess(price(t), F(".44"))
            self.assertGreater(price(t), D)
            self.assertGreater(product(t)-t*q(t), A)

    def test_stationary_populations(self):
        rows = [
            (".205", 0, "0", ".0121", ".0201", ".3220"),
            (".205", 500, ".4179", "0", "0", ".3286"),
            (".30", 0, "0", ".3094", ".5156", ".1592"),
            (".30", 500, ".4162", ".2968", ".7847", ".0707"),
            (".32", 0, "0", ".3719", ".6199", ".1249"),
            (".32", 1000, ".4179", ".3553", "1", "0"),
        ]
        for chi, theta, *reported in rows:
            c = F(chi)
            for m in bracket(lambda t: stationarity(c, theta, t)):
                rate, share, x, y = supplies(c, m)
                for u, v in zip((m, rate, share, (1-share)*q(D)), reported):
                    self.assertLess(abs(u-F(v)), F(".0001"))
                selective = (1-c)*OMEGA*x/(c*y)
                self.assertGreater(selective, m)
                gain = price(min(D, max(S, m)))-selective
                if share == 0:
                    self.assertLessEqual(gain, 0)
                elif share == 1:
                    self.assertGreaterEqual(gain, 0)
                else:
                    self.assertEqual(gain, 0)

    def test_distributions_of_actual_changes(self):
        chi = F(".32")
        careers = []
        for theta in (0, 1000):
            lo, hi = bracket(lambda t: stationarity(chi, theta, t))
            for m in (lo, hi):
                rate, share, *_ = supplies(chi, m)
                success = q(max(S, m))
                hit = success/(1-BETA*(1-success))
                first, again = share*hit, BETA*hit
                mean = rate/(1-BETA)
                self.assertEqual(first/(1-again), mean)
                careers.append((first, again, first*again, mean))
        for old, new in zip(careers[:2], careers[2:]):
            self.assertGreater(new[0], old[0])
            self.assertLess(new[1], old[1])
            self.assertGreater(new[2], old[2])
            self.assertLess(new[3], old[3])
            for actual, target in zip(old[:3]+new[:3], (
                ".581", ".84375", ".490", ".846", ".762", ".644",
            )):
                self.assertLess(abs(actual-F(target)), F(".001"))

    def test_consistency_and_growth_bounds(self):
        for chi, theta in ((F(".205"), 500), (F(".30"), 500), (F(".32"), 1000)):
            start = floor(chi, theta, O, F(1))
            self.assertTrue(F(".23") < start < D)
            if chi == F(".205"):
                self.assertTrue(F(".4179") < start < F(".4180"))
                self.assertLess(price(start), F(".425"))
                self.assertGreater((1-chi)*OMEGA*O/chi, F(".429"))
            else:
                self.assertLess(start, S)
            self.assertLess(F(".287")*(1-chi)*OMEGA/(chi*(1-F(".64")*OMEGA)), F(".60"))
        self.assertLess(F(".02669")*F("14.23")/F(".3285")**2-F(".86"), F("2.7"))
        self.assertLess(F("2.7")*F(".24"), F(".76"))
        for lower, p_floor, n_ceiling, gain in (
            (0, ".2669", ".64", ".375"),
            (F(".30"), ".28855", ".615625", ".425"),
        ):
            alpha = F(".10")/F(".64")
            self.assertGreaterEqual(product(S)-alpha*(product(S)-product(lower)), F(p_floor))
            self.assertGreater((F(p_floor)-A)/F(n_ceiling), F(gain))
        for i in range(230, 401):
            m = F(i, 1000)
            lo, hi = bracket(lambda t: F("6.4")*m-F("1.3536")-F("3.52")*t
                             +F("1.26")*t*t, hi=S)
            for t in (lo, hi):
                self.assertLess((m-10*t)/9, F(".01"))
                j = 1-t
                alpha = F(".1")/(F(".1")+F(".9")*j)
                p = alpha*product(t)+(1-alpha)*product(S)
                n = alpha*j+(1-alpha)*q(S)
                self.assertGreater((p-A)/n, m*(1+F(".5404")/15))
