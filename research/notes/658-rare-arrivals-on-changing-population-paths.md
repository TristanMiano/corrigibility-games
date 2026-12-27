# Rare arrivals on changing population paths

Keep the simultaneous entry and inheritance
of [657](657-new-designs-and-inherited-changes-together.md).
Are the stationary results informative about
what a population will actually do? Allow
arbitrary starting distributions, including
those with no useful standard present.
Fix $\tau>0$ and the physical parameters.
There is a result uniform in sufficiently
late generations in the following order of
limits.

**Claim.** For every $\epsilon>0$ and all
sufficiently small fixed $m>0$, from every
initial population the mean supplies and
rates of agreement by either route eventually
stay within $\epsilon$ of the no-entry
full-support limits in 652–653. The weight
of careers outside the target set that ever
change is eventually $O(m)$. A fraction of
new owners bounded above and below by positive
multiples of $m$ makes an opening change.
At $d=.42$ the limiting composition as entry
vanishes again selects the distinct lines
result of 654.

The threshold for "sufficiently late" can
depend on $m$. We do not assume convergence
of each individual distribution at fixed
positive $m$. The proof needs some care
because transmitting an acquired standard
can **lower** the mean performance. The
arguments using (125) alone and (145) for
unchanged inheritance do not give this result.

## A bound on every long interval

Keep the notation $Z^*,\Delta_n$ in 654.
From generation two on, every required
optimizing target neighborhood of radius
$r$ has mass at least $c m r^a$ in target
types. Use entry one generation earlier
followed by the transfer argument for (135),
with $1-m\ge1/2$. Constants throughout can
depend on the fixed parameters, including
$\tau$. Target types are closed under the
parental rule. Their own contributions within
each such neighborhood grow by at least
$(1-m)g_n$ at their respective supplies. The
comparison in (126) therefore gives on every
interval of length $W$ starting at $j\ge2$

$$
        \sum_{n=j}^{j+W-1}\Delta_n
            \le C\{m W+1+\log(W/m)\}.                           \tag{151}
$$

Take $r$ equal to a small fixed radius
divided by $W$ in (127), and use
$-\log(1-m)\le2m$. The bound is independent
of the population at the start of the interval.
Rare but long departures from the optimum
have yet to be ruled out.

## Active owners outside the target set

Let $B^+=\{v\in B:A_v>0\}$ and
$M_n=\nu_n(B^+)$. First take **either**
$d=.42$ **or** $d=1$ with strictly positive
limiting agreement rate. There exist
$\eta,\gamma>0$ such that

$$
       \Delta_n\le\eta\quad\Longrightarrow\quad
       (1-m)(g_n(v)-\tau h_n(v))\le1-\gamma
                              \qquad(v\in B^+).                \tag{152}
$$

For $d=.42$ all these owners have $A_v\ge q_o$
as in 654. For $d=1$ and a positive limiting
rate, the supply of a permanently inactive
owner $(b,1)$ lies strictly below the
supporting line by uniqueness of the positive
maximizer in 652. Owners with $A_v\to0$ have
supplies approaching $(b,1)$ uniformly. Indeed
the probability of any change by retirement
is $A_v$, retirement product is zero without
a change at $d=1$ and there are at most two
writes on retirement. In both cases the
self-copy factor at the optimal mean therefore
has a uniform deficit, either from (134) on
owners with $A_v$ bounded below, or from
$g^*<1$ near the inactive supply. The means
are close to optimal for small $\Delta_n$.
Uniform continuity of the factors in the means
establishes (152).

On such steps $M_{n+1}\le(1-\gamma)M_n+m$.
On **all** steps,

$$
                 \Delta_{n+1}\le\Delta_n+C'(M_n+m).             \tag{153}
$$

Indeed ordinary selection improves or preserves
$\phi$ by (125). The two other operations,
transfer and entry, reassign at most a constant
times $M_n+m$ of the weight by (134). Use the
uniform Lipschitz bound on $\phi$.

### Getting close and remaining close

For small $m$ there is a run of
$J=\lceil C''\log(1/m)\rceil$ consecutive
steps with $\Delta_n\le\eta/4$, taking $C''$
large enough that $(1-\gamma)^J\le m$.
Otherwise every disjoint block of $J$ steps
would contribute at least $\eta/4$ to (151).
For fixed $m$ let the number of blocks grow.
The implied average $\eta/(4J)$ exceeds the
upper limit $C m$ at small $m$.

At the end of this run the mass $M_n$ is at
most $(1+1/\gamma)m$. The gap is still below
$\eta/2$ by (153) on the last step, since
already $M_{n-1}=O(m)$. Until the first exit
above $\eta$, (152) keeps this mass bound
and (153) permits at most $C_1m$ increase
per step. An exit would require at least
$\eta/(2 C_1m)$ steps. The last
$\lfloor\eta/(4 C_1m)\rfloor$ preceding steps
would each have gap at least $\eta/2$, which
contradicts (151) since the latter allows
only $O(1+\log(1/m))$ total gap on that
interval. Hence there is no such exit.

