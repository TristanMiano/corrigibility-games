# The cheapest erasure consistent with lasting willingness

Use [779](779-when-the-student-can-erase-a-refused-offer.md).
Let

$$
           \psi(t)=B'(q(t)),\quad
           E(t)=\psi(t)-t\quad(0\le t\le t_0).                  \tag{454}
$$

For a positive interior agreement rate $z=q(t)$,
$0<t<t_0$, there is a sharp test. An installed
goal can sustain **this same rate in all later
seasons** exactly when

$$
                              e\ge E(t).                       \tag{455}
$$

For a given operating state at that threshold,
the exact test is $n=\psi(t)$. For sufficiency
the pair $(k,n)=(t,\psi(t))$ works in **every**
stationary equilibrium under the disclosure
convention of 779. In particular it can keep
the same two fields after a sale, and the new
client interest remains a genuine change.
The full rate $\bar z$ is always possible,
even when the test fails on the whole interior.
Perpetual service at zero agreement rate is
also possible. The active cases need no
assumption that inactive concerns will start
accepting jobs.

## Why a marginal change tests all future responses

Fix any equilibrium. For each starting state
$i$ let $G_i,Z_i$ be its expected normalized
discounted sums of $B(z)$ and $z$. They are
bounded. Consider the function

$$
                 S(n)=\sup_i\{G_i-nZ_i\}.                       \tag{456}
$$

It is convex, nonincreasing and $\bar z$-Lipschitz.
At every state with effective threshold $t$
and future concern $n$ the realized excess
**in its own evaluation** above $\rho+n$ is

$$
                    r_0 F_n(q(t))+\beta S(n).                  \tag{457}
$$

The final opportunity to select any state
on a miss is important. On a sale the same
supremum is required by bargaining as in 766.
Thus a chosen continuation, even if mixed,
is supported at $n$ in (456). Immediate
benefits use the operating choice before
the job is known. The state itself can be
selected as a continuation, so (457) implies
$S(n)\ge F_n(q(t))$.

When $q(t)$ maximizes $F_n$ this last
inequality must be equality. No sequence
can beat the best possible season on
average. Strict concavity forces the same
rate on every later season. Even the actual
choice of the current fields and their
future concern has to be individually
optimal at every review. In particular
the $n$ in (455) suffices whenever available.
At the endpoints choose $k=n=0$ or $k=n=1$.

The converse is more delicate. A holder
that would like a different $t$ might expect
the holder **at** that different $t$ to
make unwanted changes later. The following
inequality covers even that loss.

Suppose $t$ is active, $t>0$ and
$n<\psi(t)$. Choose a slightly **lower**
threshold $t'=t-h$ and a nearby concern
$n'=\min(n,t'+e)$ for $h>0$. These are
available by (453). Write $(G',Z')$ for
the continuing pair actually selected at
the end of that trial state, averaged over
any job outcomes. It achieves $S(n')$ in
that evaluation. Then

$$
        S(n)-[G'-nZ']=o(h) \quad(h\downarrow0).                \tag{458}
$$

If $n'=n$ there is no loss. Otherwise
$n'=n-h$. Every selected slope $-Z'$ of
a supporting line at $n-h$ tends to
the left derivative of $S$ at $n$.
Indeed it is between the secants on
$[n-2h,n-h]$ and $[n-h,n]$. For a convex
Lipschitz function the latter secants
have a finite limit by monotonicity
as $h$ decreases. The former are twice
the secant on $[n-2h,n]$ less the latter,
so have the same limit. Subtract the
supporting line from $S$ at $n$ to get
(458). No continuity of the forecast
response at $n$ is required.

At the same time the gain on the first
trial season is

$$
     F_n(q(t-h))-F_n(q(t))
          =h\big[-q'(t)\big]\big(\psi(t)-n\big)+o(h),                          \tag{459}
$$

with a strictly positive coefficient.
Evaluate that trial **using $n$**. It
gives at most $S(n)$ and by (458)–(459)
gives strictly more than
$r_0 F_n(q(t))+\beta S(n)$ for small
enough $h$. Hence $S(n)>F_n(q(t))$.
This is impossible if a continuation
keeping the given rate forever is
optimal for the current state. When
$n>\psi(t)$ simply raise $t$ slightly,
keeping $n$ feasible, for a strict
gain on the first season and no loss
in the continuation support. The same
argument at $t=0$ uses the one-sided
derivative when $n>\psi(0)$. These
results prove (455), including necessity
of the precise future valuation.

The local argument uses a continuum of
available changes, a differentiable
response with $q'<0$ at the active point,
and positive weight on the first operating
season. The first-order gain need not be
large on a coarse physical menu. The
proof grants no direct control over how
a nearby criterion will behave at later
appointments.
