# How often the costly components must be tested

**E12, a sharp version of the pilot test.** A mandatory short use that gives no valuable output to the supplier can be surprisingly effective. Here we price **unequal** access to tests. The user needs less coverage than the sufficient condition of [463](../notes/463-how-small-a-real-pilot-can-select-the-useful-deal.md) when the supplier's gain on the whole deal is large. The result allows all further inspections, with no promises about undertaking them. It uses the independent possibility of working service at precisely the observed history. We also exhibit a case in which paying more for the pilot can undo selection.

## Conditions and minimum

Keep the game, payoffs and notation of [463](../notes/463-how-small-a-real-pilot-can-select-the-useful-deal.md), now with $N\ge2$, $0<\rho<1$, $K(S)=F+\sum_{i\in S}c_i$ on nonempty sets, $F>0,c_i\ge0$, $G>C=K(I)$, and a positive minimum cost of another test. Weaken (1) there to
$$
                   K(S)>g\mu(S)\quad
                   (\varnothing\subsetneq S\subsetneq I).            \tag{1}
$$
This holds in particular at $g=0$ or $g\le F$. No partial preparation pays the whole investment out of the pilot alone. Every unit has positive sampling probability.

Then every equilibrium of the continuation supplies the full service with certainty **if and only if**
$$
                             G\mu_i>c_i\quad(i\in I).                \tag{2}
$$
At weak inequalities a full-service equilibrium exists. At equality in at least one with no reverse inequality, there is also an equilibrium with omissions. Any strict reverse inequality makes sure full service impossible. Here and below sure service means probability one conditional on undertaking the pilot, under exact best responses. It includes both full preparation and actual acceptance. Whether the user initiates at all remains a separate comparison.

In particular the lower bounds on the sample probabilities depend on **the whole payoff from activation including the pilot**, even if the pilot is valuable only to the user. If H can access at most $\bar\mu_i$ probability on each unit, and otherwise allocate any unit mass, for the pure information case the test is feasible precisely when $\sum_i\bar\mu_i\ge1$ and $\bar\mu_i>c_i/G$ for all $i$. Indeed $\sum_i c_i/G<1$ leaves strict slack. Give each slightly more than its lower bound and distribute the rest up to the caps. To minimize a linear sampling bill, take the lower bounds first and fill remaining capacity in increasing order of price, respecting strict inequalities by arbitrarily small perturbations. Moving mass from a more costly to a cheaper nonfull component proves the infimum. Recheck (1) for a productive pilot. Costs here are for putting that random test in place before production, with no ability to skip it subsequently.

## Proof

If the user trusts every pass, the gain from any nonempty preparation is $\sum_{i\in S}(G\mu_i-c_i)-F$. This proves sufficiency for existence under weak inequalities, and necessity of those inequalities since every unit can be seen working under full preparation. If an inequality binds, mix a small probability of omitting just that unit into full preparation. The provider is indifferent. Conditional on any pass, the probability of any loss from immediate acceptance tends uniformly to zero with that mixing probability. The value of further information is bounded by the expected avoidable loss. With finitely many units, finite losses, a positive premium on a real offer and strictly costly further checks, immediate acceptance stays strictly best for sufficiently small mixing. Failure still leads to rejection. This proves the equality statement.

For strong selection under (2), suppose some strategic partial preparation occurs. A pass on each unit occurs with positive probability because of the independent supply. Each unit must occur in **some** strategic partial preparation. Otherwise a pass on that unit would reveal full supply, and any strategic partial offer could add it for a strict gain by (2). Other tests can only increase the chance of activation on adding a working unit, since a detected defect always leads to immediate rejection.

Fix the equilibrium user strategy. On full supply, list the units on the path to acceptance, including the first draw. Let $w_B$ be the probability of an accepting path whose set of units is $B$. Random tests and stopping are allowed. A path with the same test results has the same probability under every configuration that supports it. The provider's objective as a function of $S$ is therefore
$$
         f(S)=g\mu(S)+(G-g)\sum_{B\subseteq S}w_B
                         -\sum_{i\in S}c_i-F\,\mathbf 1_{S\ne\emptyset}.       \tag{3}
