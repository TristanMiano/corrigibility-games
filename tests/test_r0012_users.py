"""E13 informed users, 605–616. Run python3 -m unittest discover -s tests -p 'test_r0012*.py'."""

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


S = tuple(F("7.5")*q-3 for q in Q)
T = (S[0]+F(".2"), S[1])
D = tuple(F("4.65")*v/(F("4.65")+r) for v, r in zip(C, R))
H = tuple(q+F("2.95")*q/r for q, r in zip(Q, R))
TAU = (F(".79"), F(".75"))
M = tuple(t/h for t, h in zip(TAU, H))


def ordinary(i, coverage):
    eta = (F("2.95")*Q[i]-R[i]*(coverage-Q[i]))/(F("4.65")+R[i])
    return eta, coverage-Q[i]+eta


def price(dual):
    return sum(x*h-c*(h-q) for x, h, c, q in zip(dual, H, C, Q))


class CommercialPrices(unittest.TestCase):
    def test_opposing_odds(self):
        for q, beta in zip(Q, [F(1), F(5, 3)]):
            self.assertEqual((5+beta)/4, q/(1-q))
            self.assertGreater(q/(1-q), F(11, 8))
            self.assertLess(3+beta, F("7.5")*q)
            self.assertGreater(7+beta, (F("11.5")+beta)*q)
            for weight in [0, beta/2, beta]:
                best = max(5+weight, q*(9+weight))
                credit = F(".01")*q
                self.assertEqual(best, credit+q*(F("8.99")+weight))
                self.assertLess(credit+F("4.99")+weight, best)

    def test_credit_at_each_order(self):
        self.assertEqual(D, (F(155, 142), F(1767, 1358)))
        self.assertEqual(H, (F(179, 200), F(577, 640)))
        self.assertEqual(M, (F(158, 179), F(480, 577)))
        for i in range(2):
            for v in [D[i], T[i]]:
                self.assertLess(v, C[i])
                self.assertLessEqual((C[i]-v)*F("4.65")/R[i], v)
                self.assertGreater(v*H[i]-C[i]*(H[i]-Q[i]), 0)
            for g in [TAU[i], TAU[i]/M[0], H[i]]:
                loss, low = ordinary(i, g)
                self.assertTrue(0 <= loss <= F(5, 56))
                self.assertTrue(0 <= low <= F(".295"))
                self.assertEqual(R[i]*low, F("2.95")*Q[i]-F("4.65")*loss)
                self.assertEqual(D[i]*g-C[i]*low, D[i]*H[i]-C[i]*(H[i]-Q[i]))
                self.assertGreater(TAU[i]/g*R[i]*low, F("1.42"))

    def test_implementation_envelope(self):
        za, zb, zc = map(price, [T, [T[0], D[1]], D])
        self.assertEqual((za, zb, zc), (F(365979, 256000), F(734211, 679000), F(207009, 385672)))
        vd = F(29791, 19880)
        m1, m2 = M
        rho = F(".001")
        zd = zc+rho/(1-m1)
        self.assertTrue(za > zb > zd > zc > 0)
        attempt = (TAU[0]-m2*H[0])/F(".8")
        self.assertEqual(attempt, F(2623, 46160))
        self.assertLess(attempt+m2, 1)
        u = F("2.80")-sum(t*v for t, v in zip(TAU, T))
        self.assertEqual(u, F(1531, 8000))
        self.assertEqual(F("2.8")-sum(t*s for t, s in zip(TAU, S))-F(".16"), u-F(".002"))
        b = F("2.80")-m2*zb-F("1.36")*attempt-sum(c*m2*(h-q) for c, h, q in zip(C, H, Q))
        self.assertEqual(b, F(163339, 339500))
        self.assertEqual(b+m2*(zb-za), u)
        self.assertEqual(b, vd-zc+m1*(zc-zb))
        self.assertEqual(vd-zc+m1*(zc-zd)-rho, vd-zd)
        self.assertEqual(vd, F("2.80")-sum(c*ordinary(i, t)[1] for i, (c, t) in enumerate(zip(C, TAU))))

    def test_booking_support(self):
        for g in [F(0), F(".008")/F(".95"), F(".01"), F(6, 475)]:
            d = F(".2")+g/F(".8")
            self.assertLessEqual(F(".144")+F(".95")*g, F(".16"))
            self.assertLessEqual(price(T)+H[0]*g/F(".8"), F("1.444"))
            w = max(g/F(".8"), (g-F(".008"))/F(".04"))
            for f in [d, w]:
                paid = F(".8")*f-g
                self.assertGreaterEqual(paid, max(0, F(".8")*f-F(".06")))
                signal = max(0, F(".76")*f-F(".003"))+max(0, F(".04")*f-F(".057"))
                self.assertGreaterEqual(paid, signal-F(".005"))
            self.assertGreaterEqual(F(".002")+F(".0125")*g-F(".01")*w, F(".001"))

    def test_archive_allowance(self):
        q = Q[1]
        cap = (1-q)*q*ARCHIVE/4
        delta = q-F(11, 19)
        self.assertLess(9*delta, 9*q-5)
        y0 = cap/delta
        y1 = y0+F(".096")/(9*q-5)
        self.assertEqual((y0, y1), (F(57, 896), F(121641, 560000)))
        grant = F(".18050")+PAIR*TAU[1]+ARCHIVE*TAU[0]
        self.assertEqual(grant, F(".52"))
        m = (small(F("1.40"))[2]-grant)/2
        self.assertEqual(m, F(95350777, 150722000))
        self.assertGreater(TAU[1]-m-(1-m)*y0, F(".094"))
        self.assertGreater(TAU[1]-m-(1-m)*y1, F(".03757"))
        new = m+F(79, 160)*F(".09")
        self.assertGreater(TAU[1]-new-(1-new)*y1, 0)


