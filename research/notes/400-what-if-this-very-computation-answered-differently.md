# What if this very computation answered differently?

**E11, the dependence behind C1 and C3.** A conditional release can induce a service even if the person who granted access has no remaining leverage at delivery. The important comparison in the [Soares and Habryka exchange](365-which-decisions-can-the-other-party-change.md) concerns an output of **this** decision rule, with its surrounding code and inputs held fixed. A population can also approve more generous agents purely because those agents have other distinguishing properties. Here are distinct mathematical objects for those cases. We will use them on the same exchange as [369](369-a-release-that-depends-on-the-action-it-buys.md).

## One calculation with two interpretations

One of the founders can release access. Give the recipient a valuable opportunity with incremental value $g>0$ over what it gets without this release. A complete useful response costs the recipient $c\in(0,g)$ including any real deployment and maintenance bill. The sender values service at $B$, spends $d$ on an actual release, and pays any fixed cost $f$ of implementing the test. These returns are measured against the applicable outside opportunities. If rejection leaves the recipient a profitable alternative, use only the **difference** that depends on this release in $g$. For simplicity take the relevant physical response to be indivisible, for example one batch whose operation has one known positive cost. Section 369's divisible case is a different technology. A complete response can require an active installation as below.

Let $s$ be an input to one specified decision computation, including any evidence it can actually read. Assign an output $x_s\in\{0,1\}$ to each such input. A one delivers a complete response, a zero keeps the benefit if released but withholds service. The same specified calculation on the same input returns the same answer wherever evaluated. The computation can be called with slightly different inputs that tell it where or by whom the call is being made. The following comparison must state exactly which calls change together.

- In a **submitted implementation** game the holder chooses a table, code or tested policy before the possible release. The sender can query this object. Changing the table causally changes the result of those queries. It must be the effective authority at delivery, paid for and protected. This is a feasible finite simulation relation under the stated engineering premises.
- In a **fixed-computation** comparison, hold the rest of the program, reference distribution and physical setting fixed. Compare alternative answers to the indicated computations wherever those very results are used. The agent evaluates the possible histories before using the fact of a favorable release to select which histories matter. A world that stops releasing the input on a different answer loses the opportunity. This defines the logical dependence and the ranking of alternatives used here. It is an explicit counterfactual convention. It does not follow from perfect prediction, physical causation backwards in time or a theorem about all rational agents.
- A holder comparing only actions that can now be taken **after an irrevocable release**, with the earlier choice fixed on every comparison, gains $c$ by withholding if it still controls the service and has no changed goal, future business or other consequence. A real prior commitment or the different fixed-computation comparison is essential to the other answers.

A logical comparison at a single input holds answers at all other inputs fixed. A holder choosing a complete policy can compare vectors of answers. These solution concepts need not select the same policies. In a fixed-source interpretation the feasibility of joint changes to multiple distinct computations is a further premise. The single-input tests below are stated separately. We do not use the existence of a program equilibrium as a proof that an arbitrary later computation uses either comparison.

## Measuring responsiveness at a fixed input

Before release let $\omega$ index the relevant possible settings for this same program, with weights $\mu_\omega$. The evidence input $s(\omega)$ is what the live calculation would see **if released**, specified also when the actual gate would decline. For now the reviewer conditions on that exact input if it conditions at all. Let $A_\omega(b)$ be its probability of granting release under answer $b$. Assume that the potential evidence and the opportunity $g_\omega$ are fixed across the two answers. Write $c_\omega$ for the actual bill if service is chosen. All costs in this comparison occur on release. A separate prelaunch installation bill must instead be charged on all relevant branches.

The fixed-input comparison gives service exactly when
\[
       \sum_{\omega:s(\omega)=s}\mu_\omega
         (A_\omega(1)-A_\omega(0))g_\omega
          \ \ge\
       \sum_{\omega:s(\omega)=s}\mu_\omega A_\omega(1)c_\omega ,       \tag{1}
\]
where equality permits either choice. This follows by subtracting the expected return from withholding from that of a complete response. The formula includes errors on either verdict and a reviewer who would have released unconditionally. Under $A_\omega(1)\ge A_\omega(0)$ and positive mass of generous releases one can equivalently average
\[
          g_\omega(1-A_\omega(0)/A_\omega(1))-c_\omega
\]
over settings conditional on $s$ and release **under the generous answer**. Terms where both rates are zero have zero weight. In particular for constant stakes it is the weighted fraction of those launches lost by withholding that must exceed $c/g$. A high probability of identifying a generous output among all the agents released is a different number. And expecting some launches to depend on the answer can be insufficient when the successor on refusal would already give nearly the same benefit.

