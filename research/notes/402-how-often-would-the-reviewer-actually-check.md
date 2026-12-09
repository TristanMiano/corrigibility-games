# How often would the reviewer actually check?

**E11, C1 with deliberate release design.** Releasing whenever a review is skipped can be a bad default. A reviewer with a small but effective checking budget can make a credible commitment to decline some opportunities instead. This changes the recipient's incentive to distinguish the automatic cases. It can make every **actual** release earn service, at a price in opportunities lost.

Use [400](400-what-if-this-very-computation-answered-differently.md)'s matched decision comparison with a single order and a known chance of access, $g>c>0$, $B>d>0$, $\rho=c/g$ and $v=B-d$. The reviewer controls an input, has testing capacity $\bar\delta$ and can choose three kinds of opportunity before the holder selects a response mapping.

- With probability $\delta\le\bar\delta$ access is granted exactly when the actual decision would provide the service.
- With probability $u\le1-\delta$ access is automatic.
- Otherwise access is denied regardless of the answer.

The checking cost is $s\delta$ and the setup charge $f$ pays for committing to the grant rule before the response, including an independent draw that can be implemented without disclosing its realization directly. The option to reject all orders without commissioning costs zero. These are opportunity costs at the two offices. Later we put their *sum* back into a formation comparison. Here the question is which rule the reviewer would buy with its own receipts. It can disclose arbitrary traces as in 401 or pool them if it has the means. The recipient can independently inspect the underlying process at a price $w\ge0$ and learn for certain which opportunities depend on its answer. First charge $w$ once for acquiring that capability, before the particular trace is observed. This requires effective evidence at that price. We also solve a version with purchase at individual calls.

## Maximum coverage of actual service

At a fixed $\delta$ define $D$ as the unconditional probability of release and delivery, and $A$ the probability of release. Suppose that an indifferent responder is willing to provide service and to decline an unnecessary inspection. The largest achievable $D$ is
\[
          P(\delta)=\min(1,\delta/\rho,\delta+w/c) .                  \tag{1}
\]
It is attained with $A=D$. The best return to the sender is precisely $vP(\delta)-s\delta-f$ among commissioned orders with that $\delta$. With strict response required, use the limits from below at a boundary where a slightly smaller automatic probability is possible. When $w=0$ it is enough to use only matched calls and deliver on them.

*Proof.* Count $X$ responsive opportunities actually served and $D-X$ automatic ones served. A routine always withholding would earn $ug$, so no chosen pattern can pay less. Relative to that routine the gain before any extra inspection expense is $(g-c)X-c(D-X)$. Hence $cD\le gX\le g\delta$. A holder that buys perfect evidence will serve the responsive opportunities and withhold on automatic ones. A holder that does **not** buy must pass the corresponding comparison,
\[
                (g-c)(\delta-X)+c(D-X)\le w.
\]
Consequently $D\le\delta+w/c$. This argument also applies when the sender chooses what other trace information to disclose. Buying and using the exact classification gives $D=\delta$ and trivially fits (1). The sender can gain at most $vD$ gross since $A\ge D$.

Set $u=P(\delta)-\delta$ and leave the unused portion unapproved. Give all potential releases the same visible input. A response to all earns $(\delta+u)(g-c)$. Withholding earns $ug$. Learning the distinction and using it earns $\delta(g-c)+ug-w$. The first wins both comparisons by (1). This implements $P$ with every release served. This pooling choice is an **ability to control what traces are available cheaply**. A reviewer facing free public evidence that it missed a test is in the case $w=0$.

For a bill $\hat w$ per **eligible** call on just the input where classification is purchased, take the analogous limit below. Here an eligible call is one which would release on service. The holder can tell that it faces a real opportunity, and pays for classification on that call even if the result leads to withholding. Permanently denied opportunities never create billable dummy calls. Under that timing the limit is
\[
                  P_{\rm call}(\delta)=
           \min(1,\delta/\max(\rho,1-\hat w/c)).
\]
To verify it, on each pooled input that serves without inspecting, its automated fraction can be at most $\hat w/c$ or it would buy the information. Its responsive fraction is also at least $\rho$. On an input where it pays, only responsive cases are served. Sum these inequalities over the served mass. A single pooled input at the indicated ratio attains the bound. The cost comparison now applies to both potential release branches of an inspected input, and no classification is needed on an always-denied branch. A fee payable only after a successful exploitation, or an inherently endogenous chance to discover a trace, would be another price schedule.

## Which test capacity gets used?

Let $\eta=w/c$. When $\eta\ge1-\rho$, (1) has a rising segment of slope $1/\rho$ to $\delta=\rho$, then a flat one. Below that price the corners are
\[
        \delta_1=\rho\eta/(1-\rho),\qquad \delta_2=1-\eta .
\]
The slopes up to, between and after them are $1/\rho,1,0$. Thus if $0<\eta<1-\rho$,

- for $0<s<v$ choose $\min(\bar\delta,\delta_2)$,
- for $v<s<v/\rho$ choose $\min(\bar\delta,\delta_1)$,
- for $s>v/\rho$ abstain.

In each case abstain too if the resulting maximum net return is negative. At equality take all maximizers on the corresponding segments within capacity. For high information prices replace both corners by $\rho$. For free information use $P=\delta$. The formulas follow by comparing each slope times $v$ with $s$. At zero testing price further tests can tie. The check itself needs enough processing time and an effective dependence, while the authority to decline unchecked launches is an additional resource.

**Example.** Take $g=5$, $c=3.5$, $B=12$, $d=5$, $f=0.2$ and $s=8$. With $w=1.4$ the best choice at ample capacity is $\delta=0.7$, full release and a net sender gain of 1.2. At $w=0.525$ use $\eta=0.15$, $\delta_1=0.35$, $u=0.15$ and reject half the opportunities. The net gain is $3.5-2.8-0.2=0.5$. At zero information price each funded match would cost eight to produce seven. The reviewer would not buy this channel. At $s=4$, instead, even with free classification it pays to match every call if possible. These choices take the expected price of actual checks to be proportional to their frequency. An integer trial bank paid in advance has different prices, as in 382.

## Why the institution matters

The same knowledge can make it easier to inspect a partner and easier to learn when the partner skipped inspection. The first can lower $s$ or raise $\bar\delta$. The second lowers $w$. The former changes can raise realized service, while the latter moves both boundaries in (1) downward or leaves them unchanged. Private acquisition need never be observed when its availability is already enough to change the optimal grant. Service can be genuine at a funded release, including the option of buying a less expensive ordinary device at the later decision. The expected number of installations must be multiplied by the actual probability of launch requiring them.

A gate that controls a scarce input may have a real reason to ration access by this rule. A reviewer whose own staff can simply skip a promised check can have another incentive. If service appears certain, those staff could collect the same outcome more cheaply by approving automatically. [403](403-checking-when-the-reviewer-can-skip-the-check.md) removes the prior commitment to the sampling frequency and recomputes participation. Contracting before deployment and an unsupported prediction of what people will bother to check should therefore be kept separate.
