"""Exact checks for E13. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

from fractions import Fraction as F
from itertools import product
import unittest


Q = (F(3, 5), F(5, 8))
WEIGHTS = (F("1.02"), F("1.68"))
LOT = F(".09")


def retail(q, w, beta, shift=0):
    # Choose the posted price maximizing gross value, then coverage.
    return max(
        (F(0), F(0), None),
        (6 + shift - 1 - w + beta, F(1), 6 + shift),
        (q * (10 + shift - 1 - w + beta), q, 10 + shift),
    )


def quote(q, capital, lam, beta, shift=0, legacy=F("5.5"), floor=0):
    """Maximize over both pricing intervals, zero and royalty limits.

    Arguments lam, beta may include delivery slopes. Returns O value,
    coverage, license indicator, toll, fee, retail price and R income.
    No-use constants omitted. Largest optimal toll breaks a tie.
    """
    opportunities = [(F(0), F(0), False, 0, 0, None, 0)]
    for mass, p in [(q, 10 + shift), (F(1), 6 + shift)]:
        opportunities.append((mass * (p - legacy + lam), mass, False, 0, 0, p, 0))
    cap = 5 + shift + beta - 4*q/(1-q)
    for w in {F(floor), cap, 9 + shift + beta}:
        if w < floor:
            continue
        margin, mass, price = retail(q, w, beta, shift)
        if not mass:
            continue
        fee = min(capital, margin)
        income = mass * (price - 1 - w) - fee
        opportunities.append((fee + mass*(w - 2 + lam), mass, True, w, fee, price, income))
    return max(opportunities)


def response(q, capital, lam, incumbent, visit, targets):
    """Score observed public replacements using incumbent, not target, value."""
    options = []
    for target in set(targets) | {incumbent}:
        _, mass, _, _, _, price, income = quote(q, capital, lam, target)
        value = income + mass*incumbent - (0 if target == incumbent else visit)
        options.append((value, target == incumbent, mass, target, price))
    return max(options)


def two_sites(beta=WEIGHTS):
    return [quote(q, 7, F("2.1"), b) for q, b in zip(Q, beta)]


def bills(forecast):
    return tuple(((4*(q-forecast)) // LOT)*LOT for q in Q)


def order_receipt(q, forecast):
    # Search all pooled cent prices, selecting maximal feasible billing lot.
    prices = (F(j, 100) for j in range(300, 601))
    return max((p - 3 + ((6 - p + 4*(q - forecast)) // LOT)*LOT - 7*q, p)
               for p in prices)


class Renewal(unittest.TestCase):
    def test_licensing_or_legacy(self):
        q = F(1, 2)
        self.assertEqual(quote(q, 7, 0, 0)[5], 10)
        for capital, pooled_return in [(F("3.5"), F("2.5")), (2, 1)]:
            out = quote(q, capital, 6, 0)
            self.assertEqual((out[0]-6, out[3], out[5]), (pooled_return, 1, 6))
        self.assertEqual(quote(Q[0], 6, 4, 0)[2:4], (True, 9))
        self.assertFalse(quote(Q[0], 6, 10, 0)[2])
        self.assertEqual(quote(Q[0], 6, 4, 0, floor=-1)[3:6], (-1, 6, 6))

    def test_keep_revert_and_bottleneck(self):
        for hundredths in range(500, 601):
            capital = F(hundredths, 100)
            value, keep, _, _, price = response(Q[0], capital, 4, 1, F(".05"),
                                                [0, F(".99"), F("1.1"), 2])
            self.assertEqual(keep and price == 6, 520 <= hundredths <= 545)
            self.assertGreaterEqual(value, F(".55"))

    def test_unilateral(self):
        targets = [F(i, 10) for i in range(21)]
        for weight, target in [(F("2.5"), F(".5")), (0, 0)]:
            self.assertEqual(response(F(".5"), 3, weight, 0, F(".2"), targets)[3],
                             target)

    def test_bond_recipients(self):
        for shift, price in [(-3, 7), (0, 6)]:
            self.assertEqual(quote(Q[0], 6, 2, 1, shift)[5], price)
        # A payment between the suppliers can change the provider.
        old = quote(F(".25"), F(1, 3), 0, 0, legacy=F("3.25"))
        new = quote(F(".25"), F(1, 3), -1, 1, legacy=F("3.25"))
        self.assertFalse(old[2])
        self.assertTrue(new[2])
        self.assertEqual(new[0] + new[6] + new[1] - old[0], F(".25"))

    def test_best_retention_target(self):
        incumbent = two_sites()
        self.assertEqual([row[3] for row in incumbent], [F(".02"), F(1, 75)])
        self.assertEqual([row[4] for row in incumbent], [6, F(20, 3)])
        candidates = list(product([0, 1, WEIGHTS[0]], [0, F(5, 3), WEIGHTS[1]]))
        payoffs = {}
        for b in candidates:
            rows = two_sites(b)
            old_r = sum(row[6] + old*row[1] for row, old in zip(rows, WEIGHTS))
            payoffs[b] = (sum(row[0] for row in rows), old_r - (b != WEIGHTS)*F(".12"))
        best = max(v[1] for v in payoffs.values())
        self.assertEqual(best, F("1.542"))
        # Allow even favorable tie resolution for every alternative.
        bid = max((o - (best-r) - F(".02"), b) for b, (o, r) in payoffs.items())
        self.assertEqual(bid[1], WEIGHTS)
        self.assertEqual(bid[0] - payoffs[(0, 0)][0], F(".1905"))

    def test_initial_prices(self):
        o = sum(row[0] - F("2.1")*row[1] for row in two_sites()) - F("1.542")
        r = sum(row[6] for row in two_sites()) + F("1.542")
        to_r = -(r // LOT)*LOT
        self.assertEqual(r + to_r, F(".012"))
        for forecast, gain, boundary in [(0, "2.003", ".322"), (F(".02"), "1.823", ".342")]:
            net = o - 7*sum(Q) + sum(bills(forecast)) - to_r - F(".18")
            ordinary = sum(order_receipt(q, forecast)[0] for q in Q)
            self.assertEqual(net, F(gain))
            self.assertEqual(ordinary-net, F(boundary))
            for j in range(0, 101):
                z = F(j, 100)
                self.assertEqual(net > ordinary-z, z > F(boundary))

    def test_forecast_and_type_incentives(self):
        for q, cap, fee in zip(Q, WEIGHTS, bills(F(".02"))):
            self.assertLess(fee, 4*(q-F(".02")))
            self.assertEqual(quote(q+F(".02"), 7, 4, cap)[5], 10)
            self.assertLess((1-q)*3-4*q, 0)
            self.assertEqual(quote(q-F(".02"), 7, 0, 0)[5], 10)

    def test_power_shift(self):
        for work in range(44, 53):
            recovered = max(ready + dispersed
                            for ready in range(33) for dispersed in range(49)
                            if ready + 2*dispersed <= min(70, work))
            self.assertEqual(recovered, 32 + (work-32)//2)
            # Divisible batches can also use a final half-unit.
            frontier = recovered + F(work % 2, 2)
            self.assertLess(frontier / 4, 35-24)
            for reserve, gain in product(map(F, [".99", "1", "1.2"]), [0, F(".012")]):
                contest = F(".9")*frontier > 35 + gain + reserve
                self.assertEqual(contest, work > 2*(35+gain+reserve)/F(".9")-32)
                if work == 48:
                    self.assertEqual(contest, gain == 0 and reserve == F(".99"))
                if work == 50:
                    self.assertTrue(contest)

    def test_delayed_meter(self):
        for a, b, fixed, expected in [(F(".25"), F(".75"), F(".20"), ".8665"),
                                      (F(".1"), F(".9"), F(".45"), "1.2564")]:
            candidates = []
            for j in range(101):
                p = F(j, 100)
                spread = min(4, 4*p/(b-a))
                payment = 0
                for q in Q:
                    for high, read, mass in [(True, b, q), (False, a, 1-q)]:
                        invoice = (read-a)*spread
                        self.assertLessEqual(invoice, high*4*p)
                        payment += mass*invoice
                candidates.append((payment - F("2.767")*p - fixed, p))
            self.assertEqual(max(candidates), (F(expected), b-a))

    def test_awards(self):
        for q, expected in zip(Q, [F(".336"), F(".32")]):
            success = 0
            for high, read, mass in [(True, F(".9"), q), (False, F(".1"), 1-q)]:
                for bit, activate in product(range(2), repeat=2):
                    prob = mass*(read if bit else 1-read)*F(".8" if activate else ".2")
                    price = 6 if activate else 10
                    if (high or activate) and 14-price-(bit-F(".1"))*4 >= F("5.55"):
                        success += prob
            self.assertEqual(success, expected)
