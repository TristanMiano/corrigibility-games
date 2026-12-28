# Arbitrarily close welfare, opposite long-run conclusions

Consider the company of [907](907-when-there-is-always-a-more-patient-customer.md) under quadratic production and actual [909](909-trade-in-a-limited-language-of-values.md)–[910](910-the-loss-from-finitely-many-discount-factors.md) incentives. Take $\delta=1/4$, $d\ge2$, $r_i$ independent uniform on $[1,4/3]$, and all directions independent uniform on the sphere. Compare perfect representation with a sequence of machines, each supporting any $m\ge2$ distinct rates in this interval including $1$. All parties see the chosen language, set prices accordingly and can write arbitrary vectors at each of its rates. Couple experiments by using the **same actual customers**. Assume common bargaining rights and a controller proposal. Counterproposal rents can also be included as in (392).

**Result.** The machines' expected founder values, before any fixed fabrication cost, approach the optimum. Their normalized preferences approach the full solution on every fixed finite stretch of history. Yet **each** finite machine has a single almost sure limiting terminal orientation. Perfect representation admits sequences approaching every top-rate orientation. For every finite machine the distance between coupled normalized goals has almost sure limiting upper value two, the largest possible in (382).

## Why every finite machine settles

Here $s_m>1$. At rate $s_j$ the coefficient vector just after the sale at date $t$ is, by (388)–(390),

$$
  v_{j,t}={\bf1}_{s_j=1}w+
      \sum_{i=0}^t s_j^{t-i}\frac{r_i}{s_j}a_j(r_i)u_i .         \tag{393}
$$

All these additions are bounded for the fixed machine. Each top coefficient added is almost surely nonzero, since the lower $m-1$ interpolation points have probability zero. Multiply by $s_m^{-t}$. The lower coefficients tend to zero, using a geometric series or a linear bound for $s_j=1$. The highest tends to the absolutely convergent sum $\sum_{i\ge0}s_m^{-i}(r_i/s_m)a_m(r_i)u_i$, nonzero almost surely by conditioning on all but the first direction. The profile normalized in (382) therefore tends to the unit representative of $(E_{s_m} e_m,0)$ with $e_m$ the direction of this sum. Every customer still elicits an actual amendment.

Under exact representation there is no top atom. Almost surely (907) gives subsequences approaching all $G(e)$ **on a single event**, hence also $G(-e_m)$ for this path-dependent direction. Even if $s_m<4/3$ the two limiting representatives have opposite public components at every delay, and zero private weight. Their distance is two. Countably many machines can be compared on the same event. This uses admission of long-lived claims in the finite machines, not a claim that all possible domestic techniques must extrapolate in this manner.

## Why finite observations need not reveal the difference

Equation (391) bounds the welfare loss geometrically, also under (392) since truncation at $c$ is 1-Lipschitz. For the preference itself one must check not only the tail fitted in (388) but the current component of the operative objective before dispatch. Taking the leading coefficient at infinity in the expression for $D(z)$ of 910 gives

$$
      1-\sum_j (r/s_j)a_j(r)
       =\prod_j \frac{s_j-r}{s_j(1-\delta r s_j)} .             \tag{394}
$$

Indeed the coefficient of $1/z$ in $D$ equals $-(1/r-\sum_j a_j/s_j)/\delta$. Compare to the multiplier of its numerator divided by the leading coefficient of the denominator. Every factor in absolute value is at most $(1/3)/(5/9)=3/5$. Thus the full written increment $\widehat H$ tends uniformly to $H$ in the norm (379), using (390) for its tail. Restriction by $S$ has operator norm at most $\delta^{-1/2}$. Up to any fixed date the error therefore tends uniformly to zero by adding finitely many shifted errors. This implies convergence in (382) by Cauchy–Schwarz, also after normalization since private weight is one. No sampling of future realized directions was used to fit a customer.

The convergence even holds for **realized** founder value above common stocks on a coupled path, uniformly over signs and rates. In fact physical service contributions differ by $J_i-H_i$, of discounted square-sum norm at most some $\epsilon_m\to0$ uniformly by (390). At the founding date the delayed contribution to the error has norm at most $\delta^{i/2}\epsilon_m$. Sum these bounds. Both full production paths have uniformly bounded discounted square-sum norm by the same argument using bounded $\|H_i\|_\delta$ and $\|J_i\|_\delta\le\|H_i\|_\delta$. The change in total work cost is bounded by half the sum of those two norms times the error norm. The founder's public change satisfies the corresponding Cauchy–Schwarz bound with the norm of its constant profile. Finally receipts converge uniformly by (389)–(391), including rent corrections. This proves the claim. The comparison conditions on hardware and common control costs, with computable prices in the idealized language. It does not make exponentially expanding physical stakes or arbitrary precision cheap.

Thus early accuracy of actual prices, physical behavior, preferences and even lifetime welfare may give extremely weak evidence on the fate of the installed ranking.
