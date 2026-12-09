"""Decision regressions for E10's replacement and competing supplier examples."""

from fractions import Fraction as F
from itertools import product
from math import comb
import unittest

from experiments.r0009_exit import Compact, Delivery, booking, check_preferences
from test_r0002_contract_certificates import solve_square


class ExitTests(unittest.TestCase):
    def test_margins_for_two_different_reasons_to_release(self):
        pact = Compact()

        def growth(x, y):
            return y + F(x - 12, 6) + F(max(x - 12, 0), 2)

        def common_need(x, y):
            return y + F(5, 8) * x + min(y + F(x, 4), F(55, 4))

        def margins(goal):
            return [
                pact.settle(gain, goal) - pact.contest(gain, goal)
                for gain in (3, 5, 8)
            ]

        self.assertEqual(margins(growth), [F(-1, 3), F(1, 3), F(2, 3)])
        self.assertEqual(margins(common_need), [F(-1, 6), F(1, 6), F(2, 3)])
        # At three the utility of the *mean* contested allocation would
        # incorrectly say that the incumbent wants to accept the switch.
        self.assertGreater(pact.settle(3, growth), growth(11, 10))

    def test_objectives_checked_on_the_recovery_lottery(self):
        self.assertEqual(check_preferences(), 5808)

    def test_accepting_an_order_can_still_leave_an_earlier_dispute(self):
        result = booking(8, F(1, 2), F(4, 5), 2)
        self.assertEqual(result.branch, "early contest")
        self.assertEqual(booking(8, F(1, 2), F(4, 5), F(5, 4)).branch, "sale")
        self.assertEqual(booking(3, F(1, 2), F(4, 5), F(5, 4)).branch, "stay")

    def test_signers_own_material_accounts_balance(self):
        deliveries = [
            booking(F(2 * j + 1, 19), F(10, 19), F(4, 5), F(20, 19))
            for j in range(76)
        ]
        self.assertEqual(sum(d.branch == "sale" for d in deliveries), 46)
        self.assertTrue(all(d.branch in {"stay", "sale"} for d in deliveries))
        material = [
            F(sum(getattr(d, side) for d in deliveries), len(deliveries))
            for side in ("customer", "incumbent", "supplier")
        ]
        settlement = F("2.57")
        gains = [
            material[0] - F(40, 361) - settlement,
            material[1] - F(1, 10) + settlement,
            material[2] - F(20, 361) - F(1, 2),
        ]
        self.assertGreater(min(gains), 0)
        self.assertEqual(sum(gains), F(18, 95))

    def test_competing_discounts_support_two_strict_outcomes(self):
        # Reconstruct the bidding game in 347 with the option of undercutting
        # to zero, then enumerate all strict mutual best replies.
        def payoff(own, other):
            filing = F(1, 20) if own < F(3, 2) else F(0)
            if min(own, other) > F(9, 10):
                return -filing
            revenue = own if own < other else 0
            if own == other:
                revenue = F(own, 2)
            return revenue - F(3, 2) - filing

        prices = 0, F(1, 2), 1, F(3, 2)

        def best(own, other):
            return all(payoff(own, other) > payoff(p, other) for p in prices if p != own)

        strict = {(a, b) for a, b in product(prices, repeat=2) if best(a, b) and best(b, a)}
        self.assertEqual(strict, {(F(1, 2),) * 2, (F(3, 2),) * 2})


