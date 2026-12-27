# When new owners inherit what was chosen

The earlier population test copied the archived
starting goal. Here a new operator can copy
the **active** decision standard instead.
Such a record may be more readily available
than the initial instruction, or may be
carried along with a retired controller.
The original active client has no further
task. Transmission concerns the charges and
the willingness to consider a new client,
not guaranteed inheritance of old revenue.

Use [650](650-selection-with-the-same-editing-equipment.md)
through [653](653-what-a-mixture-of-behaviors-can-mean.md)
with the same full range of new goals.
On each transmission use the retiring pair
with common probability $0<\tau\le1$ and the
birth pair otherwise. These copies require
the same authority to register a new holder.
Suppose both are feasible on the supplied
records. The parents have no utility interest
in transmission and cannot choose $\tau$.
No new hardware type is introduced. Initially
assume a positive lower density over the
birth rectangle in 650, or the weaker
neighborhood condition proved sufficient
below.

**Transmission result.** With these assumptions
the limiting mean supplies and joint change
and ordinary rates remain exactly those in
652–653. With positive transmission, a new
owner is asymptotically unlikely to have a
first change that alters the inherited
**pair of charges**. It can still change its
goal repeatedly for different clients.
In the mixed regime of 653 the two modes
of operation must now be carried by different
lines of holders up to a vanishing share.
A one-type path such as (132) can no longer
sustain that mixture.

The difference from simple selection is that
the population mean need not improve after
each assignment. The source of a highly
productive record need no longer be copied by
that record. The following proof gives a
global limit despite this issue.

## Correctly counting the transition

Use $v=(w,l)$ for a birth type and define
$T(v)=C_l$. In the selected renewal the first
genuine change makes this the new pair. Every
later change carries that same pair. Types
in the image of $T$ are called target types.
They can only contribute more target types.
Let $A_v$ be the probability of at least one
change in the career. For a paid opening
$A_v=1$. In (118) it is $j/[1-\beta(1-j)]$.
The two seasonal quantities in (120) are
averages of actual retirement supplies. Write
$X_v^+$ and $Y_v^+$ for expectations of those
supplies times the indicator that a change
has occurred **by retirement**. For example,
at a target with positive sales, retirement
on its first successful job contributes a
full job record. Factoring the count into
independent mean product and mean adoption
would be unwarranted.

Let $g_n$ be (121) evaluated with the current
population, and put

$$
        h_n(v)=\chi X_v^+/\bar X_n+
                        (1-\chi)Y_v^+/\bar Y_n.
$$

The new distribution, tested with any bounded
function $f$, is given by

$$
 \int f\,d\nu_{n+1}=\int
    \big\{g_n(v) f(v)+\tau h_n(v)
                    [ f(T(v))-f(v) ]\big\}\,d\nu_n(v).         \tag{133}
$$

It conserves total population weight. There
are constants $0<c_0<C_0$ uniform in all
states and generations with

$$
    c_0 A_v\le h_n(v)\le C_0 A_v,\qquad
                c_0\le g_n(v)\le C_0 .                          \tag{134}
$$

For example use the smallest and largest
ratios of the bounds on the two **realized**
supplies in 650. They lie in $[b-c,b+1]$
and $[1-2\omega,1]$. This step is why
we can proceed without assuming independence
of adoption and the records.

## Target types can enter

Use the same $\phi$, optimal supply $Z^*$,
supporting price $x^*$ and gaps $\Delta_n$
as before, computed on the whole feasible
supply hull. All deviations remain in that
hull and satisfy (119). The comparator points
in (126) can be chosen entirely among target
supplies by 652–653. Each has relative growth
$g_n$ as in 651 **plus** possible additional
sources. Hence the growth lower bound used
in (127) remains valid for neighborhoods
restricted to the target types.

In particular suppose that after some finite
generation each needed target neighborhood
of supply radius $\epsilon$ has mass at least
$c_1\epsilon^a$ in target types for some finite
$a$ and positive $c_1$. This means a bound
at **one** fixed generation for all sufficiently
small radii. Then (127) with $\epsilon=1/T$
implies

$$
                     \sum_{n<T}\Delta_n=O(\log T).              \tag{135}
$$

No monotonicity was needed for this argument.

