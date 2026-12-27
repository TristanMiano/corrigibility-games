"""Demand, authority and sharpness checks for 681–686."""

from fractions import Fraction as F
import unittest


M, Z, RELEASE, CAP = map(F, (".6", ".35", ".5", ".365"))


def effort(z):
    return max(F(0), min(F(1), (z-F(".1"))/F(".4")))


def value(z):
    u = effort(z)
    return u*(z-F(".1")-F(".2")*u)


def frontier(z):
    return effort(z)*(M-z)


def slope(ell, j, gamma):
    return (M+(gamma-1)*ell)/(j-ell)


def holder(z, ell, j, gamma, signed):
    paid = gamma*min(max(z, 0), ell)
    over = (slope(ell, j, gamma)-1)*max(z-ell, 0)
    short = gamma*max(0, -z) if signed else 0
    return M-z+paid-over-short


class Limits(unittest.TestCase):
    def test_price_bound(self):
        self.assertEqual(value(M), F(".30"))
        self.assertEqual(value(Z), F(".078125"))
        self.assertEqual(frontier(Z), F(".15625"))
        for f in (F(".152"), F(".16"), F(".19"), F(".20"), F(".22")):
            # Locate the maximizer of the stitched upper bound on a grid.
            def upper(z):
                return frontier(z)-max(0, value(M)-f-value(z))

            grid = [F(i, 1000) for i in range(701)]
            champion = max(grid, key=upper)
            self.assertGreaterEqual(value(champion+F(".001")), value(M)-f)
            self.assertLessEqual(value(champion-F(".001")), value(M)-f)
            self.assertGreaterEqual(champion, Z)
        # Bracket the founding participation boundary in (197).
        for z, ok in ((F(".391"), True), (F(".392"), False)):
            self.assertEqual(frontier(z) >= F(".152"), ok)
            self.assertTrue(F(".19") < value(M)-value(z) < F(".20"))

    def test_deterrence_and_demand(self):
        self.assertLess(value(CAP)-value(Z), F(".01"))
        low = 2*Z-CAP
        self.assertLess(slope(low, CAP, F("1.1")), 22)
        self.assertEqual(slope(Z, CAP, F("2.5")), 75)
        self.assertEqual(slope(F(".20"), Z, 4), 8)
        grid = [F(i, 200) for i in range(-100, 321)]
        for ell, j, g, signed in (
            (low, CAP, F("1.1"), True),
            (Z, CAP, F("2.5"), False),
            (F(".20"), Z, 4, False),
        ):
            def score(z):
                return holder(z, ell, j, g, signed)

            self.assertEqual(score(j), 0)
            self.assertEqual(max(grid, key=score), ell)
            bare = max(grid, key=lambda z: holder(z, ell, j, g, False))
            self.assertEqual(bare, -RELEASE if signed else ell)
            for z in grid:
                self.assertLessEqual(score(z), slope(ell, j, g)*(j-z))
        self.assertGreater(value(Z)-F(".01"), value(F(".20")))

    def test_receipts_after_refusal(self):
        h = F(2, 15)
        u = effort((M-h)/2)
        scaled_y = F("1.28")*(M-h)/F(".50")
        self.assertEqual(u, F(1, 3))
        self.assertLess(u*scaled_y/2, F(".20"))
        self.assertEqual(effort(Z)/2, F(".3125"))
        self.assertEqual(effort(F(".10")), 0)

    def test_usage_losses(self):
        self.assertEqual(value(Z+F(".08"))-value(Z), F(".058"))
        delta = F(".0005")
        self.assertEqual(F(1, 12)-100*delta, F(1, 30))
        self.assertGreater(F(1, 12)-14*delta, F(".076"))
        # Original participation and response test against the lower bound.
        for i in range(0, 121):
            v = F(i, 200)
            for j in range(i, 121, 4):
                z, u = F(j, 200), effort(v)
                loss = frontier(Z)-u*(M-z)
                if loss*14 >= F(1, 12):
                    continue
                for k in range(121):
                    d = F(k, 200)
                    if d and value(min(M, d+F(".08")))-F(".01") > value(z):
                        continue
                    self.assertLessEqual(d, z-F(".06"))
                    for s in map(F, ("0", ".001", ".05")):
                        q = max(0, (u*(z-d)-s)/(M-d))
                        self.assertGreaterEqual(q, F(1, 12)-14*(loss+F(".6")*s))

    def test_strict_purchase(self):
        ell, top = F(".20"), F(".375")
        bids = [F(i, 20) for i in range(-10, 33)]

        def payoff(z):
            return holder(z, ell, top, 4, False)

        self.assertEqual(max(bids, key=payoff), ell)
        self.assertEqual([z for z in bids if z >= Z and payoff(z) >= 0], [Z])
        self.assertEqual(payoff(Z), F(6, 35))
        self.assertEqual(slope(ell, top, 4), 1+F(41, 7))
        gain = F(9, 25)*(M-Z)
        byproduct = gain*F(64, 9)
        self.assertEqual(1+gain+byproduct/4+RELEASE+Z, F("2.1"))
        self.assertEqual(1+effort(Z)*gain, F("1.05625"))
        self.assertEqual(effort(Z)*byproduct, F(".4"))
        self.assertEqual(value(F(".55"))-F(".01"), F(".24"))
