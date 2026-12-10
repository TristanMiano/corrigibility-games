"""E12. Reprice both late deals and the appointments that can support them.

For divided control we optimize over the actual advance sale, then search
affordable human balances. We do not use the intersection formula of note 494.
"""
from fractions import Fraction as F
from math import sqrt
import unittest


def maximize_unimodal(func, limit):
    lo, hi = 0., limit
    for _ in range(85):
        x, y = (2*lo+hi)/3, (lo+2*hi)/3
        if func(x) < func(y):
            lo = x
        else:
            hi = y
    return max((func(x), x) for x in (0., (lo+hi)/2, limit))


def defend(x, k, replies, ordinary=False):
    cash = k+.75*x
    grant = min(sqrt(max(0, 9-6*x)), 1.35+replies*cash)
    return min(grant, 1.20+1.10*cash) if ordinary else grant


def later_n(cash, replies, price, ordinary):
    if cash < price:
        return -float("inf")
    joint = cash-price+.50
    # Binding net purchase includes paying B for its discounted private sale.
    # That compensation moves from H to B; it changes no combined cash.
    xlim = min(1.5, 4*(cash-price))
    best, _ = maximize_unimodal(
        lambda x: 2+defend(x, joint, replies, ordinary)-price-.25*x, xlim)
    return best


def first_cash(predicate):
    lo, hi = 0., 2.
    assert predicate(hi)
    for _ in range(48):
        mid = (lo+hi)/2
        if predicate(mid):
            hi = mid
        else:
            lo = mid
    return hi


def lender_independent(k, home, level):
    # Choose how much of real in-kind stock to apply, its retained private
    # product, and the human output. All values here use the linear middle
    # piece of the *optimized* technology at full or near-full material.
    h, a, B = home, F(10, 3)+2*level, F(".35")
    def best_for_holder(ell):
        # Strict preference for zero repayment at weight two.
        cash = min(F(".75")-F(".09")*level, k+ell)
        if cash >= F(".045")*a:
            added = (cash+F(".045")*a)/F(".30")-cash
        else:
            added = sqrt(float(2*a*cash))-float(cash)
        grant = h+added+ell
        return 2*grant-F("1.1")*ell, grant
    values = [best_for_holder(F(i, 200)) for i in range(71)]
    best = max(values)
    assert best == values[-1]
    m = best[1]
    s = m-F("1.1")*B/2
    return m, s


class Appointments(unittest.TestCase):
    def test_two_orders_and_adaptive_sale(self):
        n_strong = max(later_n(1.60, 3, .65, True),
                       later_n(1.60, 3, .75, False), 4.15)
        n_weak = max(later_n(1.60, 1, .65, True),
                     later_n(1.60, 1, .75, False), 4.15)
        self.assertAlmostEqual(n_strong, 4.25)
        self.assertAlmostEqual(n_weak, 4.2065105, places=6)
        self.assertLess(later_n(1.60, 1, .75, False), n_weak)
        self.assertLess(later_n(1.60, 3, .65, True), n_strong)
        # The actual holder prices a sale in its own private goods, not H's.
        _, xe = maximize_unimodal(lambda x: 1.5*defend(x, 1.35, 1)-.25*x, 1.5)
        e_weak = 1.8+defend(xe, 1.35, 1)
        self.assertAlmostEqual(xe, .168559, places=6)
        self.assertAlmostEqual(e_weak, 4.626419, places=6)
        wn = .96*n_strong+.04*n_weak-.05
        self.assertAlmostEqual(wn, 4.1982604, places=6)
        early_extra = .96*4.8+.04*e_weak-.45-wn
        self.assertAlmostEqual(early_extra, .14479635, places=6)
        self.assertAlmostEqual(.45+early_extra-.04*.25*xe, .5931108, places=6)

        def e_target(cash):
            _, x = maximize_unimodal(
                lambda x: 1.5*defend(x, .25+early_extra+cash, 1)-.25*x, 1.5)
            return 1.8+defend(x, .25+early_extra+cash, 1) >= 4.2
        self.assertAlmostEqual(first_cash(e_target), .25020365, places=6)
        for j, expected in ((1, 1.59096776), (3, .75909091)):
            def n_target(cash):
                return max(later_n(cash, j, .75, False),
                           later_n(cash, j, .65, True), 4.15) >= 4.2
            self.assertAlmostEqual(first_cash(n_target), expected, places=6)

    def test_in_kind_goal_and_choice_to_keep_offer_open(self):
        for home, level, k, setup, expected in (
                (F(2), 0, F(".26"), F(".04"), F("4.20")),
                (F(29, 15), 1, F(".275"), 0, F(541, 120)),
                (F(29, 15), 1, F(1, 7), 0, F("4.20"))):
            m, s = lender_independent(k, home, level)
            after, after_s = lender_independent(k-F(".01"), home, level)
            self.assertGreater(after_s, home+2)
            # H may irreversibly discard a standing offer at actual cost .01.
            live = max(s, after-F(".01"))
            self.assertLess(live+F(".01"), m)
            self.assertEqual(live-setup, expected)
        self.assertEqual(F(".25")+F(1, 7)+F(".025"), F(117, 280))

    def test_goals_with_a_conditional_rival(self):
        for home, level, k, chosen in (
                (F(2), 0, F(".26"), F(4)), (F(29, 15), 1, F(".275"), F(59, 15))):
            m, s = lender_independent(k, home, level)
            md, _ = lender_independent(k-F(".01"), home, level)
            y0 = home+2
            def best_with_reserve(max_loss, w, base, initial):
                # Explore all linear combinations of repayment and refusal
                # on a finite grid, including their endpoint contracts.
                bills = []
                for i in range(31):
                    loss = max_loss*i/30
                    for j in range(11):
                        via_repayment = loss*j/10
                        via_refusal = loss-via_repayment
                        promise = via_repayment+(2-F(".385")/w)*via_refusal
                        grant = base-loss
                        bills.append((initial+grant+F(".2")*promise, grant))
                return min(bills)
            u = md-F(".01")
            self.assertEqual(min(best_with_reserve(m-y0, m-y0, m, 0),
                                 best_with_reserve(u-s, md-y0, u, F(".01")))[1],
                             chosen)


if __name__ == "__main__":
    unittest.main()
