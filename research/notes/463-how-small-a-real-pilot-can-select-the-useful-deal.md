# How small a real pilot can select the useful deal

**E12.** A small working sample before acceptance can turn a possibility of trade into a reason to start. There are two quite different ways. One is to make the pilot itself pay for the whole preparation. The other is to have even a small chance of **independent** demand for a real working batch that is still possible at the actual terms of trade. The second conclusion depends on the information and on how hard it is to prepare only part of the batch.

## What the pilot buys

Use the real outlets of [461](../notes/461-a-user-can-be-the-last-person-to-act.md) and the continuation payoffs of [462](../notes/462-one-real-check-when-either-side-can-skip-work.md). After H initiates, A privately prepares the set $S$ of units that will support both uses. The full set is $I$ of size $N$. The preparation costs $K(S)$, with $K(\varnothing)=0,K(I)=C>0$. An empty set can stand for staying out. Charge any cost common to **nonempty** preparation in $K$. A genuine pilot follows automatically. It reveals whether a single unit drawn from a known distribution $\mu$ is usable. The unit has to be selected after preparation and outside the supplier's control. Write $u_S=\mu(S)$, with every unit accessible. The working condition for this first result is
$$
                  K(S)>u_S C\qquad(\varnothing\subsetneq S\subsetneq I).       \tag{1}
$$
A uniform draw and a common unit cost with a positive fixed setup suffice. Consumable samples require replacement value and a reason the tested property applies at actual use. One interpretation is a brief real operation of a randomly selected switch already in H's local apparatus. In the model it preserves the whole remaining service, and the provider cannot detect and substitute the lot before the result matters.

A working pilot gives A $g\ge0$ in useful output even if the rest is refused. The rest pays $G-g>0$ on activation, with $G>C$. H gets a fixed value $w\ge0$ from success on the pilot, and incurs a startup expense $e_H$ **before** preparation. Neither enters the subsequent activation decision. On failure the fallback is strictly preferred, by (1) of [462](../notes/462-one-real-check-when-either-side-can-skip-work.md). On success H sees which unit passed. It can take the fallback, accept, or sample further at a strictly positive charge. Activation gives H a premium $b>0$ over the available fallback on a full preparation, and a strict loss on every partial one. These comparisons include the further run cost but exclude the sunk pilot. If either side gets a return even on failure one can subtract it and reprice the outside option. The order matters. Starting an ordinary useful local run that automatically records the test supplies this timing. If H can costlessly skip a **still costly** trial after hidden preparation, charge for changing that timing or analyze the voluntary inspection game.

Allow probability $\rho$ of a batch already made for another reason. This branch supplies the real service regardless of the later activation, conditional on initiation and the observed terms. The remaining $1-\rho$ is a strategic provider. The two are observationally identical up to the real test. An example would be a supplier sometimes needing all the same prepared channels for its own run, with the extra local use technically available and profitable whenever the channels exist. For that interpretation its independent use must cover the preparation even if H never proceeds, and making the batch testable must be worthwhile or intrinsic to the run. A provider who can hide that availability, separate itself by offering a different price or take the batch away after a test needs a further incentive. A small unconditional frequency among unrelated offers is irrelevant.

## A selection result

At any sequential equilibrium of the continuation after initiation under (1),

* a strategic provider uses only the empty or the full set,
* if $\rho>0$ **or** $g>C$, it prepares the full set with certainty, and H activates after a pass without further checks,
* if $\rho=0$, $N>1$ and $g\le C$, a no-service equilibrium also exists. Full preparation and activation remain possible. With a single unit a pass itself reveals full preparation.

Here is the argument. For any strategy of H let $r$ be its activation probability on a full batch, and $r_S$ the unconditional activation probability for a batch $S$, including the first test. Detected defects always result in refusal. Against the fixed H strategy the expected gain on $S$ is
$$
                 g u_S+(G-g)r_S-K(S).
