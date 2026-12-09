"""Independent closing-price and probability checks for E11, notes 367–389 and 433–434.

Run python -m unittest discover -s tests -p test_r0010_credit.py from the root.
The continuum of mixed pilot choices is bounded in experiments/r0010_credit.py.
Here we optimize separately over the extremal funded branches from those proofs.
"""

from fractions import Fraction as F
from itertools import combinations, product
import unittest

from experiments import r0010_formation as formation
from experiments.r0010_credit import check_credit


RESERVE = F(21, 25)
WIN = F(1, 100)
CRITICAL = F(3528, 7002)
FULL = F("13.2")
MIXED = ((F(2), F(4)), (F(12), F("8.3")))


def whole_branches(premium):
    """Each point records retained utility excluding site reservation, then total."""
    safe = (RESERVE, F(9))
    unsafe = (-(1 - WIN) * premium, 9 - premium)
    assert WIN * premium < RESERVE
    return safe, unsafe, (F(12), FULL)


def best_total(branches, budget):
    """Solve the lottery with one expected funding constraint by vertex enumeration."""
    values = [v for m, v in branches if m <= budget]
    for (left, lv), (right, rv) in combinations(sorted(branches), 2):
        if left < budget < right:
            weight = (budget - left) / (right - left)
            values.append(lv + weight * (rv - lv))
    return max(values)


def ranges(stock, premium):
    slope = min(F("4.2") / (12 - RESERVE),
                (F("4.2") + premium) / (12 + (1 - WIN) * premium))
    lower = ((F(".86") - slope) * stock + 12 * slope - F("6.92")) / (F(".14") + slope)
    upper = (F("4.2") - slope * (12 - stock)) / (1 - slope)
    return min(F("3.4"), max(F(0), lower)), min(F("4.2"), upper)


def appointment(stock, premium, option=None):
    def late_offer(human):
        return best_total(MIXED, stock + human) - human

    late_human = F("8.3") if option is None else option
    late_peer = late_offer(late_human)
    assert late_peer >= 0 and late_offer(0) > 0
    b_quote = (late_offer(0) + late_peer) / 2
    h_quote = late_human / 2
    total = best_total(whole_branches(premium), stock + h_quote)
    offers = [
        (9 - b_quote, b_quote, F(0), "closed"),
        (total - b_quote - h_quote, b_quote, h_quote, "all"),
        (late_offer(h_quote), F(0), h_quote, "mixed"),
        (F(0), b_quote, h_quote, "pass"),
    ]
    return max(offers)


class FormationChecks(unittest.TestCase):
    def test_integer_filings(self):
        self.assertEqual(formation.check_bounds(), 2024)

    def test_changed_prices(self):
        self.assertEqual(formation.check_peer_goals(), 144)
        prices = formation.interruption_prices()
        self.assertEqual(set(prices), {F(3 * j, 100) for j in range(29, 36)})
        self.assertEqual(max(prices.values()), F(2003, 3000))

    def test_credit_certificate(self):
        self.assertEqual(check_credit(), (26, 27, 27, 2))


class HumanOutcomes(unittest.TestCase):
    def test_funded_ranges(self):
        tick = F(1, 10000)
        stocks = [F(s) for s in ("1", "2", "3.7", "5", "6", "7", "7.8", "8.6", "9", "12")]
        premiums = (F(0), F(".25"), CRITICAL - tick, CRITICAL, CRITICAL + tick, F(1))
        for stock, premium in product(stocks, premiums):
            low, high = ranges(stock, premium)
            self.assertLessEqual(low, high)
            for y in (low - tick, low, (low + high) / 2, high, high + tick):
                budget = stock + y
                peer_sum = best_total(whole_branches(premium), budget) - y
                # The mixed upper bound suffices for budgets below two.
                mixed = best_total(MIXED, max(F(2), budget)) - y
                feasible = y >= 0 and peer_sum >= 9 and peer_sum >= 2 * mixed
                self.assertEqual(feasible, low <= y <= high, (stock, premium, y))
                if y == high:
                    self.assertEqual(peer_sum, 9)
                if low <= y <= high and budget < 12:
                    for floor, total in whole_branches(premium)[:2]:
                        weight = (budget - floor) / (12 - floor)
                        self.assertTrue(0 <= weight < 1)
                        actual = total + weight * (FULL - total)
                        if (floor == RESERVE and premium < CRITICAL) or (
                                floor != RESERVE and premium > CRITICAL):
                            self.assertLess(actual, peer_sum + y)
                        else:
                            self.assertEqual(actual, peer_sum + y)

    def test_human_control_and_risk(self):
        self.assertEqual(ranges(F(7), F(0)), (F(85, 49), F(49, 13)))
        self.assertEqual(ranges(F(1), F(1)), (0, F(14, 145)))
        for stock, minimum, maximum in ((1, F(34, 39), F(11, 12)),
                                        (7, F(4, 39), F(40, 147))):
            low, high = ranges(F(stock), F(0))
            self.assertEqual(1 - (stock + low) / 12, maximum)
            self.assertEqual(1 - (stock + high) / 12, minimum)
        unsafe_value = FULL - F("4.2") / (12 - RESERVE) * (12 + (1 - WIN) * CRITICAL)
        self.assertEqual(unsafe_value, 9 - CRITICAL)

    def test_priority_and_purchased_right(self):
        self.assertEqual(appointment(F("7.71"), F(0))[-1], "all")
        self.assertEqual(appointment(F("7.71"), F(1))[-1], "closed")
        for premium, target, rival, surplus in (
            (F(0), F("7.5"), F("3.4707"), F(".0055")),
            (F(1), F("7.4"), F("3.5207"), F(1, 310)),
        ):
            self.assertEqual(appointment(F(7), premium), (F("5.925"), F("3.075"), 0, "closed"))
            bids = {F(j, 10): appointment(F("6.98"), premium, F(j, 10))
                    for j in range(84)}
            winners = [c for c, row in bids.items()
                       if row[2] == max(outcome[2] for outcome in bids.values())]
            self.assertEqual(winners, [target])
            a, b, h, kind = bids[target]
            self.assertEqual((b, h, kind), (rival, target / 2, "all"))
            self.assertEqual(a + b - 9, surplus)
            rival_gain = best_total(MIXED, F("6.98") + h) - h - b
            self.assertEqual(rival_gain, F(".5332") if premium == 0 else F(".5117"))


