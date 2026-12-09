"""Exact price, formation and appointment checks for E11, notes 366-379.

Run python experiments/r0010_formation.py from the repository root.
A pair is indexed by its nonmember, so the order of pair values is BH, AH, AB.
The appointment checks solve the transfer problems from the original votes.
"""

from fractions import Fraction as F
from itertools import combinations, product

A, B, H = OWNERS = (0, 1, 2)
ZERO = (F(0), F(0), F(0))
PEERS = (A, B)


def other_two(index):
    return tuple(owner for owner in OWNERS if owner != index)


def mean(outcomes):
    rows = list(outcomes)
    return tuple(F(sum(values), len(rows)) for values in zip(*rows))


def unblocked(total, pair_values):
    """Enumerate integer filings and all two-person ways to improve on one."""
    for a in range(total + 1):
        for b in range(total - a + 1):
            pay = a, b, total - a - b
            for excluded, budget in enumerate(pair_values):
                left, right = other_two(excluded)
                if any(
                    first >= pay[left]
                    and budget - first >= pay[right]
                    and (first > pay[left] or budget - first > pay[right])
                    for first in range(budget + 1)
                ):
                    break
            else:
                yield pay


def supported_full_offers(total, pair_values):
    """Whole offers surviving competition at every integral late split."""
    for proposer in OWNERS:
        left, right = other_two(proposer)
        budget = pair_values[proposer]
        for first in range(budget + 1):
            offer = [0, 0, 0]
            offer[left] = first
            offer[right] = budget - first
            offer[proposer] = total - budget
            alternatives = (
                pair_values[right] - offer[left],
                pair_values[left] - offer[right],
            )
            if offer[proposer] >= max(alternatives):
                yield tuple(offer)


def check_bounds(limit=8):
    count = 0
    for total in range(1, limit + 1):
        for budgets in product(range(total + 1), repeat=3):
            stable = set(unblocked(total, budgets))
            offered = set(supported_full_offers(total, budgets))
            assert bool(stable) == (sum(budgets) <= 2 * total)
            assert offered <= stable
            low = max(0, budgets[A] + budgets[B] - total)
            high = total - budgets[H]
            assert {row[H] for row in stable} == set(range(low, high + 1))
            if stable:
                for owner in OWNERS:
                    values = [row[owner] for row in stable]
                    assert {min(values), max(values)} <= {row[owner] for row in offered}
            else:
                assert not offered
            count += 1
    return count


def governments(orders, vote, guest, outside_priority, base=F(1)):
    """Price each feasible use of two slots, including two guest jobs."""
    jobs = [
        (chosen, sum(orders[i] for i in chosen))
        for size in range(3)
        for chosen in combinations(OWNERS, size)
    ]
    governments = {"ordinary": base, "joint": base + max(v for _, v in jobs) - vote}
    budgets = []
    for absent, own in enumerate(orders):
        outside = max(
            value - guest for chosen, value in jobs if any(i != absent for i in chosen)
        )
        gain = max(outside - own, 0)
        governments[absent] = base + own + gain
        budgets.append(base + own + (1 - outside_priority) * gain)
    return governments, tuple(budgets)


def dot(prices, amounts):
    return sum(price * amount for price, amount in zip(prices, amounts))


def transfer_vertices(total, constraints):
    """Solve three-variable price problems by cutting the budget plane.

    Each constraint is a row of utility weights and a lower bound.
    Including both signs of one row fixes an excluded party's receipt.
    """
    rows = []
    for (a, b, h), floor in constraints:
        rows.append((a - h, b - h, floor - h * total))
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        determinant = a * e - b * d
        if not determinant:
            continue
        first = F(c * e - b * f, determinant)
        second = F(a * f - c * d, determinant)
        outcome = first, second, total - first - second
        if all(dot(weights, outcome) >= floor for weights, floor in constraints):
            yield outcome


def weights(concerns):
    return ((1, concerns[A], 0), (concerns[B], 1, 0), (0, 0, 1))


