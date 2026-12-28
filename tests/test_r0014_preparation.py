"""Enduring forecasts and purchased precision, 1003–1016.

Run python3 -m unittest discover -s tests -p 'test_r0014_preparation.py'.
"""

from fractions import Fraction as F
from itertools import product
from math import exp, expm1, log
from unittest import TestCase


def error(j, bits):
    # Uniform X in the dyadic range of reciprocal rarity. Conditional
    # means of exp(-delay*X) integrated exactly over each reading cell.
    # mu=1/2 and delta*rho^2=1/2. Truncate only a geometric delay tail.
    width = 2 ** (j - bits)
    value = 0.0
    for index in range(2**bits):
        low = 1 / (2**j + (index + 1) * width)
        high = 1 / (2**j + index * width)
        weight = 2 ** (j + 1) * (high - low)
        for delay in range(1, 98):
            z = delay * (high - low)
            variance = -expm1(-2 * z) / (2 * z) - (expm1(-z) / z) ** 2
            value += weight * 2.0 ** (-delay) * exp(-2 * delay * low) * variance
    return value / 8


class Preparation(TestCase):
    def test_batch_value_against_all_draws(self):
        rates = (F(1), F(3, 2), F(5, 3))
        delta = F(1, 4)
        cost = F(5, 4)
        benefits = [min(cost, F(1, 2) / (1 - delta * r * r)) for r in rates]
        average = [sum(max(row) for row in product(benefits, repeat=m)) / 3**m
                   for m in range(1, 7)]
        for m in range(1, len(average)):
            integral = sum((b - a) * F(i, 3) ** m * (1 - F(i, 3))
                           for i, (a, b) in enumerate(zip(benefits, benefits[1:]), 1))
            self.assertEqual(average[m] - average[m - 1], integral)

    def test_welfare_of_measuring_only_patience(self):
        # Two rates, one common direction with bias and one fair sign.
        # Compare direct production and paid service on a finite calendar
        # with (641) and the change predicted in (654).
        rates = (F(1), F(3, 2))
        options = tuple(product(rates, (-1, 1)))
        delta = F(1, 4)
        mu = F(3, 5)
        n = 3
        founder = (F(2, 3), F(4, 5))
        values = []
        for observed in (False, True):
            total = predicted = F(0)
            for history in product(options, repeat=n):
                for t in range(n):
                    h = []
                    forecast = []
                    for i in range(t + 1):
                        r, sign = history[i]
                        age = t - i
                        z = r**age
                        h.append((mu * z, sign * F(4, 5) * z))
                        expected = z if observed else sum(r0**age for r0 in rates) / 2
                        forecast.append((mu * expected, 0))
                    x = [founder[d] + sum(a[d] - b[d] for a, b in zip(h, forecast))
                         for d in (0, 1)]
                    gain = -sum((a - f) ** 2 for a, f in zip(x, founder)) / 2
                    # Accrue the prepaid sale at its physical service dates.
                    income = sum(a * a + b * b for a, b in h)
                    total += delta**t * (income + gain)
                    predicted += delta**t * (income + sum(a * a for a, _ in forecast)) / 2
            self.assertEqual(total, predicted)
            values.append(total / len(options)**n)
        improvement = sum(delta**t * mu**2 * (rates[1]**k - rates[0]**k)**2 / 8
                          for t in range(n) for k in range(t + 1))
        self.assertEqual(values[1] - values[0], improvement)

    def test_missed_reading(self):
        # With just the initial buyer unresolved and r uniform on [1,3/2],
        # compare actual influence with the continuous forecast in (644).
        r = F(7, 5)
        for t in (5, 300):
            moment = 2 * (F(3, 2)**(t + 1) - 1) / (t + 1)
            if t == 5:
                self.assertGreater(r**t, moment)
            else:
                self.assertLess(r**t / moment, F(1, 10000))

    def test_critical_cell_ratio(self):
        # alpha=p=1 with i=0 and observation date t=(j+1)^2.
        # Conditional ratio tends to B(1,z).
        for z in (0.1, 0.5, 0.9):
            j = 100000
            relative_width = (j + 1) / j
            ratio = exp(relative_width * z) * (-expm1(-relative_width)) / relative_width
            self.assertAlmostEqual(ratio, exp(z) * (1 - exp(-1)), places=4)

    def test_cost_of_the_last_bit(self):
        # (665) gives the asymptotic constant for this analytic law.
        constant = 0.25 / 24 * 6 * (31 / 80)
        for j in (5, 6, 7):
            price = 1.5 * constant * 2 ** (-4 * j)
            values = [error(j, bits) + bits * price for bits in range(j + 3)]
            self.assertEqual(min(range(len(values)), key=values.__getitem__), j)
        self.assertAlmostEqual(error(7, 7) * 2**28 / constant, 1, delta=0.07)

    def test_growth_changes_log_rate(self):
        # alpha=1. Integrate the exact H for nearby observation dates
        # against the Beta(1,P) law, at several market growth powers.
        n = 4096
        h = 1.00001
        for power in (1, 2, 4):
            result = 0.0
            for i in range(n):
                z = (i + 0.5) / n
                H = ((1 + (h - 1) * z)**(power + 1)
                     + (h - 1) * (1 - z)**(power + 1)) / h
                result += power * (1 - z)**(power - 1) * (1 - 1 / H)
            self.assertAlmostEqual(result / n / log(h), power / (2 * power + 1), places=5)


class PreparedStandingRule(TestCase):
    def test_two_private_target_optimizations(self):
        # Delayed one-dimensional service, T=1 and the new visitor wants +1.
        # Each target is scored against that decision maker's own reference.
        for fee in (F(1, 4), F(3, 4)):
            points = [F(j, 8) for j in range(-40, 41)]

            def outputs(base):
                # Service beyond the base is the price cap. Loss is
                # measured after a single contribution to this goal.
                return [(p - base - (p - base - 1)**2 / 2 - fee, p,
                         p - base - fee)
                        for p in points if p > base] + [(1, base + 1, 1)]

            standing, founder = [], []
            for w in points[8:-16]:
                _, p, money = max(outputs(w))
                standing.append((money - (p - 1)**2 / 2 - fee * (w != 0), w, p))
                founder.append((money - p**2 / 2, w, p))
            low = fee < F(1, 2)
            self.assertEqual(max(standing), (F(3, 2) if low else 1, -int(low), 1))
            self.assertEqual(max(founder), (F(7, 4) if low else 1, -1 - int(low), 0))

    def test_free_commissioning_vs_timer(self):
        b, f, k, travel = F(1, 2), F(1, 4), F(1, 4), F(3, 4)
        delta, writer = F(1, 2), F(2)
        L = 2 * b
        net = 2 * L - 2 * f
        prior = (net - b) / (1 - delta)
        self.assertEqual(max(2 * L - f + delta * prior, L / (1 - delta) - writer), F(11, 4))
        self.assertEqual(L + delta * (L - b) / (1 - delta), F(3, 2))
        subsidy = min(L, b - f + k) + travel
        self.assertLess(net - L - travel, 0)
        self.assertEqual(subsidy, F(5, 4))
        self.assertEqual(net - subsidy, F(1, 4))
        self.assertEqual(2 * L - f + (b - f) - subsidy - 4 * b, F(-5, 4))
