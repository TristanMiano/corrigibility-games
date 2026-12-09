# How much evidence defeats a small request?

**E11, C3 with residual uncertainty.** The discussion of a very small award in [Soares and the replies](365-which-decisions-can-the-other-party-change.md) calls for two comparisons. How costly is that award compared with what the recipient really stands to lose? And how much evidence can the recipient find that the people granting access would have done so regardless? These questions concern one specified computation. We can price the amount of evidence without assuming a number of bits that future agents will actually possess.

Use the fixed-decision comparison of [401](401-how-much-can-a-trace-of-the-review-change.md). Conditional on a possible grant, the approval is responsive to the result with prior probability $\delta\in(0,1)$ and otherwise automatic. The opportunity is one more batch of resources at the site. Refusal may leave the recipient a chance to do something else. Let it get $R$ units of its own goods with full access and no payment, $R-h_R$ with access and performance, and $W_R$ without access. For determinism in this section let $0\le W_R<R$. Use a strictly increasing original value $u$ of its own goods. The human office actually receives $b_R$ usable units upon performance and has additional guaranteed holdings $x_R^0$. The total cost $h_R$ includes all inputs forgone for conversion, representation, any installation and securing delivery. It need not equal $b_R$. Use actual expectations for uncertain alternatives in the following two differences,
\[
          g_R=u(R)-u(W_R),\qquad c_R=u(R)-u(R-h_R).
\]
A replacement on refusal providing almost the same valued goods can make $g_R$ small even when $R$ is large. When $c_R\ge g_R$ even certain conditional approval would at most tie an equally good alternative. Take $0<c_R<g_R$ below.

## The effective price of a response

The live response can be the deployment of the genuine service preference of 400, with its successor acting on a separate last choice, or a less expensive ordinary device with the same effect. Use $h_R$ for the best working route at the indicated level of performance. In the nonlinear case the installed weight on human delivery must cover the successor's **own** loss in the actual last choice. The earlier comparison uses $c_R$ under the original goal. A hard deadline or an inability to identify what is useful to the recipient could instead make the purported award infeasible. It is not enough that an arbitrary transfer would be cheap.

Let $\rho_R=c_R/g_R$. At any trace the holder prefers to pay if its posterior probability of a responsive approval exceeds $\rho_R$. Here are different limits for that price. Unless specified otherwise $h_R=o(R)$.

| Own value and alternative | Response threshold $\rho_R$ | Reason |
| --- | --- | --- |
| Linear, $W_R=0$ | $h_R/R$ | Entire award at stake |
| $u(x)=x^a$, $a>0$, $W_R=\omega R$, fixed $0\le\omega<1$ | $\sim a h_R/[(1-\omega^a)R]$ | Expand $(1-h_R/R)^a$ |
| Same power value, $W_R=R-e_R$ with $h_R<e_R=o(R)$ | $\sim h_R/e_R$ | Two short intervals with asymptotically equal marginal value |
| $u(x)=\log(1+x)$, $W_R=0$ | $\sim h_R/(R\log R)$ | The foregone marginal unit is less valuable relative to the entire opportunity |
| $u(x)=1-e^{-a x}$, $a>0$, $W_R=0$ | $(e^{a h_R}-1)/(e^{aR}-1)$ | A fixed last unit loses exponentially little value |

The first comparison can make a fixed installation bill matter even for an arbitrarily small physical gift. The third can make even a vanishing share unaffordable. For instance, if the alternative delivers all but 20 units and the request costs ten, the linear threshold stays at one half. An upcoming competitor contributes to $W_R$ only to the extent the current objective actually benefits from that alternative. Another party capturing the same resource for a completely different end might leave $W_R=0$ instead.

## What trace evidence would suffice?

Given a responsive grant let a trace draw have law $P$. Given an automatic grant let it have law $Q$. These letters refer to trace distributions here, distinct from physical recovery and coalition budgets. Assume independent draws conditional on the situation, on a finite alphabet with the same positive support, $P\ne Q$. Put
\[
   Z=\log\frac{Q(X)}{P(X)},\quad S_n=\sum_{\ell=1}^n Z_\ell,\quad
   T_R=\log\frac{\delta(g_R-c_R)}{(1-\delta)c_R}.
\]
Bayes' rule and (1) of 400 give service for $S_n<T_R$, withholding for $S_n>T_R$, either at equality. This uses potential traces of the actual decision, even where that answer would prevent a launch. It does not condition on a launch produced by one answer and then declare it inevitable for all alternatives.

