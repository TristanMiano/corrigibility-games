"""E12: test matched decision quality, effort diagnostics and the selected role.

Enumerate all small encoders (letting the decoder choose afresh), and the
vertices of the response-probability polytope instead of the proof's greedy
algorithm. The diagnostic probabilities use exact rational arithmetic.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, inf
import unittest


def encoder_best(prior, alpha, live, size):
    m = len(prior)
    joint = [[pt*((alpha if i == t else 0)+(1-alpha)*pi)
              for t, pt in enumerate(prior)] for i, pi in enumerate(prior)]
    best = 0
    for code in product(range(size), repeat=m):
        hits = sum(max(sum(joint[i][t] for i in range(m) if code[i] == msg)
                       for t in range(m)) for msg in range(size))
        best = max(best, hits)
    return live*best+(1-live)*max(prior)


def counts(n, p, rho):
    return [(1-rho)*comb(n, j)*p**j*(1-p)**(n-j)
            +rho*((1-p)*(j == 0)+p*(j == n)) for j in range(n+1)]


d0, d1, x0, x1 = map(F, (".0093", ".4464", ".1", ".995"))
odds = (F(".4")-d0)/(d1-F(".4"))
cutoff = odds*(1-x0)/x0
need = F(".125")/(F("9.75")*(x1-x0))-F(".0094")


def meters(n):
    a, b = (counts(n, p, F(".1")) for p in (F(".9"), F(".1")))
    assert sum(a) == sum(b) == 1
    return ([ai-cutoff*bi for ai, bi in zip(a, b)],
            [d1*ai-d0*bi for ai, bi in zip(a, b)])


def enumerate_summary(n):
    c, w = meters(n)
    value = F(0)
    for fixed in product((0, 1), repeat=n+1):
        slack = sum(x*y for x, y in zip(fixed, c))
        obj = sum(x*y for x, y in zip(fixed, w))
        if slack >= 0:
            value = max(value, obj)
        for i, is_on in enumerate(fixed):
            if not is_on and c[i]:
                duty = -slack/c[i]
                if 0 <= duty <= 1:
                    value = max(value, obj+duty*w[i])
    return n*need/value if value else inf


class Decisions(unittest.TestCase):
    def test_all_encoders_and_decoders(self):
        for p in ((".6", ".22", ".12", ".06"), (".66", ".31", ".02", ".01"),
                  (".25",)*4, (".8", ".15", ".05")):
            p = list(map(F, p))
            for alpha, live in ((F(".95"), F(".96")), (F(".2"), F(".7")),
                                (F(0), F(1))):
                for size in range(1, len(p)+1):
                    extra = sum(pi*max(0, alpha-(1-alpha)*(p[0]-pi))
                                for pi in p[1:size])
                    self.assertEqual(encoder_best(p, alpha, live, size),
                                     p[0]+live*extra)
        p = list(map(F, (".6", ".22", ".12", ".06")))
        self.assertEqual(encoder_best(p, F(".95"), F(".96"), 4), F(".9564672"))

    def test_raw_diagnostic_and_optimized_summary(self):
        self.assertEqual([enumerate_summary(n) for n in (1, 2, 3)], [inf]*3)
        for n, rounded in ((4, .11059), (5, .05908), (6, .06773)):
            self.assertAlmostEqual(float(enumerate_summary(n)), rounded, places=5)
        raw = []
        for n in range(1, 15):
            slack, w = meters(n)
            response = [i for i, l in enumerate(slack) if l > 0]
            if n == 4:
                self.assertEqual(response, [3])
            if n == 6:
                self.assertEqual(response, [4, 5])
            total = sum(w[i] for i in response)
            raw.append(n*need/total if total else inf)
        self.assertEqual(raw.index(min(raw))+1, 6)
        self.assertLess(min(raw), 15*need/d1)
        self.assertAlmostEqual(float(min(raw)), .16247, places=5)
        self.assertLess(enumerate_summary(5), 6*need/d1)

    def test_same_job_costs_and_joint_events(self):
        def actual(alpha, live, fee):
            # Draw the true state, whether it is read, a possible independent
            # reading, and channel availability. On erasure use mode zero.
            fit = switch = directed_fit = F(0)
            for true, exact, redraw, linked in product((0, 1), repeat=4):
                w = (alpha if exact else 1-alpha)*(live if linked else 1-live)/4
                act = (true if exact else redraw) if linked else 0
                fit += w*(act == true)
                switch += w*act
                directed_fit += w*bool(act and act == true)
            return fit, switch, directed_fit, 2*fit-fee
        human = actual(F(".95"), F(".96"), F(".08"))
        peer = actual(F(".98"), F(".98"), F(".06"))
        self.assertEqual(human, tuple(map(F, (".956", ".48", ".468", "1.832"))))
        gap = peer[-1]-human[-1]
        self.assertEqual(gap, F(".0684"))
        self.assertEqual((gap+F(".03"))/2, F(".0492"))
        for y, ceiling, grant in (
                (F("4.25"), F("4.40"), F("4.242")),
                (F("4.32"), F("4.40"), F("4.312"))):
            self.assertLess(y, ceiling-gap)
            self.assertEqual(y+2-2*human[0]-F(".2")*human[1], grant)
            self.assertGreater(grant, F(".15")*F("26.51"))
            self.assertLess(y-F(".1328"), F("4.20"))
        self.assertLess(F("4.37")-gap, F("4.32"))


if __name__ == "__main__":
    unittest.main()
