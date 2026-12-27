"""Private local alternatives and all six approvals. Exact spot checks of 605–607."""

from fractions import Fraction as F
import unittest

Q = (F(".6"), F(".625"))
MINIMUM = (F(".19"), F(".125"))
R = tuple(4*q/(1-q) for q in Q)
C = tuple(r-F("3.5") for r in R)
Z1, Z2 = F("10.65"), F(341, 30)
PAIR, ARCHIVE = F(".40"), F(".05")
FIRST, NEXT = F(47, 7070), F(110706, 274525)
G = (F(2251, 11050), F(151, 3410))


def value(b, x, y, joint, union):
    return 2*b+PAIR*joint+ARCHIVE*union-C[0]*x-C[1]*y


def small(b):
    second = (F(1, 6)+Q[1]*b)/Z2
    first = (F(".014")+Q[0]*b)/(Z1+PAIR)
    if b <= NEXT:
        first = max(F(0), (-F(".01")+Q[0]*b+PAIR*second)/Z1)
    x, y = MINIMUM[0]+first, MINIMUM[1]+second
    j = min(F(".375")+x+y, F(".75"))
    return first, second, value(b, x, y, j, F("1.54")-j)


def large(b, reservation):
    k = (Z1+PAIR, Z2)
    w1, w2 = (F(".014")+Q[0]*b)/k[0], (F(1, 6)+Q[1]*b)/k[1]
    l1, l2 = [(b+v)/r-m for v, r, m in zip(reservation, R, MINIMUM)]
    h1, h2 = k[0]*(l1-w1)/4, k[1]*(l2-w2)/(4+ARCHIVE)
    w = min(max(F(0), h2), max(F(".04"), (h1+F(".04"))/F("1.10")))
    u = max(F(0), w-F(".04"), h1-w/10), max(w, h2)
    d = w1+(4*u[0]+PAIR*w)/k[0], w2+(4+ARCHIVE)*u[1]/k[1]
    x, y = MINIMUM[0]+d[0], MINIMUM[1]+d[1]
    j = F(".75")+w
    v = value(b, x, y, j, F("1.54")+sum(u)-j)
    return w, u, d, v


class InformedOffice(unittest.TestCase):
    def test_two_deficits(self):
        self.assertEqual(sum(v*m for v, m in zip(C, MINIMUM))-PAIR-ARCHIVE, F(101, 240))
        w, z, v = small(0)
        self.assertEqual((w, z, v), (0, F(5, 341), -F(202429, 341000)))
        self.assertEqual(F(5309, 3410)+PAIR*(F(".50")+z)/Q[0], F("1.90"))
        self.assertEqual((F("1.60")*(Q[1]-z)-F("3.10")*z)/Q[1], F(508, 341))

    def test_advance_thresholds(self):
        self.assertEqual(small(FIRST)[0], 0)
        self.assertEqual(sum(small(NEXT)[:2]), F(".06"))
        for b, cost in [
            (F(28704498, 83264425), 0),
            (F(55837438, 127370125), F(".16")),
            (F(156821178, 127370125), F("1.50")),
            (F(159835618, 127370125), F("1.54")),
        ]:
            self.assertEqual(small(b)[2], cost)
        self.assertEqual(small(F("1.4"))[2], F(134538497, 75361000))

    def test_small_profiles(self):
        for b in [0, FIRST, NEXT, F("1.40")]:
            d1, d2, v = small(b)
            x, y = MINIMUM[0]+d1, MINIMUM[1]+d2
            ll = max(F(0), d1+d2-F(".06"))
            self.assertTrue(0 <= ll <= F(".15"))
            self.assertTrue(0 <= x-ll <= F(".25")-d2)
            self.assertTrue(0 <= y-ll <= F(".225")-d1)
            j = F(".375")+x+y-ll
            k1 = (F("1.55")+b)*Q[0]-F("4.65")*d1+PAIR*(j-x)-R[0]*x
            k2 = (F("1.60")+b)*Q[1]-F("4.70")*d2-R[1]*y
            self.assertTrue(-F(".007")*Q[0] <= k1 <= 0)
            self.assertEqual(k2, 0)
            self.assertGreaterEqual(R[0]*x-b, G[0])
            self.assertGreaterEqual(R[1]*y-b, G[1])

    def check_rows(self, b, old):
        w, u, d, v = large(b, old)
        x, y = MINIMUM[0]+d[0], MINIMUM[1]+d[1]
        s1, s2 = F(".04")+u[0]-w, u[1]-w
        ll = F(".10")+(F(41, 650)*(b-F("1.40")) if old == G else 0)
        j = F(".75")+w
        self.assertTrue(0 <= j-x-y+ll <= F(".375")-s2)
        self.assertTrue(0 <= y-ll <= F(".225")-s1)
        self.assertTrue(0 <= x-ll <= F(".25"))
        self.assertTrue(0 <= ll <= F(".15"))
        self.assertGreaterEqual(min(s1, s2), 0)
        amounts = (x, y)
        extra = (PAIR*(j-x), ARCHIVE*(Q[1]-d[1]+u[1]))
        cash = F(0)
        for i, q in enumerate(Q):
            self.assertTrue(0 <= u[i] <= d[i] <= q)
            gain = R[i]*amounts[i]
            self.assertGreaterEqual(gain-b, old[i])
            self.assertEqual(gain, (F("1.55")+b)*q-F("4.65")*d[i]+4*u[i]+extra[i])
            cash += b + (q-d[i])*(F("2.45")-b)+d[i]*(F("3.10")-b)
            cash += F("3.5")*(amounts[i]+q-d[i]+u[i])-F("7.5")*(q-d[i]+u[i])
        cash += PAIR*x+ARCHIVE*(y+s1)
        self.assertEqual(v, cash)
        return v

    def test_initial_veto(self):
        for b in [F("1.40"), F(635, 432), F(3499, 2160), F(12777, 7450), F("2.05")]:
            self.check_rows(b, (0, 0))
        before = small(F("1.4"))[2]
        self.assertEqual(large(F("1.4"), (0, 0))[3], before)
        self.assertEqual(large(F("2.05"), (0, 0))[3]-before, F(10815187787, 12208482000))

    def test_signed_fallback(self):
        before = small(F("1.4"))[2]
        for x in [F(0), F(".4"), F(".65")]:
            b = F("1.40")+x
            w, u, d, v = large(b, G)
            self.assertEqual(w, F(4, 15)*x)
            self.assertEqual(u, (F(227, 800)*x, w))
            self.assertEqual(v-before, F(19667, 16000)*x)
            self.assertEqual(v, self.check_rows(b, G))
