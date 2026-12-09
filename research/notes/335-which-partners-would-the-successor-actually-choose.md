# Which partners would the successor actually choose?

A price for the power to change partners can look exactly like the price of insurance against a later need. There is a way to distinguish them **without seeing all later production values**. Offer the founder different combinations of available partners, and also establish how frequently the successor would leave on each menu. When the two prospects are never attractive at the same time, these extra observations identify the value the founder assigns to having at least one effective alternative. This remains possible even when the successor's new interests sometimes make its choice materially worse for the founder.

## The setting in which comparisons across menus are justified

A district can continue an existing shared service, denoted by $0$. It can purchase the right for its successor to choose from a subset $S$ of a finite list $N$ of named replacement partners. The $0$ option is always available. Each offered replacement has already made a willing, enforceable offer to accept a switch, with any charges for using it included in the consequences. A supplier might sell unused access to its route in advance of weather, when unused water and service capacity are cheap. A name on a list whose owner can still refuse all actual transfers is insufficient. The candidate power being priced here is **the ability to replace an assigned partner**, over and above any fixed right to stop and operate alone.

For the following comparison the same partners offer the same terms, with the same joint distribution of weather and other opportunities, on every menu containing them. The future office acquires the same information. It has a consistent ordering of the available actions in each realized circumstance, using a fixed resolution of ties. Allow it to have the bargained preference, an unknown different preference, or the founder's original ranking. What matters here is that for fixed circumstances adding an available but inferior option cannot change which existing option it chooses. Later negotiation and conflict can be included in the payoffs of each branch if their laws have this invariance. A supplier able to reprice in response to competing offers can invalidate the comparison. A market experiment would have to hold those terms fixed or model the change directly.

Let $V(S)$ be the founder's extra willingness to pay for menu $S$ over the empty list in earlier work units, including whatever material changes the actual successor makes. Let $P(S)$ be the probability it actually chooses a replacement over $0$. Both are zero on the empty list. Write
\[
             V(S)=\mathbb E\,g(a(S))+\rho{\bf1}_{S\ne\varnothing}.
                                                                    \tag{1}
\]
Here $g(a)$ is the founder's material value of the action relative to $0$, state by state, including all partner responses and working costs. We have $g(0)=0$. In particular, $g$ can have either sign even when the successor acts optimally under its own objectives. The procedural component in (1) is for having **at least one** guaranteed alternative, regardless of how many of the offered partners the future office happens to prefer that year. This is one reading of an exit right. If a founder pays separately for diversity, price guarantees or a familiar partner's identity, those are additional unknowns.

## Two partners and a quantity the founder can learn

