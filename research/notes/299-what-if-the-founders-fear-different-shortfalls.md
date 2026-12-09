# What if the founders fear different shortfalls?

A teacher can value only its own final product and still care very much whether a given order is filled. There are two distinct effects. Losing everything in a control dispute can make an ordinary peaceful offer acceptable. Giving up a reliable source of orders in return for uncertain compensation can make the **lesson** harder to sell. Differences in forecasts introduce a further reason for the parties to sign.

## A teacher with a production floor

Blue values $y$ blue units by
\[
                   \phi_q(y)=y-(q-1)(6-y)_+,\qquad q\ge1 .
\]
The first six units have marginal value $q$, for instance because missing an order carries an additional per-unit loss. The lucky surplus remains valuable, with marginal value one. Red's founder values only red output linearly. Evaluate $\phi_q$ before taking expectations.

At the familiar late plant $a=18,b=3,Z=20,s=3/4$ with $T=4$ and $C(t)=t+t^2/2$, the expected utility of control to Blue is $5-4.5(q-1)$. Its certainty equivalent in blue units is $1.5+3.5/q$. Blue will accept from $t=(3.5/q-1.5)_+$ up. The unchanged Red's red control value is $15$, so it will pay at most $\sqrt7-1$ peacefully. Thus
\[
                     q\ge\frac{3.5}{\sqrt7+0.5}
\]
turns the old contested continuation into a peaceful one. The increased weight on avoiding shortfall raises the cost of the zero-output branch. The result concerns a late decision after teaching.

### When the teacher has a reliable old customer

In a different production environment let the old service assure $6$ to Blue. Two equally likely states after teaching give Blue $3$ and $7$ after instruction costs, before any help. Red gets $14$ in each, with $T=4$ and the same convex retooling cost. As in [the staged sale](294-can-the-first-lessons-pay-for-the-rest.md), take positive finite control losses to both, for example $U_i=13.5,V_i=b_i-0.5$. Thus the late original pair prefer closing at $t=0$ to contest and Blue accepts any extra. All firms see the same state when the plant opens, after the release decision. These states can arise from a teacher whose other orders fluctuate while the buyer has a secure batch. The specific levels isolate the case where only one state misses the production floor.

Let $t_1,t_2$ be the additional deliveries. The minimum expected red cost of securing the teacher's original consent solves
\[
 \min \ \tfrac12[C(t_1)+C(t_2)]\quad\text{subject to}\quad
             q t_1+t_2\ge3q-1,\quad 0\le t_1\le3,\quad t_2\ge0 .
\]
The upper restriction loses no optimum since $t_1=3,t_2=0$ already gives more than required. Randomization cannot cut the minimum by convexity of costs and concavity of $\phi_q$. The late control lottery is dominated in both current founder utilities by leaving that state at its status quo. The order is served at equality. Equating marginal red cost per additional unit of Blue's utility gives
\[
 (t_1,t_2)=
 \begin{cases}
 (4q^2/(q^2+1)-1,\ 4q/(q^2+1)-1),&1\le q\le2+\sqrt3,\\
 (3-1/q,\ 0),&q>2+\sqrt3 .
 \end{cases}
\]
The first solution has $1+t_1=q(1+t_2)$, and beyond its nonnegativity range the second delivery is too expensive relative to protecting the first. The optimal cost is
\[
 \begin{cases}
       4q^2/(q^2+1)-1/2,&q\le2+\sqrt3,\\
       [(4-1/q)^2-1]/4,&q>2+\sqrt3 .
 \end{cases}                                                     \tag{1}
\]
A single agreed goal $r+\lambda\phi_q(y)$ realizes the optimum. Use $\lambda=4q/(q^2+1)$ in the first branch and $\lambda=(4-1/q)/q$ in the second. The late choices maximize this objective and beat the lottery by the dominance at zero. The student now actually cares most about the teacher's last units below its target. Each case stays within capacity.

Take $A=10.5$ and total student commissioning cost $0.5$. This leaves a budget of $3$ for delivery losses and conversion. The edited lesson is strictly preferable to no teaching for $1\le q<\sqrt7$, ties at $\sqrt7$ and is declined above it. The unchanged student will make neither extra delivery, so the teacher rejects that simple sale. A larger $q$ can induce more careful provision on the short side **while reducing entry**. The earlier conflict calculation had the same preference family acting on a different lottery.

### Can a party create the missing insurance?

At $q=3$ the minimum $3.1$ exceeds the student's budget. Let Red be able to prepare one generic unit of emergency stock at extra fixed cost $j$. This is a unit that would otherwise finish in Red's own line at value one. It can be diverted at face value before the late shift in whichever state occurs. Once dispatched it is separate from the disputed site and the balance of the late shifts is as before. Red can also let it finish in its original line. The additional fixed cost pays for preparation and storage.

