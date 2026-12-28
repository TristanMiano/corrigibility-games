"""Check the complete fee cycle in E15 notes 876–883 by exact evaluation.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from itertools import product
import unittest

if __package__:
    from .test_r0014_capacity import solve
else:
    from test_r0014_capacity import solve


def boundaries(n, d):
    h = [F(0), F(1)]
    while len(h) < n+3:
        h.append(2*h[-1]/d-h[-2])
    x, y, z = h[-1], h[-2], h[-3]
    t = 1/(1-d)
    s = 2*t/(x-z)
    m = 1+z/y
    return (s/(t*m), d*s/(2-d*t*m), d*t/(x+y), (y+z)/(x+y), 2*y/(d*(x-y)))


class PaidChanges(unittest.TestCase):
    def market(self, n, d, k, exit_rate, return_rate, extra=F(0)):
        # n counts positions beyond the central pair in the inner region.
        levels = [F(i)+F(1, 2) for i in range(-n-2, n+2)]
        end = levels[-1]
        m = len(levels)
        rows = [[F(i == j) for j in range(m)] for i in range(m)]
        sales = []
        output = []

        def fee(w):
            return k+extra*(abs(w) == end)

        for i, w in enumerate(levels):
            output.append(F(1 if w > 0 else -1))
            for u in (-1, 1):
                z = w+u
                if abs(w) == end:
                    prob = return_rate if abs(z) < end else F(0)
                elif abs(z) == end:
                    prob = exit_rate
                else:
                    prob = F(1)
                rows[i][i] -= (1-prob)*d/2
                if prob:
                    rows[i][i+u] -= prob*d/2
                sales.append((i, u, prob))
        v = solve(rows, output)
        income = [F(1) for _ in levels]  # net packet gain
        for i, u, p in sales:
            if p:
                income[i] += p*(d*u*(v[i+u]-v[i])-fee(levels[i]))/2
        net = solve(rows, income)

        for i, u, p in sales:
            w = levels[i]
            own = [w*v[j]+net[j] for j in range(m)]
            self.assertEqual(own[i], max(own))
            price_bound = [d*((w+u)*v[j]+net[j])-fee(w)*(j != i) for j in range(m)]
            if p < 1:
                self.assertEqual(price_bound[i], max(price_bound))
            if p:
                self.assertEqual(price_bound[i+u], max(price_bound))
            if extra and p in (0, 1):
                self.assertEqual(price_bound.count(max(price_bound)), 1)
        return [w*s+r for w, s, r in zip(levels, v, net)]

    def test_every_interval(self):
        for n, d in product(range(5), (F(1, 10), F(1, 5), F(1, 4))):
            high, low, star, gamma, h = boundaries(n, d)
            next_high = boundaries(n+1, d)[0]
            self.assertTrue(high > low > star > next_high > 0)
            for frac in (F(0), F(1, 2), F(1)):
                price = low+frac*(high-low)
                self.market(n, d, price, F(0), F(0))
                price = star+frac*(low-star)
                deficit = 2*star/d+(1/d-h)*(price-star)
                exit_rate = (2*star/(d*deficit)-1+gamma)/gamma
                self.assertTrue(0 <= exit_rate <= 1)
                self.market(n, d, price, exit_rate, F(0))
                price = star-frac*(star-next_high)
                edge = (1/d+h)*(star-price)
                deficit = 2*star/d+gamma*edge
                return_rate = 2*(1-d)*edge/(d*(deficit-edge))
                self.assertTrue(0 <= return_rate <= 1)
                base = self.market(n, d, price, F(1), return_rate)
                if 0 < frac < 1:
                    eta = 2*(star-price)*(1+d*h)
                    changed = self.market(n, d, price, F(1), F(0), eta)
                    self.assertEqual(base, changed)

    def test_four_positions(self):
        d, eta = F(1, 4), F(1, 100)
        self.assertEqual(boundaries(0, d)[:3], (d, F(1, 20), F(1, 27)))
        high = self.market(0, d, F(1, 10), F(0), F(0), eta)
        low = self.market(0, d, F(1, 30), F(1), F(0), eta)
        self.assertEqual(high[1], 2+F(1, 10))
        self.assertGreater(low[1], high[1])
        self.assertEqual(low[0], high[0])
        for n in range(5):
            z, p = n+F(1, 2), F(2, 7)
            weights = [F(i)+F(1, 2) for i in range(-n-1, n+1)]
            size = len(weights)
            rows = [[F(i == j) for j in range(size)] for i in range(size)]
            for i in range(size):
                for step in (-1, 1):
                    if 0 <= i+step < size:
                        rows[i][i+step] -= F(1, 2)
                    else:
                        rows[i][i] -= (1-p)/2
            time = solve(rows, [1]*size)
            prob = solve(rows, [0]*(size-1)+[p/2])
            for i, w in enumerate(weights):
                self.assertEqual(time[i], 2*(n+1)/p+z*z-w*w)
                self.assertEqual(prob[i], F(1, 2)+p*w/(2*(1+p*z)))
