# Can they reopen the price after the work is done?

Red learns to produce independently. Blue keeps offering batch improvements. The founders want to know whether the promised delivery or contest schedule is credible even if both firms can agree to replace the terms **after** Blue supplies each improvement. At those dates, withholding service on the current batch is already impossible.

In the plant of [note 308](308-how-much-must-red-come-to-value-blue.md) the same two minimum weights work. The prescription following an out-of-turn offer needs care. After a lapse the firms may have a joint reason to make a fresh payment **this shift**, even if the old punishment gave the supplier everything it could get starting next shift.

## The entire frontier, including the price of being forgiven

Keep the hypotheses of note 308 and assume its applicable bound on $\omega$ holds, $0\le\omega<\lambda$. Use $a=g-\omega k$ here for the value of unit help to the current Red, $J=G_\omega$ for its cheapest cost at a given nonnegative mean delivery, $j(x)=F(x)-\omega x$ for an actual order and $c=\lambda-\omega>0$. Contest has zero order and zero cost. Discounted totals from any current batch use factor $1-\beta$ even when partway through the batch. Use current utilities over the contest baseline, omitting sunk amounts. Let
\[
 A=a-J(k),\quad y_*=J^{-1}(\min\{\beta a,J(H)\}),\quad
 R\in[0,A].
\]
At the start of a batch, among all public operating equilibria giving Red at least $R$, the **most Blue can get** is
\[
 Y(R)=J^{-1}\!\left(\min\{J(y_*),a-R\}\right),\qquad
 Q(R)=\frac{J(Y(R))+R}{a},\qquad
 B(R)=Y(R)-kQ(R).                                                \tag{1}
\]
Here $Y$ is total expected extra delivery and $Q$ is expected effort. In particular $B(A)=0$ and $B(0)=y_*-kJ(y_*)/a$.

**Upper bound.** For any equilibrium with mean help $q$ and delivery $y$, the option to contest after the current improvement gives $J(y)\le\beta a$. Blue's own option gives $y\ge kq$. The production bound gives $J(y)\le aq-R$. Hence $y\le Y(R)$ and $q\ge(J(y)+R)/a$. Even with the latter inequality tight, Blue's payoff $y-k(J(y)+R)/a$ increases strictly with $y$ because $a>kJ'(H)$. This proves (1) as an upper bound, gives $R\le A$ and shows that equality gives Red exactly $R$. The function $B$ is continuous and strictly decreasing. Each point on it is efficient among operating equilibria.

**Implementation.** Write $Y=Y(R)$ and $Q=Q(R)$. In all cases $Y\ge k$. Use a constant order $Y$ when $Y\ge r$ and the high-order calendar with initial fraction $Y/r$ when $Y<r$. The mixed calendar of 307 works at every such fraction between $k/r$ and $\min\{1,\beta a/J(r)\}$ under the bound in 308. To see this, if $y_*<r$ the bound ensures $\beta a/J(r)\ge 1-\beta+\beta k/r$. Otherwise $\beta a/J(r)\ge1$. Use effort
\[
              e_0=\max\{0,(Q-\beta)/(1-\beta)\},\qquad
              u=\min\{1,Q/\beta\}
\]
on the first and each subsequent batch respectively. When $u=1$, Red can pay by the ordinary calendar test after effort, including at the first date as the current work is sunk. Blue receives at least $Y-k$ initially and nonnegative value at each later promised fraction. When $u<1$ we must have $Y=H$ and $J(H)\le \beta a u$. Repeating the uniform order then works immediately. These rules give exactly $(R,B(R))$. Deviations will use the two endpoints of this same frontier and the continuation rules below. No outsider must enforce delivery.

## Reopening after the job and after the offer

Make the order of play explicit. Blue supplies help, then a public scheduling draw if needed precedes Red's routing proposal. Blue can assent or contest. Red can still contest before final conversion. Both retain the option to contest throughout. Use serial moves. At each move the other firm can preempt by calling contest before the actor acts. Passing that chance and the actor's response are followed directly by the next move or irreversible dispatch. Thus (3) below evaluates Red's choice after Blue has passed its last chance to preempt. Test the prescribed continuation at **each public history**, on or off the path, against all public equilibria from that node with the same physical options. An outstanding offer remains the only available conversion at its response nodes. A separate reset option follows below.

* When a party triggers an unscheduled contest, give the other its best continuation starting next batch. Red can thus count on zero from refusing a prescribed payment after receiving the work. Blue can count on zero from abandoning the effort obligation before working. A scheduled contest preserves its promised continuation.
* After a wrong amount of help, prescribe contest this batch and give Red $A$ next batch. Even after learning the actual effort the firms would find no Pareto improvement. To prove it, strip out the sunk help. Write $x$ for current mean order including possible contest, $q,y$ for the next batch's expected effort and delivery totals. Then $y\ge kq$ and $B'=(1-\beta)x+\beta(y-kq)$ is Blue's remaining payoff. Since $j(x)\ge cx$ for each routing including negative orders, and $J$ has slopes at least $c$, the remaining Red payoff obeys
\[
 \begin{aligned}
 R'&\le -(1-\beta)cx+\beta[aq-J(y)]\\
   &\le -cB'+\beta[aq-J(kq)]\le -cB'+\beta A .
 \end{aligned}                                                   \tag{2}
\]
  The prescription attains $(\beta A,0)$. Future Blue participation matters in this inequality. Treating a future claim on the teacher as freely collectible can give the wrong smoothing policy.

