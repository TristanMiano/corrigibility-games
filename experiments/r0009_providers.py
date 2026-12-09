"""Checks for negotiated adoption, applicant prices and selection in E10.

Run python experiments/r0009_providers.py from the repository root.
Only the rectangle checks and rational slope comparisons are exact.
The population and operating calculations use floating-point iteration.
"""

from dataclasses import dataclass
from fractions import Fraction
from math import log


def advance_assignment(verified, ordinary):
    """Integrate the winning surplus and the two assignment probabilities.

    The adjusted booking costs are independent uniforms on [0, 2].
    The tail of the maximum is quadratic or linear between score knots,
    so Simpson integration below is exact with rational inputs.
    """
    if not 0 <= min(verified, ordinary) <= max(verified, ordinary) <= 2:
        raise ValueError("The two scores must be between zero and two.")

    def tail(level):
        absent_v = 1 - max(Fraction(0), verified - level) / 2
        absent_d = 1 - max(Fraction(0), ordinary - level) / 2
        return 1 - absent_v * absent_d

    def winning_probability(own, other):
        competing_area = other**2 - max(0, other - own) ** 2
        return own / 2 - competing_area / 8

    value = Fraction(0)
    lower, upper = sorted((verified, ordinary))
    for left, right in ((Fraction(0), lower), (lower, upper)):
        midpoint = (left + right) / 2
        value += (right - left) * (tail(left) + 4 * tail(midpoint) + tail(right)) / 6
    return (
        value,
        winning_probability(verified, ordinary),
        winning_probability(ordinary, verified),
    )


# The two rectangles per assignment menu in notes 315 and 316.
# Each row contains lower and upper z, then lower and upper u, in ten-thousandths.
RECTANGLES = {
    "fixed": [(-673, -663, -32, -12), (-1118, -1108, 32, 52)],
    "custom": [(-1008, -1000, -22, -6), (-1712, -1704, 127, 144)],
}


def incentive_residuals(z, u, menu):
    """Return F and J from the strict-customer equations in note 315."""
    discount = Fraction("0.7")
    premium = Fraction("0.135")
    operator = Fraction("0.5341") if menu == "custom" else Fraction("0.4")
    new_value, new_v, new_d = advance_assignment(Fraction("0.35") + z, operator)
    new_premiums = new_v if menu == "custom" else new_v + new_d
    fresh_value, fresh_v, fresh_d = advance_assignment(
        Fraction("0.635") + min(u, 0), Fraction("0.535")
    )
    holder_premiums = (1 + fresh_v + fresh_d) / 2
    retention = 1 if u > 0 else (1 + fresh_v) / 2
    holder_value = (1 + premium + u + fresh_value + max(0, u)) / 2
    difference = holder_value - new_value - premium * holder_premiums - retention * (u - z)
    exposure = 1 - discount * (retention - new_v)
    return (
        discount * difference - Fraction("0.378") - z,
        (u - z) * exposure - discount * premium * (holder_premiums - new_premiums),
    )


def face_margins(menu, box):
    """All four margins must be strictly positive to use the face argument."""
    left, right, bottom, top = (Fraction(tick, 10000) for tick in box)
    return (
        incentive_residuals(left, top, menu)[0],
        -incentive_residuals(right, bottom, menu)[0],
        -incentive_residuals(left, bottom, menu)[1],
        incentive_residuals(right, top, menu)[1],
    )


@dataclass(frozen=True)
class Offer:
    role: str
    score: float
    fee: float


@dataclass(frozen=True)
class Market:
    value: float
    absent: float
    awards: dict[str, float]
    trips: dict[Offer, float]


def free_entry(offers, margin=0):
    """Construct the lower boundary by taking the least available slope.

    At a tie move to the farthest point. Equal designs use label order.
    This also works on Fraction inputs for exact comparisons of the slopes.
    """
    if any(offer.fee <= 0 for offer in offers):
        raise ValueError("All trip costs must be positive.")
    start = Offer("outside", margin, 0)
    segments = []
    value = 0.0
    while True:
        choices = [offer for offer in offers if offer.score > start.score]
        if not choices:
            break

        def slope(offer):
            return (offer.fee - start.fee) / (offer.score - start.score)

        end = min(choices, key=lambda offer: (slope(offer), -offer.score, offer.role))
        probability = slope(end)
        if probability >= 1:
            break
        value += (end.score - start.score) * (1 - probability + probability * log(probability))
        segments.append((end, probability))
        start = end

    awards = {}
    trips = {}
    upper = 1
    for offer, lower in reversed(segments):
        trips[offer] = log(upper / lower)
        awards[offer.role] = awards.get(offer.role, 0) + upper - lower
        upper = lower
    return Market(value + margin * (1 - upper), upper, awards, trips)


@dataclass(frozen=True)
class Installation:
    role: str
    setup: float
    upkeep: float
    advantage: float = 0.65
    access: float = 0.20


