# Where competition for two supplies leads

The two-channel population in
[650](650-selection-with-the-same-editing-equipment.md)
includes a continuum of initial utilities
and many strategies that change during their
careers. Can competition actually take us to
the boundary in (119)? A comparison with a
single rare entrant would not establish that.

## Aggregate limit from any initial support

Here is a direct proof for (121). It applies
to arbitrary bounded positive supplies $X,Y$
bounded away from zero. Write $z=(X,Y)$ and
$Z_n=(\bar X_n,\bar Y_n)$ for the population
means at generation $n$. Let $S$ be the
closed support of the **initial distribution
of supply pairs**. Take its convex hull $K$.
It is compact. For example a convex combination
in two dimensions reduces to three points by
eliminating weights in an affine dependence
until at most three remain. The image of the
compact product of three copies of $S$ and
the simplex of weights is compact.

Define

$$
   \phi(Z)=\chi\log Z_1+(1-\chi)\log Z_2,\qquad
   Z^*=\arg\max_{Z\in K} \phi(Z).                                \tag{123}
$$

There is a unique maximizing pair by strict
concavity. We show $Z_n\to Z^*$ and exponential
loss of mass from any set a fixed distance
below the supporting line. The ancestral
preferences need not be discrete, and the
initial frequency at an optimizing pair can
be zero if it is in the support.

The maximizing condition is precisely

$$
      g^*(z)=\chi X/Z_1^*+(1-\chi)Y/Z_2^*\le1
                            \quad(z\in K).                       \tag{124}
$$

Indeed differentiate toward each point
and conversely use the tangent bound for
a concave function. Express $Z^*$ as a
convex combination $\sum a_j z_j$ of
points in $S$ with $a_j>0$. Since $g^*$
averages to one, equality holds on each
$z_j$. In particular at an initial resident
a rare entrant grows in the next generation
exactly when the analogous comparison to the
current mean gives a value above one.

### Improvement along the path

Put $g_n=g_{\nu_n}$ from (121).
By Jensen's inequality on each of the two
distributions with densities $X/\bar X_n$
and $Y/\bar Y_n$ relative to $\nu_n$,

$$
 \begin{aligned}
 \phi(Z_{n+1})-\phi(Z_n)
    &\ge \int g_n\log g_n\,d\nu_n\\
    &\ge0 .                                                     \tag{125}
 \end{aligned}
$$

For instance $\bar X_{n+1}/\bar X_n$ is the
average of $g_n$ under the first distribution.
The last inequality uses convexity and
$\int g_n d\nu_n=1$. This establishes
monotonicity. It does not on its own imply
the correct global limit.

### The comparison that rules out a suboptimal limit

At an optimizing support point $z_j$ the
two terms in (124) are weights summing to
one. The growth factor $g_n(z_j)$ is
the associated weighted average of
$Z_1^*/\bar X_n$ and $Z_2^*/\bar Y_n$.
Concavity of the logarithm followed by
averaging over $j$ gives

$$
      \sum_j a_j\log g_n(z_j)
                     \ge \phi(Z^*)-\phi(Z_n)=:\Delta_n.         \tag{126}
$$

The average coefficient on the first ratio
is $\sum a_j\chi X_j/Z_1^*=\chi$.
The logarithms of the growth factors are
uniformly Lipschitz in $z$ on the supply
rectangle. Use any common constant $L$,
which exists by the positive bounds. For
a neighborhood of radius $\epsilon$ about
$z_j$ the initial mass $m_j(\epsilon)$ is
positive. At generation $T$ its mass is
at least

$$
       m_j(\epsilon)
       \exp\left\{\sum_{n<T}\log g_n(z_j)-LT\epsilon\right\}.
$$

This cannot exceed one. Multiply the log
bounds by $a_j$ and use (126). We obtain

$$
   \sum_{n<T}\Delta_n\le LT\epsilon+
                         \sum_j a_j\log(1/m_j(\epsilon)).         \tag{127}
$$

Let $T$ grow with $\epsilon$ fixed and
then send $\epsilon$ to zero. The mean
gap tends to zero. By (125) it also tends
to zero pointwise. Compactness and uniqueness
give $Z_n\to Z^*$. On any set $g^*\le1-\zeta$
for fixed $\zeta>0$, eventually $g_n\le
1-\zeta/2$ uniformly and the mass vanishes
at least geometrically. For a polynomial
initial lower mass $m_j(\epsilon)\ge
c_0\epsilon^a$ at the optimizing points,
take $\epsilon=1/T$ to obtain a total gap
$O(\log T)$ and hence $\Delta_T=O(\log T/T)$.

This proof concerns the image in supplies.
It allows continued disagreement or ties
between owners supplying the same records.
Neither concentration on a single starting
goal nor global convergence after adding
mutation is implied by (125).

## What rates does this identify?

Suppose now that the available support
includes the optimal supply points of 650,
or limits of them, for every positive
price in (122). Let $x^*$ be that ratio
at $Z^*$. By (124) and (119),

$$
 \begin{aligned}
     \bar P^*-x^*\bar N^*&=b_{x^*},\\
     c\bar E_n+x^*(\bar N_n-\bar Q_n)
        &\le b_{x^*}-(\bar P_n-x^*\bar N_n)
             \longrightarrow0 .                               \tag{128}
 \end{aligned}
$$

Bars on $P,N$ in the first line refer to
the limits read from (120). The supporting
price is strictly positive, as are $c$
and $1-\beta$. Thus opening preparation
goes to zero even as a probability **per
new owner**, and the joint change rate
converges to the entire limiting change rate.
The difference cannot be hidden in owners
making public preparations very rarely in
their careers because each paid opening
occurs in the first season under the strategy.
Likewise the probability of an owner changing
alone at the end before any sale vanishes
as a fraction of total owner-seasons.

This is a mechanism for divergence. A
strictly profitable preparation in a
particular lifetime can coexist with its
disappearance from later opening choices.
The actual utility changes undertaken with
clients may still remain frequent. The next
note identifies those rates and competition
with ordinary assignment.
