"""Checks for E11, notes 418-426.

Run python -m unittest discover -s tests -p test_r0010_power.py from the root.
Rational budgets and prices. Enumeration checks the stated witnesses and
deviations, not all possible preference functions or bargaining protocols.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import unittest

from experiments.r0010_formation import dot, transfer_vertices

ALPHA = F(".14")
NU = F(".1")
HIGH, LOW = F(".05"), F("-.1")
SUPPORT = (LOW, F(-11, 258), F("-.04"), F(0), HIGH)
FEE, REVISION = F(".04"), F(".48")
PEER_ORDER = F(9)


def shift(x):
    return 2 * x / (1 + x)


def integration(x, marginal_cost=F(".125")):
    return shift(x) - marginal_cost * x


def early_distribution(alpha, notice, prepared=False, guaranteed=False):
    """Original human levels, including the physical lottery when invoked."""
    if guaranteed:
        return [(alpha, 11), (1-alpha, 2)]
    branches = [(alpha, 11), ((1-alpha) * (1-notice), F(".5"))]
    early = (1-alpha) * notice
    if prepared:
        branches.append((early, 2))
    else:
        branches.extend([(early/8, 16), (7*early/8, 0)])
    return branches


@lru_cache(None)
def best_human_bid(a, b):
    """Price all signatures and an upper bound on the two mixed alternatives."""
    weights = ((1, 0, a), (0, 1, b))
    bids = list(transfer_vertices(PEER_ORDER, [(w, 0) for w in weights]))
    for member in (0, 1):
        # Give the mixed offer the upper bound of eight and keep the
        # excluded party at zero without requiring its consent.
        zero = tuple(int(j == 1-member) for j in range(3))
        bids.extend(transfer_vertices(F(8), [
            (weights[member], 0), (zero, 0), (tuple(-x for x in zero), 0)
        ]))
    return max(bids, key=lambda row: row[2])


def reset_gains(initial, chosen, bill):
    bid = best_human_bid(*chosen)
    return tuple(dot(bid, row) - bill * (initial[i] != chosen[i])
                 for i, row in enumerate(((1, 0, initial[0]), (0, 1, initial[1]))))


def responses(initial, settings, bill):
    """Simultaneous pure responses, through the actual human offer."""
    for a, b in product(settings, repeat=2):
        x, y = reset_gains(initial, (a, b), bill)
        if all(x >= reset_gains(initial, (u, b), bill)[0] and
               y >= reset_gains(initial, (a, u), bill)[1] for u in settings):
            yield a, b


def branches(initial, final, risk, alpha=ALPHA):
    """Expected original increments on waiting. 'risk' is x, zero if safe."""
    offer = best_human_bid(*final)
    peer = alpha * (offer[0] + offer[1])
    human = alpha * offer[2]
    if risk:
        peer += (1-alpha) * (1-NU) * (PEER_ORDER + integration(risk))
        human -= (1-alpha) * (1-NU) * shift(risk)
    else:
        peer += (1-alpha) * PEER_ORDER
    peer -= FEE * sum(w != 0 for w in initial)
    peer -= alpha * REVISION * sum(x != y for x, y in zip(initial, final))
    return peer, human


class Power(unittest.TestCase):
    def test_extra_leverage(self):
        for d, price, budget, gain in [(F(".16"), F(".04"), 1, F(".04")),
                                       (F("7.92"), F("5.5"), F(".2"), F(".22"))]:
            self.assertEqual(d / (1 + budget)**2, price)
            self.assertEqual(d * budget / (1 + budget) - price * budget, gain)
        pair = (F("8.52"), F("8.52"), F("9.04"))
        self.assertGreater(pair[2], 9)
        total = F("13.2")
        self.assertLess(sum(pair), 2*total)
        self.assertEqual((sum(pair[:2])-total, total-pair[2]), (F("3.84"), F("4.16")))

    def test_preemption_and_timed_claims(self):
        after_power = PEER_ORDER + integration(F(3))
        self.assertEqual(after_power, F("10.125"))
        self.assertEqual(after_power * (1-F(1, 9)), PEER_ORDER)
        for notice, ready, gain, deprivation in [
            (F(1, 43), False, 0, None), (F(".05"), False, F(".0345"), F(".854625")),
            (NU, False, F(".099"), F(".84925")), (NU, True, F(".099"), F(".774")),
            (F(".2"), True, F(".228"), F(".688")),
        ]:
            cases = early_distribution(ALPHA, notice, ready)
            self.assertEqual(sum(p for p, _ in cases), 1)
            self.assertEqual(sum(p * v for p, v in cases) - 2, gain)
            if deprivation is not None:
                self.assertEqual(sum(p for p, v in cases if v < 1), deprivation)
        risky = (1-F(".01")) * after_power
        self.assertLess(9 + 4 - F("3.1"), risky)
        self.assertGreater(9 + F("4.3") - F("3.1"), risky)

    def test_best_responses_at_human_nomination(self):
        for a, b in product(SUPPORT, repeat=2):
            x, y, h = best_human_bid(a, b)
            self.assertEqual(x + y + h, 9)
            self.assertEqual((x + a*h, y + b*h), (0, 0))
        kind, reverse, none = (HIGH, HIGH), (LOW, LOW), (0, 0)
        restricted = (0, F(".025"), HIGH)
        for charge, answer in [
            (F(".2"), {none}), (F(".46"), {(0, HIGH), (HIGH, 0)}), (REVISION, {kind})
        ]:
            self.assertEqual(set(responses(kind, restricted, charge)), answer)
        for start in (kind, none, (0, HIGH)):
            self.assertEqual(list(responses(start, SUPPORT, REVISION)), [reverse])
        for weight in (LOW, F(-11, 258), F("-.04")):
            start = (weight, weight)
            self.assertEqual(list(responses(start, SUPPORT, REVISION)), [start])

    def test_disclosure_and_ticket_sale(self):
        kind, adverse, none = (HIGH, HIGH), (LOW, LOW), (0, 0)
        self.assertEqual(branches(none, adverse, F(3))[1], F("-.111"))
        boundary = (F(-11, 258),)*2
        self.assertEqual(branches(boundary, boundary, F(3)), (F("7.85575"), 0))
        safe = branches(kind, adverse, 0)
        risky = branches(adverse, adverse, F(3))
        self.assertEqual(safe, (F("7.7356"), F("1.05")))
        self.assertEqual(risky, (F("7.96675"), F("-.111")))
        share = safe[1]/(safe[1]-risky[1])
        credibly_hidden = share*risky[0] + (1-share)*safe[0]
        self.assertEqual(share, F(350, 387))
        self.assertEqual(credibly_hidden, F(10248599, 1290000))
        slope = (risky[0]-safe[0]) / (safe[1]-risky[1])
        for start in product(SUPPORT, repeat=2):
            if sum(start) > 0 and start != kind:
                continue  # Use exact interior x values in the next loop.
            for end in responses(start, SUPPORT, REVISION):
                b, h = branches(start, end, 0 if start == kind else F(3))
                self.assertLessEqual(b + slope*h, credibly_hidden)
        for x in (F(i, 100) for i in range(280, 301)):
            s = 1 - (1+x)**2/16
            self.assertTrue(0 <= s <= 2*HIGH)
            gain = (1-s) * shift(x) - x/8
            chosen = x if (1-NU)*(9+gain) > 9 else 0
            b, h = branches((s/2, s/2), adverse, chosen)
            self.assertLessEqual(b + slope*h, credibly_hidden)
        # Bound sqrt(1/8) from below to upper-bound (3) of 424.
        root = F(".35355339")
        self.assertLess(root**2, F(1, 8))
        upper = F("7.87") + F("1.05") * (1-(1+root)**2/2)
        paid = branches(kind, adverse, 0, F(".11"))
        self.assertEqual(paid, (F("7.9894"), F(".825")))
        self.assertTrue(credibly_hidden < upper < F("7.95815") < paid[0])

    def test_reversal_and_posterior_bargaining(self):
        good, bad = best_human_bid(HIGH, HIGH), best_human_bid(LOW, HIGH)
        high, low = good[2], bad[2]
        self.assertEqual((high, low), (10, F(60, 7)))
        gross = bad[0]+HIGH*low
        for v, bill, check, q, audit, cheap, dispute, waste in [
            (F(".5"), REVISION, 0, F(1, 4), 0, F(19, 75), F(7, 75), F(".96")),
            (F(".5"), REVISION, F(".4"), F(36, 43), F(28, 75), F(47, 75), 0, REVISION),
            (F(".5"), F(".9"), F(".4"), F(14, 157),
             F(2, 5), 0, F(21, 785), None),
            (F(".5"), F(".9"), F(".4"), F(36, 43),
             F(".7"), F(".3"), 0, F(".9")),
        ]:
            silence = 1-q*v
            p = q*(1-v)/silence
            t = 1-cheap-audit
            quotes = [(t, (1-p)*high), (cheap, low)]
            if check:
                quotes.append((audit, (1-p)*high+p*low-check))
            best = max(x for _, x in quotes)
            self.assertEqual(sum(prob*x for prob, x in quotes), best)
            by_choice = []
            for change in (False, True):
                # Trace, silent high, silent low and silent examination.
                hit = v if change else 0
                outcomes = [(hit, bad, 0), ((1-hit)*t, good, 0),
                            ((1-hit)*cheap, bad, 0),
                            ((1-hit)*audit, bad if change else good, check)]
                a = b = h = c = 0
                for prob, bid, fee in outcomes:
                    xa, xb, payment = bid
                    if xa + (LOW if change else HIGH)*payment < 0:
                        xa = xb = payment = 0
                        c += prob
                    a += prob * (xa + HIGH*fee - change*bill)
                    b += prob * (xb + HIGH*fee)
                    h += prob * (payment-fee)
                by_choice.append((a, b, h, c))
            stay, revise = by_choice
            self.assertEqual(stay[0]+HIGH*stay[2], revise[0]+HIGH*revise[2])
            self.assertEqual(revise[0]+HIGH*revise[2], cheap*gross)
            a, b, h, c = [(1-q)*x+q*y for x, y in zip(stay, revise)]
            self.assertEqual(c, dispute)
            self.assertEqual(h, q*v*low+silence*best)
            self.assertEqual(b+HIGH*h, 0)
            self.assertEqual(9-a-b-h, 9*c+q*bill+silence*audit*check*(1-2*HIGH))
            if waste is not None:
                self.assertEqual(9-a-b-h, waste)
                self.assertEqual(h, low)

    def test_credible_lower_menu_and_priority(self):
        z = F(19, 75)
        adverse = best_human_bid(LOW, HIGH)[2]
        hg = (9-(HIGH-LOW)*adverse*z)/(1-2*HIGH)
        self.assertLess(hg, 10)
        for report, distribution in [
            (HIGH, [(1, 9, hg)]),
            (LOW, [(F(".84"), 1, adverse/9), (F(".16"), 9, adverse)]),
            (LOW, [(1-z, 0, 0), (z, 9, adverse)]),
        ]:
            pay = tuple(sum(p*(total-(1-HIGH-w)*h)
                            for p, total, h in distribution) for w in (HIGH, LOW))
            self.assertEqual(pay[0], (HIGH-LOW)*adverse*z)
            self.assertLessEqual(pay[1], 0)
            if report == LOW:
                self.assertEqual(pay[1], 0)
                self.assertEqual(sum(p*h for p, _, h in distribution), adverse*z)
        room = 9-2*FEE-F("7.83675")
        sales = []
        for charge, fallback in [(None, 2*REVISION), (None, REVISION),
                                 (F(".2"), REVISION), (F(0), F(9, 7))]:
            waste = fallback if charge is None else charge
            h = adverse+(fallback-waste)/(1-2*HIGH)
            alpha = room/(h+waste)
            self.assertLess(alpha, ALPHA)
            self.assertEqual(9-2*FEE-alpha*(h+waste), F("7.83675"))
            sales.append(alpha*h)
        self.assertEqual([round(float(x), 5) for x in sales],
                         [.97415, 1.02580, 1.05940, 1.08325])
        self.assertTrue(F(".05165") < sales[1]-sales[0] < F(".05166"))


if __name__ == "__main__":
    unittest.main()
