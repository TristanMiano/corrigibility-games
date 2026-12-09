"""Rational interval proof for a cash-limited service in E11, notes 385-386.

Run python experiments/r0010_credit.py from the repository root.
No floating point sign tests or assumed interior solutions are used.
"""

from fractions import Fraction as F
from math import comb


class Polynomial(tuple):
    """Power coefficients, constant term first."""

    def __new__(cls, values):
        if isinstance(values, (int, F)):
            values = (values,)
        return super().__new__(cls, map(F, values))

    def __call__(self, x):
        result = F(0)
        for coefficient in reversed(self):
            result = result * x + coefficient
        return result

    def __add__(self, rhs):
        rhs = Polynomial(rhs)
        common = [F(0)] * max(len(self), len(rhs))
        for terms in (self, rhs):
            for i, value in enumerate(terms):
                common[i] += value
        return Polynomial(common)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial(-c for c in self)

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return (-self) + lhs

    def __mul__(self, rhs):
        rhs = Polynomial(rhs)
        out = [F(0)] * (len(self) + len(rhs) - 1)
        for i, x in enumerate(self):
            for j, y in enumerate(rhs):
                out[i + j] += x * y
        return Polynomial(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result = Polynomial(1)
        for _ in range(power):
            result *= self
        return result

    def derivative(self):
        return Polynomial(i * self[i] for i in range(1, len(self)))

    def bernstein(self, left, right):
        degree = len(self) - 1
        shifted = [
            sum(self[j] * comb(j, i) * left ** (j - i)
                for j in range(i, degree + 1)) * (right - left) ** i
            for i in range(degree + 1)
        ]
        return tuple(
            sum(shifted[i] * F(comb(j, i), comb(degree, i))
                for i in range(j + 1))
            for j in range(degree + 1)
        )


def cover(alternatives, left=F(0), right=F(1), depth=0):
    """Verify a disjunction of finite lists of (polynomial, strict) inequalities."""
    for option in alternatives:
        for polynomial, strict in option:
            lower = min(polynomial.bernstein(left, right))
            if lower < 0 or (strict and lower == 0):
                break
        else:
            return 1
    if depth >= 18:
        raise AssertionError((left, right, depth))
    mid = (left + right) / 2
    return (cover(alternatives, left, mid, depth + 1)
            + cover(alternatives, mid, right, depth + 1))


Z = Polynomial((0, 1))
DELTA = F(5, 24)
Q = 1 - DELTA
P = Q + DELTA * Z
D = 5 - 2 * Z - Z ** 2
COST = 2 + 2 * Z
S = 10 * Z - Z ** 2
VOTE = F(31, 10)
LOW = F(16, 25)
HIGH = F(71, 100)


def fee(n):
    return F(7 + n, 10)


def score_bound(n, j):
    denominator = D * (j - n * DELTA * (1 - Z)) + P * COST * (1 - Z)
    numerator = D * sum(
        (j - l) * comb(n, l) * P ** (n - l) * (1 - P) ** l for l in range(j)
    )
    return numerator, denominator


def checks_for_count(n):
    """A score impossibility, a bound on joint output, or a funding obstruction."""
    fail_slope = [(P * COST - n * DELTA * D, True)]
    deterministic = [fail_slope]
    lottery = [fail_slope]
    bilateral = [fail_slope]
    for j in (1, 2):
        num, den = score_bound(n, j)
        deterministic.extend([
            [(den, True), ((VOTE + fee(n)) * den - S * num, False)],
            [(den, True), ((VOTE + 5 + fee(n) - 7) * den - D * num, True)],
        ])
        rate = F(7, 20)
        price = VOTE + fee(n) + 5 * rate
        value = S - rate * (12 * Z - 5)
        lottery.append([(den, True), (price * den - value * num, n != 10)])
        rate = F(43, 100)
        price = F(214, 100) + fee(n) + 5 * rate
        value = S - rate * (12 * Z - 5)
        bilateral.append([(den, True), (price * den - value * num, n != 10)])
    if n == 5:
        cells = cover(deterministic, F(0), LOW) + cover(deterministic, HIGH, F(1))
    else:
        cells = cover(deterministic)
    return cells, cover(lottery), cover(bilateral)


def check_five():
    num, den = score_bound(5, 1)
    charge = VOTE + fee(5)
    surplus = S * num - charge * den
    cash = (charge + 5) * den - D * num
    fraction_num = P * (5 * DELTA * D - P * COST)
    fraction_den = 5 * DELTA * den
    fake_num = (Q ** 5 * den + Q ** 4 * fraction_num)
    cells = cover([[
        (den, True),
        (surplus.derivative() * den - surplus * den.derivative(), True),
        (cash.derivative() * den - cash * den.derivative(), True),
    ]], LOW, HIGH)
    cells += cover([[
        (fraction_num, True), (fraction_den - fraction_num, True),
        (D * num - 5 * fake_num - F(1, 2) * den, True)
    ]], LOW, F(27, 40))
    z0 = F(64668, 100000), F(64669, 100000)
    z7 = F(6732, 10000), F(6733, 10000)
    assert surplus(z0[0]) < 0 < surplus(z0[1])
    assert cash(z0[0]) > F(69622, 10000) * den(z0[0])
    assert cash(z0[1]) < F(69623, 10000) * den(z0[1])
    assert cash(z7[0]) < 7 * den(z7[0])
    assert cash(z7[1]) > 7 * den(z7[1])
    assert surplus(z7[0]) > F(212, 1000) * den(z7[0])
    assert surplus(z7[1]) < F(214, 1000) * den(z7[1])
    assert surplus(z7[1]) < F(1, 4) * den(z7[1])
    return cells


def check_credit():
    counts = [checks_for_count(n) for n in range(4, 11)]
    return (*map(sum, zip(*counts)), check_five())


if __name__ == "__main__":
    print("Certified interval counts (deterministic, lottery, bilateral, five trials)", check_credit())
