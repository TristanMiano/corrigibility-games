# Can a private forecast be too cheap for the lottery?

At a metered exchange loss above $1.6$ per unit delivered, the best agreement of [note 339](339-a-public-draw-between-payment-and-real-change.md) buys an increasing amount of genuine change as private readings become more expensive. This remains true **all the way to free readings**. In particular the earlier requirement that each private reading cost at least the unused installation charge of $0.6$ can be dropped. Paying an already informed donor to report truthfully, or avoiding an unused installation by listening to an informed recipient, are serious rivals at low prices.

Use exactly the menu and process of 339, including overpayments, the two ordinary duties, independent private mixing and bilateral opt-out. Both know the procedure before choosing whether to obtain a perfect reading. Write $d$ for the common price. At any $d\ge0$ the largest combined operating gain is
\[
 \boxed{\quad H+(4.8-H)_+\min\{1,2d/2.6\},\qquad H=8-2\ell.\quad}       \tag{1}
\]
For $\ell>1.6$ and $0<d<1.3$ an optimal common draw assigns both a genuine change with probability $2d/2.6$, otherwise using ordinary compensation. For $\ell<1.6$ the full ordinary payment wins. At $\ell=1.6$ both have the same value subject to the reading constraint. These are operating choices. Founders compare (1) to the cost of building their opportunities.

## Bounding the two different uses of information

It suffices to prove the claim up to $d=1.3$. Larger prices are already covered by 339. Given a transaction, let $r$ be the actual donor's cost, including any price it earns. Let $\eta$ be the actual recipient's gain **over $H$**, including its own cost of any unused qualification. Thus total surplus above $H$ before reading costs is $\eta-r$. Decline gives $r=0,\eta=-H$.

Put
\[
 M=\max(1,2\ell/2.6),\quad L=\max(1,(2\ell-0.6)/2.6),\qquad
 D=M-L,\quad z=D/M .
\]
Then $1\le L\le M\le\ell$, $D\le3/13$, $z\le3/16$ and $M^2/L\le\ell$. For the last inequality, when $1.3<\ell\le1.6$ use $100\ell\le169$. Above $1.6$ it reduces to $30\ell\ge39$. For every realized transaction,
\[
                 \eta\le m r\qquad (M\le m\le\ell).               \tag{2}
\]
Indeed the ordinary donor earns $t\ge2$, so $h-H=\ell(2-t)=\ell r$ where $r\le0$. A change has $r=2.6-t$ and $h-H=\ell(2-t)$. At $t=0$ the bound holds by $2.6m\ge2\ell$, and increasing $t$ preserves it. The duties have at least that much exposure for the same $t$. The recipient's unused expense can only reduce its return. Allowing the whole interval of slopes matters because the donor can be paid more than its cost.

Let $I_D,I_R$ indicate readings by the actual donor and recipient. We claim
\[
               \mathbb E[(1-z I_R)\eta]\le
                   \mathbb E[(L+D I_D)r].                       \tag{3}
\]
When only the donor reads, use (2) at $M$. With only the recipient reading use $L/(1-z)=M$. With both reading use $M/(1-z)=M^2/L$. When neither reads, each direction is equally likely conditional on the applications and draw. Thus in expectation the unused charge can be assigned to the actual donor's qualification. The line $h-H-n\le Lr$ holds on every row. For a change at zero payment it says $2\ell-0.6\le2.6L$. For the duty with $s=0.3,\rho=2$ use $2\ell-0.3\le4.3L$, and for the permanent duty use $g\ge0.6$. Larger payments preserve each inequality. This proves (3), including the branch that made the previous bound lose precision.

## What can an informed recipient demand?

Let $f_i$ be office $i$'s reading probability and $F=f_N+f_S$. Denote its conditional mean payment burden when donor by $R_i$, and its conditional receiver increment over $H$ by $E_i$. Use superscripts $U,I$ for acting without and with the reading. Conditional on the role, information acquisition has no effect on the other office's private randomization or available messages. Consequently

* $R_i^I\le0$ by the right to walk, and $R_i^I\le R_i^U$ by imitating an uninformed application whenever that application is used.
* $E_i^I\ge E_i^U$ by the same imitation when receiving. If $0<f_i<1$, buying a reading instead of acting uninformed yields a gross advantage of $(E_i^I-E_i^U+R_i^U-R_i^I)/2$. This is at most $d$ since acting uninformed is a best reply. In particular $E_i^I-E_i^U\le2d$.
* $R_i\le2d(1-f_i)$ by the deviation of always reading, declining when donor and copying the actual recipient strategy. The donor already knows its role on those occasions when it reads. This inequality works even for a pure sensing decision.

For $f_i>0$, (2) gives $E_i\le M R_j$ for the other office $j$, so
\[
              E_i^I\le E_i+2d(1-f_i)
                       \le 2d(M+1).                              \tag{4}
\]
When $f_i=1$ the first comparison is equality. The point of (4) is that a portal which grants an exceptionally valuable order on an informed request must also face a voter who can choose to buy the reading specifically to obtain it.

Now $\mathbb E[I_D r]\le0$ and $\mathbb E[I_R\eta]\le d(M+1)F$ by (4). Subtract the donor cost and actual reading costs from (3). With $U$ the combined operating gain,
\[
 \begin{aligned}
 U-H
 &\le (L-1)\mathbb E[r]+z\,d(M+1)F-dF\\
 &\le 2d(L-1)-d\,[L-z(M+1)]F .                                  \tag{5}
 \end{aligned}
\]
The bracket is strictly positive since $z(M+1)=D+z<1$. The public lottery attains the first term and uses no readings. This proves (1). At every positive price an optimal equilibrium has zero actual information acquisition. With free readings, (2) at $\ell$ and $\mathbb E[r]\le0$ also exclude an active changed donor in an optimum, since that row has a strict gap of at least $0.6\ell$. Wasted unused edits would reduce the return as well.

## Build a meter, give the successor a vote, or keep the old wells?

Without the meter, retain the two standing duties as well as genuine change. Use $H=0$, $M=8/2.6$ and $L=7.4/2.6$ in the proof. With $t=0$ every exposure is nonnegative, so (2) holds for **all** $m\ge M$ and the no-reading comparison still holds. Equations (3)–(5) now give $4.8\min(1,2d/2.6)$, using the horizontal bound in 339 when $d\ge1.3$. Thus the two comparison technologies can be priced even below the earlier unused-charge test.

For $\ell=2.1$ the meter adds $3.8(1-x)$ with $x=\min(1,2d/2.6)$. A joint construction bill of $3.10$ plus $0.40$ for the meter is covered even at $d=0$, and the founders prefer to include the meter if $d<1.3(1-0.40/3.8)=1.16316\ldots$. Above that reading price they prefer to construct without it. At $d=0.13$ the best offer with the meter delivers every time. It calls for a genuine change on one project in ten and ordinary payment on nine in ten under the common draw. Net combined gain is $0.40$. Without that meter the best operating gain is only $0.48$ before the common bill, so the project would not go ahead. Keeping a payment method available can create **more actual changes than the founders would otherwise buy** while making the large majority of projects ordinary.

These are comparisons conditional on retaining the right to reconsider installation and the last local choice. Losing either right must be priced against its benefits in 330–336. A moderately smaller change probability and a small ordinary overpayment make reading avoidance and delivery strict for $0<d<1.3$ and $\ell>1.6$ away from the funding boundaries. An upstream side that can choose which public reading to disclose before either application, or a creditor able to collect even when a district declines, changes the imitation argument. Similar issues arise when only one district has cheap information. The common price in (5) pays for the possibility of escaping **either** assigned role.
