# When there is always a more patient customer

A small change in the distribution of future partners can separate repeated amendment ending in a stable priority from repeated amendment that never settles. Give successive visitors **different** $\beta_i$ in [906](906-persistence-depends-on-relative-patience.md), still independent draws, independent of uniform $u_i$ on the sphere in $d\ge2$. Let $r_i=\beta_i/\delta$, with essential supremum $\rho>1$ and $\delta\rho<1$. Under the quadratic payment model impose $\delta\rho^2<1$. Assume the language, stock and price capacity of 902–905 for all possible types. If types have infinite support this includes a growing record of the active rates or equivalent descriptions.

The seller still chooses the additions in (375), with strictly positive own gain. No expected preference for customers of one orientation or another drives what follows. Its installed profile is

$$
  p^{(t)}_k=w+\sum_{i=0}^t r_i^{t-i+k}u_i .
                                                                  \tag{385}
$$

Compare unit representatives in (382), and let $G(e)$ denote the unit representative of $((\rho^k e)_k,0)$ for a unit vector $e$. Here $w$ is fixed and the private weight before normalization is one.

**Boundary.** If $\Pr(r_i=\rho)>0$, the unit representatives converge almost surely to one $G(e)$ with random uniform $e$. If $\Pr(r_i=\rho)=0$, they approach the **same distribution** in law but visit arbitrarily small neighborhoods of **every** $G(e)$ infinitely often almost surely. There is no almost sure limiting priority in the second case. Unnormalized new interests remain genuine at both sides, and the size of each amendment relative to the criterion being changed vanishes.

## An attained maximum

Multiply (385) by $\rho^{-t}$. For fixed $i$ the contribution at delay $k$ tends to $\rho^{k-i}u_i$ on the event $r_i=\rho$ and to zero otherwise. In (382) the $i$th term is bounded by $\rho^{-i}/(1-\delta\rho)$ including when it has yet to arrive. Dominated convergence gives limit $((\rho^k L)_k,0)$ with

$$
                  L=\sum_{i:r_i=\rho}\rho^{-i}u_i .
$$

There is a first such visitor almost surely. Its continuous direction, independent of the others given the rates, makes exact cancellation a null event. Rotation invariance gives the law of the limit. Even a very small positive probability of a highest type suffices, with no gap required to the other types.

## Growth and loss of early influence without an atom

Write $a_{it}=r_i^{t-i}$, $M_t=\max_{i\le t} a_{it}$, $Z_t=\sum_{i\le t} a_{it}u_i$. Almost surely $M_t^{1/t}\to\rho$. Indeed each fixed rate below $\rho$ is exceeded eventually, use a countable sequence tending to $\rho$, and $M_t\le\rho^t$. Conditional on the rates and all directions except one maximizing coefficient's, the event $\|w+Z_t\|\le\epsilon M_t$ forces its direction into a ball of radius $\epsilon$. For $0<\epsilon<1/2$ such a ball intercepts at most $C_d\epsilon^{d-1}$ of the sphere, as seen by projection onto a tangent plane about any point of the cap. Taking $\epsilon=e^{-\eta t}$ for rational $\eta>0$ and summing the probability bounds yields

$$
 \|w+Z_t\|^{1/t}\ \to\ \rho,\qquad
 \|(P^{(t)},1)\|_*^{1/t}\ \to\ \rho \quad\text{a.s.}               \tag{386}
$$

The upper bounds use $(t+1)M_t/(1-\delta\rho)$ plus a constant for the second norm. Each actual addition has size at most $1/(1-\delta\rho)$, so the normalized change tends to zero. When there is no atom at the upper endpoint, every finite prefix contributes only a strictly smaller exponential rate than (386). Omitting that prefix does not affect any subsequential limit or limiting distance to a fixed point. Thus the event that a given $G(e)$ is an accumulation point is a tail event up to null sets. It has probability zero or one by independence.

## Shape and direction in distribution

Condition on a rate sequence with the growth of $M_t$ just proved. Set $\sigma_t^2=\sum_{i\le t} a_{it}^2$. For every fixed $k$,

$$
 \frac{\mathbb E[\|\sum_i a_{it}(r_i^k-\rho^k)u_i\|^2\mid(r_i)]}
             {\sigma_t^2}
      =\sum_i\frac{a_{it}^2}{\sigma_t^2}(r_i^k-\rho^k)^2\to0.
$$

For rates a fixed distance below $\rho$ the squared weights sum to at most $(t+1)\max(1,\rho-\epsilon)^{2t}$, negligible by (386)'s bound on $M_t$. For the remaining rates use continuity. Taking square roots and summing against $\delta^k$, dominated by $2(\delta\rho)^k$, shows that $(P^{(t)},1)$ differs from $((\rho^k Z_t)_k,0)$ by $o_{\Pr}(\sigma_t)$ in norm.

To justify division by the realized length, $\|Z_t\|/\sigma_t$ is uniformly unlikely to be close to zero as the threshold tends to zero. If this failed, take a sequence of counterexamples and pass to a subsequence where $M_t/\sigma_t$ converges. A positive limit is covered by the same spherical-cap bound. For limit zero the independent normalized summands satisfy the triangular-array central limit theorem. Explicitly at fixed $\xi$ the characteristic function of each factor with normalized coefficient $c_i=a_{it}/\sigma_t$ is
$1-\|\xi\|^2 c_i^2/(2d)+O_\xi(|c_i|^3)$ by symmetry and boundedness. The product tends to $\exp(-\|\xi\|^2/(2d))$, since $\sum c_i^2=1$ and $\max c_i\to0$. A nonsingular Gaussian places vanishing mass on shrinking closed balls about zero. Both subsequences contradict failure.

It follows by the triangle inequality for normalized vectors that the distance to $G(Z_t/\|Z_t\|)$ tends to zero in probability. The latter has exactly the uniform directional law by symmetry. Removing conditioning gives the distributional conclusion. In particular every ball of radius $\epsilon/2$ about any fixed $G(e)$ has positive limiting lower probability. The event of entering that ball infinitely often has at least that probability, by taking unions over all dates after $n$ and then intersecting over $n$. Consequently the **limiting lower distance** to $G(e)$ is less than $\epsilon$ with positive probability. This last event is unchanged by deleting any finite prefix, so has probability one in the no-atom case. Intersect over reciprocal integers and a countable dense set of directions. Closedness of the set of subsequential limits proves the assertion for all directions. This proof does not assert that every possible subsequential limit has geometric shape in the absence of a top atom.
