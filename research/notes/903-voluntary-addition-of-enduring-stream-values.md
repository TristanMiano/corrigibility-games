# Voluntary addition of enduring stream values

Use [902](902-a-terminal-priority-for-each-future-date.md). Write $\langle P,V\rangle_\delta=\sum_k\delta^k p_k\cdot V_k$ with $V$ a bounded sequence of public adjustments. As in [840](840-each-holder-chooses-to-add-the-new-interest.md) use $I(v)$ and $X(v)$ maximizing $v\cdot x-hI$ and $X_A(v)$ maximizing $v\cdot x$ without input, keeping the selections there on ties. Write $(x,V)$ for prefixing one vector to a sequence.

## Values before and after a new meeting

Let

$$
\begin{aligned}
 V_k(P)&=\mathbb E X(W_k(P)),&
 \Pi(P)&=F(P)-\langle P,V(P)\rangle_\delta,\\
 Y(Q)&=(X(q_0),V(SQ)),&
 Y^-(P)&=(X_A(p_0),V(SP)).
\end{aligned}                                                     \tag{373}
$$

Here $V$ forecasts allocations before the next draw, and $Y$ includes a known current allocation after a given update. In (372), using for $Z$ the optimizing choices of $P$ yields

$$
 D(Z,P):=F(Z)-F(P)-\langle Z-P,V(P)\rangle_\delta\ge0.           \tag{374}
$$

A sufficient separation condition is $A>0$, $d\ge2$ and the distribution of $h_{t,0}$ puts zero mass on every affine line. If $z_k\ne p_k$, condition on all draws before $k$. The possible $h_{k,0}$ for which the two joint scores at that date are collinear lie on one line. Else the maximizing adjustment for $P$ loses strictly when applied to $Z$. Thus $D(Z,P)>0$ for every different pair. This argument does not require the dated weights at different horizons inside a single customer's profile to be independent.

Set $Q=P+H$ at a meeting with public profile $H$. Offer the real amendment to $Q$, input $I(q_0)$ and signed payment to the seller

$$
             s=\langle H,Y(Q)-Y^-(P)\rangle_\delta-hI(q_0).
                                                                  \tag{375}
$$

After simultaneous exchange, act for $Q$ and carry its restriction $SQ$ forward. On refusal use $X_A(p_0)$ and carry $SP$. This just pays the customer its reservation service. The bound on transfers in 902 applies. Assuming participation on indifference, these prescriptions reproduce $V$ by induction on dates. In particular at date $t$ the actual post-agreement weight on today's division is $W_t(P)$.

For private receipts, split the sum defining $F$ into present and future using $F(P)=\mathbb E_H[f(q_0)+\delta F(SQ)]$. Substitute (373), cancel public terms using $V(P)=\mathbb E_H Y(Q)$, and use $\mathbb E_H\langle H,Y^-(P)\rangle_\delta=0$ to get

$$
               \Pi(P)=\mathbb E_H[s+\delta\Pi(SQ)] .
$$

Indeed, even for unbounded profiles in (370), $\Pi$ is uniformly bounded. It is the expected discounted sum of visitor contributions to each maximizing allocation, less input costs, with absolute value at most $(RB+h)/(1-\delta)$. Hence it equals actual expected private receipts by iteration.

## Incentives and scope of the strictness

For any holder $P$, starting a future market with profile $Z$ in its place gives it exactly $F(P)-D(P,Z)$. This proves incentives to keep the **restriction** of each current criterion on independent review, including on the withdrawal path. At the meeting the gain from (375), evaluated using pre-change $P$, is

$$
        f(q_0)-q_0\cdot X_A(p_0) +\delta D(SQ,SP).               \tag{376}
$$

Indeed, conditional on the current customer, the seller gets $f(q_0)+\delta F(SQ)-\langle H,Y^-(P)\rangle_\delta$ after including private receipts. Withdrawal gives $A\|p_0\|+\delta F(SP)$. The first part of (376) is nonnegative by the independent feasible choice. The second is strictly positive under separation if the customer's interest extends even one date beyond today. This strictness can hold even when the issue of the present day does **not** matter to the customer.

Any alternative deal giving current $(x,I)$ and starting the next free opening with $Z$ loses at least

$$
        f(q_0)-(q_0\cdot x-hI)+\delta D(SQ,Z)                  \tag{377}
$$

after imposing the participation condition and counting the actual future behavior. Take expectations for lotteries. A current delegation can earn the full current surplus. Under separation, every optimum must deliver precisely $SQ$ at the next opening in this profile class. There is no analogous necessity for an amendment on the current dispatch alone. Any different representation of the same continuation or a binding policy spanning later dates must be compared on its actual implementation including later discretion.

These calculations verify best response at every profile at which the prescribed continuation is feasible. A deviation by a holder keeping control can be truncated, since its **own** criterion gives vanishing tail value on bounded public outputs and uniformly affordable trades, with summable private stocks. Decisions after changing hands use the actual new criterion. The attained $F(P)$ also proves ex ante optimality against every schedule in (372)'s class, for every starting criterion. Any remaining earlier evaluator $L$ would, if offered immediate restoration before a fresh draw, value the loss from entering as $P$ instead of $L$ at precisely $D(L,P)$. Its previous receipts are then sunk. This comparison can reverse the earlier vote favoring adoption with payment.

All of this is conditional on verified exchange, no pre-bid retaliation targeted to this draw, actual input and transfer capacity and a continuing menu closed under the shifts and additions used. The argument so far abstracts from physical limits on those operations. The next step is to identify settings meeting them.

## A weaker separation assumption

It suffices that no affine line carry **all** the probability of $h_{t,0}$. For any difference and any earlier draws the exceptional line in the proof of (374) then misses a set of positive probability. The nonnegative loss has strictly positive conditional mean. Thus even four directions equally distributed over $\{\pm e_1,\pm e_2\}$ suffice in two dimensions. There need be no density, and the price calculation in a finite calendar can use a finite tree. This weaker assumption still does not handle a single public dimension. Strictly curved private production costs allow a different proof there.
