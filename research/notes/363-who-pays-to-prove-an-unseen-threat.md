# Who pays to prove an unseen threat?

At a small positive cost of demonstrating how a replacement office would behave in a dispute, **three offices with access to the same local appointments can start randomizing over real changes**. Every final relationship continues. The incumbent sometimes spends real work appointing an individualist, and the customer sometimes receives no compensation. Pricing this dispute before the first vote changes whether even the customer wants the earlier negotiated change.

## Appointments and counterappointments with priced evidence

Keep the two public appointment games of [362](362-the-same-stay-with-two-different-threats.md). A joint-target office $J$ requires an additional $\delta>0$ in work, over the ordinary $0.10$ appointment bill. For example the integrator has to inspect the second production threshold and connect evidence from two plants. A usual linear priority and a simple own-output threshold are already supported. There is no private hidden substitute for the announced preference and no charge for an appointment that was never made. The extra work is charged on installation regardless of which branch follows.

If the first proposal fails, the risk appointment still wins for C with the other two holding their priorities. After joint approval of $v=0.73$, first keep P's weight at $5/19$ and evaluate unilateral appointments under each party's **pre**-appointment ranking. Write $L$ for the linear demand $65/114$, $K$ for keeping the current office and $T$ for installing an individualist at I. The table gives C's return net of its own installation and I's return net of its own installation. To evaluate a simultaneous choice one may omit the opponent's sunk bill, constant across each row or column relevant to the comparison. Both bills are restored at the earlier vote.

| C decision | I keeps $0.8$ | I chooses $T$ |
| --- | --- | --- |
| $K$ | $(0,0)$ | $(0,-0.10)$ |
| $L$ | $(0.17,-0.20)$ | $(-0.10,-0.10)$ |
| $J$ | $(0.17-\delta,-0.20)$ | $(0.17-\delta,-0.30)$ |

The risk appointment loses to $K$ in both columns at this earlier weight. The working comparisons are those of 362. In the $L,T$ cell C can still decline and keep the old supply. I would contest after any departure, so C takes no retention credit. In either $J$ cell the customer would actually trigger the dispute below the full unit. Even a toughened incumbent therefore pays.

**An equilibrium of the three appointments.** Put $p=\min\{\delta/0.27,17/27\}$. I chooses $T$ with probability $p$, C chooses $L$ with probability $1/2$, and P keeps its weight. Assign C's remaining half to $J$ below $\delta=0.17$, to $K$ above, or divide it arbitrarily between those two at equality.

Indeed the benefit to I from appointing $T$ before its own appointment cost is $0.20$ against $L$ and zero against either remaining course. The proposed half probability makes I indifferent. For C, $L$ gives $0.17-0.27p$, equaling the better of $J$ and $K$. The early duty and the later change are different transactions. Neither player has to randomize at the direction of a third party.

**Check P as well.** A free-service supplier can only damage the old supplier's return on a new sale. At $K$ the supplier already obtains zero, its best possible current increment from these alternatives. A free sale against the original I would forfeit margin and displace the account. At $J$ the unit credit remains necessary and sufficient against either supplier change. At $L$ against $T$ it keeps the account for free. In the remaining cell, a weight-one P will refuse any discount and I can retain C by paying only
\[
        t_b=(g-M-4v_1)/(1-v_1)=19/49 .
\]
The most saved in P's current preference is then $\sigma(1-t_b)$. This cell has probability at most $1/2$, so even its undiscounted expected value is below $0.081$, short of the private price $0.10$. Thus P wants to retain its policy. A binding opportunity to choose after observing the other two appointments would price this benefit differently.

The appointment distributions here are equilibrium predictions under the indicated selection. Altering the certification charge **alone** shifts the equilibrium probabilities and leaves the final service exactly the same.

## How a price at the last window changes the earlier votes

For $0<\delta<0.17$ the one-unit credit reaches C with probability $1-p/2$ and C always commissions a new office. The earlier C and I accounts in 361, at the **same** initial transfers, therefore change by
\[
             \Delta x=-p/2-\delta/2,\qquad
             \Delta y=p/2-0.10p,\qquad \Delta r=0 .               \tag{1}
\]
The initial customer's previous gain was $11/190$. It will strictly approve the unadjusted offer only when
\[
            \delta<297/8065\simeq0.03683 .
\]
Substitute $u=10/19$ and $p=\delta/0.27$ into $11/190+\Delta x+u\Delta y$. Already at an extra inspection cost of $0.04$ the agreement fails at the old proposed terms.

