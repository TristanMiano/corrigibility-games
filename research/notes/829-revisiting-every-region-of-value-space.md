# Revisiting every region of value space

Consider any active stationary proportional
solution of [828](828-a-market-for-revision-with-no-new-issues.md).
A single negotiated goal never turns the
current controller by as much as a right
angle, since $\rho=\arccos(B/M)<\pi/2$.
Can repeated amendments take it into
every neighborhood of the opposite goal?

## A uniform component in the transition

Let $P$ denote the transition of the
installed unit direction from one opening
to the next. The rule uses the overlap
$c$ with density (123), the independent
uniform transverse direction and (122),
including $\alpha=0$ on retention. Write
$\mu$ for normalized area on the sphere.
It is an invariant probability: starting
from uniform $p$, the joint law of $p,u$
and the chosen new direction is rotationally
invariant, and its marginal on the new
sphere is uniform. There is also no
preferred orientation from earlier
disagreements.

In an active solution $0<h<D(B)$ there
is a full open interval around $c=0$
with genuine amendments. At zero,

$$
          \alpha(0,B)=\arcsin(h/M)>0,\qquad
          \partial_c\alpha(0,B)
              =-1+\frac{B}{\sqrt{M^2-h^2}}<0.                  \tag{129}
$$

On a sufficiently small closed interval
about zero the derivative is therefore
bounded, continuous and separated from
zero. The image contains a nontrivial
interval $[l,u]$ strictly between zero
and $\rho$. By changing variables from
$c$ to $\alpha$ and using the conditional
uniform transverse direction,
$P(p,dq)$ dominates

$$
       \eta\,\mathbf1_{\{l<\angle(p,q)<u\}}\mu(dq)
$$

for some $\eta>0$, the same for all $p$.
The density in (123) is bounded below
on that small interval and uniform polar
area has bounded density in angle away
from the endpoints. This works also for
the two signs on the circle.

Set $\epsilon=(u-l)/4$. For any $p,q$
at angular distance below $\epsilon$,
the shell of intermediate directions
at angles $(l+\epsilon,u-\epsilon)$ from
$p$ lies in both original shells by
the triangle inequality. It has a fixed
positive $\mu$-measure. Two transitions
therefore have a density component
bounded below by a constant $b>0$
throughout the $\epsilon$-ball about $p$.
Choose an integer $m$ with
$\pi/m<\epsilon/2$. Connect any two
points by $m$ equal steps on a shortest
great-circle arc. Integrate over the
$\epsilon/5$ neighborhoods of all its
internal division points. Every intervening
jump is shorter than $\epsilon$, so
multiplying the lower bounds and the
$m-1$ positive ball masses proves

$$
             P^{2m}(p,\cdot)\ge\zeta\mu(\cdot),
               \qquad \zeta>0                                  \tag{130}
$$

uniformly in $p$. Here $\pi$ denotes the
circle constant. If necessary decrease
$\zeta$ to make it less than one.

## What the path does

The block law in (130) is the sum of
$\zeta$ times a fresh uniform draw and
$1-\zeta$ times another probability kernel
preserving $\mu$. Thus after $n$ dates
the total variation distance of the law
to uniform from any initial direction
is at most $(1-\zeta)^{\lfloor n/(2m)\rfloor}$.
The invariant probability is unique.
The probability of avoiding any fixed
positive-area set at the ends of $N$
successive blocks is bounded by
$(1-\zeta\mu(\text{set}))^N$. The controller
visits every open region infinitely often
almost surely, by a countable base of
balls and the same bound starting after
each finite date.

For any fixed bounded observable the
empirical mean also tends almost surely
to its uniform integral. To verify, subtract
that integral and use the total variation
bound on the conditional expectation at
any lag. The absolute expected product
of two centered observations is bounded
by a constant times the same geometric
bound in their lag. Summing gives an
$O(N)$ second moment for the first $N$
centered terms added together. The squared
averages are consequently summable in
expectation along the subsequence $N=k^2$,
so the averages there tend to zero almost
surely. Boundedness fills the gaps between
successive squares.

