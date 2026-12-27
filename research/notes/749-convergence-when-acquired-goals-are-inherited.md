# Convergence when acquired goals are inherited

The stationary law in 657 is in fact **unique**. From any starting distribution there is convergence in total variation for each fixed positive entry rate, even with transmission of acquired goals and correlation between these goals and the resources for reproduction. Thus the calculation in 748 gives actual limiting career frequencies, taking the long population history first at each entry and transmission rate. We obtain this by comparing **parental origins** before forgetting who provided the record. The population mean itself need not improve on each step.

## A result allowing different controllers for different sites

Consider finitely many supplies as in 655. For each supply $i$ let $K_i(v,dw)$ be the expected amount of that supply from a career starting at $v$ which would yield offspring design in $dw$. Its total $z_i(v)$ is positive, bounded and bounded away from zero. The distribution of the inherited goal may depend on both the parental history **and** which supply was used. Kernels, all measurable, are fixed across generations. Think of standard Borel spaces such as the rectangle in 650. With $Z_i(\nu)=\int z_i\,d\nu$, use

$$
       F\nu=m\rho+(1-m)\sum_i s_i
                    \frac{\int K_i(v,\cdot)\,d\nu(v)}{Z_i(\nu)} . \tag{368}
$$

Here $0<m<1$ and all shares $s_i$ are strictly positive and sum to one.

Suppose there is a stationary distribution $\mu$ with

$$
    D(v)=1-(1-m)\sum_i s_i z_i(v)/Z_i(\mu)
                              \ \ge\ \delta>0                    \tag{369}
$$

on the **whole** design set. This means every single parent type would have less than unit weight from its own reproductive sources at the stationary mean, even counting offspring with different preferences. Entry makes this possible. Mere stationarity in a system with transitions does not by itself imply it.
For $\nu$ with finite relative entropy $L(\nu)=\int\log(d\mu/d\nu)\,d\mu$, we have

$$
                 L(F\nu)\le(1-\delta)L(\nu).                    \tag{370}
$$

As in 655 the direction of comparison is important. There may still be outside lineages at positive mass in $\nu$ which have no representation in $\mu$.
**Proof.** Form two probability measures on records of the form (entry, new type) or (supply, parent, new type), keeping the separate terms in (368) under $\mu,\nu$ respectively. On entry records the density of the former with respect to the latter is one. On records from parent $v$ by supply $i$ it equals

$$
                       (d\mu/d\nu)(v)\, u_i,\qquad
                       u_i=Z_i(\nu)/Z_i(\mu) .
$$

This follows by integration since the same kernel generates the new types. Only now project to the new type alone. The density of the first projected law relative to the second is the conditional mean of this record density under the second law. Jensen's inequality applied to $x\log x$ shows that relative entropy can only fall on projection. Since $F\mu=\mu$,

$$
    L(F\nu)\le
     \int(1-D)\log(d\mu/d\nu)\,d\mu
                  +(1-m)\sum_i s_i\log u_i .                     \tag{371}
$$

Write $\nu=q\mu+\nu^\perp$ and $\ell(x)=x-1-\log x$. As in (144),

$$
 L(\nu)-L(F\nu)\ge
    \int D\ell(q)\,d\mu
         +(1-m)\sum_i s_i\ell(u_i)+\int D\,d\nu^\perp.           \tag{372}
$$

Indeed $\int D(q-1)\,d\mu+(1-m)\sum_i s_i(u_i-1)=-\int D\,d\nu^\perp$ by (369) and equality of total masses. Now $\ell$ is nonnegative and $L(\nu)=\int\ell(q)\,d\mu+\nu^\perp(\mathrm{all})$. This proves (370). The total variation estimate in 655 applies with $\mu$ as reference. The argument never treats a transmitted acquired goal as having the productivity of its **new** holder at the parental stage.

## Dropping the initial entropy assumption

In fact (369) suffices for convergence from **every** initial population, at a geometric rate with constants depending on the model and $m$. Here is a proof that also covers designs which can be reached only after many changes in transmission.

