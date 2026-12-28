# How little of a distant prospect can start the market?

In [963](963-when-future-uncertainty-is-worth-preserving.md) a single early test
at low probability of a terminal connection
had to sacrifice many histories to make the
remaining ones attractive. Can a controller
instead support a long initial sequence of
strictly profitable amendments on **all**
histories with an extremely unlikely later
buyer? In this market it can. We also
derive a rate at which the prospect
becomes too small for any successive
public diagnostic system to do so.

## A bound on all such signals

Use the six settings and the sequential
public information class of 965, still
with a single terminal connection success
or failure. First take $\delta=19/20$.
Let $L,H$ be service multipliers of the
continuation **after** a current ordinary
site, conditional on the current history
of diagnostic messages. From the site
including the current negotiation write
$L^+,H^+$. At every history $L\ge H$.
An actual change is possible only if
$L\ge3H$ by (492). Put
$$
            D=L-H,\qquad
            \Gamma=13\delta/12=247/240>1 .
$$
Then at a site with both favorable
edges admitted and sold, using (513),
$$
    L^+-H^+=\delta(5D/6+H/2)\le\Gamma D.                        \tag{527}
$$
Use $H\le D/2$. A passive site just
multiplies $D$ by $\delta$. Averaging
over public messages preserves the
inequality. At the terminal appointment
the expected difference before signals
is $3T\delta\pi/4$ by (512).

Consequently if $j$ ordinary sites
remain after the present one, the
probability of an active present market
is bounded by
$$
             \min\{1,\tfrac38 T\delta\pi\,\Gamma^j\},           \tag{528}
$$
since $H\ge1$ and activity needs $D\ge2$.
The same opening expectation bound
applies to the size of the premium:
the ordinary continuation term before
discount is $q(L-3H)/6$ on an active
site, at most $D/18$. Summing (516),
the expected initial value improvement
over no dock obeys
$$
       W\le\delta^N\pi D_0+
       \frac{3T\delta\pi}{4}\frac{\delta\Gamma^{N-1}}
                                      {18(1-\delta/\Gamma)} .  \tag{529}
$$
The expectation here uses arbitrary
successive public evidence and access
choices of 965. There is no assumption
that those receiving the evidence want
to comply with a request to change.
In particular if $\pi_N\Gamma^N\to0$
then even the best such arrangement
gives vanishing initial gain and the
probability of actual revision at any
fixed early appointment tends to zero.

## An implementable succession of partial tests

Choose $r>3$ close enough to three that
$$
       \gamma=\delta\left(\tfrac56+\frac1{2(r-1)}\right)>1,
           \qquad  r<4 .
$$
We will sustain a continuation ratio
$L/H=r$ at each of a series of review
dates, until a message of definite
failure. This gives strict amendments
with probability $1/3$ at each site
on which failure has **not** yet been
certified, even if in fact the final
dock will fail. There is no fabrication
of a favorable test.

Start with the terminal probability
$\rho_0=4(r-1)/[\delta(4r-1)]$.
It is below one for $r$ sufficiently
near three. Equation (512) gives
$H_0=3T/(4r-1)$ and $L_0=rH_0$.
Suppose an experiment starting at
probability $\rho_i$ has already been
constructed with expected multipliers
$rH_i,H_i$. Insert a single ordinary
appointment **before** this continuation,
with no additional information at it.
It is active by the strict ratio and
yields multipliers
$$
         L^+=1+\delta(5/6)rH_i,\qquad H^+=1+\delta H_i/3 .
$$
Now precede the appointment by a public
test. With probability $a_i$ it reports
that the experiment remains possible
and the posterior is $\rho_i$.
Otherwise it certifies ultimate failure.
In that case all the remaining sites
give $T,T$. To restore the same ratio
$r$ on the two means before this test,
set
$$
  a_i=\frac{T}{T-1+(\gamma-\delta/3)H_i},\qquad
  H_{i+1}=a_i\gamma H_i,\qquad
  \rho_{i+1}=a_i\rho_i .                                       \tag{530}
$$
Indeed $L^+-H^+=\gamma(r-1)H_i$, and
$H_{i+1}=a_i H^++(1-a_i)T$. These
identities imply (530) and the required
ratio. In forward time the index of
the remaining experiment decreases
after each favorable message. The
equipment never changes the date or
the direction of a buyer's demand.

For validity the positive fixed point
of the increasing map for $H_i$ in
(530) is
$$
         H_* = T\,\frac{\gamma-\delta}{\gamma-\delta/3}
                             =T\,\frac{4-r}{3r}.
