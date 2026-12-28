# How much opposition a coalition needs

In [984](984-many-owners-preparing-for-the-same-negotiation.md) suppose at least two
owners have different probabilities of making the
renewal proposal. Could the owners still charge a
customer for a full enduring amendment in the face
of all the intervening personal and negotiated writes?
For a proposed service target $v$ put $r=\|v\|>0$,
and denote the next review's discount sum by $T'>0$.
Write

$$
   A=\max_i\gamma_i,\quad B=\min_i\gamma_i,\qquad
          l=\sqrt{2k/(mT')}.
$$

Here $0<B<A<1$. For $m\ge3$ use (590) and
$A\le m/((m-1)D)$. For two owners the larger
coefficient in (475) is at most $4/5$.
All incoming coefficients are negotiable. First
assume sufficient range and the unrestricted
continuations of 984.

## A necessary negative contribution

Attainment of the full earlier service bound
requires that the next opening weights $p_i$
satisfy exactly

$$
         \sum_i\gamma_i p_i=v,\qquad
                    \|\sum_i p_i-v\|\le l .                  \tag{592}
$$

Indeed with a fee paid one loses at least that
positive cost. With the free preparations the
expected future combined score in aggregate target
$v$ loses $\tfrac m2 T'\|w-v\|^2$. Equation (587)
determines when suppression is declined under the
given tie rule. These comparisons apply to each
realization of an approved lottery, since no other
realization can give more than the full bound.
Conversely at (592) the expected joint target is
delivered with no fee.

Project along $v/r$. Let $X$ be the sum of positive
projections of the incoming $p_i$, and $Y$ the
absolute sum of their negative projections.
Then $r\le A X-B Y$ and $X-Y\le r+l$.
Consequently the following are **independently
sharp** lower bounds, attained together:

$$
 \begin{aligned}
       Y&\ge\frac{[r-A(r+l)]_+}{A-B},\\
       \sum_i\|p_i\|&\ge
             t+2\frac{r-A t}{A-B},
                  \qquad t=\min(r+l,r/A).                     \tag{593}
 \end{aligned}
$$

For the second, the total norm is at least $X+Y$.
If $X-Y\le r/A$, write this as
$X-Y+2Y$ and use
$Y\ge(r-A(X-Y))/(A-B)$, giving a decreasing
function of $X-Y$. For $X-Y>r/A$ simply use
$X+Y\ge X-Y$. To attain both bounds let the
owner with coefficient $A$ take weight $(t+y)v/r$
and one with $B$ take $-y v/r$ for
$y=(r-A t)/(A-B)$. Give the others zero.
This meets (592), including the lower bound
on the projection of the sum.

Thus avoiding any negative projection is possible
iff $l\ge(1/A-1)r$. This is also exactly the
condition for avoiding every **negative pairwise
inner product**. Such a list of incoming goals
has $\|\sum_i\gamma_i p_i\|\le A\|\sum_i p_i\|$
by expanding the squares. The same construction
with $y=0$ suffices. With strict slack give all
owners small positive weights and adjust the
largest one. Requiring identical goals instead
has threshold $(1/\bar\gamma-1)r$, by direct
substitution. All these thresholds concern the
preparations they anticipate. At a threshold
requiring the decision against suppression on a
tie, the alternative choice can remove attainment.

## Dependence on size and the available spread of power

Let $\Delta=\max_i\theta_i-\min_i\theta_i>0$. Exactly

$$
        A-B=\frac{m\Delta}
                   {D(m-\max_i\theta_i)(m-\min_i\theta_i)} .
                                                                    \tag{594}
$$

Thus $A=(1+O(1/m))/m$ and
$A-B=(1+O(1/m))\Delta/m^2$, uniformly in
the degree of asymmetry, by (590). For $l/r$
bounded independently of $m$, any exact
maximizing list therefore needs at least
$(1+O(1/m))m^2 r/\Delta$ total opposition
measured in projections against the service.
Here the expression gives the asymptotic value of
the **minimum**. The sum of all incoming norms
has twice that leading value. Near-equal power
increases the burden even when the purchaser's
actual desired output stays unchanged.
For a fixed list of $m$ agents as $\Delta\to0$,
(593) also diverges if
$l/r$ is strictly below the limiting
$1/\bar\gamma-1$. The opening weights are
measured relative to the common fixed private
unit. Rescaling each entire goal separately would
not alter this requirement.

A convenient implementation avoiding any suppression
tie uses $t=r$ instead of the minimizing $t$.
Write $\hat y=(1-A)/(A-B)$. Give an owner with
the most proposal power $(1+\hat y)v$, one
with the least $-\hat y v$ and all others
zero. Then both sums in (592) equal $v$ and
(587) vanishes. It is strictly optimal to leave
the personal writes available at every $k>0$.
At $v=0$ take the all-zero list. This implementation
requires only two offices willing to take very
strong active priorities and a real role for the
others in later preparation and negotiation.
An opening with zero public coefficient still
values its private goods and can strictly prefer
a public priority at its upcoming personal review.
It neither loses agency nor leaves the game.

When all proposal probabilities are equal, (586)
forces $w=\bar\gamma P$. Then there is no way to
independently calibrate $w$ and $P$ by making the
incoming goals larger in opposite directions.
At $l<(1/\bar\gamma-1)r$ no list satisfies (592)
under the proposed continuation. At an exogenous
last review the calculation applies directly since
there is no subsequent requirement to solve.
At longer symmetric horizons further adjustments
can feed back to (585). This argument diagnoses
the obstruction at a review given the efficient
renewal premise of 984. It does not solve all
symmetric continuations after that premise fails.
