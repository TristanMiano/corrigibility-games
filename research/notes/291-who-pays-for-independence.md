# Who pays for independence?

A teacher can want to change its **own** preferences, even if the student refuses to change. The direction turns on which side of the future control value the teacher needs to be paid. This note solves the founders' package choice under a specified transfer technology, and identifies the cheapest side to change before looking at security or installment alternatives.

## The game the founders play

Start with [the last production decision](290-what-would-red-still-choose-after-the-last-lesson.md), initially with a single possible destination after a contest win. Both original founders care only about their own color. Blue may teach an irreversible process $x$ from a set $X$. Its post-release plant has data $(a,b,C,T,s,Z)$ depending on $x$. The pre-release fallback delivers $A,B$ to the two founders. This can be continuing to pay for Blue's service, making do separately, or the expected outcome of an earlier contest, depending on the specified application. A concrete service implementation follows below.

1. Red can take the fallback or propose a complete package, including $x$, both successor preferences and a signed advance $p\in[-w_B,w_R]$. Positive $p$ converts Red's currently available generic stock to Blue's color at unit cost. Negative $p$ goes the other way. The balances are real inventories in an earlier shipment window. Unspent units go to their owners' projects then, so the last shift has no remaining one-for-one liquid transfer. Report payoffs net of the constant owned balances in every alternative.
2. Blue can accept or insist on the fallback. Either can contest the old site while release is still pending. For the peaceful fallback take old contest values no larger than $A,B$ respectively, for instance because the lesson has yet to enable recovery or let Red operate Blue's process. If the fallback is a credible old contest, use those values. A credible exit yielding more to either party must enter the fallback. There is common information about the deterministic plant and the exact lotteries involved.
3. In the benchmark, release exchanges the authenticated process, the advance and the specified installations at one gate. Each party can abort before it releases. This is a substantive implementation assumption. An example would require an independently testable machine image, a commissioning service able to exchange it for installed controller images and material rights, and reliable binding of the images to the physical lines. A short commissioning window need not give the service custody of the plant next season. Costs $k_R^m(x),k_B^m(x)$ for package type $m$ account for preparation, communication, instruction time, verification, installation and any protection purchased. They come from earlier production, are paid on execution and enter each founder's own clip accounting. Reserves for these operations and the advance limits must be physically available. A gate that can equally cheaply assign long-lived control is a competing option.
4. Play the post-lesson game. Every active chooser, including a changed one, can contest. The specified preference governs the real decision. It may be given by $r+F(y)$ for Red, $y+G(r)$ for Blue, with zero intercept and weakly increasing concave bonuses, of respective slope limits $M_R,M_B$. Sunk shipments shift the origin of a target as in the preceding note. Both changed preferences are allowed, including all bounded concave shapes, and one can also keep either original objective. Start with no additional first-mover commitment opportunity between commissioning and Red's proposal. At the choice itself, a costless reversion that merely selects another available action can do no better than the current chooser's optimum. A prior chance to **change the response of the other party** requires its own analysis.

Use a pure, observable executable proposal and select agreement on indifference. Red still has to prefer proposing to its best alternative. When comparing modes first take the same gate costs for the base exchange, plus nonnegative separate charges for each installed change, independent of the particular allowed shape. Removing one edit weakly reduces both parties' costs. Shape-dependent charges or a discount for a double installation call for their own comparison. This benchmark selects no distribution over ties.

For peaceful $t$ the founder returns are
\[
      a-C(t)-p-k_R^m,\qquad b+t+p-k_B^m .                        \tag{1}
\]
For a contest they are $U-p-k_R^m,V+p-k_B^m$. The probability of combat after launch is respectively zero or one here. Physical control of the site is stochastic. Later decision utilities differ from (1) whenever goals are changed.

## Which founder needs to change?

Write $r=a-C(t)$, $y=b+t$, $U=sZ$, $V=(1-s)Z$ and $h=(V-b)_+$. The following classification covers the peaceful founder frontier under these concave bonuses and the changing-cost assumption. It concerns pure terminal outcomes, with no extra arbitrator selecting random routings.

**If $t<h$ and $r\ge U$, Blue can lower its own reservation demand.** Blue must have an incentive to accept $y<V$. A change of Red alone cannot supply it. The smallest permitted Blue slope bound for success is
\[
           m_B(t)=\frac{V-b-t}{r-s\min\{r,Z\}}.                 \tag{2}
\]
The denominator is positive since $r\ge U>0$ and $s<1$. Necessity follows by bounding $G(r)-sG(Z)$ as in the single-target proof. For sufficiency use $G(v)=m_B(t)\min\{v,r\}$. At $t$ Blue is willing to accept. At any $z<t$ the bonus is saturated and Blue strictly contests because it gets fewer of its own clips. Unchanged Red offers $t$ since it keeps at least $U$ and any larger accepted delivery is more expensive. At $t=0$ a slightly larger coefficient makes Blue's assent strict as well. At positive interior $t$ the continuous minimum that Red offers generally puts Blue at indifference. With a finite output grid one may raise the weight slightly without admitting a cheaper grid offer.