$$
We have $H_0>H_*$ for $r$ near three.
Above this fixed point the map decreases
the argument strictly while remaining
above it. Hence $H_i\downarrow H_*$,
$0<a_i\le1/\gamma<1$, and
$$
            \rho_m=\rho_0\,\frac{H_m}{H_0}\,\gamma^{-m}.        \tag{531}
$$
A test at $\rho_{i+1}$ reports a remaining
prospect on every actual success and on
the fraction $a_i(1-\rho_i)/(1-\rho_{i+1})$
of failures. This lies in $[0,1]$ and
gives exactly the posterior in (530).
It is a known experiment at a known prior.
A sequence of checks for increasingly
difficult failure conditions could have
this structure. The calibrated probabilities
and exclusive access to this process are
implementation assumptions.

## A tight order and the limiting payoff

Let the founder choose the evidence system
before launch. For all large $N$ the
supremum of gross gains $W$ in this
class, at any prior $\pi\in[0,1]$, satisfies
$$
          \sup W=\Theta\big(\min(1,\pi\Gamma^N)\big) .           \tag{532}
$$
The constants are independent of $\pi,N$.
Moreover whenever $\pi_N\Gamma^N\to\infty$
the supremum tends to $G=266/615$ from
962. An arbitrarily long initial stretch
of strict opportunities, with conditional
amendment probability $1/3$ at each one,
can then be sustained on every history.
For $\pi_N\to0$ a single reading of
the sort in 963 would yield a vanishing
gain instead.

For proof use $r_N=3+N^{-2}$, eventually
well inside the required parameter range.
Then $\gamma_N/\Gamma=1-O(N^{-2})$
and $\rho_m$ in (531) is bounded above
and below by constant multiples of
$\Gamma^{-m}$ uniformly over $0\le m\le N$.
For sufficiently large $N$, $r_N H_*>24/5$,
so a silent block of $j=N-m$ ordinary
sites placed **before** this experiment
is strictly active by the invariant
calculation of 961. In particular in
a block of length two the closer site
can have tiny margin, but the farther
one has a strictly positive uniform
lower margin. Indeed at the farther
decision the new $L-3H$ is at least
$-2+\delta(24/5)/2>0$. The initial
premium from those sites alone is
bounded below by a positive constant
from (516). The later opportunities
all make nonnegative contributions
in their conditional accounts.

For the order claim choose $m=N-2$.
If $\pi\le\rho_m$, send an initial
test with prospect probability
$\pi/\rho_m$ and posterior $\rho_m$
on that message, certain failure otherwise,
as in 963. If $\pi>\rho_m$, use posterior
one on a fraction
$(\pi-\rho_m)/(1-\rho_m)$ and $\rho_m$
otherwise. Both are feasible tests with
no false certification. Certain success
also supports the required positive
initial gain by (522). These choices
give the lower bound in (532). For
the upper use (529) and the uniform
order-one bound from (526) and the
success case of 965.

When $\pi_N\Gamma^N\to\infty$ choose
the least $m$ with $\rho_m\le\pi_N$.
It exists for all sufficiently large
$N$ and $N-m\to\infty$ by the uniform
bounds. Both branches of the preceding
test then support that entire silent
block. Its initial value gain tends to
$G$ by uniform contraction of the
two multipliers and geometric summation,
as in 962. Gains from farther dates
are uniformly bounded before discount
and vanish at the opening. On the
other side the path bound in 965 also
tends to $G$ uniformly over priors.
This proves the limit. In particular
one can obtain nearly all of the
gross benefit with a prior chance of
ultimate cooperation decreasing
exponentially with calendar length.
The cooperation actually obtained at
the vastly more numerous earlier sites
consists of ordinary paid orders **and**
repeated changes of genuine priorities.

## Relation to information design

The conditional randomization in (530) uses
the posterior implementation principle in
[Kamenica and Gentzkow, §I.B, Proposition 1](https://web.stanford.edu/~gentzkow/research/BayesianPersuasion.pdf#page=6)
(L122, L186). At prior $\rho_{i+1}$ the two
posteriors have probabilities $a_i,1-a_i$,
so the successful state must send the first
message with probability $a_i\rho_i/\rho_{i+1}=1$.
The stated probability on failure follows from
the same identity. What requires the dynamic
calculation is preserving earlier parties'
actual incentives to add an interest on this
evidence. A posterior distribution by itself
does not determine both service multipliers.
The schedule bounds (524)–(529) and the
factor in (531) use those two state variables
and the paid reference service on rejection.
The same comparison explains why signal
feasibility does not imply the later authority
would voluntarily withhold the next reading.
