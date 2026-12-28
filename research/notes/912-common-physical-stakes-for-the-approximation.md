# Common physical stakes for the approximation

In [911](911-arbitrarily-close-welfare-opposite-long-run-conclusions.md) a potential confound is that each finite processor can have very large positive and negative internal coefficients. Does the disagreement in paths require comparing machines with different **physical** exposure to attack or different capacities to produce the promised service? The following bound permits a single cap and work schedule over the entire sequence. Instruction and precision costs remain separate.

For scalar power series $B(x)=\sum b_j x^j$ use $|B|_\lambda=\sum|b_j|\lambda^j$ with $\lambda=.51$. This is submultiplicative by the triangle inequality. Use $\delta=1/4$, $1\le s,r\le4/3$ as in 911. In (390) the ordinary generating function of the residual is $D(x/\delta)$. Its factorization is

$$
 \frac1{1-rx}\prod_j
          \frac{r-s_j}{1-\delta r s_j}
                      \frac{x-\delta s_j}{1-s_j x}.
$$

Each factor after the initial series has norm at most

$$
 \frac35\left(\delta s+\frac{\lambda(1-\delta s^2)}{1-s\lambda}\right)
 \ \le\ \frac35\left(\frac13+
                   \frac{.51\cdot .75}{.32}\right)<.92.         \tag{395}
$$

Expand the second rational expression in powers of $x$ with constant coefficient $-\delta s$ and later coefficients $(1-\delta s^2)s^{j-1}$. The initial series has norm at most $1/.32$. Thus even as $m$ grows, the actual projected stream at delay $k$ differs from $r^k$ by at most $(.92)^m\lambda^{-k}/.32$. The written increment has the same bound multiplied by $r\lambda$ for $k\ge1$ by (388), and (394) controls the value at zero.

Take $b_k=6\lambda^{-k}$ simultaneously for all written and service increments and true customer demands. Since $\lambda^2>\delta$, (379) holds. Use the **same** output caps, work, depot loss, stock and payment bounds from 904–905 in every machine and the exact comparison. The profile caps allow each write after any permitted opening and the following shift. If arbitrary alternative profiles are confined by these caps, (388) still attains its unconstrained maximum even against those alternatives. The different limiting rankings therefore survive a matched physical comparison.

Testing an infinite stream against arbitrary caps is itself an implementation question. In this geometric example bound each individual written **increment**, with free reviews permitted for admissible final totals. For a sufficient certificate for an increment compare its contribution to the generating-function norm at $\lambda$ to a fixed constant. Equivalently one can give the prescriptions (388) a symbolic certificate (395), accept any other verified increments respecting the same bounds, and compare even against the larger capped set. The inequalities do not show that a small common register can certify every possible deviation quickly, or that unlimited sums of large almost canceling coefficients are numerically safe. Those issues affect availability of the prescribed operation and alternative technologies. An ordinary commitment to carry the same approximate streams over many sites would require its own resources and authority.
