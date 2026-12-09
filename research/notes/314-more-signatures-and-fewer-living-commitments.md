# More signatures and fewer living commitments

In the procurement example, cheaper goal checks raise the number of voluntary installations per working site from about 8 to 19 per hundred seasons. The fraction of producers operating under the agreed goal falls from about 82% to 52%. Here is the population accounting, including what happens if the next firm inherits a working image and if successful suppliers leave more copies.

## Count decisions before counting descendants

Use a large population of sites with the state-dependent service markets of [notes 309–313](309-what-would-a-verifier-or-ordinary-operator-be-selling.md). For exact frequencies take a deterministic population law with independent draws represented by their conditional proportions. Suppliers are locally available and draw their costs separately in each market. They can repeatedly enter whenever profitable. Cross-site scarcity of the same crew would change their payoff calculation. No producer can influence its own future market by altering the population share in this version.

Write $x$ for the fraction holding the active objective **before** the current decisions. In the two opening states let the end-of-season probabilities of holding it be $\alpha,\sigma$ respectively. These are obtained from actual bids and decisions, including anticipated future use. For the basic late and advance markets $\sigma\ge\alpha$. The verification score is weakly higher for a holder, and the assignment probability increases in its score. A direct option of value $E>0$ is retained with probability at least $E$ in normalized units, while the fresh verification probability is at most its score, itself no larger than $E$. At $E=0$ that fresh score vanishes. Independent preparation, when chosen at a basic site, also implies retention by holders. For early public reversion by all, both end probabilities are instead the new acquisition probability.

The end stock is
\[
                         y=\alpha(1-x)+\sigma x .
\]
Without early decommissioning and reinstalling in the same season, agreed new changes occur at rate $(1-x)\alpha_{\rm agreed}$, private preparation at $(1-x)(\alpha-\alpha_{\rm agreed})$, and holder reversions at $x(1-\sigma)$. To count changes **induced** by the current contract apply the counterfactual in (5) of note 311. With early removal track that event separately. In [note 312](312-could-losing-a-goal-attract-better-bids.md), $\sigma$ can be positive even while the path of uninterrupted retention is empty. Taking a second snapshot would miss those reversions.

A live individual survives into next season independently with probability $0<s<1$. Its optimization has already used $\beta=s\delta$. It assigns no utility to a separate replacement's production. The survival draw follows all choices. A vacancy opens with probability $1-s$ and is filled even if no partnership formed. First let the vacancy receive a basic machine. The next opening share is $sy$, and the attracting end share is
\[
                      y_*=\frac{\alpha}{1-s(\sigma-\alpha)} .    \tag{1}
\]
This follows from the affine iteration with slope of magnitude at most $s$. If all holders keep the goal, $\alpha>0$ sustains active production despite attrition. If $\alpha=0$, mortality eventually removes every active lineage under basic replacement. The same survival rate can have a further effect through $\beta$ on the choice probabilities. Equation (1) alone measures the accounting effect.

### What cheaper verification does to a working population

Use the last advance-procurement example of [note 313](313-can-ordering-before-reservation-reverse-the-effect-of-competition.md). Take $s=0.9$ and $\delta=7/9$, so the assumed continuation factor is $0.7$. Only negotiated installations activate originals here. Applying (1) gives:

| External verification score | Initial owner's chance of adopting | Holder's chance of keeping | Agreements changing an owner per site | Active at the end |
| ---: | ---: | ---: | ---: | ---: |
| 0.8 | 0.30949 | 1 | 0.08176 | 0.81759 |
| 0.9 | 0.35213 | 0.71356 | 0.18673 | 0.52190 |

The second system has both a higher conversion probability among originals and more originals seeking fresh installations. In each hundred sites about $13.45$ holders revert voluntarily per season, while about $5.22$ active goals disappear through replacement. The $18.67$ new decisions to change cover these two flows. The original producers also gain more discounted red output in the second market. A policy aimed at increasing signed decisions, increasing active goals and increasing prior-goal gains would have three distinct objectives.

## Allow the more reproducible lines to spread

Suppose after production an image is copied from a parent site, independently for each vacancy. The parent pool includes retiring sites. A parent has nonnegative reproduction weight $W$, with positive finite mean $b_i$ conditional on **opening** state $i$. It can depend on actual jobs, roles and production. It represents the number of accessible working copies, invitations to reproduce, or similar physical opportunities. Denote $g_i=\mathbb E[W{\bf1}_{\rm ends\ active}\mid i]$. Both quantities use the operating equilibrium. A chosen parent with an active image passes it on with probability $1-\nu$, a basic one gives rise to an active version with probability $\mu$, with $0\le\mu\le1-\nu\le1$. An inherited preference is a starting point. Its holder can decline to maintain it at the next opportunity. Neither a random variant nor transmission is a negotiated change by the newborn.

The next **opening** share is
\[
 F(x)=s[\alpha(1-x)+\sigma x]
  +(1-s)\left[\mu+(1-\mu-\nu)
          \frac{(1-x)g_0+xg_1}{(1-x)b_0+xb_1}\right].           \tag{2}
\]
The numerator and denominator weight actual copies. Replacing $g_i$ by the product of activation probability and mean fitness would require an extra independence assumption. Current producers care about output, the copying process about access to templates. No reproductive preference is required.

**Interior turnover.** If $F(0)>0$ and $F(1)<1$ there is a unique attracting interior share, obtained by clearing the positive denominator in $F(x)=x$. This holds even if the better-represented working templates come from the **less** likely opening type and the map is not increasing.

