# Who enters when both can do the job?

Suppose the firm checking a real change gets better at its job. More producers can choose the change, yet **fewer** can have a working production partnership. A competing ordinary operator now has less reason to reserve a crew. Later, a sufficiently effective verifier can leave the producer with almost none of the gain. The size of each effect depends on which offers suppliers can make and when they have to commit resources.

## Entry before pricing

Take a single equipment decision in [the recurring market](309-what-would-a-verifier-or-ordinary-operator-be-selling.md). The producer's gross willingness to pay for verification is $e$ and for ordinary operation $G$. Include the optimal choice of its later goal in each value. An already usable alternative gives $a$ above the same local job, usually zero or $e$ for a compatible returning user. That option remains available after bids. Each mode is worth at most $G$ in this benchmark.

* A local verifier V and operator D can each reserve one qualified crew before the tenders open. The one-time opportunity costs $K_V,K_D$ are independent, privately drawn from continuous distributions $F_V,F_D$ on the nonnegative line. Reserving means turning down other orders or using time to prepare, even if another crew gets the job. Execution costs $c_V,c_D\ge0$ are public and incurred only on an actual assignment. Crews are drawn anew at every opportunity. Concentrated regional markets with one currently eligible team per method could have this structure. Other entry possibilities matter.
* The recipient announces which job is available, its conditions and who already has access. Each supplier sees the two execution costs and the public state. It knows its own booking cost before choosing simultaneously whether to reserve. Registration gives the right to quote. A qualified crew must show up before it sees the other decision. It can always decline a loss-making assignment.
* Use a public procurement clock. At a proposed surplus $x\ge a$ to the customer, a crew delivering gross value $w$ offers to work at price $w-x$. The competitive surplus rises until only one is willing. The last supplier charges the price at which it wins. A sole bidder charges $w-a$. The buyer can refuse and take its alternative at all times. Let it purchase at a tie, with a stated selection between equal final suppliers. Costs and willingness to pay are in the same foregone red work units. A crew wants work it can keep or sell for its own purpose, net of both kinds of costs. The payer has a sufficiently large earlier labor budget. No provider has a continuing stake in this producer in the first comparison.

Once booked, staying through the point where the work just covers execution cost is weakly optimal. Leaving earlier may forgo a positive margin, staying longer risks a negative one, and changing the withdrawal point does not improve the price upon winning against any given rival threshold. This resolves the bidding subgame for this institution. Alternative reservation prices chosen by the buyer and rival procurement rules are separate interventions.

## Observable implications of the tenders

Use the scores above the best existing alternative
\[
             v=[e-c_V-a]_+,\qquad d=[G-c_D-a]_+,\qquad l=\min(v,d).
\]
Let $p$ and $q$ be the probabilities of entry by V and D. A bidder's expected margin if it reserves is its score less the smaller score times the other party's entry probability. If both attend, precisely that smaller score is passed through to the buyer. In a zero-score tie with no booking cost assume no entry. The exact entry equations and buyer surplus are
\[
         p=F_V(v-lq),\quad q=F_D(d-lp),\qquad R=a+l p q.          \tag{1}
\]
The arguments are nonnegative. A crew pays its opportunity cost when that cost is below the displayed cutoff. Expected profit after paying it is the integral of the corresponding distribution function from zero to the cutoff. With bounded densities $f,h$, a sufficient uniqueness condition is $l^2\sup f\sup h<1$, by substitution and contraction. Larger densities can make one firm's expected presence deter the other.

For $v>d$ the verification sale probability is $p$, for $v<d$ it is $p(1-q)$. At equality add the specified share of $pq$ to the latter. Ordinary sales occupy the rest of $p+q-pq$. When a compatible outside order exists, a date without a winning supplier can still have a working partnership. When $a=e>0$ the verifier cannot provide any extra value, so $p=0$. D can bid for the remaining difference at positive margin, but the buyer receives exactly its secured alternative $a$. It may take a cheaper appointment and voluntarily erase the earlier goal, depending on how much upkeep costs.

In a new market these sale probabilities are also implementation probabilities when the relevant installer or appointee is reliable. On a renewal they price continued use of a credential or a different operator. Which holder actually retains an interest in Blue still depends on its own incentives.

## A better verifier can reduce total service