Write $D_Q=E_Q Z>0$, $D_P=-E_P Z>0$, the two relative entropies in natural-log units. Positivity follows by strict concavity of the logarithm applied to the reciprocal likelihood ratios. Let $V_Q,V_P$ be the variances of $Z$, both positive. With $n\to\infty$ the following are sharp thresholds off ties.

- On **automatic** grants, if $(T_R-nD_Q)/\sqrt{n V_Q}$ tends to plus infinity, the probability of service tends to one. If it tends to minus infinity, service tends to zero. At a finite limit $z$ the probability tends to the standard normal cumulative probability $\Phi(z)$.
- On **responsive** opportunities use $(T_R+nD_P)/\sqrt{n V_P}$ in the same statements. When refusing a responsive offer prevents launch, this is the probability of a grant and actual delivery in those opportunities.

The infinite limits follow from Chebyshev's inequality. The finite limits follow from the ordinary central limit theorem for bounded independent identically distributed increments. Convergence to a continuous distribution gives the same limit at either tie treatment. These tests allow a changing prior as well as changing payoffs so long as each experiment's prior is put into $T_R$. Repeated uses of the same record with no new information do not have this concentration.

For example at a fixed prior with power utility, $W_R=\omega R$ and $h_R=R^\beta$ for $0\le\beta<1$, one has $T_R=(1-\beta)\log R+O(1)$. At $n\sim \lambda\log R$ and automatic release, the owner pays with probability tending to one when $\lambda D_Q<1-\beta$, and with probability tending to zero when $\lambda D_Q>1-\beta$. Under exponential saturation and a fixed cost, the required number is instead of order $R$. For the power comparison, prior odds of responsiveness shrinking as $R^{-\alpha}$ subtract $\alpha\log R$ from the leading expression. A fast enough decrease can even make a responsive opportunity go unused. For the fixed alternative gap and fixed cost, $T_R$ is bounded. Any diverging number of independent informative draws then separates the two cases.

## When almost nobody is paid but mean payment grows

Take $P$ Bernoulli with parameter $p$, $Q$ Bernoulli with parameter $q$, $0<q<p<1$. The signal one favors a genuinely responsive grant. Put
\[
   a=\log((1-q)/(1-p)),\qquad
   b=\log(p(1-q)/(q(1-p))).
\]
With $K$ ones, $S_n=na-bK$. If $z_n=(a-T_R/n)/b\to z\in(q,1)$, service requires at least approximately $nz_n$ ones. Under an automatic grant,
\[
     \Pr_Q(\text{service})=\exp[-n\,d(z\Vert q)+o(n)],\qquad
     d(z\Vert q)=z\log(z/q)+(1-z)\log((1-z)/(1-q)).
\]
For proof take the first qualifying integer and apply the factorial formula and Stirling's estimate to its mass. Beyond that integer the masses decrease for large $n$. The tail lies between this mass and $n+1$ times it, giving the exponent even with boundary ties.

At $n\sim\lambda\log R$, $b_R=R^\beta$ and $h_R$ asymptotic to a positive multiple of $b_R$ in the power-utility case, the expected new human amount under automatic grants is therefore
\[
                    R^{\,\beta-\lambda d(z\Vert q)+o(1)}.
\]
If the exponent is positive, this expectation **diverges while the probability of payment goes to zero**. Such a region exists for each $0<\beta<1$. Start just above $\lambda=(1-\beta)/D_Q$, where $z$ moves continuously up from $q$ and the entropy cost starts at zero. Whenever $x_R^0$ stays below a fixed human need by a positive margin, deprivation on that branch tends to certainty. For a fixed useful award, vanishing delivery probability instead drives its mean to zero. The total probability of service averages the responsive and automatic branches with their actual prior masses. A high conditional rate on a rare branch does little for an unconditional guarantee.

This analysis assumes the record exists and the marginal cost of reading more of it has yet to be charged. A technology with decisive clues on events impossible under one hypothesis can have a very different information price. [406](406-would-the-recipient-pay-to-find-the-reviewers-error.md) gives the holder a private reason to choose the size and timing of this search. The initial human ability to secure the promised good or to condition the very decision under discussion remains separate.
