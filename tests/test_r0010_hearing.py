"""E11, notes 448–451.

Run python -m unittest discover -s tests -p test_r0010_hearing.py.
The continuous bounds are analytical. These checks reconstruct the title,
choice of private cutoff, cash constraints and lottery from individual draws.
"""

from fractions import Fraction as F
from itertools import product
import unittest

Q = F(19, 24)
R = F(".84")
MINIMUM = F(".007")


def cost(z):
    return 2*z + z*z


def positive(z):
    return Q + (1-Q)*z


def gross(z, loss):
    return 5 - cost(z) - loss*(1-z)


def slope(n, z, loss):
    return n*(1-Q)*gross(z, loss) - positive(z)*(2+2*z-loss)


def partial(n, loss):
    left, right = max(0, loss/2-1), F(1)
    for _ in range(42):
        z = (left+right)/2
        if slope(n, z, loss) >= 0:
            left = z
        else:
            right = z
    return left, right


def normal_assignment(priority, retained):
    """Provider holds four. Price the last vote and all three outcomes."""
    least = min(R-retained, MINIMUM)
    problem = R > retained and least > 0
    if not problem:
        return F(0), F(0), F(0)
    preserved = (1-priority)*(4-least)
    z = max(F(0), 1-preserved/2)
    physical = F("5.9") + 12*z - cost(z)
    h = F(0)
    for probability, amount in [
        (z, retained+12),
        ((1-z)*priority, retained+4),
        ((1-z)*(1-priority), retained+least),
    ]:
        h += probability * (amount - F("7.8") - F(".7")*(amount<R))
    return z, physical, h


class Hearing(unittest.TestCase):
    def test_negative_marginal_stake_and_cap(self):
        largest, chance, remedy = F("2.001"), F(2000, 3993), F(".0001")
        loss = largest - chance*(4-remedy)
        self.assertLess(loss, 0)
        service = 1 + loss/2
        # If H forces an early decision on the disputed stock there is
        # no hearing. At a service weight of 1/3 every task is then done.
        self.assertLess(12*service + (1-service)*4, 12)
        for stake, m in product(map(F, ("1.997", "2", "2.001", "2.005", "4")),
                                (remedy, MINIMUM)):
            capped = min(chance, stake/4)
            self.assertTrue(0 <= stake - capped*(4-m) <= 2)
            self.assertLess(chance-capped, F(".00176"))

    def test_extra_trial_or_incomplete_appointment(self):
        for n in range(4, 10):
            boundary = 4-2*n*(1-Q)
            self.assertEqual(slope(n, 1, boundary), 0)
            for offset in (F(".01"), F(".05")):
                loss = boundary - offset
                old = max(F(0), loss/2-1)
                free = positive(old)**n * gross(old, loss)
                lower, upper = partial(n, loss)
                self.assertTrue(slope(n, lower, loss) >= 0 > slope(n, upper, loss))
                self.assertGreater(positive(lower)**n * gross(upper, loss)-F(".5"), free)
                full = F("8.3")-F(n+1, 10)
                for z in (lower, upper):
                    gain = positive(z)**n * (12*z - cost(z)) - F(7+n, 10)
                    self.assertEqual(gain > full, offset == F(".01"))
                # The best response must pay for the investment relative
                # to the old *positive* service level when the stake is high.
                self.assertGreaterEqual(slope(n+1, 1, loss), 0)
                self.assertLess(positive(old)**(n+1)*gross(old, loss), F("1.5"))

    def test_three_tests_slope_and_participation(self):
        for n, bound in [(1, F(1, 2)), (2, F(1, 2)), (3, F(2, 3))]:
            loss = 4-2*bound
            left = 1-F(5-n, 80)
            self.assertLess(slope(n, left, loss), 0)
            for j in range(81):
                r = bound*j/80
                d = 4-2*r
                self.assertGreater((2+r*r)*positive(1-r)**n, gross(max(1-r, left), d)-F(".5"))

    def test_two_reversals_and_strict_crisis_boundary(self):
        for p, most_physical, fixed_offer in [
            (".930", "appointment", "appointment"),
            (".940", "ordinary", "appointment"),
            (".985", "ordinary", "appointment"),
            (".986", "ordinary", "ordinary"),
            ("1", "ordinary", "ordinary"),
        ]:
            choice = lambda v: "ordinary" if v else "appointment"
            _, total, _ = normal_assignment(F(p), F(".833"))
            _, _, actual = normal_assignment(F(p), R-F(".000001"))
            self.assertEqual(choice(total > F("13.8")), most_physical)
            self.assertEqual(choice(actual > F("4.8")), fixed_offer)
            self.assertEqual(normal_assignment(F(p), R)[0], 0)

    def test_advance_budget_and_two_pure_services(self):
        costs = F("6.1") + F(".5") + F(".5")*2 + 5
        transferable = 80-costs
        high = transferable-F("1.2")-5+12+4
        exposure = 14-40, 2-40
        self.assertEqual((high, high+sum(exposure)), (F("77.2"), F("13.2")))
        for p, price in [(".94", ".11982"), (".95", ".28426"), (".98", ".77724")]:
            z, total, low = normal_assignment(F(p), F(".833"))
            for charge in (F(0), F(price)-F(".00001"), F(price)+F(".00001")):
                residual = total-low-charge
                exceptional = (residual-9)/(residual-sum(exposure))
                ordinary = 1-exceptional
                peer_pay = [(F("4.5")-exceptional*x)/ordinary for x in exposure]
                self.assertEqual(sum(peer_pay), residual)
                self.assertTrue(all(F("4.5") < x < F("5.1") for x in peer_pay))
                earned = ordinary*low + exceptional*(high-charge)
                self.assertEqual(earned+9+charge, ordinary*total + exceptional*F("13.2"))
                self.assertEqual(earned > F("4.8"), charge < F(price))
                self.assertGreater(earned, total-9-charge-F(".4"))
                if p == ".95" and not charge:
                    self.assertAlmostEqual(float(earned), 5.08085, places=5)
                    self.assertAlmostEqual(float(exceptional), .01187, places=5)
                    self.assertAlmostEqual(float(ordinary*z+exceptional), .90136, places=5)
                    self.assertAlmostEqual(float(ordinary*(1-z)*(1-F(p))), .00493, places=5)

    def test_pooled_shortfall_bound(self):
        for n in range(1, 10):
            self.assertGreaterEqual(F(15, 31)*(4-F(5*n, 12)), F(10-n, 10))
        for n in (1, 2):
            self.assertGreater(5*(4-F("1.6")*n)/F("11.6"), F(3-n, 10))
        self.assertLess(4*F(15, 31), 3)


if __name__ == "__main__":
    unittest.main()
