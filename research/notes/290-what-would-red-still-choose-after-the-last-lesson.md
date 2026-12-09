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

Let victorious Red choose $(Z-\widehat C(u),u)$ for $0\le u\le P$, with continuous nonnegative $\widehat C$, $\widehat C(0)=0$, $\widehat C(P)\le Z$ and $\widehat C$ increasing. Blue still finishes all $Z$ of its own color when it wins. Put $r=a-C(t)$ and $y=b+t$. Replace the second line of (3) by
\[
 r-U+(1-s)M(y-Z)_+
 +s\min_{0\le u\le P}\{\widehat C(u)+M(y-u)_+\}\ge0.             \tag{6}
\]
This is again necessary and sufficient with the first line of (3). For every alternative blue output $v$, the largest possible gap $F(y)-F(v)$ is $M(y-v)_+$, attained **simultaneously** for every $v$ by the same cap. Apply this to the two branches and optimize over the winner's allocation. This also covers any compact set of conversion possibilities with the minimum taken over feasible pairs.

If the winner can direct the whole salvageable stock one for one, $P=Z$ and $\widehat C(u)=u$. For $y\le Z$ and $M\ge1$ the minimum is $y$. The target is supportable precisely when its local marginal incentive is adequate and
\[
        r\ge s(Z-y)
 \quad\Longleftrightarrow\quad
        C(t)-t\le(1-s)(a-t)+sD.                                  \tag{7}
\]
In fact the controller can always reproduce $y$ after a Red win, and Blue's own victory gives at least $y$. Even an unbounded increasing bonus for blue deliveries cannot improve on that comparison in this separable family. If the teacher keeps influence through an indispensable finishing skill or proprietary equipment then $P$ may be small. The teacher who also transfers that capability changes the comparison.

In the numerical plant above (7) binds at $t=3$. For any larger $t$ through $4$ the conversion loss strictly exceeds the right side. Ability to use both destinations after taking control closes off even a small further concession that Blue might require. Recovery of the missing technology by Red can thus undo a deal between the original parties. The next test changes the preference language at the same physical site.

## Repair test 2. Value joint completion

Suppose the bonus is for delivering **both** projects. Allow
\[
 u(r,y)=r+G(r,y),\qquad G(0,y)=G(r,0)=0
\]
with $G$ weakly increasing in both arguments and separately Lipschitz with constants $L$ for red and $M$ for blue. These constraints bound the bonus that can be generated by a small surviving project of either color. This is a different class, since a positive separable blue reward survives even at zero red. A bonus for jointly seeing two operations through can be negotiated by exclusively self-interested founders. The resulting successor's ordering expresses actual complementarity.

**One-target test.** For a proposed $(r,y)$ put
\[
 H_*=\min\{Lr,My\},\qquad
 d(v,w)=L(r-v)_+ + M(y-w)_+ .
\]
At any deterministic alternative $(v,w)$, the greatest possible utility advantage of the target is
\[
                   r-v+\min\{H_*,d(v,w)\}.                     \tag{8}
\]
The same rule averaged over realizations holds against **every** lottery on nonnegative pairs. A single admissible bonus attaining all these bounds is
\[
          G_*(v,w)=[H_*-L(r-v)_+-M(y-w)_+]_+ .
\]
Indeed monotonicity and the two slope bounds give $G(r,y)-G(v,w)\le d(v,w)$ by increasing each deficient coordinate to the target and leaving any excess in place. Nonnegativity and the axes give the other bound $H_*$. The displayed function has the required slopes, is zero on the axes and gives exactly the stated differences. This simultaneous attainment allows an adversarial best alternative, including an optimizing winner, to be evaluated against the single specified target. The positive part can make the bonus nonconcave.

In particular the test for the variable-destination plant is
\[
\begin{split}
 & t=h\ \text{or}\ \big(M\ge C'(t)\ \text{and}\ H_*\ge C(t)-C(h)\big),\\
 & r-U+(1-s)H_*+
 s\min_u\{\widehat C(u)+\min[H_*,d(Z-\widehat C(u),u)]\}\ge0 .  \tag{9}
\end{split}
\]
Every smaller acceptable $z$ requires the bonus difference $\min\{H_*,M(t-z)\}$ to cover $C(t)-C(z)$. Taking the endpoints of these tests yields the first line by convexity. All larger transfers are worse under $G_*$, and (8) gives the second line. Strictness against $h$ can require strict slack in the bound on $H_*$. If Blue could decline a delivered gift at no cost to itself while destroying Red's payoff, that would require a new tie rule. Here declining a positive useful delivery loses Blue that many clips.

For one-for-one salvage, $M\ge1$, $y\le Z$ and $r+y\le Z$, the minimum in (9) is $\min\{H_*,y\}$. For $u\le y$, $u+\min\{H_*,M(y-u)\}\ge\min\{H_*,y\}$, while $u>y$ already costs more than $y$. The endpoints $0,y$ realize the two bounds, since $Z-y\ge r$. With $H_*\ge y$ the joint goal adds exactly $(1-s)H_*$ to the best peace margin in (7). The possibility of losing **all** red output matters to this successor.

Take $t=3.1$, hence $r=10.095$, $y=6.1$ and $C(t)-C(2)=3.905$. At $M=4.1$, $L=1$ we have $H_*=10.095$ and
\[
           10.095-15+0.75(6.1)+0.25(10.095)=2.19375>0 .
\]
A separable goal falls short by $0.33$. Even the half-slope $L=1/2$ gives $H_*=5.0475<y$ and a positive margin $0.1425$. A red founder with only a small tolerance for valuing joint completion can have a strict reason to buy that more expressive goal if otherwise it loses the lesson. Large $L$ is costly to specify only if the installation technology makes it so. These are attainable preferences, with adoption still subject to expense, authenticity and durability.

## Limits of the comparison

The bounds are exact for one prescribed target and opportunities with known consequences. A bonus attaining the bound for one target can flatten the incentives for another. If the same changed agent must make suitable decisions at several productivity levels, one must check the existence of a **single** preference acting across them. Likewise, a threshold that depends on the identity of the winner rather than on either final product would constitute a new outcome coordinate. Actual founder incentives to use these repairs depend on what can be achieved by a cheaper sale, a staged transfer or a fixed-utility agent with power to choose the same routing.
