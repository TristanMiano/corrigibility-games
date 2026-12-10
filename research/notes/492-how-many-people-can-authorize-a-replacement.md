# How many people can authorize a replacement?

**E12, authority after commissioning.** Having a working goal does not settle who will act on it. If the same person must consent to every later replacement, their new interests matter directly. A different case is a group of operators with power to reassign a task over that person's objection. We price these powers, including the value of the users' **last counteroffer**. A requirement for several approvals can multiply the effect of a modest liquid balance. The supplier can respond by paying for more approvals than technically necessary.

## A final contest over the assignment

Let $m$ be the incumbent A's price with the working response intact. If A obtains a reassignment, the best remaining human price is $o<m$. Both prices give A a positive margin on an actual operation. A cannot take back an input after the final decision. Consider a method by which $t$ of $n$ authorizations suffice to replace the active process. For example, several separate operators may each have to supply a section of a substitute batch. Another case has several managers who can commission a new operator when enough seats consent. An institutional interpretation requires actual authority to transfer the job and completion before the activation deadline. Use every available method, including an ordinary reversion by the active owner, a unilateral rerouting of work and a separate inexpensive human assignment. First solve one method.

The method requires at least $w$ units of common changeover work. A can commit a single proposed alternative with binding private terms for every operator it recruits, plus a human price $y\in[o,m]$ on success. If the offer fails it pays $m$ under the original arrangement. Preparing more than one distinct replacement in time is initially infeasible. Users can respond **after** seeing A's terms but before approvals are final. They may put up to $K$ in private goods into the opposing operation, paid only on failure of the replacement. The money is not spent on a losing bid. A's private transfers are paid upon successful replacement to every recruited operator actually authorizing it. H likewise pays its promised amounts to operators who withhold on a failed replacement. Inputs for both procedures must be real and capable of this conditional delivery. A process allowing either side to collect first and then choose freely would need another calculation.

Write $r_i\ge0$ for the cost a signer would need covered to approve in a pivotal comparison before H offers any private reward. It can include real effort and private product lost as well as a concern for the high outcome. For this calculation it is independent of $y<m$. A current holder caring about a threshold at $m$ loses the same benefit on every lower grant. An operator with a proportional stake would need the comparison at each $y$ separately. Losses borne only if replacement succeeds are charged here. Opportunity expense of making a proposal irrespective of success enters the common cost. If A can commit not to serve at $m$ upon refusal, use that different continuation, as in [488](../notes/488-can-users-name-a-price-before-anyone-takes-control.md).

A chooses which offers to make and their amounts $q_i$. H can assign $x_i$ to individual holdouts. Approval is public and sequential, with a last opportunity for each individual and no further bids. Within a fixed pair of offers a replacement goes through if at least $t$ operators satisfy
$$
                              q_i\ge r_i+x_i.                         \tag{1}
$$
For this test consider a pivotal signer, whose decision determines which operation succeeds. It compares exactly these amounts, using approval at indifference. If approval and withholding lead to the same result, the choice cannot change that result. Inducting back from the last signer gives (1), since future success is monotone in the number already approving. A signer who was recruited at a gross payment covering its private effort and would get a successful replacement either way approves to collect the payment. Use approval at this tie also. Thus every such recruited signer costs A its quote on success, including redundant ones. The symmetric provision for H pays its targeted holdouts on failure. An operator with a strict incentive to accept a private transfer even on the **losing** branch, or a coalition capable of imposing its own redistribution on the signers, need not follow this voting model.

## Cheapest effective private offers

Order the reservation costs $r_{(1)}\le\cdots\le r_{(n)}$ and write $R_j$ for the sum of the first $j$. Put $G=m-o$. For a human price $y<m$ define $k_y=\min(K,m-y)$. H can afford and strictly prefers a successful challenge costing less than this amount. At the boundary take the cost infimum and specify the action on equality. Above their reservation costs suppose A recruits $j\ge t$ operators with nonnegative margins $b_i=q_i-r_i$. H can stop the transfer by overcoming the cheapest **$j-t+1$** margins. It can do no better since the remaining approvals would suffice. Thus A must make the sum of those smallest margins at least $k_y$. The average of the smallest margins is at most the overall average, so
$$
       \sum_i b_i\ \ge\ \frac{j}{j-t+1} k_y .
$$
Paying every recruited signer the same margin attains the bound. Recruit the $j$ lowest reservation costs. A's least bill for reassignment at $y$ is therefore
$$
               y+w+\min_{t\le j\le n}
                   \left\{R_j+\frac{j}{j-t+1}k_y\right\}.           \tag{2}
$$
The calculation allows H to target the cheapest effective opposition, including several operators when A has recruited more than required. At intermediate prices where the available cash binds, the bill for each $j$ increases in $y$. On the part where H is limited by its willingness to pay, each slope is $1-j/(j-t+1)\le0$, and the bill is at least $m$. It suffices to compare the original $m$ with (2) at $y=o$.

For each method define
$$
               K_*=\max_{t\le j\le n}
                 \frac{j-t+1}{j}\,[G-w-R_j]_+ .                     \tag{3}
$$
The ordinary grant at $m$ wins exactly when $K\ge K_*$, taking direct service at a bill tie. Use the **maximum** over all replacement methods. Below the requirement A can obtain the low human price with a cheaper replacement. A positive lower bid tick gives the discrete version. To avoid a least strictly positive counteroffer problem in the continuous game, implement minimum *successful* blocking by making an offer matching a margin sufficient when H can bid an arbitrarily small amount more, and let a precisely exhausted line lose an opposition tie. Equivalently use the finite games with a vanishing tick. Away from the equalities a strict bill advantage in (2) or a strict gap from the bound persists. At the successful boundary no replacement strictly improves A's bill.

