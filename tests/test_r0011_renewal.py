"""E12. Independent dynamic-policy checks of notes 524–527.

The state calculation includes intermediate rates, and can mix human work,
peer work and the ready outlet. The cash test searches over upgrade rate and
feasible gross output directly.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import sqrt
import unittest


def values(base, home, sigma, windows, threshold=None):
    """Sum of private returns, or improvement over every job going to H."""
    lam = F(".045")
    rates = tuple(base+(10-base)*i/8 for i in range(9))

    @lru_cache(None)
    def search(v, m):
        if m == 0:
            return F(0)
        def future(u):
            return sigma*search(u, m-1)+(1-sigma)*search(base, m-1)
        if threshold is None:
            choices = [(home+2)+future(v)]
        else:
            choices = [future(v), home+2-threshold+future(v)]
        for after in rates:
            if after < v:
                continue
            cost = lam*(after-v)
            income = home+3-F(9, 2)/after-cost
            choices.append(income-(threshold or 0)+future(after))
            # Also allow an improvement while not using this independent job.
            if threshold is not None:
                choices.append(future(after)-cost)
            choices.append(home+2-(threshold or 0)+future(after)-cost)
        return max(choices)

    return [search(base, m) for m in range(windows+1)]


def max_at_cash(base, home, mu, cash):
    # The objective at fixed rate is concave in gross output. Search over the
    # remaining bounded rate; check both endpoints including a zero upgrade.
    lam = .045
    def payoff(v):
        x = lam*(v-base)
        b = min(3., sqrt(max(0., 2*v*(cash-x))))
        return home + b-b*b/(2*v) - (1-mu)*x
    low, high = base, min(10., base+cash/lam)
    ends = [payoff(low), payoff(high)]
    for _ in range(65):
        x, y = (2*low+high)/3, (low+2*high)/3
        if payoff(x) <= payoff(y):
            low = x
        else:
            high = y
    return max(ends+[payoff((low+high)/2), home+2])


class Renewal(unittest.TestCase):
    def test_episode_values_and_actual_offers(self):
        for base, h, expected in (
                (F(10, 3), F(2), (0, F("4.25"), F("8.53"), F("12.81"))),
                (F(28, 3), F("1.8"), (0, F("4.32"), F("8.643"), F("12.966")))):
            self.assertEqual(tuple(values(base, h, F(".10"), 3)), expected)
            full_reuse = values(base, h, F(1), 3)
            self.assertEqual(full_reuse[3]-full_reuse[2], h+F("2.55"))
        self.assertEqual(F("12.966")-F(".045")-F("12.810"), F(".111"))

    def test_cost_of_a_peer_substitute(self):
        for a, h, expected in (
                (F(10, 3), F(2), (0, 0, F(".00624"), F(".01464"))),
                (F(28, 3), F("1.8"), (0, F(".0484"), F(".0998"), F(".1512")))):
            self.assertEqual(tuple(values(a, h, F(".1"), 3, F("4.2716"))), expected)
            self.assertEqual(values(a, h, F(".1"), 3, F("4.3316")), [0]*4)
        for z in (F(".01"), F(".0104"), F(".02"), F(".04")):
            gain = values(F(28, 3), F("1.8"), F(".1"), 3, F("4.2716")+z)[-1]
            self.assertEqual(gain, F(".1512")-3*z)
            self.assertEqual(gain < F(".12"), z > F(".0104"))

    def test_installing_the_human_retry_under_competition(self):
        gain_per = F(".95")*F(".04")*F(".80")-F(".016")
        fixed = F(".010")
        exclusive = F(".1512")-F(".12")
        possible = [(gain_per*n-fixed if n else 0, n) for n in range(4)]
        self.assertEqual(max(possible), (F(".0332"), 3))
        self.assertEqual(max(possible)[0]-exclusive, F(".002"))
        self.assertLess(F(".98")*F(".02")*F(".80"), F(".016"))
        failure = F(".04")*(1-F(".80"))
        self.assertEqual(1-3*failure, F(".976"))
        self.assertLess(1-2*failure-F(".04"), F(".95"))
        for y in map(F, ("4.25", "4.28", "4.32", "4.323")):
            directed = y+1-F("1.05")*(1-failure)
            self.assertGreaterEqual(directed, F("4.20"))

    def test_minimum_cash_for_three_late_receipts(self):
        for a, h, mu, rounded in (
                (10/3, 2, .10, .983749), (28/3, 1.8, .10, .695710),
                (10/3, 2, 0, .9964), (28/3, 1.8, 0, .6964)):
            lo, hi = 0., 1.
            for _ in range(46):
                cash = (lo+hi)/2
                if max_at_cash(a, h, mu, cash) < 4.2416:
                    lo = cash
                else:
                    hi = cash
            self.assertAlmostEqual(.25+hi, rounded, places=6)


if __name__ == "__main__":
    unittest.main()