**If $t\ge h$, Red can support it alone whenever the test in (3) of [the preceding note](290-what-would-red-still-choose-after-the-last-lesson.md) holds.** An unchanged pair already suffices at $t=h$ and $r\ge U$. For $t>h$, Red must change in this menu. To see necessity even if Blue changes too, distinguish two cases.

* When $r\ge U$, Blue accepts any $z\in[h,t]$. Its blue payoff is at least $V$ and
  $G(a-C(z))\ge G(sZ)\ge sG(Z)$ by monotonicity and concavity. So a Red choosing $t$ must beat the cheaper offers approaching $t$ from below. This forces $M_R\ge C'(t)$.
* When $r<U$, unchanged Red contests. It is tempting to conclude that changing Blue can now save some of the slope cost for Red. If $t$ is the smallest offer Blue accepts, that particular derivative argument is unavailable. For an unrestricted slope budget Red alone can always induce $t>h$ by the cap of slope $C'(t)$. With a tight budget this case needs the separate two-party threshold below.

At $h$ Red has to prefer the proposed settlement to its own contest regardless of Blue's tastes. The minimum Red slope in (4) of the preceding note is necessary and sufficient there. For any target $t<h$ with $r<U$ the two founders would strictly prefer the ordinary contest at the same advance. The unchanged continuation indeed produces it, since either $h>T$ or $a-C(h)<U$. A target with $r=U$ below $h$ also gives Blue less than that contest, though Red can tie. Thus no strictly better joint package for the proposer is lost by dropping the strictly dominated cases. Unchanged contest is itself an available outcome only where it occurs in the unmodified game.

The cases already give a simple sufficient richness condition. With slope budgets large enough for the one-party formulas at a target, a second edit can be dispensed with at weakly lower costs. This is a statement about attainable **original** returns. It allows genuine bilateral edits at indifference, and small slope budgets can reverse the economy of changing just one side.

## A narrow reason for both to change

Let $t>h$, $K=U-r>0$, $d=t-\delta>0$ and $Q(y)=y-(1-s)\min\{y,Z\}$. If $M_R<C'(t)$, two edits support $t$ exactly when
\[
       M_R Q(y)\ge K,\qquad M_B K\ge d,\qquad K\ge d C'(t).      \tag{3}
\]
These conditions concern peace where Red gets less and Blue gets more of its own product than each would expect in a contest. Raising the stakes of a Red victory for **Blue** can make Blue more demanding. That demand can then make the planned delivery credible on a smaller Red change.

**Proof of necessity.** Red's contest comparison requires the first inequality. All sufficiently close smaller offers would strictly benefit this changed Red relative to $t$, by the slope bound. Blue's peace margin at $z$ is
\[
 g(z)=z-\delta+G(a-C(z))-sG(Z).
\]
Since Blue must reject the smaller offers yet assent at $t$, continuity gives $g(t)=0$. Thus $sG(Z)-G(r)=d$. Put $\lambda=[G(Z)-G(r)]/(Z-r)$, defined since $r<U<Z$. Concavity from the origin gives $G(r)\ge\lambda r$, so
\[
    d=s\lambda(Z-r)-(1-s)G(r)\le\lambda(U-r)\le M_B K .
\]
For $z$ slightly below $t$, concavity also gives
$G(a-C(z))-G(r)\ge\lambda[C(t)-C(z)]$. Rejection requires this gain to be smaller than $t-z$. Taking the limit gives $\lambda C'(t)\le1$ and hence the third inequality.

**Construction.** Blue takes the linear bonus $G(v)=(d/K)v$. Its peace margin is zero at $t$, with derivative $1-(d/K)C'(t)\ge0$ there and strictly positive for smaller $z$. So Blue strictly contests each cheaper offer. Red takes the target cap $F(v)=M_R\min\{v,y\}$. The cap makes larger transfers unattractive and the first inequality gives weak peace over contest. This proves (3). Neither edit by itself elicits the prescribed behavior at these budgets. $\square$

