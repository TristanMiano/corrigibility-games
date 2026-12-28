# Trade in a limited language of values

Is exact representation of every customer's preferences essential in [907](907-when-there-is-always-a-more-patient-customer.md)? In [905](905-the-exact-price-of-an-enduring-concern.md) limit the **successor** profiles to a fixed, finite-dimensional real linear space $\mathcal L$ of finite norm (379). Suppose the shift $S$ maps $\mathcal L$ onto itself. It is then invertible on that space. Let $\mathcal P$ denote orthogonal projection onto $\mathcal L$ in the inner product of (373), now on square-summable discounted streams. Profiles of actual arrivals need not belong to the space. They remain independent centered draws.

One way to choose this language is to implement finitely many fixed decay or growth factors in the controller, each with an adjustable vector. The factors can be provided by a standard device while changing the multiplication law requires a new fabrication run. Every real-valued mixture of those factors is allowed. There is **no** assumption that customers will describe themselves as exactly one of the supported types. The transferred private goods must pay for the actual production under the approximating goal.

The existing order channel can specify the present allocation independently, with its work cost charged to private output. A write and an assignment can be made together. A binding order operates after exchange as in 842. The next opening is controlled freely by the resulting holder with a profile in $\mathcal L$. No current order can bind that holder's later production. Include withdrawal, a free review within the same language, and the destructive choice at every gate. Take $P\in\mathcal L$ at an opening, including off path.

## Equilibrium projection

For a given visitor $H$, define
$$
        J=(h_0,\mathcal P S H),\qquad
        \widehat H=S^{-1}\mathcal P S H .
$$
The notation in the first expression prefixes the current component to the indicated sequence. The unique maximizing present adjustment and next-opening profile are

$$
       x=p_0+h_0,\qquad Z=SP+\mathcal P S H.                     \tag{388}
$$

Install $P+\widehat H$ now, with a binding current order if needed. The customer's shadow on **actual** allocations is $J$, in general different from both $H$ and $\widehat H$. The payment extracting all gains becomes

$$
    s=\langle H,J\rangle_\delta=\|J\|_\delta^2
      =\|h_0\|^2+\delta\|\mathcal P S H\|_\delta^2,\qquad
    g_{\mathcal L}=s/2.                                         \tag{389}
$$

Every $\mathcal P S H\ne0$ gives a genuine enduring preference change at strictly positive incremental value against a present order leaving the old profile. If $\mathcal P S H=0$, such an order attains the entire gain, and changing the freely acting successor loses strictly. The approximation loss at a meeting relative to perfect representation with corresponding future opportunities held fixed is the missing $\delta\|(1-\mathcal P)S H\|_\delta^2/2$ of joint surplus.

To verify this, note that future visitors' realized increments $J$ have mean zero by linearity. Hence expected physical output from opening $Z$ is exactly $Z$. Expected net private income from that opening is
$$
        \Pi_{\mathcal L}(Z)=
          \frac{\mathbb E\|J\|_\delta^2}{2(1-\delta)}
                               -\tfrac12\|Z\|_\delta^2.
$$
Indeed every future visitor pays its squared response norm while displacing in expectation half that norm in private production, with zero cross terms as in 905. An arbitrary next-opening target $D$, even outside $\mathcal L$ as an **evaluator**, consequently scores the plan starting with $Z$ at the constant plus
$\langle D,Z\rangle_\delta-\|Z\|_\delta^2/2$. This is uniquely maximized over $\mathcal L$ at $Z=\mathcal P D$. Taking $D=SP$ verifies review and withdrawal. Taking $D=S(P+H)$ verifies the continuing choice in (388) after the customer's participation inequality is added. The current part is uniquely optimized by $x=p_0+h_0$ through the same square completion. The difference from independent service is exactly $J$ as claimed. This verifies both the price and the gain, and applies to expected mixtures of choices. As in 847, extension rights independent of the operative goal subtract $[g_{\mathcal L}-c]_+$ from price and gain, leaving $Z$ unchanged. That change need not preserve the seller's incentive to buy a larger language beforehand.

Uniform capacity is needed on **all** written profiles. In the finite geometric languages below the coefficients of $\widehat H$ are bounded uniformly for bounded $\|H\|_\delta$ by continuity of the inverse on $\mathcal L$. Apply 904–905 with envelopes covering each of $H,J,\widehat H$ and their shifts, and all required present orders. For arbitrary finite $\mathcal L$ choose a basis, bound the absolute coefficient of each basis vector and take the entrywise sum of its norms times those bounds. The resulting envelope has finite discounted square sum by the triangle inequality. This covers currents after installation too. Use the larger private depot and transfer capacity through the attack gates, with any current binding order surviving a peaceful acceptance. If a separate order cannot be combined with installation, the optimization over $\widehat H$ has a different current cost.
