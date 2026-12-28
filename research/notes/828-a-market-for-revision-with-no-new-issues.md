# A market for revision with no new issues

In [827](827-new-partners-with-old-and-opposing-interests.md)
two parties with given overlap $c$ choose
between ordinary adjustment, an actual new
goal, and retaining the previous terms.
Even the outside value of supplier service
depends on the future behavior of all other
parties. This determines whether any of
these bargains occurs repeatedly.

## Relative demand

Conditional on the controller's direction
$p$, a fresh uniform $u$ has overlap $c$
with density

$$
        f_d(c)=
        \frac{(1-c^2)^{(d-3)/2}}
             {\int_{-1}^1(1-x^2)^{(d-3)/2}dx},\quad -1<c<1 .
                                                                    \tag{123}
$$

This follows by slicing the unit sphere at
polar angle $\theta$ with area proportional
to $\sin^{d-2}\theta\,d\theta$. Conditional
on $c$, the perpendicular direction $e$ is
uniform in the orthogonal unit sphere,
including two equally likely signs at $d=2$.
Both statements hold whatever the previous
revisions. Let

$$
          g(B)=\int_{-1}^1 (O(c,B)-B) f_d(c)\,dc,\qquad
          D(B)=\sqrt{\Delta(2B+\Delta)} .                      \tag{124}
$$

Since the perpendicular term in (122)
has mean zero given $c$, the whole expected
vector including continuation is
$(B+g(B))p$ when the forecast in 827 is
used. The map is therefore closed on scalar
forecasts even though all future interests
overlap.

The gain $g$ is continuous and nondecreasing,
$0\le g\le\Delta$. To see monotonicity
subtract $Bp$ from a release vector, writing
the increment in the span of $p,e$ as
$x p+y e$. We need only $x\ge0,y\ge0$.
The controller maximizes $x$ subject to

$$
        0\le x\le\Delta,\qquad
        c x+s y\ge h,\qquad
        x^2+y^2\le\Delta^2+2B(\Delta-x).                       \tag{125}
$$

Withdrawal gives gain zero. Every feasible
increment remains so at a larger $B$. If
$x<\Delta$, strict increase of $B$ makes
room for extra gain, adjusting $y$ as
needed when $s>0$. Continuity of the mean
follows from bounded convergence using
(121)–(122): the exceptional $c$ at a
change of branch are a null set for each
fixed $B$. The fact that their **number**
is finite matters even where the conditional
optimizer has a jump.

## Fractions of encounters

If $h\ge D(B)$ there is almost surely no
agreement. Equality can allow a tie at
$c=0$. For $0<h<D(B)$ the agreement
interval has endpoints

$$
     c_-=-\sqrt{1-(h/D(B))^2},\qquad
     c_+=
       \begin{cases}
       1 & h\le\Delta,\\
       (B+\Delta-h)/B
           &\Delta<h<D(B)^2/(B+\Delta),\\
       -c_- & D(B)^2/(B+\Delta)\le h<D(B).
       \end{cases}                                              \tag{126}
$$

Indeed $H(c,B)$ rises up to $c=0$, then
falls, switching at $c=B/(B+\Delta)$ to a
straight segment ending at $H(1,B)=\Delta$.
This gives the roots and the stated ordering.
Disregarding the zero-probability endpoints,
integrate (123) from $c_-$ to
$\min(c_+,h/\Delta)$ for genuine amendments,
and from $h/\Delta$ to 1 if $h<\Delta$
for agreements retaining the old direction.
The rest withdraw. Every such agreement is
strict for the old holder almost surely.
The supplier receives a strict gain on
the interior of ordinary trade and is tied
on amendments. If $0<h<D(B)$ both withdrawal
and actual revision have positive probability
and $g(B)>0$. With $h<\Delta$ all **three**
outcomes occur. The rates are conditional
on a consistent forecast to be determined
next. The process of relative overlaps is
independent with this common distribution:
at each draw the conditional law is (123)
regardless of all past choices. Thus for
a stationary solution the fractions are
also the almost sure long-run frequencies
by the law of large numbers. They are
frequencies in one interacting system,
not a proportion of a population bearing
a particular inherited objective.

## Existence and the participation frontier

Write $B_0=AT$, $w=\delta T$. A stationary
proportional forecast is an equilibrium
value exactly at the roots

$$
      B=B_0+w g(B),\qquad
      B_0\le B\le B_0+w\Delta,\qquad K=B+g(B).                 \tag{127}
$$

