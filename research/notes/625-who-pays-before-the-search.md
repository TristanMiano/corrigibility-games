# Who pays before the search?

What if the worker can also choose its position
**before surveying**? It is the party whose effort
matters. An earlier worker change can affect that
choice even if a later change could obtain the same
release terms. In the game of
[623](623-the-other-party-can-change-its-stand.md)
both principals can now pay the same initial expense
from their own stores. We begin with the two free
public appointments after a find. Keep $0<\rho<1$,
$d\ge M=1$, the divisible setting with trade on a
binding positive demand, and the equal-strength depot.

The worker observes the owner's actual early choice.
It can keep its goal or pay $c_B>0$ to choose a
schedule $y(x)$ as in (26). It then chooses the extent
of the survey. Its release penalty is on **outcomes**
with release even if a further change intervenes.
This differs from a promise to switch later without
changing the present evaluation of the survey. Both
sides know the potential capacity when the survey
succeeds. Suppose a short rule of the discovered
capacity can be installed and understood. Take .01
as the cost for either party in the examples. A
worker can ask whether a stricter unobserved private
policy could do as well. Without the observed new
criterion the owner still expects the prior willingness
to release. We keep inspection and the actual public
visits here.

## A return for search and a return to the earlier worker

Write $k=k(x)$, $z=(x-k)_+$, $g=h-k\ge0$, and
take $0\le y\le z$. This restriction loses no product
or search incentive. A demand above $z$ would yield
no sale and no perceived return. Capping it at $z$
leaves the latter at zero and permits receipt of $z$
on a positive job. Ignore zero jobs with no profitable
first change. Define $s=z-y$.

* On a worker-first appointment the worker can raise
  the demand to $z$ and get that amount net of the
  real cost of release. This yields $s$ under the goal
  that actually chose to survey. On a tie it can
  keep $y=z$ and obtain the same physical return.
* With the owner moving first, on $x-y>h$ it can
  install $F_{x-y}$ and leave exactly $y$. Its
  current gain is $x-y-h>0$. The worker had already
  changed to a release criterion that gets zero from
  this job. With no such move the worker would raise
  the demand on its appointment. On $x-y\le h$ the
  owner would not pay and the worker obtains the
  full $z$. A direct cap or a new ordinary assignment
  cannot pay more to the acting owner. A worker that
  privately changes again but still releases must
  count its $y$ under the criterion contemplating the
  private move.

Thus the worker's perceived receipt $v_x$ at survey
time and its actual physical return $w_x$ net of
release cost satisfy

$$
 (v_x,w_x)=
 \begin{cases}
   (s,z) & 0\le s\le\min(g,z),\\
   (\rho s,z-(1-\rho)s)&g<s\le z.
 \end{cases}                                                     \tag{37}
$$

Write $v=E v_X$, $w=E w_X$. The survey decision is
$u=e(v)$. The original worker chooses its early goal
to maximize $uw-C(u)-c_B$ compared with keeping $y=0$
without the fee. That default has $v=w$. The owner's
product before its own edit expense is
$u(E[X{\bf1}_{x>k}]-w)$, using $X$ for the realized
capacity in the event. Its initial waiting value for
$k=h=K$ further deducts $uK S(K)$ as in (1).
Since $w_x\ge v_x$, (18) still bounds the owner's
product in this extension even though the worker
can change **before** choosing effort. This is a new
check of the hypothesis needed for the bound.

## The best commitment without distinct protection

Take $k=h$ constant and put $G=G(k)$. In (37)
$v=\rho E s$ and $w=G-(1-\rho)v/\rho$ including at
$s=0$. Any $0\le v\le\rho G$ can be obtained, e.g.
by setting $s$ proportional to $z$. The unchanged
worker searches with $u_0=e(\rho G)$. The worker
that first changes can obtain at most $u_0$ and
prefers the **smallest** incentive supporting a
given positive effort, $v=I+Au$. Its return before
paying for the new goal is then

$$
      u(G-I/\rho)-\frac{A(2-\rho)}{2\rho}u^2 .                   \tag{38}
$$

Optimize (38) on $[0,u_0]$. The optimum is
$u_*=\min(1,\max(0,(\rho G-I)/(A(2-\rho))))$.
This is already at most $u_0$. Compare (38) there
less $c_B$ with the waiting profit $P(\rho G)$ in
(10). Keep at equality. The comparison also covers
zero search, at which the worker would not pay.

When $0<u_0<1$, the difference before fees is

$$
       \frac{A u_0^2}2
          \left(\frac{1}{\rho(2-\rho)}-1\right)>0 .
