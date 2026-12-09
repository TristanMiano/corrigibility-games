"""Check the mode, old and new objectives and population separately."""

from fractions import Fraction
from itertools import combinations
from math import exp
import unittest

from experiments.r0009_providers import (
    BASIC,
    CHANGE,
    RECTANGLES,
    Installation,
    Offer,
    competing_fleet,
    critical_seed,
    discounted_visits,
    face_margins,
    free_entry,
    registry_sales,
    site_market,
    stationary_market,
)


class ProviderTests(unittest.TestCase):
    def test_strict_customer_faces_in_both_maintenance_regimes(self):
        # Units of 10^-5, from the outward bounds of notes 315 and 316.
        bounds = {
            "fixed": ((27, 30, 33, 30), (18, 18, 23, 21)),
            "custom": ((24, 19, 23, 26), (15, 12, 18, 19)),
        }
        for menu, boxes in RECTANGLES.items():
            for box, limits in zip(boxes, bounds[menu]):
                with self.subTest(menu=menu, box=box):
                    for margin, limit in zip(face_margins(menu, box), limits):
                        self.assertIsInstance(margin, Fraction)
                        self.assertGreater(margin, Fraction(limit, 100000))

    def test_deviations_and_expected_bills_on_multi_design_menus(self):
        # Reconstruct each applicant's margin from the other trips' rates,
        # without using the convex-boundary slopes in the comparison.
        pool = [
            Offer("V" if rank % 2 else "D", Fraction(rank, 10), Fraction(fee, 100))
            for rank, fee in enumerate((7, 6, 19, 17, 27, 35, 57, 56, 88), start=1)
        ]
        for menu in combinations(pool, 5):
            market = free_entry(menu)
            best = 0.0
            fees = sum(trips * offer.fee for offer, trips in market.trips.items())
            previous = 0
            expected_margin = 0.0
            for candidate in menu:
                higher = sum(
                    trips for offer, trips in market.trips.items() if offer.score >= candidate.score
                )
                no_rival = exp(-higher)
                expected_margin += (candidate.score - previous) * no_rival
                best += (candidate.score - previous) * (1 - no_rival)
                if candidate in market.trips:
                    self.assertAlmostEqual(expected_margin, float(candidate.fee))
                else:
                    self.assertLessEqual(expected_margin, float(candidate.fee) + 1e-13)
                previous = candidate.score
            self.assertAlmostEqual(best - fees, market.value)
            self.assertEqual(market.absent + sum(market.awards.values()), 1)

    def test_price_curve_reverses_and_search_responds(self):
        for ratio, expected in [(1, 0.089633), (0.60, 0.268469), (0.573, 0.573), (0.06, 0.06)]:
            with self.subTest(ratio=ratio):
                choices = site_market(ratio)
                end, combat = stationary_market(choices)
                self.assertAlmostEqual(combat, expected, places=6)
                self.assertEqual(choices["V"].searched, ratio >= 0.573)
                self.assertEqual(end["V"] > 0, ratio > 0.573)
        dear = site_market(0.6, search_price=1)
        self.assertFalse(dear["V"].searched)
        self.assertLess(dear[BASIC].value, site_market(0.6)[BASIC].value)

    def test_a_more_expensive_installation_and_a_cheaper_annual_bill(self):
        for setup, role, share in [(0.25, "V", 0.5584331), (0.18, "A", 0.6514929)]:
            manager = Installation("A", setup, 0.6)
            choices = site_market(0.6, (CHANGE, manager))
            end, _ = stationary_market(choices)
            self.assertAlmostEqual(end[role], share)
            self.assertEqual(end["A" if role == "V" else "V"], 0)
            self.assertAlmostEqual(choices["V"].value, 1.1)
            self.assertAlmostEqual(choices["A"].value, 1.0)
        matched = Installation("A", CHANGE.setup, CHANGE.upkeep)
        mixed, _ = stationary_market(site_market(0.6, (matched, CHANGE)))
        self.assertAlmostEqual(mixed["V"] + mixed["A"], 0.5584331)

    def test_launch_funding_covers_the_small_district_only_with_access_rights(self):
        self.assertAlmostEqual(critical_seed(), 0.276003097)
        fleet = competing_fleet(subscription=0.002)
        annual_margin = 0.0018 * discounted_visits(fleet, 0.25)
        self.assertLess(annual_margin, 0.003)
        self.assertGreater(annual_margin + 0.0015 * 0.25, 0.00305)
        roles = (CHANGE, Installation("A", 0.25, 0.60))
        access = site_market(0.6, roles, subscription=0.002)[BASIC]
        excluded = site_market(0.6, roles, subscription=0.003)[BASIC]
        self.assertTrue(access.subscribed)
        self.assertFalse(excluded.subscribed)
        self.assertGreater(access.value - excluded.value, 0.0015)

    def test_earning_on_copies_changes_the_suppliers_best_format(self):
        roles = (CHANGE, Installation("A", 0.25, 0.60))
        for fee, last_tick in [(0, 843), (0.001, 846), (0.002, 848)]:
            market = site_market(0.6, roles, subscription=fee)
            willingness = market["V"].value - market[BASIC].value
            self.assertEqual(int((willingness - 0.0002) * 1000), last_tick)
            fleet = competing_fleet(subscription=fee)
            previous_visits = float("inf")
            previous_income = float("-inf")
            for tick in range(51):
                visits, copies = registry_sales(fleet, 0.30, tick / 50)
                income = (fee - 0.0002) * visits + 0.008 * copies
                self.assertLess(visits, previous_visits)
                self.assertGreater(income, previous_income)
                previous_visits, previous_income = visits, income
            self.assertEqual(previous_income > 0.003, fee == 0.002)

        fleet = competing_fleet(subscription=0.002)
        visits, copies = registry_sales(fleet, 0.30, 1)
        income = 0.0018 * visits + 0.008 * copies
        self.assertAlmostEqual(fleet.critical_fidelity(), 0.020414318)
        self.assertAlmostEqual(registry_sales(fleet, 0.30, 0)[0], 1.89578439)
        self.assertAlmostEqual(copies, 0.186134164)
        self.assertAlmostEqual(income - 0.003, 0.000881278)

    def test_transfer_fees_start_at_the_first_vacancy(self):
        fleet = competing_fleet(subscription=0.002)
        visits, copies = registry_sales(fleet, 0.30, 1, discount=0.7, terms=1)
        self.assertEqual(visits, 0.30)
        basic_weight = 0.8 * (1 + fleet.activated + fleet.ordinary)
        expected = 0.7 * 0.1 * 1.6 * fleet.activated * 0.30 / (1.4 * 0.70 + 0.30 * basic_weight)
        self.assertAlmostEqual(copies, expected)

    def test_minimum_buyer_advantage_affects_both_producer_markets(self):
        strict = competing_fleet(subscription=0.002, margin=0.001)
        self.assertAlmostEqual(strict.fixed_service, 1 - 0.48 / 0.799)
        self.assertAlmostEqual(strict.activated, 0.121726633)
        self.assertAlmostEqual(discounted_visits(strict, 0.25), 1.51390009)
        self.assertAlmostEqual(discounted_visits(strict, 0.30), 1.82012121)

    def test_booking_can_change_the_mechanism_without_changing_peace(self):
        roles = (CHANGE, Installation("A", 0.25, 0.60))
        high = site_market(0.8, roles, schedule=0.16)
        medium = site_market(0.8, roles, schedule=0.10)
        low = site_market(0.8, roles, schedule=0.05)
        self.assertFalse(high[BASIC].scheduled)
        self.assertEqual(medium[BASIC].transitions["V"], 1)
        self.assertEqual(low[BASIC].appointments, 1)
        self.assertEqual(low["V"].transitions["V"], 1)
        self.assertEqual(medium[BASIC].combat, low[BASIC].combat)
        best = site_market(0.5, roles, schedule=0.01)
        self.assertEqual(best["V"].transitions[BASIC], 1)
        self.assertAlmostEqual(best["V"].value, 1.3)

    def test_rare_architectures_in_both_directions_and_neutral_ray(self):
        fleet = competing_fleet()
        critical = fleet.critical_fidelity()
        self.assertAlmostEqual(critical, 0.10223063734)
        for fidelity, limit in [(0, 0), (0.2, 1)]:
            for starting in [(0.01, 0), (0.99, 0.99)]:
                population = starting
                for _ in range(30000):
                    population = fleet.step(*population, fidelity)
                self.assertAlmostEqual(population[0], limit)
                if limit == 1:
                    self.assertAlmostEqual(population[1], 0.5723568)
        for share in (0.2, 0.5, 0.9):
            initial = (share, 0.5368084599511495 * share)
            following = fleet.step(*initial, critical)
            self.assertAlmostEqual(following[0], initial[0])
            self.assertAlmostEqual(following[1], initial[1])


if __name__ == "__main__":
    unittest.main()
