# A worker who can ask for restitution

The incoming worker might control the replacement. Give it the proposal right with probability $1-\alpha$ at the reset appointment in 743, before surveying, with the price payable in either direction. The owner proposes otherwise. The job proposal right still goes to the worker with probability $p$ after a find if the owner refrains from preemption. These draws are independent. Accept at equality. Keep the same agreement scope and public information. Provide bounded working balances sufficient for every difference in continuation values and current worker profits used in a replacement. A worker can request compensation from the operating reserve. Even if replenished at the next site it is valuable product today.

## Who can preserve the incentive to negotiate?

Write

$$
  b(t)=pt/(\beta\eta),\qquad
  J(a)=D(a)+pa/\eta,\qquad
  K(t,a)=D(t)-r b(t)-J(a)
$$

using $r=1-\beta$. Positive survey effort in some public equilibrium is possible exactly when there are thresholds $0\le a<t\le M$ with

$$
 \begin{aligned}
     pt&\le h,\qquad K(t,a)\ge0,\\
 \alpha\{b(t)+S(t)-S(a)-f\}&\le(1-\alpha)K(t,a).
 \end{aligned}                                                    \tag{349}
$$

At $\alpha=1$ this gives (348). At $\alpha=0$ the reset restriction disappears entirely, even for free erasure of the record, since $a=0$ is then the best witness. This gives exactly the positive-entry portion of (325). Any positive $D(t)$ qualifying with some $a$ in (349) can be attained as a normalized owner value before the reset draw. The assertion for intermediate proposal probabilities concerns **entry**. It requires no claim about a general maximum value. Agreement by a fresh worker and a willing owner can take place while preserving the full cost of preemption in expected product. A transition involving no physical destruction can still be expensive for the party who initiates a unilateral change.

**Proof.** With worker proposal rights any gain from a switch over the expense goes to the worker, leaving the owner's $U_i$. At the previous date the relevant owner values thus satisfy

$$
         V_i=U_i+\alpha[W-f-S_i-U_i]_+ .                          \tag{350}
$$

Use this in place of (346). As in 743 put $X=\sup V_i$, $Y=\inf V_i$. Positive search requires $X>Y$ since otherwise every label has threshold zero. Put $d=X-Y$. Take limiting thresholds $t,a$ on sequences approaching these extremes, all measured **before** the proposal draw. If $X=\sup U_i$ use a sequence with $U_i\to X$, which also has $V_i\to X$. Then

$$
  b(t)\le d,\quad pt\le h,\quad
  r X\le D(t),\quad rY\ge J(a).
$$

In particular $t>a$ by monotonicity of $J$ and $K(t,a)\ge0$. Also

$$
  Y\ge (1-\alpha)(J(a)+\beta Y)+
                  \alpha[X+S(t)-f-S(a)]
$$

since $W\ge X+S(t)$. Thus

$$
  \alpha[d+S(t)-S(a)-f]\le (1-\alpha)[rX-r d-J(a)].
$$

Substitute the first bounds to obtain (349).
If $X>\sup U_i$, the upper sequence must eventually favor an actual switch. Use (350) at **both** extremes. The switch term is available at every label as a lower bound, whether or not desired. On subtraction $W-f$ cancels, giving

$$
    d\le (1-\alpha)[D(t)+\beta d-J(a)]+\alpha[S(a)-S(t)].
$$

Since $S(a)\le pa\le\beta\eta d<d$ this is impossible at $\alpha=1$. Otherwise $D(t)\ge r d+J(a)$, so $t>a$ and $K(t,a)\ge0$. Rearranging gives even (349) with zero $f$, using $d\ge b(t)$ once more. This case allows the high-value inheritance itself to benefit from a switch. No identity of inherited and operating suprema was assumed.

**Implementation.** For a pair passing (349) put $X=D(t)/r$. Choose

$$
  Y=\max\left\{\frac{J(a)}r,\
       \frac{(1-\alpha)J(a)+\alpha[X+S(t)-S(a)-f]}
            {1-(1-\alpha)\beta}\right\}.
$$

By (349) both terms are at most $X-b(t)$. Use the same signal transitions as in 743 with these values. As before $U_{\rm high}=X$, $U_{\rm low}=J(a)+\beta Y\le Y$ and $W=X+S(t)$. At the low label, if the replacement offers a strict joint gain, use it. An owner proposer charges $S(t)-S(a)$ and a worker proposer demands $X-f-U_{\rm low}$ from the owner, which can be negative. The respondent accepts. Otherwise keep. This gives exactly (350) by the definition of $Y$, including at $\alpha=0$. A worker whose demands meet those terms strictly wants to survey after switching to $t$, even if its receipt for changing the label was large. In every case operating the label following a declined reset remains credible.
