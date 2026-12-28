# Intermittent local buyers and wrong convergence predictions

Use the two actual offices of [1023](1023-who-pays-to-meet-the-same-customer.md).
There is a simple way to test whether (689) extends to
irregular markets without any change in its formula.
In each doubling $[2^j,2^{j+1})$ with $j\ge2$, take a
first period of length $\lceil 2^j j^{-b}\rceil$ and
a second period covering the rest, and use

$$
     q_t=j^{-a}\ \text{in the first period},\qquad
     q_t=t^{-2}\ \text{in the second},\qquad a,b>0 .           \tag{730}
$$

For instance one could spend some of each generation of
shipping capacity on repairs before making the best transfer
facilities available. Let regional transfer expense be
$c q_t^{1/\xi} Z_t$ with the same independent travel shocks
as in (698). This is strictly positive, including in the
second period. Keep the same bookings, stock, orientation
uncertainty and later proposals. By (697) both districts
still finance travel and the chance of separate local visits
is exactly $q_t$. No one gets paid to agree on a priority.
The seasonal deterioration of available transfers is an
assumption about the common infrastructure. The authority
and incentive to redesign that calendar are open.

For $p=(d-1)/2$ we have, up to positive constants,

$$
    M_j^p\asymp j^{-p(a+b)},\qquad
    \sum_{2^j\le t<2^{j+1}}q_t^p/t\asymp j^{-pa-b}.             \tag{731}
$$

Indeed weights $1/t$ are within a factor of two in
the block and the second period contributes exponentially
little. Thus both examples below have $q_t\to0$ and
agreement both in probability and in logarithmic frequency.

* In the plane take $a=1/2,b=1$. The second series over
  blocks converges with exponent $5/4$. The first diverges
  with exponent $3/4$. By (715) every relative angle recurs
  arbitrarily closely almost surely.
* With five issues take $a=1/5,b=2/5$. The second series
  diverges with exponent $4/5$. The first converges with
  exponent $6/5$. The authorities align almost surely,
  though each continues changing its priorities.

The first case uses the propensity of two-dimensional
disagreements to grow back from very small values.
In higher dimensions the negotiated rotations instead
suppress most of these disagreements. Neither conclusion
comes from conditioning on a common buyer already having
arrived. Using (689) directly on the dates would give
the wrong verdict in **both** directions.

## The same pool at different resolutions

There is a particularly strong version. Make the choice
of route deterministic on each date. On alternate
calendar designs use the regional trip except on
$\lceil 2^j j^{-\beta}\rceil$ local dates in doubling
$j$. This can arise with known transfer expense below
or above $c$ respectively, and the very same unilateral
incentive to fund trips. Conditional on the local dates
the two buyers have independent uniform directions.
Regardless of which dates these are within the block,
$M_j$ lies between half the local fraction and that
fraction. Thus alignment is almost sure exactly when
$\beta>1/p$. This is the same threshold as if at each
date in the block one drew the two-journey event
independently with probability $j^{-\beta}$, since
the corresponding $M_j$ are comparable. The full
within-block probability laws need not agree for that
conclusion. More generally any two deterministic
sequences with comparable block totals have all three
verdicts in (715) in common.

Even agreement in logarithmic frequency can be weaker
than agreement in probability. Give the entire block
local trips at $j=2^k$ and all other blocks a shared
buyer. The average of $M_j$ vanishes and its upper
limit is positive. By (716), expected disagreement is
bounded below by a positive constant near the ends
of those sparse blocks, however long the history before
them. In all these examples the incidence of genuine
amendments on either line and its marginal angular step
law are unchanged. Even authorities continuing to accept
changes at the same rate need not come to agree.

## A check in terms of actual buyers

Suppose an observer can see the paired interests $u_t,v_t$
in the same coordinates, without observing the historical
route probabilities. In (715) one can use
$$
       \widehat M_j=\sum_{2^j\le t<2^{j+1}}(1-u_t\cdot v_t)/t
                                                                    \tag{732}
