# What paying in stages can do without an enforcer

**E12.** A joint investment order in [473](../notes/473-a-preemptive-offer-before-anyone-pays-for-the-reserve.md) can depend on two owners getting back their inputs if the order fails. How much of the same bargaining power can they obtain if every investment is irreversible, and each contributor goes ahead only for its own reasons? We give an upper bound valid for any finite sequence, a matching simple order with divided authority, and an exact two-budget calculation. There is a gap even with perfectly observable work and any number of opportunities to reconsider.

## A common usable option

There are finitely many distinct beneficiaries $i$ with weights $w_i>0$. They can contribute work in a common unit. Cumulative work $x\in[0,\bar x]$ makes it possible to demand $D(x)$ of actual human output, with $D$ continuous, increasing and strictly concave, $D(0)=h_0$. Think of commissioning a local alternative with increasing difficulty after the simplest components work. Resources are scarce and the best-site assignments can be used first. All contributors' relevant payoffs in their own normalized units are
$$
                    w_i\max\{y,D(x)\}-x_i ,\qquad x=\sum_i x_i,        \tag{1}
$$
where $y\ge h_0$ is A's already operable offer. There is no other payoff from work. H still receives the better price because A can respond to a real better option. This can involve genuinely separate human authorities. If a non-divertible joint supply delivers fractions $\sigma_i$ to different users and user $i$ values a unit at $v_i$ with private cost $c_i$ per input, $w_i=v_i\sigma_i/c_i$. A holder with a negotiated concern for the total can contribute at weight $\theta/c_B$ while it is unsaturated. Keep the relevant range below every applicable cap. Unchanged beneficiaries might also have positive weights. A person without an effective claim and with no relevant concern contributes at weight zero and can be omitted from the investment game, **not** from the test of actual receipts.

Assume a public sequence of voluntary nonnegative contributions with no conditional purchasing, fees, withdrawal or intermediate transfer. A contribution is sunk and observable when made. Any smaller amount can be given instead. A participant can always give zero on every later turn. A final response with hidden effort, an intermediate payment, a separate contribution right contingent on action or a project usable only when complete changes this game. The schedule can have any finite number of turns with repetitions. Include any initial liquidity limits on individual expenditures. Let
$$
 W=\sum_i w_i,\quad
 n_i=\arg\max_{0\le x\le\bar x}\{D(x)-x/w_i\},\quad
 n_*=\max_i n_i .
$$
These are the maximizers with **no** individual funding cap. A larger weight has a weakly larger maximizer by the two revealed-preference inequalities. The incumbent seeks the cheapest final price, can post an earlier floor, and wants to take the job at the relevant prices as in 473.

## A limit no finite number of revisions can defeat

From any history with $x$ already sunk, no sequentially rational continuation can produce more work than $\max(x,n_*)$. Use backward induction on turns remaining. If a contribution would carry the total strictly above both $x$ and $n_*$, subsequently nobody contributes by induction. Trimming the contribution to reach just $\max(x,n_*)$ also ends any investment. The difference in output at these two totals times the contributor's weight is strictly smaller than the extra expense. This follows from strict concavity and its own maximizer lying at or below $n_*$. Taking the maximum with $y$ can only reduce that gain. The trimmed action strictly improves the payoff. When $x\ge n_*$ the same comparison rules out every positive contribution. This proves the induction, including mixtures and a finite choice of who goes next. A promise to make more of the **same** voluntary contributions later cannot take a process through that limit.

Without individual caps define
$$
                 T_S=D(n_*)-n_*/W,\qquad
                 T_J=\max_{x\in[0,\bar x]}\{D(x)-x/W\}.              \tag{2}
$$
The second is precisely the joint price in (2)–(3) of 473 for this technology. Since the maximizer at $W$ is at least $n_*$, $T_S$ is the maximum of the same function restricted to $[0,n_*]$. Any floor $y>T_S$ prevents all investment. Indeed each owner can guarantee itself at least $w_i y$ by giving zero throughout. Summing gives
$$
              E\big[W(D(x)-y)_+-x\big]\ \ge\ 0.
$$
Every positive feasible total through $n_*$ would give a strictly negative integrand, impossible even with lotteries and strategic delays. Thus A can keep its final price arbitrarily close to $T_S$ from above for **any** such schedule. This bound does not rely on a particular way of dividing the work.

## Attaining the upper price without joint verification

Give each owner one turn, placing a largest weight last. Initially take funding sufficient for any required individual contribution. At that last turn, against a total $x<n_*$, the choice is between doing nothing or reaching $n_*$. If $D(x)>y$, reaching $n_*$ strictly wins. Otherwise compare $n_*-x$ with the value $w_i(D(n_*)-y)$ of a successful improvement. Thus after any undominated earlier contributions the final outcome can only be $y$ or $D(n_*)$ in the case $y<D(n_*)$. At a tie select completion for the derivation from below, or use strict slack. The earlier investors need know only the effective stage reached and the costs and willingness relevant to the next turns.

