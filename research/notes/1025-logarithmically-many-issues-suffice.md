# Logarithmically many issues suffice

[1024](1024-how-many-issues-can-hide-the-next-change.md)
rules out recurring changes at spacing $h\ge c B\sqrt T$,
for fixed $c>0$, unless $d=\Omega(\log T)$.
Indeed $(c\sqrt T)^{d+1}\le59\cdot21^d T^{d/2}$
would require $\sqrt T\le(59/c)(21/c)^d$.
Here is the matching constructive order. Compare
[959](959-the-patience-order-can-be-attained.md), which used
a separate division for every position.

## Coupled cycles

Keep the polygon, customers, orders, prices, resources and
patience of (503) with large even $n$, $T=n^2$, $R=n/100$.
Replace the district indicators by $s$ pairs of signed issues.
With integers $1\le f_i<n$ use the goals

$$
  w_j=\left(v_j^n,\frac{R}{\sqrt s}
     \left(\cos(2\pi f_i j/n),\sin(2\pi f_i j/n)\right)_{i=1}^s\right).
                                                                   \tag{704}
$$

These are independent products but a single permitted selector.
Periodic redistribution across districts at different rates
is one possible program. This is an engineered restriction on
goals, with the same rotation symmetry and constant private
returns as in 957. Actual customers buy influence only on the
first two issues, though all outputs remain consequential.
We are varying the installed table, without assuming that
someone would choose to restrict a fully independent designer
to it. See [960](960-would-the-agent-pay-to-keep-unwanted-reversals.md)
for both directions of that separate incentive comparison.

Put $\mu_f=1-\cos(2\pi f/n)$ and $\lambda_n=\mu_1$.
Under the proposed transition to each adjacent index with
probability $q/2$, every pair in (704) has service multiplier
$(1-\delta+\delta q\mu_f)^{-1}$ by direct averaging of
the two rotations. Thus the extra term beyond $1/2$ in
the neighboring projection threshold is

$$
       \frac{R^2}{s}\sum_{i=1}^s
        \frac{\mu_{f_i}(1-\delta+\delta q\lambda_n)}
             {1-\delta+\delta q\mu_{f_i}}.                     \tag{705}
$$

By the very same summand bounds as (505)–(506) this is
nonincreasing and below $.01$ for $q\ge1/6$. All nonneighbors
lose already on the first pair, with no improvement possible
on any other pair. Hence the argument following (497) produces
a strict solution with revision frequency $q\ge1/6$ at any
$.64<B<.69$ excluding the finite tie set. The distinct settings
each recur almost surely. This works for **every** choice of
frequencies. It remains to choose them for separation.

## Few issues for large spacing

Choose $s=\lceil8\log n\rceil$. Temporarily draw the $f_i$
independently uniformly from $1,\ldots,n-1$. For any displacement
$0<l<n$ the variables $Z_i=\cos(2\pi f_i l/n)$ have mean
$-1/(n-1)$ by geometric summation, including when $l$ and
$n$ have common factors. By interpolation at $-1,1$,
$\mathbb E e^{aZ_i}\le\cosh a\le e^{a^2/2}$ for $a>0$
(the second inequality follows termwise). Thus

$$
      \Pr\left(\sum Z_i\ge s/2\right)
          \le e^{-s/8}\quad\text{by taking }a=1/2.              \tag{706}
$$

Sum over $n-1$ displacements to get a probability strictly
below one. Fix any successful list. The distance squared
on the last $2s$ coordinates alone is
$2R^2(1-\sum Z_i/s)>R^2$ for every displacement.
The nearest index also gives $h\le\sqrt{1+4R^2}$.
This proves $h/B=\Theta(\sqrt T)$ with only $2+2s$ issues.
The randomness here is only an existence proof for a finite
table. An exhaustive search with enough computation would find
one by strict comparisons, and at any fixed instance the strict
incentives and a spacing margin survive accurate finite
implementation as in 957.

## A fixed number of issues

Instead fix $s\ge1$, use $n=k^{s+1}$ with $k$ large even
and take $f_i=k^i$ for $1\le i\le s$. For $0<l<n$ divisible
by $k^s$, the first pair gives distance at least
$2k^s/\pi$ by the sine bounds in 957. Otherwise take
$t<s$ maximal with $k^t$ dividing $l$. The frequency
$k^{s-t}$ then gives distance at least
$2R\sin(\pi/k)/\sqrt s\ge4R/(k\sqrt s)$.
Consequently

$$
             h/B=\Omega_s(T^{s/(2s+2)})\qquad(d=2s+2).        \tag{707}
$$

This exponent is below (699) for each such fixed $d$.
The optimal fixed-dimensional exponent remains open.
In both constructions, taking the size sufficiently large
also gives a strict frozen solution by the midpoint test of
956 with frozen forecasts.
These separations buy a **possibility** of strict ongoing sales
beside strict retention. They do not select one. Storage, work
stocks and the resolution needed to keep the incentives strict
can grow, even in the comparison at fixed issue count.
