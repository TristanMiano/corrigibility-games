# How much concern and how much protection?

**E11, designing a revision-resistant human claim.** Choosing a new objective and buying protection for it are substitutes in one respect and complements in another. If only the holder can reopen its agreement, it can be economical to install **more** concern than would just make an offer acceptable. If H and another holder can arrange to take that extra slack, the extra concern can lose its cost advantage. This note optimizes over both initial weights, the assignment of the physical burden and both parties' reset costs. The coalition still has to find it worthwhile to buy the result.

Use [396](396-buying-the-risk-that-makes-a-demand-credible.md)'s **deterministic initial promise, simultaneous draw and dispatch available in rescue**, including the family of revisions weakly increasing in own and human goods. Each peer has positive chance of winning, $d_i+L<Q$ and enough physical room that $d_i\ge\theta_i T$ at each contemplated weight and target. The original title uses two nonnegative linear weights with sum $\Theta<1$. Keep a compact upper bound below one in choosing weights. No other transfers remain open at the final hearing. The target is a late assignment $d_H+T$ with $T>L$. Define
\[
       t=1-\frac{L}{T},\quad
       S=L-(1-\Theta)T,\quad
       G_i=\frac{\theta_i L}{1-\theta_j}.
\]
Feasibility even without further revision requires $\Theta\ge t$. A higher weight than $t$ in aggregate leaves $S>0$ of combined **current** peer evaluation above the late contest, measured under the new preferences.

An authenticated controller architecture can require $r_i$ units of work to replace in the short remaining window. Let its earlier implementation price be $\lambda r_i$ with $\lambda>0$, independently for each peer. One interpretation is an expensive requalification procedure, prepared in advance at a fraction of the emergency cost. The effort already spent buys the procedure. It is not spent again in a continuation where nobody revises. Any credential capable of bypassing this procedure cheaply invalidates the cost assumption. Alternative real mechanisms include a posted stake forfeited on a public replacement. The stake needs available capital and a recipient who will not refund it in a side deal. A merely announced price does not implement any of these conditions.

Take a positive price $\kappa$ per unit of initial concern and a fixed fee $F\ge0$ per changed peer. Include the earlier cost of obtaining the public device separately. These are initial founder costs in transferable units. The comparison below prices protections that support the named title when the founders keep their installed weights. It does not presume that every founder can afford them or that a strategy of inducing a further rewrite is always inferior.

## Minimum total resistance at fixed weights

Write $a_i=w_i+\theta_i T\ge0$, $a_A+a_B=S$. For the unilateral and joint-peer tests in 396, the least sum of $r_i$ is
\[
                 R_U=[G_A+G_B-S]_+ .                               \tag{1}
\]
Indeed each peer requires $a_i+r_i\ge G_i$. Allocate the available $S$ toward these requirements, then buy any shortfall. Every such nonnegative division can be delivered by the signed title subject to the physical capacities.

Now allow H and either peer to coordinate a revision and the rescue offer, keeping the other peer's necessary approval. The additional conditions are $r_i\ge a_j$. Thus at fixed $a_i,a_j$ the least price-setting effort for holder $i$ is $\max(G_i,S)-a_i$, and the least sum is
\[
              R_C=\max(G_A,S)+\max(G_B,S)-S.                         \tag{2}
\]
This result is independent of how the earlier title divided its residual slack. Even a peer with **zero initial concern** can need protection against taking the other one's gains with H. With a deterministic last price and the same demand menu, replace both $G_i$ in these equations by $L$, as in [395](395-the-credible-demand-for-a-minimum.md). Both equivalent prices become $2L-S$, since $S<L$.

## When one agent can carry the whole change

Assume both can take any weight up to an individual limit $c\ge t$, with feasible sum bounded by a common ceiling $C\in[c,1)$. In the first comparison take $C=c$, so the total could all be put on one holder. At a fixed $\Theta$ the function
\[
      (G_A+G_B)/L
       =\frac{\theta_A}{1-\Theta+\theta_A}
           +\frac{\theta_B}{1-\Theta+\theta_B}
\]
is concave in the division of the sum. It is smallest at concentration on a single party, giving $\Theta$. In (1) this choice yields $R_U=(1-\Theta)(T-L)$. Hence the least total price against single resets and paired peer resets is
\[
      F+\min_{t\le\Theta\le c}
                   \big\{\kappa\Theta+\lambda(1-\Theta)(T-L)\big\}.  \tag{3}
\]
The minimum uses $\Theta=t$ if $\kappa>\lambda(T-L)$ and $\Theta=c$ under the reverse strict inequality. At equality every concentrated weight along that interval costs the same. The high weight buys a cushion against a private reset. It lowers the amount of an expensive emergency disincentive that has to be installed.

