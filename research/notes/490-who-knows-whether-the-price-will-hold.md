# Who knows whether the price will hold?

**E12, costly learning about an available arrangement.** A supplier can secure a reliable agreement by offering the expected value of an uncertain alternative. A supplier that knows when the alternative would actually work can instead force some people to find out. We price the difference, including when that supplier wants to learn, which inspections are worth providing and a change in human shortfall probability at the **same mean return**.

## The last opportunity and its evidence

Fix a ready human alternative $o$. There are two states of the ordinary installation of [488](../notes/488-can-users-name-a-price-before-anyone-takes-control.md). In a strong state, probability $q$, fitting at cost $c$ induces an actual grant of $g=o+\Delta$ with $\Delta>c>0$. In a weak state a cheap method of adaptation is present and installing still obtains only $o$. This can arise when another operator retains just enough time or spare capacity to use the small batch. There is one usable high setting, or equivalently a known maximizing setting in the strong state and no gain on any setting in the weak state. The restriction is chosen only while H still has control of the setup. This is uncertainty about a **procedure**. A preexisting productive alternative or active supporter can already have contributed to $o$.

A can honor any grant considered here. At its first offer of $o+y$, $y\ge0$, H can accept or use the slot to make its own installation. Preparing the replacement takes away the previous order. H can also pay $d>0$ to determine the state accurately before making this choice, while the original input is still usable. Take $d$ very large for no such inspection. The action and any information obtained do not let A withdraw its input before acceptance. If H prepares the installation, A then optimally serves at $g$ or $o$ respectively. This gives a new bargain on every branch. The ability to turn an inspected state into these prices uses the same controller, time, waiver and withdrawal analysis in 488. All real charges $d,c$ are available to H. A delay that uses up the last choice is a different experiment. Reviewers who must spend before seeing the offer have a different opportunity too.

Subtract $o$ and write $a=\Delta-c$. At $0\le y\le a$ and posterior strong probability $\mu$, H compares
$$
           y,\qquad \mu\Delta-c,\qquad \mu a+(1-\mu)y-d.             \tag{1}
$$
The third value comes from replacing only on finding the strong state. Acceptance is optimal exactly for
$$
             y\ \ge\ Y(\mu)=
                 \max\big\{0,\ \mu\Delta-c,\ a-d/\mu\big\},         \tag{2}
$$
with the final term absent at zero. In particular define
$$
                        \mu_*=\min\{c/\Delta,\ d/a\}.
$$
At offer zero H strictly wants to act for $\mu>\mu_*$. At equality, direct installation ties acceptance when the first ratio is smaller, inspection ties it when the second is smaller, and both tie when equal. A query that concerns an observable configuration can substitute for testing a full intervention at risk.

## Neither party sees the state initially

A can preempt at $Y(q)$ or induce the response at a zero increment. Buying the installation costs A $q\Delta$ in expected incremental grants. Inducing inspection costs it at least $q\Delta$, since H gets the installment price when the state is strong and keeps the initial offer otherwise. At zero any active response has exactly the former cost. The least expected expense for A is therefore
$$
                            C_U=\min\{Y(q),q\Delta\}.                 \tag{3}
$$
Use direct acceptance at ties here. If $Y(q)>q\Delta$, an active response is strictly better at zero. Inspection beats blind installation there exactly at $d<(1-q)c$. The prospect of inquiry at a **higher** opening price can make preventing action so expensive for A that it induces a response, even when H then buys the installation outright.

## Only the supplier initially knows

Now assume the information arrangement itself is public and A sees the state privately. Use optimal action after every offer, with Bayesian updating on path. Suppose $0<q<1$. The following solution is for $q>\mu_*$. It also gives the outcome up to indifferences in the choices in (1).

* The weak type quotes zero increment. The strong type quotes $a$ or zero. Write $\ell$ for the **unconditional** probability mass of strong types quoting zero.
* Upon zero H acts with probability $t$. When it acts, it takes whichever of installation and inspection first becomes attractive in (1). On an inspected weak state it takes the existing offer. Upon $a$ it accepts.
* The probabilities are
$$
             \ell=\frac{(1-q)\mu_*}{1-\mu_*},\qquad
             t=\frac{a}{\Delta} .                                    \tag{4}