A better offer exists. Raise I's early contribution to C from $1.50$ to $1.50+0.85p$ and keep P's share $0.30$. The three voting gains are affine in $p$. At zero they are the strict gains of 361. At $p=17/27$ from this side they are
\[
                      4529/102600,\quad 145183/256500,\quad 17/1140.
\]
All are positive. This implements the negotiation if I has up to about $2.336$ units of assignable early labor. The payment is set before randomization and is contingent on the joint appointment, with no need to make it depend on the later deliveries or record a privately declined appointment.

For $\delta>0.17$, C makes a further change only half the time, I changes with probability $17/27$, and the expected retention payment falls to $5/27$. From the original accounts in 361 subtract $22/27$ of C's receipts but save $0.05$ of its private cost. I retains $22/27$ and spends $17/270$ on new appointments. An initial payment of $2.30$ to C and $0.30$ to P now gives the three voters $139/2052,137/190,197/2565$ respectively. At equality either endpoint construction with its corresponding selection works. A voter who can expand the first goal to $0.95$ as in 361 must still compare that single-change alternative. This analysis prices the narrower approved menu and its actual private revisions.

## A price tick that exposes the importance of the response

The [exact appointment check](../../tests/test_r0009_exit.py) initially gave a different payment at $L$ against the original I. At retention ticks of $1/38$ and discount ticks of $1/19$, I paid only $29/38$. To see why, the effective minimum posted markup after a forgone ceiling sale is $(20-\lfloor5t\rfloor)/19$. With $j=\lfloor5t\rfloor$ the equation for voluntary retention becomes
\[
                         t\ge(19+6j)/49 .
\]
In the first three intervals this exceeds the upper endpoint. In the fourth, $37/49$ is feasible and the next grid point is $29/38$. An exact price matching P's reservation restores the unit result. The threshold appointment $J$ still obtains the full unit. Testing the actual off-path prices separates an implementation cost from a change in the customers’ preferences.

### Repricing the response

Keep those two grids and write $t_d=29/38$. In the $L$ row and first column the net pair becomes $(0.27t_d-0.10,-0.20t_d)$. The $J$ threat still induces the full credit. At a small extra charge the joint target can now be **strictly** worth verifying:
\[
                  \delta<\delta_0=0.27(1-t_d)=243/3800.
\]
Then C chooses $J$, I keeps its appointment, and P retains. The rejection branch's discount $10/19$ is still feasible. At equality this pure profile also works. Above $\delta_0$ one equilibrium uses
\[
    \Pr(L)=\frac{0.10}{0.20t_d}=\frac{19}{29},\qquad
    \Pr(T)=\frac{\min\{\delta,0.17\}-\delta_0}{0.27t_d}.
\]
Allocate the other C probability to $J$ below $0.17$ and $K$ above, with either at equality. The indifferences follow from the changed cell. A weight-one P can lower retention in that cell at most to $15/38$, the first available credit covering the ceiling. Its expected saving is bounded by $(19/29)\sigma(14/38)<0.064$. A weight-zero P again cannot profit. This verifies the remaining choice.

At $\delta=0.04$ the earlier **unadjusted** proposal passes on the coarse system. In the pure profile C's gain over refusal is $11/190-0.04$, I's is $352/475-0.8(0.04)$ and P's is $17/190$. On the finer system C would reject at those same early terms. If a customer can choose an enforceable settlement denomination before proposing the fixed terms and can pay for it only upon execution, it would spend up to $11/190-0.04$ to achieve that change relative to rejection. This requires the supplier to accept the denomination and an inability to top up an invoice privately. With the adjustable early work of (1), the fine system can also get all three votes. At this price it actually spends **less** extra real work, $0.04/2+0.10(0.04/0.27)<0.04$, and all deliveries are the same. The argument for building the coarse system depends on which of those alternatives can be negotiated.
