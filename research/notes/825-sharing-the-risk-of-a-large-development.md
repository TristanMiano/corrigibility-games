# Sharing the risk of a large development

[824](824-an-advance-agreement-to-develop-a-tool.md)
solves the deterministic investment problem.
If the parties can sign a lottery over **whether
to do the development**, a high fixed expense
per unit of effective private product need no
longer stop genuine voluntary amendment. This
test distinguishes a resource comparison from
the authority to expose oneself to risk.

## What must be committed

Before seeing the draw place both the
development resources and a contingent
instruction into a joint automatic device.
It can expend the chosen resources and
deliver the tool on one arm while returning
them on the other. The supplier incurs the
actual private cost only on performance.
The instruction conditions production or
actual installed utility on the draw and
on successful execution. The device can
implement a binding lottery only if neither
party can recover the submitted resources
or avoid an unfavorable arm **after** learning
the result. One implementation is a sealed
batch process revealing the result only at
joint release. There is no chance to rescind
after observing whether development was
needed. Attack remains possible before
execution and afterward with spent resources
sunk. Independent sites and depot consequences
are unchanged. This is a stronger requirement
than a conditional agreement paying upon
delivery. Human or other irreducibly
discretionary effort after seeing the draw
may prevent it. Reserve the extra assembly
and checking work separately and compare
a purchase price below.

Use the same $H,\kappa,\nu,r,Y,A$ as in 822.
Write the radius gain $x=R(y)-A$ on
$[0,X]$, where $X=R(Y)-A$. Write
$h(x)=Hy+\kappa y^\nu$ as a function of
this gain in this note. As in 799 at a
mean gain $x$, the joint length is bounded
by $B+x$ and expected supplier service
must cover at least the mean private cost.
Any attainable pair of mean radius gain
and cost that leaves at least $B$ for the
controller is implementable by using the
**same new goal on all arms** with new
coefficient equal to mean cost divided
by $B+x$. Define $h_*(x)$ as the least
mean expense among lotteries at that
mean gain. The optimal service is

$$
       \max_{0\le x\le X}
             \big[(B+x)^r-h_*(x)^r\big]_+^{1/r}.               \tag{110}
$$

A winning positive $x$ entails genuine
installation in the constructed agreement
even when neither development nor delivery
is called for. The choice of the largest
realizable length permits arbitrary ordered
assignment and joint changes on either arm,
with no alteration of later bargaining
rights.

## Which sizes will the parties use?

For $x>0$ put $y=((A+x)^r-A^r)^{1/r}$.
Then

$$
 h'(x)=(H+\kappa\nu y^{\nu-1})(R/y)^{r-1},\qquad
 \frac{d\log h'(x)}{d\log y}=
    (\nu-1)\frac{\kappa\nu y^{\nu-1}}{H+\kappa\nu y^{\nu-1}}
                 -(r-1)\frac{A^r}{R^r}.                        \tag{111}
$$

The last expression increases strictly
from a negative to a positive value when
extended to unbounded sizes. Thus $h$ is
first strictly concave and then strictly
convex. Also $h(x)/x$ tends to infinity
both at zero and at infinity. The derivative
of $xh'(x)-h(x)$ is $xh''(x)$, so the
ratio strictly decreases to one minimum
then strictly increases. On the capped
interval let $x_b$ be its unique minimizer
and let $m=h(x_b)/x_b$. The point may
be the right endpoint. The least mean
expense has the simple form

$$
        h_*(x)=
          \begin{cases}
            m x & 0\le x\le x_b,\\
            h(x)& x_b\le x\le X .
          \end{cases}                                         \tag{112}
$$

Indeed this is a convex minorant, with
matching derivatives at an interior join.
Jensen's inequality gives its lower bound
on mean cost. Mixing zero and $x_b$
attains it on the first segment, and
deterministic development attains it on
the second. No other size lottery gives
a better technology.

The maximum in (110) is positive in gain
over $B$, since the derivative of the
inside expression at zero is $r B^{r-1}>0$.
Its maximizer is unique: the sign of the
derivative away from zero is that of
$1-h_*'(x)(h_*(x)/(B+x))^{r-1}$. The first
factor in the subtracted product is
nondecreasing, and the ratio strictly
increases by convexity, $h_*(0)=0$ and
$B>0$. In particular strict improvement
over the best deterministic development
occurs precisely when

$$
                m>1,\qquad
              x_*=\frac{B}{m^{r'}-1}< x_b .                    \tag{113}
$$

Then $x_*$ is the optimizer, and only
the probability $x_*/x_b$ of full $x_b$
work is needed. At that mean the original
deterministic cost strictly exceeds the
chord. Otherwise the maximizer lies at
or past the join and is already available
with a deterministic agreement. At the
boundary of (104) and above, where no
deterministic effort pays at $z=AT$,
the mixed improvement at that forecast
is strict.

## Renewal, purchase and a withdrawal test

Let $Z_b(z)$ be (110) at $B=A+\delta z$.
The service recursion has a unique positive
fixed point $K_b>AT$. It is continuous,
increasing, maps $[AT,R(Y)T]$ into itself,
and strictly improves on $AT$ there at the
lower endpoint. Also $Z_b(z)/z$ strictly
decreases: substitute $x=u z$ as in (109).
The capacity term per unit $z$ is
$A/z+\delta+u$, strictly decreasing. The
cost term per unit $z$ is $h_*(uz)/z$,
nondecreasing by convexity and zero at
the origin, while the feasible interval
shrinks. This proves uniqueness. It gives
the upper bound over plans and an equilibrium
by the same conditional projection and
attainment arguments as (27) and 817.
A lower contingent mean price would fail
supplier participation. With voluntary
assent on a tie, all arms install the
same new criterion willingly chosen
**before** the draw.

As an example take $r=\nu=2,A=1,\delta=1/2$,
$Y=3/4,H=3/2,\kappa=2/9$. We have
$H>\sqrt2$. Deterministic effort is zero.
Here $X=x_b=1/4$, $h(X)=5/4$ and $m=5$.
Indeed $X h'(X)<h(X)$ in (111).
The lottery solution gives

$$
       K_b=\frac{1}{\sqrt{24}/5-1/2},\qquad
       x_*=(1+K_b/2)/24<1/4,\qquad b=1/5 .
$$

Substitution in (110)–(113) verifies the
interior solution. It is worth up to
$K_b-2$ in private goods for the founder
to equip the entire expedition in this
case, assuming all later sites provide the
same checking work and no later purchase
or rental is available. In general compare
$K_b$ with $K_a$ in 824 for a choice
between the two advance technologies.
Equality requires no extra price for
the lottery to be optimal. Each interested
supplier faces just its own single
development choice.

If **the supplier can withdraw before
development after seeing the arm**, having
spent nothing and able to keep its private
outside product, each performed size must
again earn its own cost. The bound of
824 then applies on each arm and to the
whole lottery. Thus the positive result
above (104)'s cost threshold is lost,
even if the controller could precommit.
If instead only the controller can veto
before an arm is executed, the no-work
arm of the displayed construction fails:
it gives the controller less than $B$
in that realization. At the independent
forecast $z=AT$ with $H\ge T^{(r-1)/r}$,
any positive size leaving at least $B$
gives the supplier strictly less than
its total cost by (107)–(108), and a
zero size leaving $B$ gives it nothing.
No lottery can then pay the supplier in
expectation even with this one-sided
veto. With richer continuation forecasts
a controller-only veto could still allow
compensation between different positive
sizes. That wider question is left open.
All of these comparisons hold fixed the
ability to pay for the new interest
throughout future negotiation, and change
the time at which one of the signers may
reconsider.
