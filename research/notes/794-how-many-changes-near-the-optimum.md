# How many changes near the optimum?

An exact necessity result can be fragile if a
close substitute with unchanged utility is much
easier to implement. We price that possibility
for [793](793-how-much-real-revision-is-needed.md)
using the actual welfare of the founder. No
equilibrium symmetry is required.

## A local loss that can be passed along

Fix the same $K=K^*>T$ and define
$G=K-1-\delta K>0$. For any admissible plan
define $p_t$ by the ideal recursion (7) along
**the arrivals the plan faces**, whether or not
it buys their tools. In this game every date
still has one such opportunity. At each public
opening use the expected discounted vector
$v_t$ on past colors and put

$$
          E_t=K-\langle p_t,v_t\rangle\ge0 .
$$

The bound of 790 applies even after a deviation.
Write $A_t$ for the event of release on every
previous date, so $A_0$ is certain. For an
initial shortfall $\epsilon=\mathbb E E_0$ we have

$$
 \begin{aligned}
   \mathbb E[{\bf1}_{A_t}E_t]&\le (a/\delta)^t\epsilon,\\
   \Pr(A_m^c)&\le \frac{\epsilon}{G}
                         \sum_{t=0}^{m-1}(a/\delta)^t .          \tag{11}
 \end{aligned}
$$

Indeed, condition on the current proposal and
its public resolution. On withholding, the
conditional expected loss in $p_t$ is at least
$G$. On release write $L$ for that conditional
loss. The discounted vector now including the
current supplier's color gives at least

$$
                   a(K-L)+bh=R+\delta K-aL
$$

in $p_{t+1}$. Today's contribution is at most
$R$, hence $\delta\mathbb E[E_{t+1}\mid
\text{release terms}]\le aL$. The same calculation
applies if current production is random and the
supplier consents before the draw. The loss on
either decision is nonnegative. Integrating
over the proposal, multiplying by the indicator
of $A_t$ and iterating gives the first inequality.
Summing the probabilities of a first failure
gives the second.

A sharper version avoids a sum over dates.
Put $\lambda=\delta/a$. At the high root
$K(1-\delta^2)\ge\delta R$, so $0<\lambda\le1$.
The proof actually gives, at each opening,

$$
 E_t\ge G\Pr(\text{no release now}\mid t)
      +\lambda\,\mathbb E[{\bf1}_{\{\text{release now}\}}
                                          E_{t+1}\mid t] .      \tag{12}
$$

Here conditioning on $t$ means conditioning on
that opening's history. Stop on a first failure,
a first opening with loss at least $D>0$, or on
reaching the last opening $m$. Pay the current
loss if the loss bound has been crossed, $G$ on
a first failure before that or before $m$, and
zero on reaching $m$ without either event.
Discount by $\lambda^t$ on date $t$. Backward
application of (12) bounds the expectation of
this payment by $\epsilon$. Thus

$$
 \Pr\left(A_m^c\ \text{or}\ \max_{0\le t\le m}E_t\ge D\right)
            \le\frac{\epsilon}{\lambda^m\min(G,D)} .             \tag{13}
$$

This gives a useful bound even at the double
root where $\lambda=1$. There we can take the
union over **all** finite $m$ without any
deterioration. A small initial loss can keep
a whole infinite history close, in the stated
sense, with high probability.

## Robust necessity of real changes

Return to the authority assumptions of 793.
Let $0<\rho<\pi/2-\Theta$, and set
$D_\rho=K(1-\cos\rho)$. On a path with
$E_t<D_\rho$, the nonzero vector $v_t$ is at
angle less than $\rho$ from $p_t$ by its length
bound. The controller can still obtain $T$,
so $\langle w_t,v_t\rangle\ge T$ gives angle
at most $\Theta$ between $w_t$ and $v_t$.
Hence $\theta_t<\Theta+\rho$.

Except on a set of probability at most
$\epsilon/[\lambda^m\min(G,D_\rho)]$, every
opening through $m$ satisfies that new inequality
and all $m$ suppliers release. The proof of
(10) applies with $\Theta+\rho$ in place of
$\Theta$ and with

$$
  \eta_\rho=\arccos[a\cos(\Theta+\rho)]-(\Theta+\rho)>0 .
$$

Thus it bounds the amount and frequency of real
revision on these paths. A fixed objective over
the first $m$ transitions starting with $p_0$
is excluded there if $\arccos(a^m)\ge\Theta+\rho$.

There is a sharper way of stating just the endpoint
test. Choose $m$ with $a^m<\gamma$ and
$0\le\phi<\arccos(a^m)-\Theta$. Then

$$
 \epsilon\ \ge\ \lambda^m\min\left\{G,\,
   K\left[1-\cos\big(\arccos(a^m)-\Theta-\phi\big)\right]\right\}
           \Pr\{\angle(w_m,p_0)\le\phi\}.                       \tag{14}
$$

Indeed, take $\rho=\arccos(a^m)-\Theta-\phi$,
which is strictly between zero and $\pi/2-\Theta$.
On the event in (14), $\theta_m\ge\Theta+\rho$
by the triangle inequality. Apply (13).

For the blue example of 792 with $m=1,\phi=0$
the loss if the initial preference always stays
in force is at least

$$
               \frac56\frac{48-32\sqrt{2}}{35}>.065 .
$$

Here $G=2/7$, $\lambda=5/6$ and the second
entry in (14) is the smaller one. The estimate
uses full controller discretion at the next
appointment, even allowing an efficient ordinary
order **today**. It does not apply to a cheaper
new technology giving a larger radius, to binding
control of tomorrow's line, or to an objective
whose weights change with legitimate contingencies
inside one fixed ranking of histories. Those are
consequential alternatives, not minor perturbations
of this comparison.
