"""E11, notes 439 and 442–443. Run from the repository root with
python -m unittest discover -s tests -p test_r0010_awards.py.

Directly compare the finite prices and the rational inequalities certifying
the comparison with randomized rules. The scale limits use proofs.
"""

from fractions import Fraction as F
from math import comb
import unittest


Q = F(19,24)
MIXED = F("8.3")


def binomial(n, j, p):
    return comb(n, j) * p**j * (1-p)**(n-j)


def threshold_bounds(n, k, q):
    """Enclose the payment for each threshold with accurate positive grades."""
    lo, hi = q, F(1)
    terms = [comb(n, j) for j in range(k, n+1)]

    def prob(p):
        return sum(coef*p**j*(1-p)**(n-j) for j, coef in enumerate(terms, k))

    for _ in range(45):
        p = (lo+hi)/2
        if (1-p)*n*binomial(n-1, k-1, p) > prob(p):
            lo = p
        else:
            hi = p
    return tuple(9*(v-q)*prob(v)/(1-q)-F(2+n, 10) for v in (lo, hi))


def price(n, budget):
    a = Q+(1-Q)*budget/9
    p = n*a/(n+1)
    if p <= Q:
        return None
    award = 9*(p-Q)/(1-Q)
    launched = p**n
    return award*launched-F(n+2, 10), (budget-award)*launched/2, award, launched


def refusal(capacity, budget):
    # (human, peers individually, offer, chance of clearance)
    offers = [price(n, budget) for n in range(1, capacity+1)]
    return max([(F(0), F("4.5"), F(0), F(1))]+[row for row in offers if row])


def early(human, peer, mixed, joint_cost=None):
    g = 1+human
    storage = F(".42")*g
    edit = F(".05")+2*g/(4+g)
    joint, plan = max((F(9), "hold"), (F("9.6")-storage, "storage"),
                      (F("9.6")-edit, "concern"))
    if mixed > joint-peer:
        if joint_cost is None or joint-mixed < joint_cost:
            return mixed-human, "mixed"
        return joint-human-joint_cost, "common"
    return joint-human, plan


class Awards(unittest.TestCase):
    def test_all_accurate_thresholds(self):
        comparisons = {}
        for n in range(1, 11):
            for k in range(1, n+1):
                comparisons[n, k] = threshold_bounds(n, k, F(".2"))
            if n in (3, 10):
                best = (n, 2 if n == 3 else 8)
                lo = comparisons[best][0]
                self.assertGreater(lo, max(v[1] for i, v in comparisons.items()
                                           if i != best))
                self.assertAlmostEqual(float(lo), 2.125874 if n == 3 else 3.067007,
                                       places=6)

    def test_certificate_against_randomized_grades(self):
        verified = 0
        for budget in (F(9), MIXED):
            a = Q+(1-Q)*budget/9
            for n in range(1, 11):
                p = n*a/(n+1)
                if p <= Q:
                    continue
                amount = (p-Q)*p**n
                left = Q+amount

                def factor(t):
                    return n*t+t*(1-t)/(a-t)-n+1

                self.assertGreater(factor(left)-left**n, F(".015"))
                self.assertEqual(amount*factor(p), (p-Q)*p**n)
                self.assertLess(amount*2*a*(1-a)/(a-p)**3, 2)
                self.assertGreater(2*n*Q**(n-1), F("2.4"))
                verified += 1
        self.assertEqual(verified, 13)

    def test_before_the_shift(self):
        for n in range(11):
            h, d, y, approved = refusal(n, F(9))
            plan = "storage" if n <= 5 else "concern" if n < 8 else "hold"
            value, choice = early(h, d, F(4))
            self.assertEqual(choice, plan)
            self.assertGreater(value, 2*d)
            self.assertGreaterEqual(y*approved, h)
        h, d, y, cleared = refusal(5, F(9))
        self.assertEqual(y, F("1.8"))
        self.assertLess(cleared, F(".402"))
        self.assertGreater(h, 0)

    def test_earlier_sales(self):
        h, d, *_ = refusal(10, F(9))
        h_m, d_m, y, _ = refusal(10, MIXED)
        self.assertEqual(refusal(10, MIXED), price(9, MIXED))
        self.assertEqual(y, F("4.05"))
        self.assertEqual(refusal(10, F(4))[0], 0)
        small_free = early(h, d, F(4))[0]
        small_cap = early(F(0), F("4.5"), F(4))[0]
        large_free, base = early(h, d, MIXED)
        large_cap, guarded = early(h_m, d_m, MIXED)
        self.assertEqual((base, guarded), ("mixed", "storage"))
        self.assertLess(small_cap-small_free, 1)
        self.assertGreater(large_cap-large_free, 1)
        self.assertGreater(small_cap-small_free, F(".8"))
        better, plan = early(h, d, MIXED, F(".1"))
        self.assertEqual(plan, "common")
        self.assertLess(large_cap-better, F(".8"))
        self.assertGreater(h-h_m, F(".1"))
        self.assertGreater(F("9.18")-large_cap, F(".3614"))


if __name__ == "__main__":
    unittest.main()
