# What would Red still choose after the last lesson?

Blue supplies a step in a production process. Red can learn to do it at home. What would make a promise to spend time on Blue's order worth taking seriously **after** Red has learned? This note solves the last production decision, conditional on a particular transfer of know-how. [The founders' choice](291-who-pays-for-independence.md) prices that continuation against keeping Blue in business.

## A plant with two uses of the same shift

A finished red clip has unit value to the original Red and zero to Blue, and conversely for a blue clip. Both evaluate lotteries by expectation. The site has material for $N$ clips, work budget $W$, work requirement $w>0$ per clip, line rate $K$ and time $H$. Under the inherited division of shifts they can finish $a$ red and $b$ blue clips, $a+b=\min\{N,W/w,KH\}$. Earlier shipments on either side are outside this last decision. The entries may be residual outputs after paying for keeping the lines running.

Red has authority over the flexible slots. It can give Blue a further $t\in[0,T]$ finished clips by forgoing $C(t)$ red ones. Take $C(0)=0$, $C(T)\le a$, and $C$ continuously differentiable and strictly convex with $C'\ge1$. One construction orders flexible slots by the time needed to change over, calibrate and deliver. The marginal slot consumes $1+\kappa t$ red clip equivalents to finish one blue clip, so $C(t)=t+\kappa t^2/2$. The hard limit $T$ can come from the capacity of Blue's finishing line. Redeploying some of Blue's own shifts in the other direction is considered separately. Exclusive goals make the physical conversion loss matter even if the clips have identical manufacture until finishing.

Either party can contest control before irreversible conversion. Red names an executable routing of the batch or contests. Blue observes the routing and can accept, ignore extra output or contest. While capable, Red can still contest. Immediate conversion ends both parties' control of this batch on mutual assent. Ignoring an extra delivery is weakly dominated for Blue, which collects all feasible blue output. At an exact tie use assent and conversion. A threat by Red to reopen a contest after a peaceful offer that Red itself prefers is unavailable as a credible continuation. If Red prefers contest after a particular offer, that offer also ends in contest regardless of Blue's move.

A contest gives Red control with probability $s\in(0,1)$ and Blue otherwise. Residual output $Z>0$ can be finished only in the controller's color, for example because each holds the rights to use its own destination line, and each can withdraw its own line on losing the common site. Here withdrawal follows physical separation of the unsuccessful party with its mobile plant. The result is the material lottery $(Z,0)$ or $(0,Z)$. This restriction matters for a changed Red. If it can voluntarily convert captured capacity to blue, its value of control must be recomputed.

