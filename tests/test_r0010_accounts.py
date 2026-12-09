"""Check E11 notes 415-417 directly from the grade probabilities and cash flows.

Run python -m unittest discover -s tests -p test_r0010_accounts.py from the root.
All comparisons in this file use rational arithmetic. The grade vertices are
checks at selected cutoffs. The interval inequalities cover the indicated continua.
"""

from fractions import Fraction as F
from itertools import product
from math import comb
import unittest

from experiments.r0010_credit import COST, D as REMAINING, P, Q, S, Z, cover
from experiments.r0010_formation import governments

HALF = F(1, 2)
EASY = F("8.03")
VOTE = F("3.1")


def price(n, passing=P):
    """Solve the marginal incentive equation from the physical cost and a grade."""
    return COST * passing * (1 / (n * passing.derivative()[0])) - REMAINING


def differentiate_ratio(num, den):
    return num.derivative() * den - num * den.derivative()


def isolate(polynomial, left, right, count=42):
    if not polynomial(left) < 0 < polynomial(right):
        raise ValueError("Root not bracketed")
    for _ in range(count):
        middle = (left + right) / 2
        if polynomial(middle) > 0:
            right = middle
        else:
            left = middle
    return left, right


def funding_cap(z):
    return price(3)(z)


def mixed_value(z):
    return S(z) * P(z) ** 3 - F("1.02") - funding_cap(z) / 10


def first_offers(mixed):
    """Price a deadline with all possible operating governments and pair offers."""
    values, residual = governments((mixed, mixed, EASY), VOTE, 9, 1)
    best_total = max(values.values())
    result = []
    for proposer in range(3):
        quote = residual[proposer] / 2
        whole = [quote] * 3
        whole[proposer] = best_total - 2 * quote
        options = [whole]
        for excluded in range(3):
            if proposer != excluded:
                bilateral = [quote] * 3
                bilateral[proposer] = residual[excluded] - quote
                bilateral[excluded] = 0
                if bilateral[proposer] >= 0:
                    options.append(bilateral)
        result.append(max(options, key=lambda pay: pay[proposer]))
    return result


