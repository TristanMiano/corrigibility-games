# Pricing distant changes of service

At very high intensity in
[874](874-an-exact-capacity-threshold-for-the-frequency-of-war.md) an appointment
can be far from having any effect
on the current physical order.
Yet (297) gave strict preference
for changing the agreement anyway.
How much will the earlier customer
pay for such a small improvement?
Is the necessary evidence available
with fixed local computation?

## An explicit price calculation

Index the possible starting weights
by $w_k=r+bk$ for integer $k$. Write
$g(z)=[S-f+\phi(z)]_+$ and $p(z)$
for its chosen slope as in 873.
The two sequences $F_k=F(w_k)$
and $V_k=V(w_k)$ in (291) solve
the same inhomogeneous equation
with different immediate terms

$$
 \begin{aligned}
  A_k&=[g(w_k+b)+g(-w_k+b)]/2,\\
  C_k&=[p(w_k+b)-p(-w_k+b)]/2,\\
  U_k&=a_k+\delta(U_{k-1}+U_{k+1})/2,\qquad
             (U,a)\in\{(F,A),(V,C)\}.                          \tag{300}
 \end{aligned}
$$

These equations follow from conditioning
on the first sign, including the
possibility that actual production
is destroyed. Each has a unique
solution with at most linear growth.
Indeed iteration of the homogeneous
difference over $n$ steps bounds
the value at $k$ by
$\delta^n O(1+|k|+n)$, tending to zero.

Set
$\rho=(1-\sqrt{1-\delta^2})/\delta\in(0,1)$.
Then

$$
        U_k=\frac1{\sqrt{1-\delta^2}}
                         \sum_{j\in\mathbb Z}\rho^{|k-j|}a_j.   \tag{301}
$$

Indeed the geometric kernel solves
the homogeneous equation away from
the origin by $2=\delta(\rho+\rho^{-1})$.
At the origin the difference between
one and $\delta\rho$ is $\sqrt{1-\delta^2}$,
giving the source coefficient one.
Termwise substitution is valid by
absolute convergence and the sum
has the required growth.

In both tails $C_k$ is constant and
$A_k$ affine. This follows since
for all sufficiently positive $z$
the function $g$ is a positive line
of slope $N$, and for sufficiently
negative $z$ its selected slope is
$d_0=\min(d,0)$, including a constant
segment for $d=0$. Write $c=(N-d_0)/2$.
Then in the positive tail $C_k=c$
and $A_k$ has slope $b c$ in the
integer argument. In the negative
tail the respective signs reverse.
Thus (301) requires only a finite
central table and the sums of
geometric series and their derivatives,
for example
$\sum_{j\ge0}j\rho^j=\rho/(1-\rho)^2$.

Equivalently, for a sufficiently
large fixed $k_0$, on $k\ge k_0$

$$
 \begin{aligned}
        F_k&=T A_k+H\,\rho^{k-k_0},\\
        V_k&=T c-R\,\rho^{k-k_0},\qquad R>0 .                  \tag{302}
 \end{aligned}
$$

The displayed particular solutions
solve (300) in the affine region.
The homogeneous remainder cannot
contain the growing characteristic
root. The sign of $R$ follows from
the strict increase of $V_k$ between
each pair of consecutive weights by
(297) in both directions. The same
argument with reversed signs and
distance from a fixed negative index
applies to the negative tail.

For $k>k_0$ a customer wanting the
step $t$ sees an increment in the
value of later public service of

$$
     \delta b t (V_{k+t}-V_k)
           =\delta b R\, t(1-\rho^t)\rho^{k-k_0}>0 .           \tag{303}
$$

The controller's **net** advantage
over a mere current order is

$$
    \delta[F_{k+t}-F_k-btV_k]
        =\delta[H(\rho^t-1)+btR]\rho^{k-k_0}>0 .                \tag{304}
$$

Use (297) for strict positivity of
each coefficient. Thus both the
increase in the payment and the
net benefit of executing the write
are exactly geometric in distance.
The immediate private compensation
for settlement or the battle loss
can be much larger. For example
at large positive weight with $d>0$
and an opposed visitor the battle
is certain. That visitor is still
willing to buy a strict change for
the positive price in (303) alone.

## A cost of retaining strictness

For rational stocks, demands, costs
and $\delta=3/5$, the kernel ratio
is $1/3$. All central table entries
in (301) are then rational. On the
tails the changing parts of payments
have denominators dividing a fixed
integer times $3^{|k|}$ after increasing
that integer if needed. At date $i$,
$|k|\le i$ on the lattice from weight
$r$ with the corresponding feasible
write bounds (or $i+1$ when $r$
is close to $b$). Reserve subdivisions
with a common denominator times
$3^{i+2}$, and store the sign history
as the integer $k$ with an inspected
coefficient interpretation. With
schoolbook integer and rational
arithmetic the finite table, the
power and comparisons can use
$O((i+1)^2)$ bit operations per
site, with constants dependent on the
fixed environment. In particular
successive multiplication by three
takes only a linear number of additions
on numbers of at most linear bit length.
This implements the advertised prices
on a growing control budget, if physical
goods can be divided that finely and
the equipment can finish inspection
and computing in the allotted time.
Keeping the current plant and disputed
stock fixed does not supply those
capabilities.

Conversely a **fixed** minimum payment
unit fails to implement the exact
saturating prices on all paths.
For either sign the prices on an
unbounded positive tail are a fixed
current component plus a strictly
positive term tending to zero.
A bounded interval contains only
finitely many multiples of a fixed
unit. Almost surely the walk visits
each such state and sign. A fixed
extra write cost also eventually
exceeds (304) along arbitrarily large
excursions when compared at these
forecasts. The consequences for
newly priced offers are a different
equilibrium question. Declaring
permanent freezing from this
calculation alone would ignore the
possibility that **the risk of
freezing itself** raises the value
of a successful write.
