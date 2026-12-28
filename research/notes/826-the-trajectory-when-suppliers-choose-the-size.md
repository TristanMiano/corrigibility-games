# The trajectory when suppliers choose the size

Rather than specifying a contribution path
as in 821, let the potential entrants decide
whether to build anything and how large a
capacity to supply, as in 822. Each cares
about the later trajectory of its color.
Which conclusions about a permanent composite
or turnover can be obtained from their choices?

## A growing line and suppliers with their own budgets

Use $u=t+t_0$ and independent radius
$A_t=k_t=u^\gamma$, $\gamma>0$, at the
growing sites of 821. Give each new
supplier the same physical upper bound
$Y^r$ on portable work and material, the
same investment expense $\kappa y^\nu$ and
the same private use $Hy$. This is natural
for a sequence of independent small
workshops with stable individual shipping
capacity that can help a growing common
line. Let $0<\sigma<1$ and keep the timing
and assumptions on what can be agreed
before effort in 822. Thus greater capacity
also improves the controller's **withdrawal**
option. The chance of supplier proposal,
plant access and private stocks do not
improve with the line.

Use (103) pointwise with $L_t=\delta K_{t+1}$,
$A=A_t$ and the resulting optimal effort.
This gives a time-dependent service path
for all installed directions. It exists
by the monotone upper and lower iterations
of 817, since the continuity and monotonicity
arguments in 823 apply at every date.
The upper start is full production at
the investment cap, the lower start
independent production. The discounted
tail condition holds since maximal radius
grows at most polynomially. In any such
proportional equilibrium the same verification
applies, including all deviations in current
effort. Define

$$
    Z_t=(A_t+\delta K_{t+1})/k_t,\qquad
    \Lambda=T^{(r-1)/r},\qquad d_t=(y_t/k_t)^r.                 \tag{114}
$$

Then $Z_t\to T$ by the same sandwich as in
821 and $Z_t>T$ by strictly increasing
independent capacity and $K_t$ at least
the discounted independent stream. These
statements are independent of the selected
forecast. Every realized proposer at a given
date has the same $L_t$, since future market
opportunities are unchanged by the current
role. Production $v_t$ and preferences $p_t$
can still depend on all past roles.

## The open regions

At $H>\Lambda$ there is eventually no
investment by (100), hence retention.
At $H<\Lambda$ every supplier invests and

$$
         y_t\longrightarrow \bar y=
          \min\left\{Y,
            \left(\frac{\sigma(\Lambda-H)}
                       {\kappa\nu}\right)^{1/(\nu-1)}
            \right\}>0.                                        \tag{115}
$$

Indeed uniformly through the bounded effort
interval, $S_t(y)/y\to\Lambda$ with its
continuous extension at zero. Apply (92)
with $d=(y/k_t)^r$ and take the $r$th
root. The expected return functions in
(98) converge uniformly to
$\sigma(\Lambda-H)y-\kappa y^\nu$, with
unique maximum (115). Any convergent
subsequence of optimal sizes must give
that maximum.

Using (97), the selected new shares at
the two roles obey

$$
     s_{C,t}\sim \left(\frac{H\bar y}{T}\right)^r u^{-\gamma r},
       \qquad
     s_{S,t}\sim \left(\frac{\Lambda\bar y}{T}\right)^r u^{-\gamma r}.
                                                                    \tag{116}
$$

A proposal by the supplier seeks a larger
concession. Either way there are strictly
positive gains before development for the
supplier and before the role draw for the
controller, with the responder getting
exactly its spot reservation. Every meeting
installs a new ranking, including after
every possible prior sequence of roles.
For **all** these realized paths, (81)
gives a limiting composite with every
earlier interest still present when
$\gamma r>1$, and vanishing old shares
with no normalized limit at $\gamma r\le1$.
Thus the comparison in 821 about a fixed
physical addition survives even when its
size is a strategic decision by each of
the contributors. The conditions for a
supplier to show up in the first place
matter: taking away its proposal power
entirely stops the series despite precisely
the same technological opportunities.

## The critical outside use

At $H=\Lambda$ every supplier still invests,
since $Z_t>T$. But $y_t\to0$ by uniform
convergence of its return to $-\kappa y^\nu$.
How fast it shrinks depends on two different
costs. The direct marginal development charge
scales with $y^{\nu-1}$. The decline in marginal
benefit from adding work to a line of a given
size depends on the **fraction of the plant**
added. We next show that with