$$
in all three tests almost surely. Indeed
$\mathbb E_t u_t\cdot v_t=\rho_t$ by taking the trace of
the conditional cross moment. The difference in (732)
from $M_j$ has second moment at most $4/2^j$ by conditional
orthogonality. Thus almost surely its absolute value is
eventually below $2^{-j/4}$ by the second moment bound
and summation of the exceptional probabilities.
This preserves limits and Cesàro means, and preserves
power summability in either direction by
$(a+b)^p\le\max(1,2^{p-1})(a^p+b^p)$ for nonnegative
$a,b$. In the mixture with regional or separate trips,
one can use the indicator of separate trips instead
when only bookings are visible. Use its conditional
mean $q_t$ in the same proof. This remains a statement
about a full infinite record with deterministic prior
calendar, without a finite-sample stopping rule or
an inference from the agents' public policies alone.

## A finite bound on missing a return to disagreement

Fix $0<z<2$. From a sufficiently late doubling $j_0$ let
$\tau$ be the first $X_t>z$, including the opening, and put
$S_J=\sum_{j=j_0}^{J-1} M_j^p$. There are constants
independent of the calendar and opening preferences such that

$$
    \Pr(\tau>2^J)\ \le\
     \begin{cases}
        C_z/(1+S_J), & d\ge3,\\
        C_{z,r}/(\log(2+S_J))^r,& d=2,\quad 0<r<1/2.
     \end{cases}                                               \tag{733}
$$

For $d>3$ inspect (723)–(724). The bound on the stopped
series uses just the uniform test bound, the error sum and
the positive lower drift coefficient before stopping. The
extra charges for the exit probabilities sum to at most
a constant. This gives a uniform bound on
$S_J\Pr(\tau>2^J)$, and in dimension three one gets it
directly from (688). Use the trivial bound of one as well.
In dimension two use angular threshold $\arccos(1-z)$.
For $K\ge1$ one can take $c_K\ge c\exp(-C K)$ in (728).
Indeed for $0\le a\le\pi\sqrt{K/2}$ the increase in
mean absolute value under a standard normal step is
$2\mathbb E[-(a+Z)]_+$, where the positive part is
taken inside the expectation. Restrict $Z$ to
$[-a-2,-a-1]$ for the stated lower bound. Reflect for
negative $a$. Thus (727)–(729) imply

$$
     S_J\Pr(\tau>2^J)
             \le C_1 e^{C_2 K}+C_3 K^{-r}(1+S_J).
$$

Take $K=\max(1,\log(2+S_J)/(2C_2))$. This proves (733),
with no claim of optimal decay. The bound is for a **fixed**
threshold chosen in advance, with deterministic deployment
calendar. When the mass accumulates slowly, even a long
record of close agreement can leave a large upper bound on
the probability of that record. A small value of the bound
instead makes uninterrupted agreement unlikely under the
specified market law. No upper bound on late failures under
a completely unknown future calendar follows from the record.

Another reading of (715) applies to an exogenous random
calendar of actual local or regional bookings. If, conditional
on the entire booking calendar, orientations are still
independent across dates with the required conditional laws,
apply the theorem conditionally with $q_t$ equal to the
realized local indicator. This is valid for 1023 because
the expense shocks are independent of all orientations
and the booking choice is independent of the goals. For
almost every such calendar the verdict holds for almost
every subsequent orientation sequence, by iterated
expectation. It would require a new argument for arrivals
selected in response to emerging disagreement. In that case
conditioning on future bookings can already reveal information
about the very demands used to derive (687).

## A two-sided way to use the block bounds

