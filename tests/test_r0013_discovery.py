"""Discovery, review and stochastic release, notes 620–622.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest

I, A, K, C, D = map(F, (".11", ".0196", ".10", ".01", ".65"))


def review(p, k, j, d=F(1)):
    """Integrate each optimized branch from the direct cap deviation.

    With thresholds at or above d, select the ordinary route here (including
    the tie). A late cap can still deliver x and avoids burning d.
    """
    threshold = min(k, d)
    # x - k - j > (1-p)(x - threshold)
    boundary = min(F(1), threshold+(k+j-threshold)/p)
    low = (boundary-threshold)**2/2
    high = (1-boundary)*((1+boundary)/2-k-j)
    joint = (1-threshold**2)/2
    net_worker = p*low
    product = joint-net_worker-j*(1-boundary)
    if k >= d:
        product -= d*(boundary-threshold)
    acting = (1-p)*low+high
    u = min(F(1), max(F(0), (net_worker-I)/A))
    return net_worker, product, acting, u


class PublicReview(unittest.TestCase):
    def test_cap_and_discovery(self):
        for p, j in [
            (F(".72"), F(".40")), (F(".25"), F(".245")),
            (F(".27"), F(0)), (F(".30"), F(".3")),
            (F(".72"), F(".30")), (F(".99"), F(".78"))
        ]:
            for d in [D, F(1)]:
                upper = max(p*(1-d)**2/2, min(p/2, j**2/(2*p)))
                peak = 0
                for k in (F(i, 100) for i in range(101)):
                    v, b, w, u = review(p, k, j, d)
                    peak = max(peak, v)
                    if k < d:
                        self.assertEqual(v, p*min(1-k, j/p)**2/2)
                        self.assertEqual(b-w, k*(1-k))
                    else:
                        self.assertEqual(u, 0)
                self.assertEqual(peak, upper)
                self.assertEqual(peak > I, p/2 > I and j*j > 2*I*p)

    def test_chosen_early_standards(self):
        for p, j, best, search, edit in [
            (".25", ".245", ".02", F(201, 392), True),
            (".25", ".24", ".04", F(13, 49), False),
            (".72", ".432", ".40", F(1), True),
            (".72", ".40", ".40", F(25, 441), False),
        ]:
            p, j, best = map(F, (p, j, best))
            _, b, _, u = review(p, best, j, D)
            self.assertEqual(u, search)
            _, _, w, wait = review(p, K, j, D)
            for t in (F(i, 500) for i in range(501)):
                _, a, _, e = review(p, t, j, D)
                self.assertGreaterEqual(b*u, a*e)
            self.assertEqual(b*u-C-K > w*wait, edit)


class ConditionalOpenness(unittest.TestCase):
    def test_design_and_substitutes(self):
        p, mu = F(".27"), F(".50")
        target = I+A
        bound = mu-target
        alpha = 1-target/(p*mu)
        self.assertEqual(alpha, F(".04"))
        self.assertLess(alpha, K)
        self.assertEqual(p+(1-p)*alpha, F(".2992"))
        self.assertEqual((1-p)*(1-alpha)*mu, F(".3504"))
        for a in (F(i, 1000) for i in range(1001)):
            u = min(F(1), max(F(0), (a-I)/A))
            self.assertGreaterEqual(bound, u*(mu-a))
        early = bound-K-C
        bonus = (1-K)**2/2-target
        self.assertEqual(early, F(".2604"))
        self.assertEqual(bonus-early, F(".015"))
        self.assertGreater(bound-F(".09"), early)
        self.assertLess(bound-F(".15"), early)
        self.assertEqual(review(p, K, F(0), D)[-1], 0)

    def test_randomized_release(self):
        alpha, r = F(".04"), F("1.1")
        self.assertLess(K+F(".005"), I)
        for x in (F(i, 100) for i in range(1, 101)):
            gross = r+x
            k = alpha*x*gross/(gross-alpha*x)
            self.assertLess(k, F(".042"))
            self.assertGreater(gross**2/(gross+alpha*x)-r, (1-alpha)*x)
            q_worker = 1-alpha*x/gross
            q_owner = r/gross
            self.assertEqual((1-q_worker)*gross-q_worker*k, 0)
            self.assertEqual(q_worker*gross-r, (1-alpha)*x)
            self.assertEqual(q_owner*gross-r, 0)
            self.assertEqual((1-q_owner)*gross-q_owner*k, x-r*k/gross)
            self.assertLess(0, x-r*k/gross)
            self.assertLess(q_owner, q_worker)

    def test_necessary_count(self):
        loss, expense = F(".00001"), F(".005")
        u_min = 1-loss/(F(".5")-I-2*A)
        skipped_upper = F(".00448")
        self.assertGreater(skipped_upper**2, 2*loss)
        penalty = skipped_upper+loss/expense
        total = u_min*(F(11, 16)-F(1, 4))-penalty
        more = u_min*(F(".05")*(F(22, 23)-F(1, 4))-F(".0125"))-penalty
        self.assertGreater(total, F(".430"))
        self.assertGreater(more, F(".016"))