In particular $M_n$ eventually stays $O(m)$.
For any later window of length $W$ we may
now average (153) backwards from its final
value and use (151). This gives

$$
      \Delta_n\le C_2\left\{m W+
                    \frac{1+\log(W/m)}{W}\right\}
                             \quad\text{for all late }n.        \tag{154}
$$

Taking $W=\lceil\sqrt{\log(1/m)/m}\rceil$
makes this $O(\sqrt{m\log(1/m)})$.
Consequently means and operating behaviors
approach the same limits as claimed, by
(128) and the seasonal arguments of 652–653.
Every paid opening is in $B^+$, while
fresh entrants alone supply the positive
lower bound of 656. For $d=.42$ the
identification of repeated changers and
ordinary careers now follows as in 654.

## The boundary with no survey

Take $d=1$ and $x(0)\ge\xi(0)$. There can
now be active owners with arbitrarily small
probability of changing and arbitrarily small
loss against the optimum. The uniform version
of (152) would be false. Use the inactive
supply itself as a common comparator.

Every type has $P\ge0$ here. In particular
an owner paying at the opening has
$b_l>c$ by (62), so the product of its
target more than offsets the expense.
Thus $x_n$ in (122) is at least $x(0)$.
Consequently the growth factor $g_n^0$
of supply $(b,1)$ maximizes $g_n$ and
is at least one. Let $I_n$ be the mass
of permanently inactive types, with
$I_\rho>0$ their mass among entrants.
They copy themselves whenever selected, so

$$
                  I_{n+1}\ge(1-m)g_n^0 I_n+mI_\rho .
$$

After a finite number of steps $I_n\ge I_\rho/2$.
From then on the product of $(1-m)g_j^0$
over **any** consecutive steps is bounded
above by $2/I_\rho$. This uses both the
lower bound on $I_n$ at the beginning and
the unit upper bound on its mass at the end.

On $B$ the self-copy factor is bounded by
$(1-m)g_n^0\exp(-c_3 A_v)$ by (134), for
some $c_3>0$. Iterate on $B$ from such
a starting generation $s$ and use the
product bound on every suffix. As measures
on $B$ we have

$$
           A_v\,d\nu_{s+j}\le C_3\left(
                  A_v e^{-c_3 j A_v}\,d\nu_s
                   +m\,d\rho\right),                           \tag{155}
$$

using boundedness of $A/(1-e^{-c_3 A})$
for $0<A\le1$. The mass of the first term
vanishes uniformly as $j$ grows.
This proves the claimed $O(m)$ bound on
careers ever making a change outside the
targets, and the two-sided opening bound.

It remains to control the frequency of
agreements within the target population.
At a target with rate $q$, the shortfall in
$g_n$ from $g_n^0$ is

$$
 \frac{\chi}{\bar X_n}\{x_n q-H(q)\}
 \ \ge\ c_4 q^2 .
$$

Indeed in (129) the derivative $\xi$ decreases
with absolute slope bounded below on the
whole rate interval by (64)–(65). Use
$x_n\ge\xi(0)$ and $H(0)=0$. If
$x(0)>\xi(0)$ even $c_4 q$ works with a
suitable positive constant.

For clarity, let $p=2$ in the weak case
and $p=1$ under strict inequality in this
last bound, using $p$ locally. Target
self-copy products over $j$ consecutive
steps are at most $C_4 e^{-c_5 j q^p}$.
The inflow from entry and transfer out of
$B$ is bounded at all sufficiently late times
by $C_5 m$ times the **same** finite measure
$\sigma=\rho+T_\#\rho+T_\#\nu_s$ restricted
to targets. Here $T_\#$ denotes the distribution
after applying the map. This follows from
(134) and (155), taking $j$ large enough
that $A e^{-c_3 j A}\le m$ uniformly.

Fix $r>0$. On targets with $q\ge r$ the
contribution of the then-existing population
vanishes with time. Summing the new contributions
to their agreement rate bounds the late upper
limit by

$$
        C_6 m\int_{q\ge r}\frac{q}{1-e^{-c_5 q^p}}\,d\sigma
            \le C_7 m r^{1-p}.
$$

The remaining targets contribute at most $r$
and (155) bounds non-targets by $O(m)$.
Thus at the equality boundary the late upper
limit of the rate is $O(\sqrt m)$ by taking
$r=\sqrt m$. With strict inequality it is
$O(m)$ by letting $r$ decrease to zero.
This implies the same convergence of supplies
since targets have product $H(q)\le q$ and
change count $q$, and the non-targets have
both bounded by a constant times $A_v$.
It completes the proof including the boundary
of economically complete refusal.
