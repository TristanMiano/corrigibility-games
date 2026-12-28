# The best use of evidence throughout the market

An early controller in [964](964-why-the-last-inspection-can-force-the-first.md)
buys a restraint on learning information.
Could a more capable designer improve by
giving out partial or probabilistic signals
on many intermediate dates? In the long
schedule at high prior success probability
the value with no early evidence is already
an upper bound. There is a convenient
proof by examining **all** subsets of the
earlier opportunities, even subsets no
agents would actually be willing to choose.

## What can be influenced?

Use 961 with $N$ ordinary meetings,
and let a prearranged public diagnostic
system produce arbitrary successive
signals about the final dock's binary
status. Apart from that status and
the history of diagnostic information
and independent randomization, nothing
affects the signal process. No signal
foretells a preference or demand or
depends on a setting chosen by the
controller. In particular the same
public evidence arrives after withdrawal.
Allow the controller to buy such a
schedule before departure. Keep the
current order and price choices of
(235), with no commitment changing
the independent choice on refusal.
To allow even stronger control, the
schedule may enable or disable the
two favorable amendments for an entire
ordinary site according to the diagnostic
history, with access otherwise as in 961.
The seller cannot separately mandate a
nonmaximizing adjustment or make approval
conditional on a future dock status.
This question concerns the value of
information and review restrictions
under the specified market rights.
An unrestricted authority to deliver
an arbitrary product schedule needs
another argument.

With symmetric choice on a tie, every
ordinary appointment either has both
favorable moves or neither, with $q=1/3$
or $0$. This follows by backward induction
on the signal tree from (512)–(513).
Before updating each multiplier, average
its next value according to the conditional
law of the next evidence. The increment
in (516) is linear in the two averaged
future multipliers conditional on the
choice of $q$. At every vertex the net
private receipt forecast is independent
of the vertex by rotation and reflection.
The choice of $q$ is independent of the
current label and direction. If a tied
decision is randomized symmetrically it
can use an independent coin before
the visitor. The same argument applies
to probabilities of availability set
in advance. For continuous signal laws
use conditional expectations.

Thus to compute the initial gain we
can average a deterministic calculation
over the **realized paths of signals and
dock status**. Use the actual resulting
schedule of active opportunities on each
path. On that path run (512) at the
realized dock status and (513)–(516)
with the actual successive choices of
$q$. To verify, iterate expectation
of the two affine recursions and of the
premium sum one step at a time. Each
activation indicator is known before
taking the corresponding expectation
of the next multipliers. This is an
identity for the expected gain. It
does not use foreknowledge of later
signals to calculate the actual price
charged at an earlier offer.

## A bound on every activation schedule

Keep the final status fixed at zero or
one, and suppress the common terminal
term $\delta^N\pi D_0$ in expectation.
Use forward time $t=0,\ldots,N-1$
in this proof. Write $l_t,h_t$ for
current multipliers including the
$t$th site, $l_N,h_N$ for the input
from (512) with known status. At an
active step the factors on future
multipliers before discount are
$A=5/6$ and $B=1/3$ respectively.
Otherwise both factors are one. In
all cases $l_t\ge h_t\ge1$.

The sum of the ordinary premiums along
this path is
$$
   \sum_{t=0}^{N-1}\delta^{t+1}
      q_t(l_{t+1}/6-h_{t+1}/2)
          = C+\frac{h_0}4-\frac{l_0}3,                         \tag{524}
$$
where $C$ depends on horizon and status
but not on the active dates. Indeed
$\delta q_t l_{t+1}/6=
 (1+\delta l_{t+1}-l_t)/3$, and similarly
$\delta q_t h_{t+1}/2=
 (1+\delta h_{t+1}-h_t)/4$. Telescope.
Consequently adding an activation at
$t$ with $k$ earlier activations changes
the score by
$$
           \delta^{t+1}
              ( A^k l_{t+1}/18-B^k h_{t+1}/6 ).                \tag{525}
$$
This includes the effect on all earlier
negotiations, not only the utilities
of the parties at $t$.

On a successful terminal path all
activation dates maximize the sum
strictly. Fill any gaps starting from
the end: success followed backward
through an active suffix has
$l_{t+1}>3 h_{t+1}$ by 961. Thus (525)
is positive regardless of the prior
activations.

On failure the maximum sum is exactly
$$
                        \max\{0,D(N)\},                        \tag{526}
$$
with $D$ from 964. Here is a direct
proof covering all possible patterns
of intermittent market access.

1. After two activations no further
   date is optimally omitted: $(A/B)^2>3$
   and $l\ge h$. This holds even without
   knowing the future pattern.
2. With one earlier activation and at
   least one consecutive active date at
   the end immediately following the date
   in question, it pays to fill that date
   too. More precisely any nonempty fully
   active suffix starting from the end
   gives $l>(6/5)h$. After one such date
   on failure one has
   $l=1+\delta A T$, $h=1+\delta B T$,
   giving the claim by substitution.
   If the inequality holds, it is preserved
   since $1+\delta A l-(6/5)(1+\delta B h)
       >-1/5+(6/5)\delta(A-B)h>0$.
   Apply (525) with $k=1$. Thus in an
   optimum with at least two activations,
   the dates from the first one through
   the last appointment form an unbroken
   active suffix. First use part 1 after
   the second activation, then fill the
   gap between the first and second from
   the right.
3. A lone activation on failure strictly
   loses against none since the terminal
   multipliers and all following passive
   multipliers equal $T,T$. A suffix of
   $j$ active appointments contributes
   $\delta^{N-j}D(j)$ by (520)'s
   extrapolation. This is negative
   through ten. Once positive it is
   increasing in $j$, even before the
   discount correction. The best choice
   is therefore to activate throughout
   if $N\ge11$, and to remain inactive
   otherwise.

This proves (526), including strict
optimality of the indicated schedule
on each status path. In particular with
$N\ge11$ and $\pi>\pi_*$ no successive
disclosure arrangement in this class
can beat a credible silent instrument.
The same **fully active** schedule
maximizes the earlier score on both
branches of the path calculation and
is actually available by 961. This
remains an expectation bound with
rational pricing on the given signal
tree. It does not make the activating
choice credible under known failure.
With $N\le10$ the best schedule on the
two paths instead differs. Full revelation
attains that bound for every prior.
Thus a longer market can select for or
against the purchase of information,
holding the distribution of final demand
and the tested products fixed.
