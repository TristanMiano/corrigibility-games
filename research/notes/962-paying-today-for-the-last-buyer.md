# Paying today for the last buyer

The threshold of [961](961-a-distant-buyer-can-select-the-entire-market.md)
uses the attempted last sale only to
determine the proper response at each
earlier one. Will a real first holder
want to **secure** such a prospective
sale before it knows a single request?

## A present choice over future reliability

At departure the founder has access
to a dedicated reserve. It can spend
$c\pi$ of private work on dispatching
an invitation and a compatible terminal
coupler, choosing the probability
$\pi\in[0,1]$ that the last visitor
will have a working connection.
For instance a uniform random choice
of one of many terminal docks can make
the chance proportional to the fraction
equipped. The visitor's need, including
its sign, is independent of which one
works. Allow a divisible continuum for
the formula, then a finite number of
docks. Assembly and delivery are
irrevocable at departure, payment sunk.
Announcements of the real installation
are checked by each later customer.
There is no pilot decision to intervene
after individual goals have changed, and
no inspection that learns the actual dock
before the intended date. The last buyer
can still refuse, negotiate as usual and
attack. Its agreement at reservation does
not cover a further costly trip on its
part. Assume it is already visiting
the chosen site. The founder bears
all incremental expense of connection.
The sale at that date and the controller's
prior value in every preceding period
must be recalculated at the chosen
reliability.

## Exact return, including the discontinuity

Write $D_0$ for the opening gain of the
controller at the last site, conditional
on having a customer but before observing
its demand, over independent production.
Then with $\eta=\mathbb E|a_2|$ for the
angle perturbation at vertex $(1,0)$,
$$
    D_0=\tfrac12(C^2+\epsilon^2)
       +\tfrac{\delta T}2
               (C-1+\epsilon\sqrt3\,\eta/2)>0.                 \tag{515}
$$
Use the gain from the optimal current
order and add the continuation improvement
on the half of requests that change the
goal. Conditional on these a preferred
neighbor's projection adds
$\epsilon(-a_1/2+\sqrt3|a_2|/2)$
to the joint gain per unit continuation
length, with $\mathbb E a_1=0$.
This gives (515).

For the $N$ earlier opportunities write
$W_N(\pi)$ for the initial value difference
over buying no access, **before** the
dispatch cost. The exact formula is
$$
   W_N(\pi)=\delta^N \pi D_0+
         \sum_{j=0}^{N-1}\delta^{N-j} q
                         (L_j/6-H_j/2) ,                       \tag{516}
$$
using (513) and the common $q$ selected
by (514). This follows from (235) by
subtracting the continuing value of a
retaining order at each ordinary meeting.
That baseline is the next $J$ in
expectation by centering and constant
value across the six settings. The
difference on the favorable demands
that change the subsequent criterion
is $L_j(2/3-1/2)-H_j/2$. Thus (516)
accounts also for all future private
income under the actual sequence of
holders.

On each side of (514), $W_N$ is affine
in $\pi$. On the active side the slope is

$$
   \delta^N\left[D_0+
    \frac{q T\delta}2
       \sum_{j=0}^{N-1}\big((1/3)^j-(5/6)^j/12\big)\right].     \tag{517}
$$

Indeed the derivatives of $L_j,H_j$
there are $-T\delta(5\delta/6)^j/4$
and $-T\delta(\delta/3)^j$ respectively.
The sum in (517) lies between $1/2$
and $3/2$, by bounding the two geometric
sums separately. Below the switch the
slope is just $\delta^N D_0$.
For $N\ge2$ there is a **positive jump**
at the transition to the active market:
the term at $j=0$ vanishes at equality,
but (513) makes the other terms strictly
positive on that branch. Use the active
tie selection of 961 unless indicated.

As $N\to\infty$ the active values
converge uniformly in $\pi$ to
$$
         G=\delta T(1/3)(24/5)(7/492)=266/615.
$$
This is exactly (493). To verify, rewrite
the sum in (516) by time from the initial
date. At each fixed time the two forecast
multipliers converge uniformly to (491)
by the contracting affine recursions,
and the tail is bounded uniformly by
a geometric sum. The terminal term
vanishes uniformly. The inactive value
converges uniformly to zero, with both
slopes also tending to zero.

## Which price induces actual dispatch?

The best $\pi$ belongs to $0,\pi_*,1$
apart from ties, by the two affine
comparisons. More explicitly choose
the greatest of
$$
        0,\quad W_N(\pi_*)-c\pi_*,\quad W_N(1)-c .              \tag{518}
$$
Endpoints with equal values allow
the corresponding alternatives. Even
if a zero-transfer option is available,
the active improvements can be captured
by actual sales to customers. No increase
in the supply of private goods at later
dates is needed for this purchase.
As long as dispatch is feasible, at
every fixed $0<c<G/\pi_*$, for all
sufficiently large $N$ it is strictly
best to choose exactly $\pi_*$. At
$c>G/\pi_*$ it is strictly best to
decline. To see this directly use the
uniform limits and the strictly negative
net slope on both segments at large $N$.
A high probability of access can thus
be worth purchasing now even though
**the entire discounted direct return**
of the last appointment tends to zero.

A finite and tie-robust decision can use
a grid of fractions $i/m$ with
$m$ fixed and $\pi_*$ off-grid. Let
$\hat\pi$ be its smallest member above
the threshold. The same proof gives
a positive purchase for $0<c<G/\hat\pi$
and refusal for $c>G/\hat\pi$ for large
$N$. Every preceding appointment then
uses the strict service comparison of
961, with weak customer acceptance as
before. Without the grid and with the
opposite selection at the switch, the
right limit in (518) there may give only
a supremum. A strict positive range
of profitable offers still exists.
