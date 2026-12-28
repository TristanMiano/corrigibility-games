# The loss from finitely many discount factors

In [909](909-trade-in-a-limited-language-of-values.md) let $\mathcal L$ hold any vectors at distinct rates
$0<s_1<\cdots<s_m<1/\sqrt\delta$ with $1$ among them, and founder $w$ constant. Write $E_r=(1,r,r^2,\ldots)$. A customer has $H=E_r u$, $0<r<1/\sqrt\delta$, with $\|u\|=1$. The discounted inner product of scalar streams $E_r,E_s$ equals $1/(1-\delta r s)$. Compute the orthogonal projection $\mathcal P E_r=\sum_j a_j(r) E_{s_j}$ in the scalar version of this language.

The exact formulas are

$$
\begin{aligned}
 a_j(r)&=
     \prod_{\ell\ne j}\frac{r-s_\ell}{s_j-s_\ell}
     \prod_{\ell=1}^m\frac{1-\delta s_j s_\ell}{1-\delta r s_\ell},\\
 \|(1-\mathcal P)E_r\|_\delta^2
    &= \frac1{1-\delta r^2}
       \prod_{\ell=1}^m
              \frac{\delta(r-s_\ell)^2}{(1-\delta r s_\ell)^2}.
\end{aligned}                                                     \tag{390}
$$

For proof, form the rational function

$$
            D(z)=\frac1{1-\delta r z}
                         -\sum_j\frac{a_j(r)}{1-\delta s_j z}.
$$

The normal equations are $D(s_j)=0$. Assume $r$ is distinct from all the stored rates. Multiplying $D$ by the product of its $m+1$ denominators gives a degree at most $m$ polynomial, hence a multiple of $\prod_j(z-s_j)$. Evaluating this polynomial at $z=1/(\delta r)$ fixes the multiplier as $\prod_j\delta(r-s_j)/(1-\delta r s_j)$. Evaluation at $z=1/(\delta s_j)$ then gives the first formula. The second is $D(r)$ since the residual is orthogonal to the fitted component. Both hold at stored rates by direct substitution.

## Effects on adoption and funding

The new coefficient written at stored rate $s_j$ is $r a_j(r)u/s_j$, since it must shift to $r a_j(r)u$ tomorrow. At least one coefficient is nonzero for every $r>0$ by the positive inner products with the stored streams. Under a new amendment even a customer more impatient than every supported goal can cause a **negative** contribution to one stored rate. The total public score can always be represented by nonnegative weights on the two physical uses as in 839. The signed basis coefficients are internal to this representation. They are not promises of negative physical service.

By (389) the loss of pre-rent surplus from imperfect representation is
$$
               l_m(r)=\tfrac12\delta r^2\|(1-\mathcal P)E_r\|_\delta^2 .
                                                                  \tag{391}
$$
Each extra distinct rate strictly reduces this loss at every $r$ that was previously missed. Indeed
$(1-\delta rs)^2-\delta(r-s)^2=(1-\delta r^2)(1-\delta s^2)>0$.
On any compact interval inside $(0,1/\sqrt\delta)$ containing all possible and all stored rates, each factor in the product in (390) is at most some $q<1$, by continuity. Consequently $l_m$ decays at least geometrically in $m$ under exact real arithmetic, **even if the new rates cluster**. Coefficients in the first formula can then be very large. Uniform affordability of the machines, numerical stability and exact real precision across $m$ do not follow from the surplus bound.

Suppose a replaceable processor can be chosen once before any signal or meeting, independently offering zero, one or more additional rate entries. Include common service capacity sufficient for each option in a finite comparison, with cost $K_m$ of fabrication, disclosure and power paid from private stock in advance. Assume no later replacement before the end of the comparison, and actual customer power as in 909. The controller ranks the machines by

$$
       \frac{\mathbb E\min\{g(r)-l_m(r),c\}}{1-\delta}-K_m ,
             \qquad g(r)=1/[2(1-\delta r^2)] .                  \tag{392}
$$

This follows from (389) and its private income identity, since the founder's own production term is common and the actual rents are subtracted. A strict cost below the difference selects an enlargement in a two-option comparison. When counterproposals are cheap enough to cap both seller gains by $c$, a positive price for the better representation is rejected despite a strict improvement in joint surplus. This statement includes a one-entry machine using only rate one. An ordinary immutable incumbent with the same present orders would instead have pre-rent gain $1/2$ and no willingness to pay beyond the resulting gap in (392). The comparison requires no change in future bargaining rights, search or combat power with fabrication.
