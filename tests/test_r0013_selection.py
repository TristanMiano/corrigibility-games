"""Equal-equipment competition in 650–654.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest


P, I, A, BETA, BASE, WEAR = map(F, (".72", ".11", ".0196", ".9", ".25", ".4"))


def operating(t):
    y = 1-t
    v = P*y*y/2
    u = min(1, max(0, (v-I)/A))
    q = u*y
    physical = q*(t+(1-P)*y/2)
    return physical, q


def records(product, count):
    return BASE+product, 1-WEAR*count


def growth(entrant, mean, share):
    return share*entrant[0]/mean[0]+(1-share)*entrant[1]/mean[1]


def price(z, share):
    return (1-share)*WEAR*z[0]/(share*z[1])


def slope(t):
    y = 1-t
    return 1-F(".86")*y*(1+(F(".36")*y*y-I)/(F("1.08")*y*y-I))


def average(z1, z2, w):
    return tuple(w*a+(1-w)*b for a, b in zip(z1, z2))


ACTIVE = operating(F(".40"))
P_D, Q_D = operating(F(".42"))
ORDER = P_D-F(".42")*Q_D, F(0)
CROSS = (ACTIVE[0]-ORDER[0])/ACTIVE[1]


class Selection(unittest.TestCase):
    def test_exposed_and_supporting(self):
        for t in map(F, (".4", ".405", ".417", ".43", ".44")):
            z = records(*operating(t))
            x = slope(t)
            share = WEAR*z[0]/(WEAR*z[0]+x*z[1])
            self.assertEqual(price(z, share), x)
            for i in range(501):
                operating_pair = operating(F(i, 500))
                self.assertLessEqual(growth(records(*operating_pair), z, share), 1)
                # Even an immediate change to the best ongoing rule uses
                # resources that a birth pair already on the rule can save.
                primary, q = operating_pair
                switched = records(primary-(1-BETA)*F(".01"), q+1-BETA)
                self.assertLess(growth(switched, z, share), 1)

    def test_interior_and_boundary(self):
        w = F(".30")
        for t, sign in [(F(".4169"), True), (F(".4170"), False)]:
            z = records(*operating(t))
            self.assertEqual(price(z, w) > slope(t), sign)
            self.assertTrue(F(".367") < operating(t)[1] < F(".370"))
        for share, sign in [(F(".160"), True), (F(".161"), False)]:
            end = price(records(0, 0), share)
            # Compare end with 1-.86*sqrt(.22/.72).
            self.assertEqual((1-end)**2 < F(".86")**2*F(22, 72), sign)
        for share, sign in [(F(".388"), True), (F(".389"), False)]:
            self.assertEqual(price(records(*ACTIVE), share) > slope(F(".4")), sign)

    def test_coexistence(self):
        w = F(".3")
        left, right = records(*ORDER), records(*ACTIVE)
        self.assertGreater(growth(left, right, w), 1)
        self.assertGreater(growth(right, left, w), 1)
        k = (1-w)*WEAR/w
        q = (CROSS-k*left[0])/(CROSS*(k+WEAR))
        self.assertTrue(F(".309") < q < F(".310"))
        fraction = q/ACTIVE[1]
        z = average(right, left, fraction)
        self.assertTrue(F(".158") < (1-fraction)*Q_D < F(".160"))
        self.assertEqual(price(z, w), CROSS)
        for entrant in (left, right):
            self.assertEqual(growth(entrant, z, w), 1)
        for i in range(421):
            self.assertLessEqual(growth(records(*operating(F(i, 1000))), z, w), 1)

    def test_carrier_and_transmission(self):
        p, q = ACTIVE
        duration = 1/(1-BETA*(1-q))
        first_change = q*duration
        self.assertEqual(first_change, F(15, 16))
        q_once = (1-BETA)*first_change
        p_once = duration*((1-BETA)*p+BETA*q*ORDER[0])
        original = records(p_once, q_once)
        self.assertEqual(q_once, F(".09375"))
        self.assertEqual(original, average(records(*ACTIVE), records(*ORDER), F(5, 32)))
        share = WEAR*original[0]/(WEAR*original[0]+CROSS*original[1])
        for src in (original, records(*ACTIVE), records(*ORDER)):
            self.assertEqual(growth(src, original, share), 1)

        # Direct supply from retirement in each possible state.
        early = (1-BETA)*duration
        changed_now = early*q
        retired_unchanged = early*(1-q)
        expired = 1-early
        product = changed_now*(BASE+p/q)+retired_unchanged*BASE+expired*(BASE+ORDER[0])
        controller = changed_now*(1-WEAR)+retired_unchanged+expired
        self.assertEqual((product, controller), original)
        staying = retired_unchanged*growth(records(0, 0), original, share)
        self.assertLess(staying, 1/(16*F(".96")))
        self.assertNotEqual(changed_now*(BASE+p/q)+expired*(BASE+ORDER[0]),
                            first_change*product)
