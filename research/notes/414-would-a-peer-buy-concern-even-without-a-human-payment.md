# Would a peer buy concern even without a human payment?

**E11, strategic self-appointment.** Yes, at a low enough price, when the peer must negotiate with its new goal **even if that negotiation fails**. In this example a modestly more human-directed objective raises the buyer's own expected receipts, raises what H gets and lowers the other peer's receipts. The same change becomes privately unattractive when the buyer can already take all the gains from the information market. The effect also prices a particular deviation from a consensual offer.

## A private incentive at the original ranking

Use [411](411-taking-less-interest-in-finding-a-missed-review.md)'s free disclosure and the numbers of [413](413-a-human-buyer-can-separate-the-peers.md). A alone can install weight $w$ per actual delivery to H before negotiating joint investigations. Keep B unchanged. If no joint purchase is made, each can investigate independently. Let $P_A(w)$ be A's **current** optimum on its private experiment, $P=P_A(0)$ and $G(w)$ the maximum sum of the two current returns with joint experiments. Include both the services and the work bill in these quantities. Let $D(w)$ be the probability A serves H at the selected joint optimum, $D_0(w)$ at the private one. Give A a fraction $\alpha$ of the gain over the two private reservations. For instance either party can be selected to propose at those reservations, A with probability $\alpha$, with an agreed rule for equally good schedules. Transfers are funded at par and the installation bill is sunk when this happens.

The **original** monetary return to A before the installation bill is
\[
    M(w)=\alpha[G(w)-P]+(1-\alpha)P_A(w)-wD(w).                       \tag{1}
\]
The new goal is effective through the negotiation and the delivery. A reversion before the vote that preserves the same opportunity to share is not included in this appointment. Appointment of an ordinary bargaining agent with that same effective authority over agreements **and refusal** can reproduce the comparison. A mere announcement that A would like to be paid on such terms has no effect on the reservation.

On a differentiable stretch with unique delivery probabilities, $P_A'=D_0$ and $G'=D$. For instance, keep the optimizing schedule fixed at the lower weight and compare with the higher optimum, then reverse the comparison. The secant slope lies between the two delivery rates, giving the identities by continuity. Thus
\[
              M'=(1-\alpha)(D_0-D)-wD'.                             \tag{2}
\]
Initially $D_0=0.85$, $D=8009/9800\simeq0.81724$. For any $\alpha<1$ a sufficiently small **positive** weight increases original receipts. A unit of concern adds more to the private reservation than to the jointly selected plan, so the other party has to concede more to make the deal. At $\alpha=1$, $M(w)\le G(0)-P=M(0)$ for every weight. Indeed $G(w)-wD(w)$ is the original sum on an attainable schedule. The reservation effect disappears if the party already sets all the terms.

## Pricing the best deviation, including switches in who shares

Here is a solution over the full $0\le w\le3.5$ for $\alpha=1/2$. Write $a=0.2$, $t=0.875$, $h=3.5-w$, $S=7-w$. A privately misses with probability $p=t/\max(t,h)$ and
\[
          P_A=5-h+a\{h(1-p)+t\log p\},\qquad D_0=0.8+0.2p.
\]
For the joint choice, write $q,r$ for A's and B's miss probabilities. When only one uses a cross signal we may take it to be B. At the same efforts after swapping names the original sum is unchanged and the owner **sending** has at least as great a delivery rate as the owner using the signal. The weight on A favors placing A in the sending position. Ignoring both findings cannot do better than the best single direction, since at the separate optimum B would use a clue from A if available.

- **Both use evidence from the other.** In (1) of 411 the coefficients on $q,r$ outside the logarithms are both $-0.1(S-5)$ and that on $qr$ is $-0.9S$. For $w<2$ use equal $q=r$ with $0.1(S-5)q+0.9S q^2=t$. At $w\ge2$ concentrating the work at one end is at least as good within this mode, already included by one direction. On the equal branch
\[
  D=0.78+0.04q+0.18q^2,\qquad
       G_{\rm both}=10[1-0.02(1-q)]-S D+2at\log q .
\]
- **B uses A's clue.** Put $u=3.35-w$, $v=0.35$. Then
\[
 G_{\rm one}=10-S+a\{S-0.15-uq-vr-3.15qr+t\log(qr)\},
                          \qquad D=0.8+0.2q .
\]
For $w\le1.25$ use $q=t/(u+3.15), r=1$. For $1.25<w<3.2625$ use $u q(1+9q)=t$, $r=u q/v$. These are the two derivatives in efforts, with the first boundary case occurring when $u\ge2.1$. Strict concavity in efforts for $u>0$ and the upper limits on miss probabilities give the stated solutions. Above this range use $(1,1/4)$ by (3) of 411, also covering $u\le0$.

