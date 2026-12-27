"""Common reports and office votes. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

from fractions import Fraction as F
from itertools import product
import unittest

Q = [F(".6"), F(".625")]
PRIOR = F(".8")
LOW, HIGH = F(4, 23), F(76, 77)
CAP, FIRST = F(33, 38), F(11, 12)
MASS = (PRIOR-LOW)/(CAP-LOW)
X = MASS*CAP
OPTIONS = F(".45")
A = F("1.6625")
C = F(19242, 15175)+OPTIONS*X-F(".165")
DELTA = (A-C)/(F("3.10")-F("2.8")*X+F(".35")-F(".65")/CAP)
GAMMA = DELTA*F(".65")/CAP
W = A-F(".35")*DELTA+GAMMA


def offer(i, t, mode):
    """Physical increment and general offer bound for a single quote."""
    q = Q[i]
    if mode == "I":
        u = min(t, [FIRST, CAP][i])
        return (3-3*q)*u-q/2, u
    if mode == "D":
        return (3+4*q)*t-F("7.5")*q, t
    return F(0), F(0)


def dual(t, modes):
    (b1, p1), (b2, p2) = [offer(i, t, key) for i, key in enumerate(modes)]
    return (b1+b2-DELTA*F("2.4")*p1 + F(".4")*(1-DELTA)*min(p1, p2)
            + F(".05")*max(p1, p2)+max(0, GAMMA*p1-F(".65")*DELTA))


class CommonEvidence(unittest.TestCase):
    def test_induced_posteriors(self):
        raw = PRIOR*F(".95")+(1-PRIOR)*F(".05")
        self.assertEqual(PRIOR*F(".95")/raw, HIGH)
        self.assertEqual(PRIOR*F(".05")/(1-raw), LOW)
        include = (MASS-raw)/(1-raw)
        self.assertEqual(include, F(347, 607))
        self.assertEqual(X, F(2376, 3035))
        self.assertEqual(X, PRIOR*(F(".95")+F(".05")*include))

    def test_supporting_line(self):
        for t in [LOW, CAP, FIRST, HIGH]:
            totals = [sum(offer(i, t, mode)[0] for i, mode in enumerate(pair))
                      for pair in product("0ID", repeat=2)]
            line = F(24587, 12140)*(t-LOW)
            self.assertLessEqual(max(totals), line)
            self.assertEqual(max(totals) == line, t in [LOW, CAP])
        self.assertEqual(F(".6125")/LOW-F("2.325"), F(383, 320))

    def test_test_price_and_strict_router(self):
        gross = F(19242, 15175)+OPTIONS*X
        advantage = gross-F("1.2475")-OPTIONS*PRIOR
        self.assertEqual(advantage, (PRIOR-X)*(F(383, 320)-OPTIONS))
        strict = F(".85")
        changed = (PRIOR-LOW)/(strict-LOW)*((F("2.325")+OPTIONS)*strict-F(".6125"))
        self.assertTrue(gross > changed > F("1.2475")+PRIOR*OPTIONS+F(".005"))

    def test_award_and_protection(self):
        for u in [X, PRIOR, F(1)]:
            bills = [F("2.8")*u, F("2.55")*u]
            self.assertEqual(all(8-b >= F("5.55") for b in bills), u != 1)
        gain = F("1.0875")+PRIOR*OPTIONS + F(".01")*(F(383, 320)-OPTIONS)-F(".005")
        self.assertEqual(gain, F("1.44996875"))

    def test_high_price_arm(self):
        limit = F("2.45")*F(".79")+F("3.10")*F(".21")
        h1 = (F("2.8")-limit)/F("2.8")
        self.assertEqual(h1, F(".07625"))
        self.assertEqual(F("2.55")+limit+h1-F("2.1875")-F("1.50"), F("1.52525"))


class MixedAgreement(unittest.TestCase):
    def test_dual_cells(self):
        self.assertEqual(DELTA, F(1660197, 4082228))
        self.assertEqual(GAMMA, F(12426323, 40822280))
        self.assertEqual(W, F(37241337, 20411140))
        for t, best, lower, upper in [
            (LOW, "00", "0", "0"),
            (CAP, "II", "0", "0"),
            (FIRST, "II", ".02825", ".02826"),
            (HIGH, "ID", ".01858", ".01859"),
            (PRIOR, "II", ".03230", ".03231")
        ]:
            line = F(5940118, 5102785)*(t-LOW)
            score = max(dual(t, modes) for modes in product("0ID", repeat=2))
            self.assertEqual(score, dual(t, best))
            self.assertTrue(F(lower) <= line-score <= F(upper))
        self.assertEqual(F("3.10")*DELTA
                         + F(5940118, 5102785)*(PRIOR-LOW)-F(".165"), W)

    def test_dual_attainment(self):
        w = F(6343229, 10205570)
        u = w+(1-w)*X
        mark = F(74423, 130896)
        protected = w+(1-w)*MASS*mark
        self.assertEqual(w+(1-w)*X*mark, F(".79"))
        self.assertEqual(F("3.10")-F(".65")*protected, F("2.8")*u)
        self.assertLess(F("2.55")*u, F("2.45"))
        self.assertGreater(u, F(".75"))
        value = w*A+(1-w)*C
        self.assertEqual(value, W-F(".79")*GAMMA)
        self.assertEqual(value, F(6466587883, 4082228000))
        self.assertGreater(value, F("1.52525"))


class EvidenceRetrieval(unittest.TestCase):
    def test_recovery_after_relay(self):
        rates = []
        gains = []
        for q in Q:
            def alternatives(t):
                return (q*F("11.5"), 9*q+(q+(1-q)*t)*(4-2), t*(4*q/(1-q)+2))

            lo = max(alternatives(LOW))
            hi = max(alternatives(HIGH))
            slope = (hi-lo)/(HIGH-LOW)
            rates.append(slope-2*(1-q))
            gains.append(lo+(CAP-LOW)*slope-max(alternatives(CAP)))
        self.assertEqual(rates, [F(6121, 14400), F(64333, 69120)])
        self.assertEqual(sum(gains), F(16869841, 13132800))
        self.assertGreater(sum(rates), 0)
        self.assertEqual(sum(gains)-sum(rates)*(CAP-F(5, 12)), F(2787181, 4147200))

    def test_exposed_license_cells(self):
        delta, gamma = F(8971, 21244), F(125749, 424880)
        w = F(153863, 84976)
        for t in [LOW, CAP, FIRST, HIGH, PRIOR]:
            gross = []
            scores = []
            for pair in product("0ID", repeat=2):
                if pair == ("I", "I") and t != PRIOR:
                    continue
                if (pair[0] == "I" and t > FIRST) or (pair[1] == "I" and t > CAP):
                    continue
                (b1, p1), (b2, p2) = [offer(i, t, key) for i, key in enumerate(pair)]
                product_gain = b1+b2+F(".4")*min(p1, p2)+F(".05")*max(p1, p2)
                gross.append(product_gain)
                scores.append(product_gain-delta*(F("2.4")*p1+F(".4")*min(p1, p2))
                              + max(0, gamma*p1-F(".65")*delta))
            z = F(32570093, 30591360)*(t-LOW)
            if t == PRIOR:
                self.assertEqual(max(scores), z-F(".005"))
                self.assertEqual(F("3.10")*delta+z-F(".165"), w)
            else:
                self.assertLessEqual(max(gross), F(285499, 115200)*(t-LOW))
                self.assertLessEqual(max(scores), z)
                self.assertEqual(max(scores) == z, t in [LOW, HIGH])

    def test_exposed_mix(self):
        a, u, h = [F(n, 106220) for n in (69337, 17703, 19180)]
        self.assertEqual(a+u+h, 1)
        self.assertEqual(a+F(".76")*h, F(".79"))
        option = a+PRIOR*u+F(".76")*h
        self.assertEqual(F("3.10")-F(".65")*(a+F(".77")*h), F("2.8")*option)
        self.assertLess(F("2.55")*option, F("2.45"))
        value = a*A+u*F("1.4475")+h*F("1.386625")
        self.assertEqual(value, F(66997329, 42488000))
        self.assertEqual(value, F(153863, 84976)-F(".79")*F(125749, 424880))
        difference = F(6466587883, 4082228000)-value
        self.assertTrue(F(".0072300") < difference < F(".0072301"))

    def test_proof_market(self):
        q = F(16869841, 13132800)
        share = F(".77")/MASS
        for x, posterior in [(F(33, 380), CAP), (F(11, 76), FIRST)]:
            self.assertEqual(F(".76")*x/(F(".76")*x+F(".01")), posterior)
            silent = (X-F(".76")*x)/(MASS-F(".76")*x-F(".01"))
            self.assertTrue(F(".8610") < silent <= CAP)
        self.assertGreater(F("1.65")-F(".005"), F(".6")+F(25, 24))
        self.assertLess(F("1.64")-F(".005"), F(".6")+F(25, 24))
        self.assertTrue(F("-.125") < q-share*F("1.65") < F("-.124"))
        self.assertTrue(F("1.2830") < q-(1-share)*F(".01") < F("1.2831"))


def filtered(b):
    mass = (PRIOR-LOW)/(b-LOW)
    x = b*mass
    c = F("2.775")*x-F(".6125")*mass-F(".165")
    return mass, x, c


def middle(b):
    _, x, c = filtered(b)
    delta = (c-A+F(".275875")/F(".24"))/(F("2.8")*x+F(".8215")/F(".24")-F("3.45"))
    gamma = (F(".8215")*delta-F(".275875"))/F(".24")
    return delta, gamma


class PriceIntervals(unittest.TestCase):
    def test_one_office_meter(self):
        p = F(".89")
        for a, b, bid, value in [(".8", ".2", ".41", "-.01386"),
                                 (".95", ".05", ".47", ".05730")]:
            positive = p*F(a)+(1-p)*F(b)
            self.assertGreater(p*F(a)/positive, F(91, 101))
            self.assertGreater(F(91, 101), p)
            gain = F(".6")*p*F(a)-F("5.46")*(1-p)*F(b)
            self.assertEqual(gain-F(bid)*positive-F(".02"), F(value))
        self.assertEqual(p*F("1.2")-F(".16")-F(".73"), F(".178"))

    def test_switch_points(self):
        b0 = F(13072844, 16149859)
        self.assertEqual(middle(b0), (F(8971, 21244), F(125749, 424880)))
        self.assertEqual(filtered(F(316, 383))[-1], F("1.4475"))
        for b in [F(".8528"), F(".8530")]:
            d, g = middle(b)
            self.assertEqual(g*b > F(".65")*d, b == F(".8530"))
        self.assertEqual(filtered(CAP), (MASS, X, C))

    def test_interval_scores(self):
        for b in [F(".81"), F(".83"), F(".8528"), F(".8530"), F(".86"), CAP]:
            m, x, c = filtered(b)
            if b <= F(".8528"):
                d, g = middle(b)
                j = (F(".588")*x-F(".3745"))/(F(".672")*x-F(".0065"))
                a = F(".79")-F(".76")*j
                mark = F(0)
            else:
                denom = F("3.45")-F(".65")/b-F("2.8")*x
                d = (A-c)/denom
                g = F(".65")*d/b
                j = F(0)
                a = (F("3.10")-F(".65")*F(".79")/b-F("2.8")*x)/denom
                mark = (F(".79")-a)/((1-a)*x)
            self.assertTrue(0 <= mark <= 1)
            u = a+F(".76")*j+(1-a-j)*x
            paid = a+F(".77")*j+(1-a-j)*m*mark
            self.assertEqual(F("3.10")-F(".65")*paid, F("2.8")*u)
            self.assertEqual(a+F(".76")*j+(1-a-j)*x*mark, F(".79"))
            self.assertTrue(u >= F(".75") and F("2.55")*u < F("2.45"))
            w = A-F(".35")*d+g
            z = (w+F(".165")-F("3.10")*d)/(PRIOR-LOW)
            self.assertEqual(w-F(".79")*g, a*A+j*F("1.386625")+(1-a-j)*c)
            self.assertGreaterEqual(w, F("1.4475")+F(".86")*d)
            for t in [LOW, b, CAP, FIRST, HIGH, PRIOR]:
                for modes in product("0ID", repeat=2):
                    if modes[0] == "I" and t > FIRST or modes[1] == "I" and t > CAP:
                        continue
                    if modes == ("I", "I") and t > b:
                        continue
                    (b1, u1), (b2, u2) = [offer(i, t, key) for i, key in enumerate(modes)]
                    gross = b1+b2+F(".4")*min(u1, u2)+F(".05")*max(u1, u2)
                    score = gross-d*(F("2.4")*u1+F(".4")*min(u1, u2))
                    score += max(0, g*u1-F(".65")*d)
                    self.assertLessEqual(score, z*(t-LOW), (b, t, modes))


G0 = F(53974203, 553049800)
G1 = F(963321579, 8164456000)


class JointReservations(unittest.TestCase):
    def test_lost_opportunities_and_test_gains(self):
        self.assertEqual(F(".3")+F(".6")/F(25, 24)*F("4.6875"), 3)
        for b, loss, q, prem, minimum in [
            (CAP, F("4.6875"), Q[1], F(1131, 242800), F(".75")),
            (FIRST, F("4.5"), Q[0], F(7, 2050), F(".79")),
            (F(69, 79), F("3"), Q[0], F(29, 12710), F(".79")),
        ]:
            x = b*(PRIOR-LOW)/(b-LOW)
            c = q/2/LOW-(3-3*q)-F(".4")
            self.assertEqual(c*(PRIOR-x), prem)
            self.assertEqual(c*(PRIOR-max(x, minimum)), prem if b == CAP else F(".00125"))
            self.assertGreater((loss-q/2)*(1-HIGH), F(".034"))
            for paired in [0, F(".4"), F(".6")]:
                slack = max(0, c+F(".4")-paired)*LOW
                self.assertLess(slack*(HIGH-b)/(b-LOW), F(".021"))
        self.assertTrue(F(".0008") < F(7, 2050)-F(29, 12710) < F(".0015"))

    def test_all_booking_decisions(self):
        gains = list(map(F, ["1.44996875", "1.5075", "1.51", "1.57"]))
        for a, b, winner in [
            (".045", ".08", 1), (".075", ".055", 2),
            (".056", ".060", 3), (".08", ".08", 0),
        ]:
            prices = [0, F(a), F(b), F(a)+F(b)]
            net = [x-y for x, y in zip(gains, prices)]
            self.assertEqual(net.index(max(net)), winner)
            self.assertEqual(net.count(max(net)), 1)
            self.assertLessEqual(max(net), F("1.4625"))

    def test_grant_probabilities(self):
        for denom, numbers, u, base in [
            (83820, [51641, 959*20, 4333*3], PRIOR, F(18170439, 11176000)),
            (49480980, [31171367, 520961*20, 2630131*3], X, F(10614845143, 6597464000)),
        ]:
            a, j, rest = [F(n, denom) for n in numbers]
            self.assertEqual(a+j+rest, 1)
            t = a+PRIOR*j+rest*u
            self.assertEqual(a+F(".76")*j, F(".79"))
            self.assertEqual(F("2.8")*t, F("3.1")-F(".65")*(a+F(".77")*j))
            self.assertTrue(t >= F(".75") and F("2.55")*t < F("2.45"))
            self.assertEqual(a*A+j*F("1.565")+rest*(C if u == X else F("1.57")), base)

    def test_common_price_dual(self):
        for g, d, gamma in [
            (0, F(251, 1397), F(1269, 10160)),
            (G0, F(986221, 2765249), F(53413669, 221219920)),
            (G1, DELTA, GAMMA),
        ]:
            w = A-F(".35")*d+gamma
            scores = [F("1.57")-g+F(".86")*d,
                      F("1.565")-g+F(".3595")*d+F(".76")*gamma,
                      C+(F("3.1")-F("2.8")*X)*d]
            self.assertGreaterEqual(w, max(scores))
            self.assertEqual(w, scores[1])
            self.assertEqual(w == scores[0], g <= G0)
            self.assertEqual(w == scores[2], g >= G0)
            self.assertTrue(CAP <= F(".65")*d/gamma < HIGH)
            self.assertGreater(w, F("3.1")*d+F(".24")*(F("1.35")+gamma))
            self.assertGreater(F("2.1625")-F("2.8")*d, F(".8625"))
            for t in [LOW, CAP, FIRST, HIGH, PRIOR]:
                bound = (w+F(".165")-F("3.1")*d)*(t-LOW)/(PRIOR-LOW)
                for i, j in product("0ID", repeat=2):
                    (b1, u1), (b2, u2) = offer(0, t, i), offer(1, t, j)
                    score = (b1+b2-F("2.4")*d*u1+F(".4")*(1-d)*min(u1, u2)
                             +F(".05")*max(u1, u2)+max(0, gamma*u1-F(".65")*d))
                    self.assertLessEqual(score, bound-(F(".005") if t == PRIOR else 0))
            values = [F(18170439, 11176000)-F(32179, 83820)*g,
                      F(10614845143, 6597464000)-F(520961, 2474049)*g,
                      F(6466587883, 4082228000)]
            self.assertEqual(w-F(".79")*gamma, max(values))
            self.assertEqual(values[0] == values[1], g == G0)
            self.assertEqual(values[1] == values[2], g == G1)


class LateAuthorization(unittest.TestCase):
    def test_public_scores(self):
        theta = (F(".79")-X)/(PRIOR-X)
        self.assertEqual(theta, F(433, 1040))
        for e, g_star, nu_max, gap in [
            (0, F(28331, 237600), F(1893, 4160), F(".043")),
            (F(".05"), F(3119, 26400), F(2101, 4160), F(".043")),
        ]:
            a, c = A-e, C-e*X
            for g in [0, g_star, F(".12003125"), F(".1225"), F(".4")]:
                b = max(F("1.57")-g, F("1.4475"))-e*PRIOR
                nu = (a-b)/PRIOR if g <= g_star else (c-b)/(PRIOR-X)
                score = b+nu*PRIOR
                self.assertLessEqual(nu, nu_max)
                self.assertGreaterEqual(score, max(a, c+nu*X))
                self.assertEqual(score == a == c+nu*X, g == g_star)
                self.assertGreater(score-(a+nu-F(".35")), gap)
                self.assertLess(OPTIONS-e+nu, F(383, 320))
                value = ((a+79*b)/80 if g <= g_star else theta*b+(1-theta)*c)
                self.assertEqual(value, score-F(".79")*nu)
                if not e:
                    benefit = value-max(F("1.57")-g, F("1.44996875"))
                    self.assertTrue(F(".00115625") <= benefit < F(".004"))

    def test_right_of_refusal(self):
        t = F(".90")
        e = Q[0]*F("9.95")
        self.assertGreater(e, max(t*F("6.45"), 9*Q[0]+(Q[0]+(1-Q[0])*t)*F(".45")))
        self.assertEqual(t*F("6.45")+(1-t)*(F("5.67")-F(".576")*F("6.4625"))-e,
                         F(".02976"))
        g = F(".11875")
        d = (A+79*(F("1.57")-g))/80
        j = (433*(F("1.53")-g)+607*(C-X*F(".05")))/1040
        self.assertEqual(d-j, F(4137, 104000))
        self.assertEqual(d-j-F(".79")*F(".05"), F(29, 104000))
        self.assertGreater(min(d-F("1.45125"), j-F("1.41125")), F(".001"))

    def test_hidden_price_draw(self):
        m, n, tau = F(6, 13), F(62, 69), F(".79")
        for e, g_star, end, benefit in [
            (0, F(137, 2800), F(2487, 2720), F(111, 32000)),
            (F(".05"), F(11, 200), F(2623, 2720), F(159, 70400)),
        ]:
            a, r = A-e, F("1.8")-e
            b = F("1.57")-PRIOR*e
            nu0, nu1 = F(".65")*r/F("2.8"), F("3.45")-r
            self.assertEqual(b+(PRIOR-m)*nu0-a, g_star)
            self.assertEqual((b-a+r*(1-n))/(n-PRIOR), end)
            self.assertTrue(end < nu1)
            self.assertGreater(a-C, (PRIOR-m)*nu0)
            for z in [m, tau, n]:
                h = (F(".65")*z-F(".30"))/F("2.8")
                self.assertTrue(0 <= h <= 1-z)
                self.assertEqual(h == 1-z, z == n)
                self.assertTrue(F(".75") <= (F(".55")+e*(1-h))/F(".65") <= 1)
                self.assertEqual(a-r*h+z*nu0, a+m*nu0)
            for nu in [0, nu0/2, nu0, end, nu1, 2]:
                delta = min(nu/F(".65"), (nu+r)/F("3.45"), F(1))
                upper = max(F(".3")*delta, nu-F(".35")*delta, -r+F("3.1")*delta)
                self.assertEqual(upper, max(m*nu, n*nu-r*(1-n), nu-F(".35")))
            net = b-F(".05")
            late = max(a-(tau-m)*nu0, (13*a+427*net)/440)
            self.assertEqual(late-(a+79*net)/80, benefit)
