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


def independent_receipts(n):
    """568–569. Identical offers, binomial fit 4/5. No floating point tails."""
    denom = 5**n
    above = denom
    mass = 1
    missing = 0
    working_below = 0
    for j in range(n+1):
        above -= mass
        if 6360*(n-j)*mass >= 612*above:
            break
        working_below += mass*j
        missing += mass*(n-j)
        mass = mass*4*(n-j)//(j+1)
    below = denom-above-mass
    excess = F(4*n,5)-j+F(j*below-working_below, denom)
    advance = F(".816")-F(".612")*excess/n
    return j, F(below, denom), F(missing, denom), advance


class SiteCount(unittest.TestCase):
    def test_binomial_approval(self):
        for n, cutoff, prob, missing, per_site in [
            (1, 0, "0", "0", ".3264"),
            (2, 1, ".04", ".08", ".62016"),
            (3, 1, ".008", ".024", ".528768"),
            (4, 2, ".0272", ".0832", ".6279936"),
        ]:
            self.assertEqual(independent_receipts(n), (cutoff,F(prob),F(missing),F(per_site)))

    def test_larger_commissions(self):
        for n, r, probability, displaced, advance in [
            (10, 5, ".0063694", ".0391629", ".6319523"),
            (100, 70, ".0060593", ".1938417", ".7547262"),
            (1000, 763, ".0018168", ".4384964", ".7933512"),
            (10000, 7868, ".0005039", "1.0798984", ".8079213"),
        ]:
            cutoff, *values = independent_receipts(n)
            self.assertEqual(cutoff, r)
            for observed, expected in zip(values, [probability, displaced, advance]):
                self.assertEqual(round(observed, 7), F(expected))


def commercial_options(n, z):
    values = {}
    for i in range(1, n+1):
        _, _, missed, transfer = independent_receipts(i)
        values[i] = (i*transfer, F(".92")*i-F("4.2")*missed-F(".12"))

    def remaining_choices(remaining, ceiling):
        yield remaining*(F("1.2")-z), 0, remaining, ()
        for m in range(1, min(remaining, ceiling)+1):
            pay, value = values[m]
            for gain, cost, orders, groups in remaining_choices(remaining-m, m):
                yield value+gain, pay+cost, orders, (m,)+groups
    return list(remaining_choices(n, n))


class Compensation(unittest.TestCase):
    def test_late_repair(self):
        cases = commercial_options(8, F(".41"))
        for early, upper, gain, orders, groups in [
            ("0", 0, "6.32", 8, ()),
            ("0", 5, "7.0102752", 1, (7,)),
            ("4.444105728", 0, "7.0202752", 0, (7, 1)),
            ("5.1", 5, "7.0202752", 0, (7, 1)),
        ]:
            best = max(t for t in cases if t[1] <= F(early) + t[2]*upper)
            self.assertEqual((best[0], best[2], best[3]), (F(gain), orders, groups))
        self.assertEqual(1+7*F(".92")-F(".6")*independent_receipts(7)[2], F("7.4257536"))

    def test_approval_and_barrier(self):
        for concern, reserve, closed, goal in [
            ("3.6", "1.6", 0, 10), ("3.6", "1.6", "3.48", 6),
            ("3.01", "1.6", "2.90", 6), ("3", "1.6", "2.88", 6),
            ("3.6", ".99", 4, 10),
        ]:
            lam = F(concern)
            allowed = min(lam, 2+F(reserve))
            best = []
            for tick in range(1001):
                price = F(tick, 100)
                floor = max(0, 3-price)
                effective = floor if allowed-floor > F(".12")+F(closed) else allowed
                q = F(1) if price <= 6 else F(".6")
                best.append((q*max(0, price-3+effective), q, price))
            self.assertEqual(max(best)[2], goal)
        self.assertEqual(F("1.08")-F(".2")-F(".06")*F("2.88"), F(".7072"))


class ReservedMarkets(unittest.TestCase):
    def test_when_fallback_beats_a_license(self):
        gross = 5-2+2+B[0]
        outside = Q[0]*F("9.5")
        self.assertEqual(gross-V[0], F("5.408"))
        self.assertGreater(outside, gross-V[0])
        self.assertEqual(outside+V[0], F("6.312"))

    def test_all_imitation_choices_with_one_reserved(self):
        probs = list(map(F, [".01", ".19", ".19", ".61"]))
        for b2, expected in [(F("1.68"), F(".83135")), (F(5, 3), F(".8264"))]:
            b = [B[0], b2]
            v = [q*u for q, u in zip(Q, b)]
            excess = 5+b2-9*Q[1]-v[1]
            losing = excess/v[0]
            due = 0
            for p, actual in zip(probs, STATES):
                payoffs = []
                for report in STATES:
                    z = v[0] if 1 in report else v[0]-excess
                    rent = (v[1] if 1 in report else 0)+(z if 0 in report else 0)
                    fee = sum(5+b[i] for i in report)-rent
                    self.assertTrue(0 <= fee <= F("12.70"))
                    gross = 0
                    for i in range(2):
                        u = b[i] if i in actual else 0
                        if i in report:
                            gross += max(5+u, Q[i]*(9+u))
                        elif i == 1:
                            gross += Q[i]*u  # Reserved return to E.
                        else:
                            gross += Q[i]*u*z/v[0]
                    net = gross-fee
                    payoffs.append(net)
                    if actual == report:
                        self.assertEqual(net, rent)
                        due += p*(sum(b[i] for i in actual)-net)
                truth = payoffs[STATES.index(actual)]
                self.assertGreaterEqual(truth, v[1] if 1 in actual else 0)
                self.assertEqual(truth, max(payoffs))
            self.assertEqual(due, expected)
            self.assertEqual(probs[0]*F("4.2")*losing, F(7, 20400) if excess else 0)

    def test_four_rent_vertices(self):
        s = F("6.36")
        v, e = V[0], H[1]-V[1]
        for a in [F(".01"), F(".04"), F(".15"), F(".2")]:
            c0 = a*s/v - (F(".2")-a)
            c1 = (F(".2")-a)*s/v - (F(".6")+a)
            base = max(0, v*(c0+c1))
            corners = [(0, 0), (0, e), (v-e, v), (v, v)]
            gain = max(x*c0+y*c1 for x, y in corners)-base
            self.assertEqual(gain, e*max(0, min(c1, -c0)))
            self.assertEqual(gain, F(439, 1020000) if a == F(".01") else 0)
