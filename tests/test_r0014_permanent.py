"""Product, exceptional offer and inventory checks for E15, 806–816."""

from fractions import Fraction as F
import unittest


def norm_squared(values):
    return sum(x*x for x in values)


def sum_of_roots_exceeds(x, y, cutoff):
    """Exact comparison of sqrt(x)+sqrt(y) with positive cutoff."""
    residual = cutoff**2-x-y
    return residual < 0 or 4*x*y > residual**2


class ExceptionalOffer(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.d = F(3, 5), F(4, 5), F(1, 2)
        self.r, self.h, self.extra = F(3), F(24, 7), F(11, 3)
        self.k = self.r*self.a/(1-self.d*self.a)
        self.w = self.r*self.a**2/(1-self.d*self.a**2)
        self.base = 1+self.d*self.k
        self.m = self.r+self.d*self.k

    def test_current_and_earlier_approval_diverge(self):
        r, d, k, w = self.r, self.d, self.k, self.w
        self.assertEqual(self.b*self.m, self.h)
        self.assertEqual(w, F(54, 41))
        self.assertEqual(self.m**2-self.base**2, F(644, 49))
        u = F(1, 2)
        self.assertGreater(self.extra**2, self.m**2-self.base**2)
        self.assertGreater(self.extra, r)
        self.assertLess(self.extra**2, self.m**2*(1-u*u))
        self.assertEqual(r-1-(r+d*k)*(1-u), -F(1, 7))
        self.assertEqual(r-1-(r+d*w)*(1-u), F(7, 41))
        # An earlier supplier cannot count on the same receipts.
        m0 = r+d*self.base
        k0_squared = m0**2-self.h**2
        self.assertEqual(k0_squared, F(265, 49))
        self.assertGreater(k0_squared, (1+d*self.base)**2)
        self.assertLess(self.m**2-self.extra**2, self.base**2)
        # (58) with eta=1/2.
        eta = F(1, 2)
        self.assertGreater((self.extra-eta)**2, r*r-1)
        self.assertGreater(50*eta**2, 2*d*r*(r-1)/(1-d))

    def test_optimal_postponement_of_the_change(self):
        # Bracket the positive multiplier in (56) with exact signs.
        def sufficient(multiplier):
            c = multiplier**2
            e = c*(self.k/self.w)**2
            return sum_of_roots_exceeds(
                self.r**2*c/(1+c),
                (self.d*self.k)**2*e/(1+e),
                self.extra,
            )

        low, high = F(0), F(10)
        self.assertFalse(sufficient(low))
        self.assertTrue(sufficient(high))
        for _ in range(40):
            mid = (low+high)/2
            if sufficient(mid):
                high = mid
            else:
                low = mid
        # Check strict separation and a conservative gain over the
        # direct agreement evaluated by the same permanent objective.
        t_min_squared = 1/(1+high**2)
        u_min_squared = 1/(1+(high*self.k/self.w)**2)
        u_max_squared = 1/(1+(low*self.k/self.w)**2)
        self.assertGreater(t_min_squared, u_max_squared)
        self.assertTrue(sum_of_roots_exceeds(
            self.r**2*t_min_squared,
            (self.d*self.w)**2*u_min_squared,
            1+self.d*self.w+F(7, 41),
        ))

    def test_refusal_on_a_planned_tie(self):
        self.assertGreater(self.r*self.base/self.m, 1)
        self.assertEqual(self.r*F(1)/self.r, 1)


class LifetimeProduction(unittest.TestCase):
    def test_affine_stock_fallback(self):
        # For V equal to total discounted blue, compare every known
        # scheduled continuation to independent production from now on.
        r, a, discount = F(3), F(3, 5), F(1, 2)
        k = r*a/(1-discount*a)
        for n in range(12):
            actual = sum(discount**i*r*a**(i+1) for i in range(n))
            independent = actual+discount**n/(1-discount)
            self.assertEqual((k-independent)/discount**n,
                             a**n*k-1/(1-discount))
            self.assertEqual(independent > k, n >= 1)

    def test_all_truncations_and_errors(self):
        r, a, b, d = F(3), F(3, 5), F(4, 5), F(1, 20)
        t = 1/(1-d)
        k = r*a/(1-a*d)
        self.assertEqual(k, F(180, 97))
        self.assertEqual(b*(r+d*k), F(240, 97))
        q, e, lower, upper = d/a, r*d*t, F(1, 2), F(1)
        self.assertLess(e+upper*q, lower)
        self.assertLess(lower, upper)
        self.assertLess(upper, r-1)
        self.assertTrue(lower < F(3, 4) < upper-e)
        self.assertGreater(F(3, 4), q*upper)
        p, coefficients = (F(1),), (F(1),)
        prefix_sum = F(0)
        for n in range(1, 21):
            p = tuple(a*v for v in p)+(b,)
            coefficients += (b/a**n,)
            self.assertEqual(norm_squared(p), 1)
            self.assertEqual(coefficients, tuple(v/a**n for v in p))
            bn = d**(n-1)/a**n
            prefix_sum += bn*r
            # The target stock through n by two independent formulas.
            inventory = (k,)+tuple(d**i*r*b/(1-d*a) for i in range(n))
            value = sum(z*w for z, w in zip(coefficients, inventory))
            self.assertEqual(value, prefix_sum+d**n*k/a**n)
            self.assertTrue(0 <= prefix_sum+e*bn-value < bn*lower)
            self.assertGreater((r-1)*bn, bn*upper)
            if n > 1:
                # Earliest missed threshold freezes the later benefits.
                self.assertLess(bn*upper, F(3, 4)/a)