Set $a=0$ and take the booking costs uniform on $[0,C]$, with $0\le v,d<C$. Let $x=v/C$, $t=d/C$, and $u=\min(x,t)$. Solving (1) gives
\[
                   p=\frac{x-ut}{1-u^2},\qquad
                   q=\frac{t-ux}{1-u^2}.                        \tag{2}
\]
Both probabilities are between zero and one. For $x<t$, increasing $x$ increases $p$ and decreases $q$, so actual V assignments increase. For $x>t$ the same movements occur and V now wins whenever present. At equality a different assignment of the cases with two bidders can change the number of agreements, leaving prices and entry continuous.

Let $N=(1-p)(1-q)$ be the fraction with neither method. For $x<t$,
\[
 N=\frac{(1-t)[1-x^2-(1-t)x]}{(1-x^2)^2},\qquad
 N'>0\quad\Longleftrightarrow\quad
                2x(1-x^2)>(1-t)(1+3x^2).                       \tag{3}
\]
This follows by differentiation. The right comparison is met on an interval whenever $1-t$ is sufficiently small and $x$ is intermediate. As the verifier improves, the operating crew increasingly expects to compete away its margin. Verification still loses every direct comparison, yet it has enough effect on the rival's booking incentive to raise the chance that **neither** attends. For $x>t$ instead,
\[
             N=\frac{(1-x)(1-t^2-t+tx)}{(1-t^2)^2},
\]
strictly decreasing since the numerator derivative at $t$ is $-(1-t)^2$ and decreases further.

This is also a local test away from uniform costs. In the region $v<d$ at an interior solution write $f,h$ for the densities at the two cutoffs. Where $fhv^2<1$, differentiating (1) gives
\[
 p_v=\frac{f[1-q+vh p]}{1-fhv^2},\qquad
 -q_v=\frac{h[p+vf(1-q)]}{1-fhv^2}.
\]
A rise in missing crews occurs exactly when $(1-p)(-q_v)>(1-q)p_v$. The condition is open at a strict comparison with continuous positive densities and nonsingular responses.

For example take $t=0.8$. At $x=0$ the operator serves $80\%$ of candidates. At $x=0.5$, $p=2/15$, $q=11/15$. V now serves $8/225$ of candidates, D serves $165/225$ and $52/225$ have neither. The second market has more chosen changes among original customers and fewer served jobs overall. With the local option in note 309, the missing orders return to independent production. In a district where the next available option instead triggers a contest, the same entry response can raise combat. Such a comparison requires matching both current goals' fallback valuations, as checked separately.

## What the customer keeps

At a new order, $R=C\mathcal R_t(x)$ where
\[
 \mathcal R_t(x)=
 \begin{cases}
 \displaystyle\frac{x^2(1-t)(t-x^2)}{(1-x^2)^2}, &x\le t,\\[4pt]
 \displaystyle\frac{t^2(x-t^2)(1-x)}{(1-t^2)^2},&x\ge t.
 \end{cases}                                                     \tag{4}
\]
This is the buyer's after-price return above the optimally chosen local job and equipment state. It rises to $x_*=(1+t^2)/2$ and falls thereafter for $0<t<1$. On the first branch the derivative is
\[
       2x(1-t)[t-(2-t)x^2]/(1-x^2)^3 ,
\]
positive for $0<x\le t$ since $t-(2-t)t^2=t(1-t)^2$. The second branch is a concave quadratic. It peaks at $t^2/4$. Near $x=1$, the operating crew rarely appears, and the highly effective verifier often extracts essentially all the gain. In the example $t=0.8$, the customer surplus peaks at $0.16 C$ when $x=0.82$. At $x=0.98$ it receives just $0.03358 C$, despite verification being almost always available.

The first term of (1) still directs the gross order to the best **present** method. After paying entry expenses the service market can be costly. For example the sum of expected buyer surplus and both bidders' net profits above the prior alternative equals
\[
 v p+d q-lpq
 -\mathbb E[K_V{\bf1}_{V\ {\rm enters}}+K_D{\bf1}_{D\ {\rm enters}}].
\]
The buyer's own $R-a$ can be much smaller. An agent deciding whether to carry a goal into this market uses the return **it will actually keep**. Better production possibilities conditional on a particular visit and a higher value of being a returning customer are different economic effects.

The fixed clock gives maximum extraction to a sole bidder. A customer buying a reserve, a guarantee of a second offer or access to a different district changes the prior alternative or the incentives to enter. Thin crews, private reservation costs and visible execution scores do the work here. A fully flexible labor market in which every crew can wait to see rival prices before turning down other work would have different entry equations.
