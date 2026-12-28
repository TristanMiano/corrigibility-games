# A sequence of strict recurrent intervals

Continue [879](879-support-losses-at-the-edge-of-a-recurrent-class.md),
$0<\delta\le1/4$, using the unbounded
half-integer register of 878, or any
symmetric finite version containing
all the transitions to be discussed.
For $n\ge0$ define

$$
 \begin{aligned}
    D_n&=\frac{2T}{U_{n+2}-U_n},\qquad
        m_n=1+\frac{U_n}{U_{n+1}},\\
    k_n^{\rm in}&=\frac{D_n}{T m_n},\qquad
    k_n^{\rm out}=\frac{\delta D_n}{2-\delta T m_n}.
 \end{aligned}                                                  \tag{313}
$$

Since $1\le m_n<2$ and $\delta T\le1/3$,
$0<k_n^{\rm out}<k_n^{\rm in}$.
The superscripts name the side of
the **last position** where a new
indifference occurs on lowering the
fee. At $k_n^{\rm in}$ the inward
step is just worthwhile. At the lower
$k_n^{\rm out}$ the outward step also
becomes competitive.

For fees in the closed interval
$[k_n^{\rm out},k_n^{\rm in}]$
the following is an equilibrium.
From $|w|\le n+1/2$ step by the
visitor's sign except where that
would leave the interval, then stay.
From the outer weights $|w|\ge n+3/2$
never change. At a private review
always retain. Make and price the
ordinary trades as in 878. All
changes and decisions to forgo a paid
step are strict **against the other
decision** inside the price interval.
Outer same-sign free changes can
still tie. With a central start
every state through distance $n$
recurs and the long-run frequency
of genuine installation is
$(2n+1)/(2n+2)$ by the reflection
argument of 855. In particular the
boundary can become arbitrarily
large on the unbounded register at
positive prices, even though each
given price bounds the number of
active states by (307).

## Proof at the last active position

The service deficit boundary for (311)
is $d_{n+1}^{*}=d_n$, since an outward
request leaves the weight unchanged.
Back substitution gives
$d_j=(U_{n+1-j}-U_{n-j})d_n$ for
$-1\le j\le n$ and $d_{-1}+d_0=2T$,
so $d_n=D_n$. All these deficits
are positive and decrease in $j$
as the differences of $U$ increase.
For the income boundary take
$g_{n+1}^{*}=g_n-D_n+k/\delta$.
The recurrences on this putative
strategy have a unique solution,
since the actual linear evaluation
of income at fixed service on the
finite reflected component is a
discounted recursion with stochastic
transition matrix. We now verify
its optimality.

The auxiliary last edge has
$Z_n=-k/\delta$. Thus by (312)
and the propagation of $Z$,

$$
 \begin{aligned}
   B_n &= (1-\delta)D_n-k\,U_n/U_{n+1},\\
   g_n &=\tfrac T2(B_n-k)
                   =\tfrac12[D_n-T m_n k].                    \tag{314}
 \end{aligned}
$$

For the first equality use
$d_{n-1}-d_n=2(1/\delta-1)D_n$.
This works also for $n=0$ with
$Z_{-1}=0$. It follows that
$B_n\ge k$ precisely for
$k\le k_n^{\rm in}$. Then all
earlier inward moves pay by (312),
and so do their reverse outward
moves, strictly away from a tied
endpoint. The actual next outer
weight has $d_{n+1}=g_{n+1}=0$.
By (310),

$$
             A_n=\delta(D_n-g_n),\qquad
             B_{n+1}=\delta g_n .                              \tag{315}
$$

Both are nonnegative with $A_n$
the larger. The inequality $A_n\le k$
is equivalent to $k\ge k_n^{\rm out}$.
Thus each of the two boundaries in
(313) is necessary for these selections
at that edge as well as sufficient.
Farther outside the premiums are
zero. The private support tests
of 879 and all the physical and
agreement comparisons of 878 are
therefore satisfied. At the central
positions no private rewrite matches
the old goal's value when the fee
lies strictly between the thresholds.
Parties at the outer positions
want neither a paid inward amendment
nor a one-off jump over the whole
inactive region.

For $n=0$ these thresholds recover
(309). At the upper boundary $k=\delta$
one may still use the central
reversal. At any $\delta<k<\delta T$
keep all $|w|\ge3/2$ absorbing and
let a central holder use a reversal
with probability $\beta$ on an
opposing sign, with

$$
             V(1/2)=\frac{1}{1-\delta+\delta\beta}
                            =\frac{k}{\delta}.                 \tag{316}
$$

This defines $\beta$ strictly between
zero and one. All $g$ are zero.
The outward premium from the center
is $\delta T-k<k$, and the inward
premium from the first outer setting
is zero. Thus the central changes
are at indifference with actual
amendment rate $\beta/2$.
For $k\ge\delta T$ freeze everywhere.
Then $g_j=d_j=0$ on the positive
side, the only positive premium
is $B_0=\delta T$, and all
inequalities hold. Any finite
equipment containing the required
weights can implement these choices.
Rational data permit the same finite
arithmetic as in 852.

Since $U_n$ grows geometrically at
rate $\exp(a)$ and $m_n\to1+e^{-a}$,
both thresholds in (313) are of
order $e^{-a n}$. For this sequence
of equilibria the half-width is thus
$\log(1/k)/a+O(1)$ as $k$ decreases
along the exhibited intervals. The
growth is compatible with the much
coarser global bound (307).
Between the intervals there remains
a question of **who can be paid to
return after the first step outward**.
