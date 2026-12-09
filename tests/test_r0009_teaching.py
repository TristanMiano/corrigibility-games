"""Numerical regressions for teaching, genuine changes and later demands in E10."""

from fractions import Fraction as F
import unittest

from experiments.r0009_teaching import (
    LastShift,
    check_seller_grid,
    funded_menu,
    last_decision,
    seller_offers,
)


class PostLessonTests(unittest.TestCase):
    def test_settlement_band_and_lottery_value_of_a_cap(self):
        deliveries = [
            last_decision(LastShift(red_chance=chance)).delivery
            for chance in (F(3, 4), F(4, 5), F(9, 10), F(19, 20))
        ]
        self.assertEqual(deliveries, [None, 1, 0, None])
        plant = LastShift()
        capped = lambda red, blue: red + 4 * min(blue, 6)
        linear = lambda red, blue: red + 4 * blue
        self.assertEqual(plant.contest_value(capped), 21)
        self.assertEqual(plant.contest_value(linear), 35)
        self.assertEqual(last_decision(plant, capped).delivery, 3)
        self.assertIsNone(last_decision(plant, linear).delivery)

    def test_two_small_changes_are_jointly_effective(self):
        plant = LastShift()
        red_goal = lambda red, blue: red + F("1.2") * min(blue, F("6.1"))
        blue_goal = lambda red, blue: blue + F(".223") * red
        both = last_decision(plant, red_goal, blue_goal)
        self.assertEqual(both.delivery, F("3.1"))
        self.assertEqual(both.red_margin, F(".585"))
        self.assertEqual(both.blue_margin, F(".006185"))
        self.assertIsNone(last_decision(plant, blue_goal=blue_goal).delivery)
        self.assertLess(last_decision(plant, red_goal).delivery, F("3.1"))

    def test_goal_tail_discourages_an_extra_demand(self):
        plant = LastShift()

        def student(red, blue):
            return red + F("4.1") * min(blue, F("6.1"))

        def repaired(red, blue):
            return student(red, blue) + F("3.985") * max(0, blue - F("6.1"))

        def stretch(red, blue):
            return blue + F(8, 13) * max(0, blue - 7)

        self.assertEqual(last_decision(plant, student, stretch).delivery, 4)
        self.assertIsNone(last_decision(plant, repaired, stretch).delivery)
        target = last_decision(plant, repaired, lots_per_unit=100)
        self.assertEqual(target.delivery, F("3.1"))
        self.assertEqual(target.red_margin, F(".004625"))
        # Even on the continuous domain the objective decreases past the target.
        self.assertLess(repaired(*plant.routing(F("3.15"))), plant.contest_value(repaired))

    def test_teacher_repairs_its_own_future_revision_incentive(self):
        plant = LastShift()

        def minimal(red, blue):
            return blue + F(8, 33) * min(red, F("16.5"))

        def stable(red, blue):
            cutoff = F("16.5")
            return blue + min(red, cutoff) / 2 + F(17, 42) * max(0, red - cutoff)

        target = plant.routing(F(1))
        extra = plant.routing(F("1.5"))
        self.assertEqual(minimal(*extra) - minimal(*target), F(5, 22))
        self.assertEqual(stable(*target), plant.contest_value(stable))
        self.assertEqual(last_decision(plant, blue_goal=stable).delivery, 1)
        for index in range(41):
            if index != 10:
                self.assertLess(stable(*plant.routing(F(index, 10))), stable(*target))


class InstallmentTests(unittest.TestCase):
    def test_liquidity_reversals_with_reusable_installments(self):
        for pledge, minimum in ((F(0), 2), (F(2, 5), F(19, 15)), (F(1), 0)):
            for stock, (value, winners) in funded_menu(pledge).items():
                remaining = F("3.1") - stock
                edited = F("14.4") - remaining**2 / 2
                if stock < F("1.1"):
                    predicted = {"student": edited}
                else:
                    predicted = {
                        "contest": F("13.8"),
                        "ordinary": F("14.8") - max(remaining, minimum)**2 / 2,
                        "teacher": edited,
                    }
                self.assertEqual(value, max(predicted.values()), (pledge, stock))
                self.assertEqual(winners, {mode for mode in predicted if predicted[mode] == value})

    def test_seller_formula_against_direct_dynamic_offers(self):
        self.assertEqual(check_seller_grid(9), 1350)

    def test_whole_lots_can_make_strict_acceptance_increase_instruction(self):
        args = (10, 2, 1, F(1, 5))
        weak = seller_offers(*args, strict=False)
        strict = seller_offers(*args, strict=True)
        self.assertEqual((weak.taught, weak.seller_gain), (9, F(11, 5)))
        self.assertEqual((strict.taught, strict.seller_gain), (10, 2))
        self.assertLess(strict.seller_gain, weak.seller_gain)


if __name__ == "__main__":
    unittest.main()
