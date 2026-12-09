# What the promise survives when a peer can change back

**E11, revision and renegotiation.** Under [393](393-a-claim-negotiated-before-the-balance-of-power-changes.md), a new weight on human holdings can make a peer willing to settle for less than its own expected loot. There is a different incentive before dispatch. The peer can publicly remove the weight, make its participation constraint bind again, and let H try to save the deal. It may choose this further change even though it sincerely values the promised human destination **while making that choice**.

We solve the public revision opportunity first, then allow two peers or a peer and H to coordinate their deviations. This separates a defect in a particular title from a limitation on a whole family of titles.

## A last chance to rescue the agreement

At the proposal before power shifts the parties can agree on any funded division and on initial weights $\theta_i$. Suppose these choices were made. There is time for one more publicly recognizable revision before the final physical deadline. Each peer can keep its ranking or choose another nonnegative weight $\beta_i$ on the site units directed by H, at a cost $r_i\ge0$ for a change, paid in other protected goods. Let $0\le \theta_i,\beta_i\le \bar\theta_i$ with $\bar\theta_A+\bar\theta_B<1$. A reset to zero is available. The cost represents implementation, requalification or loss of a posted deposit with a third party outside the accounts in this game. It is sunk when H next acts. The agents can choose their revisions simultaneously, without seeing the other's new choice until both take effect. Assume for now
\[
                   d_i\ge\bar\theta_i L/(1-\bar\theta_A-\bar\theta_B)
\]
for both i. This ensures that no required site payment to a peer is negative in a rescue. We analyze other joint deviations with physical bounds below.

H can propose any new division of the site. Each peer must consent. Rejection leaves the old title and everyone can still contest the site. When the old title is acceptable under both current weights, it will operate in the absence of revision. H cannot buy more by leaving both peers their current values under that title, since total weight is less than one. If either would strictly rather fight than let the old title operate, rejection instead brings the contest. H can leave each peer exactly its new contest evaluation and maximize its own receipt. Its new increment and the two peer increments over the monetary lottery are
\[
             T'=\frac{L}{1-\beta_A-\beta_B},\qquad
                   w_i'=-\beta_iT'.                                 \tag{1}
\]
These are funded, and H prefers this to a contest. Acceptance and peaceful completion at equality select (1). No one can bring about a rescue merely by making an incredible threat to contest. The original title goes through unless an actual action can disturb it.

This institution is plausible when a change in public operating authority can be authenticated, a closing instruction can be replaced by unanimous assent, and only the holder of a specific early right has time to present the replacement. A hidden reset, a peer entitled to name the rescue price, an additional private deal or another round of redesign changes the strategic problem. A filing right is an institution with specific costs, not an attribute of intelligence.

## Exact bound with individual revision

At the old title write
\[
 \begin{split}
 a_i&=w_i+\theta_i T,\qquad S=a_A+a_B=L-(1-\Theta)T,\\
 G_i&=\frac{\theta_i L}{1-\theta_j},\qquad
                  h_i=[G_i-r_i]_+,\qquad j\ne i .
 \end{split}
\]
Here $a_i$ measures the late peer's advantage over a contest **before** a possible reset. Let an acceptable original title have $T\ge0,\ a_i\ge0$. Then every individual prefers to keep it or is indifferent exactly when
\[
                      w_i<0 \quad\Longrightarrow\quad a_i\ge h_i    \tag{2}
\]
for each peer. If $w_i\ge0$, even removing every concern for H cannot make that peer reject the title. If $w_i<0$, a drop $s=\theta_i-\beta_i$ triggers a rescue exactly when $sT>a_i$. An increase cannot trigger one. In the triggering case the value of the rescue to the **pre-reset** peer, above its contest baseline and net of the reset price, is
\[
                   \frac{s L}{1-\Theta+s}-r_i .
\]
It increases strictly in $s$ because $1-\Theta>0$. Resetting completely is possible and best among the threats. This proves (2). Keeping a real preference is a different event from the absence of an offer to replace it. Strict protection against an equally good reset requires a strict price comparison or a stated tie rule. We take retention at equality.

There exists a title with specified $T$ meeting these conditions exactly when
\[
    T\ge0,\qquad
       T-L\le\sum_{i=A,B} [\theta_i T-h_i]_+ .
\]
In particular the maximum sustainable increment with individual revision is
\[
        \boxed{
         T_{\rm rev}=\max_{I\subseteq\{A,B\}}
             \frac{L-\sum_{i\in I}h_i}{1-\sum_{i\in I}\theta_i}.
          }                                                         \tag{3}
\]
For $T\le L$ assign nonnegative $w_i$. For $T>L$ the peers must give up a net $T-L$ relative to their monetary lotteries. A peer paying anything can supply at most $\theta_iT-h_i$ by (2). A peer can always abstain from that payment. Every sum up to the sum of those nonnegative capacities can be filled, with ample physical bounds by assumption. The right side of the test is the maximum of the subset sums before truncation, giving (3).

