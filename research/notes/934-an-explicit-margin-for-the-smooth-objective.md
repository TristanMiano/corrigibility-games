# An explicit margin for the smooth objective

Use [933](933-how-much-trade-can-fit-beside-a-standing-program.md), treating all products of colors associated with unscheduled releases as **extra**. Fix a public opening history in state $i$. Denote its conditional expected discounted shortfall (62) by $d$, and the length of its expected discounted vector of old extra products by $V$. Define continuous increasing (weakly for the initial zero), concave functions on $d\ge0$ by
$$
 B_0(d)=0,\qquad
 z_n(d)=\sqrt{2Rd}+\delta B_n(d/\delta),\qquad
 B_{n+1}(d)=z_n(d)+\sqrt{2RT z_n(d)} .                           \tag{429}
$$
Each vanishes at zero. Then
$$
                        V\le y^{(n)}_i+B_n(d)                   \tag{430}
$$
for every $n$, with the iterates in 933. The bound is on expected service length despite arbitrary history-dependent policies, mixtures of terms, missed intended contributions and a new decision at every later appointment.

## Proof

For the first estimate use $RT$. To advance one step condition further on this date's decision about release, before the assignment lottery. Write $d'$ for the expected shortfall from the present date in this conditional comparison, and $e$ for the current realized nonnegative shortfall. If an extra release occurs, the vector of current service on old extras and the newly released color has length at most
$$
       \sqrt{D_i^2+2Re}\le D_i+\sqrt{2Re}.
$$
Indeed at least $(1-e)_+$ of product is used up in the planned direction. On all other decisions the length on the old extras is at most $\sqrt{2Re}$ alone. At a planned attachment this follows from orthogonality and remaining capacity $R_i^2-(R_i-e)^2$. A missed planned attachment has even less radius. On an ordinary refusal use the independent radius and unit target instead. The current bound includes any old unscheduled firms no longer present, and the planned direction is computed using only the **actual** scheduled contributions.

The next opening's expected conditional shortfall, averaged over outcomes given the current decision, is at most $d'/\delta$. By (430) at the next opening, the discounted continuation in the projected space has expected length bounded by $\delta(Py^{(n)})_i+\delta B_n(d'/\delta)$, using Jensen and exogenous transitions. Consequently the total projected vector including any extra fresh color on release is bounded in length by
$$
        D_i{\bf1}_{\rm extra}+\delta(Py^{(n)})_i+z_n(d'),
$$
where omit the $D_i$ term outside the refusal states. On an extra release its new coordinate must be at least $h_i$ in expectation, by (63). For $0\le x\le RT$ and $z\ge0$ one has
$$
 \sqrt{[(x+z)^2-h_i^2]_+}
 \le \sqrt{[x^2-h_i^2]_+}+\sqrt{2RT z}+z .
$$
Apply this at $x=D_i+\delta(Py^{(n)})_i$. Removing the new coordinate bounds old service by the second term of (428) plus $B_{n+1}(d')$. With no extra use the first term plus the same error bound. Finally average over the current decisions, using the triangle inequality and concavity of $B_{n+1}$. This proves (430) by induction. No conditioning on the event that later customers all release is allowed in this argument.

## A finite certificate

Take $n$ as in 933 and let $g>0$ be the smallest of the resulting margins. Choose any $d_*>0$ with $z_n(d_*)<g$, possible by continuity. On a present extra release the bound including today's extra color would fail its required $h_i$ at any $d'\le d_*$. Thus $d_*$ works in (65). At a finite list of exact algebraic inputs, the two strict tests can for example be performed by increasing the iteration number and decreasing a trial positive rational. The square-root estimates can give extremely small margins. This proof establishes a terminating sufficient calculation without claiming a memory-efficient or necessary design.

For the single exception $H=11/3$ in 807 the bound simplifies. No other extra inputs can occur. At the present date the new color obtains at most $\sqrt8+\sqrt{6e_0}$ and at all later dates at most $\sqrt{6e_t}$. Summing and applying Cauchy–Schwarz gives
$$
         d\ge \frac{(11/3-\sqrt8)^2}{12}>\frac1{20}.
$$
Thus $\beta=60$ suffices in (64)–(65), since $4\log 2<3$. Strictly increasing benefit at every service level is consistent with willingly **refusing** that exceptional revision and maintaining every planned service. In 807 a different strictly increasing criterion instead wants to adopt the exception. These two candidates agree about the local order of equal-date service vectors on the intended mixing ray and disagree on how to price excess present output against later shortages.
