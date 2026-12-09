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
    face_margins,
    free_entry,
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
