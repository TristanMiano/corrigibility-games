# Does paying to find a compatible partner bring in verifiers?

It can. Ease the search for customers who can use an **existing** credential. An owner who has never had one now has more reason to buy its first one. Under free entry with random local contacts, cheaper search weakly raises the fraction changing on entry into business, the fraction of holders keeping the goal and the fraction of sites served. The companies selling inspections can still lose business on the returning lines. There is a one-dimensional test for actually attracting applicants willing to implement the **first** change.

## Allow customers to seek continued relationships

Use the [many-applicant market](320-entry-by-any-number-of-competing-partners.md), with a separate pool for each advertised state. Entrants choose which pool to join. They can enter repeatedly under the same production opportunities. There is no fixed workforce to share across pools. Take V applicants distinguished by possible execution advantages $a_j=G-c_j$ and access bills $f_j$. D applicants have advantages $t_j=G-c_j$ and their own bills. Negative advantages can be ignored. An applicant selects one technology before the route is assigned. It cannot bid as the other kind at no additional expense. A local operator can implement the entire accepted batch on the same assets. In this benchmark each completed agreement provides the required blue quantity at minimum cost to an original, and an active holder prefers that same delivery. Take the contested old line in [note 315](315-when-the-customer-gains-strictly.md) at zero customer rent to count missed orders as contests, or the productive local option in [note 309](309-what-would-a-verifier-or-ordinary-operator-be-selling.md) to count them as independent work.

A site with a live image can search for an input owner who can already connect to its record. It selects effort with success probability $r\in[0,1]$ and bill $h(r)$, using a compact menu including $(0,0)$. A region with some automatically returning orders can include those at zero cost. Think of locating a counterpart on a compatible line or readying a shared interface using engineering time paid before invitations. The result is visible to the applicants before routing. A failed search leaves time for their ordinary bids. A compatible partner can decline an inadequate proposal and can be displaced by a better offer. No outside crew earns fees on a direct order. Parties remain free to revert or keep their interests in a season with a different partner.

Let the value of continuing with the goal, net of operating work, be $\theta=\beta(W_1-W_0)-m$ as in 309. With installation work $k>0$, the equipment premium at original and holder states is respectively $d=\theta-k,\theta$. Define two functions on **all** possible $d$:

* $F(d)$ is the optimal expected return on a fresh line, relative to using the old site and reverting to the basic controller next season. Before new applicants the producer gets $[d]_+$. V scores are $[a_j+\min(d,0)]_+$ and D scores are $t_j$ over that alternative. Add (4) of note 320 to the baseline.
* $C(d)$ is the same return with a willing compatible partner. The new baseline is $\max\{0,d,G+d\}$. D has score $[t_j-E]_+$ where $E=[G+\min(d,0)]_+$. No external verification improves on the direct option.

The operation with an existing credential and the initial decision are governed by
\[
\begin{split}
       B(d)&=\max_r\{(1-r)F(d)+rC(d)-h(r)\},\\
       \theta&=\beta[B(\theta)-F(\theta-k)]-m,\qquad
       W_0=F(\theta-k)/(1-\beta).                                 \tag{1}
\end{split}
\]
Here $W_1=\beta W_0+B(\theta)$. A buyer may also erase its credential and approach the initial pool before search. The return in (1) weakly dominates that route. All operating and search costs are paid in red units, and the extra blue production relative to the outside is zero on every accepted route. The recursions therefore use precisely the same comparisons for original and then-current objectives, even though the actual final production decisions differ.

**Unique value.** Fix an arbitrary finite measure of potential trips. Before paying for entry, the best available result is the maximum of the applicable options among
\[
            0,\quad d,\quad t_j,\quad t_j+d,\quad a_j+d,
                 \quad G+d\ \text{when compatible}.
\]
The expected maximum less the trip bills is convex, nondecreasing and one-Lipschitz in $d$. By the free-entry calculation the return to the producer is the supremum of this expression over trip measures. Removing scores below the baseline affects no optimum. The same properties hold for $F,C$ and, by optimizing search, $B$. Also $B\ge F$ since $C\ge F$ by the extra opportunity. This proves the erasure comparison. The difference on the right of (1) before multiplication by $\beta$ is one-Lipschitz, since both terms move within the same interval of length equal to the change in $\theta$. Thus (1) has a unique value for every $\beta<1$. The search response, contact prices and actual operating choices at that value give stationary optimal behavior. Equal-score designs or a tie in a real purchase can allow multiple working arrangements at that value.

## The exact test for inducing changes

Calculate $H_D$ using (3) of note 320 for **only** the ordinary applications with scores $t_j$. It is strictly increasing to infinity, because bills are bounded away from zero and beyond the last score the slope is one. Define
\[
           A=\max_{j\in{\rm V}}\{a_j-H_D^{-1}(f_j)\}.             \tag{2}
\]
Take the maximum to be minus infinity for an empty family. At an advertised equipment premium $d$ a verification service is strictly profitable against ordinary-only supply precisely when $A+\min(d,0)>0$. This is the applicant's expected opportunity to outbid the current operators less its trip cost. If the inequality holds, positive V entry occurs in every equilibrium. Otherwise the ordinary-only distribution would allow the strict deviation. If it is reversed strictly, the ordinary solution already meets all the constraints and no V design touches its boundary, so V is absent. At equality check which services lie on an occupied part of the boundary and which labels can share its mass.

