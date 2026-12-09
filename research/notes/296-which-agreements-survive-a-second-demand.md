# Which agreements survive a second demand?

One opportunity after disclosure changes the problem. Suppose Blue can order a new controller **before** Red makes the last routing proposal. Blue could buy a credible demand for more, even when its first negotiated change was completely genuine. The same boundary governs two different failures of stability. It also locates repairs by changing the *shape* of the negotiated preferences.

## The amendment opportunity

Use [the one-destination plant](290-what-would-red-still-choose-after-the-last-lesson.md) and [the two founders' menu](291-who-pays-for-independence.md). Write
\[
 r(t)=a-C(t),\quad y(t)=b+t,\quad U=sZ,\quad V=(1-s)Z,\quad
                     \delta=V-b>0.
\]
Consider interior peaceful proposals $0<t<T$, $t\ne\delta$, $b+T<Z$. Sunk initial payments can again be shifted out of the objective. The first agreement installs one concave, weakly increasing cross-product bonus of bounded slope, zero at the origin. At $t>\delta$ it is Red's $F(y)$, at $t<\delta$ it is Blue's $G(r)$ and we require $r(t)>U$ so that Red can strictly prefer a slightly dearer bargain to contest. Use sufficiently large finite bounds for the specified bonus slopes.

After the lesson, Blue can keep its controller or pay to adopt a new, publicly effective acceptance rule. Only then does Red choose a routing or contest. The technology can be a new preference or an equally effective delegate. The rule must actually change behavior before the proposal. Private resolutions that Red never learns cannot create a new response. Red retains contest throughout. An additional change by Red at its own last choice that merely substitutes another available routing has no strategic benefit.

Call an initial agreement stable here if **Blue's then-current self has no strictly profitable new rule** and the original routing is sequentially optimal without amendment. This is weak stability, with the original action kept on indifference about amending. Below we derive the zero amendment cost boundary and then price strictly positive costs. The amendment opportunity is asymmetric because Blue is the responder in the production game. Neither founder's initial participation follows from this test.

### Which demands are feasible?

For a target $d>\delta$ one way to create a new reservation value is to give Blue a taste for the upper end of its **own** output distribution. Set
\[
 u_B(y)=y+\gamma(y-b-d)_+,\qquad
           \gamma=\frac{d-\delta}{(1-s)(Z-b-d)}.
\]
The value of a sure $b+d$ now equals that of contest. Lower offers are rejected. This is a genuine change of lottery rankings, even though the order on sure outcomes of the same color is preserved. The extra reward can represent a deliberately adopted stretch goal only achievable in a very good outcome. A teacher still valuing its own expected output can prefer buying that commitment for bargaining reasons.

If the bonus is weakly increasing with slope at most $L$, the greatest possible increment to the comparison in favor of contest at $b+d$ is $(1-s)L(Z-b-d)$. To see this, subtract its value at $b+d$ from $(1-s)$ times its value at $Z$, and bound the increase between the two outcomes. The construction attains the bound. Thus the strongest such demand above $\delta$, before truncating at $T$, is
\[
                 d_L=\frac{(1-s)(1+L)Z}{1+(1-s)L}-b.            \tag{1}
\]
Alternatively a bonus starting at $b+T$ with slope $(d-\delta)/[(1-s)(Z-b-T)]$ leaves Blue linear over **all** peaceful offers and sets the same contest reservation. It requires more slope below capacity but also demands expected delivery at least $d$ from a lottery of routings. For $0\le d<\delta$ with $r(d)>U$, the earlier Blue cap of slope $(\delta-d)/[r(d)-s\min\{r(d),Z\}]$ makes $d$ the least accepted delivery. These constructions supply the relevant deviations without an exogenous commitment to irrational rejection.

## A common tangent test

Write $r=r(t)$, $y=y(t)$ and $m=C'(t)$. Define
\[
 \begin{split}
 \Xi(t)&=U+mV-(r+m y)\\
       &= C(t)+C'(t)(\delta-t)-D-\delta .                       \tag{2}
 \end{split}
\]
This compares the control lottery and the agreement in a linear valuation using the **marginal conversion cost at the agreement**. In production terms it compares the tangent to the cost curve at $t$, evaluated at $\delta$, with the red resources $a-U=D+\delta$ available for settlement.

**Theorem.** Give Blue access to the nearby public demand choices above and start with zero amendment cost. A one-party goal of the specified concave form can implement the target stably against the extra opportunity if and only if $\Xi(t)\ge0$. In the construction both current selves can voluntarily carry out the target, but one is indifferent between the target and contest. The strictness issue differs on the two sides.

### Red had agreed to care about Blue, $t>\delta$

At an interior optimum against the unchanged responder, $m$ is a supergradient of $F$ at $y$. Indeed the left derivative there must be at least $m$ and the right derivative at most $m$. Concavity gives
\[
 U+sF(0)+(1-s)F(Z)\ \le\ U+F(y)+m(V-y).
\]
If $\Xi<0$, Red strictly prefers its target to contest under **every** such goal. By continuity it will also settle at a slightly larger demand. Blue can profit by committing to that demand. Red's peaceful objective is strictly concave in $t$ so the cheapest surviving point above its unique maximizer is its best response. This proves necessity.

If $\Xi\ge0$, the linear bonus $F(v)=m v$ gives Red peace margin $-\Xi\le0$ at its unique peaceful maximizer $t$. The cap $F(v)=m\min(v,y)$ gives the same peaceful maximizer and strictly positive margin by the two-realization comparison in the first note. A convex combination attains margin zero. Only $t$ is as good for Red as contest. An attempt to demand more leads to contest, worth $V<y$ to this still unchanged Blue. A lower demand cannot improve Blue's receipts. Strict concavity also precludes a lottery over other routings that is as good for Red as the target.

### Blue had agreed to care about Red, $t<\delta$

The unchanged Red offers the least acceptable delivery. Blue must be indifferent between $t$ and contest since the target is interior and any strictly accepted $t$ admits a slightly cheaper acceptable one. A Blue that likes some sufficiently close higher delivery can make that its new minimum, with Red still willing to pay it. Since lower offers are rejected, stability requires $t$ to maximize the present Blue's concave peaceful objective $y(z)+G(r(z))$. Thus $1/m$ is a supergradient of $G$ at $r$. The contest value is bounded by
\[
                     V+G(r)+(U-r)/m .
\]
Indifference to the target requires $\Xi\ge0$.

Conversely the linear $G(v)=v/m$ gives Blue peace margin $-\Xi/m\le0$ at its strict peaceful maximum. The cap $G(v)=\min\{v,r\}/m$ also has that strict maximum. If its margin is nonnegative interpolate between them to obtain zero margin. Otherwise increase the cap slope to
\[
                     \frac{V-y}{r-s\min(r,Z)}>1/m .
\]
All cheaper offers then lose blue output at the same bonus and all larger ones sacrifice red output too rapidly. At $t$ the lottery and agreement tie. Red's least acceptable offer is $t$, and no amendment can buy a better outcome for the current Blue, including by randomizing. This proves sufficiency. $\square$

The two arguments use different consequential effects. In the first, Blue wants more of its own good but Red has no willingness to give it. In the second, **the changed teacher itself** values further concessions less than what they would cost the student. Making a preference change genuine is only one of these requirements.

For quadratic retooling the boundary is particularly simple:
\[
          (t-\delta)^2\le\delta^2-2D/\kappa .                     \tag{3}
\]
The same expression appears in the [two small edits that jointly support a delivery](291-who-pays-for-independence.md#a-narrow-reason-for-both-to-change). Here it tests a single edited goal against another decision opportunity. The relation comes from the common marginal contest comparison. When (3) fails with $D$ large, the control option is cheap to give up and extra concessions remain affordable. This makes peace attractive while a particular split can be vulnerable to renegotiation.

## How much can actually be demanded from a changed Red?

For a known concave $F$ implementing $t>\delta$, define $d_R$ as the greatest $d\in[t,T]$ with
\[
        a-C(d)+F(b+d)\ \ge U+(1-s)F(Z).
\]
On this interval the left side decreases strictly past $t$. A teacher that can buy any stretch bonus of slope through $L$ for fixed expense $k$ obtains the gross improvement
\[
                 [\min\{T,d_L,d_R\}-t]_+                        \tag{4}
\]
from the best such public amendment. It pays if this exceeds $k$, with a tie at equality. Formula (1) bounds all acceptable demands in this class, and Red can always contest. The stated maximum is attained by a threshold bonus when positive. A rule causing outright contest is worse for the original Blue. If $k$ is paid from a distinct previously earned balance, the late comparisons are unaffected and the founder has to anticipate the expense when deciding to teach.

For lotteries of peaceful routings one still has $\mathbb E[d]\le d_R$ at Red participation, by concavity of Red's peaceful payoff. Even a lottery including some contest probability must meet that condition on the remaining peaceful branch whenever it has positive probability, and contest itself pays Blue less than the original target. A sufficient implementability bound for the same $d$ with random routing is the larger slope using $b+T$ above. Between the two slope bounds, a kink at $b+d$ can make a spread appealing to Blue, so the deterministic-price formula alone need not price every lottery commitment.

### The smallest exposure within the concave class

An especially cautious founder can minimize $d_R$ itself. Put
\[
 A_0=r-U+s m y,\qquad H=(1-s)(Z-y),\qquad
                 \omega_*=\min\{m,A_0/H\}.
\]
$A_0>0$ is the peace margin under the cap of slope $m$. Consider two goals with slope $m$ through $y$, thereafter slope either $0$ or $\omega_*$. Both are feasible for any slope budget admitting the target. For either tail slope $\omega$ define $d(\omega)$ as the largest $d\in[t,T]$ satisfying
\[
             C(d)-C(t)-\omega(d-t)\le A_0-\omega H.
\]
The least $d_R$ over **all** eligible concave bonuses implementing $t$ is exactly
\[
                         \min\{d(0),d(\omega_*)\}.              \tag{5}
\]

**Proof.** Any candidate $F$ has $F(y)\ge my$. Write $X=s[F(y)-my]\ge0$ and $\omega=[F(Z)-F(y)]/(Z-y)\in[0,m]$. Its margin at the target is $A_0+X-\omega H\ge0$. At $d>t$, concavity between $y$ and $Z$ bounds its margin below by
\[
             A_0+X-\omega H+\omega(d-t)-[C(d)-C(t)] .
\]
The least permissible $X$ for this bound is at least $[\omega H-A_0]_+$. Over $0\le\omega\le\omega_*$ the resulting expression is affine, so its minimum is at an endpoint. If $\omega>\omega_*$ is possible, the lower bound there increases with $\omega$ because $d-t>0$. Thus every $d$ tolerated by both endpoint goals is tolerated by every feasible goal. The two endpoints themselves have $X=0$ and attain the displayed bound at every $d$. This proves (5). The affine tail beyond $Z$ can be continued or saturated there without affecting the comparison. $\square$

A simple cap minimizes the value of a teacher's extraordinary success in contest and makes a promised delivery easy to motivate. The same feature can leave Red especially willing to pay an extra demand to avoid that contest. Giving some additional weight to Blue's very largest outcomes can reduce this exposure. At $\Xi\ge0$ equation (5) gives $d(\omega_*)=t$. At $\Xi<0$ the minimum exceeds $t$ for the stated interior cases. Even then a positive amendment cost or insufficient upper-tail capacity can protect the split.

## Reopen both numerical agreements

Use $a=18,b=3,Z=20,s=3/4,T=4,\kappa=1$. Here $U=15,V=5$ and $\delta=2$. The interval in (3) runs from $2-\sqrt2$ to $2+\sqrt2$ before the other participation restrictions.

### The teacher would charge a changed student more

At $t=3.1$, $r=10.095,y=6.1,m=4.1$. A cap with slope $4.1$ gives $A_0=13.8525$, so Red would even take $d=4$ to avoid a contest. A Blue with stretch budget $L=0.7$ can force all four units, since $(4-2)/[(1/4)(20-7)]<0.7$. It pays $k=0.05$ to do so. Red's original return net of the $0.5$ installation and base expense in the [indivisible lesson](291-who-pays-for-independence.md#an-adoption-path-with-two-reversals) would then be $18-12-0.5=5.5$ against fallback $9$. That original cap package loses the founder's consent.

Now $H=3.475$ and $A_0-mH=-0.395$. Red can choose a tail slope of $3.985$ after $6.1$ blue units. The contest margin is strictly positive at $0.004625$. At just $0.05$ more delivery, Red would lose
\[
             (4.1-3.985)0.05+0.05^2/2=0.007
\]
of this margin and prefer contest. Even an amendment allowing a lottery cannot recover the teacher's $0.05$ expense. Red's genuine negotiated goal survives, the founder receives $9.595$ and Blue obtains its $6$ reservation value on the original zero-advance terms. This is the optimal available Red return in the base one-lesson menu with this added costly revision. To see this, a Red that never changes would require $r(t)\ge15$ and an entry payment of at least $3.1$ blue units on site, which are incompatible. The old contest gives Blue too little. A changed package must convert at least $3.1$ units and pay the original fee, and a paid later amendment increases that bill if Blue is to participate. This modification of terms attains the resulting upper bound. Fixed-authority delegation at equal price still ties if available.

There is a further alternative if only pure caps can be registered at the start. Red can deliberately leave **just enough** room for the teacher to buy the late demand. For instance put the initial cap at $b+\delta=5$, with slope
\[
        M=\frac{C(3.15)-(a-U)}{s(b+\delta)}
          =\frac{5.11125}{3.75}.
\]
Red's initial favorite acceptable offer is $2$. It accepts up to $3.15$ including equality. Blue now strictly benefits from buying the change to demand $3.15$, with its stretch slope well within $0.7$. Red's pre-change return is $18-C(3.15)-0.5=9.38875$ and Blue receives $6$ after the two expenses $0.1,0.05$. This is an executable repair with a later strategic edit. The better-tailored first goal above avoids the extra expense. The teacher's later change is unilateral and must be counted separately from the agreed student change.

### The changed teacher might undo its own concession

At $t=1$, $r=16.5$, $y=4$, $m=2$. A minimal teacher cap has slope $1/4.125=8/33$. It motivates agreement at $1$ but leaves the changed teacher willing to order a new goal demanding $1.5$. Red would pay since $18-C(1.5)=15.375>15$. The **current** Blue would gain $0.5-(8/33)(1.125)=5/22$ before amendment expense. Any cost less than that admits a profitable revision.

Instead set Blue's bonus slope to $1/2$ through $16.5$ red clips, then $17/42$ through $20$. Peace at $1$ and contest are each worth $12.25$ to Blue. Every other peaceful offer is worse. The changed teacher therefore strictly prefers to avoid any positive expense for another demand. With $A=9$, $B=3.9$, base costs $0.1$ each, one edit costing Red $0.4$ and zero liquid stock, this target supplies the required participation price. It gives Red $16$ net, above $14.9$ from ordinary contest. No cheaper peaceful delivery is acceptable at entry. The older controller could willingly give way to a new one for instrumental reasons. The new one has its own reason to keep the agreement.

At $t=0.2$ the test gives $\Xi=-0.62$. Any continuous concave teacher bonus making this the least acceptable delivery leaves a profitable nearby revision when amending is free. The **endpoint** $t=0$ behaves differently. A Blue cap of slope $1$ through $18$ red clips makes the zero delivery worth $21$ versus $18.5$ in contest, and every positive delivery lowers its utility by $t^2/2$. At zero, accepting strictly entails no risk of admitting a cheaper offer. In particular enough advance stock to pay all of Blue's bill can change the stability of the arrangement as well as the initial willingness to sign.

These examples use a distinct pre-proposal installation opportunity. If it is physically closed, a teacher choosing only at the actual response cannot force a new proposal. If both parties can announce binding demands simultaneously, if the evidence of reinstallation is ambiguous, or if an outside bidder can pay either successor to walk away, the current incentive and the feasible amendments must be recomputed.
