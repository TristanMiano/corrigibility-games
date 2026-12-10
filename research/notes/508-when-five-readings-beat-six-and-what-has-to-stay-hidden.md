# When five readings beat six, and what has to stay hidden

**E12, a costed evidence design.** How might a station without a single highly reliable reading obtain the evidence in [507](../notes/507-imperfect-readings-of-an-uncertain-installation.md)? A common source of error can make agreement among all observers a particularly poor test. It can even give the parties a joint reason to purchase a limited summary. This is a design for inducing effort under uncertain readiness, not a general recommendation to hide diagnostic information.

## Repeated readings of one installation

Use $x_0=.10,x_1=.995$, $w=.25$ and the costs in 507. Let an overlap occur after preparation with probability $q$, independent of actual readiness, on which $n$ readings are taken together. The design, price, $n$ and $q$ are public before preparation, the draw is not. Fix $n$ for each design. With probability $1-\rho$ the readings are conditionally independent, each correct with probability $.90$. With probability $\rho$ they repeat **one** reading with that accuracy. A shared reference or identical upstream measurement could have this effect. Unknown correlation would have to be priced as uncertainty. For a ready or unready installation put $p=.9$ or $.1$ respectively. Its likelihood of $j$ positive readings is
$$
 f_p(j)=(1-\rho){n\choose j}p^j(1-p)^{n-j}
  +\rho[p{\bf1}_{j=n}+(1-p){\bf1}_{j=0}].
$$
Write $a_j=f_{.9}(j),b_j=f_{.1}(j)$. To get effort against the low conjecture the likelihood ratio must exceed $R=75.782327\ldots$ from 507. Two positive readings have ratio $81$ at independence. The exact condition for them still to suffice is
$$
           \rho<\frac{.81-.01R}{.81-.01R+.1R-.9}
                         \simeq .0077524 .
$$
At $\rho=.10$ even three of three are insufficient. With four, **three** of four have ratio $81$, while all four fall short. The inconsistent observation rules out the common error in this model. Unanimity can result from a single low-quality reading. A different distribution of shared faults can reverse that ordering.

The lower endpoint of 507 requires
$$
 q\,W>u,\quad
 W=\sum_j y_j(D_1a_j-D_0b_j),\quad
 u=\frac{c_A}{g(x_1-x_0)}-B_0=.004924595\ldots,                     \tag{1}
$$
where $y_j$ is the probability of a response to count $j$. With no overlap H works only at the high conjecture. We minimize $nq$, the expected number of individual readings per installation. Actual **peak** count $n$, deadline and cost of access to this experiment must also fit. In particular one highly accurate ready-made reading can be better than every design here.

## Seeing everything and seeing an agreed summary

With unedited access to the count, $y_j={\bf1}_{a_j>Rb_j}$ at the lower endpoint (take no effort on indifference). With an agreed, possibly randomized summary, a necessary inequality is
$$
                   \sum_j y_j (a_j-Rb_j)\ge0.                       \tag{2}
$$
Sum the receiver's incentive over messages answered with work. Conversely, send one bit indicating whether to work using those probabilities. With strict (2) the favorable bit induces work, and the other bit induces no work since the total ratio over all counts is one. A boundary with positive available slack in an included signal can be approached from the strict side. This argument requires commitment to the reporting rule, including access to the underlying data.

Maximizing (1) subject to (2) and $0\le y_j\le1$ is a fractional knapsack calculation. Include every observation with ratio above $R$. For ratios $t<R$ with positive gain the return per unit of constraint used is
$$
                          (D_1t-D_0)/(R-t).
$$
It increases in $t$ since $D_1R>D_0$. Fill in descending order until the margin in (2) runs out, or gains become nonpositive. Exchanging two out-of-order fractions in units of constraint proves optimality. No high-effort design at the low prior can do better by using additional messages. Retain the no-reading signal separately. The numerical optima below also pass the other endpoint. In particular for $q<.1$, even subtracting the largest possible loss $qD_0$ on all observed negative terms, the no-reading contribution $(1-q)(D_1-D_0)$ at $x_1$ easily exceeds $u$.

At $\rho=.10$ the resulting infima are as follows. Values are rounded, prior to charging for the summary.

