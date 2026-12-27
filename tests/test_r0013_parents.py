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
# Paid transmission and the power to change the parental weight.
CHI = F(".32")


def entering(c, z, m):
    s = max(S, min(D, m))
    return floor(CHI, c, O+z*(product(s)-A), 1-OMEGA*z*q(s))


class Transmission(unittest.TestCase):
    def test_setup_and_price_regions(self):
        low = 250+A
        self.assertLess(entering(low, 0, D), F(".23"))
        self.assertLess((1-CHI)*OMEGA*(B+product(D))/(CHI*(1-OMEGA*q(D))), F(".406"))
        for k in (F(".12"), F(".28")):
            def residual(m):
                gain = product(max(S, m))-A-k
                return entering(low+max(0, gain), 1, m)-m
            for m in bracket(residual, hi=D):
                self.assertTrue(F(".41619") < m < F(".41620"))
                if k == F(".12"):
                    self.assertTrue(F(".3781") < q(m) < F(".3784"))
                    self.assertLess(price(m), F(".428"))
                    self.assertGreater((1-CHI)*OMEGA*(B+product(m))
                                       /(CHI*(1-OMEGA*q(m))), F(".438"))
                else:
                    self.assertTrue(F(".16164") < product(m)-A < F(".16166"))
        self.assertTrue(F(".26371") < product(S)-A < F(".26373"))
        m = F(".41")
        self.assertTrue(entering(low, F(".788"), m) < m < entering(low, F(".789"), m))

    def test_parental_protection(self):
        self.assertGreater(A-(F(".2894")-F(".50")*F(".70")), F(".087"))
        self.assertLess(floor(CHI, F("1.25")+A, 2, F(".2")), F(".18"))
        self.assertLess(F(".0272")*product(S)/F(".2"), F(".04"))
        self.assertLess(1+F(".032")*product(S)/F(".24"), F("1.04"))
        for t, m, lower in ((F(".20"), 0, True), (F(".33"), F(".04"), False)):
            a = product(t)-t*q(t)
            test = t+9*(product(S)-m*q(S)-a)
            if lower:
                self.assertLess(test, F("2.10")/F("1.04"))
                self.assertLess(product(S)-a-t, F(".01"))
            else:
                self.assertGreater(test, F("2.14"))
                self.assertGreater(F(".1")*(product(S)-product(t)), F(".0006"))

    def test_anticipating_the_next_cohort(self):
        self.assertLess(F("6.4")*4*F(".0272")/F(".76"), 1)
        self.assertGreater(F("2.16")*F(".58")/F(".0196")*F(".484"),
                           F("1.72")*F("14.23"))
        m = F(".402")
        fee = 600*(product(m)-A)
        self.assertLess(6*fee, 910)
        low, high = 16+600*A, 16+600*product(S)-fee
        self.assertTrue(32 < low < F("32.01"))
        self.assertTrue(F("39.64") < high < F("39.65"))
        self.assertLess(entering(low, 1, S), F(".396"))
        self.assertLess(entering(high, 0, m), S)
        self.assertGreater(entering(high, 1, m), F(".410"))
        self.assertEqual(16+600*product(m)-fee, low)

    def test_changing_concern_for_descendants(self):
        m = F(".43")
        ceiling = product(S)-m*q(S)
        stop = (D+9*(product(S)-A))/F("6.4")
        self.assertTrue(F(".4364") < stop < F(".4365"))

        def residual(t):
            return m-t-9*(ceiling-product(t)+t*q(t))

        for t in bracket(residual, lo=S, hi=D):
            self.assertTrue(F(".41623") < t < F(".41624"))
            jobs = F("6.4")*q(t)/(1+9*q(t))
            p = (product(t)+9*q(t)*product(S))/(1+9*q(t))
            self.assertTrue(F(".549") < jobs < F(".550"))
            self.assertLess(abs(p-m*jobs-product(t)+t*q(t)), F(1, 10**12))
            self.assertTrue(F(".4375") < (p-A)/jobs < F(".4378"))
            for x, sign in ((F(".435"), 1), (F(".45"), -1)):
                chi = OMEGA*O/(x+OMEGA*O)
                theta = m*O/((1-BETA)*chi*(x-m))
                self.assertEqual(floor(chi, theta, O, 1), m)
                self.assertGreater(sign*(p-x*jobs-A), 0)


class Inheritance(unittest.TestCase):
    def test_operating_frontier(self):
        cutoff = price(S)
        w = S+9*(A-(product(S)-S*q(S)))
        self.assertTrue(F(".18") < w < F(".19"))
        once = q(S)/(1+9*q(S))
        self.assertEqual(once, F(".09375"))
        charge = F(".10")
        endpoint = q(S)-charge/cutoff
        self.assertTrue(F(".372") < endpoint < F(".373"))
        h = (endpoint-once)/(q(S)-once)
        self.assertTrue(0 < h < 1)
        rate = (q(S)+9*q(S)**2*h)/(1+9*q(S))
        output = (product(S)+9*q(S)*(h*product(S)+(1-h)*A))/(1+9*q(S))
        self.assertEqual(rate, endpoint)
        self.assertEqual(output, product(S)-charge)
        self.assertEqual(output, A+cutoff*rate)

    def test_reproduction_bounds(self):
        cutoff = price(S)
        upper = F(".012")/(F(".50")-cutoff)
        lower = q(S)-F(".25")/cutoff
        self.assertTrue(F(".198") < upper < F(".199"))
        self.assertTrue(F(".031") < lower < F(".032"))
        self.assertLess(F(".1")*(F("1.25")+product(S))*OMEGA/F(".2"), F(".31"))
        for chi, lo, hi in ((F(".18"), lower, q(S)), (F(".70"), 0, upper)):
            raw = chi/OMEGA-(1-chi)*O/cutoff
            selected = max(lo, min(hi, raw))
            self.assertEqual(selected, lower if chi < S else upper)
            x = (1-chi)*OMEGA*(O+cutoff*selected)/(chi*(1-OMEGA*selected))
            score = A+(cutoff-x)*selected
            for i in range(101):
                alt = lo+(hi-lo)*F(i, 100)
                self.assertLessEqual(A+(cutoff-x)*alt, score)
            prob = selected/q(S)
            self.assertEqual((1-prob)*A+prob*product(S), A+cutoff*selected)

    def test_identical_evaluators(self):
        for x, w, t, g in ((F(".30"), F(".94"), F(6, 35), F(1, 70)),
                           (F(".43"), F(".238"), None, None)):
            optimum = product(S)-x*q(S)
            self.assertEqual(S+9*(S-x)*q(S), w)
            lo, hi = bracket(lambda u: x-u-9*(optimum-(product(u)-u*q(u))), hi=D)
            if t is not None:
                self.assertLessEqual(lo, t)
                self.assertGreaterEqual(hi, t)
            for t0 in (lo, hi):
                loss = optimum-product(t0)+t0*q(t0)
                self.assertTrue(F(".001") < loss < F(".1")*x)
                if g is not None:
                    self.assertLess(abs(g-loss), F(1, 10**12))
                else:
                    self.assertTrue(F(".00152") < loss < F(".00154"))
                    self.assertLess(q(t0), F(".378"))
