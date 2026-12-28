"""Local checks for 996–1002, run via python3 -m unittest discover -s tests -p 'test_r0014_patience.py'."""

from fractions import Fraction as F
from itertools import product
from math import atan, cos, log, pi, sqrt
from unittest import TestCase


def midpoint(function, size=2048):
    return sum(function((i + 0.5) / size) for i in range(size)) / size


def leading(rates, t):
    return max((rates[i] ** (t - i), i) for i in range(t + 1))[1]


class Persistence(TestCase):
    def test_no_return_above_one(self):
        # Include rates both smaller and greater than one. Check a direct
        # finite envelope against the alternative log-loss criterion (619).
        for rates in product((F(3, 4), F(5, 4), F(3, 2)), repeat=6):
            winners = [leading(rates, t) for t in range(len(rates))]
            past = set()
            previous = None
            for s, i in enumerate(winners):
                def loss(k):
                    return k * log(2) + (s - k) * log(2 / rates[k])

                self.assertAlmostEqual(loss(i), min(loss(k) for k in range(s + 1)))
                if rates[i] ** (s - i) > 1 and i != previous:
                    self.assertNotIn(i, past)
                    past.add(i)
                    previous = i

    def test_projection_crosses_at_a_different_date(self):
        # A negative weight from date 4, only 1/4 as aligned with the
        # test contrast, takes over strictly later in that ranking.
        def change(scale):
            return next(t for t in range(5, 60)
                        if scale * F(3, 2) ** (t - 4) > F(5, 4) ** t)
        self.assertEqual((change(1), change(F(1, 4))), (9, 17))

    def test_geometric_grid(self):
        # Transform the integral in (622) with y=z^alpha and approach
        # (629). Compare the special homogeneous formula separately.
        for h in (1.1, 2, 5):
            p = midpoint(lambda z: 1 / (1 + (h - 1) * z * z))
            self.assertAlmostEqual(p, atan(sqrt(h - 1)) / sqrt(h - 1), places=7)
        for a in (0.25, 1, 3, 10):
            n = 50000
            q = 2 ** (1 / n) - 1
            rate = n * midpoint(lambda y: q * y ** (1 + 1 / a)
                                / (1 + q * y ** (1 + 1 / a)))
            self.assertAlmostEqual(rate, a * log(2) / (2 * a + 1), places=5)

    def test_occupation_variance(self):
        # (632) after the angle substitution. Changed end values in
        # the original integral are immaterial.
        ratio = pi * midpoint(lambda x: x * pi / 2 * cos(x * pi / 2) ** 2)
        self.assertAlmostEqual(ratio, pi ** 2 / 8 - 0.5, places=6)