For clarity, write $b_i=w_i(D(n_*)-y)$ and take $y<T_S$. Then $\sum_i b_i>n_*$. By backward induction, when the remaining amount is strictly below the sum of the remaining willingness bounds, successful completion follows. A current investor can choose a contribution strictly below its own bound that leaves strictly less than the later sum, or finish if necessary. The last mover's decision was just checked. Any failure would leave this investor at most $w_i y$, strictly worse than the successful option. With a positive remaining amount exactly equal to the sum, using weak completion gives every remaining investor its refusal payoff and supports all the needed contributions. This also specifies best responses at threshold histories. More explicitly, in the binary continuation with completion on ties the first investor that needs to contribute gives the least nonnegative amount that leaves at most the later sum. When this exceeds its own bound it gives nothing. No one can gain by spending extra. These are actual voluntary choices, including the right to stop after earlier inputs are lost.

At $y=T_S$ in the nondegenerate case $n_*>0$, a first owner needed for completion can refuse on its equality, with the later completion rules unchanged. It gets the same payoff without spending. If $n_*=0$ all effort already stops at zero. This supports the deterring threshold, or use the infimum with strict deterrence. With several movers and continuous amounts, requiring rejection at **every** inner tie can remove a least sufficient contribution. A rule to complete on inner ties or finite price steps with small slack is material. A lower price gives the actual outcome $D(n_*)\ge T_S$ and does not beat the deterring price for A. Consequently (2) is a sharp bound on the maximum price that voluntary schedules of this kind can induce. The best schedule needs one turn each, access to a sufficiently well-funded final contributor and earlier contributions that cannot be diverted. An ability to agree on a program for the entire allocation would be stronger.

## How much does sequencing lose?

Take
$$
                 D(x)=h_0+a\sqrt{2x},\qquad a>0
$$
on an interval reaching all the maxima. This is the inverse of a quadratic bill for raising the outside price. With $w_*=\max_i w_i$ the sharp prices are
$$
 \begin{split}
 n_*&=a^2 w_*^2/2,\qquad T_J=h_0+a^2 W/2,\\
 T_S&=h_0+a^2\left(w_*-\frac{w_*^2}{2W}\right),\qquad
 \frac{T_S-h_0}{T_J-h_0}=1-(1-w_*/W)^2.                             \tag{3}
 \end{split}
$$
With two owners and the more willing last, voluntary work gets at least three quarters of the joint **gain** for this shape, exactly three quarters for equal weights. With $n$ equal-weight constituencies and fixed total willingness the ratio is $2/n-1/n^2$. Dividing authority can be costly even when no time or effort is spent communicating. A single independent holder with a strong concern for the common result can reduce this loss, as can an ordinary institution that actually pools the right to spend. Dividing a fixed human total into more individual claims also makes an adequate minimum **for each recipient** a separate constraint.

The ratio is specific to the shape. If $D'(0)w_*\le1<D'(0)W$ with a finite right derivative, then $n_*=0$ while a small positive joint investment is strictly beneficial in aggregate. Voluntary contributions in any finite order are completely ineffective. Strict inequalities persist under small changes of marginal productivity. This can occur for an ordinary diminishing-returns project with finite initial productivity. It is a reason to look for an affordable way to make finishing an identifiable small project valuable to its last contributor.

## Exact capacities for two owners in a specified order

Let owner 1 start, with budget $L_1$, owner 2 finish, with budget $L_2$. Truncate budgets at physical capacity. For each first contribution $x\in[0,L_1]$ set
$$
 q(x)=x+\min\{L_2,[n_2-x]_+\},\qquad
 B_2(x)=D(q(x))-(q(x)-x)/w_2 .
$$
Without the incumbent floor this is owner 2's best total and net price by concavity. With that floor the last owner compares $B_2(x)$ with $y$, giving the stated additional input if it improves on stopping and otherwise retaining the fallback. Here $B_2(x)\ge D(x)$. The exact infimum for deterrence by A is
$$
       T_{12}=\max_{0\le x\le L_1}
                \min\{D(q(x))-x/w_1,\ B_2(x)\}.                     \tag{4}
$$
To check this, for $y<T_{12}$ choose an optimizing $x$. Owner 2 completes (or there is no additional input needed) and owner 1 can secure at least $T_{12}$ net. For $y>T_{12}$ owner 2 will not make an improvement unaided. Any positive first input followed by completion either yields at most the floor net to owner 1 or would require owner 2 to prefer stopping. A first input alone cannot help either, since both terms inside (4) are at least $D(x)-x/w_1$. Thus the earlier posted floor can prevent any actual spending, with the threshold convention at equality as above. The upper value cannot decrease with either capacity. Increasing $L_2$ improves or preserves both the maximal last net and the output used to compute the first net.

At fixed $L_2$ the least required $L_1$ for target $t$ is exactly the smallest $x$ for which **both** terms inside (4) reach $t$. The three possible intervals give the following cases.

* below $n_2-L_2$, use $q=x+L_2$,
* from $\max(0,n_2-L_2)$ through $n_2$, use $q=n_2$,
* above $n_2$, use $q=x$.

Intersect each with feasible choices. On each piece the two tests are concave superlevel conditions. In the middle interval the least candidate is
$$
             \max\{0,n_2-L_2,n_2-w_2(D(n_2)-t)\}
                    \le \min\{n_2,w_1(D(n_2)-t)\}.                  \tag{5}
$$
The left side is the needed funding when the inequality holds. Compare with the two other intervals before declaring a minimum. With $L_2\ge n_2$ and ample first funds, (4) reduces to the larger of owner 1's stand-alone net price and $D(n_2)-n_2/W$. A stronger last contributor attains (2). These are funding levels when an earlier floor can preempt the work. Prices paid to keep that much work available still count as costs in a developmental comparison.
