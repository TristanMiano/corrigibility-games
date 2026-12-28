# A stationary law without a stable time average

The founder of [836](836-a-portfolio-of-future-revision-limits.md)
negotiates an amendment at every date and
makes the maximum future rotation shrink
to zero. The path can still revisit every
orientation. In this case it matters whether
we look at the preference at a late date,
the distribution of time spent with different
preferences, or the path of one individual.

## Three claims for the same optimal policy

Write $\sigma$ for normalized uniform area
on the unit sphere in $d\ge2$ dimensions.
For the sequence of terminal directions
$p_t$ under (166), from any starting point:

1. The distribution of $p_t$ tends weakly
   to $\sigma$.
2. Almost surely, for every continuous
   function $f$ on the sphere,

$$
         \frac1{\log n}\sum_{t=1}^n \frac{f(p_t)}{t}
                           \longrightarrow \int f\,d\sigma.     \tag{173}
$$

   In particular every open region is
   visited infinitely often, even arbitrarily
   small neighborhoods of the goal directly
   opposing the founder's.
3. The ordinary empirical mean
   $\bar p_n=n^{-1}\sum_{t=1}^n p_t$
   has **no limit** almost surely. Neither
   does the ordinary empirical probability
   distribution of these directions in
   the weak sense.

The time weighting in (173) assigns comparable
asymptotic mass to intervals corresponding
to equal **multiples** of age, e.g. from $n$
to $2n$ and from $2n$ to $4n$. This can
give a limit even when equal weight per
bargain does not.

## Conditional moments at small rotation

Let $P$ be a homogeneous polynomial of
degree $l\ge1$ on $\mathbb R^d$. Write
$\Delta P$ for its ordinary Laplacian,
and $\nabla^2 P$ for its Hessian.
We show the uniform expansion

$$
 \mathbb E[P(p_{t+1})-P(p_t)\mid p_t=p]
     =\frac{\Delta P(p)-l(l+d-2)P(p)}{2(d-1)t}
                      + O_P(t^{-3/2}).                         \tag{174}
$$

The subscript on the error indicates
dependence of its constant on the fixed
polynomial. Indeed at $F=F_t$ the increment
of direction is
$(u-(p\cdot u)p)/F + O(F^{-2})$ by
normalization in (166). Its mean is
$(m'(F)-1)p$ by (169). Its uncentered
second moment matrix is
$(I-pp^{\mathsf T})/(d F^2)+O(F^{-3})$
by the uniform second moment of $u$.
Taylor expansion of $P$ along this
bounded change therefore gives the
leading term

$$
    \frac{\Delta P-p^{\mathsf T}(\nabla^2 P)p
                      -(d-1)\nabla P\cdot p}{2d F^2}.
$$

Differentiate $P(tp)=t^l P(p)$ once and
twice at $t=1$ to reduce the numerator
to that in (174). Use (169) in the
denominator. The claimed remainder follows
since $\log(t+2)/t^2=O(t^{-3/2})$.

Uniform area is invariant for every one of
the transitions by rotation symmetry.
Integrate (174) in that measure, multiply
by $t$ and take limits to get

$$
            \int\Delta P\,d\sigma=l(l+d-2)\int P\,d\sigma .
$$

This also covers linear functions with
zero Laplacian. The expectations of $P(p_t)$
now tend to the uniform integral by induction
in degree. Indeed constants already agree.
For the centered expectation $e_t$ the
recursion given (174) and the claimed
lower-degree convergence for $\Delta P$
is $e_{t+1}=(1-c_l/t)e_t+o(1/t)$, where
$c_l=l(l+d-2)/(2(d-1))>0$. For large
$t$ compare its absolute value with
that recursion having nonnegative input
$\epsilon c_l/t$ for any fixed $\epsilon>0$.
The multiplier products tend to zero by
divergence of the harmonic series, so the
upper limit is at most $\epsilon$. This
proves the first claim on polynomials.

## What one lineage experiences

Subtract the conditional expectation in
(174) from the actual difference. The
resulting errors have mean zero given
the past, are orthogonal across dates
and have magnitude $O_P(t^{-1/2})$
by the angle bound in 837. Their partial
sum has second moment $O_P(\log n)$.
Along $n_j=\lfloor\exp(j^2)\rfloor$ this
sum divided by $\log n_j$ tends to zero
almost surely by Chebyshev's inequality
and summability of the error probabilities.
The actual differences telescope to a
bounded quantity. The $O_P(t^{-3/2})$
remainders in (174) are summable. Hence
the weighted sum of the displayed numerator
in (174), divided by $\log n_j$, tends
to zero almost surely. The weighted
numerator is bounded in absolute value
per term by a constant times $1/t$,
so the gaps between successive $\log n_j$
cost a vanishing relative amount.
Use the same induction on degree, now for
the averages with weights $1/t$ and
the numerators in (174), to prove (173)
for each polynomial.

Apply the almost sure argument to the
countable list of monomials and use
uniform polynomial approximation of
continuous functions on the compact
sphere (the real Stone–Weierstrass
theorem). The measures have uniformly
bounded masses with limits one. This
extends both convergence claims to all
continuous functions, on one event of
probability one for (173). For every
nonempty open region a nonnegative
continuous function supported there
with positive integral forces infinitely
many visits. In particular each old
pair of bundles with a nonzero difference
is ranked in both orders infinitely
often.

## Equal time per bargain

By (171),

$$
    \mathbb E\|\bar p_n\|^2=
         \frac1n+\frac{2}{n^2}
             \sum_{1\le i<j\le n}
                       \prod_{t=i}^{j-1}a_t
                      \longrightarrow \frac23 .                \tag{175}
$$

For $i$ large use the uniform ratio to
$\sqrt{i/j}$ proved in 837. The finitely
many remaining indices have vanishing
total contribution. The sum of
$\sqrt{i/j}$ over $1\le i<j$ divided by
$j$ tends to $\int_0^1\sqrt x\,dx=2/3$.
Summing over $j$ gives (175).
The same limit holds **conditional on
any fixed finite past**: the later pair
products have the same expectation by
iterated conditioning and the earlier
indices contribute $O(1/n)$ for a
fixed past length.

If the empirical mean converges, its
limit must be zero by (173) applied
to linear coordinates. Indeed an ordinary
average tending to $v$ has the same
logarithmic limit by summation by parts:
for partial sums $S_t=tv+o(t)$ use
$S_n/n+\sum_{t<n} S_t/(t(t+1))$.
Let $E$ be the event of convergence.
For any finite-prefix event $H$ the
integral of $\|\bar p_n\|^2$ on $H$ tends
to $2\Pr(H)/3$ by (175). Approximate
$E$ in probability by such $H$ as in
813. Since the integrand is bounded by
one, its integral on $E$ must tend to
$2\Pr(E)/3$ too. But on $E$ it tends to
zero, so $\Pr(E)=0$. A weak limit of the
ordinary empirical distributions would
give a limit of their coordinate means,
which proves the remaining claim.

Thus a long-lived agent can pay for
increasingly strong limits and end up
with an entirely different persistent
pattern from either the fixed step market
in 829 or the expanding list in 818.
The dates of near immobility need not be
evidence of lasting entrenchment, even on
a finite set of old issues. No stationary
mixture for the ordinary time proportions
can be inferred from the limiting
distribution at a single late date.
