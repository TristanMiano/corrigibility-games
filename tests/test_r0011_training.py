"""E12. Reoptimize early actions and the independent late production technology.

The optimizer chooses actual equipment improvements and work, including on the
branch that declines the first operation. No word from note 509 is imposed.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import unittest


def late_price(level, paired, budget):
    a = 10/3 + 2*level
    home = 2-paired/15
    lo, hi = a, min(10, a+budget/.045)

    def receipt(v):
        fee = .045*(v-a)
        # At this v, unconstrained optimal gross output is v.
        b = min(3, v, sqrt(max(0, 2*v*(budget-fee))))
        return home+b-b*b/(2*v)-fee
    # The feasible set is convex using the perspective b²/(2v).
    # Maximize its concave value function on the remaining rate coordinate.
    endpoints = [receipt(lo), receipt(hi)]
    for _ in range(56):
        left, right = (2*lo+hi)/3, (lo+2*hi)/3
        if receipt(left) < receipt(right):
            lo = left
        else:
            hi = right
    values = endpoints + [receipt((lo+hi)/2), home+2]
    if budget >= .75:
        values.append(home+3-.75)  # even a perfect full appointment
    return max(values)


def paths(opening, money, price=.12):
    # Pay for every trial before getting its output. Private trials can
    # substitute for each past input or the current scheduled stage.
    states = [(0, money, "")]
    for i, (debit, returned) in enumerate(
            ((.38, .365), (.61, .595), (.65, .635)), start=1):
        nxt = []
        for level, cash, word in states:
            for catchup in range(i-level+1):
                spend = price*catchup
                if cash+1e-11 < spend:
                    continue
                trained, left = level+catchup, cash-spend
                nxt.append((trained, left, word+"0"))
                if (opening or i > 1) and trained == i-1 and left+1e-11 >= debit:
                    nxt.append((i, left-debit+returned, word+"1"))
        states = nxt
    for level, cash, word in states:
        if cash+1e-11 < .25:
            continue
        grant = late_price(level, word.count("1"), max(0, cash-.25))
        yield grant-(money-cash), grant, word


def chosen(opening, money, price=.12):
    out = list(paths(opening, money, price))
    best = max(u for u, _, _ in out)
    # Prefer less joint preparation on indifference, as in the paper.
    return min((v for v in out if v[0] >= best-1e-10),
               key=lambda v: (v[2].count("1"), v[2]))


class Development(unittest.TestCase):
    def test_actual_two_histories_and_nearby_cheaper_substitute(self):
        for opening, private, word, grant, total in (
                (True, .12, "111", 4.32, 4.275),
                (False, .12, "000", 4.25, 4.25),
                (False, .10, "011", 4.3866666667, 4.2566666667)):
            u, y, w = chosen(opening, 1.05, private)
            self.assertEqual(w, word)
            self.assertAlmostEqual(y, grant, places=7)
            self.assertAlmostEqual(u, total, places=7)

    def test_selection_at_cash_boundaries(self):
        for cash in (.25, .500, .620, .67999, .680, .70, .775, .78,
                     .78499, .785, .80, .850, .85640, .85641, .87,
                     .88, .9819, .98201, 174/175-1e-6, 174/175,
                     174/175+1e-6, 1, 1.05):
            self.assertEqual(chosen(True, cash)[2], "000" if cash < .68 else "111")
            without = "011" if .785 <= cash < 174/175 else "000"
            self.assertEqual(chosen(False, cash)[2], without)
        for cash, expected_deal in ((.805, True), (.85639, True),
                                    (.85641, False), (.99, False), (1, True)):
            y = chosen(False, cash)[1]
            self.assertEqual(4.208 <= y <= 4.4-.0684, expected_deal)

    def test_conditional_and_reoptimized_balances(self):
        for level, paired, target, total in (
                (0, 0, 4.2, 137/140), (3, 3, 4.2, 19/28),
                (0, 0, 4.208, .982), (3, 3, 4.208, .682)):
            self.assertAlmostEqual(late_price(level, paired, total-.25), target)
            self.assertLess(late_price(level, paired, total-.250001), target)
        for y, rounded in ((4.2, .800337), (4.208, .803660)):
            lo, hi = .785, .82
            for _ in range(28):
                mid = (lo+hi)/2
                if chosen(False, mid)[1] < y:
                    lo = mid
                else:
                    hi = mid
            self.assertAlmostEqual(hi, rounded, places=6)

    def test_common_failure_and_repair(self):
        # Enumerate all two-point count distributions of the 3-trial game.
        p = F(".91")
        marg = 3*p
        reliabilities = []
        for s, t in product(range(4), repeat=2):
            if s < marg < t:
                w = (marg-s)/(t-s)
                reliabilities.append((1-w)*(s >= 2)+w*(t >= 2))
        self.assertEqual(min(reliabilities), F(".865"))
        self.assertEqual(max(reliabilities), 1)
        restored = F(".09")*F(".80")
        self.assertGreater(restored*F(".09"), F(".006"))
        self.assertLess(restored*F(".09"), F(".009"))
        self.assertEqual(p+restored, F(".982"))

    def test_competing_shop_closures(self):
        # Against all subsets, compare just the least blocking set for every
        # actually selected shop. Preferences include unequal prices or quality.
        for values in product((1, 3), repeat=3):
            for returns in product((-2, 0, 2), repeat=3):
                shops = sorted(range(3), key=lambda i: (-values[i], i))
                costs = [F(1, 4), F(1, 8), F(1, 2)]
                full = []
                for removed in product((False, True), repeat=3):
                    remaining = [i for i in shops if not removed[i]]
                    gross = returns[remaining[0]] if remaining else 1
                    full.append(gross-sum(c for c, rem in zip(costs, removed) if rem))
                prefix = [returns[j]-sum(costs[i] for i in shops[:k])
                          for k, j in enumerate(shops)]
                self.assertEqual(max(full), max(prefix+[1-sum(costs)]))

    def test_both_current_goals_finance_a_small_change(self):
        a, r, v, c, b = map(F, (".07", ".02", ".015", ".006", ".0006"))
        self.assertGreater(r, c)
        self.assertLess(r-F(".25")*a, c)
        t = r-c
        self.assertEqual(v-b-t, F(".0004"))
        self.assertEqual(v-r+c, F(".001"))
        self.assertLess(v-r-b, 0)  # a costless binding waiver beats protection


if __name__ == "__main__":
    unittest.main()
