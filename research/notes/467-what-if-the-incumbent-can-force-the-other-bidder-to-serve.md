# What if the incumbent can force the other bidder to serve?

**E12, an exact lower price with a constructive response.** In [466](../notes/466-a-second-provider-can-bargain-for-the-users.md) the incumbent always matched a rival whose offer it could profitably meet. That can make offering more than one would actually deliver an attractive way of helping people. Let the incumbent commit some capacity elsewhere before final offers. What can the rival still guarantee? The answer is governed by **the losses on actually serving, if positive**, in addition to the cost of a credible order. Improving the rival's own productivity can now be important even when it never serves.

## A guarantee against every matching decision

Keep the late game. Let $\mathcal Z$ be a nonempty finite menu of positive rival orders, each through $g\le Q$, funded even upon exercise. Allow a general reservation expense $r(z)>0$, and a net additional value $p(z)$ to B on actually winning, before charging $r(z)$. Its additional concern is $\theta z$ at the possible offers. A can supply any $y\in[0,Q]$. It can post a binding floor and can restrict the ceiling on what it can supply later. For example, it can make real simultaneous appointments of its limited local capacity elsewhere. Effective restriction requires that these be observable in time and not cheaply replaceable. Give that power a price below. If an order secures less than the claimed $z$ on exercise use the value at real use.

Consider
$$
  S=\max_{z\in\mathcal Z}\{\theta z-r(z)-[-p(z)]_+\},\qquad
                  y_C=[S]_+/\theta .                                \tag{1}
$$
At $\theta>0$ this is a lower bound on the price A pays **if A serves for sure**, even against arbitrary committed responses specifying when A will top up after B's visible order, provided H remains free to take B. In fact, by placing an optimizing order B can get at least $S$. If A tops up, H gets at least $z$ and B gets at least $\theta z-r(z)$. If A does not, B serves for $\theta z-r(z)+p(z)$. For $S>0$ an optimizing $z$ exceeds $y_C$. A posted floor already at least that high also suffices. On any path serving through A, B gets no more than the interest on the actual award, with a posting expense if it submitted. This proves the bound for certain service, including a bound on the mean if the actual price is randomized. Kept explicit here are the lack of other payments to B and the absence of a cheaper way to terminate its option.

Suppose $p(z)=\omega-\beta z$, $\beta>0$. The bound is **attained with just a ceiling**, without a right to make arbitrary promises about individual orders. Post $y_C$ and make the maximum available for matching
$$
             m=\max\left(y_C,\ \min(g,[\omega/\beta]_+)\right).       \tag{2}
$$
For any offer above the floor, match whenever B would weakly like to win at the same human price and decline whenever it would lose on service. This follows mechanically from the remaining physical capacity and A's interest in matching up to $Q$. Thus B faces the less favorable outcome in (1) at every larger order. It declines to post, including on indifference. A smaller order loses and wastes its fee. A gets a strictly positive $R-\alpha y_C$. Relinquishing the job cannot beat this, and any other deterministic procedure in which A wins must pay at least that much of a **price to H**. In particular the result is optimal for A among all deterministic floors and ceilings. The losing branch for A has payoff at most zero. If B is allowed to randomize among best replies giving A both winning and losing states, a winning realization after any particular optimal B order still gives B at least $S$ under deterministic A responses. Losing the job also cannot improve A's return. The comparison with menus that pay B or condition its authority is separate.

The argument extends to arbitrary nonincreasing $p$ with a sign threshold. At a jump one can use the largest nonnegative feasible price from the finite menu, or zero if none. If A itself must quote on a price grid, round $y_C$ up and take the largest matchable nonnegative-profit B price in place of $\omega/\beta$, with the same maximum. This gives the least winning price when feasible on that grid. The limiting formulas for continuous rival orders below use increasingly fine menus. This avoids a purported optimal bid an infinitesimal amount above a ceiling when barely winning is the best one could do. The lower bound and the constructed deterring order compare all offered amounts, including the limiting case. Strictly deterring offers approach the bound from above as long as price slack remains.

