"""E13 release and docking. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

from fractions import Fraction as F
import unittest

q = F(".6")
A = F(".98")


def retained(u, a):
    """Processor's residual after paying the owner's optimal continuation in 574."""
    effort = min(A, u/(2*a))
    return (1-effort)*u + a*effort**2


class LastMeeting(unittest.TestCase):
    def test_line_barrier_and_lock(self):
        for a, optimum, expected in [(".15", ".6", ".1188"), (".4", ".225", ".15255")]:
            costs = {}
            for i in range(981):
                alpha = F(i, 1000)
                h = max(0, 3*(1-alpha)-F(".12"))
                costs[alpha] = F(a)*alpha**2+F(".06")*h
            self.assertEqual(min(costs, key=costs.get), F(optimum))
            self.assertEqual(min(costs.values()), F(expected))
            self.assertEqual(min(costs.values()) < F(".13"), a == ".15")
        self.assertEqual(2-3+q*6, F("2.6"))

    def test_rejection_only(self):
        low, high = F(".06") / A**2, F("4.25")
        for a in [low, high, low-F(".0001"), high+F(".0001"), F(".15"), F(3)]:
            gain = retained(3, a)-q*retained(7, a)
            self.assertEqual(gain >= 0, low <= a <= high)
            self.assertEqual(gain == 0, a in (low, high))

    def test_weights_and_prices(self):
        for a, minimum, protection in [
            (".01", "2.52", "0"), (".15", "0", "0"), ("4.30", ".03", "0"),
            ("6", ".72", ".023904"), ("20", "2.26", ".1143993"),
            ("50", "2.71", ".14831877")
        ]:
            a = F(a)
            weights = [F(i, 100) for i in range(361)]
            differences = [retained(3+l, a)-q*retained(7+l, a) for l in weights]
            self.assertTrue(all(x < y for x, y in zip(differences, differences[1:])))
            best = next(l for l, d in zip(weights, differences) if d >= 0)
            self.assertEqual(best, F(minimum))
            saving = retained(3+best, a)-retained(3, a)
            self.assertEqual(F(".06")*max(0, saving-F(".12")), F(protection))

    def test_low_prices_and_resets(self):
        # Compute the actual post-visit best price even at low authorized prices.
        for a in map(F, [".01", "4.30", "6", "20", "50"]):
            for goal in map(F, [".72", "2.26", "3.60"]):
                saving = retained(3+goal, a)-retained(3, a)
                for cost in {F(".12"), saving, max(F(".12"), saving-F(".01"))}:
                    prices = {}
                    for i in range(201):
                        p = F(i, 20)
                        whole = max(0, p-3+goal)
                        lowest = max(0, p-3)
                        keep = retained(whole, a)
                        reset = retained(lowest, a)
                        margin = reset if keep-reset > cost else keep
                        prices[p] = margin if p <= 6 else q*margin
                    self.assertEqual(max(prices, key=prices.get) == 6,
                                     saving <= cost and
                                     retained(3+goal, a) >= q*retained(7+goal, a))
class OrderAndDocking(unittest.TestCase):
    def test_signed_deposits(self):
        for v, d, r, rent in [(".1", F(10, 3), F(0), 0),
                              (".2", F("3.6"), F(".15"), 0),
                              (".28", F("3.6"), F(17, 30), F(1, 6))]:
            v = F(v)
            x, y = d, v*d-(1-v)*r
            w = -1-y
            self.assertGreaterEqual(w, F("-1.6"))
            self.assertEqual(w-2, -x)
            self.assertEqual(5-w, q*(9-w)+(1-q)*y)
            fee = min(5-w, 7-r)
            self.assertEqual(5-w-fee, rent)
            self.assertGreaterEqual(fee+w-2, F("2.7"))
            if v >= F(".2"):
                self.assertLess((1-v)*min(4, F(".6")/v), 3)

    def test_tariffs_under_a_shortage(self):
        b = F("1.02")
        for i in range(81):
            t = F(i, 100)
            budget = 6-t
            for w, bonus, rent in [(-1, 0, t), (t-1, b, 0),
                                   (min(t-1, F("-.7")), b, max(0, t-F(".30")))]:
                self.assertGreaterEqual(5-w+bonus, q*(9-w+bonus))
                self.assertEqual(5-w-budget, rent)
                self.assertGreater(budget+w-2+3, F("4.5"))
                self.assertEqual(q*(9-w)-(5-w) <= F(".12"), w <= F("-.7"))

    def test_split_gate(self):
        l, b = F("3.6"), F("1.02")
        self.assertGreater(3+l, q*(7+l))
        self.assertLess(3+l, q*(7+l+b))
        self.assertEqual(F(".06")*(F(".4")-F(".12")), F(".0168"))

    def test_piece_and_adapter(self):
        for work, reach, reopen, winning in [
            (48, "1.2", ".12", (1, 0)), (48, "1.2", ".08", (0, 1)),
            (48, ".95", ".08", None), (48, ".95", ".12", (1, 0)),
            (50, "1.2", ".12", None)
        ]:
            premium = F(".9")*(16+work//2)-35
            choices = {}
            for piece in (0, 1):
                for adapter in (0, 1):
                    convert = piece and F(".73")-F(reopen) > F(".64")
                    if piece and not convert:
                        gain, rent = F(".64"), F(".24")
                    else:
                        gain, rent = F(".73")-convert*F(reopen), 0
                    transfer = max(0, premium-rent)
                    if transfer <= (F(reach) if adapter else F(".80")):
                        choices[piece, adapter] = gain-transfer-F(".03")*piece-F(".04")*adapter
            self.assertEqual(max(choices, key=choices.get, default=None), winning)
