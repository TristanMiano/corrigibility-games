# Why the last inspection can force the first

In [963](963-when-future-uncertainty-is-worth-preserving.md) a single right to
learn the final connection status was
worth exercising when ten or fewer
ordinary meetings remained. What if
learning is an option **every** date?
Why would that lead the founder to
purchase a restriction on evidence,
and can it withstand the wish to
renegotiate later?

## The backward incentive

Keep a fixed prior $0<\pi<1$ and let
each holder before learning the current
demand decide whether to buy a public
exact diagnostic, until it has been used
once. The reading reveals working or
failed connection and is permanently
observable. There is no option to
learn secretly before setting a public
bargaining strategy. Take a fixed
diagnostic fee $d\ge0$ in private
product, paid only on exercise. Initially
no restriction can be purchased. If
$$
         d<\frac{\delta}{3}
                   \min\{14\pi/205,\ (1-\pi)T/3\},              \tag{521}
$$
then every uninformed holder strictly
prefers to read **immediately**, with
any positive number of ordinary meetings
left. This includes the founder with
arbitrarily many future customers.
Yet for $N\ge11$ and $\pi>\pi_*$,
the same founder strictly prefers
a commitment to prevent all reading
to this outcome, even at $d=0$.

For proof, consider one appointment
where declining to inspect will be
followed by inspection next date, or
by immediate independent resolution
at the terminal dock if this was the
last ordinary engagement. Let $L,H$
denote the next service multipliers
under known working status, indexed
by how many meetings are then left.
Under known failure they are $T,T$.
By (512)–(513) under success $L\ge24/5$,
$H\le60/41$. Thus on either of the
two favorable ordinary demands the
service comparison before discount is
$$
       A=L/6-H/2\ge14/205>0
$$
on success, and $-T/3$ on failure.
Every other demand wants only an order
at either status. If the status is
unknown through this appointment
the holder instead faces the average
of the two service vectors from every
position. Future private values are
constant across positions conditional
on each status as in 961, so the same
mixture applies. Conditional on a
favorable edge request it can take the
positive part of the mean comparison.
It cannot condition the installed goal
on the subsequent diagnosis. The gain
from reading before bargaining rather
than leaving that choice to the next
date, gross of diagnostic expenses, is
exactly
$$
       \delta q\{\pi A-[\pi A-(1-\pi)T/3]_+\}
             =\delta q\min(\pi A,(1-\pi)T/3),\quad q=1/3 .     \tag{522}
$$
The common value of the future option
from retention enters both comparisons
with the same expectation, since in both
cases the status is revealed before the
next agreement. At the last ordinary
date the extra private cost is $d$.
At any earlier date, given later exercise,
it is $(1-\delta)d$. This proves strict
exercise by (521) and backward induction.
Free personal reviews and actual withdrawal
still satisfy (236), conditional on the
observed evidence. The inspection benefit
does not depend on the entering vertex.
Changing the vertex to make a different
diagnostic choice therefore provides no
additional leverage. The launch comparison
with a binding delay is (520), plus the
expense saved.

## How much authority must the founder buy?

Take free inspection $d=0$, a fixed
$\pi>\pi_*$ below one, and $N\ge11$.
Before the first inspection opportunity
the founder can purchase a **deterministic**
list of dates on which to disconnect
the diagnostic input, at price $f>0$
per date, from its own private reserves.
For example it can send a dated series
of sealed receiving modules, omitting
the live long-distance diagnostic channel
on selected units and paying for the
tamper controls. It must leave current
local communications, operative goal
inspection and ordinary proposals intact.
Power over one date cannot disturb
service on others. Assume the list is
public, no cheaper leak is available,
each disabled channel would be too
expensive to restore, and no appointment
can be moved to another date. Allow
**every** choice of dates. Use the
symmetric equilibrium for later exercise
which decides to read or defer solely
by dates and public status. Any inspection
resolves the uncertainty once and for all.

Then there is a strict threshold between
buying the last ten disconnections and
buying none. With the bracketed expression
of (520) times $q$ denoted by $D(j)$,
the threshold is
$$
                         10 f=(1-\pi)D(N).                      \tag{523}
$$

Below this price disconnect the **last ten
ordinary** sites. All the earlier personal
choices then decline the available evidence
voluntarily. Above the price buy nothing
and inspect immediately. On equality
either option can be selected. We prove
that allowing arbitrary lists of dates
does not improve on these choices.

Consider a policy under which an
uninformed holder at a site with $j$
ordinary meetings remaining knows for
certain that if it does not learn now,
status will first be revealed after
$m$ ordinary meetings, $1\le m\le j$.
This includes $m=j$ at the final dock.
The next $m$ sites without evidence
face at their end the **mixture** of
the success forecast with $j-m$
ordinary meetings left and the failed
forecast $(T,T)$. The resulting first
multiplier is at least $24/5$. The
same recursion and invariant inequalities
as in (513) therefore give either
active choices throughout those $m$
sites or inactivity throughout, apart
from the first possible tie in backward
induction. Use the active continuation
on such an equality, preserving the
selection in 961.

If inactive, the prior value of waiting
those $m$ steps is strictly less than
that of revealing now. Earlier orders
alone forgo a strictly positive
continuation gain on the success branch.
The baseline current-order payoffs and
expected continuation at the end of
the interval are identical in both
calculations. More explicitly the value
difference is minus $\pi$ times the
sum of the success-branch increments
$\delta q A$ discounted to the opening,
where $A$ is from (522) at each of
the $m$ appointments. No analogous
increments are earned on failure.

If active, the value difference between
delaying and disclosing immediately is
**exactly** $(1-\pi)D(m)$. Indeed over
those $m$ sites both multipliers under
delayed disclosure iterate (513) with
$q=1/3$. Their inputs are the mixture
of the known-success multipliers and
$(T,T)$. By affinity the difference of
expected gains from immediate disclosure
comes only from extrapolating that active
policy from the two failed multipliers,
as in (520). At the end of the $m$ dates
the expected value is the same in the
two calculations by symmetry over
vertices and full revelation there.
Thus the calculation uses $m$ in place
of $j$ and no parameter of the remaining
**success** forecasts appears.

Now unblocked dates separated by at
most ten steps will all exercise if
the last such date exercises, by the
strict negative sign of $D(m)$ through
ten. With fewer than ten blocked
dates, the last available site is
within ten appointments of the terminal
dock, hence exercises. Iterating this
argument back, the first available site
already exercises. Any initial forced
delay of at most nine dates is itself
strictly worse for the founder than
immediate disclosure, before the expense.
With ten or more blocked dates, the
largest possible gross benefit is the
value of a delay of $N$ appointments:
$D(m)\le D(N)$ for $m\le N$ by (520)
and its successive differences. This
also bounds the case that all dates
are blocked. Blocking only the last
ten attains it. At eleven dates remaining
the available holder prefers waiting for
the final resolution by (520), and the
same argument applies at every earlier
date by induction. This proves (523).
Among policies producing full silence,
with positive price the cheapest uses
precisely those ten disabling decisions:
leaving any one of the last ten available
would give a strictly profitable last
inspection.

The restriction enables voluntary
amendments. With immediate inspection
they occur at rate $1/3$ in expectation
on success and zero on failure during
the ordinary appointments. With the
chosen delay they occur at rate $1/3$
whatever the eventual outcome of the
dock. The first ten sites to protect are
precisely the sites **most distant from
the owner paying for protection**, even
if the direct production at each has
arbitrarily little present value.
