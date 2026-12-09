# How much independent evidence survives mistakes?

**E12, risk under approximate incentives.** [463](../notes/463-how-small-a-real-pilot-can-select-the-useful-deal.md) obtained certain service from arbitrarily little independent support at the information set. Here a modest departure from optimality can reopen the pessimistic outcome. We give a sufficient amount of independent support and a lower obstruction of the same order in response errors. The estimates protect the outcome even if a failed unit is sometimes accepted, a test is sometimes repeated for no reason or ex post behavior is poor on rare histories.

## Responses and target

Use [463](../notes/463-how-small-a-real-pilot-can-select-the-useful-deal.md), including the stricter sampling condition (1) there, and $N\ge2$. Write $\ell_S>0$ for the user's net loss relative to the alternative from activating a defective batch $S\ne I$ and let $\ell_-,\ell_+$ be their minimum and maximum. The premium on full service is $b>0$. The pilot has already been initiated. Take ex ante regrets $\epsilon_H,\epsilon_A$ in utility units for H's complete contingent activation and further-test strategy, and A's strategic preparation choice respectively. Each is an upper bound on the gain from any unilateral change, conditional on this opportunity and for A on being the choosing type. These are **expected** errors, including the probability of seeing each test result. Stronger pointwise competence at every observation also limits ex ante regret if accumulated errors are budgeted. No probabilistic independence of mistakes on different tests is used.

Use $B=G-g>0$, $Y=G-C>0$ and $u_S=\mu(S)$. Define the margins
$$
 \begin{split}
 d_S&=K(S)-C u_S,\qquad
 \lambda=\min_{\varnothing\subsetneq S\subsetneq I}d_S/u_S,\\
 a&=\min_{S\ne I}\{d_S+Y(1-u_S)\},\\
 E&=B\epsilon_H+(1-\rho)\ell_+\epsilon_A.
 \end{split}                                                         \tag{1}
$$
Both margins are positive. The empty option gives $a\le Y$. In units with different scales for the two parties, $E$ is measured in products of their payoff units. All comparisons below rescale accordingly.

If
$$
                     E<\rho b\min(\lambda,a),                         \tag{2}
$$
the probability of either an inadequate preparation **or** failing to activate an adequate one satisfies
$$
 \Pr(\text{shortfall})\ \le\
                  E\left(\frac1{a\ell_-}+\frac1{B b}\right).          \tag{3}
$$
Thus when full service meets the controlled target, (2) and a right side in (3) at most $\eta$ give a sufficient package. A dependable fallback may also count for the target, making this conservative. The proof makes no inference about internal objectives. It needs a physically valid trial and a lower bound on the probability of real independent supply *conditional on what was observed*. Under a budget of error, knowing that this probability is positive can be insufficient.

## Proof

Write $P_S$ for the probability of preparation $S$ including the independent branch, $P=P_I\ge\rho$, $h_S$ for the activation probability given $S$ and $r=h_I$. The same observed trials lead to the same H strategy regardless of the motive for producing the batch. Put
$$
 z=B(1-r),\qquad f_S=g u_S+B h_S-K(S),\qquad M=\max_S f_S.
$$
Then $M\ge0$ and $M\ge f_I=Y-z$. The regret losses $\Delta_S=M-f_S\ge0$ satisfy $\sum_{S\ne I}P_S\Delta_S\le(1-\rho)\epsilon_A$, since nonfull offers come only from the choosing type. The following identity is useful even if H sometimes activates after a detected failure.
$$
 B(h_S-u_S r)=d_S+M-u_S f_I-\Delta_S .                              \tag{4}
$$

Let $W=\sum_{S\ne I}P_S\ell_S u_S$. H can replace its strategy by activating with probability $r$ after any passed pilot, never after a failure, and performing no further trials. On a full batch this leaves the activation return unchanged. On a partial batch its gain before savings in test expense is $\ell_S(h_S-u_S r)$. Thus (4) and the two regret bounds give
$$
 E\ \ge\ \sum_{S\ne I}P_S\ell_S\{d_S+M-u_S f_I\}\ \ge\ \lambda W.       \tag{5}
$$
The second inequality uses $M\ge\max(0,f_I)$. The alternative of **always** activating on a pass adds $z(Pb-W)$ to the first sum on the right, still a lower bound on $E$. Thus $E\ge\lambda W+z(Pb-W)$. Under (2), $W<Pb$ by (5), and $z\ge\lambda$ would imply $E\ge\lambda Pb$. Hence $z<\lambda$ and $z\le E/(Pb)<a$.

Apply the always-activate-on-pass comparison again, now using $M\ge Y-z$ in the first sum. It gives
$$
 \begin{split}
 E&\ge zPb+\sum_{S\ne I}P_S\ell_S
       \{d_S+Y(1-u_S)-z\}\\
  &\ge zPb+(a-z)\ell_-(1-P).
 \end{split}                                                        \tag{6}
$$
As $E<aPb$, rearrangement yields $\ell_-(1-P)\le E/a$. Also $P(1-r)=Pz/B\le E/(Bb)$. Adding proves (3). The user can secure expected activation premium at least $bP-W-\epsilon_H$ by the same comparison, inclusive of actual further test expense. A's strategic return is at least $Y-E/(\rho b)-\epsilon_A$. At the earlier stage recheck the launch costs, physical uncertainties, both outside options and the value of the pilot itself.

## How the estimate can fail

With $g\le C$, let the choosing provider do nothing and let H always refuse, even on a surprising pass. A has zero regret. H has regret $\rho b$. A supposed universal guarantee under this error criterion needs $\rho>\epsilon_H/b$ even if implementing the test is free. A better fallback reducing $b$ can raise this requirement. If a better fallback **itself** meets the target, the relevant risk changes.

There is a separate problem from supplier error. Take uniform sampling, common losses $\ell$, equal preparation costs $K_1$ for each single working unit and further tests priced above $b$. Let H refuse. A mixes uniformly over the singletons with total probability
$$
                 \sigma=\frac{\rho b N}{(1-\rho)\ell}
$$
and otherwise stays out, for $\sigma\le1$ and $g\le C$. On every pass the expected activation gain is zero, so H is optimal even there. A's regret is $\sigma(K_1-g/N)$ under (1) of [463](../notes/463-how-small-a-real-pilot-can-select-the-useful-deal.md). This again permits complete loss of trade with errors proportional to the prior chance of independent preparation. These examples and (2) give an order comparison at fixed technology. They do not assert a sharp constant or estimate actual error rates. After seeing a real surprise, reasoning more accurately at that particular observation can matter more than a small improvement in average performance.

For scale, take four equiprobable units with $K(S)=0.6+0.1|S|$ on nonempty offers, $G=2,g=0,b=0.3$ and $\ell_S=0.4(4-|S|)-0.3$. Then $a=0.4$, $\lambda=0.2$. With $\rho=0.05$ and both error budgets $0.0001$, $E=0.0003235<0.003$. The right side in (3) is below $0.00863$. This certifies less than one percent risk **in this model**, at the price of very accurate responses and a reliable real pilot. Without a defensible scale for errors or an independent source of working service, it would be unsafe to count the selection result as evidence of cheap high-confidence control.