class EarlyDelivery(unittest.TestCase):
    def test_welfare_and_mixed_plans(self):
        critical = F("4.956")/F("5.319")
        prices = (F(".01"), F(".7"), critical-F(".0001"), critical,
                  critical+F(".0001"), F("1.8"))
        mixed = ((F(2), F(4)), (F(12), F(10)))
        for b, premium in product(map(F, ("1", "1.8", "2", "4", "5.5", "6.1")), prices):
            safe, unsafe, _ = whole_branches(premium)
            programs = safe, unsafe, (F(12), F("14.9"))
            slope = min(F("5.9")/(12-RESERVE),
                        (F("5.9")+premium)/(12+(1-WIN)*premium))
            low = max(0, ((F("1.2")-slope)*b+12*slope-F("9.3"))/(slope-F(".2")))
            high = (F("5.9")-slope*(12-b))/(1-slope)
            self.assertLessEqual(low, high)
            for y in (low-F(".0001"), low, (low+high)/2, high, high+F(".0001")):
                budget = b+y
                available = best_total(programs, budget)
                pair = best_total(mixed, max(2, budget))-y
                stable = y >= 0 and available-y >= max(9, 2*pair)
                self.assertEqual(stable, low <= y <= high)
                if not stable or budget >= 12:
                    continue
                for closed in (safe, unsafe):
                    pi = (budget-closed[0])/(12-closed[0])
                    value = (1-pi)*closed[1]+pi*F("14.9")
                    selected = premium >= critical if closed == safe else premium <= critical
                    self.assertEqual(value == available, selected)
        self.assertLess(CRITICAL, F(".70"))
        self.assertGreater(critical, F(".70"))

    def test_incentive_to_deliver_before_site_dispatch(self):
        # With four at risk and no amendment, delivery is optimal even
        # without an appointment. With an amendment, recompute the lost award.
        premium, early, late = F(".7"), F("4.5"), F("4.65")
        m = premium*WIN
        chance = F(2000, 3993)
        self.assertEqual(chance*(4-m), 2)
        for title in (F(j, 100) for j in range(401)):
            priority = min(chance, title/4) if title > 2 else 0
            loss = title-priority*(4-m)
            self.assertTrue(0 <= loss <= 2)
        q = F(19, 24)
        for z in (F(j, 100) for j in range(101)):
            cost = 2*z+z*z
            self.assertLessEqual(5-cost-4*(1-z), 2)
            net = (q+(1-q)*z)**5*(5-cost-2*(1-z))-F(z > 0, 2)
            self.assertLessEqual(net, F("1.5"))
            if z < 1:
                self.assertLess(net, F("1.5"))
        # No local slope can support an order beating 7.8 at four trials.
        z = F(15, 16)
        self.assertLess(4*(1-q)*(3-z*z)-(q+(1-q)*z)*2*z, 0)
        self.assertEqual(2*early+F("4.7"), F("13.7"))
        self.assertEqual(2*late+F("5.2")+F(".4"), F("14.9"))
        self.assertTrue(early < late and F("7.4")+F("5.2")-12 < RESERVE)


if __name__ == "__main__":
    unittest.main()
