# How much of the process do they choose to transfer?

Teaching is a decision about how far to go. A student can buy one recipe, a collection of separable jobs, or the whole process that used to keep the teacher in business. Giving the student more working stock can induce a **smaller** transfer of knowledge even as the student becomes better off.

## An envelope for arbitrary lessons and post-lesson power

Use the game and timing of [the two founders](291-who-pays-for-independence.md), with no enforceable post-release claims in this first comparison. Let $x$ index any feasible lesson, with all post-lesson data allowed to vary with it. Use an increasing strictly convex $C$ as in [the last shift](290-what-would-red-still-choose-after-the-last-lesson.md). Each lesson has base costs $k,k_B$ and costs Red an extra $e>0$ per installation whichever party changes. Let
\[
 \begin{aligned}
 S&=a+b-A-B-k-k_B,       & L&=B+k_B-b\ge0,\\
 \delta&=V-b, \qquad h=\delta_+,   & z&=(L-w)_+,\qquad F(t)=C(t)-t.
 \end{aligned}
\]
Here $w$ is Red's advance stock and Blue can pay back up to $w_B$ at the initial exchange. $S$ measures extra productive output after base costs, in the common clip units of the physical technology. It is also the most Red could gain if it could pay Blue exactly its reservation amount with no waste. $F$ in this note denotes **conversion loss**. It is independent of the utility function.

Assume sufficiently rich capped goals, for example Red slope bound at least $C'(T)$ and Blue bound at least $h/[(1-s)U]$ in each relevant plant. When $T=0$ use a sufficient Red cap from the contest test at zero instead. The reference contest is the one-destination lottery. Let an infeasible option have cost $+\infty$. Compute an ordinary cost $J_0$ as follows.

| Actual continuation with the old goals | Payment capacity needed | $J_0$ |
| --- | --- | --- |
| $h\le T$ and $a-C(h)\ge U$ | $w\ge L-h$ | $F(h)+(h-L-w_B)_+$ |
| Otherwise the parties contest | $w\ge L-\delta$ | $D+(\delta-L-w_B)_+$ |

Set $J_0=+\infty$ if the capacity condition for the actual row fails. The best gain available to a Red proposer from this lesson is exactly
\[
 \boxed{\quad S-\min\{J_0,\ e+F(z)\}\quad}                       \tag{1}
\]
where the second term is excluded if $z>T$. Compare the available gains across lessons and with zero for keeping the fallback. For a strict winning change:

* $z>h$ calls for a Red that values an agreed part of Blue's project.
* $z<h$ calls for a Blue that values Red enough to lower its settlement demand.
* At $z=h$, a winning change can be needed to deter Red's own contest. If $h>0$ this would pay Blue exactly its contest value and ordinary contest would weakly dominate. At $h=0$, Blue may earn more than its contest value and the change can win strictly.

**Proof.** For ordinary settlement pay $p=\max\{-w_B,L-h\}$. Its total cost above $L$ is $C(h)+p-L=F(h)+(h-L-w_B)_+$. For a contest pay $p=\max\{-w_B,L-\delta\}$. Since $a-U=D+\delta$, the analogous cost is $D+(\delta-L-w_B)_+$. This gives the two rows.

Any edited peace must meet $p+t\ge L$ and $t\ge z$, so it costs at least $e+F(z)$ above $L$. A Red cap attains the bound at $p=L-z$ if $z\ge h$. For $z<h$ the Blue cap does so whenever $a-C(z)\ge U$. In the remaining case $a-C(z)<U$, a larger $h$ is either unavailable or worse for Red. The ordinary contest is then an actual continuation. It would give Blue more and Red more at the same advance and lower expense, so the edited lower bound cannot win. For any proposed edited contest, ordinary contest if available gives the same lottery at weakly lower costs. If instead ordinary play selects settlement, it gives each at least its own control value. The same price works. Thus no edited contest improves (1).

For necessity of the named party in a strict winning mode, below $h$ Blue must accept less than $V$. Above $h$ unchanged Red either prefers contest or can offer $h$ to any admissible concave Blue when $a-C(z)\ge U$. A second edit costs more. All these calculations value the package before any installation. They also account for the ability to keep the old service. $\square$