* Following an unexpected proposal $x$, give Red zero remaining and maximize Blue's remaining return. Blue can contest and get $\beta B(0)$ with the other next payoff zero. If $x>0$ and $L=(1-\beta)j(x)/\beta\le A$, compare this with $(1-\beta)x+\beta B(L)$ from assent and confirmation. Give Blue the larger available amount. In the order case use next return $L$ for Red on confirmation and zero on refusal. Red is indifferent and confirms. In the contest case prescribe Blue's rejection, including at all $x\le0$.
* To check this rule even after an unexpected **assent**, put $v=\max\{0,-(1-\beta)j(x)\}$. At final choice Red can guarantee $v$ regardless of future terms. For each action $d$ among contest and conversion write $(R_d,B_d)$ for its current discounted increments, either $(0,0)$ or $(-(1-\beta)j(x),(1-\beta)x)$. Keep actions with $l_d=(v-R_d)/\beta\le A$. Give the chosen action the continuation with Red return $l_d$ and the other action the continuation with Red return zero. Choose an action maximizing
\[
                        B_d+\beta B(l_d).                       \tag{3}
\]
  At least one action has $l_d=0$. Red can choose the maximizer as it gets $v$, and any alternative available in **any** equilibrium must give it at least $v$ conditional on being chosen, even when it mixes. Thus (3) is the largest Blue payoff at this node. This is the preceding order comparison when $x>0$. For $x<0$ the formula handles a conversion Red would favor even with zero continuation. Blue gets at most $\beta B(0)$ following assent to that proposal. Rejection before it can be confirmed gives it the full $\beta B(0)$ and Red zero. This also proves efficiency at the response node before assent. At the extra preemption opportunity just before final choice, if Blue has unexpectedly assented to a negative order, let it trigger contest with next return $B(0)$ instead. That attains Blue's upper bound and gives Red zero there. For nonnegative unexpected orders Blue can pass to (3), where contest is among the candidates with return $\beta B(0)$ to Blue. When Red can preempt a response to its wrong offer give it zero on preemption. At prescribed moves a preemptive unscheduled contest gives the caller zero next batch as in the endpoint rule.

Each response to an unplanned Red offer delivers zero to that deviator before Blue responds. Giving wrong effort leaves Blue with zero before subtracting its cost. All prescribed starts therefore have the deviation tests used in (1). At intermediate nodes **reached under any of the prescribed frontier plans**, a strict improvement for one with a weak improvement for the other could be spliced back into that plan. The earlier pure actions would retain their incentives, since the continuations after deviations are still available. Each reached branch within a batch has positive probability under the finite public draws. The splice would strictly improve a frontier point, contradicting (1). After unexpected acts, (2) and (3) and the endpoint rules cover the other nodes. Repeating a deviation finitely many times cannot help by backward comparison, and bounded continuation payoffs give a vanishing tail. This proves the stronger reopening test. The original physical optimum is a frontier point in (1) at $R=a-J(w)$. The necessary bounds of 308 still apply.

## If they can discard the pending offer

Give them one mutual opportunity after the first proposal, before assent, to erase it and choose a fresh continuation with another offer on the same batch. Both are free to decline. Following a wrong offer, use the after-Red-lapse plan in 308 **now**. Its first date requires zero additional help. With this shift's help already sunk, it gives incremental payoffs $(0,B(0))$. The firm that made the incorrect proposal gets the same payoff upon refusing a reset. Blue can get at most $B(0)$ with the reset available. Indeed the same bound as (1) applies with mean remaining effort at most $\beta$, and the maximizing effort $J(y_*)/a$ clears that cap. After refusal use the fixed-offer rule, and after a second mistake apply that rule to the fresh proposal. At an intended proposal both can decline the extra round. Any jointly better reset there could already be spliced into the frontier plan. The same holds after an effort failure by (2). For example offer the standing reset to $(0,B(0))$ with Red voting first, and Blue assenting when willing. Let Red accept at indifference when Blue gains. At each vote the alternative continuation with refusal is the fixed-offer outcome. This extra institution gives an implementation with one reset and rules out joint gains from replacing an intended offer. The all-node comparison above concerns the physical game with fixed pending offers.

The distinction can be large. At the old line with $\beta=1/2$, unchanged goals and the parameters of 307, $B(0)=0.525$. An unscheduled zero extra order followed by immediate contest and the best possible next terms gives Blue only $0.2625$ after the work. Resetting to the unaided first payment gives $0.525$ at the same zero remaining Red value. A defense of the contract that always waits a date to start compensation would miss this repair.

A second offer can be cheap where the controller still holds unconverted stocks and both parties see the mistaken instruction. An irreversible dispatch, costly retesting, hidden effort or valuable production time lost in renewed negotiation can remove it. The no-reset institution also sustains the threshold, using its own efficient response. The argument is for current preferences and the existing converters. A paid chance to change the goals again or install a controller able to allocate whole batches changes the frontier itself.