With options east and west let $h=P(E)+P(W)-P(EW)$. This is exactly the probability that both would be chosen over $0$ separately. In a circumstance where just one is preferred to staying, adding the other changes nothing. Where both are preferred, the material contribution counted twice by the two separate offers, then corrected for the joint menu, is precisely the founder's gain from the *less preferred of the two according to the successor*. It follows that
\[
   V(E)+V(W)-V(EW)
       =\rho+\mathbb E[{\bf1}_{\text{both preferred}}\,
                              g(\text{successor's second choice})]. \tag{2}
\]
Thus with $h=0$ the left side equals $\rho$ exactly. With $-L\le g\le M$ it puts $\rho$ between the left side minus $Mh$ and the left side plus $Lh$. If the decision makers agree about which options improve on $0$, the second term on the right is nonnegative and the upper bound tightens.

For example, the east partner can use the available head of water in $40\%$ of seasons and saves three units then. In all other seasons the west partner saves two. Both can still supply service on the other dates at higher operating cost than staying. Assume the successor prefers exactly the efficient replacement in each state. Suppose the founder's three prices are $1.45,1.45,2.65$. Looking only at prices, the two partners could share some material value in a third type of circumstance. When the fractions leaving are $0.4,0.6,1$, the overlap is zero, and the assigned value of an effective replacement right is $0.25$. No estimates of three units or two are needed for this inference. If the only information is $h\le0.02$ and either alternative can change the material evaluation by at most four, the interval is $[0.17,0.33]$.

A single prepayment for a menu might yield only a lower bound on $V(S)$. Formula (2) uses reservation prices, for instance the thresholds at which each founder would be indifferent to a credible quoted offer. With price intervals take the worst combination of upper and lower endpoints, remembering the minus sign on the joint menu. The comparison also needs observations about the same kinds of sites before selection into contracts. An observed frequency of switching only among sites willing to buy that particular menu may have a different distribution of circumstances.

## Any finite number of possible partners

For each nonempty $G\subseteq N$ define $b_G(S)={\bf1}\{S\cap G\ne\varnothing\}$. Every function $H$ with $H(\varnothing)=0$ has unique real coefficients
\[
 H(S)=\sum_{G\ne\varnothing} w_G(H)b_G(S),\qquad
 w_G(H)=\sum_{D\subseteq G}(-1)^{|G|-|D|}
                             [H(N)-H(N\setminus D)] .             \tag{3}
\]
Indeed the difference in square brackets sums the weights of the nonempty subsets of $D$. In the alternating sum every proper subset of $G$ cancels. This is ordinary finite-set inversion. For prices with aligned future preferences its nonnegative version is the coverage representation.

In a particular circumstance list the acceptable replacements in successor order $a_1,\ldots,a_m$. Here “acceptable” means preferred by the successor to the default according to the stated decision rule. Define $G_k=\{a_1,\ldots,a_k\}$, put $g_{m+1}=0$ and use $g_k=g(a_k)$. Then
\[
        g(a(S))=\sum_{k=1}^{m}(g_k-g_{k+1})b_{G_k}(S).           \tag{4}
\]
If $a_j$ is the highest-ranked available replacement, the last sum begins at $j$ and telescopes. With no chosen alternative it is zero. The leaving indicator itself is just $b_{G_m}$, or zero if none is acceptable.

Consequently $q_G=w_G(P)$ must be the probability that **exactly** group $G$ is acceptable. These numbers must be nonnegative, with sum at most one. The unassigned mass has no acceptable replacement. Also
\[
 w_N(V)=\rho+\mathbb E[{\bf1}_{\text{all acceptable}}g_m].
                                                                    \tag{5}
\]
The opportunity term in (1) contributes to $w_N$ alone. If $q_N=0$, a higher-order version of (2) identifies the price of that specific right even with a changed successor. If $q_N$ is small the same bounded-gain test applies. With $n$ partners this use of (3) can require $2^n$ menus and can amplify errors in the input prices. A controlled two-partner comparison can be more informative than a long roster with unknown overlap.

## A stronger test when the rankings agree

Assume the successor maximizes the same material values the founder predicts, and every option ranked above default gives a strictly positive gain bounded by $M$. Put $w_G=w_G(V)-\rho{\bf1}_{G=N}$. The following is a necessary and sufficient test of that interpretation for specified $V,P,\rho$ in the freely variable hidden-value model. In addition to the probability conditions above there must be nonnegative numbers $u_{A,G}$ supported on $\varnothing\ne G\subseteq A\subseteq N$ satisfying
\[
  \sum_{A\supseteq G}u_{A,G}=w_G,\qquad
  \sum_{\varnothing\ne G\subseteq A} u_{A,G}\le M q_A,\qquad
  u_{A,A}>0\ \text{if }q_A>0 .                                    \tag{6}
\]
The bound is on the gain from an exercised option. Replacements that are never acceptable may be strictly worse than staying.

For necessity, sort material gains as in (4). The terms are nonnegative, sum to the greatest gain and have a strictly positive last term whenever the acceptable set is nonempty. Average the contribution at $G$ over the histories with full acceptable set $A$ to obtain $u_{A,G}$.

For sufficiency, in circumstances of mass $q_A>0$ give every option in $A$ a common base gain $\delta_A=u_{A,A}/q_A$. Give options outside $A$ a negative gain. Out of the group's mass $q_A$, allocate mass $u_{A,G}/(M-\delta_A)$ to each proper nonempty $G\subset A$ and raise exactly the gains in $G$ to $M$ there. Leave all acceptable options at the base level in the remaining group mass. The row bound ensures there is room, including the case $\delta_A=M$ in which no extra group is needed. Resolve equal positive gains by a fixed ordering. These histories reproduce both the full acceptable set frequencies and all the contributions in (4), proving sufficiency. This construction allows the material states to be chosen freely. Known hydrology or a shared budget across several simultaneous users can restrict them further.

With **prices alone** and aligned rankings the simpler test is $w_G\ge0$ and $\sum_G w_G\le M$. Necessity follows from (4), sufficiency by giving each set $G$ a circumstance of probability $w_G/M$ with those replacements worth $M$ and all others inferior, for $M>0$. At $M=0$ the material component must vanish. In the example the three price coefficients at $\rho=0$ are $1.20,1.20,0.25$, satisfying the prices-only test at $M=4$. Its overlap component demands positive probability of a circumstance in which both are acceptable, ruled out by the observed leaving rates.

## Why the agreement about rankings matters

If material gains in the founder's ranking can have either sign and there is no common bound, **every finite price table** at $\rho=0$ can be generated with a successor who cares about a neighbor and a founder who cares about home alone. For each nonzero signed coefficient of $V$ in (3), give its set $G$ its own circumstance with positive probability $p_G$, the probabilities summing to one. Every replacement in $G$ has home gain $w_G(V)/p_G$ and enough additional neighbor output to make it strictly preferred by the successor at a single fixed positive weight. All other replacements are worse for both. The successor's chosen material delivery to the founder contributes the signed coefficient of $b_G$. Large initial stores and project opportunities can realize these finite differences when no independent physical bound is imposed. A zero table just requires no valuable replacement.

This last construction is deliberately permissive about hidden material states. It is a limit on inference from prices under that freedom, and a reason to seek joint observations about actual use or to bound the resource range. The representation in (6) is a stronger comparison than freely fitting an unexplained taste for choice on each menu. Which opportunities were actually available, on which terms, and to whom remains a physical and institutional question.

## Prior work

[Sources L139–L140](../LITERATURE.md) give the coverage transform and a precedent for combining observations on menus and later choice. Equation (3) uses the usual coverage coefficients. The question here concerns two potentially different evaluators, a priced right and a coarse observation about actual exercise.
