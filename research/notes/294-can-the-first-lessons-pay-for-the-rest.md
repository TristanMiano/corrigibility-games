# Can the first lessons pay for the rest?

Breaking up instruction can finance a transfer of knowledge between unchanged agents. A further option is to finish the teaching first and let a genuinely changed student use the new productivity to pay later. This note compares both schedules, including every feasible intermediate offer and voluntary stopping after a disclosure. It identifies a case where **all** later production goes to its original owner and the negotiated preference still does real work.

## A calendar of negotiations

The two founders begin with only their own product in their utility. Let $x\in[0,1]$ be cumulative knowledge already released, with no way to take it back. At $x$ the two could end the negotiations and produce
\[
          A(x)=a(x)+Y(x),\quad B(x)=B-L(x),\quad
          S(x)=A(x)-A(0)-L(x).
\]
Here $L(x)$ measures displaced earnings of the teacher Blue, and $Y(x)$ measures a separate pool of early productive work earned by the student Red. $L(0)=Y(0)=0$, both functions are nondecreasing and $B>L(1)$. Take $L$ strictly increasing for ease of inversion. $a$ is the output of the late red line. The function $S$ prices the gross gain from teaching after fully replacing dislodged orders, before negotiation and retooling. Intermediate knowledge may be much less valuable than a working complete process.

* There are at most $N$ dates to clear orders, at cost $c>0$ in Red's work per used date. The student has $w\ge0$ units of advance stock. Immediately before a date, if past dates have transferred total price $P$ to Blue, Red has at most $w+Y(x)-P$ to spend. A newly released recipe can free up inventory **by the next date**. That precisely dated income is a delay from the technology, such as having to run a trial batch through the plant. If the plant closes negotiations now, the same output is credited to Red's project but is too late for another generic transfer today. Count $Y$ once. An unspent reserve can be carried forward, with no additional credit available.
* At a date Red offers an increment to $y\ge x$ and an immediately funded payment $p\ge0$, optionally commissioning a new goal for itself at cost $e>0$ in the same exchange. Blue can release, refuse and close at the current $x$, or contest. The narrow gate exchanges only the current terms. An empty increment permits a pure payment or waiting date. After acceptance Red can close, contest or use another date. No one has promised what the next proposal will be. The ability to pay $c,e$ comes from separate earlier work. The outside option before an offer includes closing immediately and saving its cost.
* At closure Red controls a final costly conversion $t\in[0,T]$, at red cost $C(t)$ with $T\ge L(1)$, $C(T)\le a(x)$ and $C$ as in [the last shift](290-what-would-red-still-choose-after-the-last-lesson.md). Final material returns, net of Red's initial generic endowment, are
  \[
       A(y)-P_{\rm final}-C(t)-nc-me,\qquad B-L(y)+P_{\rm final}+t .
  \]
  Here $n$ is the number of dates and $m$ the number of commissioned changes. Red cannot simply rename a final red shipment as a generic payment. A batch still on the line can be redirected at the real cost $C$. Take $F(t)=C(t)-t$.
* At any still open site either party can contest. For this section take the residual win lottery on the late lines to have means $U(x)=a(x)-d_R(x)>0$, $V(x)=B(x)-d_B(x)>0$, with $d_R,d_B>0$. Equivalently $Z=U+V$, $s=U/Z$, and either $Z$ red or $Z$ blue clips survive. The total loss $d_R+d_B$ can come from the work and recovery bottleneck of the first plant. Early inventory, advances already transferred and costs incurred are settled separately. This is a region where both original agents prefer stopping peacefully to contest. $s$ can rise with every lesson. The range in which either prefers contest instead has to be treated using its actual continuation value, as in [the teaching envelope](293-how-much-of-the-process-do-they-choose-to-transfer.md).

All relevant states and installed preferences are public here. Offers are pure, divisible and accepted at equality. There is no independent commitment over a later date in the ordinary benchmark. A guarantee over later income is priced separately below. This calendar is intended for short, verifiable production cycles. A calendar where tacit know-how must be acquired through repeated face-to-face practice may impose an additional upper bound on each increment.

## What a patient teacher will actually release