A convenient subfamily has $0\le\delta\le L\le T$. Then
\[
 J_0=
 \begin{cases}
 \min\{D,F(\delta)\},& w\ge B+k_B-V,\\
 +\infty,& w<B+k_B-V .
 \end{cases}                                                     \tag{2}
\]
The cash required for the ordinary deal is the teacher's former earnings plus costs less **its residual expected output from control**. If both power and capability evolve with $x$, the rate of change of that requirement is
\[
                     k_B'(x)+s'(x)Z(x)-(1-s(x))Z'(x).
\]
A rapid increase in Red's relative strength can close the ordinary route. An increase in the output either could recover after taking control can reopen it. Whether the ordinary agreement then ends in combat depends on $D$ relative to the conversion loss, and selection still uses (1). This is a conditional physical comparison. The next family prices $x$ as a choice.

## A soluble family with retained business

Let $x\in(0,1]$ be the share of Blue's former jobs transferred. Before disclosure leave the other jobs on the old service schedule. Each taught unit displaces a net order $\ell$ and saves $d>0$ more work in haulage. Let $f>0$ be a fixed exchange cost. Take
\[
 a=A+(\ell+d)x,\quad b=B-\ell x,\quad k=f,\quad k_B=0,\quad
 Z=A+B+dx-D,\quad V=B-\nu x
\]
with $0<\nu<\ell$, $D>0$ constant. Here the student pays the fixed teaching and registration expense, and any additional teacher work is included in net $b$. Assume $B\ge\ell$, $A>D$, $V>0$, $T\ge\ell$, $C(T)\le A$. These give the endogenous Red success probability $s(x)=1-V/Z$ strictly increasing in $x$. The transferred methods increase both the stock of recoverable output and Red's chance of controlling it. Blue loses $\ell$ per unit of ordinary work and only $\nu$ per unit of expected control output. One implementation of $s$ is a random selection of one of $Z$ units of compatible capacity, of which Blue can independently operate $B-\nu x$. The selected line controls the indivisible site. The linear paths are tractable productivity assumptions, open to variation where copied work also aids recovery by Blue.

With $C(t)=t+\kappa t^2/2$ let $x_b=\min(1,w/\nu)$. To solve for the best extent and mechanism maximize each of the following expressions at the displayed point. Subtract $f$ from the winning value and compare to zero. Ignore the first two when $x_b=0$.

| Candidate for the upper return | Domain | Return before $f$ | Best extent |
| --- | --- | --- | --- |
| Service plus ordinary settlement | $0<x\le x_b$ | $dx-\kappa(\ell-\nu)^2x^2/2$ | $\min\{x_b,d/[\kappa(\ell-\nu)^2]\}$ |
| Entry followed by contest | $0<x\le x_b$ | $dx-D$ | $x_b$ |
| A negotiated preference | $0<x\le1$ | $dx-e-\kappa(\ell x-w)_+^2/2$ | $\min\{1,w/\ell+d/(\kappa\ell^2)\}$ |

**Why the separate maximizations give actual play.** For each $x$ in the first two domains the larger of their expressions is the actual ordinary outcome by (2). When tied, the specified old continuation is peaceful. At any $x$ where the third expression strictly beats both competitors, the implementing edit exists by (1). Maximizing their upper envelope thus only requires their individual maxima. Differentiation gives the three last-column entries. The two ordinary labels cannot be used as arbitrary promises off their respective winning regions. If $x>x_b$ a winning edit is the student's, since $z>\delta$. If $x<x_b$ it is the teacher's, since $z<\delta$. At $x=x_b<1$ with positive $w$, $z=\delta$ and the ordinary route beats an edit.

For a particularly transparent example, let
\[
 A=9,\ B=6,\ \ell=3,\ d=2,\ \nu=1,\ \kappa=1,\ T=3,\quad
 D=1/4,\ f=1/20,\ e=1/10 .
\]
Before any teaching the old lottery gives $8.75,6$, consistent with mutual service at weak consent. Here $s(x)=1-(6-x)/(14.75+2x)$, $U=8.75+3x$, and $h=2x$. Slope limits $4$ and $1$ for Red and Blue suffice. Put
\[
 w_1=\tfrac13-\tfrac{\sqrt5}{10},\qquad
 w_2=\tfrac{\sqrt2}4,\qquad w_3=3-\sqrt{0.3}.
\]

