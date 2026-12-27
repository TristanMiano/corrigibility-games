# What a paid worker position costs the owner

The sharp result (250) was for one
public schedule. How can we test the
**incentive for a worker to pay** across
arbitrary public schedules? We will
also allow earlier random choice of
schedule, still revealed before search.
This gives a different near-optimality
test from 626 and 701.

## A marginal cost of restoring effort

Use (37)–(40), first for any $0<\rho<1$.
Let $A_0$ be the largest survey incentive
that lets the worker receive all of $Z$,
where $Z=E[(X-k(X))_+]$. On any optimal
paid response with positive effort $u$,
we have the following alternative:

$$
 \begin{array}{lll}
 I+Au\le A_0 &\Longrightarrow& w=Z ,\\
 I+Au>A_0 &\Longrightarrow&
       w\ge I+Au+A u(1-\rho)/\rho .                            \tag{251}
 \end{array}
$$

This is a physical return per find,
net of release but before survey or
the preliminary worker expense.
**Proof.** On any fixed positive effort
at optimum (40) must give the actual
$w=Z-L(I+Au)$. Otherwise choosing
the better schedule for that effort
would improve the worker's earlier
payoff. This also holds with saturation,
using the minimum incentive for saturation.
If support for that effort needs more
than $A_0$, each additional incentive
unit costs at least $(1-\rho)/\rho$
by (39). For sufficiently small $s>0$
consider $u-s$ in (40), still requiring
more than $A_0$. The increase in available
physical return is at least
$As(1-\rho)/\rho$. Optimality implies

$$
          s w\ge C(u)-C(u-s)
                     +(u-s)A s(1-\rho)/\rho .
$$

Divide by $s$ and let $s$ decrease to zero.
This proves (251) even at a jump in the
marginal price. If an optimum with a paid
change were beaten by the unmodified
schedule in (40), the worker could of
course use it without the expense.

For (7), $\rho=.10$, the second line
would give the owner

$$
             B\le u(.39-.196 u)<.195 ,
$$

using the maximum of the quadratic.
Thus at a near-optimal paid response it is
necessary to give the worker all $Z$,
leaving no gains to the owner from
preempting its demand.

## The sharp loss on a paid response

Let $D=.3704-B$ be loss of owner product
relative to the attainable upper bound,
before owner fees, on a pure paid
response. The infimum of this loss is
the unique root $D_*$ in
$(.000224,.000225)$ of

$$
       D-.0002=P\left(.1296+D-.9(\sqrt{2D}-D)\right),          \tag{252}
$$

where $P$ is (10). It is attained if the
worker can pay at indifference and can
be approached under strict preference.
This statement allows every public
$0\le k(x)\le h\le1$ of 626.

**Lower bound.** It is enough to consider
$D\le .000225$. Use (251) and
$A_0=Z-G(h)$ from (37). The
budget and effort response require

$$
     Z=w\le .5-(.3704-D)/u=:\widehat Z,\qquad
     G(h)=(1-h)^2/2\le Z-I-Au=:y .
$$

Here $\widehat Z$ is an **upper**
bound on $Z$, since missed jobs can
only reduce product. We have
$\widehat y=\widehat Z-I-Au\le D$,
as $\widehat Z$ has derivative
$(.3704-D)/u^2>A$ in $u$.
Without an early change the worker could
obtain the reward

$$
         v_0=Z-.9\int_h^1 z\,dx
               \ge Z-.9(\sqrt{2y}-y).
$$

Indeed $z\le x$ and $1-h\le\sqrt{2y}$.
For fixed $u$ the last expression is
decreasing in $Z$ through $\widehat Z$
since $0\le y\le.000225$. Replacing
$Z,y$ by $\widehat Z,\widehat y$, the
result is also decreasing in $u$ up to
one. To check this at positive $\widehat y$,
its derivative is

$$
    \widehat Z'-.9(1/\sqrt{2\widehat y}-1)(\widehat Z'-A)<0
$$

since $\widehat Z'>.37$ and $A=.0196$.
Use continuity at zero. Thus $v_0$ is
at least the argument in (252).
By the total product comparison of 701
we need $D\ge .0002+P(v_0)$.
The expression subtracted on the right
of (252) is nonincreasing over these
small positive losses, and the difference
changes sign on the indicated interval.
So $D\ge D_*$.
**Construction.** Set $D=D_*$ and
$h=1-\sqrt{2D}$. On the tail $x>h$
take $k=0$. On the rest take $z=c_0 x$
where

