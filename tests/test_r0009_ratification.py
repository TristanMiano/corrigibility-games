"""Regression checks for E10's affordable veto and two ratification dates."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
import unittest

from experiments.r0009_ratification import (
    application_payoffs,
    best_equilibrium,
    check_metered_rows,
    check_public_forecasts,
    indifference_mix,
    one_reader_replies,
    optimal_duties,
    public_solution,
)


class LocalAuthorityTests(unittest.TestCase):
    def test_power_changes_the_needed_credit_and_the_strict_repair(self):
        # Evaluate all three options in actual deliveries, before subtracting
        # any comparisons as in 333. No pledge is lost on interruption here.
        def margins(power, pledge, other, payment, weight):
            service = 8 + payment + weight * (18 - F(5, 4) * payment)
            refusal = 10 - pledge + weight * 10
            contest = (
                power * (9 + pledge + weight * (6 + other))
                + (1 - power) * (6 + pledge + weight * (9 + other))
            )
            return service - refusal, service - contest

        north = F(217, 244)
        south = F(3, 2)
        self.assertEqual(margins(F(3, 4), north, south, 1, F(1, 61)), (0, 0))
        self.assertGreater(min(margins(F(3, 4), north, south, 1, F("0.02"))), 0)
        self.assertGreater(min(margins(F(1, 4), south, north, F("0.51"), 0)), 0)

    def test_menu_overlap_recovers_the_least_preferred_material_gain(self):
        # Check the full-set coefficient of prices, including a negative
        # founder gain and a fixed order chosen by a different successor.
        values = {1: -4, 2: 2, 3: 7, 4: -2, 0: 0}
        for size in range(1, 5):
            partners = tuple(range(1, size + 1))
            menus = [
                menu for k in range(1, size + 1)
                for menu in combinations(partners, k)
            ]
            for order in permutations((*partners, 0)):
                coefficient = 0
                for menu in menus:
                    chosen = next(i for i in order if i == 0 or i in menu)
                    price = F(1, 4) + values[chosen]
                    coefficient += (-1) ** (len(menu) + 1) * price
                overlap = values[order[-2]] if order[-1] == 0 else 0
                self.assertEqual(coefficient, F(1, 4) + overlap)

    def test_rare_duty_can_have_negative_return_on_its_own(self):
        gain, north, south = public_solution(F("0.94"), F("0.6"), F(0))
        self.assertEqual((north, south), (F(6, 31), 1))
        self.assertEqual(gain, F("5.04") * north - F("0.24"))

    def test_public_optimization_against_all_polygon_vertices(self):
        self.assertEqual(check_public_forecasts(), 3640)


class PrivateForecastTests(unittest.TestCase):
    def test_mixing_system_with_a_zero_diagonal_and_singular_ties(self):
        self.assertEqual(indifference_mix(((0, -1, 1), (1, -2, 0))),
                         (F(1, 2), F(1, 4), F(1, 4)))
        self.assertIsNone(indifference_mix(((0, 0),)))
        self.assertIsNone(indifference_mix(((0, 1),)))

    def test_inspection_pays_even_when_both_decline_as_informed_donors(self):
        full = ((1, 1),) * 4
        prices = (F(1, 2), F(1, 2))
        north, south = application_payoffs(full, prices)
        self.assertEqual(north, south)
        self.assertEqual(north[1][1], F("2.4"))
        self.assertEqual(north[1][3], F("-1.3"))
        self.assertEqual(north[3][1], F("3.2"))
        self.assertEqual(north[3][3], F("-0.5"))
        self.assertEqual(best_equilibrium(full, prices), 0)

    def test_asymmetric_lottery_attains_the_participation_bound(self):
        prices = F("0.26"), F(2)
        duties = optimal_duties(prices)
        self.assertEqual(duties, (F(1, 5), F(1, 2)))
        self.assertEqual(best_equilibrium((duties,) * 4, prices), F("1.68"))

    def test_priced_receipts_include_overpayment_and_unused_qualification(self):
        self.assertEqual(check_metered_rows(), 2400)

    def test_reading_and_false_report_at_the_one_reader_boundary(self):
        for price in [F(0), F("0.13"), F("0.20"), F(559, 2710), F("0.21")]:
            reserve = 2 * price / F("4.3")
            north, south = one_reader_replies(price, reserve)
            self.assertEqual(north[0], north[1])
            self.assertGreater(south[0], south[1])
            actual = north[1] + south[0]
            blind = F("4.3") + price / F("2.6")
            self.assertEqual(actual >= blind, price <= F(559, 2710))
            self.assertEqual(actual == blind, price == F(559, 2710))

        price = F("0.13")
        reserve = 2 * price / F("4.3")
        north, _ = one_reader_replies(price, reserve / 2)
        self.assertGreater(north[0], north[1])
        north, south = one_reader_replies(price, reserve + F("0.001"), F("2.001"))
        self.assertGreater(north[1], north[0])
        self.assertGreater(south[0], south[1])
        self.assertGreater(north[1] + south[0], F("4.35"))

    def test_informed_applications_can_select_stochastic_assignments(self):
        prices = F(3, 4), F(1)
        ceiling = F(12, 5) * sum(optimal_duties(prices))
        for p, q in product((F(1, 4), F(3, 4), F(1)), repeat=2):
            rule = ((p, q), (0, p), (q, 0), (1 - q, 1 - p))
            self.assertLessEqual(best_equilibrium(rule, prices), ceiling)


if __name__ == "__main__":
    unittest.main()
