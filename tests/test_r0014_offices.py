"""Exact finite checks of disclosures and the many-owner renewal (982–995, 1017–1020)."""

from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase


def agenda(theta):
    m = len(theta)
    h = [m - t for t in theta]
    r = [m - 1 - (m - 2) * t for t in theta]
    d = 1 + sum(x / y for x, y in zip(r, h))
    return h, r, [m / (d * x) for x in h]


def ceiling(m, s, share, squared):
    return s * share + (m - F(3, 2) * s) * squared


def floor_claim(m, s, share, squared):
    return -F(s, 2) + 2 * s * share + F(m - 3 * s, 2) * squared


def simplex_claim(m, h, j):
    rho = F(m - 2, 2 * m - 3)
    return j * rho / h + j * (j - 1) * (1 - rho) / (h * (h - 1))


class ManyOffices(TestCase):
    def test_evidence_externality(self):
        # Units of H with v=0. Before and after the demonstration, these
        # four types earn no screening rent. Compare full welfare directly.
        p = [F(3, 10), F(1, 10), F(9, 50), F(21, 50)]
        u = [F(1), F(1, 25), F(-1), F(-1, 4)]
        k = F(1, 2000)
        m0 = p[0] - p[2]
        m = m0 / (1 - p[1])
        for forecast in (m0, m):
            self.assertEqual([x for x in u if x * (forecast - x) > k], [u[1]])
        before = [-x * m0 for x in u]
        after = [-x * m if x != u[1] else -x * x - k for x in u]
        gain = sum(prob * (new - old) for prob, new, old in zip(p, after, before))
        self.assertEqual(gain, F(7, 100000))

    def test_many_owner_preparations(self):
        for m in range(2, 25):
            for shares in ([1] * m, [1] + [0] * (m - 1),
                           list(range(m)), [10] + [5] * (m - 2) + [1]):
                theta = [F(x, sum(shares)) for x in shares]
                h, r, coeff = agenda(theta)
                mean = sum(coeff) / m
                lam = (m * (1 - mean) / (m - 1)) ** 2
                lam += m * sum((x - mean) ** 2 for x in coeff)
                self.assertLess(lam, 1)
                if min(theta) == max(theta):
                    continue
                hi, lo = max(coeff), min(coeff)
                y = (1 - hi) / (hi - lo)
                incoming = [F(0)] * m
                incoming[coeff.index(hi)] = 1 + y
                incoming[coeff.index(lo)] = -y
                self.assertEqual(sum(incoming), 1)
                self.assertEqual(sum(x * g for x, g in zip(incoming, coeff)), 1)
                prepared = [(m * p - a) / b for p, a, b in zip(incoming, r, h)]
                self.assertEqual(sum(prepared), 1)
                self.assertEqual(sum(t * a for t, a in zip(theta, prepared)),
                                 m * m - 2 * m + 2)
                if m >= 4:
                    self.assertGreater(sum(a ** 2 for a in prepared),
                                       F(2 * (m - 2), m - 3))

    def test_core_identity(self):
        for m in range(4, 9):
            for a, b in product(range(7), repeat=2):
                if a + b > 6:
                    continue
                x = [F(a, 6), F(b, 6), F(6 - a - b, 6)] + [F(0)] * (m - 3)
                c = [ceiling(m, 1, q, q * q) for q in x]
                pivot = x.index(max(x))
                charges = c[:]
                charges[pivot] += F(m, 2) - sum(c)
                reduced = sum(c) >= F(m, 2)
                direct = True
                for s in range(1, m):
                    for group in combinations(range(m), s):
                        q = sum(x[i] for i in group)
                        cap = ceiling(m, s, q, q * q)
                        direct &= sum(charges[i] for i in group) <= cap
                        if pivot not in group and 0 < q < F(1, 3):
                            reduced &= sum(c[i] for i in group) >= floor_claim(
                                m, s, q, q * q)
                self.assertEqual(direct, reduced)
        q = F(1, 4)
        loss = floor_claim(49, 3, q, q ** 2) - 3 * ceiling(49, 1, q/3, (q/3)**2)
        self.assertEqual(loss, F(1, 96))

    def test_dimension_tradeoff(self):
        # Exchangeability reduces checking all subsets to their sizes
        # and their numbers of active members.
        for m in range(4, 25):
            for h in range(3, m + 1):
                for j in range(h + 1):
                    squared = simplex_claim(m, h, j)
                    q = F(j, h)
                    for s in range(j, j + m - h + 1):
                        cap = ceiling(m, s, q, squared)
                        self.assertGreaterEqual(cap, m * q / 2)
                        if h == m:
                            self.assertEqual(cap - F(s, 2), F(
                                3 * s * (s - 1) * (m - s), 2 * m * (2 * m - 3)))

    def test_price_of_a_wider_writer(self):
        m, x, delta = 9, F(1, 4), F(1, 2)
        terms = ((x, 1), (F(1, 8), 8))
        self.assertLess(simplex_claim(m, m, 1), x ** 2)
        self.assertLess(sum(k * a * a for a, k in terms),
                        F(m - 2, 2 * m - 3) * sum(k * a for a, k in terms)**2)
        price = m + delta * sum(k * k * a for a, k in terms)
        self.assertEqual(price, F(105, 8))
        next_work = sum(k * (k * a)**2 / 2 for a, k in terms)
        net_gap = m * (1 + delta) - price - delta * (F(m, 2) - next_work)
        self.assertEqual(net_gap, F(9, 64))
        self.assertGreater(net_gap, F(1, 8))


class FurtherDepartures(TestCase):
    def test_stability_against_each_departure_size(self):
        # Direct recursive veto computation and independent all-group
        # inequalities (678) to (682), keeping integer doubled scores.
        sums = [0, 1]
        cubes = 1
        sizes = [1]
        for m in range(2, 10001):
            claim = 1 + 2 * sums[m-1]
            other_departure = 2 + 2 * sums[m-1] - F(cubes, m-1)
            self.assertLessEqual(other_departure, claim)
            if m**3 - (m-1)*claim >= claim:
                k = sizes[-1]
                if m >= 3:
                    self.assertTrue((m-2)**2 < 2*k*(k-1) <= (m-1)**2)
                if m >= 5:
                    self.assertEqual((4 + 2*sums[m-2]) - claim, 1)
                    worst = max(s*s + 2*sums[m-s] for s in range(1, m))
                    self.assertEqual(worst <= m*m, 2*m >= 3*k)
                sizes.append(m)
                sums.append(m*m)
                cubes = m**3
            else:
                sums.append(sums[-1] + 1)
                cubes += 1
        self.assertEqual(sizes[:9], [1, 2, 3, 5, 8, 12, 18, 26, 38])

    def test_price_for_delaying_the_draw(self):
        u = F(1, 2) + 1 + 9
        initiator = F(125, 2) - 4*u
        pair = [2 + 9] * 2
        early = [initiator, u, u, u, u]
        post = sum(early) / 5
        self.assertLess(sum(pair), 2*post)
        prices, work = [], []
        for h in range(5):
            split = u + (initiator if h < 2 else u) < sum(pair)
            groups = (2, 3) if split else (5,)
            prices.append(5 + F(sum(s*s for s in groups), 10))
            work.append(F(sum(s**3 for s in groups), 100))
        self.assertEqual(sum(prices) / 5, F(339, 50))
        gain = prices[0] - work[0] - (sum(prices) - sum(work)) / 5
        self.assertEqual(gain, F(9, 50))
