"""Early choice. Run python3 -m unittest discover -s tests -p 'test_r0013*.py'."""

from fractions import Fraction as F
import unittest

I, A, C, K, D = map(F, (".11", ".0196", ".01", ".10", ".65"))


def surplus(k):
    return max(0, 1-k)**2 / 2


def search_cost(u):
    return I*u + A*u**2/2


def effort(p, k):
    v = p*surplus(min(k, D))
    return max(F(0), min(F(1), (v-I)/A))


def returns(p, k):
    """Use the two proposal rights separately, then average over job values."""
    u = effort(p, k)
    t = min(k, D)
    owner_proposes = (1-t**2)/2 - (D*(1-t) if k > D else 0)
    worker_proposes = (k if k <= D else 0)*(1-t)
    product = u*((1-p)*owner_proposes+p*worker_proposes)
    changes = u*(1-t) if k <= D else F(0)
    holder = product-k*changes
    worker = p*u*surplus(t)-search_cost(u)
    return product, holder, worker, changes


def launch(p, k, g=F(0), capacity=F(0)):
    a, w, b, changes = returns(p, k)
    payment = max(0, g-b)
    if payment > capacity:
        return None
    return (w if k == K else a-K-C)-payment


class Preparation(unittest.TestCase):
    def test_same_capacity(self):
        for p, k, u, rate, value in [
            (F(".25"), F(0), F(75, 98), F(75, 98), F(225, 784)-K-C),
            (F(".32"), K, F(1), F(".9"), F(".2754")),
            (F(".72"), F(".4"), F(1), F(".6"), F(".1804")),
        ]:
            with self.subTest(p=p):
                self.assertEqual(effort(p, k), u)
                self.assertEqual(returns(p, k)[-1], rate)
                self.assertEqual(launch(p, k), value)
                self.assertGreater(returns(p, k)[2], 0)
                for n in range(201):
                    if (target := F(n, 200)) != k:
                        self.assertLess(launch(p, target), value)
        self.assertEqual(effort(F(".25"), K), 0)
        self.assertEqual(launch(F(".72"), K), F(".1134"))

    def test_effort_and_surplus(self):
        for p in [F(".25"), F(".32"), F(".72"), F(".99")]:
            for k in map(F, ("0", ".02", ".1", ".4", ".65", ".90")):
                u = effort(p, k)
                v = p*surplus(min(k, D))
                a, w, b, changes = returns(p, k)
                self.assertEqual(w, (1-p)*u*surplus(min(k, D)))
                self.assertEqual(a-w, k*changes)
                self.assertEqual(b, u*v-search_cost(u))
                for alt in map(F, ("0", ".3", ".75", ".8", "1")):
                    self.assertGreaterEqual(b, alt*v-search_cost(alt))

    def test_uniform_hazard_peak(self):
        # Constant elasticity in 618, interior and endpoint solutions.
        for p, alpha in [(F(1, 4), 1), (F(3, 4), 1), (F(3, 4), 2)]:
            b = max(F(0), p-alpha*(1-p))
            k = b/(1+2*alpha+b)

            def product(t):
                return (p*surplus(t))**alpha*((1-p)*surplus(t)+t*(1-t))

            for j in range(201):
                self.assertGreaterEqual(product(k), product(F(j, 200)))
            if k > 0:
                self.assertEqual(p-k/(1-k)-alpha*(1-p+2*k/(1-k)), 0)

    def test_material_recovery(self):
        # Doubled units of divisible material and 18 units of work/time.
        best = max(F(x+y, 2) for x in range(25) for y in range(17)
                   if x+2*y <= 36)
        self.assertEqual(best, 15)
        self.assertLess(best/2, 12-2-1)

    def test_peace_and_amendment(self):
        p = F(".72")
        for g, k, value in [
            (F(".0566"), F(".30"), F(".1686")),
            (F(".1718"), K, F(".1134")),
            (F(".2051"), F(".05"), F(".06385")),
            (F(".2402"), F(0), F(".03")),
        ]:
            with self.subTest(g=g):
                self.assertEqual(returns(p, k)[2], g)
                self.assertEqual(launch(p, k, g), value)
                for target in (F(i, 200) for i in range(201)):
                    other = launch(p, target, g)
                    if other is not None and target != k:
                        self.assertLess(other, value)
        self.assertIsNone(launch(p, F(0), F(".241")))
        g = F(".2051")
        waiting = launch(p, K, g, F(".04"))
        self.assertEqual(waiting, F(".0801"))
        self.assertGreater(waiting-F(".01"), F(".06385"))
        self.assertLess(waiting-F(".02"), F(".06385"))
        self.assertEqual(launch(p, F(0), F(".28"), F(".04")), -F(".0098"))
