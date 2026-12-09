# How much of the price is for the right itself?

A founder who values water alone can pay for a successor's right to leave. A founder who values that right for its own sake can also pay to **avoid** giving it to a particular successor. Which inference can we make from a purchase? In the narrow case of exactly matched deliveries a price comparison suffices. With unequal outcomes, a set of purchases together can bound the value of the right even when each purchase on its own admits an entirely material explanation.

## What a successor can learn and what it will want

Let a founding district select a procedure at a quoted price in earlier labor, with each unit of expense costing one utility unit. Use the founder's expected utility over material consequences plus $\rho$ times the probability of an effective right, scored as in [note 330](330-would-you-pay-for-a-veto-your-successor-never-uses.md). First fix the goal inherited by the successor, the partners available, their responses to each subsequent action, and what the signal $s$ available to the successor can reveal. Outcomes include all the costs of exercising an option, including any renegotiation, and the consequences of disputes. The additional charge at signature is entered separately.

The binding procedure follows $a_0(s)$. With the right, a successor can reproduce this action or choose others from $A(s)$. Write $F_s(a)$ for expected **founder** material utility conditional on the signal, including later responses. Let $a_*(s)$ be the action actually chosen under the successor's preferences and beliefs. It need not maximize $F_s$. In a finite menu the founder's willingness to pay for the right over the binding procedure is
\[
 \begin{split}
        W &= I-L+\rho\,\Delta R,\\
        I &= \mathbb E[\max_{a\in A(s)}F_s(a)-F_s(a_0(s))],\\
        L &= \mathbb E[\max_{a\in A(s)}F_s(a)-F_s(a_*(s))].        \tag{1}
 \end{split}
\]
This follows by adding and subtracting the best **conditional** founder return. Both $I$ and $L$ are nonnegative. $I$ values the information and choice at the successor's actual opportunity. $L$ is the shortfall relative to what the founder would choose with that opportunity. The exposed quantity $I-L$ can have either sign. A perfect preference change can increase the shortfall measured by yesterday's ranking.

For a numerical example, an already operating office can switch water partners. Its priority is local units plus half of its former partner's output. Relative to honoring the original assignment, let the alternative change the two districts' deliveries by

| Event visible to the successor | Probability | Home gain | Neighbor gain | Successor's gain |
| --- | ---: | ---: | ---: | ---: |
| Another supplier has abundant water | 0.1 | 4 | −2 | 3 |
| The neighbor needs to free a scarce pump elsewhere | 0.3 | −2 | 5 | 0.5 |
| The other route requires an unnecessary detour | 0.6 | −1 | 0 | −1 |

The alternative can be a switch to a second willing input owner whose posted bill is already subtracted. A service office's right to call that alternative must include actual acceptance by that supplier. Assume the movements fit within earlier supplies and no competitive control claim is better, e.g. by adding the displayed changes to $(12,12)$ above the same poor disputed returns of 330. Weather and other work can make either the home or the neighbor the one needing the switch. These are possible net operating gains, not a frequency estimate.

An original individualist given the same later powers would use only the first opportunity, so $I=0.4$. The real successor also switches on the second and $L=0.6$. A founder valuing authority at $0.35$ with $\Delta R=1$ pays up to $0.15$, even though the right costs it $0.20$ in expected material return before the price. At $\rho=0.10$ it would pay up to $0.10$ to bind that particular choice instead. A successor that kept the original goal could justify buying the same option at a price below $0.4$ on material grounds alone. These are conditional comparisons for an already installed goal. The agreement which elicits a partner's original participation may still require the changed objective.

Under an exact match, for example when the changed office always approves the same duty as a standing order, the two subtractions in (1) are identical. If the power to leave also changes the price a partner offers or the investment the partner makes, $F_s(a_0)$ need not match the earlier contract. Add the difference between the founder's return from reproducing $a_0$ **in the new environment** and its old return. These responses can be the entire material value of the right. Alternatively compare the two complete resulting lotteries directly.

## A bound that can be checked across agreements

Suppose there is an agreed list of material consequences $X$ and a common ordering of improvements, possibly incomplete. A consequence may include water at two dates, supplies after accidents, a partner's losses, or survival of the district. Preserve joint outcomes and dependence. Let the unknown material utility $v$ be increasing on the order in the weak sense, with range at most $M$ in the earlier work units. There may be uncertainty about risk and relative weights on the different goods. Suppose *the same founder* faces several choices $k=1,\dots,n$. For each comparison of a chosen agreement with a feasible rejected one record
\[
   d_k(x)=P_k^{\rm chosen}(x)-P_k^{\rm other}(x),\quad
   r_k=\Pr_{\rm chosen}(R)-\Pr_{\rm other}(R),\quad
   c_k=\text{extra price paid for the chosen one}.
\]
Use the founder's anticipated distributions including failures, conditional acceptance, strategic reactions and the actual later preferences. A material price already included in $X$ must not be charged again. With additive authority and a constant marginal cost of early work, a compatible ranking has
\[
               d_k\cdot v+\rho r_k\ge c_k
                             \quad\text{for every }k.              \tag{2}
\]
The right may be **lost** by a chosen agreement. Negative $r_k$ can bound $\rho$ above. Include all relevant alternative comparisons to make this a test of choice on a known menu.