class Accounts(unittest.TestCase):
    def test_full_prices(self):
        for q, expected in [(Q, ("17.2", "7.6", "4.4")), (F("0.2"), ("3", "0.5", "0"))]:
            for n, cost in enumerate(expected, 1):
                passing = q + (1 - q) * Z
                deposit = F(cost)
                self.assertEqual(deposit, max(0, price(n, passing)(1)))
                net = passing ** n * (REMAINING + deposit)
                # Every lower cutoff and also the zero-cost submission.
                cover([[(net.derivative(), False)]])
                self.assertGreater(net(1) - net(0), HALF)
        self.assertGreater(F(".1") * (2 - 5 * Q**3) + F("1.1") * (1 - Q**3), HALF)

    def test_all_grade_vertices(self):
        for n in (1, 2, 3):
            masses = [comb(n, s) * P ** s * (1 - P) ** (n - s) for s in range(n + 1)]
            for z in map(F, (".05", ".42", ".6", ".99", "1")):
                slopes = [term.derivative()(z) for term in masses]
                self.assertEqual(sum(slopes), 0)
                self.assertGreater(slopes[-1], 0)
                self.assertLessEqual(max(slopes[:-1]), 0)
                vertices = tuple(product((0, 1), repeat=n + 1))
                # Independent launch and transfer rules. Symmetry reduces
                # arbitrary string rules to fractions at each success count.
                for launch, reward in product(vertices, repeat=2):
                    pay = F("1.25")
                    prob = sum(t(z) * u for t, u in zip(masses, launch))
                    slope = sum(d * (u * REMAINING(z) + h * pay)
                                for d, u, h in zip(slopes, launch, reward))
                    self.assertLessEqual(slope, slopes[-1] * (launch[-1] * REMAINING(z) + pay))
                    if slope >= COST(z) * prob and price(n)(z) > 0:
                        self.assertLessEqual(prob * price(n)(z), pay * P(z)**n)

    def test_marginal_and_global_bounds(self):
        for n in (2, 3):
            required = price(n)
            gross = P ** n * S
            cover([[(required.derivative(), True),
                    (-differentiate_ratio(gross, required), True)]])
        required = price(3)
        gross = P ** 3 * S
        # The applicant's utility under the all-success rule minus its
        # best free imitation. Deposit levels vary with the target z.
        gap = P ** 3 * (REMAINING + required) - Q**3 * (5 + required) - HALF
        low, high = isolate(gap, F(0), F(1))
        cover([[(gap.derivative(), False),
                (gross.derivative() - F(".1") * required.derivative(), True),
                (differentiate_ratio(gross.derivative(), required.derivative()), True)]])
        self.assertTrue(F(".5936845") < low < high < F(".5936846"))
        self.assertTrue(F("1.207928") < required(low) < required(high) < F("1.207929"))
        self.assertGreater(mixed_value(low), F("3.14"))
        edge = F(".65")
        cover([[(P**3 * REMAINING - 5 * Q**3, False)]], F(0), edge)
        self.assertLess(gross(edge) * required(high) / required(edge), F("3.62"))
        self.assertGreater(price(2)(F(".47")), F("2.4"))
        self.assertLess(price(3)(F(".75")), F("2.4"))
        self.assertGreater(price(2)(F(".7")), F("4.4"))
        for old, new in [(F(".47"), low), (F(".7"), F(".75"))]:
            self.assertGreater(gross(new) - (S * P**2)(old), F(".1"))

    def test_entry_and_shortfall(self):
        target = F("1.25")
        z, top = isolate(price(3) - target, HALF, F(1))
        grant = P(z) ** 3
        service = grant * z
        values = (F("6.5"), F("-5.5"), F(".75"))
        chances = (service, grant - service, 1 - grant)
        mean = sum(y * p for y, p in zip(values, chances))
        self.assertTrue(F(".46164") < service < P(top)**3 * top < F(".46166"))
        self.assertTrue(F(".30835") < chances[1] < F(".30837"))
        self.assertTrue(F("1.4772") < mean < F("1.4773"))
        for gain in (0, mixed_value(top) - VOTE):
            below = [F("30.16") + gain + y - mean < 26 for y in values]
            self.assertEqual(below, [False, True, False])

    def test_actual_funding_choice(self):
        cross = F("7.2")
        full = mixed_value(1)
        self.assertEqual(full, F("7.54"))
        polynomial = S * P**3 - F("1.02") - F(".1") * price(3) - cross
        low, high = [funding_cap(z) for z in isolate(polynomial, HALF, F(1))]
        self.assertTrue(F("4.17162") < low < high < F("4.17163"))
        for mixed in map(F, ("3", "3.25", "7.1999", "7.2", "7.2001", "7.54")):
            offers = first_offers(mixed)
            h = sum(row[2] for row in offers) / 3
            p = sum(row[0] for row in offers) / 3 - (1 + EASY) / 2
            self.assertEqual(h, (max(0, mixed - VOTE)
                                 + (1 + mixed if mixed >= cross else 0)) / 3)
            self.assertEqual(p, max(0, mixed - cross) / 6)
        for cap in low, high:
            for raw, answer in [(".9", 2), ("1.05", 1), ("1.12", 0), ("1.13", 0)]:
                unit = F(raw)
                returns = (0, cross - VOTE - unit * (cap - HALF),
                           F(649, 150) - unit * (F("4.4") - HALF))
                self.assertEqual(returns.index(max(returns)), answer)
                need = max(returns) - returns[2]
                if unit == F("1.12"):
                    self.assertTrue(0 < need < F(17, 300))
                if unit == F("1.13"):
                    self.assertTrue(F(17, 300) < need < F(".09") < F(17, 150))


if __name__ == "__main__":
    unittest.main()
