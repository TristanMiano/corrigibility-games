# A terminal priority for each future date

What if old and new customers disagree even about **when** the same physical allocations matter? A development project might last longer than the controller's own private use for the product. A community's interest in a depot might instead fade more quickly as its members disperse. A claim on relief after the next lean season can peak at an intermediate horizon. An old preference about these outcomes can remain relevant arbitrarily long. We want to derive how much it is in the agent's interest to keep.

Use the signed divisions, adjustment, transfers and offer order of [827](827-new-partners-with-old-and-opposing-interests.md) and [839](839-counting-the-earlier-customers-through-their-payments.md). The controller values private output at discount $\delta\in(0,1)$. Allow public weights to be **dated**. At a given opening its terminal preferences over whole future paths are represented by

$$
 U_P(x,d)=\sum_{k\ge0}\delta^k(p_k\cdot x_k+d_k),
 \qquad P=(p_0,p_1,\ldots),
 \qquad \sum_{k\ge0}\delta^k\|p_k\|<\infty .                    \tag{370}
$$

Dates count forward from this opening. Bounded $x$, summable discounted private stocks and these weights suffice for finiteness, even on arbitrary feasible histories. Add date-specific common weights as in 839 to give each side of a division nonnegative weight. There is no technological requirement to **install** the whole sequence as a table. We first compare arbitrary admissible profiles as a mathematical upper bound and then look for small closed classes with finite descriptions.

For a given criterion $P$, next opening's ranking absent an intervention is $SP=(p_1,p_2,\ldots)$. Indeed (370) decomposes into the current summand plus $\delta U_{SP}$. This restriction preserves the ranking of continuations at a common past. **The shift is no amendment**, even if $p_0$ and $p_1$ are opposite. At the very same history, replacing $P$ with $Q\ne P$ does change the ordering on common outcomes. At one date of difference compare two interior adjustments with a small private-product difference at that date equal to minus the average public score difference, as in 839. One ranking is strictly reversed. This also works if the whole remaining utility at amendment is dated by absolute calendar.

## What a buyer wants

At each $t$ the new visitor observes and publicly exhibits a profile $H_t=(h_{t,0},h_{t,1},\ldots)$. Its use of a tool costs $h I_t$ in current private product and its payment is $s_t$, signed as in 839. In its own units it values the allocation from this appointment on by

$$
             \sum_{k\ge0}\delta^k h_{t,k}\cdot x_{t+k}.
                                                                  \tag{371}
$$

For example, a unit interest $u$ with survival or discount $\beta$ has $h_{t,k}=(\beta/\delta)^k u$. The use of $\delta$ in (371) is an accounting convention. Only relative values against the visitor's immediate private payment matter. Nobody can create more demand by changing the scale of their entire utility.

Take independent identically distributed profiles with mean zero at **each** horizon, independent of the incumbent. Suppose deterministic bounds $\|h_{t,k}\|\le b_k$ with $B=\sum_k\delta^k b_k<\infty$. Every withdrawal annuls current input, gives independent production at radius $A$, and leaves the incumbent to act for itself. The reservation response in equilibrium will be independent of the withdrawing profile. It can have high value to this particular customer. Transfer capacity $2RB+h$ each way suffices. Give each party this amount in private stock in addition to the contested depot, holding unused stock benefits fixed except for actual transfers. This can be the output of a separate local operation. Work reserves for inspecting and exchanging profiles are discussed below.

## Accounting lemma

For a known history through $t$ put

$$
        W_t(P)=p_t+\sum_{i=0}^t h_{i,t-i},\qquad
        F(P)=\mathbb E\sum_{t\ge0}\delta^t f(W_t(P)),
        \quad f(w)=A\|w\|+[(R-A)\|w\|-h]_+.                    \tag{372}
$$

With $P$ the initial criterion, $F(P)$ bounds its expected payoff above constant stocks for **every** schedule subject to (371) participation and zero expected outside service in each arriving visitor's evaluation. This includes every profile-independent withdrawal plan. Write $X^-_{i,k}$ for expected public adjustments $k$ dates after refusal at $i$. Multiply the customer's payment bound
$$
 \mathbb E_i(s_i+hI_i)
       \ \le\ \sum_k\delta^k h_{i,k}\cdot
                       (\mathbb E_i x_{i+k}-X^-_{i,k})
$$
by $\delta^i$ and add over dates, taking expectations. Here $\mathbb E_i$ conditions on the information at acceptance. Include nonvisits or rejected trades by giving them zero payment, zero cost and reservation service. The outside terms vanish. The coefficient of every $x_t$ after adding the initial public utility is exactly $\delta^t W_t(P)$. The total absolute contribution of the visitors to the adjusted output is bounded by $RB/(1-\delta)$. Maximizing separately at each production site proves the bound. As in (180) the sum of participation slack and lost production value measures the **exact gap**. This is an accounting comparison against feasible plans. It does not require any seller to care initially about aggregate utility.
