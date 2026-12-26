"""E13 licensing and rights. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

from fractions import Fraction as F
from itertools import product
import unittest

Q = [F(".6"), F(".625")]
B = [F("1.02"), F("1.68")]
V = [q*b for q, b in zip(Q, B)]
H = [5+b-q*9 for q, b in zip(Q, B)]
STATES = [set(), {0}, {1}, {0, 1}]


def value(actual, report, rent, sparse):
    """Choose actual retail prices under 563's physical tariff menu."""
    fee = sum(5+B[i] for i in report) - rent
    payoff = -fee
    for i in range(2):
        b = B[i] if i in actual else 0
        w = 0 if i in report else 9
        active = 1 if i in report else sparse[i]
        payoff += active*max(0, 5+b-w, Q[i]*(9+b-w))
    return payoff


class LicenseMenus(unittest.TestCase):
    def test_interval_table(self):
        table = [
            ["0", "-.620", "-.625", "-.625"],
            ["0", "0", "-.013", "-.005"],
            [".430", ".430", ".430", ".430"],
            [".430", "1.050", "1.042", "1.050"],
        ]
        for cut in (H[0], V[0], F(0)):
            rents = [0, max(0, V[0]-cut), V[1]-cut, sum(V)-min(V[0], cut)]
            for index, actual in enumerate(STATES):
                payoffs = []
                for report, rent in zip(STATES, rents):
                    sparse = [1, 1] if report else [max(0, 1-cut/v) for v in V]
                    payoffs.append(value(actual, report, rent, sparse))
                self.assertEqual(max(payoffs), rents[index])
                self.assertEqual(payoffs[index], rents[index])
                if cut == H[0]:
                    self.assertEqual(payoffs, list(map(F, table[index])))

    def test_binary_price_difference(self):
        r = Q[1]*F("10.6") / V[1]
        critical = F(".2")/(1+r)
        self.assertEqual(critical, F(42, 1535))
        difference = (F(".19")-F(".01")*r)*(H[0]-V[0])
        self.assertEqual(difference, F(533, 525000))

    def test_weight_choice(self):
        ranges = ([F("1"), F("1.01"), F("1.02")], [F(5, 3), F("1.67"), F("1.68")])
        losses = []
        for b1, b2 in product(*ranges):
            self.assertGreater(min(7/b1, 7/b2), 4)
            self.assertLess(11/b1+11/b2, 24)
            losses.append(F(".04")*(F("4.2")+F("4.375")*Q[0]*b1/(Q[1]*b2)))
        self.assertEqual(min(losses), F(".268"))


class UserRights(unittest.TestCase):
    def test_design_ranking(self):
        for a, d, winning in [(".4", ".05", "common"), (".05", ".4", "separate"),
                              (".5", ".5", "dispatch")]:
            a, d = F(a), F(d)
            values = {
                "common": F(".9675")+F(".8")*(a+d),
                "separate": F(".9675")+F(".64")*a+F(".96")*d,
                "dispatch": F(".8125")+a+d,
                "unprotected": F(".8195")+F(".64")*a+F(".96")*d,
            }
            self.assertEqual(max(values, key=values.get), winning)

    def test_prices_against_cap(self):
        cap = F("2.40")
        joint = F("1.0875")-F(".12")+F(".96")*F(".6")
        full_bill = 2+F(".96")*F(".6")
        fixed = joint-(full_bill-cap)
        one_bill = F(".8")*F(".6")
        one = F(".50")+one_bill
        slope = (joint-one)/(full_bill-one_bill)
        self.assertEqual(slope, F(1127, 4192))
        self.assertGreater(F(".734375")-F("2.5")*slope, 0)
        lottery = one+slope*(cap-one_bill)
        self.assertLess(lottery-F(".148"), fixed)
        self.assertEqual((cap-one_bill)/(full_bill-one_bill), F(120, 131))
        for expense, purchased in [(".02", False), (".15", True)]:
            chooses_fixed = fixed > lottery-F(expense)
            site_gain = (full_bill-cap if chooses_fixed else 0) - F(".02")
            self.assertEqual(site_gain > 0, purchased)
        self.assertLess(8-full_bill, F("5.55"))
        self.assertGreater(8-cap-F(".02"), F("5.55"))