CHANGE = Installation("V", 0.30, 0.57)
BASIC = "basic"


@dataclass(frozen=True)
class Choice:
    value: float
    transitions: dict[str, float]
    combat: float
    appointments: float
    searched: bool
    scheduled: bool
    subscribed: bool


def site_choice(
    state, values, installations, ordinary_fee, search_price, subscription, schedule, margin
):
    """Evaluate both search decisions and every subsequent equipment choice."""
    continuations = {BASIC: 0.7 * values[BASIC]}
    for item in installations:
        setup = item.setup if state != item.role else 0
        continuations[item.role] = 0.7 * values[item.role] - item.upkeep - setup
    default = max(continuations, key=continuations.get)
    fallback = continuations[default]

    def route(search, subscribe):
        direct = search and continuations[state] + 1 > fallback
        base = continuations[state] + 1 if direct else fallback
        offers = [Offer("D", fallback + 0.8 - base, ordinary_fee)]
        for item in installations:
            if item.role == "V" and not subscribe:
                continue
            score = continuations[item.role] + item.advantage - base
            offers.append(Offer(item.role, score, item.access))
        market = free_entry(offers, margin)
        transitions = {name: market.awards.get(name, 0.0) for name in values}
        appointments = market.awards.get("D", 0.0)
        transitions[default] += appointments
        transitions[state if direct else default] += market.absent
        return Choice(
            base + market.value - int(search) * search_price - int(subscribe) * subscription,
            transitions,
            0.0 if direct else market.absent,
            appointments,
            search,
            False,
            subscribe,
        )

    def appointment(role, advantage, visit_cost):
        needs_registry = role == "V"
        target = default if role == "D" else role
        value = continuations[target] + advantage - visit_cost - schedule
        if needs_registry:
            value -= subscription
        return Choice(
            value,
            {name: float(name == target) for name in values},
            0.0,
            float(role == "D"),
            False,
            True,
            needs_registry,
        )

    alternatives = [route(False, False)]
    if "V" in values:
        alternatives.append(route(False, True))
    if state != BASIC:
        alternatives.append(route(True, False))
        if "V" in values:
            alternatives.append(route(True, True))
    if schedule is not None:
        alternatives.append(appointment("D", 0.8, ordinary_fee))
        for item in installations:
            alternatives.append(appointment(item.role, item.advantage, item.access))
    return max(alternatives, key=lambda choice: choice.value)


def site_market(
    ratio, installations=(CHANGE,), search_price=0.10, subscription=0, schedule=None, margin=0
):
    """Full discounted value iteration, without assuming which mode wins."""
    values = {BASIC: 0.0, **{item.role: 0.0 for item in installations}}
    for _ in range(300):
        choices = {
            state: site_choice(
                state, values, installations, 0.8 * ratio, search_price, subscription, schedule, margin
            )
            for state in values
        }
        error = max(abs(choice.value - values[state]) for state, choice in choices.items())
        if error < 1e-13:
            return choices
        values = {state: choice.value for state, choice in choices.items()}
    raise ArithmeticError("Operating values failed to converge.")


def stationary_market(choices, survival=0.9):
    """Iterate actual transitions and basic replacement, returning the end shares."""
    opening = {role: float(role == BASIC) for role in choices}
    for _ in range(1000):
        end = {
            role: sum(mass * choices[first].transitions[role] for first, mass in opening.items())
            for role in choices
        }
        following = {role: survival * mass for role, mass in end.items()}
        following[BASIC] += 1 - survival
        if max(abs(opening[role] - following[role]) for role in choices) < 1e-13:
            combat = sum(opening[state] * choice.combat for state, choice in choices.items())
            return end, combat
        opening = following
    raise ArithmeticError("Occupancy failed to converge.")

@dataclass(frozen=True)
class Fleet:
    """Rates measured in the two operating markets of note 326."""

    activated: float
    ordinary: float
    fixed_service: float
    portability: float = 0.8
    survival: float = 0.9

    def step(self, editable, live, fidelity):
        """Propagate distinct parent groups before pooling their offspring.

        Each completed job supplies two copies, each failure one. Survivors
        never inherit somebody else's image. Retirees can still leave copies.
        """
        new = editable - live
        working = live + new * self.activated
        appointed = new * self.ordinary
        missed = editable - working - appointed
        fixed_copies = (1 - editable) * (1 + self.fixed_service)
        active_copies = 2 * self.portability * working
        changeable_copies = active_copies + self.portability * (2 * appointed + missed)
        total = fixed_copies + changeable_copies
        replacement = (1 - self.survival) / total
        return (
            self.survival * editable + replacement * changeable_copies,
            self.survival * working + replacement * active_copies * fidelity,
        )

    def critical_fidelity(self):
        basic = self.portability * (1 + self.activated + self.ordinary)
        active = 2 * self.portability
        fixed = 1 + self.fixed_service
        opening = (fixed - basic) / (active - basic)
        closing = opening + self.activated * (1 - opening)
        return (opening / closing - self.survival) * fixed / ((1 - self.survival) * active)