Call a set $U$ of consequences upward closed when it contains every improvement of every one of its members, and include the empty set. For any nonnegative weights $w_k$ with sum one define
\[
          B(w)=M\max_{U\ {\rm upward\ closed}}
                        \sum_k w_k\sum_{x\in U}d_k(x).
\]
An exact test in a finite consequence space is
\[
      \boxed{\qquad
          \sum_k w_k(c_k-\rho r_k)\le B(w)
                     \quad\hbox{for every such }w .\qquad}         \tag{3}
\]
In particular if $\sum w_k r_k>0$, it requires
\[
              \rho\ \ge\
              \frac{\sum_k w_k c_k-B(w)}{\sum_k w_k r_k}.          \tag{4}
\]
Use the reverse bound for a negative denominator. A failure at zero denominator cannot be repaired by changing the price of this right. Intersect all these bounds with $\rho\ge0$ for a founder valuing this kind of choice weakly positively. A negative coefficient is also a well-defined hypothesis if one instead wants to test aversion to another person's discretion.

**Proof of sharpness.** Shift $v$ into $[0,M]$ since every row $d_k$ sums to zero. Write $v(x)=\int_0^M{\bf1}\{v(x)\ge t\}\,dt$. Every nonempty slice is upward closed. Thus the maximum of $(\sum_k w_k d_k)\cdot v$ is exactly $B(w)$, attained by $M$ times an indicator. This proves necessity. For sufficiency, the possible vectors with coordinates $d_k\cdot v$ form a compact convex set, the linear image of the bounded order inequalities on $v$. Subtract the nonnegative orthant, giving a closed convex set. A vector $(c_k-\rho r_k)_k$ outside would have a strictly separating linear functional. Its coefficients must be nonnegative, since the set extends arbitrarily far in every negative coordinate. Normalize them to sum to one. Its maximum on the set is $B(w)$, contradicting (3). This proves sufficiency. The finite inequalities (2) with $0\le v\le M$ and the order constraints also give a direct way to compute the interval. Strengthening them by a common strictly positive slack tests strict choices.

### Two individually inconclusive purchases

Take two levels of home supply, low and high, with $M=1$. Let $u$ be the utility difference. In the first agreement the founder chooses the right at an extra price of $0.24$ and the chance of high supply rises by $0.30$. In another it chooses the right at a discount of $0.10$ and the chance of high supply falls by $0.20$. In both $r_k=1$. The restrictions are
\[
                 0.30u+\rho\ge0.24,\qquad
                -0.20u+\rho\ge-0.10 .
\]
Each choice separately is possible at $\rho=0$. One requires $u\ge0.8$, the other $u\le0.5$. Use weights $(0.4,0.6)$ to eliminate the material difference. The pair requires $\rho\ge0.036$, achieved with $u=0.68$. These possibilities can arise when choice sometimes gains a better local route, while at other sites a joint-minded successor switches for the other district's sake. If different founders make the two purchases the common $u$ needs a separate justification.

For one exactly matched pair $d_k=0$ a positive $c_k$ gives the direct bound $c_k/r_k$ when $r_k>0$. Conversely an enforced arrangement $0.30$ cheaper with the same consequences, chosen while the local right was for sale, gives an upper bound of $0.30$ for a certain right. This comparison prices the additional **power** independently of an intrinsic reward for just bearing the title of a changed office. If such a title differs between the two arrangements too, include an additional column or match it separately.

## What counts as a match?

Matching each measured marginal can be too weak. Equal chances of having water and of having a working pump could mean getting both together half the time or getting exactly one every time. A district that needs both can value the former by $M/2$ more with no control preference. Also, observations of every completed order miss the effects of agreements refused before observation.

With two distributions known to be within $\epsilon_1,\epsilon_2$ in total variation of the ones used for a calculation, the maximum error in their utility difference is at most $M(\epsilon_1+\epsilon_2)$, by the same slice argument. Subtract this amount from the measured price for a conservative lower test and apply the analogous allowance to each observation in (3). When only $M$ and the chance of a materially different delivery are known, even a very rare emergency can support payment up to their product in purely material utility. Claims of a positive authority value have to clear this allowance or justify tighter observations.

These are conditional identification results. Another procedural preference changing across the same offers, an unobserved way to escape a harmful partner or a different belief about enforcement can all contribute to the inferred price. Kreps's menu representation (L135) gives a reason to test uncertainty about later tastes. The paired decision and lottery tasks of Bartling, Fehr and Herz (L136) concern a principal's own control. Here we need the founder's anticipated law under a **different** decision maker, including its authority over whether the deal is actually executed.
