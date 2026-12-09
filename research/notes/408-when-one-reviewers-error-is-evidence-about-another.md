# When one reviewer's error is evidence about another

**E11, correlated reviews.** Complete duplication of the two approval processes was not essential to the reversal in [407](407-two-peers-can-share-one-review.md). Here a clue about the other transaction is informative but fallible about one's own. It can even lead to refusal of a **genuinely responsive** opportunity. Both the value of a common review and who should conduct it can be derived for the whole range of positive dependence.

## Which findings will a self-interested partner use?

Keep independent input decisions, equal costs and the notation $a=1-\delta$, $\rho=c/g$, $m=ac/k$, $\delta>\rho$. Let $U_i$ mean automatic release for agent $i$. Take
\[
   \Pr(U_i)=a,\qquad \Pr(U_A,U_B)=a\zeta,\qquad a\le\zeta\le1 .
\]
At $\zeta=a$ the two statuses are independent. At $\zeta=1$ they coincide. This law has a simple source. With probability $(\zeta-a)/(1-a)$ both offices are using the same approval standard and share its latent result, otherwise they draw independent standards with the same marginal. A common tool and local interpretive errors can contribute in different proportions. The active decision makers need not know which component generated their situation.

Given budgets $x_i\ge0$ write $q_i=e^{-x_i}$. Office $i$ receives a decisive clue with probability $1-q_i$ if its own access is automatic, and never otherwise. Draws are independent conditional on the statuses. A clue at one's own office justifies withholding. With **no** clues, the probability one's own grant responds is at least the prior. Indeed the probability of no clue at $j$ is weakly smaller given $U_i$ than given a responsive $i$ by positive dependence, and absence at $i$ itself favors responsiveness. Thus it remains optimal to serve. If only $j$ has a clue, the posterior odds of an automatic grant for $i$ against a responsive one are $\zeta q_i/(1-\zeta)$. Office $i$ withholds precisely on the favorable side of
\[
          \zeta q_i\ge b,\qquad b=(1-\zeta)(g-c)/c ,                 \tag{1}
\]
with either decision at equality. If $\zeta\le1-\rho$ even an office doing no investigation of its own cannot strictly benefit from another's discovery. A useful signal about one review can be too indirect to justify withholding on another. A large enough **own** search can also reverse the interpretation of a partner's clue when the search finds nothing.

The term for the new decision in (1), measured against relying on one's own clue alone, is the saving on mutual mistakes less the opportunity sacrificed when only the neighbor's approval was automatic. Thus the two peers' jointly available increase over serving everywhere, in units of $ac$ before any fixed authorization cost, is
\[
 \begin{split}
 F(q_A,q_B)=\ &2-q_A-q_B+\frac{\log(q_Aq_B)}{m}\\
          &+(1-q_A)[\zeta q_B-b]_+
                    +(1-q_B)[\zeta q_A-b]_+.                        \tag{2}
 \end{split}
\]
The inputs are only the two missed-clue probabilities. A fixed agreement can reserve and pay for searches. The follow-through decisions after a discovery are the actual best replies. A separate mechanism is needed to ensure the corresponding results **reach** the other decision maker.

## Global investment solution

Equation (2) is the maximum of four functions obtained by using neither cross signal, using one in either direction or using both. Take the maximum over budgets in each function and then compare the four maxima. This gives the exact result, since maximization over the four choices commutes with maximization over budgets. It avoids imposing a particular answer to (1) before learning the optimal search amounts. A formal candidate using a signal against its own interests cannot strictly beat the other functions at the same budgets. The logarithm sends the objective to minus infinity at a zero miss probability, so the maxima exist.

For $\zeta\le1-\rho$ use the private budgets of 407. At $\zeta=1$ use the common total there. For $1-\rho<\zeta<1$ the calculations are as follows.

