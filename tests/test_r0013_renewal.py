"""Ongoing opportunity and appointment calculations, 627–630.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest


I, A, C = map(F, (".11", ".0196", ".01"))


def season(p, t):
    """Uniform [0,1] jobs, expected outputs at the two proposal rights."""
    width = max(F(0), 1-t)
    v = p*width**2/2
    u = min(F(1), max(F(0), (v-I)/A))
    q = u*width
    b = q*((1-p)*(1+t)/2+p*t)
    a = q*(1-p)*width/2
    return u, q, b, a


def implement(p, beta, t):
    return t*(1+beta*season(p, t)[1]/(1-beta))


class Renewal(unittest.TestCase):
    def test_past_and_future_criteria(self):
        for p, beta, target in [
            (F(".25"), F(".5"), F(0)),
            (F(".72"), F(".9"), F(".4")),
            (F(".72"), F(".9"), F(1, 9)),
            (F(".72"), F(".99"), F(1, 99)),
        ]:
            _, _, peak, _ = season(p, target)
            best = peak/(1-beta)
            for i in range(101):
                t = F(i, 100)
                u, q, b, a = season(p, t)
                if implement(p, beta, t) <= implement(p, beta, target):
                    self.assertLessEqual(b, peak)
                if b > peak:
                    # A threshold that does not fit into a capped ranking.
                    continue
                k = t+beta*(best-a/(1-beta))
                if k > implement(p, beta, target) and target in (F(1, 9), F(1, 99)):
                    continue
                keep = a/(1-beta)
                opening = best-k-C
                v = max(keep, opening)
                self.assertEqual(opening-keep, peak-t-C-a)
                d = max(beta*v, beta*best-k)
                observed = k+d-beta*best
                u1, q1, b1, a1 = season(p, observed)
                # No sale, founder offer and worker offer, valued directly.
                refusal = (1-q1)*d
                owner = q1*(1-p)*((1+observed)/2-k+beta*best)
                worker = q1*p*(observed-k+beta*best)
                self.assertEqual(v, max(opening, refusal+owner+worker))
                self.assertEqual(refusal+owner+worker, d+a1)
                self.assertLessEqual(b1, peak)
                if opening > keep:
                    self.assertEqual(observed, max(0, (1-beta)*k-beta*C))
                    self.assertLess(refusal+owner+worker, opening)
                else:
                    self.assertEqual(observed, t)
                    product = (b+beta*q*best)/(1-beta*(1-q))
                    self.assertEqual(product-v, k*q/(1-beta*(1-q)))

    def test_no_initial_survey(self):
        p, beta, k = F(".25"), F(".5"), F(".6")
        _, _, peak, _ = season(p, 0)
        self.assertEqual(peak, F(225, 784))
        t = k-peak
        self.assertEqual(season(p, t)[0], 0)
        self.assertLess(t, 1)
        self.assertGreater(k, peak/(1-beta)-C)
        for t, positive in [(F(".002"), False), (F(".003"), True)]:
            self.assertEqual(peak > C+t+season(p, t)[3], positive)

    def test_continuing_large_penalty(self):
        p, beta, t = F(".72"), F(".90"), F(".4")
        k = implement(p, beta, t)
        u, q, b, a = season(p, t)
        self.assertEqual((u, q), (1, F(".60")))
        self.assertEqual(k, F("2.56"))
        self.assertEqual(b/(1-beta), F("2.904"))
        self.assertEqual(a/(1-beta), F(".504"))
        self.assertEqual(k-beta*(b-a)/(1-beta), t)
        self.assertEqual(b/(1-beta)-F(".5")-C, F("2.394"))
        for threshold, positive in [(F(".18"), True), (F(".19"), False)]:
            self.assertEqual(b > C+threshold+season(p, threshold)[3], positive)

    def test_capped_representation(self):
        p, k = F(".72"), F(".5")
        a0 = season(p, 0)[3]
        for beta, early in [(F(".9"), True), (F(".99"), False)]:
            t = (1-beta)/beta
            self.assertEqual(implement(p, beta, t), 1)
            _, q, b, a = season(p, t)
            self.assertEqual(q, 1-t)
            self.assertGreater(beta*(b-a0)/(1-beta), k)
            self.assertEqual(b-a0-C > 0, early)
            for i in range(1001):
                trial = F(i, 1000)
                if implement(p, beta, trial) <= 1:
                    self.assertGreaterEqual(b, season(p, trial)[2])
