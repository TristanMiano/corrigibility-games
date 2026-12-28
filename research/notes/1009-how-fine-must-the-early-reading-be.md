# How fine must the early reading be?

The two instruments in
[1008](1008-the-price-of-forward-information-about-patience.md)
were all or nothing. Here **every** early reading
constrains the possible rate to an interval strictly
below the upper endpoint, with infinitely many
different readings. For sufficiently rapid gains
in resolution the controller can still wander.
For slower gains a deterministic opposite limit
survives. This test does not need a forecast
spanning all possible rates at any single meeting.

## Quantized near the upper endpoint

Keep the constant $0<\mu<1$ and the independent
perpendicular marks of 1008. Take
$X=\log(\rho/r)$ on $(0,1]$ with distribution
$\Pr(X\le x)=x^\alpha$, $\alpha>0$. For a
fixed $p>0$ reveal only
$$
          j=\lfloor X^{-\alpha p}\rfloor .
                                                                  \tag{655}
$$
The lower and upper shortfalls in the cell are
$l_j=(j+1)^{-1/(\alpha p)}$ and
$h_j=j^{-1/(\alpha p)}$. Let $w_j=h_j-l_j$.
At small $x$ in the cell,
$$
          w_j\sim x^{1+\alpha p}/(\alpha p)                    \tag{656}
$$
uniformly by the mean value theorem. Cell boundary
events have zero probability. The conditional density
of $X$ inside any cell is comparable to $1/w_j$
with constants depending only on $\alpha,p$,
and the ratio converges uniformly to one as
$j\to\infty$. This follows from the power
density and $h_j/l_j\to1$.

This models a sensor that measures order of
duration in units of rarity. The reciprocal
probability $X^{-\alpha}$ of encountering a
partner this close or closer to maximal duration
is itself a natural scale for the largest records
of an archive. The instrument uses equal intervals
of a power of that scale. Unbounded readings,
public knowledge of the distribution and language
for the conditional moments are substantive
capability assumptions. Finitely many ordinary
bins including the endpoint are considered below.
As in 1008 the service and actual acceptance
incentives arise from (640). The instrument
can be bought for the strictly positive value
(654) relative to ignorance, at every date.
For now it is the only available early measurement.

## A comparison tight in the resolution exponent

The following hold almost surely.

* If $0<p<1$ the normalized priorities converge
  to $G(-e)$.
* If $p>1$ the limiting set is exactly the
  sphere of upper-rate profiles with direction
  perpendicular to $e$. Each late priority is
  at vanishing distance from the corresponding
  one under exact advance knowledge of $r$
  on the same path.

To prove the first result, use base date $T=2^m$,
$n=T^{\alpha/(\alpha+1)}$, $a=T^{1/(\alpha+1)}$.
Localize *realized* leaders for all $s\in[T,2T]$
as in (625) with $R=m$. The candidate count
is polynomial in $m$. Almost surely on all
late blocks every such candidate has
$$
             X_i\ge 1/(a m^B),\qquad
             X_i-l_{j_i}\ge w_{j_i}/m^B                         \tag{657}
$$
for sufficiently large fixed $B$. The first
failure has probability $O(m^{1-B\alpha})$
by counting all indices through $C m n$.
For the second, a cell with a candidate must
have $l_j\le C m/a$, hence $h_j\le C' m/a$.
The probability an index falls in these cells
and is too close to a lower edge is at most
$C''(m/a)^\alpha m^{-B}$ by the cell density
bound. Multiply by $C m n$ and sum over $m$.
This proves (657) without conditioning on
actually being the leader.

For a realized leader $i$ at $s$, its own
conditional forecast magnitude on $e$ at this
date, divided by $\mu$ and its realized raw
magnitude $r_i^{s-i}$, is
$$
    \mathbb E[\exp((s-i)(X_i-X'))\mid j_i,X_i]
       \ \ge\ c m^{-B}
           \exp((s-i) w_{j_i}/(2m^B)),                         \tag{658}
$$
where $X'$ is drawn independently from the
same cell. Use the lower subinterval of
relative length $1/(2m^B)$. Since $s-i\ge T/2$,
(656)–(657) show that the exponent exceeds
a constant times $a^{\alpha(1-p)}$ divided by
a fixed power of $m$. The ratio beats every
power of $T$ uniformly. The sum of all
positive forecast magnitudes therefore dominates
**every realized term together**, including
the actual perpendicular component and founder.
The forecast has negative sign in the post-sale
profile and approaches the common geometric
shape after normalization. Indeed its current
magnitude grows at exponential rate $\rho$
by (658) and (386), with the upper bound
$(s+1)\rho^s$. Contributions from rates below
$\rho-\epsilon$ even inside partial cells
are at most $(s+1)\max(1,\rho-\epsilon)^s$
before multiplying by $\mu$. Tilt by the
current contributions and use the same
dominated convergence for delays as in 1005.

For $p>1$ enlarge the candidate rectangle (625)
by a fixed constant factor so it contains
**all indices** with a possible rate in their
cell having loss at most $R n$. This works
since $h_j/l_j$ is bounded uniformly, and
any such point satisfies the two deterministic
localization bounds. Outside, the sum of
actual and forecast contributions in (382)
is exponentially small relative to the leading
unit at every date in the block. Inside, each
realized $X_i$ is at most $C m/a$, giving
$$
      (2T+1)w_{j_i}
        \le C' m^{1+\alpha p} a^{\alpha(1-p)}=o(1).             \tag{659}
$$
Hence the conditional expectation differs from
the realized coefficient in relative value by
$O(Tw_{j_i})$ at the current date. For the full
norm, factor out $r_i^{s-i}$ and use the same
bound plus
$w_{j_i}\sum_{k\ge0}k(\delta\rho)^k$ times
a fixed constant for the difference at later
delays. The enlarged count is still polynomial
in $m$ by 998. Thus the total residual along
$e$ is smaller than the largest raw magnitude
times **every** inverse power of $m$. The
perpendicular sum is precisely that under
full rate revelation. Its norm is at least
the largest magnitude times some fixed inverse
power of $m$ by 998 and $\sqrt{1-\mu^2}>0$.
This proves the pathwise comparison, also
before each individual amendment, since
they have bounded size.

If instead there are finitely many interval
bins, the top cell has positive probability
and conditional moment asymptotic to
$a_s/\Pr(\text{top cell})$ as delay $s$ grows,
where $a_s=\mathbb E r^s$. Almost surely
at least one early appointment has this
reading. Its forecast alone eventually
dominates the realized sum by (646).
All forecasts enter along the negative axis
and the same shape argument proves convergence
to $G(-e)$. Thus taking limits in instrument
resolution and in the number of operating
dates need not commute.
