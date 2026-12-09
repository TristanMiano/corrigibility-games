# When ordinary competition starts a market for change

The new customer considers what it will cost to keep a goal useful **after the first order**. A competitive market for ordinary operation can leave more of the next job's surplus in its hands. At one boundary this induces the first agreed changes in a district where a weak ordinary alternative would leave everyone with their initial goals.

## A one-dimensional equilibrium, including price responses

Use [the product market](309-what-would-a-verifier-or-ordinary-operator-be-selling.md) and [the two tenders](310-who-enters-when-both-can-do-the-job.md). Quote monetary quantities including $G,k,m,W_i$ in units of the maximum reservation cost $C$. For example the plant with $G=2$ physical units has normalized $G=1$ at $C=2$. Let
\[
 0<G\le1,\qquad a=G-c_V\in(0,1),\qquad t=G-c_D\in(0,1).
\]
Here $a,t$ refer to execution scores before individual installation and upkeep expenses. The symbol $t$ is now the ordinary operator's normalized score. Write $R(x)=\mathcal R_t(x)$ from (4) of note 310. Independent, uniform booking costs are drawn afresh on $[0,1]$. Incumbents have a compatible existing order with probability $\tau$, a property of the remaining customer pool. With no such order they solicit the same two services as a new site.

Define for tentative continuation advantage $\theta$ and $i=0,1$
\[
\begin{split}
 d_i&=\theta-k(1-i),\qquad x_i=[a+\min(d_i,0)]_+,\qquad
 E=[G+\min(\theta,0)]_+,\\
 R_0&=R(x_0),\qquad R_1=\tau E+(1-\tau)R(x_1),\\
 B(\theta)&=[\theta]_+-[\theta-k]_+ + R_1-R_0 .
\end{split}                                                       \tag{1}
\]
In a compatible market V has no better assurance to sell. D can take the actual job when it covers its price, but the old option protects the holder's payoff $E$. In a fresh market use the endogenous $p,q$ and price competition from (2) of note 310. The gross benefit of certification may be smaller than its execution cost. That crew then stays out.

**Stationary equilibrium test.** The value differences and active markets are exactly the roots
\[
 H(\theta)=\beta B(\theta)-m-\theta=0,\qquad
 W_0=\frac{[\theta-k]_++R_0}{1-\beta},\qquad W_1=W_0+B(\theta).    \tag{2}
\]
Conditional on each root use the actual booking probabilities and ordered services. The one-date derivation in note 309 makes (2) necessary. Conversely at a root every supplier has its cutoff best response, all tenders execute at the stated prices, and the producer's comparisons before and after activation use the correct continuation. Even the original Red looking ahead to its changed successor can use these continuation differences because all chosen routes keep the customer's net receipt fixed. Bounded discounting then covers future deviations. Status and opportunities are public, future business depends only on that status, and every new supplier is short lived. The conclusion is about these stationary, state-dependent choices. There is at least one root by continuity and boundedness of $B$. Bid ties can affect installed shares while leaving (2) intact.

### A range where the buyer has a unique continuation value

For
\[
                    t\le 1/2,\qquad \beta<1-t^2                 \tag{3}
\]
the root is unique. Indeed on $0\le x\le t$ the derivative of $R$ lies between zero and $2t^2(1-t)/(1-t^2)^3\le16/27$. On $t\le x\le1$ it lies between $-t^2/(1-t^2)$ and $t^2/(1+t)^2$. In (1), for $\theta<0$ the derivative of $R_1$ is at most one, and for $\theta>0$ this term is constant while the preparation advantage rises at most one for one. Subtracting $R_0$ thus gives $B'\le1/(1-t^2)$ wherever differentiable. All pieces join continuously. This proves strict decrease of $H$. If $a\le(1+t^2)/2$, $R$ has no decreasing part on the relevant interval and any $\beta<1$ suffices for $t\le1/2$.

Define three thresholds, using (1) to evaluate $B$ at the indicated arguments,
\[
\begin{aligned}
 M_{\rm sale}&=\beta B(k-a)-(k-a),\\
 M_{\rm keep}&=\beta[\tau G+(1-\tau)R(a)-R([a-k]_+)],\\
 M_{\rm prep}&=\beta\tau[G-R(a)]-(1-\beta)k.                     \tag{4}
\end{aligned}
\]
In this uniqueness range the following implications are exact off equality.

* **First market.** If $m<M_{\rm sale}$, a new producer receives an active V offer with positive probability, including a positive chance of V being the only crew. This follows from $\theta>k-a$ and hence $x_0>0$. Above that upkeep cost the verifier cannot profitably book for a new site.
* **Voluntary retention.** If $m<M_{\rm keep}$, a changed producer keeps the goal even when an ordinary operator or independent production would suffice this season. Above it the holder cancels in those cases. A securely available familiar customer or a winning renewal can still induce retention.
* **Adoption in anticipation.** If $m<M_{\rm prep}$, new producers prepare the evaluator even on seasons when no customer requires it. Above that cost an ordinary assignment or no job leaves an original producer unchanged.

