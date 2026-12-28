# What happens when old interests nearly cancel?

The proof at fixed observation dates in
[996](996-which-earlier-interest-will-govern.md) could miss short exceptional
periods whenever a new leader takes over. Near an
exact cancellation two old interests might leave
the current choice to a third or even make private
power temporarily decisive. Under (618) the whole
cluster set can be determined despite this risk.
The proof also controls the number of replacements
of the leading concern.

## Localization on a growing block

Use $t=2^j$ for integers $j\to\infty$, $n,a$ as
in 996. For times $s\in[t,2t]$ the following
event has probability at least
$1-C_1\exp(-c_1 R^{\alpha+1})$ uniformly at
$1\le R\le c_2 a$, with suitable positive constants
and all large $t$. There is an index available
throughout the block with $L_i(s)\le R n/2$
everywhere, and every competitor with loss at
most $R n$ is among

$$
           i\le C_2 R n,\qquad X_i\le C_2 R/a .                \tag{625}
$$

Indeed use a trial rectangle $i\le R n/(8\gamma)$,
$X_i\le R/(8a)$, choosing $c_2$ small. It has
expected count at least a constant times
$R^{\alpha+1}$ by (618). Independence bounds
the empty probability by the negative exponential
of that mean. Its points all work. A competitor
with $L_i(s)\le R n$ has $i\le R n/\gamma\le t/2$
and hence $X_i\le2R/a$. Take $C_2$ large enough,
at least $2/\gamma$ and two, shrinking $c_2$ as
needed. The count in (625) has mean at most
$C_3 R^{\alpha+1}$ by (618). For example the
probability of exceeding $C_4 R^{\alpha+1}$ for
sufficiently large $C_4$ is exponentially small
in $R^{\alpha+1}$ by Markov's inequality applied
to the exponential of the count. For independent
Bernoulli trials with mean total $\mu$, that
exponential has expectation at most
$\exp((\mathrm e-1)\mu)$.

Use $R=j$ in this paragraph's application.
Almost surely on all sufficiently late blocks,
the count is polynomial in $j$, and all coefficients
within logarithmic gap $5\log t$ of the largest
current one throughout this interval can come
only from the candidate list (625). Here and below
the statement at every instant means **all**
competitors within that gap at that instant.
Use the summability of the preceding bounds and
$R n/2>5\log t$. The index bound in the list is
less than $t/2$ for sufficiently large $j$,
and every listed rate satisfies
$\log r_i=\gamma-X_i\ge\gamma/2$.

## At most two close contributions

Conditional on the count, label the listed points
in an independent random order. Their marks $X_i$
are independent of the corresponding indices,
which are uniform without replacement from the
whole index interval of (625). This uses the
rectangle alone, **without conditioning** on the
separate good-leader event. We now bound the
probability that any three listed affine loss
lines ever have range at most $5\log t$ at
a common time in $[t,2t]$.

For three lines the range, maximum minus minimum,
is piecewise affine. If ever that small, its
minimum is attained at an endpoint or a crossing
of two lines. At an endpoint compare any two of
the three. At a crossing condition on the marks
and the indices of the crossing pair. The third
index is still uniform excluding at most two
values. Its loss at the specified time equals
$s X_i+(\gamma-X_i)i$, with slope in its index
at least $\gamma/2$. The probability of the
required closeness to a fixed other loss is at
most $C(1+\log t)/(R n)$. The endpoint comparison
has the same bound by conditioning on just one
index. Parallel lines require only endpoints.
Thus a union bound over any polynomial number
of triples and the finitely many tests per
triple is summable in $j$. This proves that
at most two contributions need be retained at
every sufficiently late time. The argument
allows very irregular continuous rate laws
within the specified upper-tail bound.

For the spherical marks, independently of the
rate tests, the probability of any pair on this
polynomial list having $\|u_i+u_l\|<j^{-b_1}$
is summable for sufficiently large constant $b_1$,
by the cap estimate of 907 in dimension at least
two. Almost surely every pair on every late list
has at least this much separation from antipodality.
For any $0\le x\le1$ and unit vectors $u,v$,

$$
     \|u+xv\|^2=(1-x)^2+x\|u+v\|^2 .
$$

This gives a lower bound $j^{-b_1}/2$ for a
leading unit contribution and an optional second
one at every time on late blocks. The omitted
terms, after division by the leading current
magnitude, total $O(t^{-4})$ in (382). Indeed
each other current coefficient is at most
$t^{-5}$ of that magnitude, and its entire
stream adds a factor at most $1/(1-\delta\rho)$.
The fixed founder and the private coefficient
are exponentially small under the same scaling
by (619) and (625).

## The entire limiting shape

Let $E_s$ be as in 997. Each retained stream
of unit current length has norm distance at
most $C j/a$ from its replacement at rate
$\rho$ with the same mark, since
$$
 \sum_{k\ge0}\delta^k|\rho^k-r_i^k|
        \le X_i\sum_{k\ge0} k(\delta\rho)^k .
$$
The sum of the two replacements has the **same
common rate** and its direction is the direction
of the sum of their current contributions. The
preceding lower bound and the negligible other
terms therefore give, uniformly at all integer
dates in the block,

$$
     \|Z_s-G(E_s)\|_*
           \le C j^{b_1}(j/a+t^{-4})\longrightarrow0
                                      \quad\text{almost surely}.
                                                                    \tag{626}
$$

Here normalization of two nonzero vectors changes
distance by at most twice the unnormalized error
divided by the first length. The geometric
replacement at the full current sum, including
the negligible remainder, has the same estimate.
Thus by 907 the set of all subsequential limits
is **exactly** the sphere of upper-rate profiles
$G(e)$. There are no exceptional nongeometric
limiting shapes from near cancellations under
(618).

Even the actual successive *post-sale* rankings
have vanishing distance from one another.
Restriction to tomorrow's goods sends the public
profile $(p_k)$ to $(p_{k+1})$ and retains the
unit private coefficient before normalization.
This linear shift on profiles and scaled private
coefficients is bounded in (382) by $1/\delta$.
It sends $G(e)$ to $\rho G(e)$. Thus the normalized
shift of $Z_s$ differs from $Z_s$ by a quantity
tending uniformly to zero by (626). The next
negotiated addition of bounded norm makes a
vanishing further normalized change by (386).
This argument distinguishes genuine voluntary
amendment from restriction of an already held
preference. The ranking can keep visiting
opposite neighborhoods while moving ever
less at each step, including at the takeover
of a new leading customer.