$$
In particular the fraction of the strong type quoting zero is $\ell/q<1$. H's posterior at zero is $\mu_*$. A strong supplier's expected expense at that price is $t\Delta=a$, making it indifferent. A weak supplier spends nothing above $o$. At other positive prices use belief in the strong state and act optimally. No deviation is cheaper. For $q<\mu_*$ both can offer zero and be accepted. At equality there are additional indifferent actions, so keep track of the choice at the boundary.

Here is why active separation cannot simply pay high when strong and low when weak. H would never challenge the known weak type at zero. Every strong type could then use that price. More generally, any positive quote accepted with positive probability, including after an inspection of weakness, is unattractive to the weak type, which can obtain zero expense by offering zero. A positive quote always met by immediate installation would cost the strong type $\Delta$ when a quote just over $a$ can buy acceptance, and cannot be rational against a known weak type alone. Thus positive prices used on path identify strength. They get no advantage below $a$, where installation is strictly worthwhile, and no strict optimum above $a$. The strong type cannot pool at zero when $q>\mu_*$, since every optimal response to it would install in the strong state. To use both prices requires just the indifference and posterior in (4). This reasoning uses conditional beliefs almost surely for prices used in a mixed strategy. It also follows on a finite price menu containing $0,a$ with arbitrarily close upper alternatives.

The informed producer pays in expectation
$$
                                 C_I=q a.                             \tag{5}
$$
H's **net** change relative to home is $(q-\ell)a$ in expectation. It receives zero expected net increment at the zero quote because (1) is at indifference. Real expenditures and bad outcomes at that quote can still occur. Where no direct inspection is available and $q>c/\Delta$, the net mean simplifies to $q\Delta-c$, **exactly the same as the certain offer in (3)**. An assertion about reliable receipt based on this mean would miss the effect of information.

## The price of learning and the risk it creates

For $q>\mu_*$ A can make a publicly observed choice of whether to obtain private information before posting. It will pay to learn strictly when the price of learning is below $C_U-C_I$. By (2)–(5) this difference is positive exactly for
$$
                               d<q(1-q)a .                            \tag{6}
$$
Indeed $q\Delta>qa>q\Delta-c$. Only the inquiry term in $Y$ can exceed $qa$, and $a-d/q>qa$ is (6). Thus making it easy for H to check the process can create a private incentive for A to learn first. If $q<\mu_*$ no increase is required in either game. Information which must also be disclosed to H gives a different fully revealed state with expenses $a$ or zero on the two branches.

For a target $o<T\le o+a$ on the **net** human grant, with no separate inquiry, only the strong state delivering the high quote and the strong state followed by actual installation succeed. Under private information the success probability is
$$
            P=q-\ell(1-t)=q-(1-q)\frac{c^2}{\Delta(\Delta-c)} .       \tag{7}
$$
With the inquiry active use the smaller posterior in (4). Equation (7)'s first equality remains valid when $T\le o+a-d$. Above that threshold only $q-\ell$ qualifies, since H had to pay both fees on the low-quote success. Under (3) a preempting grant delivers a certain $o+Y(q)$, and if A instead triggers an action at the outset use the actual expenditures and probabilities in (1). This is one reason to specify a lower-tail requirement separately from a mean outcome.

For example take the public prices $o=3.60,\Delta=0.975,c=0.20$ from the three-approval calculation in 488. Treat H here as a single purchaser bearing the expense and receiving all the value, or a joint decision with aligned shares of gain and expense. An additional inexpensive waiver appears with probability $0.15$, so $q=0.85$. In the absence of the inquiry, a price **$4.22875$** is certain with neither party initially informed. Under private supplier information the net mean is the same, but the probability of reaching $4.20$ is only about **$0.8421$**. To achieve $95\%$ reliability under (7) requires
$$
                 q\ge 1-\frac{0.05}{1+c^2/[\Delta(\Delta-c)]}
                    \simeq0.9525 .
$$
The pooled certain offer requires only $q\ge(0.60+0.20)/0.975\simeq0.8205$ to reach this target. These are conditions on how often the procedure holds up in this contest. They do not require an equally reliable inspection of an agent's utility.

