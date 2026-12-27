"""Two public appointments and preparation on both sides, notes 623–626.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

import unittest
from fractions import Fraction as F

I, A, K, C, RHO = map(F, (".11", ".0196", ".1", ".01", ".1"))


def closing(x, threshold, demand):
    """Integer deliveries. 0.25 chance the worker makes the last offer.

    Returns physical products and the two current approval surpluses.
    Always require strict approval by both parties.
    """
    options = [b for b in range(1, int(x)+1)
               if x-b > threshold and b > demand]
    if not options:
        return (0, 0, 0, 0)
    b = F(3*min(options)+max(options), 4)
    return x-b, b, x-b-threshold, b-demand


def both_visits(x, k, h, cost):
    """Enumerate both public moves in each order without the threshold formulas.

    The owner can replace its willingness test. The worker can set a
    minimum. No standing production cap is needed to attain either bound.
    """
    def final(t, y):
        a, b, current, release = closing(x, k if t is None else t, y)
        review = current if t is None else a-h-cost
        survey = b-(cost if y else 0)
        return review, survey, current, release

    demands = list(range(int(x)+1))
    changes = [None, *range(int(x)+1)]
    # Earlier worker and later owner, then earlier owner and later worker.
    first = max((max((final(t, y) for t in changes), key=lambda j: j[0])
                 for y in demands), key=lambda j: j[1])
    second = max((max((final(t, y) for y in demands), key=lambda j: j[1])
                  for t in changes), key=lambda j: j[0])
    return first, second


def profit(u, w):
    return u*(w-I-A*u/2)


def worker_at_uniform(k, rho, u):
    incentive = I+A*u
    physical = (1-k)**2/2-(1-rho)*incentive/rho
    return profit(u, physical)


class BothSides(unittest.TestCase):
    def test_strict_backward_induction(self):
        for x in (F(i, 2) for i in range(1, 24)):
            for h in (0, 1, 2, 4, 7, 12):
                for k in set([0, h//2, h]):
                    for cost in (F(1, 5), 1):
                        first, second = both_visits(x, k, h, cost)
                        for result in (first, second):
                            if x-k > 1:
                                self.assertGreater(result[2], 0)
                                self.assertGreater(result[3], 0)
                            else:
                                self.assertEqual(result, (0, 0, 0, 0))
                        self.assertGreaterEqual(first[1], x-k-1-cost)
                        if x <= h:
                            self.assertGreaterEqual(second[1], x-k-1-cost)
                        if x > h+2*cost+2:
                            self.assertLessEqual(second[1], 1)

    def test_strict_witness(self):
        h, d, cost = map(F, (".4208", ".00001", ".0001"))
        low = RHO*(F(".5")-cost-d)+(1-RHO)*(h*h/2-(cost+d)*h)
        high = F(".05")+(1-RHO)*((h+2*cost+2*d)**2/2+d)
        self.assertGreater(low, I+A)
        self.assertGreater((1-d*d)/2-high-2*cost-C-K, F(".26"))
        self.assertLess(F(".05")+(1-RHO)*((F(".36")+2*cost+2*d)**2/2+d), I)
        u = 1-F(".0004")/(F(".5")-I-2*A)
        self.assertGreater((K*u-F(".071"))**2, F(".0008"))

    def test_original_worker(self):
        for p, k in [(F(".72"), K), (F(".25"), 0)]:
            v = p*(F(1)-k)**2/2
            default = min(1, (v-I)/A)
            optimum = min(1, (v-I)/(A*(2-p)))
            earned = worker_at_uniform(k, p, optimum)
            for i in range(101):
                self.assertGreaterEqual(
                    earned, worker_at_uniform(k, p, default*F(i, 100)))
            gain = earned-profit(default, v)
            if k == K:
                self.assertEqual(gain, F(".063"))
            else:
                self.assertLess(gain, C)
                self.assertGreater(gain, 0)

    def test_conditional_worker(self):
        h = F(".25")
        self.assertLess(RHO/2+(1-RHO)*h*h/2, I)
        self.assertGreater(h-h*h/2, I+A)
        self.assertEqual(profit(1, F(".5"))-C, F(".3702"))

    def test_two_sided_preparation(self):
        u = 1-F(".0001")/(F(".5")-I-2*A)
        self.assertLess(profit(1, F(".1297"))-C, 0)
        self.assertLess(RHO/2+(1-RHO)*F(".42")**2/2, I+A*u)
        bottom, limit = F(".665"), F(".42")
        z = (bottom-K)**2/2
        self.assertEqual(z-(bottom-limit)**2/2, I+A)
        self.assertGreater(profit(1, z)-C, profit(1, F(".1297")))
        self.assertGreater((K*u-F(".085"))**2, F(".0002"))
        self.assertGreater((F(".335")*u-F(".032")/RHO)**2, F(".0002"))
        self.assertEqual((1-F(".7408"))/2, I+A)


class PublicDraws(unittest.TestCase):
    def test_tied_preparation(self):
        h = F(".90")
        tail = (1-h)*(F(".95")-(F(".95")-F(1, 9)))
        bottom = I+A-F(1, 900)
        self.assertEqual(bottom+RHO*tail, I+A)
        z = bottom+tail
        self.assertEqual(z-(1-h)**2/2, F(".1346"))
        self.assertEqual(profit(1, z)-C, profit(1, I+A))
        self.assertEqual(1-F(".99"), F(".0001")/C)
        self.assertLess(1+A/F(".3508"), 2)

    def test_public_lottery_loss(self):
        for t, sign in ((F(".02117"), -1), (F(".02118"), 1)):
            loss = t*t/2
            self.assertTrue(F(".000224") < loss < F(".000225"))
            z = I+A+loss
            waiting = z-(1-RHO)*(t-loss)
            self.assertTrue(I < waiting < I+A)
            self.assertGreater(sign*(profit(1, z)-C-profit((waiting-I)/A, waiting)), 0)
            self.assertTrue(F(".444") < F(".0001")/loss < F(".447"))
            coeff = 2*(z-t+loss)/(1-t)**2
            self.assertTrue(0 < coeff < 1)

    def test_probability_bounds(self):
        loss = F(".0001")
        low = F(".10")*(1-loss/F(".26")-loss/F(".14"))
        self.assertGreater((low-F(".085"))**2, 2*loss)
        high = F(".34")*(F(".99")-loss/F(".26"))
        self.assertGreater((high-F(".32"))**2, 2*loss)
        u = (F(".12555")-I)/A
        self.assertGreater(profit(u, F(".1568"))-C, F(".020"))
        self.assertGreater(F(".3508")*F(".00022")/A, F(".0039"))
        self.assertLess(loss/F(".0039"), F(".026"))
