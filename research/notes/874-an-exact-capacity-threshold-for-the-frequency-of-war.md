# An exact capacity threshold for the frequency of war

Use [873](873-attaining-the-bound-with-two-live-attack-decisions.md) with
$0<w_0=r<b$, fair independent signs,
sufficient unrestricted payment and
the new customer able to risk at most
$D$ of its own goods. Let
$e=\min(r,b-r)>0$, $d=\max(-N,(L-D)/b)$.
Keep $N\ge2b,L>bN$, arbitrary finite
fee $f\ge0$ and the rule of combat
at zero net settlement gain. These
are arrival rates for a **single**
long-lived operator, not a selection
model.

## Visit frequencies

The public weight at opening $i$
is $W_i=r+b\sum_{j<i}t_j$. Almost
surely every state of $r+b\mathbb Z$
is revisited infinitely often, but
every bounded collection has asymptotic
frequency zero. A short argument for
the two assertions follows. In integer
steps from zero, first exit from
$(-h,k)$ for positive integers $h,k$
has finite time almost surely, since
a block of $h+k$ positive steps guarantees
exit. Stopping the centered sum and
using bounded convergence gives
probability $h/(h+k)$ of hitting
$k$ first. Increase $h$ without
bound and argue also with negative
levels. Visits from any later time
have the same property conditional
on the current position. This proves
recurrence simultaneously on all
the countably many levels. The
maximum probability of any specified
position at time $i>0$ is $O(i^{-1/2})$
by the central binomial bound.
The dyadic occupation argument of
851 now proves the frequency claim.
At any specified recurrent level either
next sign occurs infinitely often
almost surely by repeated independent
fresh trials. The indicators that
$t_i$ agrees with the sign of $W_i$
are independent fair binary variables,
by conditioning on the entire prior
history and using $W_i\ne0$.
Their empirical mean tends to $1/2$.

## The classification

When $D<L-bN$, any settlement fails
the last attack test. There is only
battle, and retaining the initial
goal is an equilibrium. For
$D\ge L-bN$ the voluntary addition
equilibrium has actual negotiated
revision at **every** encounter.
The limiting battle frequency almost
surely is

$$
 \begin{array}{c|c}
 \text{conditions}&\text{frequency}\\ \hline
    L-bN\le D<L & 1/2\\
    D=L,\ f\ge S & 1/2\\
    D=L,\ f<S &0\\
    D>L &0 .
 \end{array}                                                   \tag{298}
$$

Indeed the public weight of concern
in (290) is $z=t_i W_{i+1}=t_i W_i+b$.
When $z$ is very positive the maximum
$Nz-N^2/2$ always funds peace. For
very negative $z$ the maximum is
$dz-d^2/2$. A positive $d$ makes
this expression eventually prohibitive,
zero $d$ makes peace turn on $f<S$,
and negative $d$ funds peace again
at high enough opposing intensity.
The preceding visit estimates prove
(298). In particular at any fixed
finite fee the transition to density-one
peace occurs at the **stock value**
of the customer's attack advantage,
including equality only under the
stated expense and selection rule.
If the disputed advantage is lost
exactly on peace, enough deposit to
cover it can make an order even
slightly against the customer's
interest believable. At a large
opposing intensity its payment will
instead be a private compensation
**to** that visitor.

For $D>L$, put $m=\min(e,-d)>0$.
The condition for peace at **all**
encounters is exactly

$$
                    f<S+ e m-m^2/2.                            \tag{299}
$$

Otherwise there are almost surely
infinitely many battles despite zero
frequency. To see this, the set of
reachable $z$ is
$(r+b\mathbb Z)\cup(-r+b\mathbb Z)$.
Each value occurs infinitely often.
The minimum of $\phi(z)$ on this
set occurs at $-e$. On either side
of zero $\phi$ is nondecreasing
with distance from zero, and at the
two closest arguments $-e,e$ the
values are respectively
$em-m^2/2$ and $e^2/2$. This proves
(299) and tests the tie case. At
$D=L,f<S$ all encounters are peaceful
because $\phi\ge0$. If the tie rule
favored settlement, equality in
(299) would suffice, and at $D=L$
the knife-edge $f=S$ would also give
full settlement. Strict support at
ties must then be checked in the new
selection. The recurrent example at
strict inequality above the threshold
needs neither tie convention.

For example take $N=2,b=1,r=1/2$,
$S=11,L=12/5$ as before and
$f=11+1/10$. At $D=2$ there is
battle half the time. At $D=L+1/10$
the minimum public surplus in (299)
is $9/200<1/10$. There are infinitely
many battles with zero time fraction.
At $D=L+1/2$ the minimum is
$1/8>1/10$, with peace forever.
In every one of these markets all
current operative criteria consent
strictly to a genuine amendment at
every encounter.

An observable choice is to carry a
larger loading fixture allowing each
fresh visitor to risk more of its own
product. Hold $f$ and all stocks
including the actual available goods
fixed at budgets supporting the
larger choice. For $L-bN\le D_1<D_2
\le L+bN$ the initial worth of this
change before fixture expense is
exactly $F_{D_2}(r)-F_{D_1}(r)$
using (291). All terms in the difference
are nonnegative since the order
constraint is relaxed. The difference
is **strict** whenever $D_2>L$
and $D_1<L+bN$. Indeed choose any
reachable very negative $z$ for
which the second choice settles,
and either the first battles or
the new lower bound strictly improves
the clipped order. Such a point
occurs with positive probability
at some finite time, giving positive
initial value. Above $L+bN$ the
feasible interval no longer expands.
If both capacities are below $L$,
strict improvement requires an
actual gain at a reachable $z$,
which is also sufficient by the
same argument. A controller can
fund a larger fixture at departure
at a price below the value increment
if implementation is credible and
resources cover that price. Recurrent
changes in the operative weight
**alone** do not determine whether
this intervention is worth its
expense. An initial incentive may
depend on distant events with very
small discounted contribution.
