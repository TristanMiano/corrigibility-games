"""Exact checks of continuing customer claims, E15 notes 839–848."""

from fractions import Fraction as F
from itertools import product
import unittest


D = F(1, 2)


def geometric(n):
    return sum(D**j for j in range(n))


def weighted(n):
    return sum((1+j)*D**j for j in range(n))


def carry_value(current, installed, n):
    """(194) with centered future signs."""
    return (geometric(n)*current**2+weighted(n)
            -geometric(n)*(installed-current)**2)/2


def history(initial, signs, known=False, counter=False):
    """Return product, transfers and a pre-review record, for one realization."""
    v = initial
    result = []
    for t, u in enumerate(signs):
        forecast = u if known else 0
        bargaining = v-forecast
        new = bargaining+u
        price = geometric(len(signs)-t)
        if counter:
            price -= max(0, price/2-F(1, 4))
        result.append((v, bargaining, new, price))
        v = new
    return result


class ExactSignTree(unittest.TestCase):
    def test_long_lived_consent_earlier_loss_and_forecast(self):
        for known, counter, expected, loss_count in (
                (False, False, F(13, 8), 2),
                (True, False, F(13, 4), 0),
                (False, True, F(15, 32), None)):
            realized = []
            for signs in product((-1, 1), repeat=4):
                path = history(F(1), signs, known, counter)
                score = sum(D**i*(s-(x-1)**2/2)
                            for i, (_, _, x, s) in enumerate(path))
                realized.append(score)
                if known:
                    self.assertEqual(score, F(13, 4))
                    self.assertTrue(all(x == v for v, _, x, _ in path))
                if signs == (-1,)*4 and not (known or counter):
                    self.assertEqual([x for _, _, x, _ in path], [0, -1, -2, -3])
                    self.assertEqual(score, F(-3, 8))
                for i, (v, w, new, price) in enumerate(path):
                    n = 4-i
                    self.assertEqual(new-w, signs[i])
                    gain = price-geometric(n)/2
                    self.assertEqual(gain, F(1, 4) if counter else geometric(n)/2)
                    self.assertEqual(w, v-signs[i] if known else v)
            self.assertEqual(sum(realized)/16, expected)
            if loss_count is not None:
                self.assertEqual(sum(s < 0 for s in realized), loss_count)

    def test_alternative_orders_and_next_criteria(self):
        for n in range(1, 5):
            for w in map(F, range(-2, 3)):
                for u in map(F, (-1, 1)):
                    q = w+u
                    withdraw = w*w/2+D*carry_value(w, w, n-1)
                    offer = q*q/2+D*carry_value(q, q, n-1)-u*w*geometric(n)
                    self.assertEqual(offer-withdraw, geometric(n)/2)
                    for x, z in product(map(F, range(-4, 5)), repeat=2):
                        # The largest affordable transfer for this alternative.
                        s = u*(x+D*geometric(n-1)*z-w*geometric(n))
                        old = w*x-x*x/2+s+D*carry_value(w, z, n-1)
                        self.assertEqual(offer-old, (x-q)**2/2
                                         + D*geometric(n-1)*(z-q)**2/2)

    def test_forecast_induces_private_preparation(self):
        for v in map(F, (-2, 0, 2)):
            for mean in (F(-1), F(0), F(3, 5), F(1)):
                for n in (1, 3):
                    t = geometric(n)
                    future_constant = weighted(n)/2
                    for w in map(F, range(-4, 5)):
                        value = t*w*w/2+future_constant+(v-w)*t*(w+mean)
                        best = t*(v*v+mean**2)/2+future_constant
                        self.assertEqual(best-value, t*(w-v+mean)**2/2)

    def test_provider_loss_and_consumer_work(self):
        # (197)-(199) one new binary forecast, for every quality in the grid.
        for n, k in product((1, 4, 8), range(11)):
            t = geometric(n)
            r = F(k, 10)
            initial = F(-1)
            drift = owner = client = 0
            for sign, signal in product((-1, 1), repeat=2):
                prob = (1+r*sign*signal)/4
                w = initial-r*signal
                z = w+sign
                drift += prob*(z-initial)**2
                owner += prob*(t-t*(z-initial)**2/2)
                client += prob*(sign*t*z-t)
            self.assertEqual(drift, 1-r**2)
            self.assertEqual(owner-t/2, t*r*r/2)
            self.assertEqual(client, -t*r*r)

    def test_permanent_record_actual_receipt(self):
        # (209)-(210) deterministic orders then one random next arrival.
        d = D
        t = 1+d
        for kappa, unit in ((1, F(1, 4)), (D, F(1))):
            for sign, new, now, later in product((-1, 1), (False, True),
                                                  range(-4, 5), range(-4, 5)):
                err, shift = unit*now, unit*later
                x = sign*new+err
                q = sign*new+shift
                price = sign*(x+d*q)
                if (price > 0) != new:
                    continue
                penalty = lambda a: kappa*abs(a)+a*a/2
                self.assertLessEqual(price-penalty(err)-d*penalty(shift), t)
        # Profitable overdelivery when granularity becomes finer.
        kappa = F(7, 8)
        h = F(1, 8)
        self.assertGreater((1-kappa)*h-h*h/2, 0)
        self.assertLess((1-kappa)-D, 0)

    def test_one_free_restart(self):
        # Compare (211) with payments and actual work on all continuation trees.
        for n, v, w in product(range(1, 5), map(F, (-2, 0, 2)), map(F, range(-3, 4))):
            values = []
            for signs in product((-1, 1), repeat=n):
                service = history(w, signs)
                values.append(sum(D**i*(v*x-x*x/2+s)
                                  for i, (_, _, x, s) in enumerate(service)))
            self.assertEqual(sum(values)/2**n, carry_value(v, w, n))
