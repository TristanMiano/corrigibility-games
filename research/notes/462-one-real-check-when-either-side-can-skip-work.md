# One real check when either side can skip work

**E12, an uncommitted inspection game.** [461](461-a-user-can-be-the-last-person-to-act.md) gives a price for a real option to direct a resource. What if it is hard to tell that the input will work at the other outlet? We allow a provider to choose **any set** of defective units and users to test named units in any order, stopping whenever they wish. In one regime a single check suffices in equilibrium, even though neither party binds itself to diligence. There is a price in actual bad offers, and a different equilibrium can lose the trade altogether.

## The smallest relevant assurance

A particular bid is being considered before local activation. H can take a credible alternative worth $h_0$, including another offer or idle use. The claimed service if real gives $h_0+b$ after all expenses except checking, where $b>0$. There are $N\ge1$ physical units whose flexible use is at issue. For a set $D$ of defective units, acceptance gives $h_0+b-L_D$ with
$$
               L_\emptyset=0,\qquad L_D>b\quad (D\ne\emptyset).
               \tag{1}
$$
Write $L=L_{\{1,\ldots,N\}}$. For example, if a unit preassigned to the most likely use loses $1-m$ in expectation, take $L_D=(1-m)\,\#D$ and $b<1-m$. The comparison is local. A single unverified unit is worth more than the premium over the *actual* alternative. Another example is a production requirement for which every unit must be flexible. When a small fault still leaves the bid preferable, (1) is a reason to change this model.

