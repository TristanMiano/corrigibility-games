# Rare excursions without monotone overlap

We prove the last test of [1028](1028-irregular-markets-and-the-mass-in-a-doubling.md)
for $d>3$. For $d=3$ it follows from (685). Keep
$p=(d-1)/2>1$, put $r=p-1$, and use (687).
We can work with a fixed function vanishing at zero
with derivative
$$
 h'(x)=x^{p-1}(2-x)^{-p},\qquad
        \mathcal A_q h=q(2p-1)(2-x)h'(x)\quad(0<x<2).          \tag{720}
$$
Indeed the common part is zero by inserting
$h''/h'=(p-1)/x+p/(2-x)$ into (687). In the part
multiplying $q$ the expression multiplying $h'$ is
$(1-x)(2p-2+x)+2p-1+(1-x)^2=(2p-1)(2-x)$.
The resulting drift extends by zero at $x=0$.

We use this test only up to a fixed $z<2$, with a smooth
cutoff near two. A second test $f$ has derivative (694)
using this $h'$ and the same choice of a small positive
constant in the upper region. It is bounded, strictly
increasing and, for $0\le q\le1$, satisfies

$$
         \mathcal A_q f\le -c x^{p+1}+C q x^r.                \tag{721}
$$

The first term follows exactly as in (695) at $q=0$.
The rest follows by bounding $|f'|+x|f''|\le C x^r$.
At zero the drift again uses its continuous extension.

Both tests allow the conditional drift expansion
of 1028 on regularized versions with an **absolutely
summable deterministic error bound**. Here are details since second derivatives can
be singular at zero. On block $N=2^j$ replace $x^{p-1}$
in each derivative near zero by $(x+e)^{p-1}$, with
$e$ as in (716), and integrate from zero. For $h$ apply
the upper cutoff to the resulting function. Values and
the expressions for the operators change uniformly by
at most $C e^{\min(1,r)}$. Indeed the changes in
$x^r$ and in $x$ times its derivative obey this estimate
by splitting at $x=e$ and applying the mean value bound
above $e$. Both operators weight the second derivative
by at most $C x$. Derivatives to third order of the
regularized functions are bounded by $C e^{-3}$.

To justify using the **fixed** test in a telescoping
argument, use the regularized test throughout each block.
Changing it between consecutive blocks has summable cost
by the value bound. The drift errors within blocks sum
absolutely by the operator bound times $\sum_{N\le t<2N}1/t$
and the Taylor bound $C N^{-1/2}e^{-3}$ per block.
Equivalently take the process of regularized test values
at the successive dates. Its conditional mean increments
are the displayed fixed-test operators divided by
$(d-1)t$ up to these summable bounds. This also applies
to stopping, and its values track the fixed test with
vanishing error.

## Convergence

Suppose $\sum M_j^p<\infty$. By (716), the expected
total of $q_t X_t^r/t$ through any given block is bounded
in the sum over blocks by

$$
   C\sum_j M_j \left(a_j+(M_j+e)^r\right)<\infty,              \tag{722}
$$

where $a_j=\mathbb E X_{2^j}^r$. Use Hölder with exponents
$p$ and $p/r$, then (719). Thus the positive part on
the right of (721), with its step factor, has integrable
sum. Adding the conditional expectation of the entire
remaining positive budget, including the deterministic
errors, to the nonnegative regularized process gives
a supermartingale. This correction tends to zero almost
surely. It is the difference between the conditional
expectation of an integrable total of predictable terms
and the partial sum already spent. Consequently $f(X_t)$
converges and $\sum X_t^{p+1}/t$ has finite expectation
by telescoping (721). Strict increase implies $X_t\to0$
almost surely.

## Divergence

Fix $0<z<2$ and a late deterministic starting block.
Stop at $\tau$, the first $X_t>z$ from that date onward,
including the starting point if necessary. By (720)
and boundedness of the extended test, telescoping gives

$$
       \mathbb E\sum_{t<\tau}q_t X_t^r/t<\infty                \tag{723}
$$

from the start of the test. We now show why this forces
a crossing on a divergent series. On a block with
$M_j\ge 4e$ condition on the opening information.
Suppose $\tau>N$, and write
$\alpha=\Pr(\tau\le2N\mid\mathcal F_N)$.
At each $t$ with $\sum_{N\le i<t} q_i/i\ge M_j/2$
we have $L_t\ge 2e$. For sufficiently late blocks,
(716) gives $\mathbb E_N X_t\ge c L_t$ and
$\mathbb E_N X_t^2\le C L_t^2$ for the **unstopped**
trajectory. By Cauchy–Schwarz after removing the part
below $c L_t/2$,

$$
           \Pr(X_t\ge c L_t/2\mid\mathcal F_N)\ge b>0
$$

uniformly. If $\alpha\le b/2$ then on trajectories still
alive at $t$ the conditional contribution to the $r$th
moment is at least $c' M_j^r$, with the indicator of
survival included. These dates have total $q_t/t$
mass at least $M_j/2-1/N\ge M_j/4$, since each step
weighs at most $1/N$. The expected block contribution
to (723) is therefore at least $c'' M_j^p$.
If $\alpha>b/2$, charge $M_j^p$ instead to the
conditional probability of stopping in this block,
with multiplier at most $2/b$ since $M_j\le1$.
Averaging and summing, each first exit is charged at
most once and the blocks with $M_j<4e$ have summable
powers. Thus

$$
                 \sum_j M_j^p\Pr(\tau>2^j)<\infty .            \tag{724}
$$

When the series of powers diverges, this rules out any
positive probability of permanent survival. Intersect
over starting blocks and rational $z$ increasing to two.
This gives $\limsup X_t=2$ as claimed. The moments used
here are those of negotiated rotations with their actual
step sizes. No independent restart of preferences at the
end of a block was assumed.