Indeed these equations are $B=A+\delta K$
and the identity for expected product.
The public strategies are the optimizing
proposals, acceptances and conversions
of 827, conditional on the actual overlap.
After withdrawal keep the old direction.
The next forecast holds for all installed
directions under these choices, since
iteration leaves a remainder bounded in
norm by $\delta^n RT$. At each site an
unbound holder can optimize both present
product and future expectation with its
own criterion. Given that policy after
approval and rejection, any current agreement
faces the exact constraint (120), including
current delegates and split assignments.
Check assent with the indicated outside
value. As in 791 no finite or infinite
deviation while retaining authority improves
this comparison, by geometric truncation.
Contest and off-path checks are as in 827.
This proves existence at each root, without
classifying all history-dependent equilibria.

By continuity and monotonicity in (124),
iteration of (127) from its two endpoints
gives the least and greatest roots. In a
finite market ending in independent production
the same law gives the lower iteration:
at every next state before the demand draw
the vector is proportional by backward
induction, using the same unique maximizing
direction almost surely. There is no
assumption of a uniform distribution of
**controller** preferences in these claims.

If $h<D(B_0)$ every root is active. If
$h\ge D(B_0)$ the inactive one is available.
For that case there is a larger active
root exactly at

$$
          w\ \ge\ \min_{\{B>B_0:\ g(B)>0\}}
                         \frac{B-B_0}{g(B)} .                  \tag{128}
$$

The comparison allows independent variation
of $B_0,w$ by changing $A,\delta$ together
and keeping $\Delta$ fixed. To prove that
the minimum exists, note that $D(B)\to\infty$
whereas $g$ is bounded. At the left boundary
of its positive range the ratio diverges
by continuity if that boundary exceeds
$B_0$. At $h=D(B_0)$ a little more is
needed. Near $B_0$ (126) restricts active
overlaps to $|c|=O(\sqrt{B-B_0})$. This
uses $D(B_0)>D(B_0)^2/(B_0+\Delta)$.
There is no ordinary agreement there,
and the formula for the constrained gain
in (122) is smooth in a neighborhood
of $c=0,B=B_0$, since $B_0>0$.
At $B=B_0$ its unconstrained-in-sign
gain is nonpositive on that neighborhood
by (121). Thus on the active range it
is at most a constant times $B-B_0$.
The density is bounded near zero.
Consequently $g(B)=O((B-B_0)^{3/2})$
and the ratio again diverges. The
continuous ratio attains a minimum and
takes every value from it to infinity.
The equation at $w$ automatically places
$B$ in the interval of (127). This
proves (128), including a positive active
root at the boundary, and at least two
active roots when the comparison in
(128) is strict. A known deadline instead
selects permanent withdrawal at
$h\ge D(B_0)$.

For a constructive way to vary these
conditions, a more valuable alternative use
of the supplier's tool raises $h$. It
reduces the set of agreements at fixed $B$
and weakly reduces $g(B)$ by (125).
It therefore reduces the greatest
consistent $B$ weakly by iteration.
Ordinary agreements shrink and withdrawals
expand. The amendment frequency can move
either way: near zero expense many aligned
transactions need no amendment, while above
$\Delta$ all remaining deals require one,
and above the maximum reachable $D$ none
are possible. The exact test between two
parameter values is (126) with their
respective consistent forecasts. The
preceding comparison of alternative uses
does not by itself give the controller a
way or a reason to raise a supplier's cost.

To verify the possible **increase** rigorously,
as $h$ decreases to zero the amendment
probability tends to $1/2$ by (126),
uniformly over $B\ge B_0$. For small
positive $h$ the additional mass from
$0<c<h/\Delta$ is asymptotic to
$f_d(0)h/\Delta$. The withdrawal mass lost
at the negative end is
$O((h/D(B_0))^{d-1})$, by integrating
(123) near $-1$. For $d>2$ the additional
mass dominates. For $d=2$ the lost mass
is $\arcsin(h/D(B))/\pi$ while the
added mass is $\arcsin(h/\Delta)/\pi$,
strictly greater since $D(B)>\Delta$.
Thus the amendment fraction is strictly
above $1/2$ for sufficiently small
positive cost. Some increase of expense
raises this fraction despite weakly reducing
total agreement. Still higher costs can
shut down both types completely.

As a concrete active case take $d=2$,
$A=1,R=3,\delta=1/2,h=1$. Then
$2\le B\le4$ and $D(B)\ge\sqrt{12}$,
so every forecast is active. Exactly
$1/3$ of meetings make the unchanged
agreement, $\arcsin(1/D(B))/\pi$ withdraw,
and the remaining fraction exceeding
$1/2$ make genuine changes. Replacing
$h=1$ by $h=5$ shuts the market since
$D(4)=\sqrt{20}<5$. In both comparisons
the physical combat advantage of either
party remains less than the lost private
production in 827.
