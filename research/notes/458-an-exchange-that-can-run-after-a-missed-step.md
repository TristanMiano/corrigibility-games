# An exchange that can run after a missed step

**E12, what has to depend on the other side?** The last-service calculation in [457](457-how-far-a-small-last-service-can-carry-an-exchange.md) can make a large transaction depend on a small secured amount. It is tempting to require every partial failure to cancel the whole remaining process. We can let either owner unilaterally trim its own work and still collect part of the future return. Here is an exact feasibility test in that case. In particular it prices simultaneous reductions in dependence at *every* handoff.

## A physical sequence with substitutes

Allow $2n$ dated steps, H on odd steps and A on even ones. Prepare divisible lots of sizes $z_j\ge0$ in units of work, $z_{2i-1}=x_i,z_{2i}=y_i$ in the notation of 457. The last one is $e=y_n$. A unit of active capacity admits its specified lot. Producing fraction $f\in[0,1]$ of a lot costs $fz_j$ and actually makes $r fz_j$ units useful to A on a human step or $s fz_j$ useful to H on a producer step. The next opportunity has active fraction
$$
                   1-\alpha_j+\alpha_j f,\qquad 0\le\alpha_j\le1
                   \tag{1}
$$
of this step's capacity. Normalize initial capacity to one. Work and receipts on each surviving part scale with it. A participant can also retire at its own decision, keeping prior gains. At the final step either a preinstalled device serves the surviving lot, or the changed A wants to serve it because $\theta>1$ up to the full $e$. The new objective values the actual terminal human use. On a smaller surviving job all of it is still inside the cap.

For example, a schedule of coupled tasks can take a fresh batch from one owner, make it available for local use, and thereby admit the next batch which samples its result. A fraction of the next tasks can use a preset input regardless. Think of many parallel, divisible operations with the same proportions on every surviving path. The results of the first use and the opportunity to continue must both be counted correctly. Receiving information can have immediate local value and allow a new computation. When goods instead have to be spent enabling the next operation, that consumption belongs in the next cost. An owner who can keep the valuable result and quietly provide a much cheaper substitute for the next input can have a smaller effective $\alpha_j$.

A plan can omit a step **in advance** and leave the following work independent of it. A planned zero does not create a zero-cost lever over the next party. When choosing an architecture we allow scaled lots or moving work to a later step with a separately available use. If skip-free access requires a positive minimum size, the zero-size corner is a bound for that architecture. No option to stop or to use the preset inputs depends on a threat to reject future useful work. On a failure the owners actually continue at the remaining capacity. The routing of the remaining lots here is fixed. A later price change or use of a substitute technology calls for a fresh comparison.

## Backward calculation

Write $(u,w)$ for the utilities from the remaining route at full incoming capacity as viewed by H and the operative A. In particular $w$ already includes $\theta e$ for the terminal use. Suppose that all subsequent lots would be completed on any remaining fraction. An H sender choosing $f$ obtains
$$
                         -fz_j+(1-\alpha_j+\alpha_j f)u .
$$
Immediate use of its work goes to the other side. Therefore full supply is a best response exactly when $z_j\le\alpha_j u$. The analogous bound for A is $z_j\le\alpha_j w$. This tests all partial deviations, not only complete failure. After including the step, the new pair of values is
$$
 \begin{array}{c|c|c}
 \text{owner}&\text{range of the work }z&\text{values including this step}\\ \hline
 H&[0,\alpha_j u]&(u-z,w+rz)\\
 A&[0,\alpha_j w]&(u+sz,w-z).
 \end{array}                                                       \tag{2}
$$
The increments of utility used here measure goods retained after each original work charge. The endpoint $f=0$ preserves the actual substitute route. The stated actions at equality use full performance. Positive margins yield the strict version. Conditional on any past shortfall the same comparisons hold on the surviving fraction. This gives sequential optimality for the specified continuation selection.

Scale $e$ to one. Just before H's last step the feasible balances, including the last two steps together, are
$$
   (s-x,\theta-1+rx),\qquad
   x_{\min}=\max(0,(1-\theta)/r)\le x\le x_{\max}=\alpha_{2n-1}s.
   \tag{3}
$$
H can keep $(1-\alpha_{2n-1})s$ without its final effort. A must cover the cost of the final device's act from the remaining project, including any interest in H's outcome. If the second balance were negative, the preceding voluntary A action could profit by retiring. When $n=1$ the initial participation condition already requires nonnegative original payoff. Work here is paid on delivery. If an agent has prepaid the last work irreversibly, change its continuation cost instead. A nomination that falls away on underperformance by H has different consequences too.