For quadratic cost and $\delta=h>0$ the last condition reduces to
$(t-h)^2\le h^2-2D/\kappa$. The interval is exactly where a Red using only the marginal linear weight is weakly tempted by contest. If $\delta\le0$, then $C(t)-(t-\delta)C'(t)<\delta\le D+\delta$ for $t>0$, so the double repair is unavailable. This explains its dependence on conflict over the post-transfer distribution.

In the plant $a=18,b=3,Z=20,s=3/4,T=4,\kappa=1$, take $t=3.1$. Then $K=4.905$, $d=1.1$, $Q(y)=4.575$. Slope bounds $M_R=1.2$, $M_B=0.25$ suffice, even though Red on its own would need $4.1$. The required Blue weight is $1.1/4.905$. Blue values Red's high expected output from control enough to insist on a larger order than it originally would. Red values steady delivery to Blue enough to settle once the lower offers are excluded. These are changes in rankings of outcomes. Each subsequent choice is optimal under its installed ranking.

## From deliverable terms to selected terms

For each $x$, construct the following menu of peaceful amounts, intersected throughout with $[0,T]$.

| Minimal mode | Quantities requiring comparison |
| --- | --- |
| Unchanged | $h$ if $a-C(h)\ge U$ and $h\le T$ |
| Teacher changes | $t<h$ with $a-C(t)\ge U$ and $m_B(t)\le M_B$ |
| Student changes | $t\ge h$ passing the two inequalities for Red in the preceding note |
| Both change | $t>h$ with $K>0$, $M_R<C'(t)$ and (3) |

On a boundary where an edit is dispensable, retain the cheaper package and record any tie. When the unchanged game leads to combat add its lottery. A costly edited path to the **same** lottery cannot improve the menu if that lottery is already available. When ordinary play is peaceful, $a-C(h)\ge U$ and $b+h\ge V$, so its continuation weakly dominates an induced contest at identical advances and weakly lower costs. A current founder's unsuccessful unilateral offer or abstention from proposing also remains available. These arguments identify the maximal proposer return even if some weakly dominated ties have been suppressed. To count adoption at indifference one must restore any costless copies, including genuine edits that preserve the same routing.

Let $L_m=B+k_B^m-b$ be Blue's compensation requirement before the advance. The cheapest acceptable price at $t$ is
\[
       p_m(t)=\max\{-w_B,L_m-t\},\qquad t\ge L_m-w_R .           \tag{4}
\]
Thus for each mode take the **smallest** eligible $t$ passing this last bound, paying $p_m(t)$. This is optimal since $C(t)+p_m(t)$ strictly increases with $t$ by convexity and $C'\ge1$. The contest price is
\[
     p_c=\max\{-w_B,B+k_B^0-V\},\qquad p_c\le w_R .              \tag{5}
\]
Here $0$ denotes the ordinary exchange costs. Compare Red's resulting net returns to one another and to $A$. A strictly largest available return selects the mode, up to packages delivering identical returns. At the boundary of an open mode interval the limit is covered by a weakly cheaper row. For example $t\downarrow h$ in the teacher row has $r(h)\ge U$ and an ordinary substitute. In the two-edit row the limit $d\downarrow0$ admits the Red-only test, and at $M_R=C'(t)$ the Red cap suffices. For a finite lesson menu the maximum is attained. With continuous $x$ take a maximum where the physical and cost data permit attainment or report a supremum.

The optimization uses the cost of **obtaining** a bargain and the incentives to offer and accept it. It yields a subgame-perfect outcome under the stated observability, move order and tie convention. It assigns no likelihood to these technologies or bargaining rights. Ordinary service can beat even a physically feasible installation if there is too little new work to cover the cost.

### One source of the fallback

Divide the old contract into independent jobs. For each untreated job Blue has a machine that can perform a step Red could instead do slowly. Red saves $\ell$ per unit if it hires Blue before paying a fee, and Blue can name a fee up to the saving. Take the fee to be net of Blue's processing cost and measure the saving net of that same cost. If the fallback is a posted offer from Blue and Red accepts at equality, Blue asks $\ell$. Red gets its self-supply value $A$ and Blue its other output plus $\ell$, denoted $B$. If Red learns a fraction $x$, a one-shift implementation can first settle the remaining service rights, then release the new recipes and allocate the remaining shift. On the affected jobs the in-house technology saves the former fee plus an additional $d_0$ of transport or waiting. Effective planned outputs are then
\[
             a=A+(\ell+d_0)x,\qquad b=B-\ell x .
\]
This uses the same unit for the saved fee and the lost order. A second source is an inherited schedule of claims on a machine whose unused hauling time is recoverable. A new competitive bid or a renewed service contract **after** the parties have changed their goals is an additional bargaining opportunity. The formula assumes the old jobs have been settled before that decision. At $x=1$ the demand for Blue's service ends. Blue can still influence control of the site and has to agree to disclose the process.

