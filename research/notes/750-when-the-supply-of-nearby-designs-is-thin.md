# When the supply of nearby designs is thin

The positive density hypothesis in 656 and later work helps produce the strict inequality (369). What can go wrong with convergence to the same distribution if near-optimal designs are available but much rarer?

A useful comparison is [Dereich and Mörters, *Emergence of condensation in Kingman's model of selection and mutation*, arXiv:1207.6203v1, §1](https://arxiv.org/pdf/1207.6203v1). They present a one-supply selection model with independent fresh entry, and their Theorem 1 studies concentration near the best fitness in a regime with an integrable inverse shortfall. In (139), taking one scalar supply in $(0,1]$ with supremum one gives their displayed update after relabeling the entry share. Then (140) would demand divergence of that integral. In the two-supply setting the relevant supporting slope is itself affected by the distribution and we can have many distinct preferences at one performance point. Below we derive an example directly. We do not use their scaling theorem or attribute a convergence result on inherited preferences to it.

## Full support without a common limit

Take $d=.42,b=.25,\omega=.40$ and $\chi=.70$ in 650–653. At the repeated endpoint $z_R$ the price $x_R$ from (122) is less than $.13<x_c$. Thus $z_R$ strictly wins the supporting comparison in supplies. It maximizes (123) on the full hull. For positive trial prices $x$ near $x_R$ write

$$
     r_x(z)=X+xY/\omega,\qquad
     D_x(v)=1-r_x(z(v))/r_x(z_R).
$$

The shortfall $D_{x_R}$ is nonnegative on all designs. Its only zeros are the recurrent careers at exact threshold $.40$ from the R row of 747. Indeed only that seasonal performance attains the bound at the strict supporting price, an opening would lose, and a first sale has positive probability and must deliver the same optimal performance afterwards. So $l<x_c$ and $w=w_l$ as in 633. Conversely each such point attains the bound.

Let new operators draw birth preferences with density **proportional to $D_{x_R}(v)$** relative to area on the full rectangle. This fixed law $\rho$ is deliberately chosen for the comparison. The initial successful approximation to an exact balance could be hard to produce without learning from a parent. No owner is rewarded for its preferences and every open set still gets positive probability. The result below would also hold under fixed positive upper and lower multiples of this density.

On a small closed price interval around $x_R$, the functions $D_x$ are uniformly comparable to $D_{x_R}$. In fact each unnormalized shortfall $r_x(z_R)-r_x(z(v))$ is affine and nonnegative across the entire interval $0\le x\le x_c$. At prices bounded away from both ends the weights on the two endpoint shortfalls are comparable by linear interpolation. Division by the bounded positive normalizers preserves comparability. Thus $\int d\rho/D_x$ is uniformly finite there.
First transmit only the birth pair. At every sufficiently small fixed $m>0$ there are stationary laws of the form

$$
     \mu=\frac{m\rho}{D_x}
                     +\left(1-m\int\frac{d\rho}{D_x}\right)\sigma, \tag{374}
$$

where $\sigma$ is **any** probability on the exact R designs. The first term uses zero mass on that graph. Its total is uniformly $O(m)$, so the expression defines a probability. Compute the new price using (122) on this trial measure. It is independent of the particular $\sigma$, continuous in $x$ by dominated convergence, and within $O(m)$ of $x_R$ since all supplies are bounded. Thus some interior price reproduces itself. At that price
$\int r_x(z(v))\,d\mu=(1-m)r_x(z_R)$ since $\int D_x\,d\mu=m$. The self-consistency of the price gives $r_x(z)/\int r_x\,d\mu=g_\mu(z)$, hence the required (139).

Every stationary law for these small $m$ has this structure. Indeed the stationarity equation implies $(1-m)g_\mu\le1$ on its support in supplies, hence also on the entire exposed comparison since $\nu\ge m\rho$ at stationarity and every maximizing **supply** for a positive price is approximable on open sets as in 653. Consequently (146) still applies, so any stationary price lies near $x_R$. The denominator $1-(1-m)g_\mu(z(v))$ is at least $D_x(v)$. If strictly positive at $z_R$ then the resulting law has total mass at most $m\int d\rho/D_x<1$, impossible. Equality there gives (374).

In particular no single stationary distribution attracts every initial law in total variation. From a population with a density each finite generation still has a density. No such path can **even have a total variation limit** because that limit would have a density and be stationary, by continuity of the update with positive bounded supplies. The mean at stationarity is close to full repeated negotiation; the exact preferences that provide this performance are undetermined.

## What acquired inheritance does

With **any** positive fixed $\tau$ the stationary law is instead unique and attracts every initial distribution in total variation. In the proof in 657 it suffices to have the positive density bound on the strip $0\le w\le.10$. Here that strip stays a positive distance in performance below the R optimum. Otherwise the first operating threshold in an unpaid career would have to approach $.40$, and the succeeding career after a first job would have to be R. Inverting (62) for those thresholds requires

$$
          \liminf w\ge .40+9(.40-x_c).60>.18
$$

as in (66), a contradiction. Thus the lower bound needed in (149) holds. In this environment both target supplies O and R have a whole interval of $l$ providing them. The diverging target contribution follows even for trial prices far from $x_R$. Equations (369)–(373) now give the claim. Acquired inheritance produces the very **exact** designs that are hard to draw independently.