Here is why the lower density condition on birth
types suffices even though the target types
may start on a set of zero measure. Take
$0\le w\le.10$. Either the holder changes
at the opening or $F_l$ in 632 gives an
effective threshold uniformly below
$\min(d,t_0)$. Indeed at that upper argument
$F_l$ is at least $\min(d,t_0)>.10$,
and $a$ is continuous independently of $l$.
Equivalently use the smallest possible
$b_l=a(d)$ for a common upper bound on
the threshold. In the latter case even the
first season has joint change probability
bounded away from zero. Thus $A_v$ has a
positive uniform lower bound on this strip.
By (133)–(134) a fixed fraction of this
mass supplies the target $C_l$ after one
generation. The resulting **target** measure
dominates a positive multiple of length in
the $l$ coordinate. For $d=.42$ each
required endpoint has a whole interval of
such charges. For $d=1$ the map to supplies
is Lipschitz. In the only varying part the
slope of $\psi$ in (65) is at least .86,
the rates and products have bounded derivatives
in $t$, and at the endpoints the supply values
join continuously. This gives the polynomial
mass bound. Only the neighborhood condition
is used from here on.

## From the cumulative result to actual convergence

Write $B$ for the birth pairs outside the
target set, so $T(v)\ne v$. There is no
transition into $B$ except retention of the
same birth pair. Inside $B$ the density
relative to the initial population after
$T$ generations is therefore exactly

$$
              \prod_{n<T}(g_n(v)-\tau h_n(v)).
$$

The integer horizon $T$ here is distinct from
the map $T(v)$. By strict curvature of the log
objective on the positive bounded rectangle,
there is $c_2>0$ such that
$\Delta_n\ge c_2\|Z_n-Z^*\|^2$. Use Taylor's
inequality, with the linear term nonpositive
by (124). From (135) and Cauchy–Schwarz,

$$
          \sum_{n<T}\|Z_n-Z^*\|=O(\sqrt{T\log T}).
$$

The growth factors are uniformly Lipschitz
in the means and $g^*(v)\le1$. Applying
$u\le\exp(u-1)$ to the product and using
(134) bounds the entire density by

$$
           \exp\{C_2\sqrt{T\log T}-\tau c_0 T A_v\}              \tag{136}
$$

for some common $C_2$. In particular all
non-target types with $A_v$ larger than
$C_3\sqrt{\log T/T}$ for
$C_3>(C_2+1)/(\tau c_0)$ have total
mass at most $\exp(-\sqrt{T\log T})$.
The others can only send a vanishing fraction
to a different inherited standard.
Consequently

$$
       \int_B A_v\,d\nu_n=O(\sqrt{\log n/n}),\qquad
       \tau\int_B h_n\,d\nu_n=O(\sqrt{\log n/n}).                \tag{137}
$$

The ordinary birth-selection step in (133)
before the reassignment cannot lower
$\phi$ by (125). Reassigning this small
fraction changes bounded means by at most
a constant times that fraction. Since
$\phi$ is Lipschitz on the rectangle,

$$
                \Delta_{n+1}\le
                  \Delta_n+C_4\sqrt{\log n/n}                   \tag{138}
$$

for large $n$. If a fixed positive gap
recurred at arbitrarily large $T$, the last
$\lfloor T^{1/3}\rfloor$ steps before such
a gap would all have at least half that
gap. Their total possible increase in
(138) tends to zero. Their total gap
would contradict (135). Thus
$\Delta_n\to0$, which proves pointwise
convergence of the means. The bounds on
active behavior and (128) still apply since
they are consequences of **mean** performance
and the supporting inequality.

## What is now inherited?

By (137) the probability of ever changing in
a career that starts off the target set,
multiplied by the mass of all such careers,
tends to zero. Those on the target set never
change the numerical pair. This proves the
assertion about inherited standards. The
actual changes of client can be frequent.

At $d=.42$, every non-target type that
makes an opening change or waits with a
live negotiated threshold has $A_v\ge q_o>0$.
For a positive negotiated choice the rate
is at least $q_o$, including the specified
implementation at a live tie. The remaining
non-target types use ordinary directions
throughout. The mass in the first group
vanishes by (137). The surviving target
types either change repeatedly at .60
or keep and use assignments at $q_o$.
Consequently in the mixed region of 653
the initial fraction in the repeated regime
converges to $Q/.60$, and the probability
a new owner ever agrees to a change converges
to $(Q/.60)(15/16)$. This is the second
reading in 653, selected by transmission
of acquired standards. The all-transient
explanation of the same rate has disappeared.

The conclusions require positive availability
of the recurrent alternatives. Starting
with only the one-time changer in (132)
and **no source of changing target types**
cannot generate those types by inheritance.
For example at $\tau=1$ only that transient
birth type and the ordinary target can be
present. Its probability of retiring without
a change is $1/16$. Conditional on this
event no job has occurred and its supplies
are $b$ and 1, respectively. The mean
production supply of this population is
at least $b$ and its mean controller supply
is at least $1-.40(.09375)>.96$ at
$\omega=.40$. Its self-copy factor is
therefore at most $1/(16\cdot.96)<1$.
Its mass vanishes and all remaining owners
use ordinary assignment. This is a different
initial support, not a reversal of the
full-support convergence proof.
