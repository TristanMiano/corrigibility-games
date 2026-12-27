"""Common reports and office votes. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

from fractions import Fraction as F
from itertools import product
import unittest

Q = [F(".6"), F(".625")]
PRIOR = F(".8")
LOW, HIGH = F(4, 23), F(76, 77)
CAP, FIRST = F(147, 172), F(29, 32)
MASS = (PRIOR-LOW)/(CAP-LOW)
X = MASS*CAP
OPTIONS = F(".45")
A = F("1.6625")
C = F(85113, 67325)+OPTIONS*X-F(".165")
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
        self.assertEqual(include, F(1753, 2693))
        self.assertEqual(X, F(10584, 13465))
        self.assertEqual(X, PRIOR*(F(".95")+F(".05")*include))

    def test_supporting_line(self):
        for t in [LOW, CAP, FIRST, HIGH]:
            totals = [sum(offer(i, t, mode)[0] for i, mode in enumerate(pair))
                      for pair in product("0ID", repeat=2)]
            line = F(217511, 107720)*(t-LOW)
            self.assertLessEqual(max(totals), line)
            self.assertEqual(max(totals) == line, t in [LOW, CAP])
        self.assertEqual(F(".6125")/LOW-F("2.325"), F(383, 320))

    def test_test_price_and_strict_router(self):
        gross = F(85113, 67325)+OPTIONS*X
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
        self.assertEqual(DELTA, F(33185397, 77361068))
        self.assertEqual(GAMMA, F(126194809, 386805340))
        self.assertEqual(W, F(355592121, 193402670))
        for t, best, lower, upper in [
            (LOW, "00", "0", "0"),
            (CAP, "II", "0", "0"),
            (FIRST, "II", ".02732", ".02733"),
            (HIGH, "DD", ".00230", ".00231"),
            (PRIOR, "II", ".02719", ".02720")
        ]:
            line = F(832579139, 773610680)*(t-LOW)
            score = max(dual(t, modes) for modes in product("0ID", repeat=2))
            self.assertEqual(score, dual(t, best))
            self.assertTrue(F(lower) <= line-score <= F(upper))
        self.assertEqual(F("3.10")*DELTA
                         + F(832579139, 773610680)*(PRIOR-LOW)-F(".165"), W)

    def test_dual_attainment(self):
        w = F(59037037, 96701335)
        u = w+(1-w)*X
        mark = F(337357, 575424)
        protected = w+(1-w)*MASS*mark
        self.assertEqual(w+(1-w)*X*mark, F(".79"))
        self.assertEqual(F("3.10")-F(".65")*protected, F("2.8")*u)
        self.assertLess(F("2.55")*u, F("2.45"))
        self.assertGreater(u, F(".75"))
        value = w*A+(1-w)*C
        self.assertEqual(value, W-F(".79")*GAMMA)
        self.assertEqual(value, F(61149034289, 38680534000))
        self.assertGreater(value, F("1.52525"))
class EvidenceRetrieval(unittest.TestCase):
    def test_recovery_after_relay(self):
        rates = []
        gains = []
        for q in Q:
            def alternatives(t):
                return (q*F("11.5"), 9*q-2+(q+(1-q)*t)*4, t*(4*q/(1-q)+2))

            lo = max(alternatives(LOW))
            hi = max(alternatives(HIGH))
            slope = (hi-lo)/(HIGH-LOW)
            rates.append(slope-4*(1-q))
            gains.append(lo+(CAP-LOW)*slope-max(alternatives(CAP)))
        self.assertEqual(rates, [-F(5399, 14400), F(12493, 69120)])
        self.assertEqual(sum(gains), F(88640459, 59443200))
        self.assertLess(sum(rates)+F(".01")/(HIGH-LOW), 0)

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
        difference = F(61149034289, 38680534000)-value
        self.assertTrue(F(".004020") < difference < F(".004022"))

    def test_proof_market(self):
        q = F(88640459, 59443200)
        share = F(".77")/MASS
        for x, posterior in [(F(147, 1900), CAP), (F(29, 228), FIRST)]:
            self.assertEqual(F(".76")*x/(F(".76")*x+F(".01")), posterior)
            silent = (X-F(".76")*x)/(MASS-F(".76")*x-F(".01"))
            self.assertTrue(F(".8478") < silent <= CAP)
        self.assertGreater(F("1.65")-F(".005"), F(".6")+F(25, 24))
        self.assertLess(F("1.64")-F(".005"), F(".6")+F(25, 24))
        self.assertTrue(F(".109") < q-share*F("1.65") < F(".110"))
        self.assertTrue(F("1.489") < q-(1-share)*F(".01") < F("1.490"))
