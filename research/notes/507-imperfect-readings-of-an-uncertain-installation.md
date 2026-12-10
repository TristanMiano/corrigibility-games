# Imperfect readings of an uncertain installation

**E12, repairing the observation argument.** In [502](../notes/502-who-pays-for-a-reliable-final-choice.md) an occasional decisive observation can induce effort by both parties. If every signal can arise after either decision, [506](../notes/506-decision-rights-and-the-kind-of-evidence-that-matters.md) explains why even extremely accurate evidence of a **deterministic action** can leave low play in place. In practice an unprepared station might occasionally be ready and a well-prepared one could still fail. Evidence can then help a user decide whether to work even when it expects the other side to have spent nothing.

## A two-endpoint test for any finite diagnostic

Keep $r_i,\alpha_j,D_i,B_j,c_A,c_H,w,g$ from 502. An effort $e\in\{0,1\}$ by the installer makes the channel high with probability $x_e$, where $0<x_0<x_1<1$. Charge $c_A$ on effort, not on successful preparation. The installer cannot intervene again between this draw and the operation. H gets a finite signal $s$ about the **realized** channel with probabilities $f_i(s)>0$ in channel $i$. This includes a no-reading signal. A necessary premise is a source of evidence tied to the actual state, with the stated distribution after allowing for substitution or manipulation. Both parties know the experimental design. Initially $w D_0<c_H<w D_1$.

Let $x$ denote the prior probability of high readiness given a conjecture about effort. In equilibrium $x$ lies between $x_0$ and $x_1$. Bayes' rule gives a strict user incentive for high effort precisely at
$$
 \frac{f_1(s)}{f_0(s)}>
 \frac{\xi}{1-\xi}\frac{1-x}{x},\qquad
               \xi=\frac{c_H/w-D_0}{D_1-D_0}.                       \tag{1}
$$
Allow either response at equality, or randomization. Let $y_s$ be H's probability of working on receipt of the particular signal. Holding that response strategy fixed, the change in A's payoff from working is
$$
  L(y)=g(x_1-x_0)
        \left(B_0+\sum_s y_s[D_1 f_1(s)-D_0 f_0(s)]\right)-c_A .      \tag{2}
$$
Indeed, conditional on channel $i$, the baseline probability for low H effort is $1/2+r_i\alpha_0/2$, to which one adds $D_i\sum_s f_i(s)y_s$. Difference the two channels and then the two efforts. This calculation accounts for an installation changing both actual outcomes and which readings H sees.

For each endpoint $x_i$ minimize (2) among H's best replies there. **A strictly prefers the high effort under every consistent conjecture and response if and only if both endpoint minima are positive.** To see this, order observations by descending likelihood ratio. As $x$ rises the high responses enter in that order. Each entering coefficient in (2) is positive down to ratio $D_0/D_1$, and negative below it. The running value therefore rises and then falls, possibly doing only one of the two. Ties enter in blocks with the same sign and mixing stays between the two limits. The minimum is at an endpoint. This proves the equivalence, including arbitrary interior mixtures. Conversely, if the lower endpoint minimum is nonpositive, a low-effort equilibrium exists. If even the maximum at the upper endpoint is negative, pure high play is impossible. A high-effort equilibrium needs only a nonnegative upper-end maximum. These are claims about this post-agreement game. The price of agreeing to play it is separate.

In particular a rule rewarding effort on more signals can **reduce** the incentive to install if the newly recognized signals are far more common after failure. That is why checking only the skeptical receiver is not in general sufficient.

## A small opportunity with fallible evidence

Take the numerical effort game in 502, including $w=.25$, but let $x_0=.10,x_1=.995$. The apparatus sometimes works without a paid setup, for example because another task left it ready to use. Independently of channel, H gets a reading with probability $q$. When sampled it is accurate with probability $.99$ in either state. Every observation has positive probability under each effort at $0<q<1$. H needs posterior probability above $.893846$ approximately. Under the pessimistic conjecture a favorable reading has likelihood ratio $99$ against a required $75.7824$ approximately. H works after this signal alone. Under the optimistic conjecture it works also on no news but refrains on a bad reading. The upper endpoint gives a greater gain in this example.

The least overlap for strict robustness is an infimum
$$
   q_*=\frac{c_A/[g(x_1-x_0)]-B_0}{.99D_1-.01D_0}
       =.0111456\ldots\ \text{approximately}.                       \tag{3}
$$
For example, $.01$ leaves low play available. At $.012$ the worst gain on installation is about $.003294$. The actual probability of H skipping effort is $.012(.995\cdot .01+.005\cdot .99)=.0001788$. Subtract $.012(.995\cdot .01D_1+.005\cdot .99D_0)$ from the expected high-user probability averaged over successful and failed installations. This gives $P_h=.953714$ approximately. With access price $.04$ in addition to $.175$ setup, A receives $8.95871$, H gets $.13845$ and total $J_h=9.09715$ after the expected effort charges. Both performance measures are still within the five-percent comparison of 502, even granting its peer the saving of $.04$.

At a public choice between this purchase, no observation and a return of eight elsewhere, keep low continuation play when available without the observation. At every share below $.10/[D_0+.10(D_1-D_0)]=1.88644$ approximately, low user effort is optimal against low effort with no news and A's direct gain from working alone falls short of cost. A fitting of two or more cannot beat eight for A even with perfect delivery once setup is charged. In the purchased case the lowest positive quarter-unit fitting meets participation. Any larger fitting in high investment can give A at most $9.5(.956)-.125-.175=8.782$ before inspection cost. Even with the best user effort the low installation cannot reach eight. Thus the purchase is individually chosen under the stated continuation, with real reasons to prepare once it is bought. If high play is already selected for free, the demand for the observation can disappear.

One can also solve for the amount of **preexisting** readiness useful in this mechanism. With the same positive and negative readings and $q=.012$, in the regime where only a positive sign prompts work on the low conjecture, strict implementation requires
$$
 \frac{\xi}{\xi+99(1-\xi)}
 < x_0 <
 x_1-\frac{c_A}{g[B_0+q(.99 D_1-.01 D_0)]}.                       \tag{4}
$$
The interval is approximately $(.07839,.12298)$ and the upper-endpoint test is weaker throughout it. Below the first bound a favorable observation cannot convince the skeptical operator. Above the second, a high installation changes too few outcomes to cover its cost against that response. There can be further regions when even no news induces effort. If people can arrange another genuine use for their station that sometimes leaves it ready, (4) prices the required effect on $x_0$. One needs a buyer or separate return for that use and must also recheck $x_1$ and the cost of preparation. The interval alone is not an intervention.
