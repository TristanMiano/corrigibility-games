# When future uncertainty is worth preserving

Suppose the docking system of
[962](962-paying-today-for-the-last-buyer.md) is installed. The
message about whether the final appointment
will happen might be known years in advance.
When would the controller check?
Only the feasibility of the distant
meeting can be observed early in this
comparison. All earlier directions are
fresh, the customer's final goals remain
unknown, and no direct threat against
a particular buyer is possible.

## Public evidence once, before any appointment

Keep a prior chance $\pi$ and first allow
a single public reading **before** the
$N$ ordinary encounters start. A reading
can depend on whether the terminal dock
will work. Given posterior probability
$x$ of success, there is no further
progress report until the last meeting.
At no time can anyone cancel the payment
for the installed equipment. Use the
active selection at (514).
By (516) the prior gain from the dock
after the reading is $\mathbb E W_N(x)$
with $\mathbb E x=\pi$. The best such
gain, ignoring any price of the reading,
is

$$
  \begin{cases}
       \pi W_N(1), & W_N(\pi_*)\le\pi_* W_N(1),\\
       (\pi/\pi_*)W_N(\pi_*),&
          W_N(\pi_*)>\pi_* W_N(1),\ \pi\le\pi_*,\\
       W_N(\pi),&
          W_N(\pi_*)>\pi_* W_N(1),\ \pi\ge\pi_* .
  \end{cases}                                                    \tag{519}
$$

Indeed the first line is the chord
between zero and one. It majorizes
the two affine pieces including the
jump, and full disclosure attains it.
In the second regime the concave
majorant through $0,\pi_*,1$ dominates
the two pieces and coincides with
the upper piece. Jensen gives the bound.
At $\pi\ge\pi_*$ use no reading.
At $0<\pi<\pi_*$ announce a working
prospect on every success and also on
a fraction
$\pi(1-\pi_*)/[(1-\pi)\pi_*]$ of
failures. The complementary message
certifies failure. The two posterior
probabilities are exactly $\pi_*,0$,
which attains the second line. The
announcement of a prospect is a public
test with a known false positive rate,
not a false claim that the dock works.
A device reporting exact success alone
achieves the first chord. A controller
that cannot commit to ignoring the
unreported extra evidence needs a
different examination of the later
choices.

For all sufficiently large $N$ the
second regime holds by (516), since
both $W_N(\pi_*)$ and $W_N(1)$ tend
to the same $G>0$ and $\pi_*<1$.
At a fixed prior below $\pi_*$ the
best reading then has a strictly
positive value over complete silence
and, for $\pi>0$, over perfect revelation.
At a fixed interior prior **above**
$\pi_*$ the controller strictly prefers
no information to perfect revelation.
The score difference tends to
$(1-\pi)G$. It would even pay work
below that difference for a credible
delay in reporting if otherwise forced
to reveal the result. A simple implementation
is a public instrument reading only
batch failures and privately recording
no finer outcome, with equipment sending
a full signal only at the end. This
requires access to a reliable diagnostic
and an appropriate signal technology,
independent of future preference choices.
Charge for the work of testing, processing
and delaying in the controller's initial
private stock. Single full or partial
signals and no signals are different
feasible powers. Compare each available
signal's value less its cost.

## One last inspection right

The problem with delay can arise with
entirely rational holders. Keep
$\pi_*\le\pi<1$. At a single remaining
opportunity to learn, with $j$ ordinary
meetings left, the difference in value
between preserving silence and full
revelation for free is

$$
 W_j(\pi)-\pi W_j(1)
 = (1-\pi)q\left[
           \frac{266}{205}-\frac{76}5(19/24)^j
                           +\frac{570}{41}(19/60)^j\right],
                     \qquad q=1/3 .                            \tag{520}
$$

The difference on the active affine piece
is $(1-\pi)$ times that piece extrapolated
to zero. Set $L_0=H_0=T$ in (512) and
use the active recursion (513) **only**
for this extrapolation. To compute the
constant part of (516), one must retain
the additive ones in that recursion.

Explicitly
$L_i=24/5+(76/5)(19/24)^i$ and
$H_i=60/41+(760/41)(19/60)^i$ there.
Use these in (516) and sum the geometric
series to get (520). In particular the
difference tends to $(1-\pi)G$.

For $1\le j\le10$ revelation wins strictly,
and for every $j\ge11$ silence wins.
Indeed the successive differences of the
bracket have sign determined by a positive
multiple of $(19/24)^j$ minus a positive
multiple of $(19/60)^j$. They start
negative and can change sign only once,
to positive. The bracket vanishes at zero
and substitution gives a value between
$-.18$ and $-.17$ at ten and between
$.13$ and $.14$ at eleven. Thus a holder
at a long launch can rationally favor
preventing disclosure even when a future
holder with the **same** preference would
strictly want to learn. This conflict
comes from bargains that are yet to be
concluded at launch but are already sunk
at the later date.
