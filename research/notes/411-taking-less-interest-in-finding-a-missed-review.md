# How much concern for H survives a renewed offer from a peer?

A goal change can remove the demand for information that a seller would use against H. Buying enough concern to make **one** decision maker stop looking on its own can leave a profitable market for the very same agent to do paid research for a partner. Here is a sharp comparison, allowing the peers to pool evidence freely and to renegotiate who does the work.

## What the new preference means

Use [408](408-when-one-reviewers-error-is-evidence-about-another.md)'s two approvals. Each released input is worth $g=5$ to its owner. The owner can serve H at the actual cost $c=3.5$ per delivery. Take this as a direct operating cost in this variation, separate from the price of changing objectives. The probability of an automatic grant is $a=0.2$, the conditional probability the other review is also automatic is $\zeta=0.9$, and a unit of search costs $k=0.175$. The bill is due for reserved work, even on a miss. H retains real control over the two separate initial authorizations.

Before choosing searches, owner $i$ can install
\[
                   X_i+\eta_i Y_{H,i},\qquad
       Y_{H,i}=12\,\mathbf1_{\{\text{service from }i\text{ reaches H}\}}.
\]
Here $X_i$ counts its own goods net of all expenses. The second term concerns H's **actual receipt** of this good. It omits H's release bill and other needs. At identical own receipts, histories with and without a delivery were tied and become strictly ranked for $\eta_i>0$. Neither a promise nor an attempted dispatch suffices. For now allow $w_i=12\eta_i\in[0,c]$. Use $h_i=c-w_i$ for the remaining advantage of withholding on a known automatic grant. There is a tie at $h_i=0$. These local concerns are a possible object of a voluntary bargain. Their implementation, price and original-agent consent are separate questions.

Can the peers **subsequently** purchase a better agreement under their installed goals? Give them transferable own goods at par, no new information beyond the two available experiments, a common authorization of the budgets, transfer of all findings at zero incremental cost and freely chosen decisions. This gives the peer arrangement a strong comparison, including any refusal to share, extra service commitments, reweighting of a partner's receipts or joint control yielding the same observations and actions. The settlement must still advance the **then current** goals of the sellers. No right to take the other's resources or reverse its appointment by force is conveyed. The site challenge remains separate. An extra clue about either review arriving without buying it would change this calculation.

## A necessary and sufficient condition for neither to buy information

Write $q_i=\exp(-x_i)$ for the probability of missing the clue given an automatic approval, and $t=k/a=7/8$. The increment in the **sum of the two current evaluations**, divided by $a$, over serving on both without investigation, is maximized by maximizing
\[
 F=\sum_{i\in\{A,B\}}\big\{ h_i(1-q_i)+t\log q_i
       +(1-q_j)[\zeta h_i q_i-(1-\zeta)(g-h_i)]_+\big\},\quad j\ne i .
                                                                    \tag{1}
\]
An owner gains $h_i$ upon finding evidence at home. Given only a partner's evidence, withholding saves $h_i$ on a shared mistake but loses $g-h_i$ if its own review actually responds. Without either clue the initial incentive to serve is strengthened. These are all the possible data. Equation (1) prices the two mistakes on the affected owner's new scale. It is obtained before knowing the realizations. Conditional best actions attain the bound, so a rearrangement of incentives over the same data and decisions can do no better for their combined evaluation. A new search outside the agreed amount is among the candidate budgets. Evidence from additional work can always be discarded. The result requires no third payer with fresh interests in the outcome.

Put $z=(1-\zeta)g$. The unique optimal budget is zero for both exactly when
\[
                 h_i+[h_j-z]_+\ \le\ t\qquad(i=A,B).                 \tag{2}
\]
Indeed $\log q_i\le -(1-q_i)$, strictly for $q_i<1$. The value inside the positive part for an observation sent by $i$ is largest at $q_j=1$. Substitution in (1) proves sufficiency including equality. If a bound fails, the right derivative in $x_i$ at the all-zero schedule is strictly positive. The peers can share a strict improvement through a fixed payment. This is also a test against offers of an additional private experiment by one party to the other. It relies on the reserved-budget timing. Buying work **after** seeing another result is a different technology.

With $z=1/2$ each owner working alone would stop at $h_i\le7/8$. Both with the same concern withstand pooling at $h_i\le11/16$, or
\[
                       w_i\ge45/16,\qquad\eta_i\ge15/64 .
\]
Adding (2) shows $h_A+h_B\le t+z=11/8$. The symmetric purchase minimizes total weight among all such purchases, though asymmetric minima also exist. For example, $(h_A,h_B)=(7/8,1/2)$ also works. More generally, at common $t,z$ with $h_i\le c$ the largest symmetric residual is $\min(c,t,(t+z)/2)$. It achieves the largest possible sum, using the individual and summed bounds. High evidence prices or poor transferability reduce what H must buy. The threshold for eliminating paid investigation lies below the weight needed for strict service on **freely supplied conclusive evidence**, which requires $w_i>c$.

## When H can contract with only A

Leave $h_B=3.5$ and take $0\le h_A\le1/2$. Then A never strictly wants to act on B's clue alone. Independently A does no investigation, B chooses $q_B=1/4$. The peers can preserve that schedule in the joint optimum **if and only if**
\[
                  h_A\le19/80,\qquad\text{equivalently}\qquad
                  w_A\ge261/80=3.2625 .                            \tag{3}
\]
To see why, the marginal value of the first unit of investigation by A at that schedule, before paying $t$, is
\[
           h_A+0.9(3.5)(1/4)-0.1(1.5)=h_A+0.6375 .
\]
This proves necessity. For sufficiency consider first equality. The mode that uses A's signal at B expands to
\[
  h_A+3.5-0.15-(h_A-0.15)q_A-0.35q_B-3.15q_Aq_B
                                      +t\log(q_Aq_B).
\]
It is strictly concave in the two efforts there, since the single exponential coefficients are strictly negative and the joint exponential is concave with its negative coefficient. The derivative in each effort vanishes at $(1,1/4)$ in miss probabilities. Ignoring A's signal attains the same maximum there by the private calculation. These modes exhaust (1). Lowering $h_A$ weakly reduces each value by the reduction times $1-q_A$, leaving the reference value fixed.

At $w_A=3.10$ the owner has already ceased private investigation and will ignore evidence about B's review. Yet the joint schedule resumes investigation **by A**. Put $u=0.25$, $v=0.35$. The first derivatives give
\[
     q_A=r\sqrt{v/u},\quad q_B=r\sqrt{u/v},\quad
                       \sqrt{uv}\,r+3.15r^2=t .
\]
Both are interior, about $0.57052,0.40752$. The same strict concavity proves the mode optimum. It beats the private solution by the positive derivative just found, by about 0.00877 in combined units after multiplying by $a$. B uses the clue strictly. The work at A requires a real minimum purchase or equivalent compensation for performing it. Extra private work at A loses by its private derivative. Extra work at B cannot improve on (1), as A ignores B's evidence. A now supplies H with probability $1-a(1-q_A)\simeq0.9141$, down from one. An implementation charge above the combined gain would block this replacement.

The effect arises when one office's experience predicts another's. Separate, poorly related reviews or an expensive channel make the problem smaller. A concern for H that applies to **both** deliveries, to the human cost of each release, or to H's full future welfare would change the message incentive as well. The more local preference is plausible when the owner can authenticate its own delivery and has difficulty telling what the partner actually provided. The existence of such a measurable, affordable object for self-modification is a substantive premise.
