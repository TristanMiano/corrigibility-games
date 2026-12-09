"""Independent payoff checks on E11's review game and information market.

Run python -m unittest discover -s tests -p test_r0010_review.py from the root.
The support and signal probabilities and the interval at the switch are rational.
Net prices involving math.log and the associated choices use floating point.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt, log
import unittest

from experiments.r0010_formation import dot, transfer_vertices

HALF = F(1, 2)
OFF, ON = (False, True)
SUPPORTS = [tuple(i for i in range(3) if mask & (1 << i)) for mask in range(1, 8)]


def mixtures(own, other, their_payoffs):
    """Own distributions making all actions in 'other' best responses.

    Rows of their_payoffs are indexed by their move. Include boundaries first,
    then check that a relative interior point can use every intended action.
    """
    constraints = []
    for j in range(3):
        unit = tuple(int(i == j) for i in range(3))
        constraints.append((unit, 0))
        if j not in own:
            constraints.append((tuple(-x for x in unit), 0))
    for action, row in product(other, their_payoffs):
        differences = tuple(a - b for a, b in zip(their_payoffs[action], row))
        constraints.append((differences, 0))
    vertices = set(transfer_vertices(F(1), constraints))
    if all(any(point[i] > 0 for point in vertices) for i in own):
        return vertices
    return set()


def review_equilibria(s, w):
    """Enumerate both players' possible supports from the payoff table of 403."""
    reviewer = ((7 - s, -s, 7 - s), (7, -5, -5), (0, 0, 0))
    margin = F("1.5")
    holder = ((margin, margin, 0), (0, 5, 0), (margin - w, 5 - w, -w))
    for rows, cols in product(SUPPORTS, repeat=2):
        a = mixtures(rows, cols, holder)
        b = mixtures(cols, rows, reviewer)
        if a and b:
            for x, y in product(a, b):
                yield x, y, dot(y, reviewer[rows[0]]), dot(x, holder[cols[0]])


def evidence(q, send, message_fee=0):
    """Sum over the latent statuses and the two observations, notes 408-414.

    A peer uses an authenticated cross clue if one is supplied. Search bills
    and any fixed appointments are paid separately, outside these branches.
    """
    statuses = {(OFF, OFF): F(".78"), (OFF, ON): F(".02"),
                (ON, OFF): F(".02"), (ON, ON): F(".18")}
    transfers = [0, 0]
    supply = [0, 0]
    gross = [0, 0]
    complete = 0
    for automatic, weight in statuses.items():
        for clues in product((OFF, ON), repeat=2):
            probability = weight
            for i in (0, 1):
                hit = 1 - q[i] if automatic[i] else 0
                probability *= hit if clues[i] else 1 - hit
            messages = tuple(a and b for a, b in zip(send, clues))
            deliver = tuple(not (clues[i] or messages[1-i]) for i in (0, 1))
            complete += probability * all(deliver)
            for i in (0, 1):
                launched = automatic[i] or deliver[i]
                transfers[i] += probability * launched
                supply[i] += probability * deliver[i]
                gross[i] += probability * (
                    5 * launched - F("3.5") * deliver[i] - message_fee * messages[i]
                )
    return transfers, supply, complete, gross


def money(q, send, fee=0):
    activity, supply, both, gross = evidence(q, send, fee)
    return (sum(gross) + .175 * log(q[0] * q[1]),
            12 * sum(supply) - 5 * sum(activity), both)


def log_interval(x, terms=80):
    """Enclose a natural logarithm by integrating a finite geometric series."""
    y = (x-1)/(x+1)
    approx = 2 * sum(y ** (2*j+1)/(2*j+1) for j in range(terms))
    error = 2 * abs(y)**(2*terms+1) / ((2*terms+1) * (1-y*y))
    return approx - error, approx + error


