# What to measure when an unused option makes the incumbent pay

Nobody ever switches providers. A founder is willing to pay two units to give the next administration a choice. **Every one of those units can be a material gain.** The incumbent pays two to retain the business. Looking at both sides of the deal can uncover the direct value of the right even when this concession is hard to observe separately.

## A challenge to the price test

In [335](335-which-partners-would-the-successor-actually-choose.md) the terms of existing options were fixed. In [341](341-what-can-the-old-partner-offer-to-keep-you.md) a partner could respond to a new option. Combine them. A founder can authorize any subset $S$ of a finite roster of willing replacements. Each $j$ offers a net gain $g_j$ from service in that weather, with its use charge already subtracted and its offer binding. Each leaves the original district I with the same loss $l$ on departure. The joint law of these offers is the same whenever their holders are available. I can respond **after seeing which offers the customer has**. The original founders remain separate individualists, and C's founder assigns extra value $\rho$ to having at least one effective alternative.

As in 341, a commissioned incumbent with $z/(z+D)<i<1$ would accept a release with no title charge, but can offer a transfer on continued service. Use $0<z<l$, a transfer capacity $0\le B\le l$ and unit efficiency. C's current weight is $0\le u<1$ and its choice of supplier is free. These appointments are fixed for the comparison. On the empty menu C stays. On any nonempty menu write $G=\max_{j\in S}g_j$. All parties use the same resolution of ties between replacement offers. From the retention test in 341 the departure threshold is $U=ul+(1-u)B$. The incumbent's payment and the customer's founder-valued material gain are
\[
  T(G)=\frac{G-ul}{1-u}\,{\bf1}_{ul<G\le U},\qquad
  \phi(G)=T(G)+G{\bf1}_{G>U}.                                    \tag{1}
\]
If $G>U$ the best replacement is used. Otherwise the old service continues, with either a positive payment to C or no change. A transfer is feasible while the old joint line still operates. The outside offer is a genuine alternative, including in a year in which I succeeds in retaining C. The same checks in 341 apply because no lower-ranked replacement offers C a better alternative to a dispute.

Take two replacements, each worth three on its own in all weather. Use $l=B=4,u=1/2$. With either available, C will stay for two, and I wants to offer that much. Thus the customer's three gross prices are all $2+\rho$ and each observed switching frequency is zero. The quantity $V_C(E)+V_C(W)-V_C(EW)$ in 335 is now $2+\rho$. Applying the fixed-terms inference directly would overstate the authority value by two. Identical service by the same firm does not match the receipts.

## Three ways to recover the price

Use signed **reservation** values $V_C,V_I$ in the same early resource units, before charging for acquiring a menu. I's value can be negative. All values below are normalized to zero on the empty list. Let $P(S)$ denote the probability of changing provider and $A(S)$ the probability of either a positive retention payment or a provider change. Let $\bar T(S)$ be the unconditional mean payment on a given menu including zeros. Then
\[
 \begin{split}
     V_C(S)&=\rho+\bar T(S)+\mathbb E[G{\bf1}_{G>U}],\\
     V_I(S)&=-\bar T(S)-lP(S),\\
     V_C(S)+V_I(S)&=\rho+\mathbb E[(G-l){\bf1}_{G>U}].
 \end{split}                                                       \tag{2}
\]
These are the two **founders'** anticipated gains, even though a different pair makes the operating decisions. Any earlier cost of maintaining one supplier that changes across menus must be added back to use gross prices.

Write $w(H)$ for the alternating sum of a menu table $H$, taking nonempty subsets $S$ of the roster $N$ with sign $(-1)^{|S|+1}$. In a fixed realization, ordering the partners by $g_j$ gives
\[
 w\big(S\mapsto h(\max_{j\in S}g_j)\big)
                           = h(\min_{j\in N}g_j).
\]
Indeed terms with any specified top available partner cancel in pairs using a lower alternative, unless there is no lower alternative. This works for any function $h$ on the nonempty menus' maxima, even if discontinuous or taking negative values.

With $G_{\min}=\min_j g_j$, put $p=w(P)$ and $a=w(A)$. Then $p=\Pr(G_{\min}>U)$ and $a=\Pr(G_{\min}>ul)$. The former is the probability **every partner could cause a switch**, the latter the probability every partner could induce at least a response by the incumbent. Three conclusions follow.

1. With exit rates and **transfer records**,
   \[
       w(V_C-\bar T)=\rho+\mathbb E[G_{\min}{\bf1}_{G_{\min}>U}].
   \]
   Where $p=0$ this identifies $\rho$. With $g_j\le M$ the extra term lies between $Up$ and $Mp$.
2. With the two **founders' reservation values**,
   \[
       w(V_C+V_I)=\rho+
                   \mathbb E[(G_{\min}-l){\bf1}_{G_{\min}>U}].
   \]
   Thus $p=0$ again suffices. With overlap the extra term lies between $(U-l)p$ and $(M-l)p$. Here the correction for continued relationships is automatic, even with missing transaction records.
3. With **counts of active responses** but no amounts or second founder's price, the contamination of $w(V_C)$ lies between $Up$ and $Mp+B(a-p)$. In particular $a=0$ suffices, whereas $p=0$ alone can leave the entire apparent price attributable to changes in the old terms.

The third bound uses that $G_{\min}$ triggers a transfer only on the difference between the two events. These are bounds from those summaries. The full information in all menu tables, shared loads or known productivity could tighten them. The test assumes stable replacement offers, a common retention technology and the same underlying opportunities. Supplier discounts affected by other suppliers, such as in 347–348, can change which replacement wins as well. Recording actual terms and conditioning on matched opportunities remains important.

## Which purchase is feasible?

Suppose the two identical options in the example cost $0.6$ to establish at least one and require a binding joint appointment by both original districts. C may be willing to spend as much as two at $\rho=0$ to arrange a private replacement threat. I needs two in compensation. With available early transfers, both strictly choose the appointment precisely for $\rho>0.6$ in this setting. If C controls independent access unilaterally, it buys for any price below $2+\rho$ instead. A material payment can therefore be compelling evidence for the direct value of the right **when both sides had to gain and both anticipated the same unchanged supply**, and poor evidence when only the beneficiary decided.

A market observation of one side signing after receiving an unknown inducement is weaker than the two gross prices in (2). If actual switching is impossible on the path but both sides have strictly positive expected gains from a costly joint appointment, the same sum argument gives a simple lower bound on their combined valuation of the right. It requires checking that neither earns any other material benefit, including at dates of disagreement. Where a supplier can only be booked by someone already possessing a different goal, the price of the change also belongs in that accounting.
