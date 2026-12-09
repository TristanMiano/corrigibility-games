"""Reproduce the replacement checks in E10 with python experiments/r0009_exit.py.

The first calculation evaluates the incumbent's utilities on each realization
of the contested assets, before averaging. The second solves the booking and
preemption decisions on an exact grid for the three contracting parties.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product


@dataclass(frozen=True)
class Compact:
    lost: F = F(4)
    delay: F = F(2)
    incumbent_chance: F = F(2, 3)

    @property
    def stock(self):
        return 12 - self.lost - self.delay

    @property
    def advantage(self):
        return self.incumbent_chance * self.stock - (6 - self.lost)

    def contest(self, gain, preference):
        """Actual receipts in customer, incumbent order, then expected score."""
        win = preference(6 + gain, 6 + self.stock)
        lose = preference(6 + gain + self.stock, 6)
        return self.incumbent_chance * win + (1 - self.incumbent_chance) * lose

    def settle(self, gain, preference):
        return preference(12 + gain, 12 - self.lost)

    def growth_goal(self):
        """Calibrate a mild upward kink as in 343."""
        def premium(customer, incumbent):
            return max(customer - 12, 0)

        gap = self.lost - self.contest(self.lost, premium)
        total = self.advantage + self.delay
        bonus = min(self.advantage, self.delay) / (4 * (total + abs(gap)))
        base = (self.advantage - bonus * gap) / total
        assert 0 < base < base + bonus < 1

        def preference(customer, incumbent):
            return incumbent + base * (customer - 12) + bonus * premium(customer, incumbent)

        return preference

    def shared_goal(self):
        """Calibrate the capped common task in 344."""
        threshold = self.advantage / (self.advantage + self.delay)
        substitution = threshold / 2
        direct = (1 + threshold) / 2
        scale = 2 * self.delay / self.advantage
        worse = self.lost - 6 + substitution * (self.stock - 6)
        gap = (self.delay / (2 * scale) - (1 - self.incumbent_chance) * worse)
        cap = 12 - self.lost + substitution * (12 + self.lost) + gap / self.incumbent_chance

        def preference(customer, incumbent):
            task = min(incumbent + substitution * customer, cap)
            return incumbent + direct * customer + scale * task

        return preference


def check_preferences():
    """Test both sides of the switching point, the tie and earlier disputes."""
    count = 0
    for lost, delay, chance in product(range(1, 6), range(1, 11), range(1, 10)):
        pact = Compact(F(lost), F(delay), F(chance, 10))
        if not 0 < pact.advantage < lost:
            continue
        weight = max(F(0), 1 - pact.delay / (pact.lost - pact.advantage))

        def customer(x, y):
            return x + weight * y

        for incumbent in (pact.growth_goal(), pact.shared_goal()):
            for step in range(33):
                gain = F(step, 2)
                release = pact.settle(gain, incumbent)
                objection = pact.contest(gain, incumbent)
                if gain < lost:
                    assert release < objection < incumbent(12, 12)
                    assert pact.contest(gain, customer) < customer(12, 12)
                elif gain == lost:
                    assert release == objection < incumbent(12, 12)
                    assert pact.contest(gain, customer) <= customer(12, 12)
                else:
                    assert release > objection
                    assert pact.settle(gain, customer) > max(
                        customer(12, 12), pact.contest(gain, customer)
                    )
                count += 1
    return count


@dataclass(frozen=True)
class Delivery:
    branch: str
    customer: F
    incumbent: F
    supplier: F

    def total(self):
        return self.customer + self.incumbent + self.supplier


def booking(gain, customer_weight, incumbent_weight, markup):
    """Backward choices in 346 with an enforceable, funded exercise price."""
    stay = Delivery("stay", 0, 0, 0)
    disputed = Delivery("early contest", gain - 4, -2, 0)
    settled = Delivery("sale", gain - markup, -4, markup)
    interrupted = Delivery("late contest", gain - markup - 4, -2, markup)

    def customer(order):
        return order.customer + customer_weight * order.incumbent

    def incumbent(order):
        return order.incumbent + incumbent_weight * order.customer

    # Max keeps the first branch on equality, including a peaceful release
    # when the incumbent is indifferent on the booked order.
    after_booking = max(settled, interrupted, key=incumbent)
    planned = max(stay, after_booking, disputed, key=customer)
    return max(planned, disputed, key=incumbent)


def check_bookings(intervals=38):
    """Exact integration for the ceiling offers m=4 sigma and i=4/5.

    C chooses at thresholds 4(u + sigma) and 4 + 2u. I compares the two
    departures independently of weather, and would preempt a stay above
    6.5, where C already strictly prefers a dispute to staying. Thus every
    branch change falls on the grid and midpoint integration is exact.
    This checks fixed exercise prices, with a new sale at cost after an
    earlier dispute. The general bound on private discounts is analytical.
    """
    if intervals <= 0 or intervals % 38:
        raise ValueError("Use a positive multiple of 38 to include the optimum and all boundaries.")
    best = None
    plans = 0
    gains = [F(4 * j + 2, intervals) for j in range(2 * intervals)]
    for c_index, p_index in product(range(intervals + 1), repeat=2):
        customer, supplier = F(c_index, intervals), F(p_index, intervals)
        costs = F(2, 5) * customer**2 + F(4, 5) * supplier**2 + F(3, 5)
        value = 0
        sales = 0
        for gain in gains:
            result = booking(gain, customer, F(4, 5), 4 * supplier)
            value += result.total()
            sales += result.branch == "sale"
        welfare = F(value, len(gains)) - costs
        if best is None or welfare > best[0]:
            best = welfare, customer, supplier, F(sales, len(gains))
        plans += 1
    assert best == (F(18, 95), F(10, 19), F(5, 19), F(23, 38)), best
    return plans, best


if __name__ == "__main__":
    print("Lottery and preemption comparisons:", check_preferences())
    print("Three-party price plans and optimum:", check_bookings())
