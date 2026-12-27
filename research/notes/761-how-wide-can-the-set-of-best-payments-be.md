# How wide can the set of best payments be?

Can arbitrarily little indifference over the last allocation overturn the protection premium in 680? At fixed observability even a small payment difference can change whether the investor will pay for an outside option. We give a sharp boundary on the **range** of ties, allowing arbitrary selection within the range, including after deviations.

Keep the class of 680 enlarged as in 760. All output-only preferences are continuous, weakly increasing in all outputs, strictly increasing in $x$. Replace uniqueness by this test. At any public design write $l,d$ for the least and greatest **net** receipts for C among the unconstrained maximizers in (170). Require $d-l\le B$. The extrema exist by compactness. No restriction on the number or spacing of maximizers between them is needed. Keep signed-history and additional commitment services separate. This test covers the output-only comparison with ordinary control matching those incentives at nonnegative fees and no extra veto. The question here is how close the free output-only class can come to the clean bound.

Consider $k=.05$ or $.09$ and the release preference option of 679 at $.01$. With $W$ from 676 define

$$
 \begin{aligned}
     K(k)&=.35-2\{W^{-1}(W(.35)+k)-.30\},\\
     B_c(k)&=\min\{.10,K(k)\}.
 \end{aligned}                                                   \tag{397}
$$

The inverse is taken on the strictly increasing region. Then $K(.05)$ lies between $.1096$ and $.1097$, while $K(.09)$ is between $.0165$ and $.0166$. The infimum of $B$ allowing arbitrarily close approach to the clean optimum is **$.10$ and about $.016515$**, respectively. Below that infimum there is a positive gap even to public mixtures. A fixed positive gap suffices to consider purchase of a sufficiently low-priced safeguard. It does not by itself price that safeguard at $.0005$.

## Necessity

Suppose $B<B_c(k)$ and a sequence of public designs approaches the upper bound in the weighted original score of 677. As before it is enough to rule this out on a sequence of individual public branches and selected pre-investment responses including the deadline choice. Pass to subsequences as needed, with limits for $l,d$ and the actual net receipts on the two proposal roles.
1. By (194) and the shortfall penalty, the perceived and actual net receipts per discovery both tend to $.35$, asymptotic effort is $.625$, and expected shortfall in A's unit tends to zero. Indeed $u(z-v)$ tends to zero since both its value and the loss relative to the effort optimum are nonnegative. As the probability of release on discovery is bounded below by $z/1.6$ for positive $z$, the actual charge $h$ tends to zero. On C bids mean net receipts cannot exceed $.60$ in the limit, by the budget and vanishing shortfall. Thus on holder bids the limiting receipt is at least $.10$.
2. The limiting maximum $d$ is therefore at least $.10$. To see this, on a holder proposal, if $d\ge h$, a maximizing delivery paying at least $h$ can be offered. If C's fallback requires more than that payment it still requires at most $d$, so offer $d$ itself. The current holder can attain its global maximum. The resulting mean receipt cannot exceed $d$. If $d<h$, C will not dispatch on rejection. By the lottery improvement in 672 the mean perceived profit on a holder proposal is zero, so the actual mean is at most $h$. This establishes the assertion in either case. In particular $l$ stays bounded away from zero because $B<.10$.
3. Consider buying the deadline. If this happens on the sequence, on its own proposal C can get at least $.60$ by keeping the old outputs. The incumbent's offer can and must attain its unconstrained maximum, so its mean receipt lies between $l$ and $d$. Thus the limit of $l$ is at most $.10$ and the limiting $d$ is below $.20$. At $.09$ even $W(.35)$ cannot pay for the deadline. At $.05$ deviate to no deadline and $h=.22$ for $.01$. This exceeds every naked payment for all sufficiently late designs. C withholds after any rejection. As in 680 the holder can give that amount with strict gains over its fallback and can only give exactly $.22$ in mean net receipts on its offer. Every optimizing offer releases for sure. On C's own proposal at least $.60$ is available, with certain release by the same conditioning argument. Thus the old C earns at least

$$
                     W(.19)+.22 e(.19)-.01=.049625
$$

   after the change, strictly more than the upper limit $W(.35)-.05=.028125$. This rules out purchase.
4. Without purchase C strictly dispatches after any refusal since $l>h$ eventually. The incumbent must attain its maximum after either proposal, so $d$ is at least $.35$ in the limit. An unmodified C can buy the deadline for at least $W(.30+.5l)-k$, since every maximizing holder offer returns at least $l$. Its actual return has upper limit $W(.35)$. Consequently

$$
                W(.35)\ge W(.30+.5(.35-B))-k
                        \quad\Longrightarrow\quad B\ge K(k).
$$

   This last contradiction rules out even approximate attainment. The two complementary constructions follow.
