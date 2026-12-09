# Can one negotiated goal handle every plant?

Suppose the parties must choose a preference before they learn which production conditions will prevail. They both learn the state before operating the site. Their agreement covers quantifiable **final products**. The agreed utility does not have a separate weight entry for every named weather condition, local manager or address. This poses a common problem for teaching. Enough concern to supply a second project in a productive year can make an unusually large blue output from taking control too appealing in a lean year.

## A finite test for a single concave bonus

At release the founders know a finite law over [last-shift plants](290-what-would-red-still-choose-after-the-last-lesson.md). Index their outcomes and costs by $i$. Earlier prices are fixed across states and absorbed into the origin. Red can take one utility $r+F(y)$ with $F(0)=0$ weakly increasing, concave and of slope at most $M$. Blue remains unchanged. For each state specify a desired peaceful routing $h_i\le t_i\le T_i$. Write $y_i=b_i+t_i$, $r_i=a_i-C_i(t_i)$, and $m_i=C_i'(t_i)$. For now, agreement is selected on equality at the last decision.

Let $v_1<\dots<v_k$ be the distinct $y_i$, all positive because $y_i\ge V_i>0$. A single goal supports all the targets **if and only if** there exist weights $w_j\ge0$ with $\sum_j w_j\le M$ satisfying
\[
\begin{aligned}
 \sum_{v_j\ge y_i} w_j &\ge m_i &&\text{when }t_i>h_i,\\
 \sum_{v_j>y_i} w_j &\le m_i &&\text{when }t_i<T_i,\\
 \sum_j w_j\big[\min(y_i,v_j)-(1-s_i)\min(Z_i,v_j)\big]
                  &\ge U_i-r_i &&\text{for all }i .
\end{aligned}                                                     \tag{1}
\]
The desired goal can then use $F(y)=\sum_j w_j\min(y,v_j)$.

**Proof.** Given any successful concave bonus, linearly interpolate it through the origin and its target values and make it constant above the largest target. Concavity and monotonicity put this replacement weakly below the original everywhere with exact equality at each target. It therefore weakly reduces the value of *every* alternative, including any output lottery in a contest. It preserves the slope bound. Its successive drops in slope are the nonnegative weights above. For this piecewise linear function the first two tests are exactly the left and right derivative tests for maximizing the strictly concave peaceful objective. They apply on the indicated feasible sides only. The third test compares the target against the actual control lottery. This proves necessity and sufficiency. $\square$

The interpolation step also works with arbitrary additional lotteries over material outcomes. If they have finite support or known truncated expectations, add their corresponding linear incentive inequalities. With several initial contracts on different inventories, target levels must be expressed in the common **total** output units, including accrued shipments, before interpolating. Conditional references to a separately verifiable state would enlarge the preference language. Observing the state as a fact about production already enters the choices under (1).

For two distinct interior targets $y_1<y_2$, all spare slope can be attached to the first cap. It improves the first contest comparison, helps the second and preserves the right and left derivative tests. Write $w=w_2$, $w_1=M-w$. Necessarily $M\ge m_1\ge w\ge m_2$. With $Q_i(y)=y-(1-s_i)\min(y,Z_i)$ the two margins reduce to
\[
 r_1-U_1+M Q_1(y_1)-(1-s_1)[\min(Z_1,y_2)-y_1]_+w ,
\]
\[
 r_2-U_2+M Q_2(y_1)+
             [Q_2(y_2)-Q_2(y_1)]w .
\]
In fact the second is strictly positive at $w\ge m_2$ because that added last cap alone suffices at its own discretionary target and the earlier cap can only help. The first is maximized at $w=m_2$. The second project therefore places a **minimum** continuing value on blue shipments above the first target, even in states where the student would otherwise prefer to saturate the first project.

## How much ability opens a real sale?

There are two equally probable plants. Blue must release the process **before** learning which has survived commissioning. Use one indivisible lesson, no spendable advance and the following late data.

| Plant | $a$ | $b$ | $Z$ | $s$ | $U$ | $V$ | $h$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 18 | 3 | 20 | 3/4 | 15 | 5 | 2 |
| 2 | 18 | 17 | 24 | 1/3 | 8 | 16 | 0 |

Both use $C(t)=t+t^2/2$ and $T=4$. Think of the second plant as a second source of ordinary blue work which also retains more of its own operating ability. The states have different material capacity and different recovery losses, $1$ and $11$. The large separation is chosen to put the teacher's second order beyond its best first-plant windfall. The pattern persists with small changes when the comparisons are strict.

Old service gives $A=9,B=13$ with no pre-release contest worth more to either party. Blue spends $0.1$ to teach and Red pays $0.5$ including one edit. Both are risk neutral in their own output before release. Blue needs expected raw output $13.1$. Fixed Red would contest at the first plant and deliver no extra at the second, giving Blue just $11$ in expectation. No early money or independent enforcement is available in this comparison. After teaching, both see the plant and either can contest as usual.

