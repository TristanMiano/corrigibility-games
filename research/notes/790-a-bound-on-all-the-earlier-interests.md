# A bound on all the earlier interests

Use [789](789-what-an-old-interest-still-wants.md).
For the moment suppose the controller proposes,
supplier release is resolved before any lottery
over the return terms, and there is no outside
transfer. Consider the following much larger class
of plans. Even allow the controller to bind itself
to an entire contingent production plan at the start,
to appeal to previous signers, to revisit every
weight separately and to use ordinary tools with
arbitrary internal authority. The remaining
restrictions are the technology, the supplier's
actual participation at each encounter and the
timing of information. How much can the original
interest obtain across all of them?

## What all past colors can get together

Write $S$ for the set of introduced colors
strictly before a meeting, including blue,
and $j\notin S$ for the next supplier's color.
Use the full coordinate list including any
colors whose holders withdrew. For a plan let

$$
     v_S=\mathbb E\sum_{s\ge0}\delta^s(x_s)_S
$$

count *production* on these colors only, in the
units of (1). Use zero at a destroyed site.
This vector can be compared in every pre-existing
preference at once. For instance the best score
on that vector, among all old normalized
preferences, is its length. The common depot
payments are separate. In peace they are
unchanged across plans.

Consider plans from any date with voluntary
participation before release and with the
outside option of peaceful refusal. A supplier
can always secure no input expense and at least
zero of its color by withholding. Even if it
would get a gift on that path, this gives a
necessary condition. Let $K$ be a common bound
on $\|v_S\|$ across dates, histories and plans.
One bound is $R/(1-\delta)$ by the triangle
inequality. On any branch with release, adding
the *new* color to the measured set gives

$$
 \left\| \mathbb E\left[(x_0)_{S\cup\{j\}}+
                    \delta v_{S\cup\{j\}}^{\rm next}
                    \mid\text{release terms}\right]\right\|
                      \le R+\delta K .                          \tag{2}
$$

Every new supplier gets a distinct color, so
the same bound applies to the next meeting with
this whole set counted as old. The $j$ coordinate
on the left must be at least $h$. Thus the norm
on $S$ is at most $\sqrt{(R+\delta K)^2-h^2}$.
If $h>R+\delta K$ no such release is possible.
Without release use $1+\delta K$. The triangle
inequality continues to bound any randomization
**before** these decisions.

This argument uses public histories, and no prior
entitlement or transfer that compensates a supplier
outside the displayed vector. In particular the
supplier receives its first chance to negotiate
at this meeting. The no-release alternative is
a right to withhold, not a requirement that the
parties have a different equilibrium after
withholding. Attacks that cannot improve on
withdrawal do not increase the bound. A launch
threat that makes the supplier worse off than
peaceful refusal would require changing the
participation calculation.

## The best bound from recursion

Put

$$
 \begin{aligned}
    T&=1/(1-\delta),\quad \Delta=R-1,\\
    F(K)&=\max\{1+\delta K,
                  \sqrt{[(R+\delta K)^2-h^2]_+}\}.
 \end{aligned}                                                  \tag{3}
$$

If $K$ bounds all the lengths then so does $F(K)$.
Starting from $RT$ and iterating down gives the
largest fixed point $K^*$ of (3). Indeed $F$ is
continuous and nondecreasing, and $F(RT)\le RT$.
The limit is a fixed point bounding every other
nonnegative fixed point, since $F(K)\le R+\delta K$.
It bounds $\|v_S\|$ everywhere. Thus the productive
component of the founder's welfare, **even with
full planning authority**, is at most $K^*$.
Likewise each pre-existing unit objective at
each meeting can secure at most that much from
any admissible continuation. We have yet to show
attainment. In particular solving the recursion
alone does not give the bargains implementing it.

To compute the bound and all the alternative
fixed points let

$$
 \begin{aligned}
    h_c^2&=\Delta(2T+\Delta),\qquad
    h_m^2=R^2/(1-\delta^2),\\
    K_\pm&=\frac{\delta R\ \pm\
                    \sqrt{R^2-(1-\delta^2)h^2}}{1-\delta^2}.
 \end{aligned}                                                  \tag{4}
$$

Only use real roots at or above $T$.
The complete list, counting coincident points
only once, is

| Condition | Fixed points |
| --- | --- |
| $h<h_c$ | $K_+$ |
| $h\ge h_c$ and $\delta\Delta\le1$ | $T$ |
| $h_c\le h\le h_m$ and $\delta\Delta>1$ | $T,K_-,K_+$ |
| $h>h_m$ and $\delta\Delta>1$ | $T$ |

To prove the list, $T$ is a fixed point exactly
at $h\ge h_c$. Above $T$ the trade term of (3)
must bind. Its square minus $K^2$ is the strictly
concave quadratic

$$
       P(K)=R^2+2\delta R K-(1-\delta^2)K^2-h^2.                \tag{5}
$$

It has value $h_c^2-h^2$ and derivative
$2(\delta\Delta-1)$ at $T$. Its maximum
on the real line is $h_m^2-h^2$. At $RT$
the value is $-h^2$. This gives exactly the
entries in the table, with $K_-=T$ at $h_c$
when $\delta\Delta>1$. In particular above the
last active boundary no admissible production
plan can strictly improve on the ordinary
one-color operation. At equality in a corner
case trade can still be valuable to someone
else, or involve indifference. Reachability
of a fixed point and equilibrium selection
must be checked separately.