$$
If a proper nonempty set were optimal, its gain would be at least the mixture with probability $u_S$ of full preparation and otherwise staying out. By (1) it must have
$$
                              r_S>u_S r .                            \tag{2}
$$
Now H could simply activate with probability $r$ after **any** passed pilot and make no further tests. Its probability of using a full offer stays the same, it strictly reduces its use of every partial offer in the support by (2), and it economizes on any further testing. Empty offers behave identically. This is a strict improvement if any partial offer has positive probability. Thus only the endpoints remain. This argument permits different behavior after each observed unit and arbitrary adaptive further tests.

If a full offer has positive probability, a pass now implies the full offer at every sampled identity. H activates, and the strategic type gets $G-C>0$ from doing the work. Indeed full preparation is a best reply to trust by (1) and $G>C$. A positive $\rho$ forces this inference. Alternatively $g>C$ pays for doing the whole job even against certain refusal, ruling out only-empty play. The predicted payoff to H at launch is then $b+w-e_H$ above its fallback. Strict positivity selects initiation, given the described information and timing in every continuation, the ability to fund $e_H$ and no better option elsewhere. A trial need not deliver a large share of the final amount. Its sample must be *real*, and its cost small enough relative to the **gain over the actual outside option**.

To see the other side, with no independent preparation and at least two units, consider no preparation. On a surprising pass of unit $j$, H can expect that **only** $j$ works. This belief is consistent with vanishing probabilities of every possible preparation, of successively smaller orders for larger sets. After additional passes the same construction puts limiting mass on precisely the set seen to work. H takes the outside option whenever a defect is certain and activates after a complete pass. Testing is strictly costly. With rejection upon the first pass, (1) gives $g u_S-K(S)<0$ for any proper nonempty set and $g-C\le0$ on the full one. No preparation is optimal. This is an actual selection problem, including when broad economies of scale make partial service very unattractive. An arbitrarily small chance of independent full preparation resolving it relies on exact best replies to the resulting posterior. Robustness to mistakes is a separate burden.

## Price of the draw

A sufficient sampling specification in (1) is
$$
                  C\mu(D)>C-K(I\setminus D)
                   \quad(\varnothing\subsetneq D\subsetneq I).
$$
For $K(S)=F+\sum_{i\in S}c_i$ on nonempty sets, $F>0$, it suffices and is necessary **for this inequality** that each $\mu_i>c_i/C$. There is spare probability $F/C$. A uniform choice can waste it if a few units are particularly expensive. Drawing in proportion to variable expense, with some positive probability even on any free units, is feasible for a user with the requisite information and access. Blindly checking the first unit on a predictable production line can be useless.

For instance take two units with $C=1$, either single costing $0.6$, $G=1.2,g=0.2$ and $\mu_1=0.9$. Full preparation earns $0.2$ under trust. Preparing only unit 1 earns $0.48$. Even a check with no measurement error and independent full preparation at probability $0.1$ leave a targeted omission profitable. With $b=0.3$, loss of one from a partial offer relative to a full one, and further tests priced above $b$, a strategic type can prepare only unit 1 with probability $1/21$ and nothing otherwise. After a pass on 1, H's unnormalized gain from accepting is $0.1(0.3)-0.9(1/21)(0.7)=0$. Accept with probability $7/15$ there, always on 2. The single on 1 now earns $0.9(0.2+7/15)-0.6=0$, adding unit 2 costs $0.4$ and yields at most $0.12$, and 2 alone loses money. This verifies a markedly worse continuation. Reweighting to equal tests repairs it.

The supplier's private gains, user task and relative human power can be very different in this model. The hard inputs are a timely user-side operation and its coverage, the ability to retain an unchanged batch and either a large immediate benefit or some reason for real supply to be possible at the information set. The result saves on checks of individual decisions, knowledge of goals and commitment to monitor. It supplies no certificate about another batch, future changes in control or a later successor.