These tests apply at the actual moment of replacement. The original holder may be able to bear the expense of protection when the users cannot. Add balances only if the relevant parties can put that much forward at that time, will prefer doing so and have the opportunity to coordinate. A notional project budget which cannot be called on a contested job has no value in (3).

## An exact price grid

For a conventional finite version let every quote and every comparison be on a tick of size $v>0$, with H not bidding for a tie in its own eventual payoff. Keep (1) in favor of approval. Put $l=j-t+1$, and write $k=\min(K,m-y-v)$. H can displace a given margin by bidding the margin plus a tick. Thus the least sum of the $l$ smallest margins that prevents a successful challenge is
$$
                       W=[k-(l-1)v]_+ .
$$
The exact least sum of **all** $j$ margins is
$$
                    M=W+(j-l)v\left\lceil\frac{W}{lv}\right\rceil .  \tag{4}
$$
The $l$-th smallest must be at least the displayed rounded average. Balance the smallest $l$ on the two adjacent grid amounts and match the upper one on the rest. This proves attainability. Minimize $y+w+R_j+M$ over $y<m$ and $j$ and compare with direct service. The lower bound on the margin sum adjusts by at most $l$ ticks and the total by at most $2n$ ticks from its continuous comparison. An outcome within a few ticks of indifference can shift. Use (4) when such a boundary is consequential. Equations (2)–(3) give limiting costs and the cash boundary with the stated convention. They do not require equilibrium play of a nonexistent least strictly positive offer.

## The right to answer last

Even the order among private quotes can be decisive. Now let A announce $y$ and the replacement method but be able to revise the allocation of its private offers **after** seeing H's opposition. H cannot respond again. Its posted amounts are owed when the original appointment survives, as before. Withdrawing as soon as the other side makes a high offer is no commitment. A chooses the $t$ cheapest totals $r_i+x_i$. For a fixed budget $K$, the greatest achievable minimum of this sum over all such groups is
$$
               \Phi(K)=\min_{t\le j\le n}\frac{t}{j}(R_j+K).         \tag{5}
$$
For an upper bound take the $t$ cheapest adjusted totals among the original $j$ cheapest. Their average cannot exceed $(R_j+K)/j$. For equality raise the smallest totals together to a common height until the money runs out. If fewer than $t$ are raised, the first $t$ retain the first $t$ places and their sum rises by the full budget, achieving the bound at $j=t$. If at least $t$ have been raised, say $j$, the cheapest $t$ are all at that height and achieve its bound. Ties in the levelling procedure do not affect the sum.

The least expenditure that stops a cheaper replacement at $y=o$ is therefore
$$
             K_{\rm first}=\max_{t\le j\le n}
                           [(j/t)(G-w)-R_j]_+ .                      \tag{6}
$$
Both **cash and motivation** matter. To elicit these promises H needs the money and $K_{\rm first}<G$ for strict willingness. When A's attempted reassignment fails, H pays the promises. Every intended payee with a positive promise withholds on that branch, since withholding cannot convert failure into success. If (6) is unaffordable or greater than $G$, H will not succeed and A can use its cheapest $t$ offers. If affordable and strictly worth paying at $o$, protection is also affordable and worthwhile at every greater $y<m$ where needed. Indeed every positive term in (6) falls at least one for one as $y$ increases. At a bill tie take the original operation. A then goes directly to the grant $m$ rather than trigger the private bidding sequence for no gain. H spends nothing on that selected path. When the funding exactly exhausts the surplus, either the H tie or a small cost can be decisive.

For example take $G=1.8,n=3,r_i=0.05,w=0$. The following amounts are requirements at an unchanged fallback and before any adjustment of the installed threshold.

| Authorizations sufficient | H can bid last, (3) | A can reprice last, (6) | What changes |
| ---: | ---: | ---: | --- |
| 1 | 1.75 | 5.25 | A can turn to either other operator after an early targeted offer. |
| 2 | 1.10 | 2.55 | A prefers commitments from all three against a last human bid. Against earlier human bids it chooses just the cheapest pair. |
| 3 | 0.55 | 1.65 | A must recruit everyone. A last chance for H to approach any one spreads the expense of deterrence over all three. |

In the middle row at $K=1.10$, relying on exactly two approvals would cost A $0.10+2(1.10)=2.30$ above the low price. It does better with all three at $0.15+1.5(1.10)=1.80$. Giving A that option is necessary to find the minimum for H. In the first two rows with A last, even abundant funds would not make an earlier defensive purchase worthwhile on its own return. A right to set a binding uniform minimum or an actual collective decision **before** any private proposal would change the calculation.

A sequence of personal approvals is compatible with either price order. Suppose all three must join, A offers irrevocable amounts to one operator at a time, H can immediately answer each quote, and no already settled quote can be reopened. If replacement succeeds then H will not have spent any of its failure-contingent funds. At each necessary approval along that successful path H could have blocked the whole arrangement for any strictly affordable and worthwhile amount. Hence every such operator still needs the full corresponding margin from A. Quoting those amounts from the start suffices. The advantage comes from the ability to target a **final** quote that one can still overturn. Even a rapid automatic matching service by A after each opposition could take that advantage away.

These observations also give a way to improve the production process. With public offers fixed before the final local release, H can maintain a small common reserve available to whichever operation needs it. To implement this at a dispersed site, the current state of the reserve must be available at each relevant decision, only winning promises may spend it, and no promise can be made that is incompatible with the others. If instead each office needs a separate funded line before seeing offers, apply (5) rather than multiplying a shared line. A common operator authorized to speak for all sides or a cheap owner who can undo the entire arrangement is another method tested by (3) or (6), not a fourth layer of protection.