For example, suppose two candidate architectures equally often come under review. The first is independently inclined to serve, and most of those models launch. The second would withhold and rarely launches. If the reviewer only reads an architectural label held fixed under a within-program comparison, it can have rates 0.99 and 0.01 across architectures while each has $A_\omega(1)=A_\omega(0)$. At any input with positive release and an otherwise self-interested live decision, (1) gives strict withholding. Conversely, a gate can be insensitive to every architectural label and release exactly on a result of the fixed calculation. With $g>c$ it then gives strict service. These are interventions on a specified result. Empirical associations over trained systems require additional identifying evidence to tell the cases apart.

## When the reviewer checks a different input

Let $u_i$ be the unconditional mass of opportunities in which release is automatic and the live input would be $i$. Write $W_{ij}$ for the mass in which the reviewer releases precisely on a one at input $j$, and the live input would be $i$. All these masses are nonnegative and their total is at most one. Missing mass never releases. An entry can contain many possible worlds with those same conditional rules. For any monotone binary probability pair a single matched call decomposes into always-release mass $A(0)$, responsive mass $A(1)-A(0)$ and never-release mass $1-A(1)$. More generally use the displayed matrix for a lottery over single calls. Multiple calls with conditional logic need their actual rule.

For a service set $S=\{i:x_i=1\}$ the probability of launch, probability of launch **and actual delivery**, and the two prior returns are
\[
 \begin{split}
  A(S)&=\sum_i u_i+\sum_{i,j:\ j\in S} W_{ij},\\
  D(S)&=\sum_{i\in S} u_i+\sum_{i,j\in S} W_{ij},\\
  U(S)&=g A(S)-cD(S),\qquad
  V(S)=B D(S)-d A(S)-f .                                           \tag{2}
 \end{split}
\]
Here the second sum in $D$ is over both indices in $S$. The sender must want to use this channel, in addition to the other party choosing the desired response. Payment to a nonmember, genuine changes installed and what that recipient can actually decide about the proceeds are still separate events.

Writing $b_j=g\sum_i W_{ij}-c(u_j+W_{jj})$ and $k_{ij}=c(W_{ij}+W_{ji})$ for $i\ne j$, expand (2) to get
\[
 U(S)-U(\varnothing)=
          \sum_{j\in S} b_j-\sum_{\{i,j\}\subseteq S} k_{ij} .        \tag{3}
\]
The gain from changing a single zero at $j$ to one is $b_j-\sum_{i\in S}k_{ij}$. This supplies a direct test for every local comparison. The pair terms are nonnegative **costs**. An additional approved release on a live input already being served brings in less net benefit than a release that costs no service.

Three useful conclusions follow.

1. Withholding at every input is a global maximizer iff $b_j\le0$ for every $j$. Any positive singleton beats it. Otherwise (3) gives the upper bound for every set.
2. Responding at every input is a global maximizer iff $b_j\ge\sum_{i\ne j}k_{ij}$ for every $j$. Any failure permits a profitable removal. Otherwise adding a missing response can only help, even in the presence of every other response.
3. Strict versions give unique selections at these endpoints. At intermediate prices, a local maximum can disagree with the best table. For two inputs let $W_{12}=0.6$, $W_{21}=0.4$, $g=1$, $c=0.7$, no other releases. Either singleton resists every one-bit change. Serving at input two alone earns 0.6, at input one alone 0.4, both together 0.3. Neither singleton supplies actual service. A live cheap talk response that the reviewer can reliably tell apart from all actual decisions can be a very effective way of obtaining release. It gives the reviewer a poor return.

## A genuine change, an ordinary option and a lost opportunity

In an implementation requiring follow-through, the result at a live input can be an appointment of a new ranking $X_j+\theta Y_{H,e}$ for the costly final stage. Let the private operating cost be $c_0$ and the appointment price $k_E$ with $c=c_0+k_E$. If $\theta B>c_0$ the successor strictly performs under its current goal. Only the predecessor's original benefit $g$ and actual cost $c$ enter (1)–(3). A cheaper ordinary controller with the same resulting responses and cost $k_D$ uses $c=c_0+k_D$ instead. If the answer itself can directly perform the service with no need for distinct future authority, that simple alternative costs only $c_0$ and should be offered. A responsive launch can therefore motivate a genuine change when a separately empowered later decision is needed, and can support ordinary delivery instead when it is cheaper.

The review must be about what is **actually done** on that input. If returning a one without installing the effective controller is a cheaper option with the same effect on all calls, the equations price that option and it wins. The same issue arises if the live agent can run a new computation with extra information after the inspected one or can tell by its inputs that the observer will never check it. The next comparisons treat some of this information explicitly. The general inference from cognitive ability to common access, semantic correctness, cheap simulation or actual decision-theoretic behavior remains a bridge to establish.