def offer(proposer, absent, total, refusal, values, guards):
    """Maximize the then-current proposer objective with all applicable vetoes."""
    conditions = []
    for owner in OWNERS:
        own = tuple(int(owner == index) for index in OWNERS)
        if owner == absent:
            conditions.extend([(own, 0), (tuple(-v for v in own), 0)])
        elif owner != proposer:
            conditions.append((values[owner], dot(values[owner], refusal)))
            if owner in guards:
                conditions.append((own, refusal[owner]))
    return max(transfer_vertices(total, conditions), key=lambda row: dot(values[proposer], row))


def appointments(active, concerns=(F(0), F(0)), guards=(), vote=F("3.1")):
    """Solve both appointments, with expensive guest access as in 375."""
    orders = tuple(F("7.3") if i in active else F(3) for i in (B, A)) + (F(8),)
    totals, budgets = governments(orders, vote, 14, F(1))
    values = weights(concerns)
    answers = []
    for proposer in OWNERS:
        others = other_two(proposer)
        refusal = mean(
            offer(winner, proposer, budgets[proposer], ZERO, values, guards)
            for winner in others
        )
        whole = offer(proposer, None, max(totals.values()), refusal, values, guards)
        candidates = [whole, refusal, ZERO]
        for absent in others:
            pair = offer(proposer, absent, budgets[absent], refusal, values, guards)
            candidates.append(pair)
        answers.append(max(candidates, key=lambda row: dot(values[proposer], row)))
    return tuple(answers)


def check_peer_goals():
    count = 0
    for alpha, beta in product((F(0), F(1, 100), F(1, 50)), repeat=2):
        for guard_a, guard_b in product((False, True), repeat=2):
            guards = {i for i, present in enumerate((guard_a, guard_b)) if present}
            criteria = weights((alpha, beta))
            residual_a = 0 if guard_a else alpha / (1 - alpha)
            residual_b = 0 if guard_b else beta / (1 - beta)
            states = ((), (A,), (B,), PEERS)
            for state in states:
                revised = appointments(state, (alpha, beta), guards)
                original = appointments(state)
                adjustment = (
                    (original[A][A] + F("4.5")) * residual_b
                    - (original[B][B] + F("4.5")) * residual_a
                ) / 3
                assert mean(revised)[A] == mean(original)[A] + adjustment
                assert all(x[H] == y[H] for x, y in zip(revised, original))
                count += 1

            with_a = appointments((A,), (alpha, beta), guards)
            neither = appointments((), (alpha, beta), guards)
            willingness = dot(criteria[A], mean(with_a)) - dot(criteria[A], mean(neither))
            assert willingness == F("1.45") - F(".7") * alpha + (1 - alpha) * (
                F(11, 15) * residual_b + F(".7") * residual_a
            )
            on_b = dot(criteria[A], with_a[B]) - dot(criteria[A], neither[B])
            assert on_b == F("2.15") - (F("2.1") * alpha if guard_a else 0)
    return count


def private_bid(bill, bid, reading_charge=F(".1")):
    """The option to observe the appointment is itself a private choice."""
    concerns = (F(1, 50), F(1, 50))
    criteria = weights(concerns)
    base = appointments((), concerns, PEERS)
    active = appointments((A,), concerns, PEERS)
    gains = []
    for earlier, later in zip(base, active):
        effects = (later[A] - earlier[A] - bid, later[B] - earlier[B], later[H] - earlier[H] + bid - bill)
        gains.append(tuple(dot(values, effects) for values in criteria))
    selective = mean(row if row[H] > 0 else ZERO for row in gains)
    read = selective[A], selective[B], selective[H] - reading_charge
    return max([ZERO, mean(gains), read], key=lambda row: row[H])


def interruption_prices():
    """Keep only offers the prospective sponsor would willingly make."""
    viable = {}
    for units in range(101):
        bid = F(3 * units, 100)
        sponsor, rival, human = private_bid(F("4.888"), bid)
        if sponsor > F(".001"):
            compensation = next(F(3 * j, 100) for j in range(101) if F(3 * j, 100) >= human)
            viable[bid] = -rival - compensation
    return viable


if __name__ == "__main__":
    print("Three-party budgets and stable human ranges:", check_bounds())
    print("Appointment problems with modified objectives and monetary vetoes:", check_peer_goals())
    for case in ((), (A,), (B,), PEERS):
        print("Available endpoints", case, "average receipts", mean(appointments(case)))
    print("Sponsor bids and rival interruption thresholds:", interruption_prices())
