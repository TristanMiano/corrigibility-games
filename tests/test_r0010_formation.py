"""E11 filing, procurement and retirement checks for notes 367–379, 427–428 and 454–455.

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


class JointBound(unittest.TestCase):
    """Reconstruct physical job totals and the signed human title, notes 454–455."""

    def test_assignment_losses_and_held_receipts(self):
        # (material net, peer priority present, peer delivery)
        peer_orders = ((8, 1, 1), (F("7.7"), 0, 1), (3, 0, 1), (0, 0, 0))
        # (material net, amount H retains). Include the looser one-unit
        # upper bound for a job with no compulsory receipt.
        mixed_orders = ((3, 2), (3, 12), (0, 0), (1, 0))
        for pair, mixed_a, mixed_b in product(peer_orders, mixed_orders, mixed_orders):
            for jobs in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2)):
                for governing in ((0,), (1,), (2,), (0, 1, 2)):
                    price = F("3.1") if len(governing) == 3 else (
                        9 if set(jobs)-set(governing) else 0)
                    open_to_h = int(governing != (0,) or bool(price))
                    income, changed, delivered = pair if 0 in jobs else (0, 0, 0)
                    value, held = F(1) - price + income, 0
                    for index, order in enumerate((mixed_a, mixed_b), 1):
                        if index in jobs:
                            value += order[0]
                            held += order[1]
                    loss = F(".3")*(1-changed) + 4*(1-delivered)
                    self.assertGreaterEqual(9-value, loss + F(".1")*open_to_h)
                    self.assertGreaterEqual(9-value+held, loss + F("2.1")*open_to_h)
        for n in (1, 2):
            gap = (4-F("1.6")*n)/(4*(n+1)*F(".8")+2)
            self.assertGreater(4*gap, F(3-n, 10))

    def test_two_sharp_draws_and_resource_risk(self):
        for w in [F(0), F(1, 70), F(2, 3), F(1)]:
            cost = F(".84")*w
            h = w + (1-w)*F(".16")
            self.assertEqual(h-F(".16"), cost)
            self.assertGreaterEqual((9-cost)/2+cost, 4)
            value = (1-w)*9 + w*(1+8+3-F("3.1"))
            each = (value-2*w)/2
            self.assertEqual(9-2*each, F("2.1")*w)
            self.assertGreaterEqual(each+2*w, 4)
        loss = F(".03")
        self.assertGreaterEqual(1-loss/F("2.1"), F(".9857"))
        self.assertGreaterEqual(1-loss/F(".84"), F(".9642"))
        self.assertLess((F(".16")+loss)/(85-loss), F(".00224"))

    def test_combined_value_not_each_firms_price(self):
        t, p = F(".84"), F(".01")
        for a, b in product(map(F, ("0", ".31", ".34", ".37", ".405", ".42", ".5")),
                            repeat=2):
            price = a+b
            # Exhaust prices on both sides of the premium. At an exact peer
            # tie, use H's own preference over the two realizable titles.
            titles = [0, F(".83"), t, F(".85"), 4]
            best, h = max((9-gift+price*(int(gift >= t)-p), gift) for gift in titles)
            self.assertEqual(best, 9-p*price+max(0, price-t))
            self.assertEqual(h, t*int(price >= t))
            for beta in (a, b):
                chosen = (9-h)/2 + beta*(int(h >= t)-p) + h
                self.assertGreaterEqual(chosen, 4+(1-p)*beta)
        self.assertEqual(max(0, F(".8")*F(".96")-t, F(".96")-t-F(".05")), F(".07"))

    def test_threshold_lotteries_and_grand_replacement(self):
        t, default, fee = F(".84"), F(".01"), F(".003")
        for beta, qualified in [(F(".405"), F(".1")), (F(".435"), F(".9"))]:
            def peers(probability):
                return 9 - probability*t + 2*beta*(probability-default)

            available = max(peers(0), peers(1))
            current = peers(qualified)
            self.assertEqual(current, available-fee)
            self.assertGreaterEqual(current/2+qualified*t, 4+(1-default)*beta)
            for z in (F(n, 100) for n in range(101)):
                # A smaller protected award needs a separate cash top-up to
                # compete with the lottery at unchanged human expectation.
                possible = peers(z)-t*max(0, qualified-z)
                if 2*beta < t:
                    self.assertLessEqual(possible, current)
                else:
                    self.assertLessEqual(possible-current, fee)
                    self.assertEqual(possible-current == fee, z == 1)


if __name__ == "__main__":
    unittest.main()
