# Counting replacements of the leading interest

The date ratio in [997](997-how-long-a-dominant-interest-lasts.md) suggests
that leadership among earlier influences keeps changing
at a steady rate on a logarithmic clock. Here is a
pathwise count under (618). It is distinct from both
the number of negotiated amendments and how frequently
the installed goal reverses any given fixed ranking.

For $t\ge1$ write $K(t)$ for the number of integer
transitions through $t$ on which $I_s\ne I_{s-1}$.
Then

$$
       \frac{K(t)}{\log t}\longrightarrow
                  \frac{\alpha}{2\alpha+1}
                                     \quad\text{almost surely}. \tag{627}
$$

For example with a positive continuous density at
the endpoint, one expects about one new leading
influence per three natural log units in the
long-run count, while every date still has a
new voluntary amendment. No other parameter of
the upper tail enters the limiting rate.

## One block

Let $K_j=K(2^{j+1})-K(2^j)$. It has uniformly
bounded moments of every fixed order. Indeed the
localization estimates of 998 give, for positive
constants $c,C$ and $1\le R\le c_2 a$, with
$t=2^j$,

$$
       \Pr(K_j>C R^{\alpha+1})\le C\exp(-cR^{\alpha+1}).         \tag{628}
$$

On the event in question the leading line always
belongs to the candidate list, which can be taken
entirely present at the start by making $c_2$
small. The lower envelope of a finite list of
affine lines visits each one at most once, since
the set on which one line wins is an interval.
The number of integer changes is therefore at most
the list size. The bound follows from the empty
and excess-count probabilities in 998. For thresholds
past the allowed range, use $R=c_2 a$ and
$K_j\le t$ with $a^{\alpha+1}=t$. This gives an
exponential tail with changed constants uniformly
over $j$, including by enlarging constants at
finitely many small dates.

The count $K_j$ converges in distribution to the
number $K^*$ of lower-envelope crossings in
$1<s\le2$ for the limiting functions
$\gamma x+s y$ of 996. First use a fixed large
rectangle with the localization probability as
close to one as desired. Given a finite count
the limiting points have a density. Almost surely
no endpoint is a tie, slopes are distinct and no
three lines meet. The winning segments then have
positive lengths. Their sequence is locally
constant in the finite data, with the same
winners detected at sufficiently fine integer
sampling after the time rescaling. This also
works with the vanishing coefficient perturbations
in 996. Finally let the localization error vanish.
The moment bound implies convergence of means,
by first truncating and then using (628).

To compute $\mathbb E K^*$, count changes on the
geometric grid $2^{i/N}$, $i=0,\ldots,N$.
For successive dates the chance of a common leader
is $P_\alpha(2^{1/N})$ by (622), applied with
the earlier observation as time unit. Equivalently
the transformation $x\mapsto s^{-\alpha/(\alpha+1)}x$,
$y\mapsto s^{1/(\alpha+1)}y$ preserves the Poisson
intensity and divides $\gamma x+s y$ by a common
factor. Along doubling $N$ these endpoint counts
increase to $K^*$ almost surely. Hence

$$
        \mathbb E K^*=\lim_{N\to\infty}
                    N\big(1-P_\alpha(2^{1/N})\big)
                 =\frac{\alpha\log 2}{2\alpha+1}.             \tag{629}
$$

The derivative at unity follows by integrating
$\alpha z^{2\alpha}$ on $[0,1]$.

## Independence at widely separated scales

The counts use some of the same early customers.
Their covariances are nevertheless bounded in
absolute value by a summable function of the
block difference. Here are details to avoid
assuming independence of the selected histories.

