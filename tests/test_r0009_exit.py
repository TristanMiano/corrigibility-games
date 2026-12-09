"""Decision regressions for E10's replacement and competing supplier examples."""

from fractions import Fraction as F
from itertools import product
from math import comb
import unittest

from experiments.r0009_exit import Compact, booking, check_preferences
from test_r0002_contract_certificates import solve_square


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


class RetentionTests(unittest.TestCase):
    def test_strict_upgrade_without_an_advance_to_the_supplier(self):
        # Integrate the three separate sets of realized cash flows from 349.
        b, u, supplier = F("0.27"), F("0.410"), F("0.262")
        budget = 4 * b
        q = u + supplier
        first_payment = 4 * q
        last_stay = first_payment + (1 - q) * budget
        last_discount = first_payment + (1 - u) * budget
        average_payment = (last_stay - first_payment) * budget / 16
        revenue = (
            (last_discount - last_stay) * supplier * (4 - budget)
            + (8 - last_discount) * supplier * 4
        ) / 8
        work = F("2.656")
        customer = (
            (64 - last_stay**2) / 16 - revenue + average_payment
            - F(2, 5) * u**2 - F(256, 961) * b**2 - work
        )
        incumbent = work - (8 - last_stay) / 2 - average_payment - F("0.1")
        provider = revenue - F(4, 5) * supplier**2 - F("0.5")
        self.assertGreater(customer, F(949, 361) - F("2.57"))
        self.assertGreater(incumbent, F("2.57") - F(46, 19) - F("0.1"))
        self.assertGreater(provider, F(210, 361) - F("0.5"))
        self.assertEqual((8 - last_stay) / 8, F("0.61972"))

    def test_global_bound_for_the_endogenous_retention_meter(self):
        # Recover both polynomials from rational evaluations. D has degree
        # at most four and P at most six, including the price of the meter.
        center = F("0.2714353683")
        multiplier = F("0.0442806621")
        upper = F("0.201225183")
        reserve = F(210, 361)
        k = F(2, 5)

        def certificate(b):
            t = 1 - b
            diagonal = t**2 + k
            cross = -k + multiplier * t
            other = 3 * k + multiplier * (2 * k + 2 * b**2)
            constant = t**2 + F(256, 961) * b**2 + multiplier * reserve
            first, second = t**2, multiplier * (1 + t)
            determinant = diagonal * other - cross**2
            residual = (
                (constant - k + upper) * determinant - other * first**2
                + 2 * cross * first * second - diagonal * second**2
            )
            return determinant, residual

        def bernstein_quartic(func):
            rows = []
            for i in range(5):
                b = F(i, 4)
                basis = [comb(4, j) * b**j * (1 - b)**(4 - j) for j in range(5)]
                rows.append([*basis, func(b)])
            return solve_square(rows)

        determinants = bernstein_quartic(lambda b: certificate(b)[0])
        self.assertGreater(min(determinants), F("0.36"))
        self.assertLess(max(determinants), F("1.604"))

        # Expand P at the center; its constant and linear terms are the
        # remainder on removing the squared distance to that center.
        samples = [
            [*(F(i)**j for j in range(7)), certificate(center + i)[1]]
            for i in range(-3, 4)
        ]
        intercept, slope, *quotient = solve_square(samples)
        self.assertGreater(intercept, F("2.71e-10"))
        self.assertLess(abs(slope), F("4.77e-10"))
        self.assertGreater(intercept - slope**2 / F("0.0004"), 0)

        def evaluate(b):
            return sum(term * (b - center)**j for j, term in enumerate(quotient))

        self.assertGreater(min(bernstein_quartic(evaluate)), F("0.012"))
        sigma, q = F("0.2610191114"), F("0.6733873227")
        distortion = (1 - center) * (1 - q)
        receipts = 2 * sigma * (1 + distortion) - (2 * k + 2 * center**2) * sigma**2
        expense = k * (q - sigma)**2 + 2 * k * sigma**2 + F(256, 961) * center**2
        value = k - distortion**2 - expense
        self.assertGreater(receipts, reserve)
        self.assertTrue(upper - F("3e-10") < value < upper)


if __name__ == "__main__":
    unittest.main()
