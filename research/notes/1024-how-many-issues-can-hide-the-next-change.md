# How many issues can hide the next change?

In [958](958-a-patience-bound-for-any-menu-of-goals.md)
the largest recurring step relative to the strongest customer
was bounded by order $\sqrt T$. [959](959-the-patience-order-can-be-attained.md)
attained that order using more and more issues. Could the same
happen on just a few divisions of a continuing line? Here is a
uniform obstruction even to **rare** recurrence in fixed dimension.

## Bound

Use precisely the vector stationary class of (235) in 958,
including the opportunity for ordinary orders, the participation
prices and private reviews. Let $d$ be the number of independent
adjustment coordinates, $T=1/(1-\delta)\ge2$, $B>0$ the demand
bound, $h$ the minimum spacing of the finite menu. If a nontrivial
closed communicating class exists, then

$$
  \frac hB \le
     (59\cdot21^d)^{1/(d+1)}\,T^{d/(2d+2)} .                    \tag{699}
$$

Thus above this threshold there is eventual retention from any
initial state in every such solution. The large constants are
for transparency. Use (501) too, and [856](856-small-demands-and-the-value-of-the-last-step.md)
in one dimension. For $B=0$ use (498).

Normalize $B=1$ by changing units as in 959. Sample the closed
class in stationarity. Write $X(w)=V(w)/T$, $y_w=X(w)-w$,
let $g_w$ be as in (500), and put $m=\mathbb E\|X(z)-X(w)\|$
for the actual next goal $z$. This is positive by (236).
Stationary averaging in (502), keeping the actual first absolute
moment on the right instead of applying Cauchy–Schwarz, gives

$$
  \mathbb E\|X(z)-X(w)\|^2\le 2m,\qquad
  \mathbb E\|y_w\|^2\le\delta Tm,\qquad
  \mathbb E g_w\le\delta Tm.                                    \tag{700}
$$

Indeed $w=X(w)+\delta d(w)$ with $d(w)$ as in (502), and
the right side before Cauchy–Schwarz is at most $Tm$.
For the last inequality subtract the retaining tangent at $w+u$
in the recursion for $J(w)$. Then $g_w$ equals $\delta$ times
the expected gain over this tangent, bounded by
$\delta T\mathbb E[\|X(z)-X(w)\|\mid w]$ by (236).

Every state $z$ in the class has a distinct incoming predecessor
$w$ under some winning move. With $D=\|w-z\|$, comparison at
$w+u$ with keeping $w$ gives

$$
   g_z + D\|y_z\|\ \ge\
   D^2/2+g_w-\|X(z)-X(w)\|\ \ge\
   D^2/2-D-2\sqrt T .
$$

Here (500) applies at every state, including those rarely visited.
If $h\ge8T^{1/4}$, the last bound is at least $D^2/4$. By
$D\|y_z\|\le D^2/8+2\|y_z\|^2$, averaging the resulting
statewise bound using (700) gives

$$
                       h^2\le24 Tm .                           \tag{701}
$$

This step prevents hiding all the continuing changes in a class
with vanishingly few sales relative to the proposed spacing.
If $h<8T^{1/4}$, (699) already holds.

## How many distinct service vectors can be visited nearby?

Let $X_i$ be service per unit horizon along the stationary chain.
The drift $b_i=\mathbb E[X_{i+1}-X_i\mid\mathcal F_i]$ before
the demand has mean square at most $m/(\delta T)$ by (700)
since it is $y_{w_i}/(\delta T)$. For $j\le N=\lfloor T\rfloor$,

$$
                \mathbb E\|X_j-X_0\|^2\le 8jm .                 \tag{702}
$$

Indeed the centered increments have orthogonal sum of mean
square at most $2jm$ and the sum of drifts has mean square at
most $j^2m/(\delta T)\le2jm$. Consequently for every $i<N$

$$
 \mathbb E[\|X_{i+1}-X_i\|\mathbf1_{\|X_i-X_0\|>8\sqrt T}]
        \le (2m\cdot 8im/(64T))^{1/2}\le m/2 .
$$

For a given start take the set $S$ of all service vectors $X(w)$
within $8\sqrt T$ of $X_0$. Their goals lie within $9\sqrt T$
by (500). Pack disjoint interiors of balls of radius $h/2$
there, allowing the outside radius another $h/2$. By (501),
$h\le 3\sqrt T$, hence

$$
              |S|\le (1+18\sqrt T/h)^d
                         \le (21\sqrt T/h)^d=:M .
$$

Use the function $f(x)=\sum_{a\in S}\|x-a\|$, fixed given
the starting point. At $X_i$ each summand has a supporting slope
of norm at most one. When the point is exactly $a$, use zero
slope, and obtain the full increment length as convexity surplus.
Thus conditionally the increase in $f$ is at least
$\mathbf1_{X_i\in S}\mathbb E[\|X_{i+1}-X_i\|\mid\mathcal F_i]
-M\|b_i\|$ in expectation. Sum, use (702) and the Lipschitz
bound at the two endpoints, to obtain

$$
   Nm/2\le M\left(\sqrt{8Nm}+N\sqrt{m/(\delta T)}\right)
                    \le 3\sqrt2 M\sqrt{Nm}.                     \tag{703}
$$

In particular $Nm\le72M^2$. Now $T\le2N$ and (701) give
$h\le\sqrt{3456}\,M\le59 M$, proving (699).

This is a constraint from how many distinct goals can deliver
nearby service, together with the small expected drift of that
service in an active market. It needs no bound on the number
of programs, the volume of the entire menu, or the frequency
of change stipulated in advance. The technology and incentives
are exactly those of 958. Altering the set of future interests,
the information on refusal or the pricing power can change
the implementing equations. The proof gives no general
obstruction in those other games.
