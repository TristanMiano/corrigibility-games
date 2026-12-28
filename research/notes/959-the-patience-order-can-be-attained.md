# The patience order can be attained

In [958](958-a-patience-bound-for-any-menu-of-goals.md) recurrent changes
required demand strength at least of order
$1/\sqrt T$ times minimum spacing. We
now achieve that order, with a probability
of revision bounded away from zero. The
number of independent public goods will
grow with patience. This is a sharpness
test for a bound uniform over menus, not
an estimate of the best constant for a
given number of issues.

## A shared project indexed by the negotiating position

Use the first polygon of 957 with $n$
vertices, large and even. Replace the
second polygon by $n$ independent public
divisions. At setting $j$, emphasize
one of them, writing

$$
        w_j=(v_j^n,R e_j),\qquad R=n/100,\qquad
        \delta=1-1/n^2,\qquad T=n^2,                            \tag{503}
$$

where $e_j$ is the $j$th unit vector
in these extra coordinates. Keep the
same centered customer demands as (494)
on the first two divisions. Each current
weight can for example be an accepted
platform on the first two issues coupled
to the interests of a particular district.
The platforms have distinct local sponsors.
The coupling is a real restriction on the
verified goals. All the districts remain
available in **all** physical allocations.
Investment means redirecting output toward
a district on each visit, and the product
available for all these changes is limited
by the common work budget. No district
receives a permanent endowment on being
named once. All weight vectors, order
costs and other resources are as in 957
with the new radii. The minimum spacing
is $h=\sqrt{1+2R^2}$, since any two
different district positions are equally
far apart on the extra coordinates.
Thus $B/h=\Theta(1/\sqrt T)$.

## Two service calculations on one transition matrix

Again look for a uniform stay probability
$1-q$ and probability $q/2$ of moving
to either neighbor. The first two service
coordinates are $L v_j^n$ with
$L=(1-\delta+\delta q\lambda_n)^{-1}$.
The others are $R$ times the row at $j$
of $G=(I-\delta P_q)^{-1}$, with
$P_q$ the specified transition matrix.
Write $G_0$ for a diagonal entry, $G_i$
for an entry at displacement $i$.
By symmetry these are well-defined and
$G_i=G_{-i}$. Also $G_i\le G_0$.
Indeed in a given column, its positive
maximum can occur only at the source,
since at any other state it equals
$\delta$ times an average at most that
large. Thus a nonneighbor cannot beat
retention, using the same first-two
test as in 957.

For a neighbor the needed demand projection
is now
$$
        \tau(q)=\tfrac12+R^2(G_0-G_1)/L .                       \tag{504}
$$
From the equation at the source,
$\delta q(G_0-G_1)=1-(1-\delta)G_0\le1$.
For $q\ge1/6$ and $n$ sufficiently large
this gives
$$
    R^2(G_0-G_1)/L
        \le\frac1{10^4}\left(\frac1{\delta q}
                                        +n^2\lambda_n\right)
        \le\frac{12+2\pi^2}{10^4}<.01 .                        \tag{505}
$$

We also need the threshold not to increase
as other dates become more open. Here
write $\mu_j=1-\cos(2\pi j/n)$.
Then
$$
   \frac{G_0-G_1}{L}=
      \frac1n\sum_{j=0}^{n-1}
          \mu_j\frac{1-\delta+\delta q\lambda_n}
                      {1-\delta+\delta q\mu_j}.                 \tag{506}
$$
Indeed the vectors with entries
$\exp(2\pi i j k/n)$ indexed by $k$
are eigenvectors of $P_q$ with eigenvalues
$1-q\mu_j$. Their mean over $j$ is one
at position zero and zero elsewhere by
finite geometric summation. Apply $G$
to this mean and take the difference of
coordinates zero and one, pairing conjugates.
Each summand in (506) is nonincreasing
because $\mu_j$ vanishes or is at least
$\lambda_n$.

Choose $B$ in (494) outside the finitely
many tie values. Equations (504)–(506)
now meet the same fixed point argument
as (496)–(497), yielding a strict active
solution of (235) with $q\ge1/6$ and
the previously described recurrence
on every position. The fully frozen
solution also survives for all sufficiently
large $n$. Both checks persist under
sufficiently precise finite rational
approximation at each fixed $n$ as
in 957. Scaling all weights, demands
and assignments by $1/h$ and all private
flows and work by $1/h^2$ preserves
the argument with unit minimum spacing,
by homogeneity of (235). No large stock
per issue in effective product units
is essential. The number of settings,
amount of computation and transfer
reserve need not remain bounded through
the sequence.

These proofs leave open the best possible
constants, in particular whether (501)
can be approached with a bounded number
of issues. They identify a transferable
feature: the service over **the lifetime
of a claim** can move very differently
on different coordinates of the same
vector. Restricting the next program to
one entry in a sparse table makes those
rates consequential to which bargains
can be supported at all.