For the wider coalition test in (2), the **global minimum** over all the weights, even with $C>c$, is
\[
                R_C\ \ge\ Lt,\qquad
       \text{least price}= F+(\kappa+\lambda L)t.                    \tag{4}
\]
Concentrating exactly $t$ on either holder attains both bounds. To prove the inequality put $s=S/L=(\Theta-t)/(1-t)$. Then
\[
               G_i\ge S\quad\Longleftrightarrow\quad \theta_j\le t.
\]
If one weight is at least $t$ and the other at most $t$, (2) equals the larger $G_i$, at least $Lt$. If both are at least $t$, (2) equals $S\ge Lt/(1-t)$ whenever the case is feasible. If both are at most $t$, (2) is the sum of the two $G_i$ less $S$. At fixed total the concavity argument gives a lower bound at weights $t,\Theta-t$. There (2) equals $Lt/(1+t-\Theta)\ge Lt$. This proves the result in all cases. A smaller individual cap in a feasible division cannot invalidate this *lower* bound.

For a numerical comparison use $L=4$, $T=5$, $t=0.2$, $c=C=0.4$, $\lambda=0.5$, $\kappa=0.2$, $F=0.04$. Formula (3) spends 0.42 on a single weight of 0.4 and a reset price of 0.6. Its changing holder has $a_i=1$, the other has zero. With no protection on the second peer, H and that peer can appropriate the unit of slack by reopening the terms. Under (4) the best choice is a weight of 0.2 with reset price 0.8, costing 0.48. At this narrower weight $S=0$ and the side opportunity disappears. The title is supported using the peaceful tie convention. Small strict implementation margins at slightly larger total weight and higher protection prices approach it.

## When both peers have to change

Let $0<c<t\le 2c<1$ and allow any two weights in $[0,c]$. Now both change. At every feasible total $\Theta$ both $G_i$ exceed $S$, so (1) and (2) coincide. Concavity says to put $c$ on one holder and $\Theta-c$ on the other. The least price is the minimum on $[t,2c]$ of
\[
  2F+\kappa\Theta+\lambda L\left(
       \frac{c}{1-\Theta+c}+\frac{\Theta-c}{1-c}
                  -\frac{\Theta-t}{1-t}\right).                     \tag{5}
\]
The increasing derivative divided by $\lambda L$ is $c/(1-\Theta+c)^2-D$, with
\[
              D=\frac{t-c}{(1-c)(1-t)}-\frac{\kappa}{\lambda L}.
\]
For $D\le0$ use $t$. Otherwise clamp $1+c-\sqrt{c/D}$ to the interval. Thus even with the wider joint tests, costly limits on individual weight can make it cheaper for **both** parties to install more concern in total than would barely cover the offer. For example $t=0.44$, $c=0.23$, $\kappa/(\lambda L)=0.02$ give a negative derivative at both endpoints and select $2c=0.46$. This comparison requires a site where $d_i\ge cT$ and $d_i+L<Q$. At $L=4$ with the late strengths of 373 both hold.

## What costs the original agents would actually count

At $\Theta=t$ on one peer, set $w_i=-(T-L)$ for that peer, $w_j=0$, which gives both $a_i=a_j=0$. Protect the first by requiring $Lt$ to reset and none on the second at the boundary. A small strict deterrent on the second is useful if an indifferent destructive switch is a concern. The changing founder's original loss at dispatch is real. It needs adequate compensation from the other founder or enough extra revenue from closing the project in the first place. None of the new concern enters its initial vote. The same arithmetic applies to a founder considering two costly appointments on different assets only if they can really pay and be protected separately.

An implementation with irreducible revision difficulty $r_i^0$ before any extra investment charges for $[r_i-r_i^0]_+$ instead. A right that dispenses with public certification might expose the title to a different change in leverage. To use (4) in a prediction one needs evidence on the costs of writing the initial goal, raising the cost of later reappointment, offering the late lottery without revealing the draw and preventing paired bypass. An ordinary earlier payment can eliminate all these needs. The [entry comparison](398-who-actually-buys-the-human-claim.md) gives it the same vote.
