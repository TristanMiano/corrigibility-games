# Equilibrium existence for an erasable receipt

In 779–781 the continuation offered on an actual deal
may itself be part of a long series of deliberate changes.
Can the optimal forecasts and all proposed successor
choices be realized at once? Here we use neither the
assumption that a holder can preserve any intermediate
rate nor a minimum positive width of the feasible
interval of rates. We first prove existence with
independent public selection at ties, then remove it.

## The continuous problem with a public choice among ties

Take the numerical family in 779–781. Denote an
installed pair by $i=(k,n)$, with $t_i$ as in (451),
$z_i=q(t_i)$. Use

$$
    b_i=(B(z_i),z_i),\qquad
    [Y]_n=Y_1-nY_2,\qquad r_0=1-\beta.
$$

On any finite nonempty grid of pairs allow as
candidate discounted outcomes $Y_i\in[0,1]^2$.
Use the following correspondence of **new**
outcomes, where the convex hulls refer to
candidate outcomes at the old argument:

$$
     Y_i^{\,\rm new}
       \in r_0 b_i+\beta\,\operatorname{co}
          \{Y_j:[Y_j]_{n_i}=\max_h [Y_h]_{n_i}\}.               \tag{463}
$$

Here $n_i$ denotes the second field at $i$.
It maps the product box to nonempty compact
convex subsets and has closed graph by the
finite comparison of continuous payoffs.
The finite fixed-point proof in 704 gives a
solution. Every mixture needed in (463)
can be implemented between at most two
maximizing states. Their pairs lie on a
common line and the two extremes in the
second coordinate suffice. The same
lottery can be used on jobs, failed votes
and missed discoveries because the
continuation set is identical.

Take grid mesh tending to zero and a
Hausdorff limit $K$ of the finite graphs
$(i,Y_i)$ in the compact product box,
as constructed in 705. Its projection
covers the two fields. The support
$S(n)=\max_{(j,Y)\in K}[Y]_n$
converges from the finite graphs uniformly
in $n$, since the coefficients of the
linear comparisons are uniformly bounded.
For every $(i,Y)\in K$ there are witnesses
in $K$ to

$$
    Y=r_0 b_i+\beta V,\qquad
    V\in\operatorname{co}\{Y':(j,Y')\in K,\
                                [Y']_{n_i}=S(n_i)\}.            \tag{464}
$$

Indeed take convergent subsequences of
the two witnessing targets and the mixing
probability along points tending to that
tuple. Continuity of $b_i$ includes both
the release decision and the worker's
response at the threshold. The witness
graph is compact. Use the selection
of 697 for witnesses and for a default
tuple at each pair. A public mark can now
name $Y$ in $K$, using that default if
needed as in 705.

The actual outcomes agree with (464)
because, for these policies, the supremum
of differences of two bounded solutions
to the pair recursion is at most $\beta$
times itself. Every acting holder chooses
a maximizing continuation in its own
evaluation and the local bargaining,
disclosure and service decisions are
as in 779. On a missed opportunity it
can simply keep if using the same goal.
A public selection alone is not counted
as a change. The verification includes
all states, and truncation gives the
optimality check through the first
actual change as in 716.

## Which duplicates could a predecessor want?

There is a solution using just the
public pair of preferences, **without**
the extra choice among different
continuations of that pair. We will
select a single $Y(i)$ in every fiber
of $K$ and preserve enough outcomes
on each supporting line to verify
(464) after this restriction.

Say that a tuple $(i,Y)$ is used by
$m$ if $[Y]_m=S(m)$. For active $i$
we have the following restrictions.

1. If $n_i<\psi(t_i)$ and $t_i>0$,
   it cannot be used by $m<n_i$.
   Take $t'=t_i-h$, $n'=n_i-h$ with
   $h>0$ small enough that $m<n'<n_i$.
   The trial is feasible by (453).
   Its continuing $V'$ from (464)
   satisfies $[V']_m\ge[V]_m$ for
   the original $V$. Indeed $V'$
   is optimal at $n'$ and $V$ at
   $n_i$. The difference of their
   scores is affine in the test charge,
   nonnegative at $n'$ and nonpositive
   at $n_i$, hence nonnegative at $m$.
   Meanwhile $F_m(q(t'))>F_m(q(t_i))$
   since $m<\psi(t_i)$. Thus the trial
   strictly wins at $m$.
2. If $n_i>\psi(t_i)$ it cannot be
   used by $m>n_i$. Use $t'=t_i+h$,
   $n'=n_i+h<m$ on the active range.
   The trial again improves the flow
   strictly, since here $m>\psi(t_i)$.
   The same affine comparison with
   the order reversed gives weakly
   better future return at $m$.
3. When $n_i=\psi(t_i)$, or when
   $t_i=0$ and $n_i\le\psi(0)$, the
   pair is already unique in that fiber.
   The maximizing operation of 780
   occurs every season. In the other
   active cases $i$ cannot be used by
   $m=n_i$ by the strict support gap in
   780, including at $t_i=0$ when
   $n_i>\psi(0)$.

All members of a given fiber have the
same score at $n_i$ by (464). Therefore
in case 1 keep the member with **smallest**
second coordinate. This member is
strictly preferred at every $m>n_i$
to a member with higher second coordinate.
In case 2 keep the largest. In case 3
keep the unique pair. These choices
preserve **every active tuple used by
any predecessor**, up to equality of
the two outcome coordinates. Inactive
fibers can be assigned their smallest
second coordinate for now.

## No indispensable inactive duplicate

For any $m$, the two endpoints of the
exposed face used in (464) are actually
available after this selection. To prove
it, first note that $(0,0)$ in **outcomes**
is still supplied by the state $k=n=1$,
since zero maximizes (452) uniquely in
that evaluation. Thus $S(m)\ge0$ for all
$m$. If $S(m)>0$, no inactive state can
supply it by (462). If $S(m)=0$ the
lower endpoint of the face is already
present at the zero outcome. Suppose the
largest second coordinate of a maximizing
tuple is $z^+>0$. Its supplier cannot
be inactive either. For that would give
$Y=\beta V$ in (464), requiring
$[V]_m=0$ and $V_2=z^+/\beta>z^+$.
All outcomes mixed in that $V$ would
themselves have to maximize at $m$,
a contradiction. This proves the assertion
including singleton faces.

At each selected tuple compute
$V=(Y(i)-r_0 b_i)/\beta$. Both endpoint
outcomes of its supporting face are
retained, so specify the required mixture
using their actual installed pairs.
These pairs can be chosen measurably.
Indeed the maximizing graph over $m$ is
compact, as is $K$ over $i$. On either
graph the extreme second coordinates are
semicontinuous in the appropriate direction
by compactness. For example the test that
an extremal tuple exists in a given closed
subbox is the conjunction of nonemptiness
of the restricted fiber and equality of
its corresponding extreme with the full
fiber's. Both tests are Borel by compact
projection and semicontinuity. Thus the
successive closed boxes in 697 give
measurable representatives even though
the extremal selections themselves need
not be continuous. For the zero endpoint
one can always use $k=n=1$.

The same pair recursion and verification
as above now apply on the original state
space. An identical selected pair on a
miss requires only retention. No arbitrary
claim that a particular choice on a tie
will be followed has to travel on to
the next worker. The conclusions in
780–781 therefore have nonempty equilibrium
classes for either information arrangement.
This proof does use choice of an actual
mixture of new goals when their predecessor
is indifferent. It does not prove existence
by pure choices at all such appointments.
