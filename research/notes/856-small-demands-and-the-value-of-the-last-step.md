# Small demands and the value of the last step

If a supplier wants a weaker intervention
than a single step in the objective
register of 852, might it still pay
for an enduring change? The operator
and the supplier can choose the size
of today's adjustment freely. The
scarcity is in representing **future**
objectives. Here is a way to calculate
the endogenous threshold, allowing for
later agreements at adjacent weights.

Use stationary public operating weights
in any finite set $G\subset[-M,M]$,
with actual preference $w x+d$ and
quadratic opportunity cost $x^2/2$.
The independent fresh demand $u$ has
a bounded centered law, $|u|\le B$.
Current orders include all $w+u$ for
$w\in G$, and production range
$N\ge M+B$ is physical. This extra
resolution can be implemented with
rational denominators by scaling
batches and packs in 842 when the
law is finite rational. Otherwise it
is the continuous idealization of 843.
Transfer stocks on either side cover
$2BNT$ and contested depots cover every
current assignment and work expense.
As in 852 the operator has the proposal
and no credible threats after the draw.
It can choose any available criterion
in exchange, and can also offer a
current order alone.

## The endogenous threshold problem

Look for stationary strategies with no
unpaid changes on refusal or at a private
review, withdrawal service independent
of the demand and pricing at the
customer's true participation value.
Write $J(w),V(w)$ for expected return
and adjustment from the opening at $w$.
Let

$$
    H(v)=\max_{y\in G}\{J(y)+(v-y)V(y)\},\qquad
    z(w,u)\in\arg\max_{y\in G}
                       \{J(y)+(w+u-y)V(y)\}.
$$

Use the ordinary order $x=w+u$ and
implement $z$ as next criterion. In
this class the implementing equations
are

$$
 \begin{aligned}
    J(w)&=(w^2+\mathbb E u^2)/2
                      +\delta\mathbb E H(w+u),\\
    V(w)&=w+\delta\mathbb E V(z(w,u)),\\
    s(w,u)&=u^2+\delta u[V(z(w,u))-V(w)] .                      \tag{235}
 \end{aligned}
$$

For verification use the definition
of $H$ at the maximizing choice in
the first equation. These equations
give actual service and income by the
same bounded linear iteration as in
852. Taking the maximizers chosen at
$w+u$ as feasible at $r+u$ shows

$$
      J(r)-J(w)-(r-w)V(w)\ge (r-w)^2/2 .                        \tag{236}
$$

Thus the actual $w$ wins strictly at
every unassisted review and on withdrawal.
Participation gives the indicated price
and (235) attains the joint maximum
including lotteries. Its gain in the
old criterion is at least $u^2/2$
from the current order alone. As before,
strict preference for a negotiated
continuing change over an ordinary
current order requires a strictly
better continuation in $H$. These
calculations verify equilibrium from
any solution of (235). They also show
why these equations are necessary
in the specified strategy class.

Order the weights $w_0<\cdots<w_k$.
By (236) in both directions,
$V(w_{j+1})-V(w_j)\ge w_{j+1}-w_j>0$.
The two consecutive lines defining
$H$ intersect at

$$
   b_j=w_{j+1}-
        \frac{J(w_{j+1})-J(w_j)-(w_{j+1}-w_j)V(w_j)}
             {V(w_{j+1})-V(w_j)}
             \ \in(w_j,w_{j+1}).                              \tag{237}
$$

These intersections are strictly
ordered. Between successive intersections
the corresponding line wins against
both neighbors and thus against every
other line by iterated comparison.
At an intersection only the two
neighbors tie. Farther than the outer
intersections the outer lines win.
Consequently $z(w,u)$ is obtained by
locating $w+u$ between the realized
thresholds. The thresholds are not
assumed to bisect the intervals.

## Exact freezing below half a step

Suppose $G$ has at least two weights
and minimum spacing $h_0$. If
$B<h_0/2$, **every** solution of
(235) keeps the same goal almost
surely at each state. The stationary
solution has
$J_f(w)=T(w^2+\mathbb E u^2)/2$,
$V_f(w)=Tw$, $s=u^2$. To see existence,
these values give midpoint thresholds
so that all demands stay inside their
current cell. The same solution still
exists for $B=h_0/2$ with retention at
ties. For larger $B$ the completely
frozen solution fails when the actual
support can cross a midpoint from a
permitted weight.

**Proof of necessity below the threshold.**
Draw an arrow $w\to y$ for a distinct
next weight selected with positive
probability. If there is randomization
at ties include every positive probability
branch. By (237) only immediate
neighbors can be reached. Between any
two neighbors arrows cannot go both
ways because demands of radius $B$
from the two sides cannot both reach
their common threshold. Thus the
finite graph has no directed cycles.
If any arrow exists, some state $w$
has at least one arrow out and all
its distinct successors have none,
by following a longest directed path.
Those successors therefore give the
frozen values at their own weights.

At this $w$ write $E$ for the event
of a change, $p=\Pr(E)>0$, $D=z-w$
and use $\mathbb E_E$ for expectation
**conditional** on $E$. Write
$g=J(w)-J_f(w)$, $\ell=V(w)-Tw$,
$\theta=\delta p/(1-\delta+\delta p)
\in(0,1)$. Choosing $w$ itself as an
alternative in $H(w+u)$ gives $g\ge0$
by centering of $u$. But (235) implies

$$
 \begin{aligned}
  \ell&=\theta T\mathbb E_E D,\\
  g&=\theta T\left[
      \mathbb E_E(Du)-\theta(\mathbb E_E D)(\mathbb E_E u)
                                    -\mathbb E_E D^2/2\right].  \tag{238}
 \end{aligned}
$$

Indeed the continuation at a changed
weight relative to the frozen tangent
at $w$ differs by $T(Du-D^2/2)$,
whereas on retention it differs by
$g+u\ell$. Use
$\mathbb E[u\mathbf1_{E^c}]=-p\mathbb E_E u$
to solve for $g$. By Cauchy–Schwarz
the first two terms inside the brackets
are at most
$\sqrt{\mathbb E_E D^2\,\mathbb E_E u^2}$.
For example replace $u$ by
$u-\theta\mathbb E_E u$ in the inner
product and note that its second moment
can only decrease. Since $|D|\ge h_0$
on $E$, this bound is at most
$(B/h_0)\mathbb E_E D^2$, strictly
below the last term's absolute size.
This contradicts $g\ge0$.

The argument rules out self-supporting
revision in this class even when a
customer cares for a very long time
about its interest. Independent perfect
orders at all dates keep the relationship
peaceful and useful. A denser utility
menu can reopen the trade in future
priorities. At a unit grid and unit
demands 852 gave the opposite strict
incentive throughout the interior.
