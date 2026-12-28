"""Finite exact checks for 968–973, including arbitrary compensated trades."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from unittest import TestCase


def virtual_values(law):
    # One tail at a time. Keep separate entries for the two signs.
    result = {0: F(0)} if 0 in law else {}
    for sign in (-1, 1):
        mag = sorted(sign * t for t in law if sign * t > 0)
        mass = [law[sign * x] for x in mag]
        blocks = []
        for i, x in enumerate(mag):
            gross = mass[i] * x
            if i + 1 < len(mag):
                gross -= sum(mass[i + 1:]) * (mag[i + 1] - x)
            blocks.append((gross, mass[i], [sign * x]))
            while len(blocks) >= 2:
                (a, p, left), (b, q, right) = blocks[-2:]
                if a * q <= b * p:
                    break
                blocks[-2:] = [(a + b, p + q, left + right)]
        for amount, prob, types in blocks:
            result.update(dict.fromkeys(types, sign * max(F(0), amount / prob)))
    return result


def minimum_rents(types, shifts):
    # Solve the incentive constraints as path inequalities on a full
    # directed graph, independent of the formula for an optimal menu.
    rents = [F(0) for _ in types]
    for _ in types:
        new = [max(r + (ti - tj) * y for tj, y, r in zip(types, shifts, rents))
               for ti in types]
        if new == rents:
            return rents
        rents = new
    raise AssertionError("Positive cycle")


def moments(law, values):
    mean = sum(law[t] * values[t] for t in law)
    second = sum(law[t] * values[t] ** 2 for t in law)
    return mean, second, second - mean ** 2


class ScreeningChecks(TestCase):
    def test_brute_optimality(self):
        # Some types are offered quantities in the wrong direction,
        # or at zero. Service and money in units of the horizon sum.
        for weights in [
            {-4: 2, -1: 1, 0: 1, 1: 1, 3: 2},
            {-1: 1, 1: 6, 2: 1, 3: 3},
            {-3: 4, -2: 1, -1: 3, 1: 2, 2: 1},
        ]:
            law = {F(k): F(v, sum(weights.values())) for k, v in weights.items()}
            score = virtual_values(law)
            types = sorted(law)
            target = tuple(score[t] for t in types)
            grid = sorted({F(-2), F(-1), F(0), F(1), F(2), *target})
            optimum = moments(law, score)[1] / 2
            for shifts in combinations_with_replacement(grid, len(law)):
                rents = minimum_rents(types, shifts)
                old_gain = sum(
                    law[t] * (t * y - r - y ** 2 / 2)
                    for t, y, r in zip(types, shifts, rents)
                )
                self.assertLessEqual(old_gain, optimum)
                self.assertEqual(old_gain == optimum, shifts == target)

    def test_pooled_deviations_and_variances(self):
        for weights in product(range(1, 4), repeat=5):
            law = {F(t): F(k, sum(weights))
                   for t, k in zip((-3, -1, 1, 2, 3), weights)}
            score = virtual_values(law)
            types = sorted(law)
            sold = [score[t] for t in types]
            rents = minimum_rents(types, sold)
            payments = [t * y - r for t, y, r in zip(types, sold, rents)]
            self.assertEqual(sum(law[t] * p for t, p in zip(types, payments)),
                             moments(law, score)[1])
            for y, p in zip(sold, payments):
                self.assertGreaterEqual(p, 0)
                self.assertEqual(p > y ** 2 / 2, y != 0)
            true = dict(zip(types, types))
            self.assertLessEqual(moments(law, true)[2], 4 * moments(law, score)[2])
            for c in (F(-1), moments(law, score)[0], F(2)):
                self.assertLessEqual(sum(law[t] * (t - c) ** 2 for t in types),
                                     4 * sum(law[t] * (score[t] - c) ** 2
                                             for t in types))

    def test_cubic_tail_example(self):
        for h in (1, 2, 7, 50):
            e = F(1, 20)
            law = {F(1): 1 - e}
            for i in range(h):
                law[(1 - e) / (1 - e * i / h)] = e / h
            score = virtual_values(law)
            self.assertTrue(all(score[t] == int(t == 1) for t in law))
            mu, _, v = moments(law, {t: t for t in law})
            m, _, tau = moments(law, score)
            self.assertEqual(tau, e * (1 - e))
            self.assertLessEqual((mu - m) ** 3, 3 * mu * v)
            self.assertLessEqual(v, e ** 3 / (1 - e) ** 2)

    def test_observation_incentives(self):
        for c in (F(1, 2), F(1), F(2)):
            for n in (20, 36, 128):
                e = F(1, n)
                law = {F(1): 1 - e, 1 - c * e: e}
                score = virtual_values(law)
                delta = {t: t - score[t] for t in law}
                mu, u2, v = moments(law, {t: t for t in law})
                m, q, tau = moments(law, score)
                _, _, residual = moments(law, delta)
                self.assertEqual(v, c ** 2 * (1 - e) * e ** 3)
                self.assertEqual(tau, min(c, 1) ** 2 * (1 - e) * e)
                late = (u2 - q) / 2
                early = late + (mu ** 2 - m ** 2) / 2
                buyer = mu * (m - mu) - sum(
                    p * score[t] * delta[t] for t, p in law.items())
                self.assertEqual(buyer + early, residual / 2)
                if c == F(1, 2):
                    self.assertLess(late, e / 2)
                    self.assertGreater(early, e / 2)
                    self.assertLess(residual, e)

    def test_early_purchase_of_ignorance(self):
        law = {1: F(9, 10), -F(1, 100): F(9, 100), -F(1, 10): F(1, 100)}
        mu, u2, _ = moments(law, {t: t for t in law})
        m, q, _ = moments(law, virtual_values(law))
        self.assertEqual((u2 - q) / 2, F(9, 2000000))
        self.assertLess(u2 - q + mu ** 2 - m ** 2, 0)


def posted_value(law, sign, cost=0):
    return max([F(0)] + [(sign * t - cost) * sum(
        p for x, p in law.items() if sign * x >= sign * t)
        for t in law if sign * t > 0])


def best_access(law):
    return max((t * t * sum(p for x, p in law.items() if abs(x) >= abs(t)),
                abs(t)) for t in law)


class ReopeningAndEvidenceChecks(TestCase):
    def test_posted_prices(self):
        for masses in product((1, 3, 9), repeat=5):
            law = {F(t): F(p, sum(masses)) for t, p in zip((-5, -1, 1, 2, 4), masses)}
            score = virtual_values(law)
            for sign in (-1, 1):
                for i in range(11):
                    c = F(i, 2)
                    self.assertEqual(posted_value(law, sign, c), sum(
                        prob * max(0, sign * score[t] - c) for t, prob in law.items()))
            self.assertLessEqual(best_access(law)[0], moments(law, score)[1])

    def test_purchase_of_agenda(self):
        for n in range(2, 26):
            e, c = F(1, n), F(1, 2)
            law = {F(1): 1 - e, 1 - c * e: e}
            score = virtual_values(law)
            m, q, _ = moments(law, score)
            r, threshold = best_access(law)
            served = {t: t if abs(t) >= threshold else 0 for t in law}
            s, _, _ = moments(law, served)
            self.assertEqual(threshold, 1 - c * e)
            self.assertEqual(r - q, -c ** 2 * e * (1 - e))
            self.assertEqual(r - q + s ** 2 - m ** 2,
                             c * e * (1 - e) * (2 - c * (1 + e + e ** 2)))
            self.assertEqual((r - q + s ** 2 - m ** 2) / 2 > e / 4, n >= 4)
            self.assertEqual((q - r) / 2 > e / 10, n >= 6)
            self.assertLess((q - r) / 2, e / 5)

    def test_blocks(self):
        for h in range(2, 25):
            tails = [F(2, 4 ** h)] + [F(1, 4 ** (h - j)) for j in range(1, h + 1)]
            law = {}
            for j, p in enumerate(tails):
                for sign in (-1, 1):
                    law[F(sign, 2 ** j)] = (p - (tails[j - 1] if j else 0)) / 2
            self.assertEqual(sum(law.values()), 1)
            self.assertEqual(best_access(law), (F(2, 4 ** h), 1))
            self.assertNotIn(0, virtual_values(law).values())
            self.assertGreaterEqual(sum(t ** 2 * p for t, p in law.items()),
                                    F(3 * (h - 1), 4 ** (h + 1)))

    def test_voluntary_evidence(self):
        # Iterate 980 and check every customer's best alternative, including
        # imitation of a different type when missing from the silent support.
        for masses in product((1, 4, 20), repeat=4):
            for k in (F(0), F(1, 4), F(1)):
                law = {F(t): F(p, sum(masses)) for t, p in zip((-4, -1, 1, 3), masses)}
                silent = set(law)
                for _ in law:
                    remaining = sum(law[t] for t in silent)
                    post = {t: law[t] / remaining for t in silent}
                    m = posted_value(post, 1) - posted_value(post, -1)
                    remove = {t for t in silent if t * (m - t) > k}
                    if not remove:
                        break
                    silent -= remove
                self.assertEqual(silent, {t for t in law if t * (m - t) <= k})
                score = virtual_values(post)
                ts = sorted(post)
                moves = [score[t] for t in ts]
                rents = minimum_rents(ts, moves)
                terms = [(y, t * y - r) for t, y, r in zip(ts, moves, rents)]
                for u in law:
                    best = max([0] + [u * y - price for y, price in terms])
                    self.assertEqual(-u * m + best >= -u * u - k, u in silent)

class EarlyWithdrawal(TestCase):
    """1026–1027, run via python3 -m unittest discover -s tests."""

    def test_entry_posteriors(self):
        types = list(map(F, (-4, -2, -1, 1, 2, 4)))
        # Search over fractions of each type remaining. Test consent
        # against every possible order in the resulting menu, including
        # deviations by types not in the posterior.
        mass = F(1, 12)
        feasible = {}
        for counts in product(range(3), repeat=len(types)):
            total = sum(counts)
            if not total:
                continue
            law = {t: F(n, total) for t, n in zip(types, counts) if n}
            scores = virtual_values(law)
            m = moments(law, scores)[0]
            sold = list(scores)
            rents = minimum_rents(sold, [scores[t] for t in sold])
            gains = [max([F(0)] + [r+(u-t)*scores[t]
                                   for t, r in zip(sold, rents)])-u*m
                     for u in types]
            if any((n > 0 and g < 0) or (n < 2 and g > 0)
                   for g, n in zip(gains, counts)):
                continue
            self.assertEqual(m, 0)
            revenue = sum(mass*n*max(0, scores.get(t, 0))
                          for n, t in zip(counts, types))
            sales = sum(mass*n for t, n in zip(types, counts) if scores.get(t, 0))
            self.assertEqual(sales, 2*revenue/4)
            for cost in map(F, (0, 1, 2, 3)):
                area = sum(mass*n*max(0, abs(scores.get(t, 0))-cost)
                           for n, t in zip(counts, types))
                self.assertEqual(area, 2*revenue*(1-cost/4))
            feasible[revenue] = feasible.get(revenue, 0) + 1
        self.assertEqual(set(feasible), {F(1, 3), F(2, 3)})
        self.assertGreater(max(feasible.values()), 1)

    def test_right_to_be_kept_present(self):
        for h in range(2, 15):
            scale = F(1, 2**h)
            law = {2**j*scale: F(3 if j < h else 4, 4**(j+1))
                   for j in range(h+1)}
            self.assertEqual(sum(law.values()), 1)
            scores = virtual_values(law)
            m, q, _ = moments(law, scores)
            rent = minimum_rents(list(law), [scores[t] for t in law])
            bail = [u*m-r for u, r in zip(law, rent)]
            self.assertEqual(max(bail), 4*scale**2/3)
            self.assertEqual(bail.index(max(bail)), 1)
            buyer = -sum(law[t]*x for t, x in zip(law, bail))
            self.assertEqual(buyer, scale**2*(F(h, 6)-F(3, 2)+scale/2))
            self.assertEqual(buyer > 0, h >= 9)
            self.assertEqual((q+m*m)/2, scale**2*(1+F(h, 6)))

    def test_switching_first_price(self):
        # At R=5/2 the highest eligible price is 5. Just above
        # that target it is 2. Use unnormalized revenue and
        # masses 1, 3, 1/2 on 1, 2, 5 and the same on the other side.
        for r in (F(1), F(5, 2), F(3), F(7)):
            cutoff = 5 if r <= F(5, 2) else 2
            law = {F(5): r/5} if cutoff == 5 else {F(5): F(1, 2), F(2): r/2-F(1, 2)}
            scores = virtual_values(law)
            for z in [F(i, 7) for i in range(36)]:
                gross = sum(n*max(0, scores[u]-z) for u, n in law.items())
                expect = max(0, r*(1-z/cutoff), (5-z)/2 if cutoff == 2 else 0)
                self.assertEqual(gross, expect)