$$

The old worker can prefer **strictly less survey**
after increasing its own resistance to surrendering
the input. It can keep more from the owner on the
projects still found. When $\rho G\ge I+(2-\rho)A$
it can have both full effort and an additional
$(1-\rho)(G-(I+A)/\rho)$ before fees. For example
at $k=.10$, $\rho=.72$, it wants $E y=.225$,
gaining .063 before paying .01. At $\rho=.25$,
$k=0$, the improvement with $u_0=75/98$ is less
than .01 and it waits for an actual find.

These comparisons describe a best response to
**each** owner choice. At $k=h=K$ the worker cannot
restore the missing search if $\rho G(K)\le I$.
A promise to install a release objective only
after survey, under binding automatic execution
arranged in advance, would be a different instrument.

## An exact worker response with conditional protection

Assume the distribution of $x$ is nonatomic and both
parties can set measurable tables. Keep the deterministic
job split. We can solve the worker's **whole** early
choice as a one-dimensional maximization, even when
the best demand is different across jobs.

Write $Z=E z$, $a=\min(g,z)$, $A_0=E a$ and
$D=(\rho z-a)_+$. The largest achievable perceived
return is $V=A_0+E D$ by (37). For every
$0\le v\le V$, the largest physical return per
find is $Z-L(v)$, where

* $L(v)=0$ through $v=A_0$.
* For larger $v$, buy $v-A_0$ units from the measure
  $D(x)dP(x)$ in increasing order of the price
  $(1-\rho)z(x)/D(x)$ on its positive support.
  $L(v)$ is their total price.

To prove this, start with $s=a$. This achieves
$(v,w)=(A_0,Z)$ and scaling $s$ down gives all
smaller incentives without lowering $w$. Increasing
$v_x$ beyond $a$ requires $D>0$ and the second
branch of (37). The local loss per increment at
any such $s$ is

$$
       \frac{(1-\rho)s}{\rho s-a}
                 \ \ge\ \frac{(1-\rho)z}{\rho z-a}.              \tag{39}
$$

The ratio falls weakly in $s$. At $s=z$ it is the
listed price. Since negative increments elsewhere
only increase what has to be purchased, the stated
cost is a lower bound. More explicitly, against the
price threshold of the cheapest set of the required
mass, each omitted unit from that set saves no more
than the threshold, and each replacement from
outside costs at least the threshold. A level set
can be split at the required mass by nonatomicity,
e.g. by taking an initial interval in $x$ within
that level. Choose $s=z$ on the purchased set and
$a$ elsewhere. This attains the bound. If the
whole measure is needed, take all of it. The total
cost is finite as the unit price integrated against
$D\,dP$ is at most $(1-\rho)Z$.

The increasing marginal price makes $L$ convex,
nondecreasing and continuous, with continuity
at $V$ by integrability. For $V>I$ the best value
through an early worker change before its fee is

$$
        \max_{0\le u\le e(V)}
             \{u[Z-L(I+Au)]-C(u)\}.                              \tag{40}
$$

For positive effort use the smallest sufficient
incentive. At zero this expression is zero. If
$V\le I$ only zero is available. The negative of
the objective in (40) is strictly convex because
$uL(I+Au)$ is convex on the interval (multiply
the nonnegative increasing convex function by a
nonnegative increasing linear one), and $C$ is
strictly convex. Thus the maximizing effort is
unique although the schedules need not be.
Compare with the actual unchanged-worker profit
$P(E v_X|_{y=0})$ and deduct $c_B$ on the changed
branch. If the maximizing schedule is itself the
unchanged one, paying cannot improve it. This
also makes the fee comparison valid with the
unchanged schedule included in the maximization.

A useful case of (40) is $A_0\ge I+A$ and
$Z>I+A$. The worker can obtain **all** $Z$ and
still induce full search. It can do so by
$s=a$, i.e. by demanding just enough on large
jobs to make preemption unattractive. This
response is optimal since $uZ-C(u)$ increases
up to one. It is strictly purchased when
$Z-C(1)-c_B$ exceeds the waiting profit. At
$k=0$, $h=.25$, $\rho=.10$ one has
$A_0=.21875$, $Z=.5$. The unaltered worker would
not survey at all since $v=.05+.45(.25)^2$.
The worker that changes gets .3702. This is a
reason **to create** a demanding preference before
search because doing so enables a search its own
prior ranking would never have made. It leaves
zero product for an owner who had hoped to use
its lead on large discoveries. The owner can
anticipate this. The example is a best response,
not yet an equilibrium of the whole game.
