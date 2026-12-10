# How far a small last service can carry an exchange

**E12, a structural bound and attaining schedules.** Imagine a joint process with alternating contributions. A new specification from a user is worth something to a producer immediately. A processed result is worth something to the user immediately. The next specification needs the result. Each contribution consumes resources, and either owner can keep what has already been received and stop. How much of this work needs costly assurance? Under a particular timing, the amount that must be dependable on the **last** step falls geometrically with the number of useful exchanges that can precede it.

## Measured services and the last decision

The users H can perform work costing $x$, worth $rx$ to A. A can perform other work costing $y$, worth $sy$ to H. Take $r,s>0$ and $q=rs>1$. The goods are measured at the respective owners' fixed conversion rates. Greater value comes from the ability to perform a complementary operation, for example a small amount of interpretation making an otherwise idle processing batch useful. This is a linear segment with sufficient capacity. The work consumes the indicated resources. A separate upper bound on each source product is essential when scaling. Let $X,Y$ be the total work of each kind. The original gains from the actual services are
$$
       U=sY-X,\qquad V=rX-Y .
$$
Initial prices for the apparatus, ordinary registration and consumption of scarce time will be charged separately. The owners start with these distinct linear objectives. A refusal at a local step preserves earlier receipts, releases the remaining effort and can end the project. No earlier forfeiture or automatic subsidy is counted in this comparison.

There are at most $n\ge1$ ordered pairs of decisions, H then A in each. At the last A decision a quantity $e$ can be made dependable, with the following two implementations.

- A can commission a device or ordinary delegate that effects this one local use if the terminal input is received. The cost of actual service $e$ is still paid on delivery. The operative restriction is local. Put $\theta=0$.
- A can agree **before the process** to value the user's actual final service by $\theta$ per unit of its own effort up to a specified amount $e$. Thus its objective gains $\theta\min\{D_f/s,e\}$ for terminal output $D_f$ the human users can direct. Take $\theta>1$. The holder chooses to supply up to the cap, paying $e$, even standing alone at the final opportunity. A principal formerly preferring to withhold that service now strictly prefers delivering it on a feasible pair of otherwise identical histories. This is a real preference change over outcomes. A controller that merely directs the same work and leaves the original ranking intact belongs in the first comparison.

The price, feasibility and persistence of either arrangement are essential further questions. Here the new interest attaches to a **distinct final use**. For example the last result allows a named user to run a final job at its own choice, while earlier results have separate uses. Earlier work cannot produce that result by itself. Knowing that the assignment will persist through the sequence is a strong assumption. A later acquisition of that interest can also have a price, and a cheaper way to produce the same result can change the value of walking away.

## A necessary condition even with adaptive terms

Let $X_i,Y_i$ be the remaining totals starting with the H decision of round $i$. Initially take deterministic amounts with $x_i=X_i-X_{i+1}$ and $y_i=Y_i-Y_{i+1}$. After each action that owner has paid the cost and the recipient can keep the return. H can decline a step before paying it. A can decline any step before the last after receiving the current human input. Comparing to these options requires
$$
       X_i\le sY_i,\qquad Y_i\le rX_{i+1}+\theta e\quad(i<n).
       \tag{1}
$$
The first inequality also applies at $n$. In the second inequality the receipt $rx_i$ has already been obtained. An ordinary holder cannot count a gain from some other holder's preferences. An owner with the new interest counts its utility from **one** future terminal result. It cannot count the result twice in a given continuation.

Use the same argument with expectations whenever the game has public or private information. At each history where a current decision is voluntary, compare its expected continuation with keeping earlier receipts and stopping. Multiply by the probability of reaching that decision, then sum. Pad stopped paths by zeros. If a decision is costless and silent, the same bound follows at the next voluntary decision by that owner, or from nonnegative receipts when it has no further costs of that kind. The final delivery on a realized path is at most the dependable quantity exercised on that path. Use its expectation for $e$ when all final service has the indicated terms. More generally use a bound on the mean final service and on the additional expected utility relative to exit, $\theta e$. For example an unchanged owner who could costlessly cancel any excess at the last step would deliver no such excess. These conditions require the ordering of moves, the options to stop and the bound on the last stake. They permit arbitrary selective release, public draws over terms and intermediate information. If extra payments or irrevocable input releases remove an exit option they must enter the argument separately.

