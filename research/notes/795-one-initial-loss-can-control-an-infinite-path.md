# One initial loss can control an infinite path

In [794](794-how-many-changes-near-the-optimum.md)
the transmission factor $\lambda$ is one at the
double root $h=h_m$, $\delta\Delta>1$. This is the
largest input expense supporting the improving
solution, and a fragile point for whether that
solution *exists*. Yet the **trajectory** required
for near attainment there is particularly restrictive.
Throughout this note use those parameters and
$K=K_+=K_->T$. In particular $a=\delta$ and
$K=R a/(1-\delta a)$.

## Control by the founder's loss

Allow all plans of 790, with shortfall $\epsilon$
from the optimum, and let $A_\infty$ denote release
forever. Along the actual arrivals construct (7)
even after a rejection. Then

$$
 \begin{aligned}
   &G\Pr(A_\infty^c)+
     \frac{1}{2Ra}\mathbb E\sum_{t\ge0}
       {\bf1}_{A_{t+1}}\|x_t-Rp_{t+1}\|^2\le\epsilon,\\
   &\mathbb E\sum_{t\ge0}{\bf1}_{A_t}
               \|v_t-Kp_t\|^2
       \le T^2\left(2Ra+4R^2T/G\right)\epsilon .                 \tag{15}
 \end{aligned}
$$

The projections $v_t$ are conditional expectations
on all past colors, while $x_t$ is actual production.

**Proof.** On release keep the shortfall in
today's inner product from the proof of (12).
For each realized conversion,

$$
 R-\langle p_{t+1},x_t\rangle\ \ge\
               \|x_t-Rp_{t+1}\|^2/(2R).
$$

This uses just $\|x_t\|\le R$. Write
$D_t=\|x_t-Rp_{t+1}\|$. The resulting recursion,
after multiplying by the probability of the
active prefix, is

$$
 \mathbb E[{\bf1}_{A_t} E_t]\ge
    G\Pr(A_t\setminus A_{t+1})
     +\mathbb E\left[{\bf1}_{A_{t+1}}
        \left(E_{t+1}+\frac{D_t^2}{2Ra}\right)\right] .
$$

The coefficient on $E_{t+1}$ is exactly one.
Sum and drop the nonnegative terminal loss to
give the first inequality, by increasing limits.

At opening $t$, the projection of the entire
ideal discounted production stream onto the
old colors is $Kp_t$, **path by path**. Indeed
the $s$-ahead contribution is $R a^{s+1}p_t$
before time discount. By the conditional
mean square bound and weighted Cauchy inequality,

$$
   \|v_t-Kp_t\|^2\le
     T\,\mathbb E\left[\sum_{s\ge0}\delta^s D_{t+s}^2
                                           \mid t\right].
$$

Multiply by the indicator of $A_t$, take
expectations and sum over $t$. Before a first failure,
each $D_k^2$ enters the inner sums with total weight
at most $T$ over $t\le k$. For a first failure
at $r$ use the uniform bound $4R^2$ from then on.
The inner sums for $0\le t\le r$ have tail
weights totaling at most
$\sum_{t=0}^r\delta^{r-t}T\le T^2$.
There is no further term with active prefix.
Use the first bound in (15) to finish.

## Positive probability of endless large revisions

For $\epsilon<G$, with probability at least
$1-\epsilon/G$ the sequence of suppliers never
stops releasing. Almost surely on this event
$D_t\to0$ and $\|v_t-Kp_t\|\to0$, since both
series of squares in (15) are finite almost
surely. The actual product stream approaches
the moving target even though that target
never converges. With the independent refusal
plan of 793, every $\rho>0$ sufficiently small
therefore gives $\theta_t\le\Theta+\rho$
eventually on that event. Apply the angle
sum bound from this later date onward, divide
by the number of transitions and take the
lower limit. Then let $\rho\downarrow0$. We get

$$
       \liminf_{m\to\infty}\frac1m
                  \sum_{t=0}^{m-1}d_t\ge\eta>0 .                \tag{16}
$$

For example take $\delta=1/2$ and $R=5$ as
in the coordination example of 792, but now
$h=10/\sqrt3$. We have $K=10/3$, $G=2/3$,
$\gamma=3/5$ and $a=1/2$. A plan within $1/6$
of the optimum must have probability at least
three quarters of continual release. In the
renewable authority class it must on those
histories have average angular change at least
$\arccos(.30)-\arccos(.60)$ in the lower limit.
In fact each sufficiently late step there has
a strictly positive lower bound since $a<\gamma$.

The proof also counts supplier rents. If $s_t$
is the expected excess over $h$ at the actual
release terms, nonnegative at each such vote,
the step before (12) retains an additional
$b s_t/a$ of required loss on release.
Thus one can add $(b/a)\mathbb E\sum_t
{\bf1}_{A_{t+1}}s_t$ on the left of the first
inequality of (15). In particular a uniform
strict margin at every sale would preclude
the entire active path at this boundary.
A positive but summable surplus need not
exhaust that estimate. A claim about strictly
willing suppliers far from this tangency
requires a different comparison.