| Working stock | Chosen fraction taught | Outcome |
| --- | ---: | --- |
| $0\le w<w_1$ | $2/9+w/3$ | Red changes and covers a residual order |
| $w_1<w\le w_2$ | $w$ | An ordinary partial sale with peaceful conversion |
| $w_2<w<w_3$ | $\min\{w,1\}$ | They agree to transfer and then contest |
| $w>w_3$ | $1$ | Blue changes and accepts a smaller last order |

At $w_1$ the first two packages tie. At $w_2$ the actual ordinary action is peaceful by the terminal tie rule. At $w_3$ contest and the teacher edit tie. The amount learned falls from about $0.259$ to $0.110$ across the first switch. A small stock lets Red finance a cheaper, much smaller ordinary purchase. The transfer then grows, reaches all jobs during the conflict interval, and stays complete when Blue changes. At $w=0$ the student still gains $11/90-1/20>0$ from partial teaching. The old service remains in place on seven ninths of the jobs.

**Check of the switches.** Before $f$ the maxima are $2w-2w^2$ through $1/2$ then $1/2$ for settlement, $2\min(w,1)-1/4$ for contest, and $11/90+2w/3$ through $7/3$ then $1.9-(3-w)_+^2/2$ for the edit. Settlement first overtakes the edit at the smaller root $w_1$ and beats contest through $w_2$. At $w_2$ contest has already passed the edit, since the two linear expressions cross at $67/240<w_2$. Contest then grows faster until it plateaus at $7/4$. Equating the last edit expression to the plateau gives $w_3$. These are changes in knowledge, behavior and goals, even though the two founders always begin with the same exclusive utility functions.

## Endogenous finance can skip an entire region

Let Red itself be able to divert earlier productive work into $w\in[0,3]$ liquid units at extra cost $cw$, $c\ge0$, sunk before the offer. This price is the opportunity cost of **making** fungible stock available, in addition to the value of actually spending a unit. Both the fallback and the bargaining opportunity subsequently have this sunk cost. Red can also keep the old service and pay nothing.

Optimizing the three maxima above **after** subtracting $cw$ gives respectively
\[
  P(c)=\frac{(2-c)_+^2}{8},\qquad
  H(c)=(2-c)_+-1/4,\qquad
  E(c)=\begin{cases}
       1.9-3c+c^2/2,&0\le c\le 2/3,\\
       11/90,&c\ge 2/3 .
       \end{cases}
\]
At high $c$, zero extent in an ordinary row only gives a supremum and is immaterial. For the last row, $w=3-c$ optimizes on the quadratic part for $c<2/3$. For $c>2/3$, $w=0$ is best. This is optimization over an upper envelope again, with common $f$ deducted after comparison.

Ordinary **peace** never wins under this financing technology. For $u=(2-c)_+\in[0,2]$, $u^2/8\ge u-1/4$ requires $u\le4-\sqrt{14}$. There $P(c)<11/90$. Direct comparison of $E$ and $H$ gives

* $c>293/180$. Red creates no advance stock, teaches itself through Blue on $x=2/9$ of the jobs and adopts the student goal.
* $2-\sqrt{3.7}<c<293/180$. Red makes $w=1$, buys complete disclosure and contests.
* $0\le c<2-\sqrt{3.7}$. Red makes $w=3-c$, buys complete disclosure and pays for Blue's change.

The adjacent choices tie at the two cutoffs. The smallest winning value before $f$ is $11/90$. In contrast, if available equipment only permits $w\le1/4$, at $c=0.8$ the best ordinary peaceful value is $1/2-1/8-0.2=0.175$, larger than the best edit $11/90$ and best contest $0.05$. Red builds to the limit and buys a quarter of the process peacefully. A cap can be a property of existing storage. To claim that someone **chooses** such a cap requires a prior decision and an incentive. Here Red would prefer access to more equipment. The unconstrained optimum demonstrates why a list of outcomes at fixed liquidity can give a misleading picture of which incentives an agent deliberately creates.

## A fixed lesson with two ranges of conflict as power changes