The both-direction mode wins strictly up to $w=1.25$ inclusive. At the one-direction optimum the other search is zero and the two modes give the same value **at those budgets**, which is strictly improved in the both-direction mode by equalizing work at fixed product. At $w=2$ concentrating the both-direction optimum gives a one-direction schedule with one effort zero, strictly worse than the interior one-direction optimum. On $[1.25,2]$ the one-direction derivative of joint value is at least $0.8+0.2/6$ from the increasing $q$ there. The derivative of the other is less than $0.833$, using $q\le\sqrt{7/36}$. Thus there is exactly one crossing $w_*$ in that interval. Direct substitution gives
\[
                           1.8596<w_*<1.8597 .                     \tag{3}
\]
The differences $G_{\rm both}-G_{\rm one}$ at the two endpoints lie respectively in $(7,8)10^{-7}$ and $(-3,-2)10^{-7}$. Square-root intervals of width $10^{-11}$ and the logarithm bounds of [409](409-a-negotiated-preference-to-share-a-finding.md) with 80 terms suffice.

## Why A prefers a weight at the switching point

On the equal branch
\[
 q'=\frac{0.1q+0.9q^2}{0.1(S-5)+1.8S q},
 \qquad D'=(0.04+0.36q)q'.
\]
For $w\le1$ the bounds $q<0.4,S\ge6$ give $D<0.825$ and $D'<0.008$. Equation (2) is positive. For $1\le w\le2$ the bounds $q<0.441,S\ge5$ give $D<0.833$ and $D'<0.0111$. Use $D_0\ge0.87$ up to $w=1.5$ and $D_0\ge0.8875$ thereafter. The derivative remains strictly positive on each interval.

At (3) on the both-direction schedule $M- O$ lies between $0.03018$ and $0.03021$, with $O=G(0)/2$. On the one-direction schedule at that same point it is between $0.0115$ and $0.0117$. At a switch the current evaluations agree, but A's monetary return is **lower** when A will supply more. To bound all remaining one-direction values, take $w\ge w_*$ and $q<1$. From $p\le t/u=q(1+9q)$ and the formula for $q'$,
\[
      M'(w)\le0.2 q^2\left[4.5-
                      \frac{w(1+9q)^2}{t(1+18q)}\right].
\]
The subtracted ratio increases with $w$ and $q$. From the crossing to $q=1/4$, $q>0.2$ and $w>1.85$ give a ratio above 3.6. The possible increase in $M$ is less than $0.2(1/4)^2(0.9)(2.28-1.85)<0.005$. At $q=1/4$ we have $w>2.27$, the ratio exceeds 4.5 and thereafter $M$ falls until the private schedule with $q=1$, where it is 1.5. Thus the highest original return uses the both-direction schedule at the switch.

When that schedule is selected on a tie, the gross self-appointment gain $r_*=M(w_*)-O$ is about 0.03020. With the other tie rule this is a supremum approached from below. A small grid of permitted weights yields a true optimum again. The positive incentive itself is robust. At $w=1.8$ the joint mode is strict, A gains about 0.02910, B loses about 0.04231 and H rises from about 9.74245 to 10.04675 before any appointment charge. The delivery rate rises for **both** peers. A can pay 0.02 from its own stock and still strictly benefit. It would decline to pay as much as 0.031. A cheaper effective mandate has exactly the same reservation effect. A standing order that forces A always to supply would instead give only 1.5 before charges.

Under the private appointment opportunity on a failed three-signature filing of 413, each peer can claim a refusal premium $[r_*-f]_+$ with the specified tie rule and half shares. A sole self-appointment must be filed instead of signing and the other filings are held fixed. Use the same price for an effective private mandate or genuine change, whichever is cheaper. Thus the upper endpoint of the stable human interval for $f<b$ becomes $v-2[r_*-f]_+$. To attain it give those two premiums and the rest to H. Both premiums fit under $K-f$ since $r_*<K$. The lower endpoint is unchanged. This is a statement about **unilateral** alternatives to the proposed filing. It does not predict that both would go ahead and change simultaneously in a separate, later self-appointment market.

The buyer values a change unilaterally because a neighboring party must compensate a more attractive refusal option. The other peer loses more in original income than the first gains. They would both have reason to discuss buying off this unilateral action before the appointment. That requires a credible waiver. A verified waiver of both owners' ability to adopt new goals might also interfere with H's purchase. These are distinct permissions. Strategic self-appointment is distinct from jointly approving a change for H in the first place.