For instance
\[
 Z=\min\{N-d_m,(W-d_w)_+/w,K'(H-\tau)_+\},\qquad D=a+b-Z\ge0.
\]
Here $d_m$ is dispersed material still unrecovered by the deadline, $d_w$ work spent in disruption and recovery, $K'\le K$ surviving throughput, and $\tau$ downtime. These can depend on what was learned. Only the binding losses cut output, and physical work and time have distinct units. Allow $D=0$. Neither settlement nor control requires a taste for hurting the other side.

## The minimum concession and the reason to contest

Write
\[
 U=sZ,\quad V=(1-s)Z,\quad \delta=V-b,\quad h=(\delta)_+ .
\]
For Blue to prefer accepting a peaceful routing requires $t\ge h$. If $h>T$, Blue contests every deliverable offer. Otherwise an unchanged Red prefers the cheapest acceptable routing $h$ to any larger transfer. It chooses conversion exactly when
\[
                     D+\delta\ \ge\ C(h).                         \tag{1}
\]
Indeed $a-U=D+\delta$. If Blue expects more from control than from its old share, the test is $D\ge C(h)-h$. A contest saves the retooling loss on the last $h$ blue deliveries. If Blue already gets more than its control value, the test becomes $D\ge b-V$. A stronger Red can prefer the lottery even when Blue requests nothing. Strict reversal of either corresponding inequality gives contest by Red. These are realized decisions in this terminal subgame. Whether anyone chose to enter it is a separate calculation.

Fix $a,b,Z$, and take $C(t)=t+\kappa t^2/2$. The peaceful band of Red win probabilities, intersected with $(0,1)$, is
\[
  1-\frac{b+\min\{T,\sqrt{2D/\kappa}\}}{Z}
           \ \le s\le\ \frac aZ .                                \tag{2}
\]
At the lower edge Blue can either demand too many slots or require too much wasted work. At the upper edge Red values control too highly. For fixed $s$, reducing recoverable output lowers both private contest values and weakly enlarges the set of peaceful opportunities. Increasing flexible capacity helps only on the lower side of (2). The asymmetry comes from authority over slots.

## A class of genuine accommodations

Red's founder can consider a successor with expected utility over material outcomes
\[
              u_F(r,y)=r+F(y),
\]
where $F(0)=0$ and $F$ is weakly increasing with bounded slope in the sense $0\le F(y')-F(y)\le M(y'-y)$ for $y'\ge y\ge0$. Units fix the red coefficient at one. $M$ bounds how much of the original good can be sacrificed per additional blue clip. It is a restriction on the agreement language or founder's permissible tradeoffs, not a measure of intelligence. Neither concavity nor a particular shape is required. Earlier irrevocable blue shipments $p$ can be absorbed by using $F(y)=F_{\rm total}(p+y)-F_{\rm total}(p)$. To implement a proposed cap on residual output move the total target up by $p$. The constant cancels at the decision. The information and means to install and retain a proposed utility are additional inputs.

A nonconstant $F$ changes how lotteries are ranked. At equal red output Red now prefers some outcomes delivering more blue. With divisible red output there is also a strict reversal by giving up a small positive amount of red output. The founder choosing this change counts only red clips. The successor counts blue even if the lesson is complete and all outside enforcement has gone away.

**Exact attainable routings.** Fix $0\le h\le T$. Put $y=b+t$ and $Q(y)=y-(1-s)\min\{y,Z\}$. Some allowed successor supports peaceful delivery of $t\in[h,T]$ exactly when
\[
 \begin{split}
 t=h\quad&\text{or}\quad M\ge C'(t),\\
             a-C(t)-U+M Q(y)&\ge0.                               \tag{3}
 \end{split}
\]
The second line is automatic for $t>h$ passing the first. The same answer holds if only concave $F$ are allowed. In particular a finite priority for Blue's project, ending at an agreed target, suffices for the entire attainable set.

**Proof.** Any smaller acceptable $z<t$ is available at the proposal stage. If Red would contest after offering $z$, its value from that routing cannot exceed an implemented $t$ either. Hence
\[
 C(t)-C(z)\le F(b+t)-F(b+z)\le M(t-z).
\]
Taking $z$ up to $t$ gives the first line whenever $t>h$, including the endpoint $T$. The contest yields $U+(1-s)F(Z)$ in expectation. If $y\le Z$, monotonicity bounds $F(y)-(1-s)F(Z)$ by $sF(y)\le sMy$. If $y>Z$, split the difference at $Z$ to bound it by $M(y-Z)+sMZ$. This proves the second line. Substitution of $F(V)$ for the lottery term would change the result.

For the converse use
\[
                    F_t(z)=M\min\{z,b+t\}.
\]
It attains the contest bound. Larger routings lose red clips without further reward. Against a smaller acceptable routing, strict convexity gives $C(t)-C(z)<C'(t)(t-z)$, so the target beats it strictly. At $h$ there is no smaller acceptable routing. At every discretionary $t>h$ we also have $M\ge1$ and $Mt>C(t)$. Thus $a-C(t)+M(b+t)>a+Mb\ge Z$ and $a-C(t)+M(b+t)\ge M\min\{Z,b+t\}$. Each realization of control is worth at most the peaceful payoff to the capped successor, strictly less when Red wins. This proves the last assertion as $s>0$. $\square$

At $h$ the minimum sufficient slope is
\[
            M_h=\frac{[U-a+C(h)]_+}{Q(b+h)}.                     \tag{4}
\]
The denominator is positive since $b+h\ge V>0$. $M_h\le C'(h)$ by the same two-realization comparison, with weak inequalities at $h=0$. Thus if $M<M_h$, even moving further along the efficient frontier cannot restore peace in this family. Otherwise feasible amounts form an interval from $h$ through the largest $t>h$ with $C'(t)\le M$, or just $\{h\}$ if no such point exists. When $T=0$ only the test at $h=0$ is needed.

The result identifies what it takes to **choose** restoration once the teacher's leverage is gone. A real project can run out of uses for more inputs, for instance Blue needs a given number of parts for an order. When Blue values all additional clips, as here, a cap is instead a deliberate feature of the deal. Red's founder can economize on future concessions and narrow the appeal of Blue's windfall in a contest by paying to specify that target. Whether Blue accepts it and Red can make it credible must be priced.

## What an uncapped weight costs

Suppose the only edit is $F(y)=\beta y$, $0\le\beta\le M$. Its best peaceful routing $t_\beta$ maximizes $\beta t-C(t)$ on $[h,T]$. It uses $h$ up to $C'(h)$, then solves $C'(t_\beta)=\beta$ until $C'(T)$, and thereafter uses $T$. At the optimum the difference from contest is
\[
      J(\beta)=D+\delta-C(t_\beta)+\beta(t_\beta-\delta).
\]
It is weakly increasing as the maximum of lines of nonnegative slope. If $\delta\le0$, then $h=0$. When (1) fails, targeting $t=0$ with $\beta\ge1-D/(-\delta)$ up to $C'(0)$ already keeps the peace. The motive is to preserve Blue's ordinary output.

For $\delta=h>0$, a linear successor values Blue's lottery at exactly the delivery $b+h=V$. Its incentive to contest **at $h$** is identical to the unchanged Red's for every weight. Suppose (1) fails and costs are quadratic as in (2). At an interior peaceful optimum
\[
          J(C'(t))=D+\tfrac{\kappa}{2}(t-h)^2-\tfrac{\kappa}{2}h^2 .
\]
If $T=h$, linear preferences never induce peace here. Otherwise put $t_0=h+\sqrt{h^2-2D/\kappa}$. The smallest possible linear delivery and the minimum required weight are
\[
 (t_{\min},\beta_{\min})=
 \begin{cases}
 (t_0,C'(t_0)),&t_0\le T,\\
 (T,[C(T)-D-h]/(T-h)),&t_0>T .
 \end{cases}                                                     \tag{5}
\]
In the second case $J(C'(T))<0$ and increasing the weight further at fixed capacity closes the gap. Feasibility requires $M\ge\beta_{\min}$. Any requested amount strictly above $t_{\min}$ through $T$ needs weight at least its marginal cost. All these comparisons are among best continuations, with peace selected on ties. The distinction between a capped and a linear goal disappears for a discretionary target that already lies above the linear peace threshold.

For example take
\[
 a=18,\quad b=3,\quad Z=20,\quad s=3/4,\quad T=4,\quad\kappa=1.
\]
Unchanged Red can keep $15$ in expectation through contest, versus $14$ at $h=2$. At $t=3$, a capped goal of slope $4$ gives $10.5+4\cdot6=34.5$ for peace, compared with $15+4\cdot6/4=21$ for contest. The linear goal of slope $4$ gives the same peaceful value, but contest is worth $35$. The smallest linear peace transfer is $2+\sqrt2$ and leaves Red $18-C(2+\sqrt2)=13-3\sqrt2\approx8.757$. The founders may therefore have a reason to negotiate **which part** of Blue's objective to adopt.

These examples locate a specific obstacle to agreement and two repairs. If Blue's entry condition requires at least $2+\sqrt2$ units anyway, the linear edit can implement that larger bargain at the corresponding slope. If it requires less, a target can protect the teacher without buying an expensive extra concession. Both comparisons depend on the material opportunities following control. Allowing choice of destination after a win is a separate test of that dependence.

## Repair test 1. What if the winner can finish both colors?

Let victorious Red choose $(Z-\widehat C(u),u)$ for $0\le u\le P$, with continuous increasing $\widehat C$, $\widehat C(0)=0$, $\widehat C(P)\le Z$. Blue still finishes all $Z$ of its own color when it wins. Put $r=a-C(t)$ and $y=b+t$. If Red makes $u$ blue clips after winning, Blue can now expect $V+su$ by contesting. A proposed settlement must pass **both** founders' continuation choices. In particular $h$ alone can understate the new minimum order. When the winning Red mixes, substitute the conditional mean for $u$ in Blue's comparison.

First bound Red's own margin. Among weakly increasing bonuses of slope at most $M$ the largest possible margin of a given target over an optimally used control lottery is
\[
 r-U+(1-s)M(y-Z)_+
 +s\min_{0\le u\le P}\{\widehat C(u)+M(y-u)_+\}.                 \tag{6}
\]
For every alternative blue output $v$, the largest possible gap $F(y)-F(v)$ is $M(y-v)_+$, attained simultaneously for every $v$ by the same cap. Apply this to the two branches and optimize over the winner's allocation. The maximizing cap may also make the teacher want to contest.

**One-for-one salvage.** For $P=Z$, $\widehat C(u)=u$, $V\le y\le Z$ and $M\ge1$, the minimum in (6) is $y$. The exact test for a target $t\in[h,T]$, allowing selection among equally good allocations by a winner, is
\[
        r\ge s(Z-y)
 \quad\Longleftrightarrow\quad
        C(t)-t\le(1-s)(a-t)+sD.                                  \tag{7}
\]
Necessity follows even without a slope limit. Red can reproduce $y$ after a win and Blue's own victory gives at least $y$. For sufficiency choose $F(v)=\min\{v,y\}$. Any $u\in[0,y]$ maximizes Red's win value. Choose
\[
                         u_0=(y-V)/s\in[0,y].
\]
Then Blue's minimum acceptable output is exactly $y$. Red prefers the smallest accepted order because $C'\ge1$ and (7) makes it at least as good as contest. The teacher's increased outside value is itself part of what enforces the promised payment. There is no need to outbid the marginal cost of conversion on orders the teacher would reject.

When (7) is strict and $M>1$, take slope $1+\epsilon$ to $u_0$, then $1-\epsilon$ to $y$, then zero. This makes $u_0$ uniquely optimal and reduces Red's peace margin by just $s\epsilon(y-u_0)$. Choose small positive $\epsilon\le M-1$ below one. For $M<1$ the unique winning choice is zero, so the only possible settlement is $h$ and the cap realizes (6) there. These claims use the increasing slope-bounded class, with concave witnesses.

In the numerical plant above (7) binds at $t=3$. For any larger $t$ through $4$ the conversion loss strictly exceeds the right side. Giving Red access to both destinations after a win closes off even a small further concession the teacher might need. The next test changes what the bonus rewards.

## Repair test 2. Value joint completion

Suppose the bonus is for delivering **both** projects. Allow
\[
 u(r,y)=r+G(r,y),\qquad G(0,y)=G(r,0)=0
\]
with $G$ weakly increasing in both arguments and separately Lipschitz with constants $L$ for red and $M$ for blue. These constraints bound the bonus that can be generated by a small surviving project of either color. This class expresses actual complementarity even though the original founders were exclusively self-interested.

For a proposed $(r,y)$ write $H_*=\min\{Lr,My\}$, and for any points $A,B$ write
\[
         d(A,B)=L(A_R-B_R)_++M(A_B-B_B)_+ .
\]
The greatest possible advantage of $A=(r,y)$ over a deterministic alternative $(v,w)$ is
\[
                   r-v+\min\{H_*,d(A,(v,w))\}.                 \tag{8}
\]
Indeed monotonicity and the slope bounds give the second cap, nonnegativity and the axes the first. The function $[H_*-d(A,(v,w))]_+$ reaches all the bounds together. As with (6) this maximizes Red's margin, leaving the teacher's response to check.

**An exact test with an optimizing winner.** The following also works for general salvage costs. Mark the agreed point $A$ and one or two possible winning allocations $P_i=(Z-\widehat C(u_i),u_i)$. Specify desired bonus values $H_j$ at all marked points $A_j$. Require
\[
 \begin{gathered}
 0\le H_j\le\min\{L A_{jR},M A_{jB}\},\qquad
 H_j-H_i\le d(A_j,A_i),\\
              G_0(B)=\max\big\{0,\max_j[H_j-d(A_j,B)]\big\}.     \tag{9}
 \end{gathered}
\]
Check these inequalities and choices.

1. Each marked winning allocation must maximize $Z-\widehat C(u)+G_0(Z-\widehat C(u),u)$ over all $u$. Call the maximum $W$.
2. Require $y\ge V+s\min_i u_i$, and $r+H_A\ge sW$. Blue's win gives Red zero in this joint-project class.
3. Require $r+H_A$ at least the value under $G_0$ of every feasible routing $z$ with $b+z\ge V+s\max_i u_i$.

These tests for some marks are necessary and sufficient when the winner can select among optimal actions after each history. For a common deterministic winning response use a single $P_i$. For an independent lottery over winning responses use two points and the **same** selected mean in tests 2 and 3. The extension in (9) is admissible, agrees at the marks and is pointwise least among bonuses agreeing there. For necessity start with a successful preference and mark the two extreme optimal blue quantities after a win. Replacing it by the extension preserves the marked values and lowers any alternative, so both winning choices stay optimal. Blue could never demand less from contest than the first floor, nor could it be induced to reject any order meeting the second. For sufficiency use the smaller winning quantity following a dispute over the target and the larger following a dispute over any other proposal. These are genuine optimal replies. With a common response use that response throughout. This proves the test. For a separable bonus without a concavity restriction the same method uses $d(A,B)=M(A_B-B_B)_+$, upper limits $M A_{jB}$ and contest term $sW+(1-s)F_0(Z)$.

**A sharp two-color repair.** Return to one-for-one salvage, $M\ge1$, $y\le Z$, $r+y\le Z$ and $H_*\ge u_0$. The largest possible Red margin compatible with Blue accepting and all other routing incentives is
\[
          r-U+H-s(H-y)_+,\qquad
          H=\min\{H_*,\,y+(M-1)u_0\}.                           \tag{10}
\]
A nonnegative margin implements the target. To see the upper bound write $h_A$ for the actual target bonus. By producing zero or $y$ on a win, Red gets at least $Z+(h_A-y)_+$, using $Z-y\ge r$. Acceptance requires some maximizing $u\le u_0$. Such a winner gets at most $Z+(M-1)u_0$. Hence $h_A\le H$ and the margin is at most (10), increasing with the target bonus.

Mark the target with $H$ and the win $P=(Z-u_0,u_0)$ with $J=u_0+(H-y)_+$. Then $J\le H\le Lr$, $J\le M u_0$ and $H-J\le M(y-u_0)$, so (9) is feasible. Along the salvage line its two terms are bounded by $u+(H-y)_+$ because $M\ge1$. Thus $P$ attains the win maximum. Blue requires $y$ under this single reply, and every more expensive offer has bonus at most $H$. This proves attainment. The availability of several equally good winning choices matters for exact equality in some cases.

Take $t=3.1$, $r=10.095$, $y=6.1$, $u_0=22/15$. At $M=4.1$, $L=1$ we have $H=10.095$, so the two-point rule yields
\[
           10.095-15+0.75(6.1)+0.25(10.095)=2.19375>0 .
\]
The one-point rule at this slope would induce a winner to make $6.1$ blue clips. Blue would expect $9.575$ from contest and reject the bargain. A separable bonus falls short on Red's own comparison by $0.33$.

Even the half-slope $L=1/2$ gives $H=5.0475$ and margin $0.1425$. In this case **one** marked target suffices with a unique winning choice of zero. Indeed $H<y$ and $M>1$, so the one-point bonus on salvage is strictly below $u$ for every $u>0$. Blue then strictly accepts the planned delivery. Cheaper routings from $h=2$ to $t$ save at most $C(t)-C(2)=3.905<H$ and strictly less than $M$ per unit withdrawn. The one-point bonus falls by the smaller of $H$ and $M$ times the quantity withdrawn, so Red strictly prefers the target. This version survives removing every tie in the actual contest and production decisions. The original advantage of valuing joint completion depends on both owners' responses after control changes hands.

## Limits of the comparison

The bounds are exact for one prescribed target and opportunities with known consequences. A bonus attaining the bound for one target can flatten the incentives for another. If the same changed agent must make suitable decisions at several productivity levels, one must check the existence of a **single** preference acting across them. Likewise, a threshold that depends on the identity of the winner rather than on either final product would constitute a new outcome coordinate. Actual founder incentives to use these repairs depend on what can be achieved by a cheaper sale, a staged transfer or a fixed-utility agent with power to choose the same routing.
