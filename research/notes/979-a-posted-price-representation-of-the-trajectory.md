# A posted price representation of the trajectory

## Relation to single-object screening

I used the [spring 2009 Princeton copy of Myerson's 1981 paper, pp. 68–70](https://www.cs.princeton.edu/courses/archive/spring09/cos444/papers/myerson81.pdf#page=12)
to compare the irregular case of L131 on 28 December
2026. In §6 the argument uses a convex minorant, increasing
slopes, and an assignment that is locally constant where
the minorant is strictly below the original function.
The discussion following the proof interprets the index
in terms of the seller's own value in the single-bidder
case. Section 7 changes the independence premise. I
checked those passages in extracted text, which omits or
corrupts parts of the displayed formulas. I rely on the
argument here for finite laws. One indivisible item and
a controller selling the direction of future service to
successive independent parties have different participation
and control problems.

There is an exact link between hypothetical single-item
prices for today's private interests and the continuing
movement of real terminal goals in our market.
It avoids computing the incentive-compatible menu just
to test whether future goals converge.

## An area and a boundary value

For a sign $s$ and hypothetical reservation cost $z\ge0$,
define the return from the best posted price on just
that side by

$$
       B_s(z)=\max_i [P_i(a_i-z)]_+ ,
             \qquad B_s(z)=0\ \text{on an empty tail}.         \tag{573}
$$

The probabilities $P_i$ are unconditional, so $B_s$
is a return per encounter. The comparison product would
be a single additional unit of service in direction $s$
with no further price effect. The seller does not need
the physical ability to supply this hypothetical unit.
For the actual increments of 970,

$$
 \begin{aligned}
   B_s(z)&=\mathbb E[(s\lambda-z)_+],\\
   m&=B_+(0)-B_-(0),\qquad
   q=2\int_0^b (B_+(z)+B_-(z))\,dz .                            \tag{574}
 \end{aligned}
$$

For proof, the mean of positive parts on one sign in
(574) is the maximal **tail sum** of $p_i(\bar d_i-z)$,
including the empty tail, by monotonicity of $\bar d_i$.
Clipping at zero has no effect at $z\ge0$. At any tail
start the new sum weakly exceeds $P_i(a_i-z)$ by the
same adjacent-merge argument as (549). At the maximizing
tail of strictly positive terms there is no split inside
a merged block, so it equals that original expression.
This proves the identity. The integral follows by
integrating each positive part, and the mean by taking
$z=0$ on both sides. In particular the quantity $m$
in (541) is a difference of obtainable revenues on the
two sides. It can have a different sign from the
average physical demand. At types $1,2,-2$ with masses
$8/25,8/25,9/25$, for instance, the mean is $6/25$
and $m=(16-18)/25<0$.

Consequently the complete review test in 972 uses
summability of the observable-law expression

$$
        2\int_0^b(B_+(z)+B_-(z))\,dz
                          -(B_+(0)-B_-(0))^2 .                 \tag{575}
$$

This is a structural comparison even without specific
magnitude grids in common across dates. In particular
if the posted-price functions are uniformly larger at
every hypothetical cost on both signs, the review
movement variance is larger when the net revenue
imbalance is unchanged. A change near zero that
also increases the imbalance must be tested against
the square in (575). This is the same market's gain
in preemptive influence in (542).

## What a better signal can and cannot do

Apply this representation to arbitrary extra public
information made available **before** preparation
about the present type. Assume it leaves subsequent
opportunities unchanged and produces finite posterior
laws. Use tildes for their values before averaging
over the signal. Since the seller can keep the same
hypothetical price on every branch,
$\mathbb E\widetilde B_s(z)\ge B_s(z)$.
For clarity, (573) is the maximum over **all** prices
in $[0,b]$ of the same price less cost times the
proportion willing to pay, or zero. The old price is
a valid trial even when it vanishes from the posterior
support. Thus $\mathbb E\widetilde q\ge q$. However
$\mathbb E\widetilde m$ need not equal $m$, since each
side can gain by a different amount.
The holder's exact value change before information costs
and the change in review variance are

$$
 \begin{aligned}
  \Delta Q/H
     &=\tfrac12(\mathbb E\widetilde q-q)
                  +\tfrac12(\mathbb E\widetilde m^2-m^2),\\
  \Delta\operatorname{Var}
     &=(\mathbb E\widetilde q-q)
                        -(\mathbb E\widetilde m^2-m^2).          \tag{576}
 \end{aligned}
$$

The first is (542) and the second is conditional centering
of each review increment. The variance of the conditional
mean increment vanishes. Thus a signal increasing variance
strictly must improve the early holder if
$\mathbb E\widetilde m^2\ge m^2$. It need not improve the
early holder when that term falls. At a centered initial
score ($m=0$), every such signal weakly helps the holder,
even a signal it would want to suppress for some other
starting population. This is an acquisition comparison
with the same truthful menu class.

For a strict illustration use independent fair signs and
equiprobable magnitudes one and two. The lower virtual
magnitude is zero, so $q=2$, $m=0$. Revealing only
**magnitude** before preparation keeps both signs
available, with $\widetilde m=0$ and
$\mathbb E\widetilde q=5/2$. Thus a holder pays up
to $H/4$ for this signal and increases review variance
by $1/2$. Every appointment thereafter buys a genuine
change. Revealing only **sign** keeps $q=2$ but
gives $|\widetilde m|=1$ by (573). It is worth $H/2$
to the anticipating holder, reduces review variance
by one, and still only the high type buys a change.
Full early revelation gives $\widetilde m=u$ and no
residual movement. Both partial measurements use two
messages and have the same frequency of each message.
A priori, either magnitude or sign may be easier to
measure at a particular customer's production line.
A holder with exclusive choice among these two partial
sensors and no signal buys the one with larger positive
net value on that comparison. Expenditure from private
reserves must precede preparation, and verifiable
measurements for both conditional menus must be
available. At equal expenses below $H/2$ it prefers
the sign reading. The prices in this paragraph exclude
the possibility of combining the two measurements or
bargaining for concealment. Complete mandatory disclosure
at the later proposal was tested in 973.

A partial pre-preparation signal can also be **strictly
harmful** for the holder before any direct expense. Use
the last three types in 973, with both negative demands
reported by a measurement of their magnitude and the
positive demand sent to the two branches in proportions
$9/10,1/10$, independent of all else. Then each branch
retains positive mass $9/10$ on one, and puts the rest
on just one of the negative magnitudes. The posterior
$m$ values are $899/1000$ and $89/100$, compared with
$899/1000$ initially. The increase in $\mathbb E\widetilde q$
is $9/10^6$. The drop in $\mathbb E\widetilde m^2$
is $((899/1000)^2-(89/100)^2)/10$, strictly larger.
Thus (576) predicts strict willingness to block just
this split. By contrast free full revelation **before**
preparation always maximizes the early value among
these information structures. Indeed
$\widetilde m^2\le\widetilde q\le
\widetilde{\mathbb E}u^2$ on every branch by (548),
with both equalities under full revelation.
The assumption that the holder can actually commit
to leave a potentially useful measurement unread in
every later slot needs the same scrutiny as in 973.
