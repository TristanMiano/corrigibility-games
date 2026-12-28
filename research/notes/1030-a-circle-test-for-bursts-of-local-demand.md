# A circle test for bursts of local demand

We finish (715) of [1028](1028-irregular-markets-and-the-mass-in-a-doubling.md).
When $d=2$, $p=1/2$, the coefficient $2p-1$ in
(720) vanishes. It would be wrong to infer permanent
alignment. In this dimension each authority has just
one signed angle to move. Disagreement is measured by
a function with a corner at agreement. We can compare
its increase to the effect of an independent normal
displacement without assuming normal buyers.

## If the square roots sum

Assume $\sum_j\sqrt{M_j}<\infty$. On each doubling use
$f_s(x)=\sqrt{x+s}$ with $s=M_j+e$ from 1028. By (687)

$$
   \mathcal A_0 f_s=
     \frac{-x^3/4+s x(1-x)/2}{(x+s)^{3/2}},\qquad
   \mathcal A_q f_s\le -c x^{3/2}+C\sqrt s+C q/\sqrt s .       \tag{725}
$$

Use $x\ge s$ for the uniform negative bound on the
first term and absorb smaller values in $C\sqrt s$.
Over the block the positive terms with step factor
sum to at most $C'\sqrt s$. The accumulated Taylor
error is at most $C N^{-1/2} e^{-3}$. Changes of test
at block boundaries are summable since
$\|f_s-f_0\|_\infty\le\sqrt s$. Adding the remaining
positive error and drift budget to the current test
therefore gives a nonnegative supermartingale as in
1022. This proves convergence to zero by the same
strict-drift argument, using $\sum X_t^{3/2}/t<\infty$
almost surely.

## A lower bound at small separation

Measure the signed angle $\phi_t$ from one authority to
the other in $(-\pi,\pi]$. Fix $0<z<\pi$, start on a
sufficiently late block and stop at the first
$|\phi_t|>z$, including the start. Until this stop there
is no wrap in an angle step, even the last one, by (169).
Each individual signed angle increment has conditional
mean zero by reflection of its uniform demand about
the current axis. If $J$ rotates by $\pi/2$, its leading
term is $u\cdot J p_t/F_t$ with error $O(1/t)$
by (169). Taking the difference and using the cross
moment in 1021 gives

$$
 \mathbb E_t(\Delta\phi_t)^2=
     \frac{1-(1-q_t)\cos\phi_t}{F_t^2}+O(t^{-3/2})
         \ \ge\ q_t/t-O(t^{-3/2}).                            \tag{726}
$$

Here $F_t^2=t/2+O(\log t)$ and $0\le q_t\le1$.
The absolute third moment is $O(t^{-3/2})$.

For a doubling $[N,2N]$ starting before the stop $\tau$,
continue the angle after a stop artificially until $2N$
with independent mean zero normal increments of variance
$v_t=q_t/t$ per step. There is no wrap on this auxiliary
line. Write $Y$ for that continued process. Its increments
satisfy the same mean and moment bounds. With $Z$ standard
normal, for $\varepsilon=e$ set

$$
    U_t(y)=\mathbb E\left|y+
           \sqrt{\varepsilon^2+\sum_{i=t}^{2N-1}v_i}\,Z\right|.
$$

This function is convex, has second derivative at most
$C/\varepsilon$ and third derivative bounded in absolute
value by $C/\varepsilon^2$. The second derivative is twice
the corresponding normal density. Also
$U_t(y)=\mathbb E U_{t+1}(y+\sqrt{v_t}Z)$ by independent
normal addition. Expand both that step and the real step
at the same $y=Y_t$. The linear terms disappear, convexity
and (726) bound the unfavorable quadratic difference by
$C t^{-3/2}/\varepsilon$, and the two Taylor remainders
by $C t^{-3/2}/\varepsilon^2$. Summing gives

$$
   \mathbb E_N |Y_{2N}|-|\phi_N|
       \ \ge\ \mathbb E|\phi_N+\sqrt{M_j}\, Z|-|\phi_N|
                               -C(e+N^{-1/2}e^{-2}).           \tag{727}
$$

Use Jensen to drop the initial added smoothing noise
and its absolute mean to bound the final smoothing error.
The displayed error is summable in $j$.
At a first stop within this block the remaining artificial
increments add at most $\sqrt{M_j}$ in expected absolute
value conditional on the stopping history. Thus replacing
$Y_{2N}$ by the stopped angle costs at most
$\sqrt{M_j}\Pr(\tau\le 2N\mid\mathcal F_N)$ on $\tau>N$.
These costs sum to at most one in expectation over blocks.

For each fixed $K>0$ the main term on the right of
(727) is nonnegative everywhere and at least
$c_K\sqrt{M_j}$ for $X_N\le K M_j$. Indeed
$1-\cos\phi\ge2\phi^2/\pi^2$ on this interval of
angles, and $\mathbb E|a+Z|-|a|$ is strictly positive
with positive minimum on every compact interval.
Telescope the stopped absolute angles, bounded by $\pi$.
For every such $K$,

$$
     \sum_j\sqrt{M_j}\Pr(\tau>2^j,\ X_{2^j}\le K M_j)<\infty .  \tag{728}
$$

## Enough blocks start close

Take $0<r<1/2$. From (719) and Hölder, ignoring zero
mass blocks,

$$
  \sum_{j\le J}\sqrt{M_j}\Pr(X_{2^j}>K M_j)
       \le K^{-r}\sum_{j\le J} M_j^{1/2-r} a_j
       \le C K^{-r}(1+\sum_{j\le J}\sqrt{M_j}).                \tag{729}
$$

If the last sum of square roots diverges, combine
(728)–(729), divide by that sum and take the limit
to obtain $\Pr(\tau=\infty)\le C K^{-r}$.
Send $K$ to infinity. Countably many starting blocks
and thresholds approaching $\pi$ give $\limsup X_t=2$
almost surely. This finishes (715). The full interval
claim there follows by vanishing angle steps and
$\liminf X_t=0$ from the stated logarithmic average.
In particular an isolated rare burst cannot be counted
by its duration alone. The angular separation it can
create enters through the square root of its total
variance on this time scale.
