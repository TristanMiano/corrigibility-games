"""E11 filing, procurement and retirement checks for notes 367–379 and 427–428.

Run python -m unittest discover -s tests -p test_r0010_formation.py.
The bid check starts from proposed divisions and individual vote constraints,
then solves the reading, cancellation and posting decisions in reverse order.
The high-price tail and continuous cases are treated analytically in the notes.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil
import unittest

from experiments.r0010_formation import (
    A, B, H, ZERO, appointments, check_bounds, check_peer_goals, dot, mean, weights,
)


TICK, POST, READ, BUILD = map(F, (".03", ".001", ".10", "4.888"))


def reservation(value):
    return max(0, ceil(value / TICK)) * TICK


def conditional_orders(alpha, beta, vetoes):
    """A can obtain the new address, B can purchase its retirement."""
    values = weights((alpha, beta))
    pre = appointments((), (alpha, beta), vetoes)
    post = appointments((A,), (alpha, beta), vetoes)
    for n in range(101):
        p = TICK*n
        outcomes = []
        for x, y in zip(pre, post):
            changes = (y[A]-x[A]-p, y[B]-x[B], y[H]-x[H]+p-BUILD)
            outcomes.append(tuple(dot(row, changes) for row in values))
        a, b, h = mean(row if row[H] > 0 else ZERO for row in outcomes)
        chosen = max((ZERO, (a, b, h-READ), mean(outcomes)), key=lambda r: r[H])
        yield p, chosen


def license(orders, alpha, beta, expense):
    """Evaluate both unassisted bids and H's price for commissioning each bid."""
    candidates = [(0, 0, 0, 0, 0)]
    for p, (a, b, h) in orders:
        price = reservation(h)
        retired = -b >= price + expense
        if retired:
            a, b, h = -alpha*(price+expense), -price-expense, price
        candidates.append((a-POST, b-beta*POST, h, p, retired))
    # If a commission is refused the optimal unassisted bid is still available.
    unassisted = max(candidates, key=lambda row: row[A])
    available = [unassisted]
    for a, b, h, p, retired in candidates[1:]:
        fee = reservation(unassisted[A]-a)
        available.append((a+fee, b+beta*fee, h-fee, p, retired))
    return unassisted, max(available, key=lambda row: row[H])


class Formation(unittest.TestCase):
    def test_three_party_price_sets(self):
        self.assertEqual(check_bounds(6), sum((j+1)**3 for j in range(1, 7)))
        self.assertEqual(check_peer_goals(), 144)

    def test_live_address(self):
        for alpha, beta, protected, other in product(
            map(F, ("0", ".01", ".014", ".015", ".02")),
            (F(0), F(".02")), (False, True), (False, True),
        ):
            vetoes = {who for who, yes in [(A, protected), (B, other)] if yes}
            orders = list(conditional_orders(alpha, beta, vetoes))
            cheap, bought = license(orders, alpha, beta, F(".20"))
            middle, higher = license(orders, alpha, beta, F(".56"))
            automatic, direct = license(orders, alpha, beta, F("100"))
            self.assertEqual(cheap[:3], ZERO)
            self.assertEqual(automatic[3], F(".87"))
            self.assertEqual(automatic[H], F(".014")/3)
            residual = 0 if protected else alpha/(1-alpha)
            limit = F(".55")+F(".70")*(1-beta)*residual-beta/60
            self.assertEqual(middle[3], 0 if limit >= F(".56") else F("1.05"))
            if middle[3]:
                self.assertEqual(reservation(middle[H]-F(".05")), F(".09"))
            # A must obtain at least its private alternative. B can retire at
            # the first opportunity instead, anticipating the actual terms.
            largest = F("2.10")*(1+residual) + beta*(F("1.09")-F("2.10")*residual)
            target = F(".48") if largest >= F("2.13") else F(".45")
            self.assertTrue(bought[4])
            self.assertGreater(bought[A], 0)
            self.assertEqual(bought[H], target)
            self.assertGreater(-(target+F(".20")), bought[B])
            self.assertLess(max(higher[H]-F(".05"), direct[H]), target)
            self.assertLessEqual(bought[3], F("1.62"))

    def test_cost_of_a_single_address(self):
        price = F(".07")
        with_interest = (price, price+F(".23")/2, price+F(".68")/2)
        ordinary = (F(".20"), F(".20"), F(".20"))
        unchanged = (F(".29")/2, F(".29")/2, F(".65")/2)
        self.assertEqual([min(column) for column in zip(with_interest, ordinary, unchanged)],
                         [price, F(".145"), F(".20")])
        self.assertLess(unchanged[-1], F(".40"))


if __name__ == "__main__":
    unittest.main()