Return to (1) and hold the lesson fixed. Use $a=18,b=3,Z=20,\kappa=1,T=4,A=9,B=6,k=k_B=0.1,w=5,w_B=0$ and $e=1.5$. Let $s$ vary while the fallback stays as in [the indivisible lesson](291-who-pays-for-independence.md). Then $S=5.8$, $z=0$, $D=1$, $L=3.1$, $\delta=17-20s$. Slope $1$ already suffices for the edits needed here. For Blue when $\delta>0$, its required slope at zero is $\delta/[18(1-s)]\le17/18$. For Red needing to deter its own contest at negative $\delta$, the required slope is $(20s-18)_+/(3s)\le2/3$.

| Red control chance, off ties | Selected outcome | Source of the incentive |
| --- | --- | --- |
| $0<s<0.67$ | Blue changes | Blue's future control claim leaves a rent above $0.5$ even after Red extracts every feasible rebate. Red prefers to pay for a lower demand. |
| $0.67<s<(17-\sqrt2)/20$ | Contest after release | The rent plus the lost unit of output costs less than an edit. Meeting Blue's late demand peacefully would waste more than the contest. |
| $(17-\sqrt2)/20<s<0.9$ | Ordinary peace | The two original control values fit within the conversion opportunity. |
| $0.9<s<0.945$ | Contest after release | Red would prefer control even to keeping all of its own shifts. It can still pay Blue enough up front. |
| $0.945<s<1$ | Red changes | Blue's expected control output is too small for even the full advance to bring it up to its entry value. A Red that preserves Blue's ordinary work can obtain the lesson. |

For $\delta\ge0$, ordinary cost is $\min\{1,\delta^2/2\}+(\delta-3.1)_+$ until the capacity bound, beyond which the first term is already $1$. This reaches the edit cost at $3.6$. For $-1\le\delta\le0$ ordinary peace costs zero above $L$. For $\delta<-1$ ordinary play leads to contest, with adequate entry stock exactly when $\delta\ge-1.9$. At equality apply the payment and terminal tie conventions, with the two mechanisms at $s=0.67$ tied. The edits in the first and last rows induce the same peaceful quantities at different installed objectives. The site always has a feasible fallback, but the student gains at least $5.8-1.5>0$ in every row.

Two deliberate changes of opportunity illustrate the sensitivity of that sequence.

* **A teacher can choose to strengthen its customer.** Start at $s=0.65$. Suppose before offers Blue can publish a compatible interface which, only together with the main recipe, lets Red independently use a few more lines in a dispute. A specified batch of interfaces raises $s$ to $0.68$, with the same $Z$ and peaceful output. The old process can still be sold if the lesson is declined. Publication costs Blue $c_B$ from earlier work, sunk regardless of the subsequent offer. Without publication Blue receives $B$ via the teacher edit. With publication $\delta=3.4$ and Blue receives $B+0.3$ from the ordinary contest, while Red saves $0.2$ against the edit. Hence for $0<c_B<0.3$ Blue publishes, promoting actual conflict despite reduced relative power. The rival ability must arise from the extra interface only in conjunction with the core lesson. If Red can buy still more capability after seeing publication, Blue's expected rent needs recalculation.
* **Red can choose to keep Blue useful.** At $s=0.97$ suppose Red can instead specify an operating arrangement relying on Blue for final commissioning, lowering $s$ to $0.89$ at the same net peaceful production aside from a fee. This changes $\delta$ from $-2.4$ to $-0.8$. Red would pay any fee below $1.5$ for the ordinary peaceful arrangement in place of the Red edit. This is strictly chosen only if keeping the dependence is credible after teaching. A buyer that can costlessly take that power back before conversion has not bought the stated arrangement.

The power bands are for limited control over *future* claims. If the student can pledge its unspent stock against contest as in [the security comparison](292-which-earlier-deliveries-can-be-put-at-risk.md), at $\delta<0$ a bond $[-D-\delta]_+$ and advance $L$ sustain ordinary peace at $t=0$ whenever $w\ge L+[-D-\delta]_+$. In the example that removes the whole second conflict interval and permits ordinary settlement down through $\delta=-2.9$. A conditional payment to Blue on contest can also cover the gap, since $V+[-D-\delta]_+\le b$ there. A putative obstruction from superior strength therefore depends on which commitments the student can actually finance.