def resolve_revision(customer, incumbent_weight, supplier_weight, allow_exact_price=True):
    """Replay 362 on 38 retention intervals with optional exact counteroffers.

    The customer ranks actual realizations. The other two evaluate mean
    increments. Return material quantities before appointment charges.
    """
    pact = Compact()
    gain = F(7, 2)

    def incumbent(result):
        return result.incumbent + incumbent_weight * result.customer

    def supplier(result):
        return result.supplier + supplier_weight * result.incumbent

    def score(result):
        if result.branch == "contest":
            return pact.contest(
                gain - result.supplier,
                lambda x, y: customer(x - 12, y - 12),
            )
        return customer(result.customer, result.incumbent)

    def purchase(markup):
        peace = Delivery("switch", gain - markup, -4, markup)
        fight = Delivery("contest", gain - markup - 4, -2, markup)
        if incumbent(fight) > incumbent(peace) or score(fight) > score(peace):
            return fight
        return peace

    emergency = Delivery("contest", gain - 4, -2, 0)
    purchases = [purchase(F(tick, 19)) for tick in range(21)]
    outcomes = []
    for tick in range(39):
        credit = F(tick, 38)
        stay = Delivery("stay", credit, -credit, 0)
        fallback = max(stay, emergency, purchases[-1], key=score)
        quotes = purchases[:-1]
        if allow_exact_price:
            # Add the prices matching refusal in either disposition of the old stock.
            for loss in (2, 4):
                price = supplier(fallback) + loss * supplier_weight
                if 0 <= price < F(20, 19):
                    quotes.append(purchase(price))
        available = [deal for deal in quotes if supplier(deal) >= supplier(fallback)]
        outcomes.append(max([fallback, *available], key=score))
    return max([*outcomes, emergency], key=incumbent)


