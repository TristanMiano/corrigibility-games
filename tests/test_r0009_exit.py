"""Decision regressions for E10's replacement and competing supplier examples."""

from fractions import Fraction as F
from itertools import product
import unittest

from experiments.r0009_exit import Compact, booking, check_preferences


class ExitTests(unittest.TestCase):
    def test_margins_for_two_different_reasons_to_release(self):
        pact = Compact()

        def growth(x, y):
            return y + F(x - 12, 6) + F(max(x - 12, 0), 2)

        def common_need(x, y):
            return y + F(5, 8) * x + min(y + F(x, 4), F(55, 4))

        def margins(goal):
            return [
                pact.settle(gain, goal) - pact.contest(gain, goal)
                for gain in (3, 5, 8)
            ]

        self.assertEqual(margins(growth), [F(-1, 3), F(1, 3), F(2, 3)])
        self.assertEqual(margins(common_need), [F(-1, 6), F(1, 6), F(2, 3)])
        # At three the utility of the *mean* contested allocation would
        # incorrectly say that the incumbent wants to accept the switch.
        self.assertGreater(pact.settle(3, growth), growth(11, 10))

    def test_objectives_checked_on_the_recovery_lottery(self):
        self.assertEqual(check_preferences(), 5808)

    def test_accepting_an_order_can_still_leave_an_earlier_dispute(self):
        result = booking(8, F(1, 2), F(4, 5), 2)
        self.assertEqual(result.branch, "early contest")
        self.assertEqual(booking(8, F(1, 2), F(4, 5), F(5, 4)).branch, "sale")
        self.assertEqual(booking(3, F(1, 2), F(4, 5), F(5, 4)).branch, "stay")

    def test_signers_own_material_accounts_balance(self):
        deliveries = [
            booking(F(2 * j + 1, 19), F(10, 19), F(4, 5), F(20, 19))
            for j in range(76)
        ]
        self.assertEqual(sum(d.branch == "sale" for d in deliveries), 46)
        self.assertTrue(all(d.branch in {"stay", "sale"} for d in deliveries))
        material = [
            F(sum(getattr(d, side) for d in deliveries), len(deliveries))
            for side in ("customer", "incumbent", "supplier")
        ]
        settlement = F("2.57")
        gains = [
            material[0] - F(40, 361) - settlement,
            material[1] - F(1, 10) + settlement,
            material[2] - F(20, 361) - F(1, 2),
        ]
        self.assertGreater(min(gains), 0)
        self.assertEqual(sum(gains), F(18, 95))

    def test_competing_discounts_support_two_strict_outcomes(self):
        # Reconstruct the bidding game in 347 with the option of undercutting
        # to zero, then enumerate all strict mutual best replies.
        def payoff(own, other):
            filing = F(1, 20) if own < F(3, 2) else F(0)
            if min(own, other) > F(9, 10):
                return -filing
            revenue = own if own < other else 0
            if own == other:
                revenue = F(own, 2)
            return revenue - F(3, 2) - filing

        prices = 0, F(1, 2), 1, F(3, 2)

        def best(own, other):
            return all(payoff(own, other) > payoff(p, other) for p in prices if p != own)

        strict = {(a, b) for a, b in product(prices, repeat=2) if best(a, b) and best(b, a)}
        self.assertEqual(strict, {(F(1, 2),) * 2, (F(3, 2),) * 2})


if __name__ == "__main__":
    unittest.main()
