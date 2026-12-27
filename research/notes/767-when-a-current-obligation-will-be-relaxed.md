# When a current obligation will be relaxed

Use the continuing service problem of
[766](766-a-lesson-with-a-continuing-use.md). Call a
season **active** when the worker has a positive chance
of negotiating a genuine change. This may or may not
happen in that season. The controller can select the
next goal in either case.

## The fate of an active goal

In every stationary equilibrium, **after any active season
all later seasons use $k=0$**. The negotiated change rate
then equals $\bar z$ each season. The extra protection of
the old task disappears, though the old task still gets
its product whenever no job is completed.

**Proof.** Begin with the lowest service concern $k=0$,
which is fully capable of adopting a higher one. In its
evaluation the excess over the constant $\rho$ is
$B(z)$, strictly increasing throughout. Let $P$ be
the supremum of normalized expected excess over all
starting weights, $P_0$ the excess starting at zero.
By (408) and the optimizing next choice in 766,

$$
              B(\bar z)\ge P\ge P_0=r_0 B(\bar z)+\beta P .
$$

Thus all these bounds are equal. Starting at zero
achieves the largest possible displacement every
season almost surely, since every expected shortfall
is nonnegative with a positive discount weight.
It requires actual weight zero in each season,
by strict monotonicity of $q$ on the active region.

For any active $k<t_0$, (410) implies that $F_k(z)$
is also strictly increasing on the entire interval.
This holder can obtain its own maximum on **every**
future date by selecting zero. No other outcome can
match it. Thus the transition is necessary, even
if the current job never materializes. On failure
a positive active weight changes alone, a zero one
retains. On success there is a genuine client change
in either case. In an unlimited career after reaching
zero there are almost surely infinitely many negotiated
changes, since the chance of going $n$ seasons without
one is $(1-\bar z)^n$. The probability of retaining
a particular installed client goal for at least the
next $n$ seasons has precisely that same tail.
This frequency statement is distinct from retention
of the underlying weight.

## How protective must the old goal be to last?

For a first active season at displacement $z$, define
the normalized returns beginning **there**,

$$
     Z(z)=r_0z+\beta\bar z,\qquad
     G(z)=r_0 B(z)+\beta B(\bar z),\qquad
     D(k)=\max_{0\le z\le\bar z}\{G(z)-kZ(z)\}.                 \tag{411}
$$

Use $z=0$ in the maximization as a limiting point.
Actual service loss is $Z(z)$ and the excess in (409)
is $G(z)-kZ(z)$. Let

$$
         R_b=B(\bar z)/\bar z,\qquad k_h=B'(0).
$$

There is a unique cutoff $k_P$ with

$$
         R_b<k_P<k_h,\qquad D(k_P)=0.                           \tag{412}
$$

Indeed $D$ is continuous and decreases at least
$\beta\bar z$ per unit of $k$. At $R_b$ a strictly
interior $z$ gives positive gain by strict concavity.
At $k_h$ all choices lose since $B(\bar z)<k_h\bar z$
and no current choice gives a positive gain. In particular
$k_P>t_0$ and the maximizing $z_P$ at $k_P$ is the unique
interior solution of

$$
              B'(z_P)=k_P=G(z_P)/Z(z_P).                        \tag{413}
$$

The best available **next** sequence from any inactive
holder has the following classification.

* For $k<k_P$ it strictly wants activity starting **next
  season**, even when it would never take the first
  client's offer at the current weight. The selected
  displacement $z(k)$ maximizes $B(z)-kz$.
  It equals $\bar z$ at $k\le B'(\bar z)$ and solves
  $B'(z)=k$ above this level. Use $q^{-1}(z(k))$ as
  the next service weight.
* For $k>k_P$ it wants no activity ever. It can keep its
  own weight forever. It can also choose another weight
  supporting that path. Preference for lasting protection
  alone need not specify literal identity of the goal.
* At $k=k_P$ immediate activation at $z_P$ and perpetual
  service both maximize its score. Delayed activation
  can also tie. Any positive probability of activation
  requires the **first** active season to use $z_P$ on
  those paths.

For proof, a holder at $\bar k$ can ensure that full
service persists. In its own evaluation each season's
excess is nonpositive and strictly negative at positive
displacement. Its current flow excess is zero. If $H$
is its best normalized continuation excess, then
$0\ge H\ge\beta H$ by the possibility of selecting
itself. Thus its continuation never loses service.
This provides an actual available zero for any
evaluating $k$. Any other sequence is valued by
conditioning on the first active season, with zero
increment on inactive seasons. On a first activation
after $n$ inactive seasons starting from the prospective
next state, its increment is $\beta^n[G(z)-kZ(z)]$.
The active result already proved supplies this entire
tail. This is bounded by $\max(0,D(k))$, which is
achieved by the stated choices. If $D(k)>0$ the
maximizer uses $z>0$, and any delay or any different
$z$ strictly loses. For $D(k)=0$ strict concavity gives
the tie restriction.

An equilibrium actually exists. Use the choices above
and keep at the inactive tie, choosing the same next
weight on each sale and refusal at a given incumbent.
Use the current offers of 766. The proposed responses
give exactly the optimizing sequences just verified,
including on a deviation to any other weight. Neither
proposer can improve its share by sacrificing continuation
value. A holder who retains through successive failures
cannot improve by planning a later deviation, by
truncation with bounded flows and $\beta<1$. This
verifies the choices without requiring the right
to bind any later change.

## Patience and the temptation to change now

At a fixed inactive $k\in(R_b,k_h)$ write
$u_k=\max F_k(z)>0$, $v_k=F_k(\bar z)<0$.
The strict test for becoming active at the next appointment
is

$$
                    \beta<\frac{u_k}{u_k-v_k}.                 \tag{414}
$$

Thus increasing patience **discourages** a first
change by this holder. The next goal will itself want
greater exposure to changes, which this holder foresees.
It likes a little diversion, but dislikes what follows.
In particular $k_P$ falls strictly from $k_h$ to $R_b$
as $\beta$ increases from zero to one. This follows
by testing the sign at the previous root and using
(411) in the limits. The best first displacement
$z_P$ rises strictly from zero to the unique solution
of $B'(z)=R_b$. The associated $Z_P=Z(z_P)$ rises
strictly from zero to $\bar z$.

For example use $\beta=.9$. The active region ends
near .062. A $k=.20$ holder attracts no investment
now but strictly wants to give the next worker the
most favorable possible invitation. It would make
the change even if it could instead keep its present
service with certainty for another period. A holder
at $.50$ wants all service to continue indefinitely.
Both can offer the same controller and terms.
Neither faces an external expense for refusing.