Substitute the first inequality in the second. Since $Y_n\le e$, downward induction gives
$$
 \begin{split}
       Y_i&\le qY_{i+1}+\theta e,\qquad
       Y\le B_n(\theta)e,\\
       B_m(\theta)&=q^{m-1}+\theta\frac{q^{m-1}-1}{q-1}.
 \end{split}                                                        \tag{2}
$$
The $q$ comes from the two actual conversion opportunities. The additional term allows the installed owner to attach value to keeping open the last job. A transfer or a promise over which no party has any incentive or authority at the end gives $e=0$ and hence zero first-hand exchange throughout this finite class. This is a reason to price a *small* positive last stake, and to examine other instruments that affect (1).

## A matching construction

Let the required $X,Y>0$ give $U,V\ge0$. Suppose the parties can prepare a sequential process with precisely the indicated lots. At each step the recipient can tell that the lot was actually made available. Skipping a step prevents the rest of **this** process. There is sufficient working stock, no extra bill per step for now, no cheaper continuation from a partial lot, and the last implementation remains effective. At a tie choose to perform. Then the smallest dependable quantity for these totals is exactly
$$
                           e_*=\frac{Y}{B_n(\theta)} .                \tag{3}
$$

For $n=1$ just use the stated totals. Otherwise set $Y_i=B_{n-i+1}(\theta)e_*$ for all $i$, $X_1=X$, $X_i=sY_i$ for $i\ge2$, $X_{n+1}=Y_{n+1}=0$. The successive differences are nonnegative. In particular
$$
          X-X_2=(V+\theta e_*)/r,\qquad y_n=e_* .
$$
Both earlier participation tests hold, the first with slack $U$ initially. All other quantities in (1) bind. The final input is worthwhile for H up to the value of the last service. A at the end prefers supplying it under the changed objective, or delivers it through the device. Apply backward induction to obtain the prescribed choices. A failure to start preserves $U=V=0$ in incremental units. The initial A decision to commission this arrangement uses $V$ **before** paying implementation and other bills, with no credit for $\theta e_*$.

If $U,V>0$, strict interior incentives can approach (3). In the construction use $r'<r,s'<s$ close to the actual rates, $r's'>1$, retaining $r'X>Y$, $s'Y>X$. With $n>1$ every human continuation now gains at least $(s-s')Y_i>0$ beyond the weak checks, and every voluntary A continuation before the last gains $(r-r')X_{i+1}>0$. The slightly larger last quantity converges to (3). At $n=1$ there is no such earlier A test. The original owners still have to fund the arrangement and get enough to prefer it to other offers. Strict action incentives cannot be inferred from a weakly optimal price.

If the requirement is a human net gain $T>0$ with provider gain at least $v\ge0$ instead of fixed totals, inversion gives
$$
        Y=\frac{rU+V}{q-1},\qquad X=\frac{U+sV}{q-1},
        \qquad e\ \ge\ \frac{rT+v}{(q-1)B_n(\theta)}.                \tag{4}
$$
The bound is attained in the same class at $U=T,V=v$. It also bounds mean gains. A probability requirement alone gives a different test. If H gains at least $T$ with probability at least $1-\eta$ and has a guaranteed lower bound $-l$ otherwise, replace $T$ on the right by $(1-\eta)T-\eta l$ for a necessary bound, using nonnegative initial mean participation too. Achievability can depend on which information arrives before a new refusal. A deterministic contract with $U=T$ meets the stronger requirement of no shortfall.

## The interpretation of the bound

At $r=s=2$, $T=v=3$, the required amounts are $X=Y=3$. The least ordinary final service is three with one round and $3/16$ with three. For a changed owner with $\theta=2$ it is three with one round and $3/26$ with three. The entire service bill is still three on each side. One must compare prices of securing those smaller amounts, scheduling extra handoffs, producing the matched service and making an offer the users can actually secure. An ordinary instrument placing a comparable gain at risk on earlier exits changes the bound for ordinary implementation too.

A plausible source of the linked steps is a pair of independently operated facilities producing intermediate results that both have immediate use and enable a new input for the next operation. A delivered local capability may have to be exercised to produce that next input. A mere *promise* to stop on any deviation is more demanding when fresh trade is still profitable. In particular, if a later step can be provided on its own after a skipped delivery, its entire value may cease to secure the earlier one. The next question is what must physically connect the lots, what if anything has to be seen, and whether either owner would pay to create and maintain those conditions. The bound remains necessary in the absence of a physical connection so long as the indicated walk-away choices persist. The construction above uses the connection in proving sufficiency.