For a deterministic final policy any accepted offer must settle in **both** states. Contest in the first plus the highest second output would average $(5+21)/2=13$. Contest in the second is even less attractive to Blue. Thus $t_1+t_2\ge6.2$. The least costly physical pair satisfying entry is $3.1,3.1$ by strict convexity. It yields Red $9.595$ net. With two independently identifiable goals a cap of slope $4.1$ at each state's own target implements both. A **single** concave bonus of that slope would have to be linear all the way to $20.1$ to elicit $3.1$ at the second plant. Then Red prefers the first plant's lottery by $0.395$.

Three quantitative questions have different answers.

1. **When can a concave agreement first be signed?** The smallest bound is $M=4.1+0.395/8.05$, about $4.14907$. It calls for more delivery in the first plant than the second.
2. **When does it attain the least expensive deterministic pair?** At $M=4.1+0.395/4.575$, about $4.18634$. Above this bound there is slack in the contest comparison at the equal pair.
3. **Can the founders instead change what the bonus describes?** At $M=4.1$ an increasing goal with two separated uses for blue clips attains the equal pair without a state label. It puts no marginal value on a middle interval. Concavity is consequential.

### Proof of the two ability cutoffs

No feasible $t_i$ above $h_i$ can exceed $M-1$, so $M<4.1$ falls short of Blue's required sum. Write $M=4.1+x$ for $0\le x<0.1$. Any potentially successful pair has both quantities strictly interior, above $3$ and at most $3.1+x$. Concavity forces $t_1\ge t_2$ since $y_1<y_2$. For fixed $t_1$ take the smallest eligible $t_2=6.2-t_1$. A larger $t_2$ only increases the required second slope and cannot improve the first margin, since $y_2\ge20=Z_1$. Write $t_1=3.1+d$, $t_2=3.1-d$, $0\le d\le x$.

Using $w=m_2$ in (1), Red's best attainable first-plant margin is
\[
    P(d,x)=-0.395+4.575x+3.475d+0.75xd-0.75d^2.                 \tag{2}
\]
It strictly increases in $d$ on the given interval. At $d=x$ it is $-0.395+8.05x$. At $d=0$ it is $-0.395+4.575x$. These give the two cutoffs, and feasibility persists at larger bounds by retaining the same goal. At intermediate bounds use the least $d$ with $P(d,x)\ge0$. It gives Red $9.595-d^2/2>9$ and Blue exactly $13$ net. With the acceptance convention this is the highest deterministic proposer return, since a larger dispersion or extra uncompensated delivery costs Red more. A nonzero chance of contest at an indifferent plant cannot allow *earlier* entry. For any such lottery, taking its best peaceful replies everywhere weakly increases Blue's output, which still requires at least the sum above. Within-state peaceful replies are unique.

An increase of $M$ from $4.1$ to $4.2$ bought by Red from separate earlier work is worth any cost below $0.595$ against the stated no-sale fallback if the other ways to arrange the transfer are unavailable. The teacher must be able to verify the expanded installation as part of release. If an ordinary controller can implement the same contingent deliveries, the comparison is instead with its actual cost and reliability.

### Two cheaper changes to the setting

A single increasing two-project goal is
\[
 F(y)=4.1\min(y,6.1)+4.1\min\{(y-17)_+,3.1\}.
\]
It values the start of one project and then the steps needed to finish another after sufficient material has accumulated. On each plant's feasible peaceful interval the incremental reward gives that plant's $3.1$ target. In the first, $F(20)=37.31$ and the actual contest margin is $10.7775$. In the second, $F(24)=37.72$ and the margin is $2.095+37.72/3$. Both are strict. A teacher who values all output can accept such a negotiated shape when the material bargain compensates it. The special ingredient is the agreed gap in Red's marginal valuation, which the installer has to represent correctly. The founders pay for this wider language if its extra cost is less than the gain over their best available alternative.

Or keep concavity and $M=4.1$, and give Red $0.06$ of initial payment stock. In units net of that early shipment the targets $t_1=3.10,t_2=2.98$ have required tail slope $3.98$ and $y_2=19.98$. Set $w_1=0.12,w_2=3.98$. The first margin is $13.8525-(3.98)(19.98-6.1)/4=0.0419$ and the second is positive. Blue receives $13.1$ before teaching costs. Red receives $18-(7.905+7.4202)/2-0.06-0.5=9.7774$. This is an attainable repair. An investment that makes ordinary advance stock available can complement a real preference change.

The restrictions tested here are a single objective over material output, ex ante acceptance and the student's inability to promise arbitrary future actions. A state-dependent authority, a new instrument that can allocate the whole plant by lottery and a customer that learns the state *before* consenting need separate financing and response tests.
