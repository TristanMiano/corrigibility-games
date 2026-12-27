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



class CrewIncome(unittest.TestCase):
    def test_conversion_purchase(self):
        choices = []
        for cost, reach in [(".01", "1.2"), (".05", "1.2"), (".05", ".95")]:
            options = {}
            for veto in [False, True]:
                price = F(".14") if veto else 0
                conversion = F(cost) if veto else 0
                reopen = F(".92")-conversion-price > F(".74")
                owner = F(".92")-conversion-price if reopen else F(".74")
                crew = price if reopen else F(".14")
                needed = 1-crew
                if needed > F(reach):
                    continue
                adapter = needed > F(".86")
                options[veto, reopen, adapter] = owner-needed-F(".04")*adapter-F(".02")*veto
            choices.append(max(options, key=options.get))
        self.assertEqual(choices, [(True, True, False),
                                   (False, True, True), (True, False, False)])

    def test_usage_under_insurance(self):
        # Enumerate possible total charges, with nonnegative fee and royalty.
        # Within price ties compare pre-gift income as in 580.
        k = F(".14")
        for b in (F(0), F("1.02")):
            by_coverage = {}
            for i in range(1603):
                total = F(i, 100)
                w = min(total, F("10.02"))
                fee = total-w
                if fee > 6:
                    continue
                cash = [5-w-fee, 9-w-fee, -fee]
                paid = [m+max(0, k-m) for m in cash]
                low = (paid[0]+b, cash[0], 1)
                high = (q*(paid[1]+b)+(1-q)*paid[2],
                        q*cash[1]-(1-q)*fee, q)
                ret = max(low, high, (paid[2], cash[2], 0))
                if ret[2] == 0:
                    continue
                gross = 3 if ret[2] == 1 else q*7
                value = gross-(ret[0]-k-b*ret[2])
                by_coverage[ret[2]] = max(by_coverage.get(ret[2], 0), value)
            if b:
                self.assertEqual(by_coverage, {1: 3, q: F("3.792")})
                self.assertEqual((by_coverage[q]-3)/(1-q), F("1.98"))
            else:
                self.assertEqual(by_coverage, {q: F("4.2")})

    def test_public_reviews(self):
        alpha = F("1.25")
        k = F(".14")
        for cost, lost in [(".04", ".205"), (".20", ".405"), (".612", ".308")]:
            monetary = F(cost) < q*F("1.02")
            owner = q*7 if monetary else q*F("8.02")
            income = -F(cost) if monetary else -q*F("1.02")
            old_value = owner+alpha*income-F(".12")
            self.assertEqual(q*7+(alpha-1)*k-old_value, F(lost))

    def test_initial_income_choice(self):
        paid = F(".12")
        qnet = F("1.2")-F(".16")
        for e in map(F, [".01", ".02", ".035"]):
            pre = qnet-paid-1
            later = qnet-paid-F(".01")
            ordinary = F(".94")-1-min(e, F(".04"))
            self.assertGreater(later, F(".84"))
            self.assertLess(later, F(".94"))
            self.assertEqual(pre >= ordinary, e >= F(".02"))
            self.assertEqual(pre <= ordinary, e <= F(".02"))
        for work, feasible in [(49, True), (50, False)]:
            premium = F(".9")*(16+F(work, 2))-35
            self.assertGreater(premium, F("1.20") + F(".14") + F(".01"))
            self.assertEqual(premium <= F("1.20") + F(".14") + F(".30"), feasible)

class ReliefAndDiversion(unittest.TestCase):
    def test_reserve_implementations(self):
        for i in range(14, 601):
            limit = F(i, 100)
            h = min(limit, 4)
            s = min(6, 5+h)
            self.assertEqual(h <= limit < s and F("1.5")*(4-h) < s-limit,
                             F(2, 3) < limit < 6)
            self.assertEqual(h <= limit < s and F("1.5")*(4-h) < s,
                             F(".4") < limit < 6)

    def test_refill_best_prices(self):
        k = F(".14")
        for cost, h, s, b, bill in [(".02", "4", "2", 0, ".14"),
                                    (".042", "1", "4.50", "1.02", ".16"),
                                    (".05", "1", "5.60", 0, ".12")]:
            cost, h, s, b = map(F, [cost, h, s, b])
            f, w = s-k, 5+h-s
            threshold = 1+cost*100

            def give(m):
                deficit = max(0, k-m)
                return deficit if deficit >= threshold else min(deficit, 1)

            self.assertTrue(0 <= f <= F("5.86"))
            self.assertTrue(0 <= w <= F("10.02"))
            prices = {}
            for cents in range(1001):
                p = F(cents, 100)
                m = p-1-f-w
                freq = q if p > 6 else 1
                value = freq*(m+give(m)+b) + (1-freq)*(-f+give(-f))
                prices[p] = value, freq*(m+f)-f
            self.assertEqual(max(prices, key=prices.get), 6)
            self.assertEqual(prices[6][0], k+b)
            self.assertEqual(F(".12") + (F(".04") if b else 0)
                             + (cost if h >= threshold else 0), F(bill))

    def test_audit_optimizes_whole_draw(self):
        eta = F(".4")
        c = F(".04")
        d, k = F(".5"), F(".32")
        for p in map(F, [0, ".89", ".90", ".92", 1]):
            target = k+max(0, ((1-p)*eta-c)*d)
            for m in [k-4, k, target, target+F(".01"), k+2]:
                earnings = {}
                for i in range(51):
                    draw = F(i, 100)
                    hidden = m-draw
                    recorded = hidden+eta*draw
                    gift = p*max(0, k-recorded)+(1-p)*max(0, k-hidden)
                    earnings[draw] = recorded-c*draw+gift
                choice = max(earnings, key=earnings.get)
                self.assertEqual(earnings[choice], max(m, target))
                self.assertEqual(choice, d if p < F(".9") and m < target else 0)

    def test_combined_prices(self):
        z = F(".30")
        waste = (1-F(".4")+F(".04"))*F(".5")
        premium = min(F(".16")+waste, z)-min(F(".16"), z)
        self.assertEqual(waste, F(".32"))
        self.assertEqual(premium, F(".14"))
        self.assertEqual(premium-F(".10"), F(".04"))