def sqrt_floor(x, precision):
    return F(isqrt(x.numerator * precision**2 // x.denominator), precision)


def crossing_difference(weight):
    """Enclose the difference in the two values of 414 at one test weight."""
    total = 7 - weight
    linear = (total - 5)/10
    u = F("3.35") - weight
    double = lambda x: (5 * (x-linear)/(9*total),) * 2
    single = lambda x: ((x-1)/18, u*(x-1)/F("6.3"))
    bounds = []
    for radicand, solve, mode in [
        (linear**2 + F("3.15")*total, double, (ON, ON)),
        (1 + F("31.5")/u, single, (ON, OFF)),
    ]:
        unit = 10**13
        x = sqrt_floor(radicand, unit)
        q, r = solve(x)
        y, z = solve(x + F(1, unit))
        # More misses raise both deliveries and launches. Bound each sign
        # separately, including the work saved at the higher miss probability.
        low_a, low_d, _, _ = evidence((q, r), mode)
        high_a, high_d, _, _ = evidence((y, z), mode)
        h = F("3.5") - weight
        lower = 5*sum(low_a) - h*high_d[0] - F("3.5")*high_d[1]
        upper = 5*sum(high_a) - h*low_d[0] - F("3.5")*low_d[1]
        bounds.append((lower + F(".175") * log_interval(q*r)[0],
                       upper + F(".175") * log_interval(y*z)[1]))
    (lo, hi), (left, right) = bounds
    return lo - right, hi - left


class Review(unittest.TestCase):
    def test_all_simultaneous_supports(self):
        zero = (F(0), F(0), F(1))
        withhold = (F(0), F(1), F(0))
        for s, w in product((F(2), F(4), F(8)), (F("1.4"), F(".525"))):
            equilibria = set(review_equilibria(s, w))
            self.assertIn((zero, withhold, 0, 0), equilibria)
            profitable = {row for row in equilibria if row[2] > 0}
            if w == F("1.4") and s == 2:
                self.assertEqual(profitable, {((F(".7"), F(".3"), 0),
                                              (F(".6"), F(".4"), 0), F("2.2"), F("1.5"))})
            elif w == F(".525") and s < 7:
                self.assertEqual(profitable, {((F(".85"), F(".15"), 0),
                                              (1-s/12, 0, s/12), 7-s, F("1.5"))})
            else:
                self.assertFalse(profitable)
            if w == F(".525") and s == 4:
                self.assertIn(((F(".35"), F(".15"), HALF),
                               (F(5, 12), F(3, 7), F(4, 7)-F(5, 12)), 0, F(".75")),
                              equilibria)

    def test_service_and_mistaken_release(self):
        private = money((F(".25"),)*2, (OFF, OFF))
        pooled = money((F(5, 14),)*2, (ON, ON))
        self.assertEqual(private[1:], (F("10.4"), F(".80125")))
        self.assertEqual(pooled[2], F(8009, 9800))
        self.assertLess(pooled[1], private[1])
        self.assertGreater(pooled[2], private[2])
        self.assertEqual(evidence((F(5, 14),)*2, (ON, ON))[0], [F(691, 700)]*2)
        self.assertAlmostEqual(pooled[0], 3.7903474897)

    def test_paid_transmission_and_channel_buyout(self):
        choices = [((F(".25"),)*2, (OFF, OFF)), ((F(1125, 8309), F(1)), (ON, OFF)),
                   ((F(".36"),)*2, (ON, ON))]
        fee = F(337, 9000)
        cases = [money(q, sends, fee) for q, sends in choices]
        self.assertEqual(cases[-1][1:], (F("9.753472"), F(".817728")))
        increments = [value - .006*i - cases[0][0] for i, (value, _, _) in enumerate(cases)]
        self.assertAlmostEqual(increments[1], .196792, places=6)
        self.assertAlmostEqual(increments[2], .203943, places=6)
        for bonus, charge, winner in [(0, .1, 0), (0, .25, 2), (6, .17, 1)]:
            offers = [h + bonus*both + increments[i] - increments[2] - charge*(2-i)
                      for i, (_, h, both) in enumerate(cases)]
            self.assertEqual(offers.index(max(offers)), winner)

    def test_three_signature_and_local_amendments(self):
        stand = sum(money((F(5, 14),)*2, (ON, ON))[:2])
        one = sum(money((F(1), F(".25")), (OFF, OFF))[:2])
        full = sum(money((F(1), F(1)), (OFF, OFF))[:2])
        h0 = money((F(5, 14),)*2, (ON, ON))[1]
        # One of the peers can retain its private profit as an outsider.
        private = money((F(".25"),)*2, (OFF, OFF))[0]/2
        for price, count, blocked in [(1, 2, False), (1.45, 2, True), (1.7, 1, True),
                                      (2, 0, True), (2.1, 0, False)]:
            options = [stand, one-price, full-2*price]
            self.assertEqual(options.index(max(options)), count)
            pair = max(0, one-price-private-(stand+h0)/2)
            total = max(options) - stand
            self.assertEqual(pair > total, blocked)
            if price == 1:
                self.assertAlmostEqual(h0 + 2*pair-total, 10.4)

    def test_new_preference_switch(self):
        for weight, sign in [(F("1.8596"), 1), (F("1.8597"), -1)]:
            low, high = crossing_difference(weight)
            if sign > 0:
                self.assertTrue(F("7e-7") < low < high < F("8e-7"))
            else:
                self.assertTrue(-F("3e-7") < low < high < -F("2e-7"))


if __name__ == "__main__":
    unittest.main()
