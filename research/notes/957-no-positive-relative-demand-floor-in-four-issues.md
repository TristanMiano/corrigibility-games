# No positive relative demand floor in four issues

The six-goal example of [956](956-small-customers-can-keep-buying-large-changes.md)
uses demands only a little below half
a step. Perhaps a much smaller fraction
of minimum preference spacing would
suffice for lasting retention irrespective
of the menu. Even with **four** divisions
on one line there is no such positive
constant uniform in patience and menu.
Actual amendments can recur at a rate
bounded below as this fraction tends
to zero.

## Two different time scales in the same criterion

Use the same production/payments game,
with any integer $k\ge3$ and a sufficiently
large even multiple $n$ of $k$. For
$m\ge3$ write $v_j^m$ for the vertex
$(\cos(2\pi j/m),\sin(2\pi j/m))/
(2\sin(\pi/m))$ of an $m$-gon of unit
edge length. Make the $n$ available
weights and independent uniform customer
list respectively

$$
   w_j=(v_j^n,k v_j^k),\qquad
   u_j=B(v_{j+1}^n-v_j^n,0,0),\qquad
   j\in\mathbb Z/n,\quad .64<B<.69 .                            \tag{494}
$$

A single register setting here gives
two pairs of public priorities. One pair
cycles back after $k$ updates in one
direction. The other requires $n$. A
common selector controlling two processes
of different periods could implement
such a table. This is a special linkage
of actual goals. Each component of each
pair remains an enduring interest in
common production however often that
setting is revisited. No future delivery
is automatic, and as before only the
first pair matters to these particular
customers. The design makes changes
on the second pair especially large.
Giving the owners independent choice
of both pairs would alter the argument.

If indices differ modulo $k$ their
weight distance is at least $k$. If
they agree modulo $k$ but differ modulo
$n$, their distance is at least
$\sin(k\pi/n)/\sin(\pi/n)\ge 2k/\pi$
for $n\ge2k$, by the elementary sine
bounds on $[0,\pi/2]$. Thus the ratio
of maximum visitor strength to minimum
distance tends to zero. For all sufficiently
large $k$ the frozen solution of 956
is strict at every state.

## A separate solution with uniformly frequent agreement to change

Look for translation-symmetric proposals
that move by one step either way with
total probability $q$ and equally often
in each direction, otherwise staying at
the same setting. The mean continuation
has the form

$$
   V(w_j)=(L v_j^n,H k v_j^k),\qquad
   L=(1-\delta+\delta q\lambda_n)^{-1},\quad
   H=(1-\delta+\delta q\lambda_k)^{-1},\quad
   \lambda_m=1-\cos(2\pi/m).                                   \tag{495}
$$

Use the service recursion (235) as in
(491). The net private value is independent
of $j$ under any rotation-equivariant
policy of this form. At $w_j$, the
joint comparison of a move to neighboring
$i$ with staying is the sign of

$$
     u\cdot(v_i^n-v_j^n,0,0)-\tau(q),\qquad
       \tau(q)=\tfrac12(1+k^2 H/L).                            \tag{496}
$$

A nonneighbor has first-two distance at
least $2\cos(\pi/n)>2B$ for large $n$.
It loses already on that pair, and
cannot improve on the other. At most
one neighbor wins, since the sum of the
two unit edges pointing away from $j$
has norm $2\sin(\pi/n)$ and
$2 B\sin(\pi/n)<1$. Reflection symmetry
in (494) gives the same probability
of either win.

Take $q_0=1/6$. Choose $n$ large enough
and then $\delta$ sufficiently near one
that

$$
      \lambda_n\le\frac{\lambda_k}{100 k^2},
       \qquad
      1-\delta\le\frac{\delta q_0\lambda_k}{100 k^2}.            \tag{497}
$$

For $q\ge q_0$, $H/L\le1/(50 k^2)$,
so $\tau(q)\le .51$. Every visitor
within angle $\pi/6$ of either eligible
edge strictly beats that threshold,
by $.64\sqrt3/2>.51$. These two arcs
together contain at least a fraction
$q_0$ of the uniformly spaced directions
for all sufficiently large $n$. Choose
$B$ avoiding ties in (496) at all
$q\in\{0,1/n,\ldots,1\}$, possible by
excluding finitely many points.

Map $q$ to the fraction of visitors
that buy a winning move by (496).
This is a nondecreasing map on the
probability grid, since $H/L$ decreases
with $q$ as $\lambda_n<\lambda_k$.
It takes the part of the grid at or
above $q_0$ to itself. Starting at one
and iterating downward reaches a fixed
point after finitely many changes.
Use that point's strict rule. It has
all the proposed symmetries, all
prices follow from (235), and the best
response and private review checks are
those of 956. Each revision is strictly
preferred by the controller to every
order without revision. Every current
agreement beats withdrawal and the
customer consents on the usual tie.
The revision fraction tends almost
surely to $q\ge1/6$ and all goals
recur, by the same conditional draw
argument. The remaining weight choices
are primitive finite settings. Neither
mixing goals nor continual innovations
in the set of admissible interests are
being used.

At each fixed $k,n$ choose enough radius
to reach every $w_j+u$, the quadratic
work and private stocks of 856 at that
radius and the same combat provision.
The menu has finitely many instructions,
but exact real orientations may be hard
to store. With the strict inequalities
and a positive margin below half spacing
both solutions persist in a neighborhood
by continuity of the two finite systems
for $V,J$ as in 858. In particular one
can use rational approximations of all
directions with centered demands,
rational discount and sufficient physical
grid resolution. The uniform lower bound
on the **chance of a change** is unchanged
if one retains the same finite equiprobable
labels and their decisions. This uses
finite resources in each example, without
a common resource bound over the family.
The cost of representational restriction
is that the next customer can buy a small
continuing movement on two issues only
by inducing large movement on two others.
Those movements are acceptable in the
active equilibrium because their effects
on expected service are undone much
more quickly. The frozen equilibrium
lacks exactly that expectation of reversal.
