# Buying precision in the tail

In [1009](1009-how-fine-must-the-early-reading-be.md)
we varied the sensor. Can the choice among the
three types of long-run behavior be made by the
agent itself, after each reading? The agent will
choose how many more bits of information to buy.
There is no term rewarding any limiting direction.

## A coarse signal and a price per extra bit

Keep the power law, constant $\mu$ and orientation
distribution of 1009. Set $Y=X^{-\alpha}$, so
$\Pr(Y\ge y)=1/y$ for $y\ge1$. A public coarse
reading gives the integer $j\ge0$ with
$Y\in[2^j,2^{j+1})$. The seller can buy a batch
of $l$ additional binary places, $l$ any nonnegative
integer within the funded budget, dividing this
range into $2^l$ equal intervals. The reading
is public before personal preparation. It is
verified by the device regardless of bargaining,
with no early observation of $U$. The price in
private product is $l k_j$, where
$$
                   k_j=k\,2^{-2d j},\qquad k,d>0 .              \tag{662}
$$
This model has an unbounded range but a finite
reading on every actual path at an appointment.
A more durable archive may have increasingly
well resolved lifetime records, with lower
marginal cost of reading each further digit.
The power in (662) is an explicit parameter
comparison. The seller chooses the resolution,
not this price schedule. It supposes simultaneous
access and parallel work, no hard upper limit
on available digit positions, and a free coarse
reading with reserved work. Some implementation
limits are examined below.

Given $j$, choose the smallest maximizing $l$.
As in (654) the seller minimizes
$$
       E_{j,l}+l k_j,\qquad
       E_{j,l}=\tfrac12\mu^2
       \mathbb E\!\left[
           L(A(X)-\mathbb E[A(X)\mid j,l,\text{reading}])
                                                  \mid j\right],
      \quad A(x)=(\rho^k e^{-k x}e)_{k\ge0}.                   \tag{663}
$$
Here $k$ inside $A$ denotes delay, and $e$
the unit direction. Constant next-site gains
are unaffected. No current criterion benefits
by deviating from this resolution. In particular
there is no incentive to write a different
criterion before choosing the resolution,
since the optimized expected service from
each resulting preparatory review is its
input profile. The price is paid even if the
appointment fails. A private reserve exceeding
$\mu^2/[2(1-\delta\rho^2)]$ funds every optimum
since $l k_j\le E_{j,0}$. The seller can
always choose zero. Customers able to block
this measurement have a counterincentive
conditional on the coarse reading, as in 1008.

## How much is each digit worth?

Let $v=Y/2^j$. Its conditional density on $[1,2]$
is $f(v)=2/v^2$, independent of $j$. Put
$g(v)=v^{-1/\alpha}$ and $h_j=2^{-j/\alpha}$.
Then $X=h_j g(v)$. There are constants
$0<c<C<\infty$ for which uniformly in $j,l$,
$$
 c h_j^2 4^{-l}\ \le\ E_{j,l}-E_{j,l+1}
             \ \le\ E_{j,l}\ \le\ C h_j^2 4^{-l}.              \tag{664}
$$
For the upper bound use the bounded derivative
of $A$ in the norm $\sqrt L$ on $[0,1]$ and
of $g$ on $[1,2]$. Indeed the squared derivative
sum is at most $\sum_{k\ge1}k^2(\delta\rho^2)^k$.
For the lower bound consider the first delayed
component along $e$, strictly increasing in
$v$ with derivative at least a positive constant
times $h_j$. Within any parent interval of length
$2^{-l}$ each half has conditional probability
bounded below. Their conditional means in this
component differ by at least a constant times
$h_j 2^{-l}$, by the same density bounds keeping
a positive fraction in each outer quarter.
The variance of these two means, discounted
by $\delta$ and multiplied by $\mu^2/2$, is
a lower bound for the error removed. Average
over the parent intervals.

For large $j,l$ jointly,
$$
 \frac{E_{j,l}}{h_j^2 4^{-l}}\longrightarrow
 C_*=\frac{\mu^2}{24}
       \left(\sum_{k\ge1} k^2(\delta\rho^2)^k\right)
                    \int_1^2 f(v)g'(v)^2\,dv.                  \tag{665}
$$
Indeed on each interval of length $2^{-l}$
linearize $A(h_j g(v))$ at its left endpoint.
The second derivative norm is $O(h_j)$
uniformly since the fourth-power discounted
sum also converges. The error in the linear
approximation is $O(h_j4^{-l})$. Dividing
variance by $h_j^2 4^{-l}$ the cross term
therefore vanishes uniformly. The conditional
variance of $v$ divided by $4^{-l}$ tends
uniformly to $1/12$ by the smooth positive
density. The derivative vector divided by
$h_j$ tends uniformly to $A'(0)g'(v)$.
Averaging proves the display. The analogous
ratio for the marginal gain of a bit tends
to $3C_*/4$.

## Equilibrium resolution and the limiting goals

Using adjacent comparisons at any optimum,
(664) implies
$$
               l_j=(d-1/\alpha)_+ j+O(1).                      \tag{666}
$$
Indeed the next marginal gain cannot exceed
$k_j$, and the last, if purchased, must be
at least $k_j$. For $d<1/\alpha$ no bit
is purchased at large $j$. For $d=1/\alpha$
the last comparison bounds the number.
Consequently the diameters of the resulting
cells of $X$ at $x\downarrow0$ are bounded
above and below by positive multiples of
$x^{\max(1,\alpha d)}$, by bounded positive
$|g'|$. Ratios of endpoints are bounded
and within-cell density is uniformly comparable
to the reciprocal width. These are exactly
the bounds used in (657)–(659), also allowing
width comparable to $x$ in the coarse case.
Thus

* $d<1+1/\alpha$ gives convergence to $G(-e)$.
* $d>1+1/\alpha$ gives precisely the perpendicular
  sphere and the exact-reading path approximation.
* At $d=1+1/\alpha$ and
  $3C_*/4<k<3C_*$ the unique optimum for
  all sufficiently high $j$ is $l_j=j$.
  In fact the next bit is strictly too costly
  and the previous bit strictly worthwhile by
  (665), with these strict signs continuing
  above and below that position by the same
  uniform approximation. For finitely small
  bit indices use (664), giving strict gain
  for all large $j$. The resulting intervals
  of $Y$ in the tail have length one and
  integer endpoints. The limiting law (660)
  and **whole sphere** in 1010 apply unchanged.
  Only the upper tail was used in their proofs.

This is an optimal **batch** choice, with all
nonnegative integer depths compared. A buyer
can still prefer a different resolution for
the reason in 1008. The critical power is
special, with an open price interval at that
power. Both sides allow strict perturbations
of the power itself. A uniform fixed bound
on the available extra positions, or a
positive lower bound on each bit cost with
fixed funding, makes the chosen depth bounded.
Even with the coarse reading itself still
unlimited this gives the first conclusion.
Ordinary fixed finite readings with a final
top cell were already covered in 1009.
Thus the magnitude of a change in forecast
welfare, which can be tiny at high $j$,
is a poor guide to the long-run importance
of the resulting forecast.
