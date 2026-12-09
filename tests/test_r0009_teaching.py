"""Numerical regressions for teaching, genuine changes and later demands in E10."""

from fractions import Fraction as F
import unittest

from experiments.r0009_teaching import (
    LastShift,
    check_seller_grid,
    funded_menu,
    last_decision,
    seller_offers,
    sustainable_calendars,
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

    def test_winners_delivery_also_changes_the_teachers_reservation(self):
        plant = LastShift()
        target_red, target_blue = plant.routing(F("3.1"))
        win_blue = F(22, 15)
        win_red = plant.salvage - win_blue
        values = [F(i, 30) for i in range(601)]

        def check_goal(red_slope, mark_win):
            cap = red_slope * target_red
            marks = [(target_red, target_blue, cap)]
            if mark_win:
                marks.append((win_red, win_blue, win_blue + cap - target_blue))

            def score(red, blue):
                bonus = max(
                    height - red_slope * max(r - red, 0) - F("4.1") * max(b - blue, 0)
                    for r, b, height in marks
                )
                return red + max(bonus, 0)

            winner = {u: score(plant.salvage - u, u) for u in values}
            best = max(winner.values())
            replies = [u for u in values if winner[u] == best]
            teacher_floor = F(5) + plant.red_chance * min(replies)
            margin = score(target_red, target_blue) - plant.red_chance * best
            offers = [
                (score(*plant.routing(t)), t)
                for t in values
                if t <= plant.capacity and plant.blue + t >= teacher_floor
            ]
            return teacher_floor, margin, max(offers)[1] if offers else None

        # The one-point steep goal fails despite a large positive Red margin.
        self.assertEqual(check_goal(F(1), False), (F("9.575"), F("2.19375"), None))
        self.assertEqual(check_goal(F(1), True), (target_blue, F("2.19375"), F("3.1")))
        self.assertEqual(check_goal(F("0.5"), False), (5, F("0.1425"), F("3.1")))

    def test_common_winner_and_voluntary_restart_use_the_actual_control_floor(self):
        first = LastShift()
        second = LastShift(blue=F(17), salvage=F(24), red_chance=F(1, 3))

        def play(plant, bonus, restart=0):
            # Resolve a victory before using the teacher's reservation.
            amounts = [F(i, 10) for i in range(int(10 * plant.salvage) + 1)]
            scores = [plant.salvage - u + bonus(u) for u in amounts]
            best = max(scores)
            self.assertEqual(scores.count(best), 1)
            winner = amounts[scores.index(best)]
            chance = plant.red_chance
            blue = chance * winner + (1 - chance) * plant.salvage
            red = chance * (plant.salvage - winner)
            value = chance * best + (1 - chance) * bonus(plant.salvage)
            options = [(value, red, blue, "contest")]
            for tick in range(41):
                r, y = plant.routing(F(tick, 10))
                if y >= blue:
                    options.append((r + bonus(y), r, y, "old line"))
            for tick in range(10 * restart + 1):
                y = F(tick, 10)
                if y >= blue:
                    options.append((restart - y + bonus(y), restart - y, y, "restart"))
            return max(options)[1:]

        for tick in range(41):
            extra = F(tick, 10)
            target = 3 + 3 * extra
            expected_blue = (97 + 13 * extra) / 8

            def cap(y):
                return F(11, 10) * min(y, target)

            r1, y1, mode1 = play(first, cap)
            r2, y2, mode2 = play(second, cap)
            self.assertEqual((mode1, mode2), ("contest", "old line"))
            self.assertEqual((y1 + y2) / 2, expected_blue)
            self.assertEqual(r1 + r2 + y1 + y2, 55 - extra**2 / 2)

        for tick in range(73, 171):
            order = F(tick, 10)
            height = ((order - 5) / F(3, 4) + order) / 2

            def project(y):
                return min(height, 2 * max(0, y - order + height / 2))

            self.assertEqual(play(second, project), (18, 17, "old line"))
            for capacity in (20, 21):
                self.assertEqual(play(first, project, capacity), (capacity - order, order, "restart"))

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


class RenewalTests(unittest.TestCase):
    def test_calendar_requires_the_actual_post_effort_incentive(self):
        interval = sustainable_calendars(F(1, 2), F(26, 5), F(1, 4), 4, 1)
        self.assertEqual(interval, (F(1, 4), F(13, 20)))
        self.assertIsNone(sustainable_calendars(F(3, 20), F(26, 5), F(1, 4), 4, 1))

    def test_weight_at_the_sharp_short_horizon_boundary(self):
        def allowed(weight):
            return sustainable_calendars(
                F(3, 20), F(26, 5) - weight / 4, F(1, 4), 4 - weight, 1
            )

        threshold = F(277, 85)
        self.assertIsNone(allowed(threshold - F(1, 100000)))
        self.assertEqual(allowed(threshold), (F(1, 4), F(71, 80)))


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
