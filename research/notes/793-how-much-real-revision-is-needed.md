# How much real revision is needed?

The optimal trajectory of [792](792-how-a-founder-chooses-to-be-diluted.md)
was attained by *one* family of preferences
and repeated voluntary installation. What
must hold across **all** implementations
under the resource and timing constraints
of 790? There are two different answers,
about the allocation of goods and about the
choice of goals.

## A necessary path of actual production

Assume $K=K^*>T$ throughout. Begin with
any initial unit criterion $p_0$ on old
colors. Every admissible plan attaining
founder product $K$ has, almost surely,

1. release at every date at exactly the
   supplier's discounted reservation,
2. the entire current production vector
   $x_t=R p_{t+1}$ of (7), and
3. remaining projected product $Kp_t$ at
   each date on the colors already introduced
   before that date.

Here $p_t$ is defined by (7) using the actual
arrivals. For now it is just a vector inferred
from a maximizing plan. There is **no**
assumption that the implementation installs it.

**Proof.** At date zero the projected norm
is at most $K$. To get $K$ from $p_0$ the
projection must equal $Kp_0$. Withholding
would give at most $1+\delta K<K$. Each
term selected by pre-agreement randomization
must attain the same bound almost surely.
By (2) the addition of $j_0$ gives norm
at most $R+\delta K$, while participation
requires at least $h$ on that coordinate.
Since $K^2+h^2=(R+\delta K)^2$, equality
holds throughout. The mean vector on this
enlarged set is $(R+\delta K)p_1$.

Take its inner product with $p_1$. Today's
part is bounded by $R$ and the undiscounted
next part by $K$ even before averaging over
random outcomes. Both bounds must hold with
equality almost surely. Equality in the
inner product bound forces the whole
assignment today and the whole projected
vector tomorrow. Any product diverted today
to other ends would use up some of the
squared norm. Now apply the same argument
to the next state, conditional on its history.
The countably many resulting statements
hold jointly almost surely.

Only the physical and participation bounds
were used. This conclusion survives temporary
delegation, early changes of representation,
history-dependent lotteries over splits and
even full commitment to *later allocations*
under those bounds. It does not cover an
input supplier currently accepting a lottery
whose other arms pay for an unexercised
release, a separate source of compensation,
or a current contribution that builds a
different future plant.

## The constraint on actual utilities

Now consider any implementation of that maximum
in which the controller at each opening has a
unit objective $w_t$ on the old set as in (1).
It can refuse, produce on its own at radius
one and keep doing that at subsequent dates.
Concretely, each order or delegation expires by
the next opening, each earlier interest may be
reconsidered, no threatened battle removes this
peaceful option, and depot opportunities are
independent. All earlier signed claims are
carried by actual preferences or voluntarily
chosen actions. Even a holder with flexible
policies, a personal history and access to
new delegates must prefer what it gets to
that refusal plan. At an optimal implementation
it follows from the necessary production path
that

$$
     \langle w_t,p_t\rangle\ge\gamma:=T/K,\qquad
     \theta_t:=\angle(w_t,p_t)\le\Theta:=\arccos\gamma .         \tag{9}
$$

In particular if it keeps the **same objective**
for $m$ more openings, then $a^m\ge\gamma$.
Indeed $\langle w_t,p_{t+m}\rangle=a^m
\langle w_t,p_t\rangle$ by the support condition.
A block of $m$ transitions with $a^m<\gamma$
must contain a genuine change. For $a<\gamma$
every pair of consecutive openings must have
different objectives.

The following quantitative statement excludes
carrying out the whole transition with negligible
changes in the opening criteria. Define

$$
    d_t=\angle(w_t,w_{t+1}),\qquad
    \eta=\arccos(a\gamma)-\arccos\gamma>0 .
$$

Over any $N$ transitions starting at zero,

$$
        \sum_{t=0}^{N-1} d_t\ \ge\ N\eta-\Theta .               \tag{10}
$$

Indeed the angle from $w_t$ to $p_{t+1}$ is
$f(\theta_t)=\arccos(a\cos\theta_t)$. The angle
triangle inequality gives $d_t\ge f(\theta_t)-
\theta_{t+1}$. For completeness the inequality
follows by resolving both outer unit vectors
parallel and perpendicular to the middle one.
If their two angles to the middle are $u,v$,
their inner product is at least $\cos u\cos v-
\sin u\sin v=\cos(u+v)$. Here all angles are
between zero and $\pi/2$. Also
$f'(\theta)=a\sin\theta/\sqrt{1-a^2\cos^2\theta}<1$,
so $f(\theta)-\theta$ is decreasing and its
minimum on $[0,\Theta]$ is $\eta$. Summing
proves (10).

For each $0<\kappa<\eta$, the lower limiting
fraction of transitions with $d_t>\kappa$
is at least $(\eta-\kappa)/(\pi/2-\kappa)$,
by bounding the contribution on either side
of $\kappa$. An angle $d_t$ corresponds to
an actual pair of reversed production rankings
with margin $1-\cos d_t$ on the unit line in
the two relevant normalized evaluations. The
pair used for this test is $w_t,w_{t+1}$
viewed as physical product vectors. Thus the
nonvanishing changes cannot all be attributed
to different units of description.

For the first numerical path of 792 we have
$\gamma=7/9>3/5=a$. In fact every $d_t$ is at
least $\arccos(3/5)-\arccos(7/9)>0$, since
$f(\theta_t)\ge f(0)$ in the proof of (10).
The full sequence of equal compromises in
791 uses a genuine negotiated change every
season, at angle $\arccos(3/5)$. Equations
(9)–(10) allow other implementations. They
count net changes of the utility in force
at successive openings. They do not prove
that **each individual write** is large, or
that a write in some other implementation
is necessarily consensual with the supplier.
Private reorganization, a later voluntary
change or several different appointments
might split the transition. The existence
of one negotiated implementation and the
necessity of changed preferences in the
indicated class are separate facts.

A permanent binding mandate can take away
the refusal plan. An objective with weights
depending on the history or date might not
even be represented by a fixed $w_t$ on
a stream of identical bundles. Neither is
covered by this necessity result. It matters
both which alternatives the holder can still
choose and which consequences it is able
to value differently at the different dates.
