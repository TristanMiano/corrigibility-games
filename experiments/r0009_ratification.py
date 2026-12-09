"""Exact comparisons for the forecast and consent problems in E10.

Run python experiments/r0009_ratification.py from the repository root.
The public-forecast calculation enumerates the vertices of the ratification
polygon. The private-forecast calculation constructs actual application games
and enumerates best-response regions, without imposing the imitation bounds
in note 338 on the equilibria it finds.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import lcm


def public_offers(probability, cost, budget):
    """Feasible corner offers (gain, north duty, south duty) in 337."""
    other = 1 - probability
    # Both nonnegative duty shares, their upper bounds and the two
    # participation constraints after the best early transfer.
    rows = (
        (-1, 0, 0),
        (0, -1, 0),
        (1, 0, 1),
        (0, 1, 1),
        (2 * probability + cost, -8 * other, budget),
        (-8 * probability, 2 * other + cost, budget),
    )
    for (a, b, r), (d, e, s) in combinations(rows, 2):
        determinant = a * e - b * d
        if not determinant:
            continue
        north = F(r * e - s * b, determinant)
        south = F(a * s - d * r, determinant)
        if all(x * north + y * south <= lim for x, y, lim in rows):
            value = (6 * probability - cost) * north + (6 * other - cost) * south
            yield value, north, south


def public_solution(probability, cost, budget):
    """Evaluate the proposed rule, including ties and certain weather."""
    other = 1 - probability
    required = 2 * probability + cost
    if 6 * other >= cost:
        south = F(1)
    elif 60 * probability * other <= cost * (2 + cost):
        south = F(0)
    else:
        south = min(F(1), max(F(0), required - budget) / (8 * other))
    north = min(F(1), (budget + 8 * other * south) / required)
    value = (6 * probability - cost) * north + (6 * other - cost) * south
    return value, north, south


def check_public_forecasts():
    count = 0
    for step, charge, funds in product(range(26), range(1, 15), range(10)):
        args = F(25 + step, 50), F(charge, 5), F(funds, 3)
        candidates = set(public_offers(*args))
        choice = public_solution(*args)
        assert choice in candidates and choice[0] == max(candidates)[0], args
        count += 1
    return count


# The application choices are decline, apply A or B without investigating,
# and investigate then apply A or B only as a recipient.
ACTIONS = ((False, None), (False, 0), (False, 1), (True, 0), (True, 1))


def application_payoffs(rule, prices, charge=F(3, 5)):
    """Each rule entry specifies the two probabilities of commissioning."""
    tables = [[], []]
    for north, south in product(ACTIONS, repeat=2):
        moves = (north, south)
        receipts = [-prices[i] if moves[i][0] else F(0) for i in range(2)]
        for donor in range(2):
            if moves[donor][0] or north[1] is None or south[1] is None:
                continue
            duties = rule[2 * north[1] + south[1]]
            for i in range(2):
                change = -2 if i == donor else 8
                receipts[i] += F(change * duties[donor] - charge * duties[i], 2)
        for i in range(2):
            tables[i].append(receipts[i])
    width = len(ACTIONS)
    north_table, south_table = (
        tuple(tuple(table[j:j + width]) for j in range(0, len(table), width))
        for table in tables
    )
    return north_table, tuple(zip(*south_table))


@lru_cache(maxsize=10000)
def indifference_mix(differences):
    """Solve a normalized indifference system with integer elimination."""
    size = len(differences) + 1
    rows = [[1] * (size + 1)]
    rows.extend([*row, 0] for row in differences)
    for col in range(size):
        pivot = next((i for i in range(col, size) if rows[i][col]), None)
        if pivot is None:
            return None
        rows[pivot], rows[col] = rows[col], rows[pivot]
        for i in range(col + 1, size):
            weight = rows[i][col]
            if weight:
                rows[i] = [
                    rows[col][col] * x - weight * y
                    for x, y in zip(rows[i], rows[col])
                ]
    mix = [F(0)] * size
    for i in reversed(range(size)):
        subtotal = sum(rows[i][j] * mix[j] for j in range(i + 1, size))
        mix[i] = F(rows[i][-1] - subtotal, rows[i][i])
        if mix[i] <= 0:
            return None
    return tuple(mix)


def response_vertices(table):
    """Record possible opposing supports, best replies and highest payoff.

    A vertex with k positive probabilities ties k independent supporting
    payoff planes (or uses a pure opposing action at k=1). Extra ties are
    retained. On each equilibrium support pair the two mixing polytopes are
    independent. Maximizing combined payoff can use a vertex of each.
    """
    scale = lcm(*(v.denominator for row in table for v in row))
    rows = tuple(tuple(int(v * scale) for v in row) for row in table)
    actions = range(len(rows))
    vertices = {}
    for size in range(1, len(rows) + 1):
        choices = list(combinations(actions, size))
        for support, tied in product(choices, repeat=2):
            reference = rows[tied[0]]
            differences = tuple(
                tuple(rows[i][j] - reference[j] for j in support)
                for i in tied[1:]
            )
            mix = indifference_mix(differences)
            if mix is None:
                continue
            scores = [
                sum(row[j] * prob for j, prob in zip(support, mix))
                for row in rows
            ]
            best = max(scores)
            if scores[tied[0]] != best:
                continue
            replies = frozenset(i for i, value in enumerate(scores) if value == best)
            key = frozenset(support), replies
            value = best / scale
            if key not in vertices or value > vertices[key]:
                vertices[key] = value
    return vertices


def best_equilibrium(rule, prices):
    """Highest combined Nash payoff in a two-application game."""
    left, right = map(response_vertices, application_payoffs(rule, prices))
    return max(
        north_gain + south_gain
        for (south, north_replies), north_gain in left.items()
        for (north, south_replies), south_gain in right.items()
        if south <= south_replies and north <= north_replies
    )


def optimal_duties(prices):
    limits = [min(F(1), 2 * price / F(13, 5)) for price in prices]
    return tuple(min(own, F(5, 2) * other) for own, other in (limits, limits[::-1]))


def check_private_rules():
    count = 0
    assignments = tuple(product((0, 1), repeat=2))
    for prices in ((F(1), F(1)), (F(13, 50), F(2)), (F(0), F(3, 2))):
        duties = optimal_duties(prices)
        bound = F(12, 5) * sum(duties)
        for rule in product(assignments, repeat=4):
            gain = best_equilibrium(rule, prices)
            assert 0 <= gain <= bound, (rule, prices, gain, bound)
            count += 1
        # A single permitted lottery, duplicated at both application labels.
        assert best_equilibrium((duties,) * 4, prices) == bound
    return count


def check_metered_rows():
    """Check the supporting lines of 358 at affine transfer endpoints."""
    count = 0
    for tick in range(100, 400):
        loss = F(tick, 100)
        baseline = 8 - 2 * loss
        donor_slope = max(F(1), 2 * loss / F("2.6"))
        blind_slope = max(F(1), (2 * loss - F("0.6")) / F("2.6"))
        both_slope = donor_slope**2 / blind_slope
        assert blind_slope <= donor_slope <= both_slope <= loss
        assert (donor_slope - blind_slope) * (1 + 1 / donor_slope) < blind_slope
        # Sacrifice including the actual assignment, unused cost, minimum payment.
        for cost, idle, lower in [
            (F("2.6"), F("0.6"), 0),
            (F(2), F(0), 2),
            (F("4.3"), F("0.3"), 0),
            (F("4.2"), F("2.2"), 0),
        ]:
            for payment in (lower, 8 / loss):
                exposure = cost - payment
                gain = 8 - loss * payment - baseline
                assert gain - idle <= blind_slope * exposure
                assert gain <= min(donor_slope * exposure, both_slope * exposure, loss * exposure)
                count += 1
    return count


def one_reader_replies(price, reserve, payment=F(2)):
    """Best blind and informed payoffs at the report rule of 359.

    Rows are actual roles of North. North can decline or send either report,
    even in the wrong role. South faces a truthful North and may decline.
    """
    north = [
        (F(0), payment - 2, -reserve * (2 + 2 + F("0.3"))),
        (F(0), F(0), 8 - F("0.3") * reserve),
    ]
    south = [
        (F(0), 8 - F("2.1") * payment),
        (F(0), -2 - F("0.6")),
    ]

    def replies(rows, reading_cost):
        blind = max(sum(column) / 2 for column in zip(*rows))
        informed = max(
            (first + second) / 2 - reading_cost
            for first, second in product(*rows)
        )
        return blind, informed

    return replies(north, price), replies(south, F(2))


if __name__ == "__main__":
    print("Public forecast and credit comparisons:", check_public_forecasts())
    print("Private two-application equilibrium comparisons:", check_private_rules())
    print("Metered price and qualification endpoints:", check_metered_rows())