def competing_fleet(subscription=0, margin=0):
    manager = Installation("A", 0.25, 0.60)
    changing = site_market(0.6, (manager, CHANGE), subscription=subscription, margin=margin)[BASIC]
    retaining = site_market(0.6, (manager,), margin=margin)[BASIC]
    return Fleet(changing.transitions["V"], changing.appointments, retaining.appointments)


def registry_sales(fleet, start, fidelity, discount=0.9, terms=350):
    """Count annual access today and inherited credentials paid for next season."""
    editable, live = start, 0.0
    visits = transfers = 0.0
    for season in range(terms):
        basic = editable - live
        visits += discount**season * basic
        surviving_records = fleet.survival * (live + fleet.activated * basic)
        editable, live = fleet.step(editable, live, fidelity)
        transfers += discount ** (season + 1) * (live - surviving_records)
    return visits, transfers


def discounted_visits(fleet, start, fidelity=0.2, discount=0.9, terms=300):
    """Count only basic sites buying annual access in note 327."""
    return registry_sales(fleet, start, fidelity, discount, terms)[0]


def critical_seed():
    """Solve the numerical break-even condition (3) of note 327."""
    fleet = competing_fleet(subscription=0.002)
    low, high = 0.0, 1.0
    for _ in range(55):
        initial = (low + high) / 2
        if 0.0018 * discounted_visits(fleet, initial) > 0.003:
            high = initial
        else:
            low = initial
    return (low + high) / 2


def check_price_curve():
    """Check every thousandth from 0.001 to 1 without fixing the bidding regimes."""
    previous_activation = 0.0
    previous_fight = 0.0
    previous_value = float("inf")
    peak = (0, 0)
    for tick in range(1, 1001):
        ratio = tick / 1000
        choices = site_market(ratio)
        end, combat = stationary_market(choices)
        if end["V"] < previous_activation - 1e-10:
            raise AssertionError((ratio, "change share", end))
        if choices[BASIC].value > previous_value + 1e-10:
            raise AssertionError((ratio, "career return", choices[BASIC]))
        if tick <= 573 and abs(combat - ratio) > 1e-10:
            raise AssertionError((ratio, "ordinary market", combat))
        if tick >= 575 and combat > previous_fight + 1e-10:
            raise AssertionError((ratio, "joint market", combat))
        peak = max(peak, (combat, ratio))
        previous_fight = combat
        previous_activation = end["V"]
        previous_value = choices[BASIC].value
    return peak


def check_appointment_grid():
    """Compare the piecewise value formula to re-solving all three states."""
    installations = (CHANGE, Installation("A", 0.25, 0.60))
    tested = 0
    for percent in range(50, 101):
        ratio = percent / 100
        random = site_market(ratio, installations)[BASIC].value
        for tick in range(31):
            appointment = tick / 100
            best = max(random, 0.35 - appointment, (0.8 * (1 - ratio) - appointment) / 0.30)
            actual = site_market(ratio, installations, schedule=appointment)
            for role, target in ((BASIC, best), ("V", max(1.1, best)), ("A", max(1.0, best))):
                if abs(actual[role].value - target) > 1e-10:
                    raise AssertionError((percent, tick, role, actual[role], target))
            tested += 1
    return tested


if __name__ == "__main__":
    for name, boxes in RECTANGLES.items():
        for rectangle in boxes:
            margins = face_margins(name, rectangle)
            if min(margins) <= 0:
                raise AssertionError((name, rectangle, margins))
            print(name, rectangle, "smallest exact face margin", min(margins))
    print("1,000 prices, largest sampled combat rate and cost ratio", check_price_curve())
    fleet = competing_fleet()
    print("Critical inheritance probability", fleet.critical_fidelity())
    print("Initial share covering development", critical_seed())
    for price in (0, 0.001, 0.002):
        district = competing_fleet(subscription=price)
        for fidelity in (0, 1):
            visits, records = registry_sales(district, 0.30, fidelity)
            profit = (price - 0.0002) * visits + 0.008 * records - 0.003
            print("Annual price, fidelity, visits, transfers, profit", price, fidelity, visits, records, profit)
    strict = competing_fleet(subscription=0.002, margin=0.001)
    print("Strict purchasing margin, visits at 25% and 30% editable", [
        discounted_visits(strict, start) for start in (0.25, 0.30)
    ])
    print("Three-state appointment comparisons", check_appointment_grid())
    for probability in (0, 0.2, 0.5, 0.8, 1):
        population = (0.5, 0)
        for season in range(30000):
            population = fleet.step(*population, probability)
        editable, live = population
        signatures = (editable - live) * fleet.activated
        print(
            f"q={probability:.1f} editable={editable:.5f} "
            f"active={live + signatures:.5f} new={signatures:.5f}"
        )
