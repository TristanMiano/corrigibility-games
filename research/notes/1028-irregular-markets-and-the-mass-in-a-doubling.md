# Irregular markets and the mass in a doubling

[1022](1022-the-dimension-of-disagreement-and-a-critical-series.md)
assumed a steady approach to a common pool of buyers.
Occasional bursts are plausible when a route opens
intermittently or transfers are priced differently on
different days. What statistic of market overlap should
we measure? In the same pairs of markets, for arbitrary
deterministic $0\le q_t\le1$, put

$$
    p=(d-1)/2,\qquad
    M_j=\sum_{t=2^j}^{2^{j+1}-1}q_t/t,\qquad X_t=1-p_t\cdot p'_t .
$$

Here $p_t,p'_t$ are still the actual orientations, and
$q_t=1-\rho_t$ is the loss of correlation of the demands.
Each line retains the operating choices, safeguards and
incentives of 941. The reservation, projection and physical
alternatives are unchanged as in 1021. Only the pairing of
demand has changed. One can use exogenous customers or
the routing in 1023 with an irregular transport calendar.
We assume no information before choosing effort about
the realized direction of a future customer.

The following tests distinguish three kinds of alignment:

$$
 \begin{aligned}
   X_t\longrightarrow 0\text{ in probability}
           &\iff M_j\longrightarrow0,\\
   \frac1{\log n}\sum_{t\le n} X_t/t\longrightarrow0
             \text{ almost surely}
           &\iff \frac1J\sum_{j<J}M_j\longrightarrow0,\\
   X_t\longrightarrow0\text{ almost surely}
           &\iff \sum_j M_j^p<\infty .                         \tag{715}
 \end{aligned}
$$

If the series diverges, $\limsup X_t=2$ almost surely.
Under the second condition and divergence every relative
angle is approached infinitely often. In particular convergence
in probability to agreement can coexist with arbitrarily
close approaches to opposition. For monotone $q_t$ the
last series agrees in finiteness with (689) by bounding
each block by its endpoint values. In dimension three
the series are identical for **all** calendars.
The last assertion of (715) is proved in 1029 and 1030.
Here we establish the common moment estimates and the first
two assertions directly on the discrete sequence of sales.

## Finite blocks

Use (687). The expansion error is bounded by
$C\|f\|_{C^3}t^{-3/2}$ for every smooth test, uniformly
over the permitted customers and past, by (445).
Fix a block $N=2^j$, $N\le t<2N$ and condition on its
opening, $X_N=x$. Write
$L_t=x+\sum_{N\le i<t} q_i/i$, $e=N^{-1/(16d+32)}$.
Use $\mathbb E_N$ for this conditional expectation.
With constants independent of block, initial point and
calendar, at $N\le t\le 2N$,

$$
 \begin{aligned}
    \mathbb E_N X_t&\ge c L_t-CN^{-1/2},\\
    \mathbb E_N X_t^k &\le C_k(L_t+e)^k
                              \quad(1\le k\le2d,\ k\text{ integer}).
 \end{aligned}                                                 \tag{716}
$$

Indeed $\mathcal A_q x\ge c' q-C' x$ since
$d-2+(1-x)^2\ge d-1-2x$. Iterate the lower scalar
recursion. Over a doubling the products of $1-C/t$
are bounded below by a positive constant at late dates.
For upper bounds use
$\mathcal A_q x^k\le C_k(x^k+q x^{k-1})$ by (687).
Iterate with the products of $1+C_k/t$ bounded, then
induct on $k$ using monotonicity of $L_t$ and the fact
that $\sum_{N\le i<t}q_i/i\le L_t$.
The accumulated expansion error is $O(N^{-1/2})=O(e^k)$.
Upper bounds at intermediate real powers follow by taking
powers of the integer moment bounds.

## Contraction below the critical exponent

For fixed $0<r<p$ there are $\theta<1$ and $C<\infty$
such that for all late blocks

$$
          \mathbb E_N X_{2N}^r
                    \le\theta x^r+C(M_j+e)^r.                  \tag{717}
$$

In fact for $x>0$,
$\mathcal A_0 x^r=-r x^r(d-1-2r+r x)$.
With $s=M_j+e$ and $f(x)=(x+s)^r$ this gives

$$
        \mathcal A_q f\le -c f+C s^r+Cq(x+s)^{r-1}.             \tag{718}
$$

Divide first by $f$ at $q=0$. For $x\ge K s$ this differs
from the unregularized ratio by $O(1/K)$, since the
ratios $x/(x+s)$ and $x^2/(x+s)^2$ differ from one by
that amount. For $x<Ks$ all terms are bounded by
$C_K s^r$. The $q$ term follows directly from (687).
The $C^3$ norm is at most $C e^{-3}$, so the accumulated
error is $O(e^{-3}N^{-1/2})=O(e^r)$. Iterating (718)
through the doubling gives a coefficient at most
$\theta_0<1$ on $(x+s)^r$ since the product of
$1-c/((d-1)t)$ is bounded strictly below one in the
sense of a uniform upper bound less than one.
For $r\le1$ the integrated last term is at most
$CM_j s^{r-1}\le C s^r$. For $r>1$ use (716)
to bound it by $C M_j(x+s)^{r-1}$.
Given any $\varepsilon>0$ this is at most
$\varepsilon x^r+C_\varepsilon s^r$, by splitting
at a large fixed ratio $x/s$. The same split gives
$(x+s)^r\le(1+\varepsilon)x^r+C_\varepsilon s^r$.
Take $\varepsilon$ sufficiently small for (717).

In particular $a_j=\mathbb E X_{2^j}^r$ satisfies

$$
     \sum_{j\le J} a_j^{p/r}\le
                       C(1+\sum_{j\le J} M_j^p).              \tag{719}
$$

Iterate (717), apply convexity of power $p/r$ with
normalized geometric weights and sum the geometric
series, including the summable $e^p$.

## What the weaker clocks see

If $M_j\to0$, (717) drives $a_j$ to zero. The real-power
upper estimate of (716) carries this conclusion to the
whole block. Conversely convergence in probability implies
vanishing first moments by boundedness, and the lower
estimate at $2N$ then forces $M_j\to0$.

For the logarithmic claim, fix $0<r<\min(1,p)$.
Use (718) with **fixed** $s>0$, telescope the actual
increments of the test and divide by $\log n$. The
martingale error vanishes almost surely by the argument
of (446) and the expansion errors are summable. Vanishing
mean $M_j$ is equivalent to $\sum_{t\le n}q_t/t=o(\log n)$
since each block is bounded. Thus the upper limit of
the logarithmic average of $X_t^r$ is at most $C s^r$.
Send $s$ to zero through a countable sequence. This
implies the same for $X_t$ by boundedness. Conversely
use the lower drift for $x$ of (716) and the same
telescoping to force vanishing average mismatch from
vanishing average disagreement. This proves the two
weaker tests in (715) for all the stated dimensions.