$$
           c_0 h^2/2=.1296+D-(\sqrt{2D}-D).
$$

This gives $0<c_0<1$, admissible $k$,
all positive jobs active, $Z=.1296+D$
and $A_0=I+A$. The worker can pay, use
$s=a$ in 625, take all $Z$ and do a
full survey. Since $Z>I+A$ this is
best over every paid response by the
total receipts available to the worker.
Its profit after expense is $D-.0002$.
Waiting gives exactly the right side
of (252). Thus it can pay. Increasing
$D$ slightly gains strict preference.
The owner retains $.3704-D$ as claimed.

A public lottery over initial schedules
with owner value at least $.2603$ can now
have a probability of paying by the worker
as high as

$$
                  .0001/D_*\in(.444,.447).
$$

No higher probability is possible since
every paid response loses at least $D_*$
and every other schedule has nonnegative
loss. Waiting by the initial owner or
choosing the ordinary mandate at the
price in 626 cannot improve this bound
**provided** no such option also creates
a paid worker response at a still smaller
loss. For this exact calculation use only
the preliminary schedules of 626 and the
option to wait. Waiting cannot support
a paid worker response. Use the displayed
construction on the indicated fraction
and the exact optimum otherwise. This
example concerns near-optimal choice,
not rational mixing with a strictly worse
schedule in an exact equilibrium.

## What remains necessary when the owner randomizes?

Despite the difference in paying frequency,
both actual adoption bounds of 626 hold
for these lotteries as well. In fact:

* With probability above $.974$ the
  initial schedule has $h>.42$.
* With probability at least $.99$ it
  charges more than $K$ on over $.34$
  of possible jobs.
* The probabilities of a joint change on
  terms the founder would refuse and
  of actually using a higher negotiated
  threshold before any public owner
  change exceed $.085$ and $.032$
  respectively.

**Proof.** Use the loss in original value
from $.2604$ for each draw, so a draw
on which the owner keeps its initial
goal costs $.2604$. On any paid worker
choice with $h\le.42$, either (251)
gives $B<.195$, or else
$w=Z\ge I+G(.42)$ and $B\le.2218$.
With a waiting worker (29) instead gives
$v\le.12938$ and hence loss at least
$.3508(.00022/.0196)>.0039$ by (23).
Thus probability at most $.0001/.0039$
can be on $h\le.42$. For $h\le.41$
the analogous waiting loss exceeds $.06$
since $v\le .05+.45(.41)^2$. For
$h\le.10$ no waiting worker searches,
so the loss there exceeds $.14$ with
either response.
Take now $h>.41$ and $F\le.34$ as defined
in 626. The deviation to $s=a$ would give

$$
        Z\ge .56^2/2=.1568,\qquad
        A_0\ge .31^2/2+.25(.31)=.12555.
$$

This is (42) on the lowest $.66$ of jobs.
Hence $u\ge.01555/.0196$ in the deviation.
The worker attains more than $.020$
after all costs because
$u(.1568)-C(u)-.01$ increases up to
one and exceeds this amount even at
the lower effort. It must therefore
get at least that much on any optimal
response. Total product after the
survey cost is bounded by $.3802$,
so $B<.3602$ and the loss exceeds
$.010$. Combined with the loss at
$h\le.41$ this gives the second
probability bound.

Mean effort is above $1-.0001/.26$
by applying (23) to each schedule and
allowing for the loss from no early
change. Mean omitted unconditional
mass is at most $\sqrt{.0002}$ as in
701. Therefore actual low changes and
actual uses of high resistance have the
respective lower bounds

$$
 \begin{aligned}
    &.10(1-.0001/.26-.0001/.14)-\sqrt{.0002}>.085,\\
    &.10[.34(.99-.0001/.26)-\sqrt{.0002}]>.032 .
 \end{aligned}
$$

In the first line we removed the possible
low jobs exposed to earlier preemption.
In the second we count only worker-first
moves and again use the fact that the
set of omitted jobs is independent of
that move order. This protects the
conclusions about changing the owner's
willingness even where the actual choice
by the other agent is more sensitive to
the form of randomization.
