# When the tool adds work instead of a fraction

In [820](820-will-rising-capability-protect-the-early-interests.md)
the supplier opens a fixed fraction of each
growing plant. A different possibility is
a small extra source of raw material and
work that matters **less** as the owner
accumulates its own resources. Does it
still earn any enduring amendment?

## The productivity test

Keep (75)–(79) and set

$$
 \begin{aligned}
  u&=t+t_0,\quad k_t=u^\gamma,\quad
  A_t=k_t,\quad R_t^r=k_t^r+g_t,\\
  g_t&=c\,u^{\gamma r-\lambda},\quad
  h_t^r=\ell\, g_t ,
       \qquad c,\gamma,\lambda,\ell>0.                           \tag{91}
 \end{aligned}
$$

Now $g_t$ is **additional physical capacity**.
The holder can process the original stock even
without help. The supplier's private project
could use the same extra capacity with relative
productivity $\ell$, giving that supplier
the same power-law benefit in product units.
An attachment adding a fixed batch at every
site has $\lambda=\gamma r$. Small distributed
inputs in an expanding economy can have
$0<\lambda<\gamma r$ and a declining source
can have $\lambda>\gamma r$. Assume work
and transfer time for the indicated inputs,
with unchanged security and processing reserves.
Keep foreseeable scale bounded from one date
to the next as in 820 by the choice of $t_0$.

Write $d_t=g_t/k_t^r=c u^{-\lambda}$,
$Z_t=B_t(K)/k_t$,
$e_t=(1+d_t)^{1/r}-1$, and define
$\chi_t$ by

$$
  \chi_t=\frac{M_t(K)^r-B_t(K)^r}{g_t}
      =\frac{(Z_t+e_t)^r-Z_t^r}{d_t}.                           \tag{92}
$$

The controller strictly selects revision at
$\ell<\chi_t$ and withholds at $\ell>\chi_t$.
For any proportional forecast of 817,

$$
       \chi_t\longrightarrow T^{r-1},\qquad
       s_t\sim \frac{\ell c}{T^r}u^{-\lambda}
                     \quad\text{on active dates}.              \tag{93}
$$

Indeed the independent stream and the
full-radius stream divided by $k_t$
both tend to $T$ by dominated convergence
in (76), using the geometric growth bound.
They sandwich the normalized value, and
$Z_t$ has the same limit. Taylor expansion
at $d_t=0$ gives $\chi_t=Z_t^{r-1}+o(1)$.
On active dates $s_t=\ell d_t/(Z_t+e_t)^r$,
giving (93).

For $\ell>T^{r-1}$ the holder eventually
keeps its goal, even though a firm's tool
would raise production every period.
For $\ell<T^{r-1}$ it eventually accepts
**every** opportunity, with a positive
limiting share of every past interest iff
$\lambda>1$. At $\lambda\le1$ every fixed
share vanishes. Thus the capacity path can
change the long-run preference trajectory
without changing the sign of **any** late
adoption decision. Moreover the interval
$1<\ell<T^{r-1}$ has a distinct interpretation.
The supplier's private productivity is
strictly **higher** than what the one
independent project could offer it in a
mutually acceptable contemporaneous order:
$h_t^r>R_t^r-A_t^r$. A current order leaving
future service unchanged cannot pay for
the trade. The continuing new interest
gives the return needed for the release.

## When the supplier can just match the continuation multiplier

At $\ell=T^{r-1}$ even the sign need
not be eventually the same across growth
paths. This includes the case of steadily
growing plants of identical shape but
different initial amounts of extra work.

First compute (92) at the **independent**
value $I_t=\sum_{j\ge0}\delta^j k_{t+j}$.
A strict yes there implies a strict yes
at the true value by monotonicity of
the power difference in $Z$. If the
independent test instead says no throughout
a tail, then $I$ is itself a solution there
and determines the actual value. To see
uniqueness, on a selected trade branch
the derivative with respect to the next
value is
$\delta(M_t/F_t)^{r-1}\le
\delta(1+e_t)^{r-1}$,
since $F_t\ge B_t\ge k_t$ and
$M_t=B_t+k_t e_t$. On refusal the
derivative is $\delta$. The branches
agree at a switch, so on a sufficiently
late tail the map at each date is Lipschitz
with a common constant strictly below one.
The possible values grow only polynomially.
Iterating the error inequality from an
arbitrarily distant date shows uniqueness
on the tail. In particular an eventually
strict no in the independent test implies
eventual strict withholding.

Here is the resulting boundary. For
$\ell=T^{r-1}$ and all sufficiently late
dates,

| Condition | Choice |
| --- | --- |
| $\lambda>1$ | amend |
| $\lambda<1$ | withhold |
| $\lambda=1$, $c<2r\gamma T$ | amend |
| $\lambda=1$, $c>2r\gamma T$ | withhold |

To prove the table put $z=I_t/(T k_t)$ and
$m=r-1$. Use
$\mathcal P(z,e)=(\int_0^1(z+se)^m ds)^{1/m}$.
Since $d_t=(1+e_t)^r-1$ the sign of the
independent test is the sign of

$$
    \mathcal P(z,e_t/T)-\mathcal P(1,e_t).
$$

This follows by integrating the two power
differences and dividing by $T^m$. At
positive $z$ near one, by Taylor expansion,

$$
  \begin{aligned}
   \mathcal P(z,e)&=z+\frac e2+\frac{(r-2)e^2}{24z}+O(e^3),\\
   z&=1+\frac{\gamma\delta T}u+
        \frac{\gamma(\gamma-1)\delta(1+\delta) T^2}{2u^2}
        +O(u^{-3}),\\
   e_t&=\frac{c}{r}u^{-\lambda}
         -\frac{(r-1)c^2}{2r^2}u^{-2\lambda}
         +O(u^{-3\lambda}).
  \end{aligned}                                                 \tag{94}
$$

For $z$ expand $(1+j/u)^\gamma$ under the
geometric sum for $I_t/k_t$, using the
first two geometric moments. The remainder
after the quadratic term is bounded by a
constant times
$j^3(1+j)^{\max(\gamma-3,0)}u^{-3}$,
summable after discount. The first display
uses the integrals of $s$ and $s^2$ on the
unit interval. Hence the difference equals

$$
      \delta\left(\frac{\gamma T}{u}
          -\frac{c}{2r}u^{-\lambda}\right)
          +o(u^{-1}+u^{-\lambda}),
$$

giving the table. At $\lambda=1,c=2r\gamma T$,
the second-order coefficient from (94) is

$$
   \frac{\delta\gamma T^2}{6}
       \left[\gamma\big(1+\delta+(4+\delta)r\big)
                    -3(1+\delta)\right] .                      \tag{95}
$$

In detail the contributions are the $u^{-2}$
term of $z$, $\delta(r-1)c^2/(4r^2)$ from
$-\delta e_t/2$, and
$-(r-2)(1-T^{-2})c^2/(24r^2)$ from curvature.
Thus a positive bracket gives amendment,
a negative one withholding. When even this
coefficient vanishes the exact comparison
(92) remains available. No classification
of that higher-order tie is needed for
the strict regions.

For a fixed batch of size $c$ set
$\lambda=\gamma r$. At the critical
productivity, faster independent growth
$\gamma r>1$ then gives continuing strict
revision with a stable composite, while
slower growth $\gamma r<1$ gives eventual
refusal. At $\gamma r=1$ the batch size
itself can select between refusal and
continued dilution with fading old shares.
The return to a future interest increases
when the line it uses is growing. A large
present batch can at the same time have
too high a private alternative use to be
bought with those continuing claims.