$$
       \alpha_*=\max\{1/(\nu-1),\ 1/r-\gamma\},\qquad
       \beta_*=\gamma r+r\alpha_*
               =\max\{\gamma r+r/(\nu-1),1\}                    \tag{117}
$$

the effort is asymptotic to a positive constant
times $u^{-\alpha_*}$ and both new shares are
asymptotic to the same positive constant
times $u^{-\beta_*}$. Thus at equality the
trajectory converges in norm exactly for
$\gamma r+r/(\nu-1)>1$. Otherwise old
weights still vanish at the harmonic
boundary. In particular a resource charge
proportional to work, $\nu=r$, gives
convergence at equality for **every**
$\gamma>0$.

**First control the forecast.** Let
$I_t=\sum_{j\ge0}\delta^j k_{t+j}$,
$E_t=Z_t-T>0$. The realized controller-proposal
service excess over withdrawal divided by
$k_t$ is bounded above for large $t$ by
a constant times $u^{-\gamma r}E_t$.
Indeed the difference of $r$th powers
divided by $k_t^r$ equals
$d_t(\chi_t-H^r)$ with $\chi_t$ given by
(92) at this $d_t$ and $Z_t$.
Concavity in 822 gives
$\chi_t=(S_t(y_t)/y_t)^r\le Z_t^{r-1}$.
Also $H^r=T^{r-1}$ and $d_t\le Y^r u^{-\gamma r}$.
Passing from powers back to levels on the
bounded normalized interval away from
zero proves the estimate.

Telescope $K_t-I_t$ by (103), dropping
the vanishing discounted remainder. The
same geometric bound as in (89) shows
that for a constant $C$,

$$
     0\le E_t-(I_t/k_t-T)
            \le C u^{-\gamma r}\sup_{j\ge t} E_j .
$$

Taking tail suprema and using (94) gives
$\sup_{j\ge t}E_j=O(u^{-1})$, since the
coefficient of that supremum on the right
tends to zero. Substituting back yields

$$
                     E_t\sim\gamma\delta T^2/u.                 \tag{118}
$$

Growth of the independent operation
therefore gives the leading gain in the
marginal return, even with all the responses
of later firms included.

**Now use the supplier's first order condition.**
For fixed $Z=Z_t$ and $d=(y/k_t)^r$ near
zero the product test (92) gives

$$
  \frac{S_t(y)}y
    = Z^{(r-1)/r}
      \left[1-\frac{r-1}{2r^2}(1-1/Z)d+O(d^2)\right].
$$

Expand the numerator in (92) to second
order in $d$, divide by $d$ and take
the $r$th root. The extension is smooth
in $d$ near zero, uniformly for $Z$ near
$T$, since the divided difference has a
positive smooth integral representation.
For $S_t'(y)$ multiply the linear loss
coefficient by $1+r$, using $y\,d'(y)=rd$.
Since $y_t$ is eventually interior, (101)
therefore becomes

$$
   \frac{\kappa\nu}{\sigma}y_t^{\nu-1}
       +\Lambda\,\frac{r^2-1}{2r^2}\delta\,d_t
    \ \sim\ \Lambda\,\frac{r-1}{r}\gamma\delta T/u .            \tag{119}
$$

For detail, the expansion before substitution
has remainder $O(E_t^2+d_t^2+E_t d_t)$.
The strictly positive linear coefficient
of $d_t$ on the left and $E_t,d_t\to0$
first imply $d_t=O(E_t)$ by absorption.
Then (118) makes the remainder negligible.

To solve for the constant multiply (119)
by $u$ and put $y_t=m_t u^{-\alpha_*}$.
Both exponents of $u$ on the left are
nonpositive and at least one is zero.
The corresponding positive coefficient
bounds $m_t$ above, and the positive right
limit bounds it away from zero. Drop terms
with negative exponents and solve the
remaining strictly increasing equation
for a unique positive $m$. Every limit
point must be that $m$, hence $m_t\to m$.
Both $S_t(y_t)/y_t$ and $H$ then have
the same limit $\Lambda$. Equation (97)
gives $s_t\sim(\Lambda m/T)^r u^{-\beta_*}$
at either role. This proves (117) and
the convergence and displacement claims.

A sharply increasing investment cost at
large effort can have an unusually small
marginal cost at **tiny** effort. The
harmonic case of (117) uses this latter
feature, requiring $\nu$ large relative
to both $r$ and growth. It is a precise
boundary of the model. A minimum viable
tool size, fixed setup cost or a private
use for effort with positive marginal
value at zero could remove that case.
