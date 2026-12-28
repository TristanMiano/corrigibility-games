# Uncertainty about the next opportunity to break away

In [916](916-waiting-to-sell-the-last-standing-rule.md)–[918](918-a-founder-can-buy-either-end-of-the-range.md) take any distribution of rates as specified there with $\rho>1$ and $\delta\rho^2<1$. It may have gaps or atoms. Keep retention on exact equality. Let $M=G(r)$, $a=1-\delta$ and write

$$
  P(z)=\Pr(M>z),\quad L(z)=\mathbb E(M-z)_+,\quad
  C(f)=\min(f,\delta J(f)).
$$

Here $L(z)$ denotes the upper-tail integral of sale gains in this calculation, distinct from the price $L(r)$ in 915. A useful parametrization of the **effective** threshold $z=f+\delta D$ is
$$
 f=z-\frac{\delta}{a}L(z),\qquad
 D=\frac{L(z)}a,\qquad
 J=D+2f\frac{P(z)}{a+\delta P(z)} .                             \tag{410}
$$
Subtract $\delta D$ from (404) and compare (405) and (406). The map from $z$ to $f$ is continuous, strictly increasing and onto the relevant range, and $z<G_*$ iff $f<G_*$. Thus more resistance delays or prevents a strategic sale. It also increases the actual cost of sales that still happen.

## An interval where either protection or capacity can be worth buying

For $0<f<G_*$, $C(f)>0$ and $H(f)>0$ by (407) and $b(r)>0$. There must be a positive probability of $b(r)>C(f)$ since $b(\rho)>G_*$ and $b$ is continuous. At both $f=0$ and $f\ge G_*$ the loss $H$ is zero. Thus a strictly positive price can be paid to get either inexpensive repeated writes or credible resistance from **every interior exposure** when the corresponding instrument is feasible. Both directions are valuable even if the first seller can wait for free with its old objective or use a general writer at any meeting.

For two distinct levels $0\le C_1<C_2<G_*$ the fixed point of $\mathbb E\min(b+\delta H,C)$ is strictly larger at $C_2$. First compare by monotonicity and contraction, then by the common positive chance that $b>C_2$. Moreover the difference cannot exceed $C_2-C_1$ since adding that constant to the lower fixed point gives a supersolution. Thus $H$ moves in exactly the direction of $C$ on those levels. The chance of a switch alone is insufficient to sign the change.

At a threshold $z$ in an interval with continuous density $q$ of $M$,
$$
    \frac{dz}{df}=\frac{a}{a+\delta P(z)},\qquad
    \frac{dJ}{df}
     =\frac{P(z)}{a+\delta P(z)}
                -\frac{2fa^2q(z)}{(a+\delta P(z))^3}.            \tag{411}
$$
Differentiate (410) using $L'=-P$. On the branch $C=\delta J<f$, an incremental barrier helps the founder when the last term dominates. In a gap with positive tail it harms. On the branch $C=f<\delta J$ increasing the conversion cost harms directly. At an atom, the fall in $P$ gives a downward jump in $J$ for $f>0$ under the retention convention. If there is no atom at $G_*$, $H\to0$ from the left. A top atom causes a strictly positive left limit and the discrete fall to zero. These boundary statements follow by (410), strict monotonicity and continuity in $C$.

## Actual deferral of activation and actual replacement

Take $\delta=1/4$, $\kappa=1$, $f=2/15$ and let $r=3/2$ with probability $p=1/4$, $r=1/10$ otherwise. Only the high rate has $G>0$, equal to $22/105$. With $f<G$ the optimal switch on the standing rule occurs at the **next high** buyer, since $\delta D<G-f$ by (405). Thus $J=(4/13)(f+22/105)=48/455$ and $C=12/455<f$. The low buyer has $b=1/798<(1-\delta) C$ and the high buyer has $b>C$. Since $H\le C$, a low buyer leads to an ordinary order while the original objective still holds. A high buyer leads to installation, giving

$$
              H=\frac{(1-p)/798+pC}{1-\delta(1-p)}.
$$

The controller first changes on encountering a high buyer. It then keeps its standing criterion through subsequent low offers, replacing it in favor of continuing ordinary stream amendments at the **second high buyer**, almost surely. The same high willingness to pay that initiates the rule also ultimately buys its removal. All indicated choices of mode and replacement are strict away from customer participation ties. They persist under small perturbations including a narrow continuous range around each rate. Indeed the maps in (404) and (407) are uniform contractions, and the strict threshold separations keep the two supports on their respective sides in (406). Heterogeneity can therefore change the durations without eliminating the two transitions.