With concern weight $\lambda=8/9$ on $\phi_3$, the changed Red diverts that unit only in the low state and adds $5/3$ late blue units there. It offers nothing extra in the good state. Indeed while below six the marginal value to the student is $8/3$, above six it is $8/9$. The generic unit costs one and the marginal cost at $5/3$ is $8/3$. The rule maximizes the same score even if the stock and last delivery are chosen together. The teacher gets $4+5/3$ or $7$, with expected utility $6$. Thus the choice is cost-minimal by the weighted bound of [the support result](298-when-a-genuine-teaching-bargain-includes-combat.md#what-a-linear-goal-can-do-in-a-lottery-market), applied to expected teacher utility. The expected cost is
\[
                       [1+C(5/3)]/2=73/36.
\]
Red buys the reserve and changes its goal for $j<35/36$ against the previous fallback. Giving away that single available unit in **both** states without a promise of late output still leaves Blue short. An independently effective controller with authority over the two decisions can match the changes at the same combined price. This particular reserve is only an aid to implementation.

## Two beliefs about the same production process

The weight in a support calculation has a simple adjustment if the two founders have different forecasts. Suppose after a common release they observe state $i$. Let $p_i>0$ be Red's probability and $q_i>0$ Blue's. They agree on the conditional lotteries once the state is known. For any nonnegative multiplier $\lambda$, supporting a maximum of
\[
       \sum_i p_i\,\mathbb E_i[u_R]
               +\lambda\sum_i q_i\,\mathbb E_i[u_B]
\]
amounts to maximizing $u_R+\lambda(q_i/p_i)u_B$ in state $i$. This is an agreement to put greater weight on Blue in states **the teacher regards as relatively more likely**. Red need never change its own probability assessment. A single utility over histories can use that rule when the state is a reliable outcome attribute. The same upper-bound and tie argument as in (1) of the preceding note applies with the two subjective expectations, when the late response sets are fixed and the supporting weight is attained. If the parties disagree about the lottery law even after learning the state, these ratios alone do not adjust the conditional values.

### An example where the state can be inferred from the pair of deliveries

Let the high-yield state have probability $1/4$ to Red and $3/4$ to Blue. In both plants $b=4$, $Z=12,s=3/4$, $T=2$ and $C(t)=t+t^2/2$. Red's gross own capacity is $11$ in the high state and $10$ in the low one. At each plant both ordinary agents prefer the status quo to contest, which yields expected $(9,3)$. The earlier fallback gives $A=8.75,B=4.9$ and teaching costs $0.5$ to Red and $0.1$ to Blue. No liquid advance is available. The different forecasts can be subjective models of how much a new process will yield. They are common information here, without assuming a common prior.

An outcome-blind-to-state bonus $F(y)$ that is increasing and concave gives the same unique peaceful $t$ in both states. It also prefers zero delivery to control because $F(4)\ge F(12)/4$ and $a>9$. To meet Blue's expectation requires $t\ge1$. Red then expects at most $10.25-1.5-0.5=8.25$, below the old service. A state-contingent concern at multiplier $7/9$ gives slopes $7/3$ and $7/27$. Red delivers $4/3$ in the high state and zero in the other. Blue expects $5$ raw, and Red expects to give up just $C(4/3)/4=5/9$. Red's net gain over service is $4/9$. It would fund authentication of the state at any extra price below that gain if this were its cheapest way to implement the bargain.

There is a repair even if only final production is admissible as a goal. Add to $r$ the bonus
\[
      \min\{2.5,\ (75/4)(y-5.2)_+,\ 10(r-8.5)_+\}.
\]
This is a joint project requiring both productive thresholds. The low plant cannot supply $y>5.2$ while keeping $r>8.5$. In the high plant the bonus grows from $t=1.2$ to $4/3$ at a rate exceeding marginal cost. It reaches its cap at $4/3$ with $r=79/9$, so the improvement over no help is $2.5-20/9>0$. Any larger transfer loses more red for at most that same bonus. Contest realizes zero bonus in both branches. This implements the same policy without a state label, at the cost of a richer, nonconcave goal. If the installation expense for that language is high, an authentic state tag can still win.

**Price the distinction between agreement and welfare.** Under a common actual high-state frequency $f$, Blue would meet its original service value on this agreement only for $f\ge3/4$. Red would meet its original value only for
\[
                  9.5-(11/9)f\ge8.75,\quad\text{or } f\le27/44 .
\]
These ranges are disjoint. Each can rationally accept under its own belief. A shared calibration would reveal a different opportunity. With common $f>3/4$, an ordinary-looking uniform delivery of one unit under the changed objective $r+2y$ gives Red $8+f>8.75$ and covers Blue's requirement. Red's gain from buying a calibration service therefore depends on the prior over what that service will reveal and which post-calibration offers will actually be made. No prevalence or accuracy claim follows from the specified disagreement.