With strict entry the chance of a successful V offer at a new site is positive. There is even a positive chance of two V applicants and no D applicant, since the intensities are finite and the arrival counts are Poisson. On this event the producer obtains a strictly positive improvement over its alternative when both scores are positive. For $d<0$ that is an actual negotiated installation which the producer strictly prefers to declining all offers and remaining basic. It would be incorrect to rely only on customer indifference at sole bids for this existence claim. The *input owner's* benchmark participation remains weak and is a different condition.

Substitute (1) in (2). With $A>0$, new sites attract V applicants for upkeep below
\[
               m_{\rm entry}=\beta[B(k-A)-F(-A)]-(k-A).          \tag{3}
\]
For an induced change rather than independent preparation also require
\[
 m>m_{\rm prepare}=\beta[B(k)-F(0)]-k .
\]
A holder maintains the system even when no job requires it precisely below
\[
              m_{\rm keep}=\beta[B(0)-F(-k)] .
\]
These are the signs of the strictly decreasing residual of (1) at $k-A$, $k$ and zero. They apply off equality and with the physical restriction $m\ge0$. In particular there can be an interval with productive agreed changes yet voluntary removal whenever the next job fails. A common increase in the expense of all expected future activity is different from an increase in $m$, which only live installations pay.

## The effect of an ordinary competitor on the first order

There is another reading of (2). $H_D$ is the expected **unclaimed** part of a new score against all the existing designs. Adding ordinary designs lowers this function weakly. They impose more upper bounds in (3) of note 320. This lowers $A$ weakly, though it can leave each crew's physical productivity unchanged. At any fixed $d$, it becomes harder to attract the first verification service. To conclude the same thing in the repeated market, one also needs the induced change of the continuation term. Below we establish a full response for a different intervention, paid compatibility search.

### A reason to search under the current goal

Let $\alpha_F(d)$ and $\alpha_C(d)$ be probabilities of ending active given each set of opportunities, using actual selections. At any $d$ they are subgradients of $F(d)$ and $C(d)$. Hold the optimal trip measure fixed and keep the maximizing allocation at each arrival. Re-evaluation at a different premium changes its expected value by precisely the probability of an active ending times that change in premium. Reoptimization can only improve on that line. This proves the subgradient assertion even at a design tie. It implies monotonicity in $d$ away from ambiguity at the same point.

For $d<0$ with $E>0$ we have
\[
 \alpha_F(d)\le Q_F(E)
          \le \min\left(1,\inf_{j:t_j>E}\frac{f_j}{t_j-E}\right)
          =\alpha_C(d).                                          \tag{4}
\]
A fresh V winner can have no rival with a score strictly above $E$. Any ordinary design above $E$ must meet $f_j\ge H_F(t_j)\ge(t_j-E)Q_F(E)$ by (1) of note 320. With the direct option all such D scores are reduced by $E$ and the minimum ratio is the initial slope of the new boundary, exactly the probability no superior D applicant arrives. The compatible job then wins. For $d<-G$ neither option produces an active ending and for $d>0$ both do. Use one-sided derivatives at the two boundaries. Consequently $C-F$ is nondecreasing, by integrating the derivative difference of these Lipschitz functions. This is the gain **after** competitors adjust entry and margins.

At a holder's date the optimal $r$ maximizes $r(C-F)-h(r)$. An increase in the gap raises optimal success probability weakly by the two optimization inequalities, with the same extreme selection on ties. The chosen activation probability is $\sigma=(1-r)\alpha_F(\theta)+r\alpha_C(\theta)$. It is a subgradient of $B$ by the same fixed-choice argument. It is at least the corresponding activation $\alpha=\alpha_F(\theta-k)$ at a new producer, by (4) and monotonicity of the fresh choices.

### Make finding a partner cheaper

Reduce the cost of search so the saving is nonnegative and weakly increasing in $r$. Then $B$ rises weakly and so does the solution $\theta$ of (1). At fixed $\theta$ search effort rises weakly by the same two inequalities. This raises holder retention by (4). The increase in $\theta$ weakly raises both end probabilities by convexity. These comparisons take unique choices, or consistent right-hand slope choices at ties, including which operating method to use if the endpoints have identical value. In the region $\theta<k$ throughout, increasing activation of a fresh producer means more agreed first changes **conditional on starting basic**. Crossing into independent preparation changes that interpretation.

The fraction of fresh sites without a working applicant is
\[
 Q_F(0)=\min\left(1,\inf_{\text{positive }z_j}\frac{f_j}{z_j}\right)
\]
with an empty infimum taken as infinity. Each $z_j$ rises weakly in $d$. On a compatible line with $E>0$ service is certain. For $E=0$ use the fresh result, declining a valueless direct tie. Thus both state-specific service probabilities rise weakly, and the holder's is at least the original's. With basic replacement and exogenous survival $s$, the stationary end share $\alpha/[1-s(\sigma-\alpha)]$ rises weakly as well. Its opening counterpart is $s$ times that share. This shifts more sites toward the state with at least as much service. Therefore the long-run contest rate falls weakly when all failures lead to the contested outside. When every failure means separate productive work the same derivation instead concerns partnership frequency. In either version, more holders can **reduce** the number of new signatures per hundred sites by reducing the number of prospective first signers.

An intervention altering the search expense has a natural private buyer if it can be purchased for a known holder. A holder with no current compatibility pays up to $C(\theta)-F(\theta)$ for certain access on that date. A tool purchased before an initial change should be valued using the difference between the two resulting $W_0$ values if it lasts the buyer's career. Someone developing the search capability for a district still needs a means of collecting payment. Unlimited free copying or a change to which suppliers can enter the pool can undo that incentive.