**Proof.** For either branch of (2) write $T=(1-z)p_0+zp_1$ with $z=x$ for survival or $z=xb_1/[(1-x)b_0+xb_1]$ for births. The two conditional probabilities in the latter branch are $p_i=\mu+(1-\mu-\nu)g_i/b_i$. In log odds $l=\log(x/(1-x))$ both choices have $dz/dl=z(1-z)$. Therefore
\[
       |dT/dl|=z(1-z)|p_1-p_0|\le T(1-T).
\]
For example the signed ratio of derivative to $T(1-T)$ is the difference of the two probabilities of opening in state one, conditional respectively on ending in the indicated type and its complement, with prior $z$. Its magnitude is at most one. Equality at a nonconstant branch requires deterministic opposite endpoints. Constant endpoint branches have zero derivative.

The function $u(1-u)$ is strictly concave, so averaging the two bounds gives $|dF/dl|\le F(1-F)$, strictly if the branch means differ. If the survival branch is nondeterministic at an endpoint its own inequality is strict in the interior. If it is constant zero or one, equality of branch means there would violate an endpoint premise. The remaining possibility $\alpha=0,\sigma=1$ forces $g_0=0,g_1=b_1$, so the endpoint premises require both forms of transmission error to be positive and the birth inequality is strict. These arguments use $\sigma\ge\alpha$.

Both endpoint images are interior, since $s>0$ and $\sigma\ge\alpha$ also exclude $F(0)=1$ and $F(1)=0$ under the transmission rule. Thus the absolute derivative of the new log odds in the old log odds is everywhere below one and tends to zero at either end. Continuity gives a uniform contraction. This proves convergence from both endpoints as well as the interior. No assumption that adoption itself directly raises fitness enters the proof.

### Count the sites that completed orders twice in the parent pool

Give a producer one accessible copy locally and one more on an executed partnership, for example a second working image at the customer's exchange. Under D copy the producer's own continuing status, not an appointed manager's temporary policy. Actual transmission of an active goal succeeds with probability $0.8$, with $\mu=0$. This is a specified dispersal process. Whether firms would pay to distribute a second copy or deliberately select those images is a different question.

Let $P_i$ be the order probability in opening state $i$. Here $b_i=1+P_i$, $g_0=2\alpha$, since all original installations accompany a job. In the first market $g_1=b_1$, since every holder retains. In the second $g_1=2\sigma$, since the only holders retaining are on actual partnerships. From (2) of note 313 and its D counterpart,
\[
\begin{array}{c|rrrr|rrr}
 a & b_0&b_1&g_0&g_1&x_*&y_*&(1-x_*)\alpha\\ \hline
 0.8&1.46359&1.76000&0.61899&1.76000&0.94114&0.95935&0.01822\\
 0.9&1.49770&1.77885&0.70425&1.42713&0.54872&0.55046&0.15891
\end{array}
\]
The last three columns use the unique solution of (2). Favoring reproduced agreements raises the active fraction in both of these markets relative to fresh basic replacements. Cheaper verification still results in **more new signatures and fewer active goals**. The magnitude and direction should be recomputed under another sourcing process.

## Can an active lineage spread when nobody signs a new change?

If $F(0)=0$, then $\alpha=\mu=0$ and no basic founder ever installs the goal. Let $b=b_1/b_0$, $q=g_1/b_1$, and suppose $F(1)<1$. For any $x>0$,
\[
          F(x)/x=s\sigma+(1-s)(1-\nu)\frac{bq}{1+(b-1)x}.       \tag{3}
\]
If the limit at zero is greater than one, a small introduced fraction grows, and every positive initial share converges to the unique positive root. Otherwise it decays to zero. Indeed a limit above one requires $b>1$ by the value at one. The ratio then decreases, while $F$ itself is increasing. If $b\le1$ the ratio is everywhere below one given $F(1)<1$. This gives both the invasion and the extinction tests. When $0<F(0)<F(1)=1$, apply the same calculation to basic holders by switching labels. If both endpoint images equal one, the entire next population is active. If both endpoints are fixed, $\alpha=0,\sigma=1,\mu=\nu=0$, and ordinary proportional selection favors the higher-copy type, with constancy at equal copy weights.

For a simple example use late bidding with $G=1,a=0.1,t=0.25,k=0.4,\tau=0.8,\beta=0.5,m=0.52$. At $\theta=-0.2$ both fresh verification scores are zero. Compatibility protects $0.8$ on the $80\%$ of holder dates with that option, and $0.5(0.64)-0.52=-0.2$. Thus $\alpha=0,\sigma=0.8$ under the unique continuation values. Set $s=0.6$, $\delta=5/6$, $\nu=0.1$. If an active end image has twice the available working copies of a basic one, $b_0=1$, $b_1=1.8$ and $g_1=1.6$. Equation (3) at rarity gives $0.48+0.36(1.6)=1.056$. Starting with any positive share, the opening fraction approaches $7/52$ and the end fraction $7/65$. With equal copy weights the same retention choices give $0.48+0.36(0.8)=0.768$, so a seed dies out. With no seed, both systems stay at zero.

The two-copy advantage in this last comparison could require a compatible second headquarters authorized to reproduce a working image. It is a sufficient opportunity, with deliberately constructing it still to be explained. Similarly a paid outsider's ability to keep offering better equipment requires a return on the development expense. A high share by itself cannot establish who found it useful to build the institution.