These are two quite different limits.
The **distribution** becomes stationary
and independent of the founding direction.
The **criterion on a single lineage**
almost surely fails to converge. It comes
arbitrarily close to its opposite as well
as to its starting point, after any finite
date. A fixed proposal to give the entire
adjustment to one side of an old dispute
rather than the other is ranked in both
orders infinitely often. The time fraction
favoring either side of that fixed nonzero
linear comparison is $1/2$. Every one of
these changes of attitude toward settled
issues arises from decisions over the
same enduring scarce products. No arrival
has to introduce a new kind of end.

## Looking back through earlier goals

Let $\tau=\int\cos(\alpha(c,B)) f_d(c)\,dc$,
with zero angle on dates of retention.
It is in $(0,1)$. By conditional symmetry,

$$
  \mathbb E[p_{n+1}\mid p_n]=\tau p_n,\qquad
  \mathbb E[p_i\cdot p_n\mid p_i]=\tau^{n-i}
                   \quad(n\ge i).                              \tag{131}
$$

Write $D_t$ for actual adjustment radius,
$A$ or $R$. From the observed opening at
$n$ before the supplier is drawn, the
remaining product evaluation of holder
$i$ is $K p_i\cdot p_n$. Its prior evaluation
at opening $i$ is

$$
   K= \mathbb E_i\left[
       \sum_{t=i}^{n-1}\delta^{t-i}D_t
                          \langle p_i,p_{t+1}\rangle
       +\delta^{n-i}K\langle p_i,p_n\rangle\right].             \tag{132}
$$

These statements use the **same** old
criterion on all later allocations.
For each previously contributing supplier
the remaining service comparison likewise
uses its own fixed $u_i$ in place of $p_i$.
The initial cost is counted separately
at the date of release. A negative adjustment
means receipts below equal physical allocation,
not negative deliveries.

In particular, compare continued bargaining
to a veto of this date alone leaving the
incumbent's goal and the future forecast
in place. The earlier holder $i$ values
the difference before this date's demand
at $(K-B)\langle p_i,p_n\rangle$. Since
$K-B>0$, its sign eventually goes both
ways with time frequency one half each.
The statement holds simultaneously for
each previous holder almost surely by
starting the argument at its date and
using countability. It holds also for
the old supplier's own direction after
it has entered. In 818 every old comparison
had the same sign. Here many **earlier**
interests would block further negotiation
on that isolated comparison, despite the
incumbent strictly wanting it in expectation.
The same sign test after seeing the actual
demand uses the vector $M q-B p_n$ on
that trade. Any calculation of what a
priced formal veto can buy must also
recompute earlier terms.

## Would the founder deliberately accept this exposure?

One concrete alternative is a permanent
freeze of the terminal criterion, leaving
ordinary enforceable one-period orders
and free withdrawal. Keep the controller's
proposal rights, fresh markets with no
record-contingent sanctions, no enduring
delegation and no binding command over
later menus. Future expected assignments
then cancel in the new supplier's participation
test. This gives the very same optimizing
comparison as 827 with $B=A,M=R$ for
the one-date **increment**, since a current
order can attain any allowed direction.
The frozen controller's best value in this
comparison is $T[A+g(A)]$ from all the
ordinary deals and independent operation.
The expected return in the initial preferences
from letting each actual next holder choose
is instead

$$
                 K=T[A+g(B)]>T[A+g(A)] .                        \tag{133}
$$

In fact $B>A$ and $h<D(B)$. Near $c=0$
at $B$ the new gain is strictly positive
and less than $\Delta$. It either improves
on a previous zero or strictly exceeds a
positive former gain by the relaxation of
(125). This strict difference occurs on an
open set of positive measure. Elsewhere
the gain is weakly larger. This proves
(133), with no omission of ordinary current
agreements from the frozen choice.

Thus accurate foresight of eventual near
opposition does not by itself lead the
founder to buy this blanket safeguard.
It would pay **to keep amendment available**
rather than face that freeze, up to the
difference in (133) at the specified
continuation. Choosing the exposure over
that alternative is weaker than authorizing
the whole path against every possible
strategy of later control. In particular
a first holder with power to negotiate
a selective veto or a lasting mandate
could influence what future proposals
are made and what the current supplier
expects on a refusal.
