# Which plan does the fallback holder choose?

The maximization for [928](928-review-and-deviation-in-the-refusal-construction.md) can be implemented in polynomially many exact register operations in the number of old goods. This avoids either an arbitrary choice by later agents or the need to verify an infinite plan at each gate. Here $q,v$ are nonnegative unit vectors, $d=\cos\alpha\ge1/\sqrt2$, and the problem is
$$
       \max\ q\cdot z,\qquad
       z\ge0,\quad \|z\|=1,\quad v\cdot z\le d .
$$

If $q$ itself is feasible use it, with the stipulated maximizing choices for the actual prescribed ties in 928. Otherwise a maximum must have $v\cdot z=d$. Indeed moving on the short arc toward $q$ increases its score and remains feasible for a little way if there was slack.

For $\lambda\ge0$ try $z=(q-\lambda v)_+/\|(q-\lambda v)_+\|$. At a solution of $v\cdot z=d$ this is optimal by
$$
                q\cdot z'\le\lambda d+\|(q-\lambda v)_+\|
$$
for all feasible $z'$, with equality at $z$. The left side of the constraint on this trial vector is continuous up to disappearance of the positive part. Between support changes its equality test reduces to a quadratic after squaring, with the original sign and interval conditions checked. There are at most as many changes as coordinates. If any component of $q$ lies outside the support of $v$, the test reaches zero eventually and so necessarily passes through $d$.

Otherwise let $M$ consist of the coordinates of positive $v_i$ with largest ratio $t=q_i/v_i$. Before disappearance the test ends at $\|v_M\|$. If this is at least $d$ and some $i\in M$ has $v_i\le d$, interpolate along the arc within $M$ from $e_i$ to $v_M/\|v_M\|$ to get $v\cdot z=d$. This gives objective $td$, the upper bound from $q\le tv$. The required interpolation is again a sphere and linear equation in two dimensions.

The remaining case has a unique top index $i$ with $b=v_i>d$ since $d\ge1/\sqrt2$. Write $v=(b,V)$ with that index first, and $tv-q=(0,L)$. Then $\|V\|<d$. At the optimum $z=(z_i,Ry)$ with $R>0$, $y\ge0$ unit on the other coordinates. Put $w=V\cdot y$. We have $z_i=(d-Rw)/b>0$ and $(d-Rw)^2+b^2 R^2=b^2$. The positive solution obeys

$$
   \frac1{R(y)}=
       \frac{b\sqrt{(V\cdot y)^2+(b^2-d^2)\|y\|^2}
                            -d V\cdot y}{b^2-d^2}.              \tag{422}
$$

The formula is written homogeneously on the right. It is subadditive by the triangle inequality, so $1/R(y)\le\sum_{j\ne i}y_j/R(e_j)$. Minimizing the loss $R(y)L\cdot y$ is therefore achieved on one coordinate. Indeed $L\cdot y\ge(\min_j R(e_j)L_j)\sum_j y_j/R(e_j)$. Try each such pair with $i$. This case includes a holder already pointing along a coordinate very close to $v$.

A direct scan of all support intervals with $O(n)$ work per interval, plus the special-coordinate tests, costs $O(n^2)$ arithmetic operations including square roots. The equipment in 789 reserved only linear work. Provide additional control packs and enough parallelism at each site for the computations here, even on the identity branch, or store the result and verify a maximizing certificate. Charge this access on both service and ordinary routes. The proof does not promise exact comparison of arbitrary continuous weights with bounded physical precision, or fitting this search into the original reservation.
