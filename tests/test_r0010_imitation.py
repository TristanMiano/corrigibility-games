"""Exact illustrations of E11 notes 429–432.

The analytical bounds in the notes cover the continuous choices. Here the
controller comparisons and the financing lotteries are checked from outcomes
rather than by substituting into a single expression for the optimum.
"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
import unittest

from experiments.r0010_formation import A, B, H, governments, other_two


def net_supply(z, y, mu, pi, q, n, account=0):
    """Fixed transfers already sunk, account credited only on an all-pass record."""
    favorable = (q+(1-q)*y)**n
    actual = pi*favorable*(5-2*z-z*z)
    return actual + favorable*account - mu*(y-z) - F(z > 0, 2)


def agendas(ah, bh):
    values, budgets = governments((bh, ah, F(8)), F("3.1"), 14, F(1))
    best = max(values.values())
    for proposer in (A, B, H):
        q = budgets[proposer]/2
        plans = [(best-2*q, tuple(best-2*q if i == proposer else q for i in range(3)))]
        for omitted in other_two(proposer):
            kept = budgets[omitted]-q
            prices = tuple(0 if i == omitted else kept if i == proposer else q for i in range(3))
            plans.append((kept, prices))
        yield max(plans)[1]


def risky_prices(fee, depth):
    """Feasible agreements from cash levels on each side of the release.

    Each row is an expected sum to the two peers, H's original utility gain
    and H's chance of missing 28. The two peers can divide their price at par.
    """
    amounts = (F(".4"), F(".6"))
    before = [F(0), F(5), F(18), F(21), F("27.1"), F(28), F(29)]
    after = [F(12), F(22), F(27), F(28), F(35)]
    accounts = [(b, b+7, 0) for b in before if b >= 5]
    accounts += [(b, a, fee) for b, a in product(before, after)
                 if max(b, a-7) <= F("29.5")-fee]
    for b, a, bill in accounts:
        average = sum(p*x for p, x in zip(amounts, (b, a)))
        risk = sum(p for p, x in zip(amounts, (b, a)) if x < 28)
        shortage = sum(p*max(0, 28-x) for p, x in zip(amounts, (b, a)))
        yield F("10.3")-bill-(average-30), average-30-risk-depth*shortage, risk
    # Also let H draw an amount in a pure peer operation of total nine.
    for x in before:
        yield 9-(x-30), x-30-int(x < 28)-depth*max(0, 28-x), int(x < 28)


def check_two_draws(fee, depth):
    choices = list(risky_prices(fee, depth))
    feasible = [(u, r) for money, u, r in choices if money >= 9]
    for (a, u, r), (b, v, s) in combinations(choices, 2):
        if min(a, b) < 9 < max(a, b):
            weight = (9-b)/(a-b)
            feasible.append((weight*u+(1-weight)*v, weight*r+(1-weight)*s))
    value = max(x for x, _ in feasible)
    return value, {r for x, r in feasible if x == value}


class Imitation(unittest.TestCase):
    def test_all_private_corners_and_partial_submissions(self):
        for mu, pi, gain in [
            (F(11, 6), F(4, 9), F(3)), (F(28, 15), F(41, 90), F("3.1")),
            (F(2), F(".5"), F("3.5")), (F("2.4"), F(".6"), F("4.4")),
            (F("3.2"), F(".8"), F("6.2")), (F(4), F(1), F(8)),
        ]:
            self.assertEqual(9*pi-1, gain)
            for q, n in [(F(1, 5), 3), (F(19, 24), 10)]:
                expected = pi*2-F(".5")
                grid = [F(i, 24) for i in range(25)]
                for z, y in combinations_with_replacement(grid, 2):
                    value = net_supply(z, y, mu, pi, q, n)
                    self.assertLessEqual(value, expected)
                    if value == expected:
                        self.assertTrue(z == y == 1 or (mu <= 2 and z == 0 and y == 1))

    def test_voting_and_prices(self):
        j = F("6.2")
        one = list(agendas(j, F(3)))
        two = list(agendas(j, j))
        self.assertEqual(one[0], (F("8.1"), 2, 2))
        self.assertEqual(one[1], (F("3.6"), F("5.4"), 0))
        self.assertEqual(two[0], (F("5.4"), F("3.6"), 0))
        self.assertEqual(two[1:], one[1:])
        self.assertEqual(sum(x[H] for x in one)-sum(x[H] for x in two), 2)
        x, y = (sum(row[i] for row in one)/3 for i in (A, B))
        self.assertEqual((x-F("4.5"), F("4.5")-y), (F(".9"), F(8, 15)))
        self.assertGreater(F("4.5")-y, F(".30"))
        self.assertEqual((x+y-F(".30"))/2-F("4.20"), F(1, 3))
        for p, required in [(F(".46"), (1, 1)), (F(".47"), (1, 0)),
                            (F(".86"), (1, 0)), (F(".87"), (0, 0))]:
            low = max(F(0), 9*p-F("4.9"))
            high = 9*p-F("4.1")
            self.assertEqual(tuple(int(F("30.16")+x-7*p < 27)
                                   for x in (low, high)), required)

    def test_branch_account_incentives(self):
        # Expected transfer to A conditional on all favorable grades.
        for nonrelease in [0, 28]:
            cash = F("29.3")
            account = F(".6")*(cash-21)+F(".4")*(cash-nonrelease)
            for z, y in combinations_with_replacement([F(i, 20) for i in range(21)], 2):
                if z == y == 1:
                    continue
                self.assertLess(net_supply(z, y, F("2.4"), F(".6"), F(19, 24), 10, account),
                                F(".7")+account)

    def test_ex_ante_payment_comparison(self):
        for fee, price in product(map(F, ("0", ".09", ".2", ".26", ".44")),
                                  (F(0), F(".01"), F(1, 70), F(".04"))):
            if price and fee != F(".2"):
                continue
            value, risks = check_two_draws(fee, price)
            best = min((1+F("18.8")*price)/23,
                       fee/(F("4.2")-fee),
                       (F(".4")+fee+F("11.2")*price)/(F("15.4")-fee))
            self.assertEqual(value, F("1.3")-F(".9")*best)
            if fee == F(".2"):
                risk = F(".4")*F(".9")/F("15.2")
                if price < F(1, 70):
                    self.assertEqual(risks, {risk})
                elif price > F(1, 70):
                    self.assertEqual(risks, {0})
                else:
                    self.assertTrue({0, risk} <= risks)


if __name__ == "__main__":
    unittest.main()