class RevisionTests(unittest.TestCase):
    @staticmethod
    def risk(x, y):
        return x + 12 * (x >= F(7, 2) - F(10, 19))

    @staticmethod
    def joint(x, y):
        return x + 12 * (x >= F(7, 2)) + 16 * (x >= 1 and y >= -1)

    @staticmethod
    def linear(x, y):
        return x + F(65, 114) * y

    def test_same_water_different_incumbent_objection(self):
        for objective in [self.linear, self.joint]:
            retained = resolve_revision(objective, F(4, 5), F(5, 19))
            self.assertEqual(retained, Delivery("stay", 1, -1, 0))
        threatened = resolve_revision(self.linear, 0, F(5, 19))
        protected = resolve_revision(self.joint, 0, F(5, 19))
        self.assertEqual(threatened, Delivery("stay", 0, 0, 0))
        self.assertEqual(protected, Delivery("stay", 1, -1, 0))

    def test_rounding_the_supplier_discount_can_change_the_incumbent_bid(self):
        rounded = resolve_revision(self.linear, F(4, 5), F(5, 19), allow_exact_price=False)
        self.assertEqual(rounded.customer, F(29, 38))
        exact = resolve_revision(self.linear, F(4, 5), F(5, 19))
        self.assertEqual(exact.customer, 1)

    def test_unilateral_replies_in_both_public_appointment_games(self):
        cost, supplier, incumbent = F("0.10"), F(5, 19), F(4, 5)
        for weight, selected in [(F(10, 19), self.risk), (F("0.73"), self.joint)]:
            def existing(x, y):
                return x + weight * y

            result = resolve_revision(selected, incumbent, supplier)
            value = existing(result.customer, result.incumbent) - cost
            for goal in (existing, self.linear, self.risk, self.joint):
                alternative = resolve_revision(goal, incumbent, supplier)
                price = 0 if goal == existing else cost
                self.assertGreaterEqual(value, existing(alternative.customer, alternative.incumbent) - price)
            tough = resolve_revision(selected, 0, supplier)
            self.assertGreater(
                result.incumbent + incumbent * result.customer,
                tough.incumbent + incumbent * tough.customer - cost,
            )
            for new_weight in (0, 1):
                other = resolve_revision(selected, incumbent, new_weight)
                self.assertGreater(
                    result.supplier + supplier * result.incumbent,
                    other.supplier + supplier * other.incumbent - cost,
                )

    def test_inspection_charge_and_the_choice_to_prove_a_joint_target(self):
        def keep(x, y):
            return x + F("0.73") * y

        supplier, incumbent = F(5, 19), F("0.8")
        goals = (keep, self.risk, self.linear, self.joint)
        for exact in (False, True):
            payoffs = {
                (goal, i, s): resolve_revision(goal, i, s, exact)
                for goal, i, s in product(goals, [incumbent, 0], [supplier, 0, 1])
            }
            credit = 1 if exact else F(29, 38)
            cutoff = F("0.27") * (1 - credit)
            for fee in (F(297, 8065), F("0.04"), F(243, 3800), F("0.07"), F("0.17"), F("0.19")):
                # Evaluate every unilateral response to the proposed mixtures.
                high = max(0, min(fee, F("0.17")) - cutoff) / (F("0.27") * credit)
                linear = F(1, 2) / credit if high else 0
                other = self.joint if fee <= F("0.17") else keep
                clients = {other: 1 - linear, self.linear: linear}
                rivals = {incumbent: 1 - high, 0: high}
                costs = {keep: 0, self.risk: F("0.1"), self.linear: F("0.1"), self.joint: F("0.1") + fee}
                customer_values = {}
                for goal in goals:
                    total = -costs[goal]
                    for i, probability in rivals.items():
                        row = payoffs[goal, i, supplier]
                        total += probability * keep(row.customer, row.incumbent)
                    customer_values[goal] = total
                for goal, probability in clients.items():
                    if probability:
                        self.assertEqual(customer_values[goal], max(customer_values.values()))

                incumbent_values = {}
                for i in rivals:
                    total = 0 if i == incumbent else -F("0.1")
                    for goal, probability in clients.items():
                        row = payoffs[goal, i, supplier]
                        total += probability * (row.incumbent + incumbent * row.customer)
                    incumbent_values[i] = total
                for i, probability in rivals.items():
                    if probability:
                        self.assertEqual(incumbent_values[i], max(incumbent_values.values()))

                supplier_values = {}
                for s in (supplier, 0, 1):
                    total = 0 if s == supplier else -F("0.1")
                    for goal, i in product(clients, rivals):
                        row = payoffs[goal, i, s]
                        total += clients[goal] * rivals[i] * (row.supplier + supplier * row.incumbent)
                    supplier_values[s] = total
                self.assertEqual(supplier_values[supplier], max(supplier_values.values()))

                # Reprice the earlier vote in the three pre-amendment goals.
                x = y = margin = 0
                for goal, i in product(clients, rivals):
                    row = payoffs[goal, i, supplier]
                    mass = clients[goal] * rivals[i]
                    x += mass * (row.customer - 1 - (costs[goal] - F("0.1")))
                    y += mass * (row.incumbent + 1 - (0 if i == incumbent else F("0.1")))
                    margin += mass * row.supplier
                vote = F(11, 190) + x + F(10, 19) * y
                if fee == F("0.04"):
                    self.assertEqual(vote > 0, not exact)
                if exact:
                    if fee == F(297, 8065):
                        self.assertEqual(vote, 0)
                    adjustment = F("0.85") * high if fee <= F("0.17") else F("0.80")
                    x += adjustment
                    y -= adjustment
                    self.assertGreater(F(11, 190) + x + F(10, 19) * y, 0)
                    self.assertGreater(F(352, 475) + y + incumbent * x, 0)
                    self.assertGreater(F(17, 190) + margin + supplier * y, 0)

    def test_amendment_votes_count_the_cost_of_both_future_appointments(self):
        before = resolve_revision(self.risk, F("0.8"), F(5, 19))
        after = resolve_revision(self.joint, F("0.8"), F(5, 19))
        self.assertEqual(before.supplier, F(10, 19))
        # Both histories pay the private charge. Only approval pays the first one.
        x = after.customer - before.customer + F("1.5") - F("0.1")
        y = after.incumbent - before.incumbent - F("1.8")
        margin = after.supplier - before.supplier + F("0.3")
        self.assertEqual(x + F(10, 19) * y, F(11, 190))
        self.assertEqual(y + F(4, 5) * x, F(352, 475))
        self.assertEqual(margin + F(5, 19) * y, F(17, 190))


