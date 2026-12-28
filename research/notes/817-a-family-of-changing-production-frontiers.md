# A family of changing production frontiers

We have used a special geometry in which adding
a new interest reduces the proportional share
of every earlier one. How much of the long-run
behavior follows from the way additions are
**financed**, and how much from constant
opportunities, exact square roots or fixed
bargaining power? We first let productivity
and expense change throughout a lifetime
and vary the curvature of production.

## The physical and preference classes

Choose $1<r<\infty$. Instead of 789's quadratic
cost, require $x_i^r$ units of work and material
for effective product $x_i$, or give the
benefit $x_i=m_i^{1/r}$ for physical amount
$m_i$. Radius $D$ means a total budget $D^r$.
The family spans different degrees of scarcity
in producing more of any one product or of
diminishing returns in valuing it. These
interpretations have different physical units,
and a comparison at fixed radii changes the
underlying amount when $r$ changes. We are
testing a structural mechanism across models,
not describing a free change of curvature
available to a given party.

Let $v$ be a nonnegative direction on
introduced colors with $\sum_i v_i^r=1$.
Its corresponding holder has a static
terminal preference with product weights

$$
             p(v)_i=v_i^{r-1},\qquad r'=\frac{r}{r-1}.          \tag{75}
$$

The norm of $p(v)$ in exponent $r'$ is one.
Use (1) with these weights. The maximizing
product is uniquely $Dv$ on the radius-$D$
line. This follows from Hölder's inequality,
with equality requiring proportional $r$th
powers of the product coordinates and
$r'$th powers of the weights. Equivalently
apply the scalar bound
$xy\le x^{r'}/r'+y^r/r$ at each coordinate
of normalized vectors, with equality iff
$x^{r'}=y^r$. Thus the holder corresponding
to a different direction reverses the
ranking of the two unit product bundles,
exactly as in 789. The stated preferences
are linear on the effective products and
lotteries, with preferences for any old
positive coordinate continuing through
all future comparisons. The alignment
of preferences and technology matters.
Later tests can depart from it.

Use a countable public state $s$, possibly
including the whole exogenous past or the
date. The state changes by a known transition
law $P$ independent of the current contract.
Write $Pz(s)$ for expected $z$ at the next
state given $s$. All remaining suppliers
and holders share the same market forecast
and discount $0<\delta<1$. An independent
line at $s$ has radius $A_s>0$. A new
supplier can raise it to $R_s>A_s$ for a
private expense $h_s>0$ and wants the new
color as in 789. Include states with no
supplier by omitting the release alternative.
Keep the same peaceful depot and contest
choices, joint inspection and pure release.
The controller proposes with ordinary orders
and joint goal options as before. New sites
have the corresponding work stocks for
$A_s^r$ and $R_s^r$ units of product, plus
the reserved negotiation, computation and
conversion time. Renewal can come from sites
with known or uncertain capacity, depleting
stocks, improving access to energy or a
growing number of parallel lines. There
is no creation of useful work by merely
changing a preference. No strategic choice
of the exogenous state is assumed.

Require finite expected discounted radius
from every initial state. With $R_s=A_s$
at sites without suppliers, write

$$
       W_s=\sum_{n\ge0}\delta^n(P^n R)(s)<\infty .              \tag{76}
$$

This permits unbounded increases over
time, provided they are not too fast for
the common evaluation. It implies
$W=R+\delta P W$ and
$\delta^n(P^n W)(s)\to0$ by taking
series tails. The private depot terms do
not alter the comparison. A permanently
absent old color or loss of the controller
would require a different production forecast.

## A sharp statewise calculation

For $0\le z\le W$ coordinatewise define

$$
 \begin{aligned}
      B_s(z)&=A_s+\delta Pz(s),&
      M_s(z)&=R_s+\delta Pz(s),\\
      F_s(z)&=\max\left\{B_s(z),
             [M_s(z)^r-h_s^r]_+^{1/r}\right\}.                 \tag{77}
 \end{aligned}
$$

Ignore the second alternative without a
supplier. Iterate the map from $W$ downward
and from the value of permanent independent
production $\sum_{n\ge0}\delta^n P^n A$
upward. The limits are the greatest and
least nonnegative fixed points dominated
by $W$. Any such fixed point is at least
the independent value by iteration of
$z\ge A+\delta Pz$. Monotonicity, the
upper bound $F(W)\le W$ and dominated
convergence under each $P$ give the two
limits and the fixed point statements.
They need not coincide.

For the upper limit $K$, **every** feasible
schedule respecting the release comparison
has conditional mean discounted product on
old colors of $r$-norm at most $K_s$.
Indeed the immediate bound $W_s$ can
be improved repeatedly by (77), applying
the triangle inequality first to the
next conditional means and then adding
today's capacity. On a release the new
coordinate must have expected size at
least $h_s$, consuming at least $h_s^r$
of the joint length budget in exponent
$r$. The promised service is in
**expected effective units**. It is the
norm of this expected vector that enters
the calculation. This reasoning permits
arbitrary contingent allocations and
binding authority, subject to the same
information and participation constraints
as in 790.

Conversely, take any fixed point $K$ in
this interval. For each regime use the
winning branch at $K$, with any fixed
selection on ties. Under release write

$$
        b_s=h_s/M_s(K),\qquad
        a_s=(1-b_s^r)^{1/r}=K_s/M_s(K),\qquad
        v'=a_s v+b_s e_j.                                      \tag{78}
$$

Propose the new terminal weights $p(v')$
in exchange for the attachment. In all
other cases use $v'=v$, $a_s=1,b_s=0$,
and no input. Produce on the available
radius along $v'$. The new criterion's
earlier **utility weights** are reduced
by $a_s^{r-1}$. Its earlier **production
coefficients** scale by $a_s$. Its old
share of material is $a_s^r$. These
three measures coincide only in special
comparisons. At $r=2$ the first two
happen to agree.

At each next opening forecast conditional
projected product $K_{s'} v'$ on all colors
then known. The expected joint service after
agreement is consequently $M_s(K) v'$.
It gives the new supplier $h_s$ and the
current criterion $K_s$, attaining that
branch bound simultaneously. The actual
service satisfies the forecast, since
iterating the identities leaves a remainder
bounded by $\delta^n(P^n W)(s)$, which
vanishes by (76). On rejection take the
independent line along the old direction
and the same future market, yielding
$B_s(K)$ with nothing on the new color.
A solitary amendment cannot improve this.
On agreement the new holder facing a free
conversion and choice of next criterion
can maximize both by continuing with its
own direction. Any alternative order or
criterion given these continuation forecasts
obeys the corresponding bound in (77).
As in 791 the same strategy specifies
behavior for every installed direction,
and the truncation error for deviations
retaining control vanishes by (76). This
gives a public equilibrium. In particular
at the greatest root a static founder
could authorize the entire series against
every schedule in the upper bound even
in this uncertain market. At a lesser
root, the strategies are optimal given
that forecast, which is a narrower comparison.

With departure from the higher benchmark
allowed only through remaining voluntary
choices as in 789, there is a strict
amendment opportunity over waiting at
a state exactly when

$$
             h_s^r < M_s(K)^r-B_s(K)^r .                        \tag{79}
$$

The decision also attains the highest
value relative to all available current
agreements. A present order **alone** cannot
match the trade value in this strict case
with $P K(s)>0$. Equality in the norm bound
forcing the optimal combined projection
requires both today and the expected
continuation to point along $v'$, by strict
convexity on the unit sphere. A one-season
order retaining the old direction tomorrow
has no new component in that continuation.
As before a matching longer mandate or
history-sensitive permanent objective can
change the number of actual amendments
without increasing attainable product.

For deterministic or finite-state programs
satisfying the public implementation conditions
of 810–812, their standing-rank arguments
also apply with (75). Replace the unit inner
product with dual evaluation, replace the
squared remainder bound in (60) by
$\|y_s\|_r^r\le R_s^r-A_s^r$, and restore
$A_s v_s$ there. Equality at a tied input
would require $R_s B_s(K)/M_s(K)>A_s$
when $P K(s)>0$. The compactness test for
a smooth standing score still needs a
uniformly bounded finite set of regimes.
Thus neither the constructive installation
at every chosen opportunity nor its
possible compression into one genuine
amendment depends on Euclidean curvature.