$$
All rewards for successfully covering a set have nonnegative coefficients. For any two sets $A,D$,
$$
               f(A\cup D)+f(A\cap D)\ge f(A)+f(D).
$$
This follows term by term. It is strict if the sets are disjoint and nonempty, by the fee, or if a positive path $B$ is covered by the union but neither set covers it alone. Thus two maximizing sets have maximizing union and intersection and neither form of strictness is possible. Finite intersections of nonempty maximizing sets are nonempty.

Use this observation on the nonempty strategic preparations played with positive probability. Let $J$ be their intersection. It is a nonempty proper maximizing set. For each unit $i$, let $M_i$ be the intersection of all of them containing $i$. These are also maximizers. A pass on $i$ implies a pass on all of $M_i$, even in the independent branch. If a positive accepting path has set $B$, some $i\in B$ has $B\subseteq M_i$. Indeed, take the union of the maximizers $M_i$ for $i\in B$. If none alone covered $B$, the first union step that did so would give the forbidden strict inequality.

Choose a unit $k$ with $M_k$ maximal by inclusion and strictly containing $J$. One exists since every unit occurs and $J$ is proper. After an initial pass on $k$, H will do no further testing. To see this, every accepting path starting there would have $B\subseteq M_i$ for some $i\in B$. As $k\in M_i$, all preparations containing $i$ contain $k$, so $M_k\subseteq M_i$. Maximality gives equality. Every test on this path would be known to succeed. A list that ends in refusal even on full supply wastes its tests, since observing a defect also leads to refusal. Thus every costly continuation is dominated by the corresponding immediate decision. This uses the fact that an independent full batch has positive probability and all-success lists are played with their usual probabilities on that batch.

Finally $J$ earns at least zero since staying out is possible. By (1) some positive accepting path uses only $J$. As its units always pass together, H must accept immediately with positive probability after some $j\in J$. Its unnormalized gain from accepting after $j$ is nonnegative. In passing to the same calculation for $k$, the full-supply terms remain, and some strictly negative terms from missing $k$ drop out. Formally, compare the sums of probability times activation premium over preparations containing each unit, before division by the probability of working and with the independent draw probability factored out. Since $k\notin J$, the new sum is strictly positive. H must accept immediately with certainty on a pass at $k$. Adding $k$ to $J$ now increases (3) by at least $G\mu_k-c_k>0$. This contradicts maximality of $J$ as a payoff choice. If no strategic nonempty offer occurs, every pass implies full supply and a strategic full offer earns $G-C>0$. This finishes the proof.

## When the first use itself pays too well

Let $\mu=(0.8,0.1,0.1)$, $F=0.5$, $c=(0.4,0.8,0.8)$, $G=10,g=4$, $\rho=1/3$. A full offer gives H a premium of one and every partial offer a loss of one relative to its fallback. Further tests cost more than one. Condition (2) holds, and yet a strategic supplier can mix equally between preparing units $\{1,2\}$ and $\{1,3\}$. After unit 1 passes, H expects a loss and refuses. After 2 or 3 passes it is indifferent and activates with probability $2/3$. The more common first use alone gives $3.2$ on unit 1 against a cost including setup of $0.9$. Each extra working unit costs $0.8$ and gives $0.1(4+6\cdot 2/3)=0.8$. No other configuration pays more. This checks an equilibrium where a very useful pilot finances partial service and leaves the risk with the user. A pure information trial with the same $G$ repairs selection by (1)–(2) **if** delaying the supplier's return until activation is feasible. Equal sampling works here even with $g=4$ by [463](../notes/463-how-small-a-real-pilot-can-select-the-useful-deal.md), since $c_i<C/3$ for all three units.

This is a lower bound on access in a defined class. Its attractive feature is a proportional allocation that spends checks where cheating would save real work. Its demanding feature is that the draw reaches the actual prepared opportunities before they can be changed. A supplier who knows the next index can prepare that index alone. A surviving independent chance of genuinely working service gives a strong conclusion for exact inference. The amount of evidence needed against near-indifference, noise or inaccurate best responses can be much higher.