## An adoption path with two reversals

Use the numerical plant above and one indivisible complete lesson. Let
\[
 A=9,\quad B=6,\quad w_B=0,\quad w_R=w,\quad
 k_R^m=0.1+0.4\,n_m,\quad k_B^m=0.1,\quad
 M_R=4.1,\quad M_B=0.5,
\]
where $n_m$ is the number of installations. The student can finance the commissioning costs from existing service output separate from advance stock. These are opportunity costs of work and earlier shipments. One implementation of the post-lesson output shift uses $\ell=3,d_0=6$. Pre-lesson contest with $Z_{\rm old}=12,s_{\rm old}=0.6$ pays $7.2,4.8$, so both can insist on service. The lesson raises $Z$ to $20$ as well as increasing joint production from $15$ to $21$. It gives Red the ability to finish more through either route.

Here $h=2$, $U=15$, $V=5$, $L_m=3.1$. If Red keeps its original goal after learning, a settlement at $2$ leaves $14<15$. The baseline continuation is combat. Define $z=(3.1-w)_+$ and $w_* = 3.1-\sqrt{1.2}$.

| Available advance | Selected launch and continuation | Red's return |
| --- | --- | ---: |
| $0\le w<1.1$ | Red takes a capped goal and delivers $z>2$ | $14.4-z^2/2$ |
| $1.1\le w<w_*$ | Both retain their goals, Red pays $1.1$, then they contest | $13.8$ |
| $w>w_*$ | Blue takes a capped goal, Red delivers $z<2$ | $14.4-z^2/2$ |

At $w_*$ the two latter choices tie. In every row Blue's original payoff is $6$ under (4) or (5). Red's weakest winning return is $9.595>9$. At $w\ge3.1$ it suffices to pay $3.1$, and Blue's changed goal can make even a zero last delivery strictly acceptable.

**Check.** When $w<1.1$ the contest cannot cover Blue's old service earnings. Any acceptable package requires $t\ge z>h$. The capped goal implements $z$ at slope $1+z\le4.1$ and (4) minimizes the cost. At $w\ge1.1$ contest meets Blue's entry requirement. The cheapest possible one-edit peace yields at most $14.4-z^2/2$, and any two-edit peace costs more. This bound beats $13.8$ exactly when $z<\sqrt{1.2}$. In that range Red keeps $18-C(z)>15$, $z<h$ and
\[
             m_B(z)=\frac{2-z}{(18-C(z))/4}\le\frac12 .
\]
For instance $18-C(z)\ge8-4z$ on the required interval. Thus Blue alone can implement the bound. A peace at $h$ would give less to Red than contest at the same entry price. This exhausts the menu.

More advance stock lets Red **buy entry into a contest** before it can cheaply compensate Blue for making peace on terms favorable to Red. Even more makes it worth paying to lower Blue's own late demand instead. Blue's original willingness to release the process and Blue's later willingness to concede the site are different incentives. More liquidity is a parameter change here. If Red must create it at cost, it compares these optimized returns net of that cost.

## Strict consent in a finite delivery market

Return to $w=0$, set $M_R=1.2,M_B=0.25$, reduce Blue's commissioning cost to $0.05$ and restrict physical deliveries to tenths. The minimal acceptable shipment is $3.1$. With both edits, use Red cap slope $1.2$ ending at $6.1$ and Blue linear weight $0.223$. Blue's margin is $-0.0035$ at $3$ and $0.006185$ at $3.1$, strictly increasing up to $3.1$. Red's contest margin at the target is $0.585$ and larger offers are worse. A Red-only edit cannot prefer $3.1$ to $3$ because the extra cost $0.405$ exceeds $0.12$. The same bound excludes all higher grid points by increasing marginal cost. A Blue-only edit cannot get Red to take less than its contest value. Ordinary contest leaves Blue below entry value. Thus the best feasible row has two genuine edits, the founders receive $10.095-0.9=9.195$ and $6.1-0.05=6.05$, and each strictly prefers execution to fallback. A costlier proposal also delivering $3.1$ cannot improve either original payoff.

A discrete shipment is natural with indivisible batches. The precise slope and cost gaps here are deliberately chosen to expose the two-sided mechanism. The strict finite inequalities persist on an open neighborhood at this grid, though some margins are small. Other terms supporting the same minimal shipment may leave Blue's late choice tied. The strict construction establishes an available equilibrium with strict bilateral launch incentives and strict terminal actions. It does not select a unique pair of installed programs.
