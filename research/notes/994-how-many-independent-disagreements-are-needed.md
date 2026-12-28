# How many independent disagreements are needed?

There is a dimension law behind
[993](993-the-smallest-goals-that-can-keep-an-office-together.md). Here $d$ is the dimension
of the **span of real public value differences**
available at a handoff, with any direction in that
space feasible for the writer up to its norm limit.
Assume $d\ge1$ and that the required total $v$
of norm $r>0$ belongs to that space. All other
conditions for the incoming goals are as in 993.
Set $h=\min(m,d)$, $m\ge4$. Across all such
numbers of parties and service dimensions, the
smallest maximum incoming norm for exact
implementation with the coalition test is of order

$$
                         r/\sqrt h .                           \tag{612}
$$

The constants below are uniform, and the lower
bound for intermediate dimensions is deliberately
coarse. In particular achieving a fixed multiple
of the $r/\sqrt m$ scale as $m$ grows requires
a number of effective public dimensions growing
at least linearly with $m$. The same span statement
applies even if software can encode additional
parameters with no independent terminal tradeoffs.
It is the opportunity for a departing group to
put those values to work in the **same** products
that matters here.

## A bound on the sum of strengths

For any division satisfying (598), every subset
$U$ of size $u\le m/4$ satisfies
$\|A_U\|\le9r$. Indeed (600) and the singleton
upper bounds imply

$$
 \begin{aligned}
   \tfrac12(m-3u)\|A_U\|^2
      &\le u r^2/2+(1-2u)A_U\cdot v
                         +(m-3/2)\sum_{i\in U}\|a_i\|^2\\
      &\le (m/8+4m)r^2+(m/2)r\|A_U\|.
 \end{aligned}                                                 \tag{613}
$$

Use (601), giving $J\le4r^2$, and take nonempty
$U$ since the other case is immediate.
Thus $x=\|A_U\|/r$ satisfies $x^2\le33+4x$,
so $x\le2+\sqrt{37}<9$.
Partition any subset into at most seven groups
of size at most $\lfloor m/4\rfloor$ to get
$\|A_U\|\le63r$ even for large sets. Here
$m=4k+j$, $k\ge1$, $0\le j\le3$ gives
$\lceil m/k\rceil\le7$.

Consequently along any unit direction $e$, summing
positive and negative projections separately gives
$\sum_i|a_i\cdot e|\le126r$. Average over unit
vectors with coordinate entries $\pm1/\sqrt d$
independently in an orthonormal basis of the
span. For $Z=\sqrt d\,a_i\cdot e$,
$\mathbb E Z^2=\|a_i\|^2$ and
$\mathbb E Z^4\le3\|a_i\|^4$ by expansion.
Hölder gives
$\mathbb E Z^2\le(\mathbb E|Z|)^{2/3}
(\mathbb E Z^4)^{1/3}$. It follows that

$$
      \sum_i\|a_i\|\le126\sqrt{3d}\,r,\qquad
        \max_i\|a_i\|\ge
        \frac{\rho}{126\sqrt{3d}}\,r .                          \tag{614}
$$

For the second part use $J\ge\rho r^2$ and
$J\le\max_i\|a_i\|\sum_i\|a_i\|$.
Combine with (609) for the general lower order
since $\rho\ge2/5$. A singleton dispatch would
already require norm at least $r$. This proof
uses the opportunity of larger coalitions to
depart. A veto by one owner alone led only to
(599).

## A construction using exactly the available dimension

For $h=1,2$ use the concentrated equilibrium
of 992 (or (608)), which already has the desired
order with an absolute constant. Take $h\ge3$.
Let only $h$ owners have active public interests,
including the next initiator. Use the simplex
of (610) with $h$ in place of $m$ **in the Gram
matrix only**, keeping $\rho=(m-2)/(2m-3)$.
Give the others zero. The required dimension
is $h$ since $\rho>1/h$. Every active weight
has norm $r\sqrt{\rho/h}$. Set charges
$mr^2/(2h)$ on the active set and zero elsewhere.
These are exactly the singleton caps by the
choice of $\rho$.

To test every possible split, normalize $r=1$ and
take a group of $s$ members including $j$ active
ones. Put $z=j/h$ and
$\eta=(h\rho-1)/(h-1)\in(0,1)$. Then
$A_S\cdot v=z$ and
$\|A_S\|^2=z(\eta+(1-\eta)z)$ by the Gram
matrix. For $j=0$ the cap holds immediately.
Otherwise subtract the charge from the cap
and divide by $z$. One needs

$$
   s+(m-3s/2)(\eta+(1-\eta)z)-m/2\ge0 .                        \tag{615}
$$

This is affine in $s$, so check the **larger**
interval $hz\le s\le m$. At $s=m$ it is
$m(1-\eta)(1-z)/2\ge0$. At $s=hz$ it is a
concave quadratic in $z$ with value zero at
$1/h$ by the singleton equality and value
$(m-h)/2$ at one. This proves (615).
The active initiator receives its singleton
claim $m/(2h)$ in these units and could earn
only $(1-\rho/2)/h$ by dispatching another
owner. Thus the same proposal and veto
selection implements the division.

Taking the dimension and veto opportunities
seriously changes both the mechanism and its
expense. In a $d$-dimensional space, an agent
can deliberately choose a conflict with other
operators on a real combination of future
product uses that no present customer separately
asks about. A sufficiently large set of such
combinations permits everyone to carry weaker
individual interests while still having a reason
to stay. Unrestricted names for the same issue
cannot implement this construction. The claims
compare feasible installed weights. They leave
the price of acquiring the wider expressive
capability to be determined.