class RetentionTests(unittest.TestCase):
    def test_strict_upgrade_without_an_advance_to_the_supplier(self):
        # Integrate the three separate sets of realized cash flows from 349.
        b, u, supplier = F("0.27"), F("0.410"), F("0.262")
        budget = 4 * b
        q = u + supplier
        first_payment = 4 * q
        last_stay = first_payment + (1 - q) * budget
        last_discount = first_payment + (1 - u) * budget
        average_payment = (last_stay - first_payment) * budget / 16
        revenue = (
            (last_discount - last_stay) * supplier * (4 - budget)
            + (8 - last_discount) * supplier * 4
        ) / 8
        work = F("2.656")
        customer = (
            (64 - last_stay**2) / 16 - revenue + average_payment
            - F(2, 5) * u**2 - F(256, 961) * b**2 - work
        )
        incumbent = work - (8 - last_stay) / 2 - average_payment - F("0.1")
        provider = revenue - F(4, 5) * supplier**2 - F("0.5")
        self.assertGreater(customer, F(949, 361) - F("2.57"))
        self.assertGreater(incumbent, F("2.57") - F(46, 19) - F("0.1"))
        self.assertGreater(provider, F(210, 361) - F("0.5"))
        self.assertEqual((8 - last_stay) / 8, F("0.61972"))

    def test_global_bound_for_the_endogenous_retention_meter(self):
        # Recover both polynomials from rational evaluations. D has degree
        # at most four and P at most six, including the price of the meter.
        center = F("0.2714353683")
        multiplier = F("0.0442806621")
        upper = F("0.201225183")
        reserve = F(210, 361)
        k = F(2, 5)

        def certificate(b):
            t = 1 - b
            diagonal = t**2 + k
            cross = -k + multiplier * t
            other = 3 * k + multiplier * (2 * k + 2 * b**2)
            constant = t**2 + F(256, 961) * b**2 + multiplier * reserve
            first, second = t**2, multiplier * (1 + t)
            determinant = diagonal * other - cross**2
            residual = (
                (constant - k + upper) * determinant - other * first**2
                + 2 * cross * first * second - diagonal * second**2
            )
            return determinant, residual

        def bernstein_quartic(func):
            rows = []
            for i in range(5):
                b = F(i, 4)
                basis = [comb(4, j) * b**j * (1 - b)**(4 - j) for j in range(5)]
                rows.append([*basis, func(b)])
            return solve_square(rows)

        determinants = bernstein_quartic(lambda b: certificate(b)[0])
        self.assertGreater(min(determinants), F("0.36"))
        self.assertLess(max(determinants), F("1.604"))

        # Expand P at the center; its constant and linear terms are the
        # remainder on removing the squared distance to that center.
        samples = [
            [*(F(i)**j for j in range(7)), certificate(center + i)[1]]
            for i in range(-3, 4)
        ]
        intercept, slope, *quotient = solve_square(samples)
        self.assertGreater(intercept, F("2.71e-10"))
        self.assertLess(abs(slope), F("4.77e-10"))
        self.assertGreater(intercept - slope**2 / F("0.0004"), 0)

        def evaluate(b):
            return sum(term * (b - center)**j for j, term in enumerate(quotient))

        self.assertGreater(min(bernstein_quartic(evaluate)), F("0.012"))
        sigma, q = F("0.2610191114"), F("0.6733873227")
        distortion = (1 - center) * (1 - q)
        receipts = 2 * sigma * (1 + distortion) - (2 * k + 2 * center**2) * sigma**2
        expense = k * (q - sigma)**2 + 2 * k * sigma**2 + F(256, 961) * center**2
        value = k - distortion**2 - expense
        self.assertGreater(receipts, reserve)
        self.assertTrue(upper - F("3e-10") < value < upper)


if __name__ == "__main__":
    unittest.main()