First keep both original utilities. At every reached state Blue gets exactly the value of stopping with its existing orders and prior payments. This is an equilibrium implication of Red's proposal rights and the opportunity to stop at each date. At the last date Red would never voluntarily pay after the last productive transfer. At that offer it must pay at least $L(y)-L(x)$ for the additional teaching, and gains by cutting any excess. Inductively, whatever prior prices were paid, the next state gives Blue $B-L(y)+P+p$ including all subsequent transactions. Thus it accepts the new sale only for $p\ge L(y)-L(x)$. Paying more costs Red and shrinks the set of later prices it can afford. It cannot buy a better continuation than keeping the extra stock. Stopping or rejecting also leaves Blue its current value. This proves the induction, including a student that chooses the final extent rather than promising to go all the way.

For a finite partition $\mathcal P: 0=x_0<x_1<\dots<x_n=y$, the least starting stock that finances all releases is consequently
\[
       W(\mathcal P)=
       \max_{1\le j\le n}[L(x_j)-Y(x_{j-1})]_+.                 \tag{1}
\]
It is sufficient to pay exactly the incremental loss at every date. Affordability does not force completion. A Red planning the sequence must also prefer the last project to stopping sooner. Below, optimization over all paths checks exactly this condition. An empty waiting date alone cannot create additional income from a recipe that has already completed its first trial.

### The least stock in the limit

For finite nondecreasing right-continuous $L,Y$ on the interval,
\[
  \inf_{\mathcal P} W(\mathcal P)
               =\sup_{0<u\le y}[L(u)-Y(u^-)]_+.                 \tag{2}
\]
Use the left limit of earned inventory. For any $u\in(x_{j-1},x_j]$, $L(x_j)\ge L(u)$ and $Y(x_{j-1})\le Y(u^-)$. This proves the lower bound. For the reverse bound, given $\epsilon>0$, end each successive interval at the first point where $Y$ has risen by at least $\epsilon$ since its left endpoint, or at $y$ if earlier. Right continuity permits a positive step and captures such a first crossing. There are finitely many increases of size at least $\epsilon$ selected by this rule. On each resulting interval $Y(x_j^-)\le Y(x_{j-1})+\epsilon$. Substitution into (1) gives the claimed upper bound plus $\epsilon$.

This is an infimum over finite transactions, ignoring the expense and deadline just for the financing calculation. It can fail to be attained. If the only large income arrives on mastering the entire last step, $Y(x)=0$ for $x<1$, even arbitrarily valuable $Y(1)$ does nothing to reduce the ordinary stock requirement $L(1)$. If the last block of teaching is physically indivisible, apply (1) to the admissible partitions. For example with a last permitted preliminary point $\bar x<1$ the last price requires at least $L(1)-Y(\bar x)$ starting stock even when $Y$ is continuous.

For $L(x)=\ell x,\ Y(x)=q x$, $\ell>0,\ q\ge0$, the largest reachable extent after $n$ dates is
\[
 b_n=\min\left\{1,\frac w\ell\sum_{j=0}^{n-1}(q/\ell)^j\right\}.
                                                                    \tag{3}
\]
Induct from $b_0=0$ using $\ell x_{j+1}\le w+q x_j$. Taking the largest feasible increment cannot lower the following reach. Once a target is attainable one can stop there. The smallest starting stock for $y$ in at most $n$ dates is $\ell y$ divided by that sum. For $q>0$ and $y>0$ every finite requirement exceeds the limiting $[(\ell-q)y]_+$. Even if $q>\ell$, a small initial amount and zero initial stock are different. The student needs something to start the first order.

