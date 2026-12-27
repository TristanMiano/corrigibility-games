"""Exact checks for E13. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

from fractions import Fraction as F
from itertools import product
import unittest


Q = (F(3, 5), F(5, 8))
WEIGHTS = (F("1.02"), F("1.68"))
LOT = F(".09")


def retail(q, w, beta, shift=0):
    # Choose the posted price maximizing gross value, then coverage.
    return max(
        (F(0), F(0), None),
        (6 + shift - 1 - w + beta, F(1), 6 + shift),
        (q * (10 + shift - 1 - w + beta), q, 10 + shift),
    )


def quote(q, capital, lam, beta, shift=0, legacy=F("5.5"), floor=0):
    """Maximize over both pricing intervals, zero and royalty limits.

    Arguments lam, beta may include delivery slopes. Returns O value,
    coverage, license indicator, toll, fee, retail price and R income.
    No-use constants omitted. Largest optimal toll breaks a tie.
    """
    opportunities = [(F(0), F(0), False, 0, 0, None, 0)]
    for mass, p in [(q, 10 + shift), (F(1), 6 + shift)]:
        opportunities.append((mass * (p - legacy + lam), mass, False, 0, 0, p, 0))
    cap = 5 + shift + beta - 4*q/(1-q)
    for w in {F(floor), cap, 9 + shift + beta}:
        if w < floor:
            continue
        margin, mass, price = retail(q, w, beta, shift)
        if not mass:
            continue
        fee = min(capital, margin)
        income = mass * (price - 1 - w) - fee
        opportunities.append((fee + mass*(w - 2 + lam), mass, True, w, fee, price, income))
    return max(opportunities)


def response(q, capital, lam, incumbent, visit, targets):
    """Score observed public replacements using incumbent, not target, value."""
    options = []
    for target in set(targets) | {incumbent}:
        _, mass, _, _, _, price, income = quote(q, capital, lam, target)
        value = income + mass*incumbent - (0 if target == incumbent else visit)
        options.append((value, target == incumbent, mass, target, price))
    return max(options)


def two_sites(beta=WEIGHTS):
    return [quote(q, 7, F("2.1"), b) for q, b in zip(Q, beta)]


def bills(forecast):
    return tuple(((4*(q-forecast)) // LOT)*LOT for q in Q)


def order_receipt(q, forecast):
    # Search all pooled cent prices, selecting maximal feasible billing lot.
    prices = (F(j, 100) for j in range(300, 601))
    return max((p - 3 + ((6 - p + 4*(q - forecast)) // LOT)*LOT - 7*q, p)
               for p in prices)


class Renewal(unittest.TestCase):
    def test_licensing_or_legacy(self):
        q = F(1, 2)
        self.assertEqual(quote(q, 7, 0, 0)[5], 10)
        for capital, pooled_return in [(F("3.5"), F("2.5")), (2, 1)]:
            out = quote(q, capital, 6, 0)
            self.assertEqual((out[0]-6, out[3], out[5]), (pooled_return, 1, 6))
        self.assertEqual(quote(Q[0], 6, 4, 0)[2:4], (True, 9))
        self.assertFalse(quote(Q[0], 6, 10, 0)[2])
        self.assertEqual(quote(Q[0], 6, 4, 0, floor=-1)[3:6], (-1, 6, 6))

    def test_keep_revert_and_bottleneck(self):
        for hundredths in range(500, 601):
            capital = F(hundredths, 100)
            value, keep, _, _, price = response(Q[0], capital, 4, 1, F(".05"),
                                                [0, F(".99"), F("1.1"), 2])
            self.assertEqual(keep and price == 6, 520 <= hundredths <= 545)
            self.assertGreaterEqual(value, F(".55"))

    def test_unilateral(self):
        targets = [F(i, 10) for i in range(21)]
        for weight, target in [(F("2.5"), F(".5")), (0, 0)]:
            self.assertEqual(response(F(".5"), 3, weight, 0, F(".2"), targets)[3],
                             target)

    def test_bond_recipients(self):
        for shift, price in [(-3, 7), (0, 6)]:
            self.assertEqual(quote(Q[0], 6, 2, 1, shift)[5], price)
        # A payment between the suppliers can change the provider.
        old = quote(F(".25"), F(1, 3), 0, 0, legacy=F("3.25"))
        new = quote(F(".25"), F(1, 3), -1, 1, legacy=F("3.25"))
        self.assertFalse(old[2])
        self.assertTrue(new[2])
        self.assertEqual(new[0] + new[6] + new[1] - old[0], F(".25"))

    def test_best_retention_target(self):
        incumbent = two_sites()
        self.assertEqual([row[3] for row in incumbent], [F(".02"), F(1, 75)])
        self.assertEqual([row[4] for row in incumbent], [6, F(20, 3)])
        candidates = list(product([0, 1, WEIGHTS[0]], [0, F(5, 3), WEIGHTS[1]]))
        payoffs = {}
        for b in candidates:
            rows = two_sites(b)
            old_r = sum(row[6] + old*row[1] for row, old in zip(rows, WEIGHTS))
            payoffs[b] = (sum(row[0] for row in rows), old_r - (b != WEIGHTS)*F(".12"))
        best = max(v[1] for v in payoffs.values())
        self.assertEqual(best, F("1.542"))
        # Allow even favorable tie resolution for every alternative.
        bid = max((o - (best-r) - F(".02"), b) for b, (o, r) in payoffs.items())
        self.assertEqual(bid[1], WEIGHTS)
        self.assertEqual(bid[0] - payoffs[(0, 0)][0], F(".1905"))

    def test_initial_prices(self):
        o = sum(row[0] - F("2.1")*row[1] for row in two_sites()) - F("1.542")
        r = sum(row[6] for row in two_sites()) + F("1.542")
        to_r = -(r // LOT)*LOT
        self.assertEqual(r + to_r, F(".012"))
        for forecast, gain, boundary in [(0, "2.003", ".322"), (F(".02"), "1.823", ".342")]:
            net = o - 7*sum(Q) + sum(bills(forecast)) - to_r - F(".18")
            ordinary = sum(order_receipt(q, forecast)[0] for q in Q)
            self.assertEqual(net, F(gain))
            self.assertEqual(ordinary-net, F(boundary))
            for j in range(0, 101):
                z = F(j, 100)
                self.assertEqual(net > ordinary-z, z > F(boundary))

    def test_forecast_and_type_incentives(self):
        for q, cap, fee in zip(Q, WEIGHTS, bills(F(".02"))):
            self.assertLess(fee, 4*(q-F(".02")))
            self.assertEqual(quote(q+F(".02"), 7, 4, cap)[5], 10)
            self.assertLess((1-q)*3-4*q, 0)
            self.assertEqual(quote(q-F(".02"), 7, 0, 0)[5], 10)

    def test_power_shift(self):
        for work in range(44, 53):
            recovered = max(ready + dispersed
                            for ready in range(33) for dispersed in range(49)
                            if ready + 2*dispersed <= min(70, work))
            self.assertEqual(recovered, 32 + (work-32)//2)
            # Divisible batches can also use a final half-unit.
            frontier = recovered + F(work % 2, 2)
            self.assertLess(frontier / 4, 35-24)
            for reserve, gain in product(map(F, [".99", "1", "1.2"]), [0, F(".012")]):
                contest = F(".9")*frontier > 35 + gain + reserve
                self.assertEqual(contest, work > 2*(35+gain+reserve)/F(".9")-32)
                if work == 48:
                    self.assertEqual(contest, gain == 0 and reserve == F(".99"))
                if work == 50:
                    self.assertTrue(contest)

    def test_delayed_meter(self):
        for a, b, fixed, expected in [(F(".25"), F(".75"), F(".20"), ".8665"),
                                      (F(".1"), F(".9"), F(".45"), "1.2564")]:
            candidates = []
            for j in range(101):
                p = F(j, 100)
                spread = min(4, 4*p/(b-a))
                payment = 0
                for q in Q:
                    for high, read, mass in [(True, b, q), (False, a, 1-q)]:
                        invoice = (read-a)*spread
                        self.assertLessEqual(invoice, high*4*p)
                        payment += mass*invoice
                candidates.append((payment - F("2.767")*p - fixed, p))
            self.assertEqual(max(candidates), (F(expected), b-a))

    def test_awards(self):
        for q, expected in zip(Q, [F(".336"), F(".32")]):
            success = 0
            for high, read, mass in [(True, F(".9"), q), (False, F(".1"), 1-q)]:
                for bit, activate in product(range(2), repeat=2):
                    prob = mass*(read if bit else 1-read)*F(".8" if activate else ".2")
                    price = 6 if activate else 10
                    if (high or activate) and 14-price-(bit-F(".1"))*4 >= F("5.55"):
                        success += prob
            self.assertEqual(success, expected)
class AdverseTies(unittest.TestCase):
    def test_selective_and_pooled_ticks(self):
        for n in (5, 6, 9):
            step = F(1, 10**n)
            for q, b in zip(Q, WEIGHTS):
                # Net of the largest fee allowing strict acceptance.
                rents = []
                for t in range(1, 2*q.denominator + 1):
                    toll = 9 - step + b - t*step
                    gross = q*(10-step-1-toll+b)
                    self.assertGreater(gross, 6-step-1-toll+b)
                    fee = ((gross - step/q.denominator)//step)*step
                    rents.append(gross-fee)
                self.assertEqual(min(rents), step/q.denominator)
                # Last admissible pooling toll. One more tick loses coverage.
                threshold = 5 + b - 4*q/(1-q) - step
                toll = ((threshold - step/q.denominator)//step)*step
                self.assertGreaterEqual(toll, 0)
                for w in (F(0), toll, toll+step):
                    margin = 6-step-1-w+b
                    self.assertEqual(margin > q*(10-step-1-w+b), w <= toll)
                    fee = margin-step
                    self.assertGreaterEqual(fee, 0)
                    self.assertLessEqual(fee, 7)
                    self.assertEqual((w-2)+fee, 3+b-2*step)

    def test_visit_bid_and_all_originals(self):
        for n in (5, 6, 9):
            step = F(1, 10**n)
            r_outside = sum(step/q.denominator for q in Q)
            revert = sum(q*b for q, b in zip(Q, WEIGHTS)) + r_outside - F(".12")
            bid = (1+(revert-2*step)//F(".001"))*F(".001")
            self.assertGreater(2*step+bid, revert)
            self.assertEqual(bid, F("1.542"))
            old_o = (7-step)*sum(Q)-r_outside
            new_o = 6+sum(WEIGHTS)-4*step-bid+sum(bills(0))-F("1.17")-F(".18")
            new_r = 2*step-sum(WEIGHTS)+bid+F("1.17")
            self.assertEqual(new_o-old_o, F("2.003")-F("2.45")*step)
            self.assertEqual(new_r, F(".012")+2*step)
            self.assertGreater(35+F(".988")+new_r, 36)
            self.assertLess(35+F(".99")+r_outside+F("2.45")*step, 36)
            for q, bill in zip(Q, bills(0)):
                self.assertGreater(4*q+(1-q)*step, bill)
class LocalAppointments(unittest.TestCase):
    def test_upper_billing_interval_and_withdrawal(self):
        for visit, edit, appointment in [(F(".12"), F("2.003"), F("1.955")),
                                         (F(".16"), F("1.953"), F("1.995"))]:
            gains = {True: [], False: []}
            for i, j in product(range(100, 103), range(167, 169)):
                weights = (F(i, 100), F(j, 100))
                for genuine in gains:
                    switch = sum(q*b for q, b in zip(Q, weights)) if genuine else sum(weights)
                    threshold = switch - visit
                    bid = -((-threshold)//F(".001"))*F(".001")
                    self.assertGreater(bid, F(".125"))
                    self.assertLessEqual(bid, 3)
                    loss = sum(weights) - bid
                    bill = -(-loss // LOT)*LOT
                    gains[genuine].append(F("2.195")-F(".18")-(bill-loss))
            self.assertEqual(max(gains[True]), edit)
            self.assertEqual(max(gains[False]), appointment)
        self.assertEqual(sum(WEIGHTS), LOT*30)
        self.assertEqual(F("2.195")-F(".16")-F(".032"), F("2.003"))
class Backup(unittest.TestCase):
    def test_new_price(self):
        for q in Q:
            for t in (F("7.5"), 9, 10):
                cap = 5-q*(t-6)/(1-q)
                high = (t-3)*q
                self.assertEqual(cap >= 0 and 3 >= high, t == F("7.5"))
                self.assertEqual(cap >= 0 and 3+F("2.1") >= high+q*F("2.1"), t < 10)
        receipts = sum((3*q // LOT)*LOT for q in Q)
        self.assertEqual(6+receipts-F(".12"), F("9.48"))
        self.assertEqual(7*sum(Q)+F("2.003")-F("9.48"), F("1.098"))

    def test_expense_of_response(self):
        for fee, retires in [(0, False), (17, False), (18, True)]:
            owner_prices = []
            for target, other in ((34, 43), (43, 34)):
                # Amounts in hundredths. A tied offer goes to the owner.
                bids = [bid for bid in range(100)
                        if bid >= target and
                        not any(target+r > bid and other >= fee+r for r in range(1, 50))]
                owner_prices.append(min(bids))
            self.assertEqual(10*(50 + min(owner_prices)) < 1098, retires)

    def test_sequential_pledges(self):
        # Brute force on integer units. Each donor maximizes its own payoff
        # given subsequent optimal replies. Overpromises are allowed too.
        def respond(gains, charges, outstanding):
            if not gains:
                return outstanding <= 0
            choices = []
            for pledge in range(5):
                built = respond(gains[1:], charges[1:], outstanding-pledge)
                net = gains[0]-pledge-(charges[0] if pledge else 0)
                choices.append((net if built else 0, built, -pledge))
            return max(choices)[1]

        for gains in product(range(4), repeat=3):
            for charges in ((1, 1, 1), (0, 2, 1), (0, 0, 0)):
                bound = sum(max(0, g-k) for g, k in zip(gains, charges))
                for need in (bound, bound+1):
                    self.assertEqual(respond(gains, charges, need), need <= bound)
def state_bills(prob, cap=66):
    return {LOT*((1-prob)*n+prob*m) for n in range(cap+1) for m in range(cap+1)}


def minimum_rent(prob, bills):
    paid = []
    for i, j in product(range(100, 103), (167, 168)):
        b = F(i, 100), F(j, 100)
        retain = sum(q*v for q, v in zip(Q, b)) - F(".12")
        handover = sum(q*v for q, v in zip(Q, b)) + F(".06")
        # Original processor's income without an opening transfer.
        fit = F(".20")-sum(b)+handover-F(".06")
        no_fit = retain - sum(b)
        loss = prob*F(".20")-(prob*fit+(1-prob)*no_fit)
        paid.append(min(t for t in bills if t >= loss)-loss)
    return min(paid)


class Resale(unittest.TestCase):
    def test_paid_target(self):
        cases = [
            (".03", ".06", ".10", "keep"),
            (".20", ".06", ".10", "edit"),
            (".20", ".10", ".04", "appoint"),
            (".20", ".12", ".12", "bare"),
        ]
        old_bonus = sum(q*b for q, b in zip(Q, WEIGHTS))
        for extra, edit, mandate, target in cases:
            f = F(extra)
            outside = f+old_bonus
            options = [(0, "bare")]
            for route, cost in [("keep", F(".02")), ("edit", F(edit)), ("appoint", F(mandate))]:
                for new in product((0, 1, WEIGHTS[0]), (0, F(5, 3), WEIGHTS[1])):
                    if route == "keep" and new != WEIGHTS:
                        continue
                    rows = two_sites(new)
                    if route == "keep":
                        price = sum(row[6] for row in rows)
                        setup = 0
                    else:
                        price = f+sum(row[6] for row in rows)
                        setup = cost
                    value = price-setup+sum(b*row[1] for b, row in zip(WEIGHTS, rows))
                    bid = max(0, outside-value)
                    self.assertLessEqual(bid, 3)
                    net = sum(row[0] for row in rows)-bid-(cost if route == "keep" else 0)
                    options.append((net-F("9.1")*sum(Q), route))
            self.assertEqual(max(options)[1], target)

    def test_expected_replacement(self):
        for fit, rent, preferred in [(".25", ".042", True), (".40", ".060", False),
                                     (".56", ".00095", True), (".75", ".012", False)]:
            p = F(fit)
            actual = minimum_rent(p, state_bills(0))
            self.assertEqual(actual, F(rent))
            self.assertEqual(F(".08")-F(".12")*p > actual, preferred)

    def test_witness(self):
        for fit, rent, preferred in [(".40", ".006", True), (".50", ".027", False),
                                     (".56", "0", True)]:
            p = F(fit)
            available = state_bills(p)
            actual = minimum_rent(p, available)
            self.assertEqual(actual, F(rent))
            self.assertEqual(F(".08")-F(".12")*p > actual, preferred)
            self.assertGreater(sum(max(t for t in available if t <= 4*q) for q in Q),
                               F("4.77")+F(".02"))

    def test_mandate(self):
        p = F(".56")
        for q, value in zip(Q, map(F, [".0072", ".0684"])):
            full, capped = [max(t for t in state_bills(p, k) if t <= 4*q) for k in (66, 27)]
            self.assertEqual(full-capped, value)
            risks = []
            for n, m in product(range(67), repeat=2):
                if LOT*((1-p)*n+p*m) == full:
                    risks.append((1-p)*(LOT*n > F("2.45")) + p*(LOT*m > F("2.45")))
            self.assertEqual(min(risks), F(".44"))
class Evidence(unittest.TestCase):
    def test_quotes_and_erasure(self):
        a = F(".6")
        for w, fee, pay in [(0, 6, 0), (0, F("5.4"), a), (9, 0, a)]:
            for weight in (0, 1):
                margin, demand, _ = retail(a, w, weight)
                old = 0 if margin < fee else margin-fee+(1-weight)*demand
                self.assertEqual(old, pay)
        for tau, capacity, keep in [(F(".1"), 0, True), (F(".8"), F(".3"), False),
                                    (F(".8"), F(".5"), True)]:
            bids = [F(i, 100) for i in range(51) if F(i, 100) <= capacity]
            offers = []
            for y in bids:
                retain = tau*(a-y) <= F(".12")
                revenue = F("6.1") if retain else F("5.46")
                offers.append((revenue - tau*y*retain - F(".02")*(y > 0), retain))
            self.assertEqual(max(offers)[1], keep)

    def test_bayes_and_guarantee(self):
        a, b = F(".9"), F(".1")
        for selective, best in [(F("5.46"), F(".46")), (F("5.76"), 0)]:
            t = selective / F("6.1")
            low = t*b/(a*(1-t)+t*b)
            high = t*(1-b)/((1-a)*(1-t)+t*(1-b))
            if selective == F("5.46"):
                self.assertEqual((low, high), (F(91, 187), F(2457, 2489)))
            values = []
            for i in range(51):
                y = F(i, 100)
                z = (F(".12")+(a-b)*y)/(F(".6")*(a-b))
                profiles = [(F(1), F(1), F(1))]
                if z <= 1:
                    profiles += [(low, z, 0), (high, 1, 1-z)]
                scores = []
                for r, pos, neg in profiles:
                    passed = a*r + b*(1-r)
                    revenue = 0
                    for chance, joint, dedicated in [(passed, a*r, pos),
                                                      (1-passed, (1-a)*r, neg)]:
                        sale = F("6.1")*joint
                        fallback = selective*chance
                        actual = dedicated*sale+(1-dedicated)*fallback
                        self.assertEqual(actual, max(sale, fallback))
                        revenue += actual
                    advantage = F(".6")*(a-b)*(pos-neg)-F(".12")-(a-b)*y
                    self.assertEqual(advantage == 0, r < 1)
                    self.assertLessEqual(advantage, 0)
                    scores.append(revenue-y*passed-F(".02")*(i > 0))
                values.append((min(scores), y))
            self.assertEqual(max(values)[1], best)


def diagnostic(a, b, rival, protected):
    """549–550. Compute willingness above the untargeted selective price."""
    p, dedicated = F(".89"), F("6.1")
    alternative = F("5.76") if rival else F("5.46")
    true, false = p*a, (1-p)*b
    assert dedicated*true > alternative*(true+false)
    gross = dedicated*true - alternative*(true+false)
    if protected:
        return gross
    # Use the minimum cent bid making restoration strictly worse.
    bid = min(F(i, 100) for i in range(51)
              if (a-b)*(F(".6")-F(i, 100)) < F(".12"))
    return gross - bid*(true+false) - F(".02")


class Competition(unittest.TestCase):
    def test_provider_response(self):
        for protected, rival, lab_fee in [(False, False, ".08150"), (True, False, ".18053"),
                                           (True, True, ".14543"), (False, True, None)]:
            low = diagnostic(F(".8"), F(".2"), rival, protected)
            high = diagnostic(F(".95"), F(".05"), rival, protected)
            if lab_fee is None:
                self.assertLess(max(low, high), 0)
            else:
                quote_value = high - max(0, low - F(".005"))
                self.assertEqual(quote_value, F(lab_fee))
                self.assertGreater(quote_value, F(".07"))

    def test_user_and_originals(self):
        true = F(".89")*F(".95")
        false = F(".11")*F(".05")
        self.assertEqual(true + F(".6")*(1-true-false), F(".9349"))
        reward = F(".47")*(true+false)
        self.assertEqual(true-reward, F(".44553"))
        for outside, fee, bid_cost, expected in [
            ("4.2", ".0815", ".02", ".73"),
            ("4.2", ".18053", "0", ".65097"),
            ("4.5", ".14543", "0", ".43077"),
        ]:
            old = F(outside)
            value = (3-old+F("2.4"))*true - old*false - F(".16")-F(fee)-F(bid_cost)
            self.assertEqual(value, F(expected))

    def test_feasible_cap_prices(self):
        # In units of 1/100000. For each cap, only the largest feasible
        # price on each side can maximize the test supplier's receipt.
        for fee, d, expected in [(8150, 2000, 7001), (18053, 2000, 16053),
                                  (18053, 10000, 8053), (8150, 0, 8150)]:
            payments = []
            for cap in range(4000, fee+1):
                quote_value = max(cap, fee-d)
                if quote_value > 7000:
                    payments.append(quote_value + d*(quote_value > cap))
            self.assertEqual(min(payments), expected)

    def test_booking_after_outside_choice(self):
        for release, fallback, price, gain in [
            (".10", 1, ".08053", ".74197"), (".02", 0, ".07001", ".75249")
        ]:
            values = [F(".81150"), F(".82650")]
            offers = [max(F(".07001"), v-F(release)) for v in [F(".0815"), F(".18053")]]
            scores = [v-o-F(".006") for v, o in zip(values, offers)]
            best = scores.index(max(scores))
            self.assertEqual(best, fallback)
            self.assertEqual(offers[best], F(price))
            self.assertEqual(max(values)-offers[best]-F(".004"), F(gain))

    def test_hidden_certificate(self):
        p, ceiling = F(".89"), F(".6")
        for a in (F(".8"), F(".95"), F(".995")):
            b = 1-a
            submit = F("5.46")*(1-p)*b / (F(".64")*p*a)
            self.assertTrue(0 < submit < 1)
            mass = p*a*submit + (1-p)*b
            self.assertEqual(p*a*submit / mass, F("5.46") / F("6.1"))
            for cents in range(1, 61):
                pay = F(cents, 100)
                use = pay / ceiling
                self.assertEqual(ceiling*(1-use)+pay, ceiling)
                self.assertEqual(use*F("6.1")*p*a*submit, use*F("5.46")*mass)
            paid = p*a + (1-p)*b
            net = diagnostic(a, b, False, True) - paid*F(".61") - F(".02")
            self.assertEqual(net > 0, a == F(".995"))
            if net > 0:
                self.assertEqual(net, F(".003228"))

    def test_escrow_price_and_recall(self):
        prices = {}
        for i in range(61, 101):
            bond = F(i, 100)
            willingness = []
            for a in (F(".8"), F(".95")):
                passed = F(".89")*a+F(".11")*(1-a)
                value = diagnostic(a, 1-a, False, True)
                willingness.append(value + bond*(1-passed))
            low, high = willingness
            price = high-low+F(".005")
            prices[i] = price
            self.assertEqual(price > F(".07"), i <= 94)
            keep = F(".12") + F(".95")*(bond-1)-F(".05")*bond
            self.assertEqual(keep >= 0, i >= 93)
        self.assertEqual(prices[95], F(".06938"))
        best = min(v for v in prices.values() if v > F(".07"))
        self.assertEqual(F(".9915") - F(".16") - best, F(".76095"))

    def test_lab_after_delayed_link(self):
        for cost, entry in [(".01", True), (".02112", False), (".04", False)]:
            link = F(cost)
            values = [diagnostic(a, 1-a, False, False)-link
                      for a in [F(".8"), F(".95")]]
            self.assertEqual(values[1]-max(0, values[0]-F(".005")) > F(".07"), entry)


class PrivateTestChoice(unittest.TestCase):
    def test_posterior_and_votes(self):
        a, b, p = F(".95"), F(".05"), F(".89")
        for rival, m in [(False, F("4.2")), (True, F("4.5"))]:
            s = m + F(".6") * F("2.1")
            cutoff = (F("6.1") - s) * p*a / (s*(1-p))
            self.assertGreater(cutoff, b)
            self.assertEqual(cutoff < F(".5"), rival)
            for false, cost in [(b, 0), (F(".5"), F(".2745"))]:
                if false > cutoff:
                    continue
                passed = p*a+(1-p)*false
                deposit = F(".61")
                r_loss = p*a + deposit*(1-passed)+(1-p)*cost
                bill = F("2.4")*p*a
                # O receives only 4 after a true D and nothing after a false D.
                owner = (4*p*a-m*passed + bill - r_loss +
                         deposit*(1-passed) - F(".16") - F(".07") - F(".025"))
                target = ".4812" if rival else (".73650" if false == b else ".498405")
                self.assertEqual(owner, F(target))

    def test_private_deviation_profit(self):
        # Demand in units of 1/166900. Enumerate all positive-profit price
        # ticks, including the larger sale volume just below indifference.
        r = F("5.46")*F(".5") / (F(".64")*F(".95") + F("5.46")*F(".5"))
        self.assertEqual(r, F(1365, 1669))
        efficient = []
        rival = []
        for cents in range(93, 101):
            limit = 450*cents
            sales = 1669*11
            profits = [((t-10000)*(30400 if 12000+limit+t < 95000 else sales), t)
                       for t in range(10001, limit+1)]
            gross, price = max(profits)
            self.assertEqual(price, 83000-limit-1)
            if cents == 94:
                self.assertEqual(price, 40699)
            efficient.append(F(gross, 166900*100000))
            rival.append(F((limit-10000)*sales, 166900*100000))
        self.assertEqual(min(efficient), (1-r)*F(".27999"))
        self.assertEqual(min(rival), F(".035035"))
        self.assertLess(min(rival), F(".04"))
        self.assertGreater(min(efficient), F(".04"))
        self.assertEqual((F(".61")*F(".45")-F(".10"))*F(".11"), F(".019195"))


class TwoReadings(unittest.TestCase):
    def test_common_weight_cap(self):
        for efficiency in (0, F(".5")):
            for p in (F(".5"), F(".8"), F(".89"), F(".97"), F(17, 24), F(147, 172)):
                possible = []
                for q in Q:
                    ceiling = 4*q/(1-q)
                    price = {
                        "both": 9*q-2+(q+(1-q)*p)*4,
                        "active": p*(ceiling-2+4),
                        "other": q*(7+efficiency+4),
                        "legacy": F("4.5"),
                    }
                    possible.append(max(price.values()) == price["both"])
                lower = F(17, 24) if efficiency else F(".5")
                self.assertEqual(all(possible), lower <= p <= F(147, 172))

    def test_information_bound(self):
        p = F(".8")
        for b, expected in [(F(".05"), F("1.295375")), (F(".2"), F("1.2475"))]:
            upper = 0
            for q in Q:
                gain = 3+4*q-F("7.5")*q
                loss = q*F(".5")
                candidates = []
                for a, false in product([b, 1-b], repeat=2):
                    cells = [(a, false), (1-a, 1-false)]
                    candidates.append(sum(max(0, p*k*gain-(1-p)*z*loss) for k,z in cells))
                upper += max(candidates)
            self.assertEqual(upper, expected)

    def test_unread_grid(self):
        step, p = F(1, 10000), F(".8")
        for q, weight in zip(Q, WEIGHTS):
            needed = 4*q/(1-q)-5
            max_w = weight - needed - step
            for eff, lam in [(0, 3), (F(".5"), F("3.6"))]:
                best = []
                for tick in range(int(max_w/step)+2):
                    w = tick*step
                    pool = 5-w-step+weight
                    high = q*(9-w-step+weight)
                    if pool <= high:
                        continue
                    unchanged = q*(9-w-step)
                    fee = (-(-unchanged//step)-1)*step
                    self.assertTrue(0 < unchanged-fee <= step)
                    money = 5-w-step-fee
                    self.assertLessEqual(money-(unchanged-fee), -F(".4"))
                    best.append(fee+(w-2+lam)*(p+(1-p)*q))
                self.assertGreater(max(best), max(q*(7+eff+lam), p*(3+weight+lam)))

    def test_reserved_menu(self):
        v = [q*b for q, b in zip(Q, WEIGHTS)]
        self.assertEqual(v, [F(".612"), F("1.05")])
        returns = [q*F("10.6") for q in Q]
        returns[1] += Q[1]*F(".5")
        for p, optimum in [(F(".8"), F(1)), (F(".9"), 1-v[0]/v[1])]:
            # Vertices of the two squares cut along the outside rent line.
            points = list(product([0, 1], repeat=2)) + [(1, 1-v[0]/v[1])]
            def value(point):
                receipt = sum(a*s for a,s in zip(point, returns))
                rent = max(v[1], sum(a*b for a,b in zip(point, v)))
                return (1-p)*receipt - p*rent
            self.assertEqual(max(points, key=value), (1, optimum))
            if p == F(".9"):
                self.assertEqual(value((1, optimum))-value((1, 1)), F(10251, 70000))

    def test_four_fit_types(self):
        v = [q*b for q, b in zip(Q, WEIGHTS)]
        s = [q*F("10.6") for q in Q]
        boundary = 1/(1+s[0]/v[0]+s[1]/v[1])
        self.assertEqual(boundary, F(238, 4213))
        for empty in [F(".04"), boundary, F(".08")]:
            one, both = F(".2")-empty, F(".6")+empty
            slope = both
            for rent, sale in zip(v, s):
                self.assertGreater(one*sale, both*rent)
                loss = empty*sale/rent-one
                self.assertGreater(loss, 0)
                slope -= loss
            self.assertEqual(slope > 0, empty < boundary)
            self.assertEqual(slope == 0, empty == boundary)
            # Evaluate each type's choice in the implementing menu.
            h = v[0] if slope > 0 else 0
            saved_rent = 0
            for flags in product([0, 1], repeat=2):
                prior = [empty, one, both][sum(flags)]
                standard = sum(active*rent for active, rent in zip(flags, v))
                full = standard-h
                spare = sum(active*(rent-h) for active, rent in zip(flags, v))
                selected = full if any(flags) else spare
                self.assertEqual(selected, max(0, spare, full))
                saved_rent += prior*(standard-selected)
            sacrificed = empty*sum(sale*h/rent for sale, rent in zip(s, v))
            self.assertEqual(saved_rent-sacrificed, slope*h)
            if h > 0:
                lost = empty*sum(7*q*h/rent for q, rent in zip(Q, v))
                self.assertEqual(lost, F(".27"))


class StrictDraws(unittest.TestCase):
    def test_incentives_and_price_draws(self):
        tick = F(1, 100000)
        baseline = (*Q, F(13, 40))
        rents = {}
        for slots in range(1, 81):
            counts = [min(j for j in range(slots + 1) if F(j, slots) > t)
                      for t in baseline]
            gains = [F(0)] * 4
            for j in range(slots):
                for i, q in enumerate(Q):
                    price = (F("5.97"), F("5.98"))[i] - (j < counts[i])*tick
                    bill = (F("2.43"), F("2.52"))[i]
                    payment = 1 + (i == 0 and j < counts[2])*tick
                    self.assertLess(price, 6)
                    gains[i] += 6+4*q-price-bill-q*tick
                    gains[2] += payment-1
                    gains[3] += price+bill-2-payment-7*q+q*tick
            gains[2] -= slots*baseline[2]*tick
            gains[3] += slots*baseline[2]*tick
            self.assertEqual(sum(gains), slots*F("2.325"))
            for gain in gains[:3]:
                self.assertGreater(gain, 0)
                self.assertLessEqual(gain, tick)
            rents[slots] = sum(gains[:3])/(slots*tick)
            self.assertLess(sum(gains[:3]), F(".375"))
            if slots % 2 == 0:
                self.assertLessEqual(rents[slots], rents[slots//2])
        self.assertEqual([rents[k] for k in [1, 3, 4, 40]],
                         [F("1.45"), F(7, 60), F(".45"), F(".075")])


class UnusedStream(unittest.TestCase):
    def test_royalties_with_and_without_fallback(self):
        for q, t, b in product(Q, (F("6.1"), 8, 9, F("9.5"), F("9.99")), WEIGHTS):
            cap = 5-q*(t-6)/(1-q)+b
            if cap < 0:
                continue
            royalty = min(cap, 5+(1-q)*b)
            fee = max(0, q*(t-6)/(1-q)-q*b)
            gross = 5-royalty+b
            high = q*(t-1-royalty+b)
            self.assertGreaterEqual(gross, high)
            self.assertEqual(gross - fee, q*b)  # Independent command on refusal.
            self.assertEqual(fee + royalty - 2, 3+(1-q)*b)
            self.assertLessEqual(fee, 7)

    def test_billing_regions(self):
        # Include every threshold, an interior point between consecutive
        # thresholds, and both one-sided limits via the neighboring cells.
        pts = {F(9), F(10)}
        for q, top in zip(Q, [102, 168]):
            pts.update(6+(5+F(i, 100))*(1-q)/q for i in range(top+1))
            pts.update(6+i*LOT/q for i in range(29))
        pts = sorted(t for t in pts if 9 <= t <= 10)
        cases = pts[1:-1]+[(u+v)/2 for u, v in zip(pts, pts[1:])]
        for t in cases:
            bounds = [min(i for i in range(n+1) if (5+F(i, 100))*(1-q) >= q*(t-6))
                      for q, n in zip(Q, [102, 168])]
            e = min((-16*i-15*j) % 360 for i in range(bounds[0], 103)
                    for j in range(bounds[1], 169))
            expected = (0 if t <= F(149, 15) else
                        bounds[1]-152 if t <= F(299, 30) else 168)
            self.assertEqual(e, expected, t)
            rent = sum((q*(t-6)) % LOT for q in Q)
            self.assertLess(rent + F(e, 4000) + F(".16"), F(".36"), t)

    def test_docking_before_backup_investment(self):
        charges = [q*F("3.5")//LOT*LOT for q in Q]
        g = [a-b-F(".20") for a, b in zip(bills(0), charges)]
        self.assertEqual(g, [F(".07"), F(".07")])
        loss = F("10.578")-(6+sum(charges)-F(".16"))
        self.assertLess(F(".40")+min(g), loss)
        self.assertGreater(F(".40")+sum(g), loss)
        self.assertTrue(1-F(".012") < F(".99") < 1)