- With **costless public reversion**, $h_i=G_i\ge\theta_i L$ and every subset quotient is at most $L$. The empty subset attains $L$. No extra human payment survives this revision mechanism at any initially agreed nonnegative linear weights in the class.
- With $r_i\ge G_i$ for each peer, (3) restores the entire $L/(1-\Theta)$ of the protected title. A large purchased reversal cost can support a genuine change.
- In between, every active subset gives a linear portion in the prices until its relevant thresholds are met. Raising a still-binding $r_i$ by one raises its subset ceiling by $1/(1-\sum_{j\in I}\theta_j)$ if that same subset remains best. A second concerned peer also raises $G_i$ through the amount H can rescue. One must reprice a proposed expansion.

These findings are about **sustaining** the old title and rankings. A contest followed by rescue is not required on the equilibrium path. At a title that fails (2), a private incentive to change tells us to solve the later play, not to count the old promised allocation as delivered.

## Could the two peers together do better?

Allow the two peers to choose new weights together and to redistribute benefits between themselves in units neither counts as human-directed output. Assume no further price to do so for this test. Their combined gain over their old contest evaluations through a triggered rescue, before revision costs, is
\[
             \frac{sL}{1-\Theta+s},\qquad s=\Theta-\beta_A-\beta_B .
\]
It is nonpositive if $s\le0$. If only $i$ lowered its weight, its maximum is $G_i$ before costs. The trigger requires $w_i<0$, so $a_i\ge G_i-r_i$ and the other peer has nonnegative $a_j$. If both lowered their weights the most they can obtain before costs is $\Theta L$. For $T\ge L$, (2) gives $a_i\ge\theta_i L-r_i$ even for a peer with $w_i\ge0$, since that peer already has $a_i\ge\theta_i T$. Summing proves that this joint change cannot improve on the old combined evaluation. At $T<L$ one has $S>\Theta L$ directly. With no rescue, costs alone cannot help the pair. Thus (2) also excludes a joint peer revision producing a weak gain for both and a strict gain for one.

## A different joint threat involving H

Now suppose H and $i$ can additionally prearrange a rescue division, binding their own proposal and approvals if they can make the old title fail. The other peer $j$ still has its individual refusal and contest rights. Keep only site units in this further exchange. An exact extra test for such a joint opportunity to improve is
\[
                     w_i<0\quad\Longrightarrow\quad r_i\ge a_j.     \tag{4}
\]
To see necessity for stability, if $w_i<0$ and $a_j>r_i$, choose a decrease $s$ satisfying $a_i<sT<a_i+a_j$. This is possible with $s\le\theta_i$ because $a_i<\theta_i T$. The old title now fails. Keep H at $T$, give $j$ exactly $-\theta_j T$ relative to its monetary lottery, and give $i$ the remainder. It is acceptable to the revised $i$ because $S-sT>0$. The peer making the change gets $S-r_i>a_i$ under its pre-reset evaluation. A small increase in $T$ can make the human gain strict too. Conversely any improvement for H requires $T'\ge T$. The most the revising peer can keep at that $T'$ before costs under its prior evaluation is $L-(1-\Theta)T'\le S$. Increasing $T'$ strictly lowers it. Thus (4) is sufficient. If $w_i\ge0$ it cannot trigger a rescue with a nonnegative weight, and the original tests of 393 apply.

The test for a title under this richer protocol is still small. For each subset of peers paying a positive concession impose $0\le a_i<\theta_i T$ and $a_i\ge h_i$ for contributors, $a_i\ge\theta_i T$ for others, $a_j\le r_i$ for each contributor's counterpart, and $a_A+a_B=S$. Intersect these intervals and their sum. This avoids applying (3) uncritically when the human office and a single peer can appropriate another peer's prior gain. At the maximal protected title $S=0$ the additional test costs nothing.

Two restrictions deserve further pressure. The most demanding nonnegative linear reset here restores sole concern for self. A peer may also choose a ranking that attaches value to a **minimum for itself**, even if it would never have made that demand under its initial preferences. And a party able to secure the destination outright can sometimes replace the entire bargain with an ordinary device. We consider those design choices next.