If the interval is empty, the route cannot be completed in this class at any positive scale. Otherwise prepend steps $2n-2$ down to 1 by (2). This constructs a compact convex polygon $S$ of possible balances, allowing segments and single points. Indeed each step maps the previous feasible region with a linear bound on $z$ by a linear map. It has the zero-step choice and preserves nonnegativity of both coordinates. Finally subtract $\theta$ from the second coordinate to recover the **original** A payoffs for unit last service. For general $e$ scale all these outputs by $e$. The proof uses no hidden continuing power of A's original objective after the change. It checks that objective only in deciding whether to enter the process.

## Price of any requested pair of gains

One can test the frontier without searching a tree of plans. For weights $a,b\ge0$ compute $h(a,b)$ by the following rule. Save the original weight $b$ as $b_0$. Start at step 1 and end at step $2n-2$, updating only the indicated component at each step.
$$
 \begin{array}{ll}
     H:\quad a\leftarrow a+\alpha_j[rb-a]_+ ,
        & A:\quad b\leftarrow b+\alpha_j[sa-b]_+ .
 \end{array}
$$
At the end use
$$
 h(a_0,b_0)= as+b(\theta-1)
        +\max_{x\in\{x_{\min},x_{\max}\}}(rb-a)x-b_0\theta ,           \tag{4}
$$
where $a_0$ likewise denotes the initial weight. This is the maximum of $a_0 U+b_0 V$ over the original unit-scale payoffs. For an H step, taking a weighted sum in (2) leaves a coefficient $rb-a$ on $z$. The upper endpoint is best at a positive coefficient and zero at a negative coefficient, proving the first update. The other update and (3) give the rest.

Consequently for $T>0,v>0$ the least terminal amount giving at least $T$ to H and $v$ to A in original gains is
$$
      e_*=\max_{a+b=1,\ a,b\ge0}\frac{aT+bv}{h(a,b)}                 \tag{5}
$$
when all denominators are positive. If one is nonpositive, no scale can meet both requirements. The more general test, also for zero targets and separately priced implementation, is $aT+bv\le e\,h(a,b)$ for every pair of nonnegative weights. To see sufficiency, subtract the nonnegative quadrant from the scaled compact payoff set. This is a closed convex set with finite support only in nonnegative directions. A missing point has a closest point in the set. The direction from the latter to the former strictly separates the point by the first-order inequality for squared distance. That contradicts the support tests. A finite calculation suffices. Start with $a$ in $[0,1]$ and $b=1-a$, split affine pieces at every switch of sign in (4) and the preceding updates. On a piece a ratio of affine functions with positive denominator has derivative of constant sign. Check all endpoints. Equivalently solve (2)–(3) as a linear feasibility problem at fixed $e$.

For **exact work totals** $X,Y$ use $(sY-X,rX-Y)$ and test the support inequality for all real directions, including negative weights. The same updates maximize the linear function even then, since the incoming balances in (2) are nonnegative. There is no disposal of productive work implicit in this version. Capacity bounds on individual steps can be put directly on the corresponding $z$, and bounds on temporary liquidity imposed on the physical prefixes. Formula (4) without those constraints is then an optimistic bound.

## How large is the effect?

Let $r=s=2,n=3$, target $U=V=3$ from [457](457-how-far-a-small-last-service-can-carry-an-exchange.md), and let half the next work be available after complete refusal on **every** earlier action. The exact least $e$ rises from $3/16$ to $12/11$ for the ordinary device and from $3/26$ to $4/7$ for $\theta=2$. The following schedules in units of $e$ show attainability.

| Implementation | $x_1$ | $y_1$ | $x_2$ | $y_2$ | $x_3$ | $y_3$ | $U/e=V/e$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ordinary | 0.75 | 1.25 | 1 | 0.5 | 1 | 1 | 2.75 |
| Changed | 2.25 | 2.75 | 2 | 1.5 | 1 | 1 | 5.25 |

All moves after the first through the last H step saturate (2)–(3). At the first H step the owner can do less than the maximum. For necessity use weights $(2,1)$, indifferent on $x_1$. All subsequent upper choices are optimizing by (4). Both targets together cost nine in that weighting, and the two upper values per unit are 8.25 and 15.75. These give the displayed minima. Each meets **the same** work totals $X=Y=3$. If final dependence drops below $1/4$, an unchanged owner with no prepaid work cannot even fund the last pair from its returns. At full independence throughout, a new concern for the last use can motivate a gift, yet no human input is privately worthwhile and the founder gets no positive return on buying the change.

A physical dependence measured by what the next user **can** do without the previous lot need not match (1) when it can pay to substitute or adjust the price after an omission. The pertinent object is the value it can still secure. An interested supplier of a shortcut can deliberately change that value. Conversely the parties may want to link useful steps to avoid financing or checking much larger obligations. Pricing those changes, the cost of keeping a change in force and the selection of a division remain separate tasks.