For the calculation alone put
$\nu_e=(1-e)\nu+e\mu$ with $0<e<1/2$, write $q_e=(1-e)q+e$, $u_{ie}=(1-e)u_i+e$, and let $L_e(\nu)=L(\nu_e)$. It lies between zero and $\log(1/e)$. We still iterate the original process (368) without adding any $\mu$. To evaluate $L_e(F\nu)$ project the **mixture of record laws**, using the stationary record with probability $e$. Relative to the stationary record law, the density of the absolutely continuous part of this mixture on source $i$ is

$$
                        (1-e)q/u_i+e .
$$

Any singular parental part stays singular while the parent is included. This is where applying the projection *after* mixing simplifies the comparison. In (371) at $\nu_e$ the density in the same direction would have been $q_e/u_{ie}$. Their ratio, actual divided by the latter, is

$$
        \frac{u_{ie}}{u_i}
                      \left(1+(u_i-1)\frac e{q_e}\right).
$$

Both factors are bounded above and away from zero uniformly in $\nu,e$ by the bounds on the supplies. Thus the absolute log ratio is at most $C(e+e/q_e)$. The entry term is unchanged. Using (371)–(372) including this error,

$$
    L_e(F\nu)\le (1-\delta)L_e(\nu)
                         +C'\left(e+\int e/q_e\,d\mu\right).
$$

Where $q_e\ge\sqrt e$ the integrand is at most $\sqrt e$. On the complementary set it is at most one, and $\ell(q_e)\ge\frac12\log(1/e)-1$. Consequently for all sufficiently small $e$

$$
    L_e(F\nu)\le (1-\delta/2)L_e(\nu)+C''\sqrt e.                 \tag{373}
$$

The constants are independent of the starting distribution. At horizon $n$ apply the inequality $n$ times with the **same** $e=\exp(-n)$, for large $n$. This bounds $L_e(F^n\nu)$ by
$n(1-\delta/2)^n+2C''\exp(-n/2)/\delta$, using the exponential function in the last term. By the total variation estimate and the vanishing difference between the mixed and original distributions, convergence follows at a geometric rate. In particular there cannot be another stationary population, even one singular to $\mu$.

## Application and boundary of the proof

In 657 put $s_1=\chi,s_2=1-\chi$, with $z_1=X,z_2=Y$ and $z_1^+=X^+,z_2^+=Y^+$. The kernels are

$$
 K_i(v,\cdot)=(z_i(v)-\tau z_i^+(v))\delta_v
                              +\tau z_i^+(v)\delta_{T(v)} .
$$

Both terms are nonnegative measures, with total $z_i(v)$. They allow different probabilities of an acquired inheritance across the two supplies. Equation (368) is exactly the evolution in 657. Its stationary construction proves (369) with $\delta=1-uR>0$ by (148)–(149). At $\tau=0$ use 655–656. Thus (370) and (373) apply to every fixed $m>0$ and $0\le\tau\le1$ in 748. Since the birth choices determine bounded measurable probabilities of subsequent actions, the lifetime outcomes converge as well. In particular the initial atom in 747 has a permanent effect without continuing entry and none at any fixed positive entry rate when the entry law itself is held constant. An atom supplied **by entry** has the role in (364).

There is also a short check of coverage in this particular application. After two steps any starting population dominates both $m\rho$ and a positive multiple of $\tau T_\#(A_v\rho)$ by (134). By (149), with $1-uR>0$ the stationary measure is bounded above by a constant times the sum of these two source measures. Hence at that date relative entropy is finite, so even (370) by itself gives convergence for this game. The more general argument permits inheritance without this two-step property.

A mean tested at stationarity must satisfy (369) on **all** available types to use this proof, including types that continually produce others. If a highly successful parental design always changes to a less reproductive standard in its offspring, total parental contributions can exceed one even while the population is stationary. Nor does (369) apply to the no-entry dynamics at an optimal face. Even in the present application the contraction coefficient can approach one as entry vanishes. No uniform claim about interchanging the initial and late generations, the first arrival of a new design and the limit of small entry follows.
