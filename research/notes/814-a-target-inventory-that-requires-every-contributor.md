# A target inventory that requires every contributor

[813](813-a-smooth-objective-of-lifetime-production.md)
does not cover complete satiation at the
terminal stock. One might try to specify the
desired inventory once and for all and let
the holder choose how to obtain it. There
are two obstacles. Another production path
could give the same inventory, and a supplier
could withhold while still counting on the
holder to produce its color. Here is a way
to address both.

## An expanding set of available goods

In the ordinary active market of 792, let
$p_0$ be blue. Label the new colors in their
known order $1,2,\ldots$, color $n$ arriving
at date $n-1$. Assume each can first be made
on its arrival date, **even if the supplier
withholds**, and forever thereafter. Earlier
manufacture is impossible. A design released
by an independent registry on a known date
is an example. The operative attachment still
requires its own supplier's consent and costs
$h$. The ordering of designs, common public
observation, inability to manufacture any
early, constant opportunity schedule and
initial knowledge of the sequence are material
restrictions. The new terminal ranking below
depends only on quantities in a discounted
inventory $Y$ as in (66). It uses neither
the contribution record nor a record of past
proposals, nor time-varying product weights
in the objective itself.

Let $a,b$ be (6) at the high strict root.
Define the fixed list of positive numbers
$d_0=1$, $d_i=b/a^i$ for $i>0$, and
$d^{(n)}$ its truncation through $n$.
Write $p_n$ for the prescribed direction
after $n$ successive changes in (7). Then

$$
             d^{(n)}=a^{-n}p_n,\qquad
             \|d^{(n)}\|=a^{-n}.                               \tag{68}
$$

Thus a finite truncation of one list
generates precisely the rotating direction
on the growing feasible sets. The infinite
list is **not** a square summable gradient.
Fix $\xi<a$. This includes $\xi=\delta$
at a separated upper active root.
The target $Y^*$ is the aggregate of
$x_{n-1}^*=R p_n$ on all dates. It has
strictly positive blue component
$Ra/(1-\xi a)$, and for every $i\ge1$
its $i$ component is $R b\xi^{i-1}/(1-\xi a)$.

On every physical history, whether suppliers
are optimizing or making gifts,

$$
     \sum_{i\ge0} d_i Y_i
         \ \le\ \sum_{n\ge1}\xi^{n-1} R a^{-n}<\infty .         \tag{69}
$$

This follows date by date by (68) and
nonnegativity. Equality requires precisely
$x_{n-1}^*$ at every date. That path requires
every tool, and $Y^*$ attains the right side.
Hence $Y\ge Y^*$ coordinatewise is physically
possible **only on that path**. The fixed list
alone used as an unsaturated linear criterion
would not solve the incentive problem. After
a missed contribution such a holder could
still want to use every remaining input for
the same sequence of directions. The supplier
might prefer keeping its own tool to a very
small difference in service.

## An exact completion objective

Consider first the single criterion
$\mathbf1_{\{Y\ge Y^*\}}$ plus the usual
private depot income. It is nondecreasing
in inventory. After installation it can
be kept forever on the prescribed path.
Give the following strategies in the enlarged
game with this one target, the static goals,
current orders, and the pure input-release
protocol. The record of committed deliveries
and actual inventories is public. The criterion
is available from the first agreement on,
using the **same** lifetime inventory including
any accrued production. A session can verify
the indexed formula, shelf labels already
open and current inventory. These are short
idealized arithmetic checks as in 789.
An exact threshold with unboundedly fine
distinctions is a strong premise.

* On a prefix still meeting the physical
  equalities, ask for the input with the
  target criterion unchanged. With it,
  maximizing completion probability gives
  the next required assignment. Completion
  then has probability one. On the very
  first departure from this path completion
  is physically impossible by (69), even
  after any changes or agreements. In particular
  at a refusal by the current supplier this
  is known **before** assigning the remaining
  radius.
* On such a failed prefix while holding
  the completion criterion choose blue
  alone forever, including on the current
  line when free. Propose no further releases
  and give no gifts. This is optimal since
  the common score is now constant, the
  depot is safe and no extra private gains
  are available through trade or fighting.
  Honor any current order. This continuation
  deliberately uses indifference after
  failure.
* So each supplier while still on path
  expects (51) on approval and zero on
  withholding, and releases on the specified
  tie. Use actual continuations to evaluate
  every other proposal. Under a static goal
  use the maximizers of 791, except for a
  founder choosing the completion goal at
  the first agreement. At a free conversion
  under the completion goal with a feasible
  successful prefix, the target path maximizes.
  Otherwise the failed prescription applies.

These are public best responses, even allowing
random current contracts that cannot improve
on certainty of success. The static projection
bound still applies to every alternative,
so the founder can genuinely adopt the
completion criterion on the first release
and attain $K$. Compare the target history
and a common history with more immediate blue
instead of the new color but the same later
deliveries. The founder strictly prefers
the latter and completion strictly prefers
the former. All the future production changes
are now **behavior** under an unchanged goal.
Every old design remains usable. No controller
values an act of agreeing for its own sake.
The indifference on failure and the discontinuity
of an exact completion objective motivate
a test with smooth benefits.