For blocks $j<l$ set $b=l-j$, $R=b^{1/(\alpha+1)}$
and $n_i=2^{i\alpha/(\alpha+1)}$,
$a_i=2^{i/(\alpha+1)}$ for block indices.
We need only sufficiently large $b$ and $j$ past
a fixed start. Set
$M=\min(2^{j+1},\lceil C'R n_j\rceil)$ for
$C'\ge\max(C_2,2/c_2)$.
Approximate $K_j$ by a variable $U$ determined by
customers through $M$. If $M=2^{j+1}$ use the
actual count. Otherwise $R\le c_2 a_j$, so compute
the changes just from (625), taking zero if
the list is empty. Then $\Pr(U\ne K_j)\le C e^{-cb}$
by localization, and $\mathbb E U^4\le C(1+b)^4$
by the binomial count (use factorial moments through
order four). Cauchy–Schwarz and (628) thus give
$\|U-K_j\|_2\le C(1+b)e^{-cb/4}$ with adjusted
constants.

Now replace the first $M+1$ customers of block $l$'s
**history** by independent copies at indices
$0,\ldots,M$. Call the new count $K'_l$. It is
independent of $U$ and distributed as $K_l$.
Here $R\le c_2 a_l$ for all sufficiently large
$b$, since $a_l$ grows exponentially in $l$.
Localize both versions at scale $R$. The event
that either version has any candidate in (625)
at indices through $M$ has probability at most

$$
    2(M+1)F(C_2 R/a_l)
       \ \le\ C (1+b) 2^{-\alpha b/(\alpha+1)}.                \tag{630}
$$

Use (618) and the bound on $M$. On successful
localization without such a candidate the two
counts agree exactly. Hence $\|K_l-K'_l\|_2$
is bounded by a constant times the fourth root
of the right side of (630) plus an exponentially
decreasing term, again by bounded fourth moments.
In the covariance use $K_j-U$ against $K_l$
and $U$ against $K_l-K'_l$. The two norm bounds
and $\|U\|_2$ uniformly bounded prove summability.
Finitely many short separations use (628) directly.

It follows that the variance of a sum over the
first $J$ blocks is $O(J)$. Chebyshev's inequality
and summability along $J=k^2$ show that averages
there tend almost surely to (629), using the
convergence of means. Monotonicity of cumulative
counts extends this to all $J$ by the ratio of
successive squares. The same monotonicity between
$2^j$ and $2^{j+1}$ proves (627). These counts are
longitudinal for a single operating agent under
the given arrival law. They are not an estimate
of evolutionary success or of the physical costs
of identifying a leader.

## Comparison with random hulls

In the homogeneous case $\alpha=1$ the limiting problem
in 996 is the first-quadrant Poisson hull problem of
[Groeneboom, §1 Definition 1 and Theorem 1](https://arxiv.org/pdf/1111.2504#page=1)
(L200). Dilate both coordinates by $\sqrt c$ to get
unit intensity and vary the slope $s/\gamma$. Its
logarithmic jump count centering, one third times
the log of the slope ratio, agrees with (629). The
same author's [2023 discussion, p. 173, Lemma 1 and following](https://diamhomes.ewi.tudelft.nl/~pgroeneboom/naw5-2023-24-3-172.pdf#page=2)
explains the infinitesimal extra area method for
counting such jumps. In the present notation, given
a current leader at height $y$ in the limiting
configuration, the extra competitor intensity for
a slope increase from $s$ to $s+h$, $h>0$, is
$c h y^{\alpha+1}/(\gamma(\alpha+1))$ by integrating
the wedge as in (623). For $\alpha=1,c=\gamma=1$
this is $h y^2/2$. Conditioning only on the
leader leaves this additional region unrestricted,
as can also be checked by the same finite-rectangle
integration as in 997.

Thus the logarithm at $\alpha=1$ is familiar geometry.
Here the discrete customers arrive over time, losses
include both slope and date of sale, and the *sum* of
signed streams determines preferences. The fixed-window
limit alone would give neither the almost sure count
in that discrete history nor the occupation of actual
rankings. We do not transfer a central limit theorem,
an area variance or any time inversion argument to
this setting. The arXiv note itself addresses a
correction concerning area.
