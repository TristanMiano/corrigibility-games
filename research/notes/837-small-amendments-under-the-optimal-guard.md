# Small amendments under the optimal guard

At the optimal revision limits in
[836](836-a-portfolio-of-future-revision-limits.md),
how long does an earlier holder's influence
last? Earlier incomes and future payments
were included in that optimization. It
need not select the most stable criterion
or the strongest available protection.

## Rate of tightening

Let $c=p\cdot u$, set $a_d=(d-1)/d$ and
write $F_t$ as in (166). Since
$\mathbb E c=0,\ \mathbb E c^2=1/d$ by
symmetry, at large $F$

$$
 \begin{aligned}
   m(F)&=F+\frac{a_d}{2 F}+O(F^{-3}),\\
   m'(F)&= 1-\frac{a_d}{2 F^2}+O(F^{-4}),\\
   F_t^2&=a_d t+O(\log(t+2)).                                   \tag{169}
 \end{aligned}
$$

For the first two formulas expand
$F(1+2c/F+1/F^2)^{1/2}$ and its derivative
in powers of $1/F$, uniformly in
$|c|\le1$ for $F\ge2$. The odd powers
in $1/F$ of the expectation of the
factor multiplying $F$ vanish by symmetry.
The coefficient of $F^{-2}$ in that factor
is $(1-\mathbb E c^2)/2$. Since
$m(F)>F$ is continuous for $F\ge1$,
the iterates grow without bound.
Their squared increments in level,
$F_{t+1}^2-F_t^2$, tend to $a_d$ with
error $O(F_t^{-2})$. First sum to get
$F_t^2\sim a_d t$, then sum the errors
to get the last estimate.

The largest rotation possible after
$t>0$ is $\arcsin(1/F_t)$, by the tangent
from the origin to the unit sphere about
$F_t p$. Thus each revision is eventually
small **uniformly** over all partners.
It is nonetheless genuine almost surely.
Let $a_t=\mathbb E[p_t\cdot p_{t+1}\mid p_t]$
as in (164). Since the derivative of
$\|F p+u\|$ is the projection of the
adopted direction on $p$, $a_t=m'(F_t)$,
with the right derivative at 1 by
bounded convergence. Hence

$$
          a_t=1-\frac1{2t}+O(\log(t+2)/t^2)
                                  \quad (t\to\infty).           \tag{170}
$$

The leading loss is independent of $d$.
Orthogonal directions shrink less or
more with dimension in both (169)'s
growth and its derivative, and the
factors cancel.

## Exact comparisons with earlier holders

The conditional mean of $p_{t+1}$ is
$a_t p_t$. Thus for $n>i$,

$$
       \mathbb E[p_i\cdot p_n\mid p_i]
            =\prod_{t=i}^{n-1}a_t
            \ \sim\ c_i n^{-1/2},\qquad c_i>0                  \tag{171}
$$

at fixed $i$. Take logarithms in (170)
and use summability of the error and
convergence of the harmonic sum minus
its logarithmic integral. For growing
$i$ the ratio of the product to
$\sqrt{i/n}$ tends to one uniformly
in $n\ge i$, by the same tail bounds.
The time to lose a given fraction of
expected alignment grows in proportion
to how late the initial comparison is
made. The constant open regime of 835
instead gives $\mu^{n-i}$.

The remaining public score in older
criterion $p_i$ after observing $p_n$
is $K_n p_i\cdot p_n$. In (164) we have
$K_n\to k T$ since all the future
$a_t\to1$. This follows by summing
$k$ times the discounted successive
products and taking the limit term
by term. Since $p_{t+1}-p_t\to0$
uniformly, $b_t=\mathbb E[u\cdot p_{t+1}]
\to0$ and $P_t\to k-h\lambda$.
Thus the private part still expected
from opening $n$ tends to $T(k-h\lambda)$
regardless of orientation. The same
separation prices all earlier contributors,
who do not share those private receipts.
The founder environment underlying these
comparisons continues to permit ordinary
half-angle orders at every date. A small
terminal rotation eventually carries very
little of a customer's actual **current**
assignment, even though both are optimal
parts of one bargain.

Finally the cumulative squared movement
satisfies

$$
        \frac1{\log n}\sum_{t=1} ^{n-1}
                       \|p_{t+1}-p_t\|^2\longrightarrow1
                    \quad\text{almost surely}.                 \tag{172}
$$

Indeed the conditional mean at each date
is $2(1-a_t)$. Deviations from the means
are bounded by $O(1/t)$ by the maximum
angle, and orthogonal across dates by
successive conditioning. The variance
of their sum is bounded. Chebyshev's
inequality at $n=\lfloor\exp(j)\rfloor$
and summation over $j$ show the normalized
deviations vanish there almost surely.
Monotonicity of the uncentered sum fills
the intervals. Divergence of squared
movement is informative, but by itself
does not establish that all orientations
will be visited.