| Peak count $n$ | Work-inducing raw counts at low prior | Raw $nq$ | Best summary $nq$ |
| ---: | --- | ---: | ---: |
| 1–3 | None | infeasible | infeasible |
| 4 | 3 | .16819 | .11059 |
| 5 | 4 | .18683 | .05908 |
| 6 | 4 or 5 | .16247 | .06773 |
| 7 | 5 or 6 | .17299 | .07821 |
| 8 | 5 through 7 | .17371 | .08934 |

For **every** design $W\le D_1$, hence $nq> nu/D_1=.011031799\ldots n$. This proves the minimum for summaries over all counts once $n\le5$ has been checked. For raw access check through $n=14$. The six remaining values for 9–14 are $.18257,.18867,.19729,.20514,.21392,.22256$. The lower bound excludes 15 and above. Six is the raw optimum, with four also efficient on the peak versus average comparison. The five-reading summary always accepts four or five positives and uses about $.262$ of cases with three. Robustness requires backing away from equality. If timing and batch size are hidden too, one must redo (2) over the larger experiment space.

## Would anyone buy the simpler summary?

Try just **at least four of five** with no lottery. At low prior the favorable masses are $.916686$ and $.010414$ in the two physical states. Their ratio is about $88.02$. Now $q>.0120373$ approximately suffices. At high prior both summary messages and no news induce effort. The unfavorable ratio $.08419$ exceeds the upper-end requirement $.04231$. Installation effort is strict under every consistent belief for $q=.013$. The entire gain over raw access concerns what the parties would do facing a less optimistic partner. At the selected high effort H actually prepares on every signal.

As a priced instance let $q$ be available in thousandths. Charge $.50$ per actual reading prepaid at its expected use, plus $.015$ to fit and verify a deterministic threshold on the count. The meter can be shared across many jobs. The owner has to front $.0475$ for this installation with an actual **five-reading** capacity at the station. If it must instead pay all $2.50$ at signing the example loses its force. No work is expected to be free merely because it is rarely needed. The provider must have a use for the released capacity on the other occasions, or an already available recurring test at this marginal cost.

This design is cheapest among raw counts and these threshold meters. Three or fewer cannot induce the required response, four cannot beat it even with randomization, and $n\ge6$ needs $nq>.06619$. At five the looser threshold three fails (2) and unanimity alone fails (2). A separate randomizer at extra price above $.0025$ cannot improve the choice on this grid since $q=.011$ cannot pass at five. The summary fitting could cost up to about $.04873$ on top of the readings before even the *continuous* raw-count lower bound becomes as cheap. Check endpoint and participation too.

Under the low-continuation selection of 507 whenever low effort is possible, $P_h=.9537675$, A earns $8.951733$ and H $.138442$, approximately. The total $J_h=9.090175$ still clears the comparison there. A cannot earn more using a cheaper share, a higher quarter-unit share or an unprepared station, by the bounds of 507. At the actual share the upper bound on successful installation performance is obtained with H always working and A fully prepared. The selected design attains it. A thus pays for the summary. Under favorable unobserved expectations, or with a large recuperable success share financed by H in advance, another method could displace it. No private advance from H is available in this numerical menu.

The receiver could want the raw count after seeing a summary. At posterior $p$ of readiness the conditional private value of even **perfect** additional information before choosing effort is at most
$$
 \min\{p(wD_1-c_H),(1-p)(c_H-wD_0)\}
             \le \xi(wD_1-c_H)<.0104 .
$$
Use the smaller expected regret of always declining and always working. Thus a required reopening cost of $.011$ individually borne by H suffices against this purchase under every belief. At the high conjecture the actual value of seeing the full count conditional on an unfavorable summary is about $.00373$. At the low conjecture it is about $.00157$ on a favorable summary. Free accessible information is therefore a serious bypass. One implementation consumes the readings at the counter and supplies only the threshold result, with independent reassessment too slow or costly. A cannot choose what it reports after seeing the installation. A cannot profit on the selected path from subsidizing the user's access to greater detail, since H already prepares with certainty. Off path, a second channel through which A can selectively offer a reading or compensation would have to be priced as an alternative signaling game. Raw access, common error and the price of an inspectable reporting rule are consequential capability assumptions. They may easily favor direct human operation or a conventional arrangement over this design.