This limit uses bargaining rights. A teacher who could propose terms, make a gift to build a future market and take part of the rents later would have a different reason to finance a first lesson. Compare the expert-designed apprenticeship in [Garicano and Rayo, L124](../LITERATURE.md#r0009--transferring-productive-power).

## A persistent goal can finance the delay

Let Red be able to install a cap on Blue's **total** deliveries, for an early enough period that it controls both the next generic payment and any final extra routing. At initial release take
\[
                u(r,y_B)=r+M\min\{y_B,B\},\qquad M\ge C'(T).
\]
If installation occurs later, substitute the current Blue fallback $B-L(x)+P$ for $B$ in this formula. The change concerns final goods, including prior shipments. It does not make a promise an independent source of value.

**Retention at the last decision.** With a target of $B$ and cumulative payment $P\le L(y)$, the changed Red wants $t=L(y)-P$ if closing now. Blue accepts. Smaller deliveries sacrifice bonus faster than the red cost saved and larger ones bring no further bonus. The contest comparison is the cap test of the first note with the origin shifted by $P$. It is strictly in favor of peace in this plant. A reversion that changes only Red's final choices has no benefit under its installed objective.

**Retention one date earlier.** If generic payments can still be made, paying a unit that replaces a unit of residual $t>0$ costs one instead of its strictly higher average marginal conversion cost over the replaced portion. Red pays up to the target or its available stock, whichever binds. It gains nothing from overpaying. At the choice of whether to incur one more date, Red trades the saving in $F$ against $c$. Both immediate closure and the optimally funded later closure deliver exactly $B$ to Blue. Hence this decision and the founder's conditional decision agree. If teaching continues in the meantime the same argument applies to the new target shortfall.

**Exact value with at most $N$ dates.** Let $n_0(y)$ be the fewest positive dates in any ordinary partition to $y$ satisfying (1) at stock $w$, or infinity if none. Optimize over all feasible $y>0$ and compare to keeping the fallback. The largest founder gain is the maximum of zero and the following expressions (use suprema if an optimum is unattained):
\[
\begin{array}{ll}
 S(y)-n_0(y)c, & n_0(y)\le N,\\[2pt]
 S(y)-c-e-F([L(y)-w]_+),& N\ge1,\\[2pt]
 S(y)-2c-e-F([L(y)-w-Y(y)]_+),& N\ge2 .
\end{array}                                                       \tag{4}
\]
The first is ordinary staged teaching, the second an immediate edited purchase and the third disclosure followed by a voluntary payment from the newly available income. Other purchases and later changes are allowed. The claim concerns this fixed decision order, verifiable images, a choice of any direct increment and persistent goals. The proof also shows where the comparison fails if the teacher can extract future rents or the new controller can be removed.

**Upper bound.** After at least one installation, protecting Blue's original participation requires $P+t\ge L(y)$. At a single date $P\le w$. At any number of dates $P\le w+Y(y)$, since cumulative usable income can never exceed that amount. An edit therefore cannot beat the appropriate second or third line in (4), even with more than one change or an initially deferred payment. An unmodified path faces (1). To apply the ordinary argument in the presence of options to edit later, it remains to show that a teacher cannot gain a promised future rent at an unchanged node. This follows from attainability at each such node, as follows.

**Attainment and backward induction.** With a single exchange Red can pay up to $\min\{w,L(y)\}$ with the lesson and install the stated goal for the rest. For two dates, release all of $y$ on the first, with the same advance and goal. If Red uses the next date it can cover the remaining bill up to $w+Y(y)$ and routes the rest at cost $C$. If it would rather save the date cost, the second line at the same $y$ is at least as good. A profitable deviation to more instruction under the cap would supply Blue at least $B$ and give more red output, contradicting optimality over $y$ and the three lines. At any later rejection the existing target is still affordable by last-shift conversion. Thus Blue is willing to disclose **before** being paid in full. A current Red also cannot gain by changing preferences merely to induce an alternative with less blue output. Among all final outcomes reachable after a given series of accepted lessons, restoring a shortfall up to the cap at closure is feasible and preferred. More blue beyond the cap loses red output. The installed controller can choose the best future plan delivering its target.

For a formal induction at an unchanged state, replace $L(y)$ in the residual-bill calculations by $L(y)-L(x)$, $w$ by current unused stock, $Y(y)$ by $Y(y)-Y(x)$ and the old $B$ by the current Blue fallback. Use the remaining number of dates. The same direct constructions meet the teacher's reservation payoff exactly. Conditional on installing now, strictly exceeding that payoff in the end would waste inventory or conversion cost compared with the bound, since consumption is divisible. If the next date starts unchanged, induction makes its teacher value exactly the new fallback, including all payments so far. Thus an earlier unchanged sale must cover the whole incremental loss as in (1). A planned ordinary path that becomes less attractive than a later edit can be replaced by that edit without reducing Blue's value on the earlier exchange. Conversely a profitable switch along a maximizing path would improve the initial bound. This proves the price recursion and sequential optimality, starting from a terminal unchanged chooser who never gives an extra gift.

In this argument an edit does not give a later state the ability to dispense with its production delay. If the goal can be installed only at the last production decision, the state entering that decision must have been reached using the ordinary price recursion. For instance with linear $L,Y$ and at most $n$ dates the remaining final in-kind bill is at least $[\ell y-w-q b_{n-1}]_+$ at an otherwise unattainable $y$. An installation controlling the payment window **before** that decision instead permits the last line of (4).

### Full disclosure before the payment that justifies it

Take $L(x)=2x$, $Y(x)=x$, $a(x)=9$ for $x<1$ and $a(1)=11.2$, $B=6$. The early steps produce useful work but a costly missing job blocks an extra line until graduation. Thus $S(x)=-x$ for $0<x<1$, whereas $S(1)=1.2$. Let $T=2,C(t)=t+t^2/2$, $M=3$, $c=0.2$, $e=0.1$, $N\ge2$, and for example $d_R=d_B=0.5$. No partial project alone is worth buying. The control chance of Red rises from $8.5/14$ at the start to $10.7/14.2$ on graduation. Blue can retain all its old work by saying no.

At $w=1$, (3) gives $b_n=1-2^{-n}$ for each finite $n$. Ordinary deals can get arbitrarily close, but the last step is valuable. Red offers one unit for the full process and changes its objective. Once Red knows everything it can either spend the remaining unit's worth of work on Blue at conversion cost $1.5$, or open a second date for $0.2$ and pay the newly earned unit. The latter costs $1.2$ and fully covers the teacher. Red does it voluntarily. Its original gain is $1.2-0.4-0.1=0.7$, with zero final retooling. Blue gets its original $6$. In the last production decision Red keeps **all** of its late shifts. The change caused the earlier payment after the teacher ceased to have any more lessons for sale.

Vary $w$. The two edited costs beyond replacing the teacher's orders are $0.3+(2-w)_+^2/2$ and $0.5+(1-w)_+^2/2$. Ordinary completion costs $0.2$ when $w\ge2$, $0.4$ at $4/3\le w<2$, and at least $0.6$ if possible below that. Solving gives the following schedule.

| Stock | Selected bargain |
| --- | --- |
| $0\le w<4/3$ | Install early, teach everything, then pay from the first run. An additional $1-w$ units go through the late line if $w<1$. |
| $4/3\le w<2-\sqrt{0.2}$ | Two ordinary sales. The first releases enough new income to pay the balance. |
| $2-\sqrt{0.2}<w<2$ | One edited sale. Paying for an extra date would cost more than the edit and remaining conversion loss. |
| $w\ge2$ | One ordinary sale. |

At $2-\sqrt{0.2}$ both neighboring choices attain the same return. On $w<4/3$ the two-date edit costs less than the single-date edit, and where the latter falls below $0.4$ it also beats the two-date edit. An ordinary sale becomes **available** at two dates before it is displaced by the faster changed student. With one date only, the edited sale instead requires $w>2-\sqrt{1.8}$ for a strict gain over no teaching when $w<2$. At $w=0$ even the second date is worth buying. This schedule depends on a real per-date loss. Free and unlimited staging displaces more of the edits, subject to the prefix bound.

## Can the teacher simply take title to later earnings?

Let the parties buy a fixed-utility collection service at cost $d$ once. It can assign to the teacher up to a fraction $\lambda\in[0,1]$ of **new** inventory released by an increment. The assignment is secured on those segregated goods, independent of who later wins the site. To use it the next date must be reserved and paid for at the sale, even if used only to clear that inventory. The assignment takes effect before any discretionary use of the same stock. A final sale with no remaining date can spend only stock already available. The owner retains every decision about the late lines and contest.

For completion by date $n$, allow empty final steps and use $\lambda_j=\lambda$ before $n$, $\lambda_n=0$. The sharp replacement for (1) is
\[
 L(x_j)\le w+Y(x_{j-1})+
              \lambda_j[Y(x_j)-Y(x_{j-1})]\qquad(j=1,\ldots,n). \tag{5}
\]
Earlier bills are already paid or charged against the inventory available now. The largest extra secure payment on the present increment is the last term. This proves necessity using the same no-rent induction. Paying cash first and assigning exactly the uncovered part of the current bill proves sufficiency. Previously promised inventory is never pledged twice. Any reservation of the next date is counted once at its actual cost.

For linear $L,Y$ with $\ell>\lambda q$, let
\[
       \alpha=\frac{(1-\lambda)q}{\ell-\lambda q},\qquad
       \widehat b_m=\min\left\{1,\frac{w}{\ell-\lambda q}
                                      \sum_{j=0}^{m-1}\alpha^j\right\}.
\]
For $n\ge2$ the farthest possible purchase by $n$ is $\min(1,(w+q\widehat b_{n-1})/\ell)$. Indeed (5) gives the first $n-1$ transitions by multiplying the old level by $\alpha$ and adding $w/(\ell-\lambda q)$, then the ordinary last transition. If $\ell\le\lambda q$, full disclosure can be backed by just the new receivable, leaving one date for settlement. In both cases one must compare the value of buying the service to the other rows, with its fee and every reserved date counted. A hybrid that already pays for an edit can do no better than the physical lower bounds used in (4) since it has no additional source of inventory and $d\ge0$.

For $0<q<\ell$ and $w=\ell-q$, every $\lambda<1$ gives $\widehat b_m=1-\alpha^m<1$ and ordinary full purchase remains unreachable at every finite date. At $\lambda=1$ the entire first run can be promised and two dates suffice. At $w=1$ in the example a full assignment displaces the edit if $d<0.1$, matches it at equality, and loses above. This knife-edge at full coverage moves into the interior with a little stock. At $w=1.2$ two dates suffice exactly when $1.2+1.2/(2-\lambda)\ge2$, or $\lambda\ge1/2$. Any longer ordinary schedule already costs at least $0.6$ before service fees, above the $0.5$ edit cost. Thus Red buys the service precisely on the strict cost-saving side of this two-dimensional boundary, allowing ties at equal cost.

## Who can undo the substitute?

A policy implemented by a separate controller can also schedule the needed actions, with both payment and contest on its action list. If it can credibly execute exactly the same plan at the same cost, the founder can attain the edited value without altering its own ranking. For example the original principal may be remote and delegate the whole operation before a communications blackout. The local operator then has immediate authority over every continuation including contest. Physical inability to direct the plant from outside during this interval is an additional assumption.

For a more limited local appointment let the original Red still have two options after the sale. It may remove the operator for cost $b_{\rm recall}$, taking all remaining output, or it may independently force the site lottery. Consider a complete lesson already released for the largest affordable initial payment $p=\min\{w,L(1)\}$. Let $r=L(1)-p$ be the unpaid balance. An operator assigned to the cheaper of the two ways to cover it is credible against the owner exactly when
\[
 r+\min\{F(r),\ c+F([r-Y(1)]_+)\}
              \le \min\{b_{\rm recall},d_R(1)\}                 \tag{6}
\]
for $N\ge2$. With one date omit the second option in the left minimum. The bound is for the specified plan, assuming the original owner can only recall or contest, the assigned operator chooses the promised actions, and no further security is posted.

To prove (6), just after release the additional loss to this owner from performance is the left side, relative to keeping the site and making no later payment. Recall costs exactly $b_{\rm recall}$. Contest costs $d_R(1)$ because early inventory stays with its owner. Once the extra date is paid for or any part of the balance is delivered, the remaining loss is weakly smaller. The two comparisons are necessary at the start and sufficient at every later choice. The teacher prefers the delivered balance to its lottery. At $w=1$ the left side is $1.2$. With $d_R(1)=0.5$ even expensive recall leaves an active original Red an incentive to contest. A switch to genuine current preferences changes this calculation. Paying for a fully authorized operator or secured assignment changes it by different means. If one can redesign staged sales or combine collateral with the limited operator, (6) is a test of this appointment alone.

The distinction is observable in the model through a counterfactual choice. Offer the changed student, after full disclosure, a chance to keep the newly earned unit at no cost if it declines to support the teacher. It still chooses payment when the comparison above for its cap is strict. The owner with unchanged objectives pays only to avoid a still larger enforceable loss or to acquire further knowledge. Observing payment alone does not identify which occurred.