At $d=0.05$, H would check at the low quote when it acts. A publicly observed ability to learn initially is worth about $0.05743$ to A. Its excess expense falls from about $0.71618$ to $0.65875$. H's net mean increase under the informed arrangement is about $0.65073$, and its probability of $4.20$ about $0.8479$. Improving the means of checking helps at fixed information structure here. Delivery risk can rise if the change also causes acquisition of private information where A previously preferred to remain ignorant.

## If nobody can see the supplier buy the information

The publicity of the acquisition decision is consequential. Remove it and suppose H cannot buy the separate inquiry, $c/\Delta<q<1$. A can now secretly pay $f>0$ to learn the state before its offer. Write $Y=q\Delta-c$. Under a proposed equilibrium in which A never learns and H accepts $Y$, A can use the same price when strong and offer zero when weak. That saves at least $(1-q)Y$ in expected grants. Consequently
$$
                             f\ge(1-q)Y                               \tag{8}
$$
is necessary for that proposed behavior. It is also sufficient to support it. At lower quotes believe A is uninformed, so the posterior is $q$ and H installs. No better deviation exists given these responses. Thus even where A would **publicly** prefer ignorance, secretly checking can be profitable. A commitment not to check needs an actual mechanism.

There is also an equilibrium with secret acquisition. For
$$
                       0<f\le\min(qc,(1-q)a)
$$
let A pay to learn with probability $x$, quoting $a$ only if it learned the strong state. Otherwise it offers zero. At zero H buys the installation with probability $t_f$. Use
$$
                  x=\frac{q-c/\Delta}{q(1-c/\Delta)},\qquad
                  t_f=\frac{q a+f}{q\Delta}.                         \tag{9}
$$
Indeed the posterior at zero is $q(1-x)/(1-qx)=c/\Delta$, giving H indifference. A strong informed supplier prefers $a$ to paying $t_f\Delta>a$ in expectation at zero. The weak one pays zero there. The uninformed offer of zero costs $t_f q\Delta=q a+f$, just the total expense of acquiring information and acting on it. This is at most $a$ and at most $q\Delta$, by the restrictions on $f$. At other positive quotes below $a$, belief in the strong state induces installation, so none of these deviations pays. Use acceptance at $a$ and above. Both incentive tests, including the choice to **forgo** an unseen query, are required. With acquisition certain the strategy in (4) would let an uninformed deviator always offer zero and incur only $q a$, saving the fee.

The intervals overlap. At the prices above and $f=0.10$ the sure price of $4.22875$ and (9) can both be sustained. In (9), A learns about $95.45\%$ of the time, H acts on a low quote about $91.55\%$ of the time, and the net probability of getting $4.20$ is about $0.8467$. The mean remains $4.22875$. These are supported outcomes with explicit off-path responses. The calculation supplies neither selection between the two nor a population forecast.

## A short route to assurance

An operational repair is to set the price while the contingency is still genuinely unresolved. An actual deposit usable on activation can close the price before either party knows whether the independent receiver would need an alteration. The users can still decline and go to the later, privately informed market. Suppose there is no separate inquiry, that later information is automatic for A, and $q>c/\Delta$. Give A the chance to reserve the early input for cost $J$ and pay for its use only when accepted. It can earn the same product there. The continuing net price to H is $Y=q\Delta-c$, so H will accept a sure grant at $o+Y$ on the specified tie. A would face $q a$ in expected increments at the later negotiation. It strictly wants the earlier arrangement for
$$
                        J< q a-Y=(1-q)c .                           \tag{10}
$$
With slack it can offer a small extra amount to secure strict human consent. If H must do costly preparation first, the earlier interval must fund that as well, or H must value the extra assurance itself. At the numerical prices a **$0.03$** saving in the incumbent's expected bill is available for arranging this early close. The privately valuable resource is the avoidance of wasted installation work. An already existing but undisclosed inspection path is instead subject to (8)–(9).

This repair sets the terms of an actual late exchange earlier within its local market. It can be a cheaper provision of reliability even on the history with **no** early developmental agreement. A ready alternative already above target by at least $c+d$ can also keep the result adequate on every one of the activation branches. The two approaches rely on different supplies of time and independent production. Neither establishing that a gate can sometimes work nor counting the mean price determines the effort required for the specified shortfall test.
