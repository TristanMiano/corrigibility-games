"""E12. Price compatibility risk, payments on actual fit, and finite approvals."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil
import unittest


class Frontier(unittest.TestCase):
    def test_actual_choice_to_try_repair_inspect_or_buy_ordinary(self):
        for early, level, home in ((False, 0, F(2)), (True, 1, F(29, 15))):
            def net(mode, diagnostic=F(0), funds=F(".55")):
                # Charge earlier work only if a joint operation takes place.
                first = F(".015") if early else F(0)
                if mode in ("compatible", "repair"):
                    goal = F(".01") if early else F(".04")
                else:
                    goal = F(0)
                ordinary = (F(".06") if mode == "repair" or not early else F(".03")
                            ) if mode != "compatible" else 0
                expense = first+goal+ordinary+diagnostic
                k = funds-expense-F(".25")
                material = F(".35")
                # Invert the purchased middle part of the physical cost curve.
                total = k+material
                a = F(10, 3)+2*level
                assert F(".045")*a <= total <= F(".75")-F(".09")*level
                gross = (total+F(".045")*a)/F(".30")
                grant = home+gross-total+material
                if mode == "compatible":
                    grant -= F(1, 30)  # credible disposal of the extended bid
                return grant-expense
            good, fail, plain = (net(s) for s in ("compatible", "repair", "ordinary"))
            self.assertEqual(good-fail, F(1, 6))
            self.assertEqual(good-plain, F(1, 30))
            for rho in (F(".01"), F(".10"), F(".20"), F(".25"), F(".75")):
                try_first = (1-rho)*good+rho*fail
                self.assertEqual(try_first > plain, rho < F(1, 5))
                for inspection in (F(".0005"), F(".003"), F(".006"), F(".009")):
                    tested = ((1-rho)*net("compatible", inspection)
                              +rho*net("ordinary", inspection))
                    self.assertEqual(tested > max(try_first, plain),
                                     inspection < min(F(".04")*rho, F(".01")*(1-rho)))
            if early:
                self.assertEqual(net("repair", funds=F(13, 28)+F(".025"))
                                 +F(".025"), F("4.20"))
            else:
                self.assertEqual(net("repair", funds=F(".55")+F(1, 14)), F("4.20"))
                self.assertEqual(net("ordinary", funds=F(".55")+F(1, 70)), F("4.20"))

    def test_five_percent_constraint_and_actual_adoption(self):
        # Policies are attempted change, direct ordinary, and perfect test.
        # Use the per-state physical receipts already checked above.
        rho = F(".10")
        for stock, best_adoption, best_gain in (
                (F(".55")+F(1, 70), F(".45"), F(1, 120)),
                (F(".55")+F(1, 70)+F(".06")/7, F(".90"), F(1, 75))):
            plain = F(25, 6)+F(7, 3)*(stock-F(".55"))
            states = [(plain+F(1, 30), plain-F(2, 15)),
                      (plain, plain), (plain+F(1, 30)-F(".020"), plain-F(".020"))]
            risk = [(1-rho)*(g < F("4.20"))+rho*(b < F("4.20")) for g, b in states]
            gains = [(1-rho)*g+rho*b-plain for g, b in states]
            choices = []
            # The optimum on the continuous simplex is either pure or a mix
            # of two policies with exactly the allowed shortfall probability.
            for i, j in product(range(3), repeat=2):
                mixes = [F(0), F(1)]
                if risk[i] != risk[j]:
                    mixes.append((F(".05")-risk[j])/(risk[i]-risk[j]))
                for w in mixes:
                    if 0 <= w <= 1 and w*risk[i]+(1-w)*risk[j] <= F(".05"):
                        chosen = (w*(i != 1)+(1-w)*(j != 1))*(1-rho)
                        choices.append((w*gains[i]+(1-w)*gains[j], chosen))
            self.assertEqual(max(choices), (best_gain, best_adoption))

    def test_both_ends_of_the_joint_target(self):
        for r, cost, raw_low, raw_high in (
                (".96", ".080", "4.208", "4.3316"),
                (".992", ".096", "4.2416", "4.3460")):
            r, cost, lo, hi = map(F, (r, cost, raw_low, raw_high))
            p, m = (1+r*F(".95"))/2, r/2
            for y in (lo-F(".0001"), lo, (lo+hi)/2, hi, hi+F(".0001")):
                directed = y+2-2*p-F(".20")*m
                mixed_profit = F("13.50")-directed-cost-F(".20")*m
                peer_profit = F("13.50")-F("4.4")-2+F("1.9004")
                actual = mixed_profit >= max(8, peer_profit) and directed >= F("4.20")
                self.assertEqual(actual, lo <= y <= hi)
            self.assertEqual(hi-lo, F("4.4996")-F("4.20")-cost-F(".2")*m)

    def test_redundant_approvals_on_a_real_tick(self):
        # Independent exhaustive defense by offering the margin plus one tick
        # to every necessary holdout. Compare with note 492 equation (4).
        for number in range(1, 5):
            for threshold in range(1, number+1):
                holdouts = number-threshold+1
                for budget in range(5):
                    best = None
                    for offers in combinations_with_ties(number, budget+1):
                        breaks = any(sum(offers[i]+1 for i in group) <= budget
                                     for group in combinations(range(number), holdouts))
                        if not breaks:
                            spent = sum(offers)
                            best = spent if best is None else min(spent, best)
                    need = max(0, budget-holdouts+1)
                    self.assertEqual(best, need+(number-holdouts)*ceil(need/holdouts))


def combinations_with_ties(n, cap):
    for row in product(range(cap+1), repeat=n):
        if all(a <= b for a, b in zip(row, row[1:])):
            yield row


if __name__ == "__main__":
    unittest.main()