The provider chooses its configuration privately before seeing any check. Its gain on activation is $G$, measured against the use still available upon refusal. It pays a real premium $C>0$ for full preparation, sunk on either decision. The saving $S_D$ from defects satisfies
$$
 S_\emptyset=0,\qquad S_{\rm all}=C,\qquad
                 S_D<\frac{\#D}{N}C\quad(0<\#D<N).                  \tag{2}
$$
A fixed positive expense to support even one alternative use plus a common price for every working unit gives (2). The very cheapest apparent offer already supports the fixed outlets, and any common bill for that base is counted when deciding whether to apply. Keep $G>C$ and contingency-independent gains for now. Assume an actual use remains valuable to the seller even if the user's receipt is deficient. The ability to recognize the true task **before** choosing preparations, and any opportunity to repair units on demand after a test, would change this technology.

A check costs H $p>0$. It can select any one of the remaining units and ascertain whether it supports both local uses. Start with nondestructive and correct trials. A selector on H's own equipment or a direct test of a separable, limited service could supply that power. A test of a different program or a simulation chosen by the applicant requires further evidence. The same physical resource remains at the station afterward for immediate activation. The user can accept, take the alternative, or continue checking. The provider observes no sample in time to change the configuration. There is no public precommitment to testing. All subsequent claims use sequential rationality at observations and ordinary randomization against the other party's strategy.

## Why intermediate deception disappears

On finding a defect switch immediately. This is strict by (1), since no further observation can make a defective configuration worthwhile. A pure inspection strategy is therefore an **ordered list** to test until the first failure, followed by acceptance on passing the list, or immediate acceptance or refusal. A positive-length list followed by rejection even on success wastes its expense. This representation also covers adaptive random tests by drawing the user's randomization in advance along the all-success path. Silence about the configuration has the same meaning at each stage of that path except for the tests passed.

Let $a$ be the probability of starting a nonempty list, $t$ that of immediate acceptance, $1-t-a$ that of immediate refusal. For each nonempty $D$ let $m_D$ denote the conditional probability that a nonempty list touches $D$, for $a>0$. The provider's gain from using $D$ relative to full preparation is
$$
                         S_D-Ga m_D .                               \tag{3}
$$
For an entirely defective offer this is $C-Ga$. If any proper nonempty $D$ were optimal, (3) would have to be at least $\max(0,C-Ga)$. It would follow that
$$
                              m_D<\#D/N .                            \tag{4}
$$
For if $m_D$ were at least this large, (3) would be strictly below $(\#D/N)(C-Ga)$, between or below the two pure endpoints. With $a=0$ only the full saving can maximize (3).

But the user could substitute a single uniformly random test for **every** nonempty list. On all proposed proper defect sets in the provider's support this would strictly increase detection by (4), with strict value from (1). Detection of the other two configurations would be unchanged and inspection cost could only fall. That would strictly improve H's strategy. Thus **no proper nonempty defect set has positive equilibrium probability**. The proof allows deliberate attention to particular units and deliberately concentrating defects where the user is unlikely to look. It uses access to a uniform draw as an available deviation. If a class of units is inaccessible or testing a particular unit costs much more, this argument needs a replacement.

## Price and risk with an actual deal

Consider equilibria with a positive probability of activation. Pure full preparation invites no checks and then a complete fake. A pure fake invites refusal. Both configurations must therefore occur, and the user can gain no information from a second trial on the equilibrium path. Since a working offer has positive probability, performing a second trial after a pass would strictly waste resources. Write $q$ for the probability of a fully defective offer. The only relevant H gains over the fallback and the provider's indifference condition are
$$
 \begin{array}{c|c}
 \text{Accept immediately}& b-q L\\
 \text{Test one unit}& (1-q)b-p\\
 \text{Refuse immediately}&0
 \end{array}
 \qquad\qquad a=C/G .                                               \tag{5}
$$

If
$$
                            p<b(1-b/L),                              \tag{6}
$$
every equilibrium with **strictly positive provider return before the common entry bill** has the following probabilities and payoffs
$$
 \begin{split}
     q&=p/(L-b),\qquad a=C/G,\qquad t=1-C/G,\\
     \Pr(\text{real and used})&=1-q,\quad
     \Pr(\text{defective and used})=q(1-a),\quad
     \Pr(\text{fallback})=qa,\\
     E U_H-h_0&=b-qL,\qquad E V_A=G-C .
 \end{split}                                                       \tag{7}
$$
These equations price the check in H's net payoff. Before deducting the expected inspection expense $ap$, add it back. For a proof, $0<a<1$ requires an additional best action for H. At $q=p/(L-b)$ both active choices pay strictly more than zero. At the candidate intersection of testing and rejection, $q=1-p/b$, immediate acceptance pays strictly less than zero under (6). This second intersection permits testing with probability $C/G$ and refusing outright otherwise, with zero gain for the provider before the common bill. The provider would then be indifferent between both configurations and declining the opportunity. This selects no profitable application at any positive avoidable base price. Accordingly (7) describes **every equilibrium with a strictly profitable application**, or every active equilibrium with a strictly positive common entry cost smaller than $G-C$ when the provider has the option of declining the opportunity. If that price is already sunk, retain the zero-return possibility as well. In (7) the provider's return is stated before this common charge.

At equality in (6) all three actions tie at $q=b/L$ and any feasible split of the immediate acceptance and refusal probabilities is optimal for H. The provider gets $Gt$ before the entry charge. Above the boundary a costly test is everywhere beaten by at least one of the two immediate alternatives. No positive-return application survives. A uniform choice of the single tested unit implements (7), the second intersection for a sunk fee and the boundary mixtures by (2)–(3). With nonuniform sampling each proper subset must still be tested with enough probability to cover its saving under (3).

There is always a coordination risk in relying on a promised unobserved choice. If no entry is expected and every off-path applicant is believed to have omitted the work, refusing immediately is sequentially rational. A positive common entry charge then supports staying out. Even after a sunk reservation, a fully defective configuration and certain refusal can sustain no activation. This is a reason to ask what physical test, advance order, public evidence or competition could select the profitable continuation. A voluntary opportunity in (7) is a useful benchmark, not a prediction of unique launch.

## How good a fallback makes a check worthwhile?

For a fixed $L$, a positive bid advantage admitting (6) exists precisely when $p<L/4$ if the entire interval $0<b<L$ is admissible. The premium must lie between
$$
                  b_\pm=(L\pm\sqrt{L^2-4pL})/2 .
$$
Also impose (1). A high fallback can bring users close enough to be willing to reject an inferior offer but leave too little to justify paying for information. A very low fallback may make the damage worth accepting even after a test. In the intermediate range users can rationally check and the seller can profit. If a producer can choose the smallest observable premium subject to a positive base of business, the lower price boundary, tie behavior there and the risk of selecting no trade all matter.

For example take $N=4,L_D=0.4\#D$, $b=0.30,p=0.026,C=1,G=2$. Then each application is real with probability 0.98 and H tests with probability one half. A real one is always used. Users accept a defective one on 1% of attempts and obtain their fallback on 1%. They gain 0.268 over the fallback on average. If control is adequate only on the full offer and not on the fallback, **2%** of attempts fail the control requirement. Improving that fallback to the target, with the same strategic incentives, would reduce failure to **1%**. Changing the value of a fallback in general also changes $b$. Both controls and original payoffs must be recomputed.

This calculation is favorable to inexpensive verification only under specific conditions. It uses the last physical act, user access to a real test on every unit, an affordable substitute, a fixed expense of supporting the other use and a timing that rules out selective post-test substitution. Its strength is that a user need not maintain a perfect commitment to inspect, and the provider can choose every partial fake. Its limitation is the residual incentive to economize on checking when actual service seems likely. A negotiated interest in the use itself can influence that incentive, but if its installation is hidden it too must earn its place in the equilibrium.
