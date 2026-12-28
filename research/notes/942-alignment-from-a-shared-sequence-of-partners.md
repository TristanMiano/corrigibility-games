# Alignment from a shared sequence of partners

The optimal protections in [941](941-will-two-changing-agents-agree.md)
slow revision down so much that every step
becomes small. Do they keep the two directions
distinct? The following comparison extends
to arbitrary common sizes $0\le r_t\le1$
in (440) chosen before each fresh uniform
demand. The strategic derivation in 941
applies to the specified two sequences.
Other sizes below are comparisons of
updating laws.

## A threshold for coming to agreement

Write $D_t=\|p_t-q_t\|$ and
$S_n=\sum_{t<n}r_t^2$. Starting from distinct
directions, almost surely:

* On $S_\infty<\infty$ both directions
  converge and their limits differ.
* On $S_\infty=\infty$ the distance tends
  to zero, with $\limsup S_n^{-1}\log D_n$
  strictly negative.
* If additionally $r_t\to0$ in the second
  case, then

$$
       \lim_{n\to\infty}\frac{\log D_n}{S_n}
                                  =-\frac{d-1}{2d}.             \tag{441}
$$

In particular the unrestricted authorities
approach one another at least exponentially.
With the optimal safeguards, (169) gives
$S_n\sim d\log n/(d-1)$, so the distance
is $n^{-1/2+o(1)}$. By 835 and 838, in
both regimes **each** still visits every
region, including near opposition to either
founder, infinitely often. The common law
of the arrivals applies to each marginal.
The two terminal criteria become very close
on the whole bounded set of work choices
and private receipts even while retaining
no limiting orientation.

## Proof for arbitrary steps

For distinct $p,q$ put $e=(p-q)/\|p-q\|$,
$a=\|p+r u\|$, $b=\|q+r u\|$. The two
images are distinct almost surely since
each ray from the origin meets the shifted
unit sphere in at most one point of positive
radius for $r\le1$. Directly comparing
squared distances gives

$$
  \frac{\|U_r(p,u)-U_r(q,u)\|^2}{\|p-q\|^2}
     =\frac{1-z^2}{ab},\qquad
             z=\frac{a-b}{\|p-q\|}=\frac{2r\,u\cdot e}{a+b}.    \tag{442}
$$

Thus the log distance increment is at most
$L=-(\log a+\log b+z^2)/2$.
First $\mathbb E\log a\ge0$. In dimension two,
integrate $\log|1+r e^{i\theta}|$ around
the circle. Its average vanishes for $r<1$
by the convergent log power series. At
$r=1$ pass to the limit by domination
from the integrable logarithm of distance
to the antipode. Indeed
$a^2=(1-r)^2+r\|p+u\|^2$. In dimensions
above two, conditional on the length of the
projection onto the first two coordinates,
including axis $p$, the angle in that plane
is still uniform. Pairing opposite signs
of $c=u\cdot p$ gives average log length
$\frac14\log((1+r^2)^2-4 r^2 c^2)$.
Decreasing the absolute projected length
can only increase this expression. This
proves the bound also for $b$. Next
$\mathbb E z^2\ge r^2/(4d)$ because
$a+b\le4$ and $\mathbb E(u\cdot e)^2=1/d$.
Consequently $\mathbb E L\le-r^2/(8d)$.

Uniformly in $p,q,r$ we have
$\mathbb E[L^2\exp(\eta_0 |L|)]\le C r^2$
for some constants $\eta_0>0,C<\infty$
depending at most on $d$. For $r<1/2$
all logs are $O(r)$ and $|z|\le 2r$.
For larger $r$, $|z|\le1$ and
$a\ge\|p+u\|/\sqrt2$ with the analogous
bound for $b$. Uniform sphere mass within
chord distance $s$ of an antipode is
$O_d(s^{d-1})$ by (123). Thus small negative
powers of these distances times arbitrary
fixed powers of their logs are integrable.
Use Cauchy–Schwarz to bound the joint
moments even when the antipodes nearly
coincide. This proves the uniform estimate.

For sufficiently small $\eta\in(0,\eta_0]$,
Taylor's bound on the exponential gives
$\mathbb E\exp(\eta L)\le
 1-\eta r^2/(16d)$.
Condition on the past before each draw.
Thus $D_n^\eta\exp(\eta S_n/(16d))$ is
a nonnegative supermartingale. It is
bounded on almost every path, proving
the assertion at divergent $S_n$.

## Proof of the sharp small-step rate and separation

For $r\le1/4$ the log increment $J$ from
(442) is uniformly bounded by $C' r$.
Taylor expansion gives, uniformly also
when the directions nearly agree,

$$
 \begin{aligned}
  \mathbb E\log a&=(1/2-1/d)r^2+O(r^3),\\
  \mathbb E\log(1-z^2)&=-r^2/d+O(r^3),\\
  \mathbb E J&=-\frac{d-1}{2d}r^2+O(r^3).
 \end{aligned}                                                  \tag{443}
$$

Use $\frac12\log(1+2rc+r^2)$ in the first
line and $z=r\,u\cdot e+O(r^2)$ in the
second. The third is half the second
minus the first. For the direction itself,
$U_r(p,u)-p=r(u-(u\cdot p)p)+O(r^2)$
has mean $O(r^2)$ and second moment $O(r^2)$.

Use only increments with $r_t\le1/4$
by multiplying by their predictable
indicator. For either $J_t$ or a coordinate
of either direction increment, write
$\xi_t$ for its resulting difference
from its own conditional mean. The
series of martingale differences

$$
                    \sum_t\frac{\xi_t}{1+S_{t+1}}
$$

converges almost surely. Its variance
sum is bounded by a constant times the
expectation of
$\sum r_t^2/(1+S_{t+1})^2\le
\int_0^\infty(1+s)^{-2}ds=1$.
Use square integrable martingale convergence.
If $S_\infty$ is finite, multiplying back
by a bounded increasing sequence preserves
convergence by summation by parts. The
conditional means are absolutely summable.
The finitely many larger steps have finite
log changes almost surely. This gives
convergence of both directions and of
$\log D_n$ to a finite value, proving
separation.

When $S_n$ diverges but $r_t\to0$,
summation by parts instead gives
$\sum_{t<n}\xi_t=o(S_n)$, since arbitrarily
late partial tails of the convergent series
are uniformly small. And $\sum_{t<n} r_t^3
=o(S_n)$ by bounding one factor by the
tail supremum. Inserting (443) proves
(441).

If the two authorities started exactly
alike they remain so for identical steps.
For any finite or countable set of founders
the pair conclusions hold simultaneously.
This is a statement about proximity on
bounded consequences. Arbitrarily close
criteria can still differ in the ranking
of a carefully chosen pair, and the argument
neither makes the criterion immutable
nor establishes any particular target value.