## Size of the effect

Let $r(z)=F+kz$ and offer all amounts up to $g$ in the dense-menu limit. Put $c=\theta-k$ and $d=\min(g,[\omega/\beta]_+)$. Maximizing $cz-F-[\beta z-\omega]_+$ gives
$$
 y_C=
 \begin{cases}
  0 & c\le0,\\
  [cd-F]_+/\theta & 0<c\le\beta,\\
  [cg-F-[\beta g-\omega]_+]_+/\theta & c>\beta .
 \end{cases}                                                        \tag{3}
$$
Indeed the slope is $c$ before the break and $c-\beta$ afterward. If $\omega<0$, the penalty at zero only makes the middle case smaller before truncation. The source of leverage changes at $c=\beta$. Below it, expanding the possible offer past the profitable service point stops helping. Above it, a changed holder may rationally risk a real loss on serving. It can sustain a useful award even after the old private incentive to operate has disappeared.

Let $y_U$ be the unrestricted price from 466, using $\omega\le\beta Q$. Suppose A can cause any such credible capacity reduction at a single minimum fixed expense $f$, and the resources released have no other net benefit. It purchases the reduction when
$$
                           f<\alpha(y_U-y_C),                         \tag{4}
$$
and refrains on the reverse strict inequality. Both survive at equality. This is a price for **making an otherwise attractive later response unavailable**, accounting for all equally effective techniques. If releasing the reserve is profitable in itself, price the foregone options in $R$ and compare at the actual cost. A simple announcement that can be reversed for free has no effect at a later subgame in which matching wins strictly. With a quantity-specific opportunity cost $f(m)$, compare the expense of that number of units plus A's best price at each ceiling. It may then prefer an intermediate response. A binding contract with another site or paying to change the objective that would have wanted to match are both candidate ways to get the restriction. Grounds for their price and observability matter.

Take $Q=12,\alpha=\beta=1,\omega=3,g=8,F=1,k=1/4$. At $\theta=2$ the unrestricted price is $6.5$ and the restricted one is $4$. The latter is attained at a ceiling of four. A would pay less than $2.5$ to obtain the restriction. At $\theta=1$ the unrestricted price is $5$, the restricted one is $1.25$ and a ceiling of three suffices. The expensive prospect for B in the second case is serving above three, with the extra concern growing more slowly than the real cost inclusive of dispatch. At $\theta=2$ even $\omega=-2$ leaves $1.5$ above home use in (3). The focal operating assignment in all these positive examples remains with A.

## Exact requirement for a substantive increment

Given a target $t>0$ over the home alternative, the guarantee $y_C\ge t$ requires and suffices that some feasible order satisfy
$$
              z>t,\qquad
              \theta\ \ge\ \frac{r(z)+[\beta z-\omega]_+}{z-t}.       \tag{5}
$$
This gives a frontier over concern, expensive order capacity and real fallback productivity. The interest is valued on the **same** award even when delivered by the other party. The amount B must be able to direct or deploy can exceed the amount people receive. With $F+kz$ and a continuous funded interval from zero, the least ratio occurs at the largest feasible order through the profitable region, or at the largest feasible one overall. On the first region it decreases strictly. On the second its derivative has sign $\omega-F-(\beta+k)t$. With arbitrary funded menus one tests those endpoints and the first order beyond the break if necessary. A price limiting only registration expense, with no ability to execute the order, cannot satisfy (5). If a natural alternative already gives the target, the incremental problem itself changes.

This lowers the demand for an unalterable human veto. When the rival really wants to improve the users' outcome, the incumbent can for its own reasons do the work. Two demands remain especially strong. B must be able to submit something people can rely on. And a joint bargain, an amended preference or a different ability to reward B must not let the parties purchase a cheaper way around that order. We test these possibilities before drawing conclusions about the early adoption of the interest.
