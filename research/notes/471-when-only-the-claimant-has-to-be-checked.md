# When only the claimant has to be checked

**E12, pricing a verification procedure.** A supplier that claims to care about human outcomes may be the only one worth checking. In the market in [470](../notes/470-screening-an-interested-bidder-without-seeing-its-objective.md), requiring it to use an inlet with an actual inspection can be valuable even if the inspection sometimes checks a claim everybody believes. Letting it merely ask for an inspection gives a different result. Here we derive the difference and price the right to bind the check.

## Committed inspection after a request

In the pricing game of 470 let the interested holder request the human job without losing the option of dispatch upon refusal. Allow A to bind itself to inspecting with a probability that can depend on the requested procedure. Until inspected, a copy can take the same actions. A completed inspection correctly identifies the holder's ability and willingness to exercise the order option. Its cost is $c$ per occurrence. Optional security $P\ge0$ is the maximum loss a false claimant can be made to bear upon detection. Include foregone uses and setup if such security has to be made available. No additional cost of presenting true security is assumed here. A cannot extract payments from a party that does not claim. Verification is the only direct information source. Use the same assent and indifference conventions as in 470.

Let $q$ be the probability of a paid inspection conditional on the interested type. Let $s$ be its expected private gain, at most $L$. By mimicking its uninspected path, the ordinary holder can secure at least
$$
                    \max\{0,s-q(L+P)\}.                             \tag{1}
$$
To see this, couple decisions, messages and all random draws up to the first inspection. On an uninspected path the ordinary holder obtains the same private reward. On an inspected path the interested holder obtains at most $L$ and the ordinary holder can avoid a loss larger than $P$. This argument requires the **whole realized** private reward to be bounded above by $L$, including the value of any earlier positions. The maximum loss includes any irrevocable contribution made before inspection. Once the effective response is learned, additional tests of the same object have no information value.

As in (1)–(2) of 470 the interested holder can demand $S$ in total value, with $a=\alpha/\theta>\lambda$. It can always ignore a mechanism and send its own order. A's expected expense is therefore at least
$$
   \pi\{aS-(a-\lambda)s+c q\}
           +(1-\pi)\lambda[s-q(L+P)]_+.                             \tag{2}
$$
The check expense on ordinary reports is nonnegative. Negative $s$ cannot improve the bill. For $s\in[0,L]$ it suffices to try $q=0$ or $s/(L+P)$ by the two slopes, and then the endpoints in $s$. Define $q_*=L/(L+P)$ and $\tau=c q_*$. The result is the exact minimum
$$
       V_c(\pi)=\min\{\pi aS,\quad
                      \pi C+(1-\pi)\lambda L,\quad
                      \pi(C+\tau)\}.                              \tag{3}
$$
Use the two menus in 470 for the first two terms. For the third let B choose between making no claim and requesting the human job. The job supplies $y=(S-L)/\theta$ and value $L$ unless an inspection occurs and establishes an incorrect claim. In that event it supplies nothing and forfeits $P$. The interested holder takes the job and earns $S$. A false request would earn $(1-q_*)L-q_*P=0$. Under truthful selection the incumbent checks only a fraction $q_*$ of the interested holders. For $P=0$ **all** claims are checked and the asset needs no punitive authority. There must still be a way to route a claim through the check and to deliver conditional on its result. Actual forfeiture or release of an asset for a false or successful request is the stronger technology. A tiny additional test probability if $P>0$ or a small claim expense with compensation to the true claimant can deter a copy strictly with slack. An additional unit of security does not create an ability to inspect a different or hidden device.

If $\tau<(a-\lambda)L$, the checked request strictly wins for
$$
                    0<\pi<\bar p=\lambda L/(\lambda L+\tau).          \tag{4}