In fact (733) gives an exponential upper bound on survival
in units of accumulated mass. Each proof is uniform in the
starting block once sufficiently late. For (719) start the
recursion at that block with initial moment bounded by $2^r$.
All summable error budgets can be bounded by the full sums
from a common late date. Thus there is $A_z<\infty$ such
that survival through any deterministic consecutive blocks
with total power mass at least $A_z$ has conditional probability
at most $1/2$ given the start. Cut the calendar successively
at the first block ends reaching this mass since the preceding
cut. Every complete piece has mass at most $A_z+1$. Iterate
conditional expectation, giving
$$
       \Pr(\tau>2^J)\le 2\exp[-(\log 2)S_J/(A_z+1)] .           \tag{734}
$$

Conversely for some positive $\kappa$ and all such blocks,
conditionally on the start at $X_{2^{j_0}}=x\le z$,

$$
       \Pr(\tau\le 2^J\mid\mathcal F_{2^{j_0}})
          \le C_z (x^p+ S_J+2^{-\kappa j_0}).                 \tag{735}
$$

In dimension three stop the linear test of (687), discarding
negative drift. In two dimensions stop (725) and sum the
positive terms and changes of test up to that crossing. They
are bounded by $C(S_J+2^{-\kappa j_0})$ since the errors
in that proof decrease geometrically in block index. At the
last boundary use the last block's test, so the next block's
mass is not charged. The initial test is bounded by
$\sqrt{x}+\sqrt{M_{j_0}+e}$. For $p>1$ stop the regularized
test of (721). Its initial value is at most
$C x^p+C e^{\min(1,p-1)}$ since its limiting derivative
near zero is of order $x^{p-1}$. Bound the expected positive
drift on the stopped part by the same positive terms on
the original unrestricted path. Repeating (719) from this
start gives the right side
$C(x^p+S_J+2^{-\kappa j_0})$, since the initial $r$th
moment contributes $(x^r)^{p/r}$ after convexity. Use
$M_j a_j\le M_j^p/p+(r/p)a_j^{p/r}$ in (722) with
$r=p-1$. The remaining terms and all accumulated
regularization errors obey the same bound, decreasing
$\kappa$ if necessary. In every dimension the test value
at a crossing is uniformly bounded below by a positive
constant depending on $z$, which proves (735).
The case of no blocks has zero crossing probability
at the given start. These estimates distinguish circumstances
supporting repeated separations from those supporting
continued agreement over a planned calendar. They need
no estimate of convergence from a plot of the two trajectories.

## Even perfect subsequent sharing can allow a late separation

To check the dependence on the **initial** disagreement
in (735), let $q_t=0$ from $N=2^{j_0}$ onward. For
$0\le x\le z$, put
$h(x)=\int_0^x y^{p-1}(2-y)^{-p}\,dy$. Then uniformly
over these starting points, as $N$ grows,

$$
    \Pr(\tau<\infty\mid\mathcal F_N)
          =h(x)/h(z)+O_z(N^{-\kappa}).                          \tag{736}
$$

For $d>3$ stop (720). The total drift on the stopped
path consists only of the regularization and step errors
bounded by $C_z N^{-\kappa}$ in that proof. In dimension
three use (688) directly. For $d=2$ the test equals
the absolute angle. With an identical customer and
$1/F_t<1$ the circle map preserves order. Indeed if
$\psi$ is the angle of the incumbent relative to the
customer, the angle of the new direction has derivative
$(1+r\cos\psi)/(1+2r\cos\psi+r^2)>0$ in $\psi$
with $r=1/F_t$. Before crossing the fixed threshold
there is no wrap at late dates, and the signed difference
cannot change sign. Thus its stopped absolute value
has exactly zero drift by reflection as in (726).
In every case the overshoot in the test at crossing
is $O_z(N^{-1/2})$ by the step bound away from the
endpoints. With no crossing the test tends to zero
by (715). Bounded convergence now gives (736).
Since $h(x)$ is of order $x^p$ near zero, (735)'s
initial term has the right power in the late-start
limit. A small chance of a marked future split and
eventual alignment can both be correct forecasts.
