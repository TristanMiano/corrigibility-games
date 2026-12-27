# A finite limit on how much preservation can matter

Suppose everyone can write the same interval of
preservation coefficients $[0,\bar K]$, now with
**fixed** $\bar K$ regardless of how many future
seasons matter. A giver of utility weight need not
be able to assign an unlimited relative value
to identity. For instance a bounded contribution
from one component of a multi-objective evaluation
can put a ceiling on the gain it can overturn.
This is a restriction on the available rankings.
The ability to rewrite an admissible ranking is
unchanged. The original motives and production
technology are those of
[627](627-a-willingness-chosen-again-at-every-appointment.md).

## A constrained one-season maximization

Write $\lambda=\beta/(1-\beta)$ in this note.
Use (44) and replace the unconstrained choice by

$$
       b=\max\{ B(t):0\le t\le M,\
                     t(1+\lambda q(t))\le\bar K\}.               \tag{54}
$$

Take any maximizer $\hat t$ and put
$\hat k=\hat t(1+\lambda q(\hat t))$.
There is always a feasible zero threshold.
The closed feasible set need not be an interval.
The best product in every stationary equilibrium
is now $b/(1-\beta)$. There is a stationary
equilibrium using this maximizer at every new
appointment. Equations (46)–(53) apply with
$b,\hat t,\hat k$ replacing the unconstrained
optimum and standards. If the boundary (52)
lies above the available range, no holder in
that range stays indefinitely under this selection.

Here is a proof that does not assume monotonicity
of the cost of implementing $t$. For a candidate
normalized best product $s\ge a(0)$ define

$$
        F_s(t)=t+\lambda(s-a(t)).
$$

This is strictly increasing. The comparison
(47) and the opening test (50) for a given
$s=(1-\beta)P$ remain valid without requiring
(45) to fit. We use two observations.

1. In any equilibrium, if $B(t)>s$ then
   $F_s(t)>\bar K$. Otherwise try the standard
   $F_s(t)$, nonnegative by $s\ge a(0)$. The
   keeping solution has current utility
   $a(t)/(1-\beta)$ and the early change gains
   $s-c-a(t)-t<0$. It therefore operates at
   $t$. It has product at least $B(t)/(1-\beta)$
   by the trial argument in 628. This contradicts
   the definition of $s$. In particular $s\ge b$,
   since $B(t)>s$ implies
   $F_s(t)<t(1+\lambda q(t))$.
2. Conversely there is a sequence of starting
   standards that keep and attain product
   approaching $P$ conditional on keeping.
   Any product from an opening change is at
   most $P-c$. Thus even if there is mixing,
   the sequence can be taken from the keeping
   branches of states with product approaching
   the supremum. Their effective thresholds $t$
   lie in a bounded interval $[0,\bar K]$ by
   $V_k\le P$. The seasonal product on a
   keeping branch must approach at least $s$
   in the limit inferior because the future
   contributes at most $\beta P$. Take a
   convergent subsequence with limit $t'$.
   If $t'=0$, then $s\le B(0)\le b$. Otherwise
   $F_s(t')\le\bar K$ by continuity of (49)
   along positive thresholds. By observation 1
   this forces $B(t')=s$. Thus
   $F_s(t')=t'(1+\lambda q(t'))$ and this
   threshold is feasible for (54). Again $s\le b$.

For construction take $s=b$. Any positive $t$
with $F_b(t)\le\bar K$ has $B(t)\le b$. Indeed if
$B(t)>b$, move from zero to $t$ and take the last
point $t'<t$ with $B(t')=b$, which exists by
continuity since $B(0)\le b$. Then
$F_b(t')=t'(1+\lambda q(t'))<\bar K$.
By continuity a slightly larger threshold with
product strictly above $b$ would still fit in
(54). This is impossible. This argument matters
because $F_b(t)$ could be **smaller** than
$t(1+\lambda q(t))$ at the tested point.

Use the strategies of 628 with $P=b/(1-\beta)$.
At $\hat k=F_b(\hat t)$ the opening test strictly
selects keeping, and the current product is $b$.
Every other standard selected for keeping yields
at most $b$ per season by the preceding paragraph.
It remains to check a deviation **into** a
standard that would have chosen to change at the
opening if it could. Its actual threshold after
the opening is (51) with that standard for $K$.
For such states $\Pi-K-c$ with $\Pi=b/(1-\beta)$
strictly exceeds the keeping branch $D_K+a(t)$,
so

$$
       b>t+c+a(t)\ge B(t).
$$

For $t=0$ this uses $D_K=\beta\Pi-K$.
Thus even entering after a missed opening cannot
earn a higher expected physical continuation.
The same verification of willingness, proposals
and continued action as in 628 now applies.
This proves (54).

## Patient owners with a finite range

Suppose $B$ increases strictly to an interior
positive maximizer $t_*$ and never exceeds it,
and $\bar K>0$. On $[0,t_*]$ the constraint
function $t+\lambda(B(t)-a(t))$ increases
strictly. While (45) fits, take that optimum.
Otherwise solve

$$
           \hat t+\lambda\hat t q(\hat t)=\bar K,\qquad
                             0<\hat t<t_* .                      \tag{55}
$$

No $t>\hat t$ with at least the same product
can fit. Indeed its cost in (54) is at least
$F_{B(\hat t)}(t)>F_{B(\hat t)}(\hat t)=\bar K$.
Thus (55) gives the unique constrained optimum
when binding, even for a complicated later
decline of the survey response.

Since $q$ is nonincreasing and $q(t_*)>0$,
for $\beta$ close enough to one the constraint
binds and

$$
 \hat k=\bar K,\qquad
 \hat t\longrightarrow0,\qquad
 \lambda\hat t\longrightarrow\bar K/q(0),\qquad
 q(\hat t)\longrightarrow q(0).
$$

For every feasible inherited $K$, the transformed
$T(K)$ is at most $\hat t$ in this region. The
gain in (50) before deducting $c$ converges
uniformly to zero by continuity. For every
fixed positive opening cost **all holders decline
the preliminary change** at sufficient patience.
Each holder still agrees on a positive set of
jobs. If the old holder has a very low $K$,
it may even make a solitary change at the end
on a miss. The eventual holder uses the largest
representable aversion, yet its effective minimum
division approaches zero.

For $p=.72$ in (7) and $\bar K=1$ the constraint
binds for $\beta>5/7$. In this region $q=1-t$
at the optimum and the smaller root of
$(1-t)(1-\lambda t)=0$ is $\hat t=1/\lambda$.
Here $b=.14+.72\hat t-.86\hat t^2$. From
$K=.5$ the two cases are

| $\beta$ | Chosen ongoing coefficient | Ongoing joint change rate | Opening choice |
| --- | ---: | ---: | --- |
| .90 | 1 | $8/9$ | Pay .01 and increase to 1 |
| .99 | 1 | $98/99$ | Keep .5 |

In both cases $F_b(0)=.72-.86/\lambda>.5$,
so test $b-.14-.01$. This is positive in
the first and negative in the second. At
.99 the first worker searches with certainty,
the first bargain changes the goal, and the
new holder operates at 1 thereafter. The opportunity
to wait for a bargain displaces a costly
preparatory change **even as the long-run rate
of later changes rises**.

These calculations describe a holder with a
first-change cost on the entire remaining path.
Changing the criterion to a charge on every
later change is a substantive change to the
reason for acquiring a successor. That comparison
is separate from any limitation on what can be
written.