$$
Above $\bar p$ A uses the two paid jobs. The physical inspection frequency and the incentive for the original holder are different. A holder that has made the change gets $L$ on requesting the job even if its particular request is not sampled. A holder that kept the old objective can get only zero in expectation under this procedure. Thus for $0<K<L$ in 469, an independent $0<\rho<\bar p$ selects total probability $\bar p$ when these mechanisms are already available and A minimizes the stated bill. A randomizes between the checked request and the paid menu, choosing the former with probability $K/L$. The controlled award is $y$ at probability $\bar p$ on the stated tie convention. At $\rho>\bar p$ the applicant earns the job regardless of its own choice and avoids the expense of changing. At zero independent probability, ignoring a holder expected to be ordinary remains an equilibrium. This result uses the observed price and composition of the **actual** pool, with no learning about the individual before the permitted tests.

## The case for paying to make the check binding

If the check can still be freely skipped after a report, and **only** interested types request it, A would give them the human job without spending anything on inspection. A copy could then collect $L$. Here is an exact cost of that difficulty for $P=0$. Retain the interior interval $p_-<p_+$ from (4) of 470. Allow arbitrary costless reports before A decides how to proceed, and a single optional correct inspection before offering any menu. Without an inspection no additional information can be compelled except by a menu. A never loses the power to match a real rival order. Among the resulting equilibria at fixed prior, A can do no better than
$$
 V_u(\pi)=
    \begin{cases}
      \pi(C+c/p_+) & 0\le \pi\le p_+,\\
      \pi C+(1-\pi)\lambda L & p_+\le\pi\le1 .
    \end{cases}                                                     \tag{5}
$$
Both expressions are attained. There can also be equilibria with uninformative reports.

For proof let $x$ be the posterior after a report. Sequential minimization of A's cost gives
$$
 V(x)=\min\{x a S,\ x C+(1-x)\lambda L,\ x C+c\}.
$$
If any report with positive probability has $x>p_+$, an ordinary holder can obtain $L$ on that report, by taking the best private terms. This holds even at $x=1$ by copying the interested holder. Every report actually used by ordinary holders must then pay $L$, which requires $x\ge p_+$. Reports used solely by interested holders have $x=1$. Hence $\pi\ge p_+$ and A pays for $L$ at every report. The interested holder must be given its minimum $S$ at the optimum. This proves the second price, including when no inspection is ever used. If all positive-probability reports instead have $x\le p_+$, then $V(x)\ge x(C+c/p_+)$ by inspection of the three terms and $p_-<p_+$. Averaging the posteriors proves the first lower bound. The reasoning uses positive-probability reports in a finite alphabet. Equivalently the inequalities hold almost surely for posterior distributions and best replies at reports in use.

For attainability at $0<\pi\le p_+$ let every interested holder make a request, and let an ordinary holder do so with probability
$$
                          \frac{\pi(1-p_+)}{p_+(1-\pi)} .
$$
Inspect requests, which now have posterior $p_+$, and offer no private job on silence. A is willing to inspect at that posterior. On silence it can ignore and match any actual order. A requester who lacks the concern gets zero. A holder with the concern gets the same $S$ by requesting as it would by dispatching upon silence. This verifies the report incentives. At $\pi=0$ ignore all claims, and at $\pi>p_+$ use the paid menu without an informative report. In the first construction A has to inspect some ordinary holders **because they are willing to make an unsuccessful request**. A positive filing expense can change this indifference.

In the range of (5), binding the request can save $V_u(\pi)-V_c(\pi)$ even compared with the cheapest uncommitted equilibrium. At a smaller setup price A strictly wants to acquire that power for a fixed pool, provided it can pay and preserve it. Above that saving the best uncommitted outcome is cheaper, if available. The comparison conditional on the pool cannot be used to predict the composition after adoption without solving the earlier choice. An automatic conditional operation, an independent reading at a real marginal price, a forfeitable asset and a voluntary inspection are four different powers. At the numbers of 470 with no forfeiture, $\bar p=20/23$ and $p_+=17/20$. At $\pi=1/2$ the binding check saves $0.5(0.27)(20/17-1)$ over the most favorable report equilibrium. Only a modest setup expense is justified by the ability to drop the false requests at this price.