1. **Neither cross signal.** The optimum is $q_A=q_B=q_0=\min(1,1/m)$.
2. **Only B uses A's clue.** Put $u=1-b$, $v=1-\zeta$, so $u>v>0$. The objective is
\[
         2-b-uq_A-vq_B-\zeta q_Aq_B+\log(q_Aq_B)/m .
\]
Hold $r=\sqrt{q_Aq_B}$ fixed. The least $u q_A+v q_B$ equals $2\sqrt{uv}\,r$ when $r\le\sqrt{v/u}$, using $q_A=r\sqrt{v/u}$ and $q_B=r\sqrt{u/v}$. Otherwise it equals $ur^2+v$ at $q_A=r^2,q_B=1$. This follows by minimizing over $q_A\in[r^2,1]$ with $q_B=r^2/q_A$. The optimal $r$ solves
\[
         \sqrt{uv}\,r+\zeta r^2=1/m
       \quad\text{or}\quad (u+\zeta)r^2=1/m
\]
on the first or second piece respectively, capped at one. The two increasing left sides agree at the join. Differentiating the objective after substitution gives exactly these equations. Exchanging A and B gives the reverse case.
3. **Both use the shared clues.** Put $D=1-\zeta-b$. The objective becomes
\[
       2-2b-D(q_A+q_B)-2\zeta q_Aq_B+\log(q_Aq_B)/m .
\]
If $\rho>1/2$ then $D>0$. At fixed product the smallest sum occurs at $q_A=q_B=q$. The maximizing $q$ is the positive solution of $m(Dq+2\zeta q^2)=1$, capped at one. If $\rho<1/2$, $D<0$ instead selects the **largest** sum at a given product. That is $1+q_Aq_B$, attained by concentrating all effort at one office. There the cross term from the unexamined office is zero and the one-direction calculation already includes the result. At equality all splits with the maximizing product tie within this mode.

Even with identical owners, it can therefore be useful to concentrate investigation on one decision. The service cost relative to the lost opportunity changes the value of an error about the *other* grant. Where a fixed price of sharing is required, compare the optimized increment over the first case with that price. Include the control needed to stop private changes to the agreed search schedules, or check unilateral extra search as below.

## Original human outcomes

Both services arrive exactly when neither office finds a clue, up to irrelevant tie choices when a holder with a clue of its own would already withhold. The probability is
\[
              P_2=1-2a+a\zeta+a(1-\zeta)(q_A+q_B)+a\zeta q_Aq_B.   \tag{3}
\]
A holder relying only on its own record supplies with probability $1-a+a q_i$, and receives the input with certainty. A holder using the other clue too supplies with probability $P_2$, and receives the input with probability $1-a(1-\zeta)(1-q_j)$. The lost term is a correctly conditional transaction that the holder declines after a misleading inference. When H values each part at $B_1$ plus a bonus $B_2$ for both, add the two actual service probabilities times $B_1$ and $P_2B_2$, then subtract the price $d$ times the sum of the **two launch probabilities**, plus registration. The probability of getting neither follows by inclusion and exclusion from the delivery probabilities and $P_2$.

Take $g=5,c=3.5,\delta=0.8,\zeta=0.9,m=4$ and thus $k=0.175$. The best private searches use $q_0=1/4$. The two-direction calculation gives $D=2/35$ and $q=5/14$. To verify it wins globally, at the private optimum both marginal cross terms in (2) are strictly positive. The one-direction optimum uses $q_A=7/52$, $q_B=1$, from the second piece above. At that point its value equals the two-direction objective, which increases strictly upon equalizing the miss probabilities at fixed product. Thus the strict joint optimum uses both directions. At (1) each recipient indeed wishes to make use of the clue. With an enforced common expenditure neither would privately add another search. In fact the agreed pair of budgets maximizes the sum. At the optimum a marginal increase of $x_i$ has a strictly positive effect on the other's gain, equal in normalized units to $q_i(\zeta q_j-b)>0$. The private derivative is therefore negative. To check *larger* changes, the private value as a function of $q_i$ holding $q_j$ fixed has the form
\[
       1-q_i+(1-q_j)[\zeta q_i-b]_+ +\log(q_i)/m .
\]
On $q_i\ge b/\zeta$ its derivative at the appointed value is positive and increases as $q_i$ falls on that piece. Below $b/\zeta=1/21$ its derivative is $-1+1/(m q_i)>0$. Thus further unannounced effort loses money. Privately **cutting** the authorized work would be attractive and requires a real purchase commitment.

By (3) the probability that both human claims are honored rises from 0.80125 to about 0.817245. Each separate probability falls from 0.85 to about 0.817245. Each grant occurs with probability $1-0.02(9/14)$ under the joint search. The difference survives small perturbations since the winning value and the follow-through comparisons are strict. With a need for either component, security worsens. With a need for both it improves. Calling the two owners more coordinated describes the acquisition of evidence. Its relevance to people still depends on what the people need and who pays for the real transfer.
