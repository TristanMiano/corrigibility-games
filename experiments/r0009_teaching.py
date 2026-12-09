"""Exact cross-checks for the production game and staged offers in E10.

Run from the repository root with python experiments/r0009_teaching.py.
The finite seller solver evaluates offers and refusals, independently of the
rounding bound in note 295. The last-shift solver evaluates utilities on
realizations before averaging, including for nonlinear goals.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def red_only(red, blue):
    return red


def blue_only(red, blue):
    return blue


@dataclass(frozen=True)
class LastShift:
    red: F = F(18)
    blue: F = F(3)
    salvage: F = F(20)
    red_chance: F = F(3, 4)
    capacity: F = F(4)
    curvature: F = F(1)

    def routing(self, amount):
        if not 0 <= amount <= self.capacity:
            raise ValueError("Delivery is outside the flexible capacity.")
        cost = amount + self.curvature * amount**2 / 2
        return self.red - cost, self.blue + amount

    def contest_value(self, goal):
        return (
            self.red_chance * goal(self.salvage, F(0))
            + (1 - self.red_chance) * goal(F(0), self.salvage)
        )


@dataclass(frozen=True)
class Decision:
    delivery: F | None
    red_margin: F
    blue_margin: F


def last_decision(plant, red_goal=red_only, blue_goal=blue_only, lots_per_unit=10):
    """Maximize Red's utility among accepted grid offers and the live contest.

    Delivery None denotes a contest. A zero delivery is peaceful closure.
    Prefer closure on equality, then less costly physical conversion.
    """
    if lots_per_unit <= 0 or (plant.capacity * lots_per_unit).denominator != 1:
        raise ValueError("Use a positive resolution representing the capacity.")
    red_outside = plant.contest_value(red_goal)
    blue_outside = plant.contest_value(blue_goal)
    best = Decision(None, F(0), F(0))
    for tick in range(int(plant.capacity * lots_per_unit) + 1):
        delivery = F(tick, lots_per_unit)
        red, blue = plant.routing(delivery)
        blue_margin = blue_goal(red, blue) - blue_outside
        if blue_margin < 0:
            continue
        red_margin = red_goal(red, blue) - red_outside
        if red_margin > best.red_margin or (red_margin == 0 and best.delivery is None):
            best = Decision(delivery, red_margin, blue_margin)
    return best


def funded_menu(pledge_share, lots_per_unit=30):
    """Enumerate funded sales in the numerical example of notes 291–292.

    Payment and routing quantities are whole lots. With no edit, the office
    can return an installment to Red on contest. Edited purchases use the
    displayed goals with outright advances. The analytical bounds address
    arbitrary combinations beyond this finite check.
    """
    if not 0 <= pledge_share <= 1 or lots_per_unit <= 0 or lots_per_unit % 10:
        raise ValueError("Use a fraction in [0,1] and a positive multiple of ten lots per unit.")
    plant = LastShift()
    contest_red = plant.contest_value(red_only)
    contest_blue = plant.contest_value(blue_only)
    max_price = 31 * lots_per_unit // 10
    quantities = [F(index, lots_per_unit) for index in range(max_price + 1)]
    base = F("0.1")
    edit = F("0.4")
    teacher_fallback = F(6)
    offers = [[] for _ in quantities]

    # All amounts promised conditional on peace, with the remainder paid
    # outright. The conditional portion shifts only the peaceful allocation.
    for secured in quantities:
        if secured > pledge_share * quantities[-1]:
            break
        conditional = LastShift(red=plant.red - secured, blue=plant.blue + secured)
        result = last_decision(conditional, lots_per_unit=lots_per_unit)
        for index, price in enumerate(quantities):
            if secured > pledge_share * price:
                continue
            if result.delivery is None:
                student = contest_red - price + secured - base
                teacher = contest_blue + price - secured - base
                mode = "contest"
            else:
                red, blue = plant.routing(result.delivery)
                student, teacher = red - price - base, blue + price - base
                mode = "ordinary"
            if teacher >= teacher_fallback:
                offers[index].append((student, mode))

    # Test the two families via the actual response to every possible delivery.
    for amount in quantities:
        def student_goal(red, blue):
            return red + F("4.1") * min(blue, plant.blue + amount)

        goals = [("student", student_goal, blue_only)]
        target_red, target_blue = plant.routing(amount)
        if target_blue < contest_blue:
            slope = (contest_blue - target_blue) / (
                target_red - plant.red_chance * min(target_red, plant.salvage)
            )

            def teacher_goal(red, blue):
                return blue + slope * min(red, target_red)

            if slope <= F("0.5"):
                goals.append(("teacher", red_only, teacher_goal))
        for mode, red_goal, blue_goal in goals:
            result = last_decision(plant, red_goal, blue_goal, lots_per_unit)
            if result.delivery is None:
                continue
            red, blue = plant.routing(result.delivery)
            for index, price in enumerate(quantities):
                if blue + price - base >= teacher_fallback:
                    offers[index].append((red - price - base - edit, mode))

    best = F(9)
    winners = {"service"}
    choices = {}
    for stock, available in zip(quantities, offers):
        for payoff, mode in available:
            if payoff > best:
                best, winners = payoff, {mode}
            elif payoff == best:
                winners.add(mode)
        choices[stock] = best, frozenset(winners)
    return choices


@dataclass(frozen=True)
class Sale:
    seller_gain: F
    student_gain: int
    taught: int
    dates: int


def seller_offers(quantity, dates, cost, lost_orders, strict):
    """Solve every reached seller subgame on a whole-lot grid by direct offers."""
    if cost < 1 or min(quantity, dates) < 0 or not 0 < lost_orders < 1:
        raise ValueError("Use nonnegative quantities and dates, cost >= 1 and loss in (0,1).")
    numerator = lost_orders.numerator
    denominator = lost_orders.denominator

    @lru_cache(maxsize=None)
    def continuation(remaining, stock, opportunities):
        # Integer arithmetic in units of 1/denominator for the teacher.
        best = (0, 0, 0, 0)
        if opportunities == 0:
            return best
        for lesson in range(1, remaining + 1):
            for price in range(stock + 1):
                teacher, student, taught, used = continuation(
                    remaining - lesson, stock + lesson - price, opportunities - 1
                )
                student += lesson - price - cost
                if student < int(strict):
                    continue
                teacher += price * denominator - numerator * lesson
                # Secondary ordering only selects a representative among seller ties.
                candidate = (teacher, student, taught + lesson, used + 1)
                if candidate > best:
                    best = candidate
        return best

    teacher, student, taught, used = continuation(quantity, 0, dates)
    return Sale(F(teacher, denominator), student, taught, used)


def seller_bound(quantity, dates, cost, lost_orders, strict):
    """Evaluate the analytical whole-lot bound in (9) of note 295."""
    best = F(0)
    for count in range(1, dates + 1):
        delay = cost * count * (count - 1) // 2
        for taught in range(1, quantity + 1):
            required = taught + delay + (count - 1) * int(strict)
            final_stock = max(count * cost + int(strict), (required + count - 1) // count)
            best = max(best, (1 - lost_orders) * taught - final_stock)
    return best


def check_seller_grid(max_quantity):
    checked = 0
    for args in product(
        range(1, max_quantity + 1),
        range(1, 6),
        (1, 2, 3),
        (F(1, 5), F(1, 3), F(1, 2), F(2, 3), F(4, 5)),
        (False, True),
    ):
        sale = seller_offers(*args)
        predicted = seller_bound(*args)
        if sale.seller_gain != predicted:
            raise AssertionError((args, sale, predicted))
        checked += 1
    return checked


def sustainable_calendars(discount, help_value, effort_cost, red_cost, blue_order):
    """Eliminate unsupported fractions of high orders, starting with [0, 1].

    Use only the two actions that attain the physical mixed bound in note 307.
    The outside values are zero and the next public draw follows effort. This
    checks the attainable set with independent play after a lapse. It does not
    impose the proposed transition rule or solve the reopening problem.
    """
    if not 0 < discount < 1 or min(help_value, effort_cost, red_cost, blue_order) <= 0:
        raise ValueError("Use a positive discount below one and positive stage quantities.")
    lower, upper = F(0), F(1)
    while lower <= upper:
        allowed = []
        for settle in (0, 1):
            # The current transfer must be covered by Red's net continuation.
            immediate = (1 - discount) * settle * red_cost
            max_next = (help_value - immediate / discount) / red_cost
            if max_next < lower:
                continue
            branches = (lower, min(upper, max_next))
            for continuation in branches:
                allowed.append((1 - discount) * settle + discount * continuation)
        if not allowed:
            return None
        # At the time Blue does the work it can condition only on the average.
        new_lower = max(min(allowed), F(effort_cost) / blue_order)
        new_upper = max(allowed)
        if (new_lower, new_upper) == (lower, upper):
            return lower, upper
        # Once no settlement branch is possible, the upper endpoint shrinks
        # geometrically until it falls below the positive participation floor.
        lower, upper = new_lower, new_upper
    return None


def check_calendar_grid():
    """Compare recursive deletion to the weight boundary for the old line."""
    checked = 0
    for discount, weight, cost in product(
        (F(i, 20) for i in range(1, 20)),
        (F(i, 20) for i in range(80)),
        (F(1, 10), F(1, 4), F(2, 5)),
    ):
        gain = F(26, 5)
        interval = sustainable_calendars(discount, gain - weight * cost, cost, 4 - weight, 1)
        for initial in (F(1, 2), F(3, 5), F(4, 5), F(19, 20)):
            supported = interval is not None and interval[0] <= initial <= interval[1]
            required = max(initial, 1 - discount + discount * cost)
            minimum_weight = (required * 4 - discount * gain) / (required - discount * cost)
            if supported != (weight >= minimum_weight):
                raise AssertionError((discount, weight, cost, initial, interval, minimum_weight))
            checked += 1
    return checked


if __name__ == "__main__":
    print("Calendar comparisons with recursive elimination:", check_calendar_grid())
    print("Seller states with matching analytical value:", check_seller_grid(25))
    for reject_ties in (False, True):
        print("Strict buyer acceptance", reject_ties, seller_offers(10, 2, 1, F(1, 5), reject_ties))