These are the signs of $H$ at $k-a,0,k$ respectively. At equality the equipment choice with zero net advantage has multiple best replies where applicable. The signs may make an entire region empty for nonnegative $m$. In particular high one-off cost can leave a continuing population of willing holders without a viable new-installation market. Each threshold weakly rises with compatibility $\tau$, since $E\ge R(x_1)$. A returning customer can protect the producer from monopoly prices. Producing a compatible archive deliberately would require paying for it, obtaining counterpart consent and anticipating any subsequent price changes.

## Who changes, and who actually keeps it?

Write $A(x)$ for the verification assignment probability at $(x,t)$ from note 310. Use D on equal scores. Let $\alpha$ be the probability of a new active goal starting from zero, and $\sigma$ the probability a live holder still chooses it at season end, both before mortality. Off equipment indifferences,
\[
\begin{aligned}
 \alpha_{\rm agreed}&=A(x_0),&
 \alpha&=\begin{cases}1&\theta>k,\\ A(x_0)&\theta<k,\end{cases}\\
 \sigma&=\begin{cases}
 1,&\theta>0,\\
 (1-\tau) A(x_1)+\tau{\bf1}_{E>0}[1-(t-E)_+],&\theta<0 .
 \end{cases}                                                     \tag{5}
\end{aligned}
\]
With a compatible old buyer the operating crew earns a positive margin only to the extent $t>E$, entering with probability $(t-E)_+$. At a worthless direct option take the local fallback when D is absent. The commissioning count $\alpha_{\rm agreed}$ records a new change as part of a verified deal. When $\theta>k$ the installation would also have been chosen without that order. A stricter measure of **induced** change counts the verified sales only when $\theta<k$. At $\theta>0$, persistence includes active holders who hire a different decision maker. At $\theta<0$ every retained interest is backed by a current operating opportunity in this menu.

With $G=1$, $a=0.7$, $t=0.4$, $k=0.25$, $\beta=0.65$, $\tau=0.2$, the three upkeep cutoffs are approximately $0.52899, 0.12559, 0.03772$. Solving (2) gives the following conditional probabilities, rounded.

| Upkeep $m$ | $\theta$ | Agreed first change | All first changes | Holder retains | Original discounted gain $W_0$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.02 | 0.268 | 0.643 | 1 | 1 | 0.156 |
| 0.08 | 0.123 | 0.492 | 0.492 | 1 | 0.114 |
| 0.20 | −0.079 | 0.180 | 0.180 | 0.639 | 0.083 |
| 0.40 | −0.295 | 0.059 | 0.059 | 0.433 | 0.016 |
| 0.60 | −0.536 | 0 | 0 | 0.250 | 0 |

At $m=0.08$ a basic producer commissions a change only to secure trade, while a changed producer willingly pays for it even when the season has no immediate use for it. At $0.20$ the original motive survives for some buyers but the holder often prefers to withdraw. At $0.60$ a legacy holder can still serve some orders. Without a source of new holders that fact alone carries little population weight.

## A conventional rival can open the first market

Take $\tau=0$, $0<k<a$ and vary $t$ in $(0,k)$ within (3). The first threshold simplifies to
\[
             M_{\rm sale}=a-k+\beta\,\mathcal R_t(k).
\]
For $0<t<k<1$, the derivative of $\mathcal R_t(k)$ in $t$ is
\[
             \frac{2t(1-k)[k-(2-k)t^2]}{(1-t^2)^3}>0.
\]
Hence a reduction in the operating crew's execution cost can strictly increase the maximum upkeep supporting entry for verified changes. At the boundary the **initial** buyer gets no bidding surplus. The **returning** buyer is worth competing for. The possibility of protecting its next order against the verifier's price makes the first change worth more and allows a new verifier to recover its cost.

For $a=0.6$, $k=0.45$, $m=0.152$, $G=1$, $\beta=0.7$, change $t$ from $0.05$ to $0.45$. The threshold rises from $0.15043$ to $0.18034$. Previously basic producers obtained zero verification. With the stronger ordinary rival, $\theta\approx-0.1200$, $x_0\approx0.0300$, a new negotiated change occurs with probability $0.00909$, and about $34.8\%$ of current holders renew. The mechanism is small in this example. Ordinary service becomes much more available too, rising from $0.05$ to about $0.4495$ of new producers. Above $t=k$ the derivative formula changes. Even within this example, at $t=0.50$ first changes recede to $0.00879$ and renewal to $0.2074$. A high-value conventional assignment takes the contested customer.

The entry threshold is strict in the parameters. The size of the new market near it depends on how many crews have low opportunity costs. Much of the new certification occurs when only one crew appears, at a price taking the buyer to indifference. The solution presumes actual trade on that tie. A small margin left to the buyer and compensation to a strictly participating partner deserve their own check. The next issue is whether a producer can influence the bidding by discarding its old claim even earlier.