class StrictPrices(unittest.TestCase):
    def test_discretionary_allocation(self):
        tick = F(1, 100000)
        for i, (q, beta) in enumerate(zip(Q, (F("1.02"), F("1.68")))):
            pool = 5-tick+beta
            self.assertGreater(pool-q*beta-q*(9-tick), tick)
            self.assertGreater(pool-q*(9-tick+beta), 0)
            self.assertGreater(7-tick+beta-q*(F("11.5")-tick+beta),
                               (F(".507"), F(".442"))[i])
            self.assertGreater(F(".8")*(4*q+tick*(1-q)), F("1.4"))
            self.assertGreater(S[i]-(1-q)*beta, 1)
        self.assertLess(2*tick, F(".20")*F(".001")*F(".30"))
        net = F("2.64")-F(".8")*sum(s+(1-q)*tick for s, q in zip(S, Q))-2*tick
        self.assertGreater(net, F(".0899"))

    def test_strict_mixture_bound(self):
        tick = F(1, 100000)
        self.assertGreater(14*F(7, 152), F(".6225"))
        self.assertLess(F("6.68")/F("10.68")-Q[1], F(".0005"))
        self.assertLess((F(".096")+14*tick/16)/F(".6225"), F(".155"))
        m = (F(29791, 19880)+3*tick-F(".0899")-F(".12"))/F("1.88")
        self.assertGreater(F(".75")-m-F(".155")*(1-m)-4*tick, F(".01574"))

    def test_strict_direct_orders(self):
        for tick in [F(1, 100000), F(1, 10**9)]:
            cash = F("2.80")-F(".20")-tick
            for i in [0, 1]:
                q, r = Q[i], R[i]
                eta, mass = ordinary(i, TAU[i]+tick)
                l = mass/(1-q)
                self.assertTrue(0 < eta < q and 0 < l < 1)
                high = (F("2.95")+tick)-F("4.65")*eta/q
                self.assertEqual(high, 4*l+tick)
                self.assertGreater(high, (4+tick)*l)
                self.assertGreater(high*q+tick*mass, F("1.42"))
                cash += F("1.05")*(q-eta)+F("1.70")*eta-F("7.5")*q
                cash += (q-eta+mass)*(F("3.5")-3*tick)+eta*(F("7.5")-3*tick)
            self.assertGreater(cash, F(29791, 19880)-F(".20")-10*tick)
        coeff = [d+F("3.5")-F("7.5")*q+F(".001")*c for d, q, c in zip(D, Q, C)]
        self.assertTrue(min(coeff) > 0 and sum(coeff) < F(".212"))
        self.assertGreater(price(D)-F(".2")-sum(coeff)-F(".00002"), F(".12"))

    def test_cost_weighted_service_bound(self):
        tick = F(".00001")
        slopes = (F(".038"), F(".011"))
        residual = (F(".00003"), F(".000014"))
        for i, phi in enumerate((F(".0008"), F(".0005"))):
            q = Q[i]
            gap = q-F(11, 19)
            self.assertLessEqual(phi/gap, slopes[i])
            self.assertLessEqual(tick/16/gap, residual[i])
            service = (F(".8")+residual[i])/(1-slopes[i])
            self.assertLess(service, [F(".833"), F(".81")][i])
            self.assertGreaterEqual(S[i]-C[i]*phi-slopes[i]/2, [F("1.478"), F("1.68")][i])
        self.assertLess(2*tick+sum(residual)/2, F(".00005"))
        self.assertLess((F(".096")+20*tick/16)/F(".39"), F(".247"))
        self.assertLess(F(".172")*F(".247")+F(".67")*F(".155"), F(".147"))
        self.assertLess(F(".172")*F(".833")+F(".67")*F(".012"), F(".152"))
        for nu, cost, lower in [
            (F("1.88"), F(49869, 32000), F(327, 20000)),
            (F("1.90"), F(25223, 16000), F(1827, 22000)),
            (F("2.35"), F(126857, 64000), F(".531")),
        ]:
            self.assertEqual(price((F("1.65"), nu)), cost)
            base = F("2.80")-F("1.65")*TAU[0]-nu*TAU[1]+F(".00013")
            self.assertEqual((F(".0899")-base)/(nu-F("1.68")), lower)
        self.assertLess(F(".00005")+13*tick, F(".00020"))
        self.assertGreater(price(D)-F(".00020"), F(".53654"))

    def test_sealed_refund(self):
        tick = F(".00001")
        payment = 2*tick
        worst = F(".0899")-payment-F(".02")
        self.assertEqual(worst, F(".06988"))
        self.assertGreater((worst+F(".266")-F(".00013"))/F(".67"), F(".501"))
        best = F(".09")+3*tick
        self.assertLess(best, F(".10"))
        self.assertLess(F(29791, 19880)+3*tick-2, 0)
        self.assertGreater(F(29791, 19880)-F(".20")-10*tick, best)
        for q in Q:
            self.assertTrue(0 < q*tick < tick)
            self.assertGreater(8-F("1.40")+2*tick, F("5.55"))
            self.assertLess(4-F("1.40")+2*tick, F("5.55"))

    def test_two_sided_refund_support(self):
        tick = F(".00001")
        for q in Q:
            self.assertLess(tick*(1+F(".8")+F(".2")*q), 2*tick)
        for cost, z in [(F(".02")+2*tick, F(1266839, 640000)),
                        (F(".02077"), F(126857, 64000))]:
            nu = 4*(F(".56673")+cost)
            self.assertEqual(price([F("1.65"), nu]), z)
            self.assertGreater(z, F(29791, 19880)+3*tick)
            income = F("2.80")-F("1.65")*TAU[0]-nu*TAU[1]+F(".00013")
            self.assertEqual(F(".0899")-cost-income, (nu-F("1.68"))/2)
