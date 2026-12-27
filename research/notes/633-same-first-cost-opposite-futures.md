# Same first cost, opposite futures

Here is a class satisfying the implementation test in
[631](631-how-much-should-the-successor-resist.md).
All owners can choose $0\le w\le3$, $0\le l\le1$.
Use $M=1$, (7) with $p=.72$, and
$0<\beta\le .9$. Every worker is able to search
the entire region. It need not want to. First
take $d=1$, then allow an ordinary assignment
for $d=.42$.

## Optimizing the ongoing rate for every $l$

On the positive survey part write $y=1-t$,
$t_0=1-\sqrt{.22/.72}$, and

$$
 r(t)=.14+.86t,\qquad
 q(t)=
 \begin{cases}
  y &0\le t\le.40,\\
  y(.36y^2-.11)/.0196 &.40<t<t_0 .
 \end{cases}                                                     \tag{64}
$$

Here $r(t)=B(t)/q(t)$ is product per job, not
the release cost. Maximize $q(t)(r(t)-l)$
against the value zero of no survey. Up to .40
the derivative is $.72-1.72t+l>0$.
For $.40<t<t_0$ set

$$
  \theta(t)=\frac{q(t)}{-q'(t)}
        =\frac{y(.36y^2-.11)}{1.08y^2-.11},\qquad
  \psi(t)=r(t)-.86\theta(t).                                    \tag{65}
$$

The derivative of the objective is
$(-q')(l-\psi(t))$. The function $\theta$
decreases, since $1/\theta=1/y+
.72y/(.36y^2-.11)$ increases as $y$ decreases.
Consequently $\psi$ increases strictly from
$\psi(.40+)\in(.4477,.4478)$ to
$r(t_0)\in(.5246,.5247)$. Thus

| Continuing charge | Chosen effective standard | Actual repeated change rate |
| --- | --- | --- |
| $0\le l\le\psi(.40+)$ | .40 | .60 |
| $\psi(.40+)<l<r(t_0)$ | $\psi^{-1}(l)$ | $q(\psi^{-1}(l))$ decreasing to zero |
| $l\ge r(t_0)$ | Choose an ordinary target with $w_o>1$ | Zero, no further survey |

For the second row $r(t_l)>l$ by (65). In the
last row $r(t)<l$ on every positive-rate job,
including when $l=r(t_0)$. These comparisons
also prove the continuing cutoff in (61)
directly.

Can the owners implement this entire schedule?
The positive upper bound on $w_l$ in (58) is
$1+9(.4)(.6)$ by a crude separate bound on
each factor, so we sharpen it. In the first
row $w_l$ is at most $.40+9(.4)(.6)=2.56$.
In the second it is below $t_l$ when $l>t_l$,
as it is throughout that row. For the lower
bound, when $.40\le t_l\le.41$ we have
$l\le\psi(.41)<.464$, $q\le.60$ and
$w_l\ge .4-9(.064)(.6)>0$.
For $.41<t_l<t_0$ we have $q<.462$ and
$l-t_l<.14(1-t_l)<.084$. Hence
$w_l>.41-9(.084)(.462)>0$. The ordinary
endpoint fits as well. At $\beta=.9$ the
written cost on the next change falls from
2.56 at $l=0$ to .4 at $l=.4$, then below
.15 at the end of the first row. Throughout
that row the same fraction of new opportunities
leads to an actual change. The numerical
coefficient alone is a poor proxy for behavior.

## Three different futures at the same first charge

Use $\beta=.9$ and the same initial $w=.50$
in all three rows. The available clients and
equipment are the same.

| $l$ | Initial choice | Continuing result |
| --- | --- | --- |
| 0 | Immediately increase the first charge to 2.56 | .60 joint changes per season |
| .40 | Wait for a job, then adopt $(.40,.40)$ | .60 joint changes per season |
| .50 | Keep indefinitely | Zero search and no changes |

The first case is 629. For the middle row,
$b_l=.0504$, so $F_l(.40)=.40$ and
$F_l(t_0)=t_0+.4536>.50$. The solution for $T$
is between them. The opening loses by (62),
but a positive survey will eventually succeed.
For the third row $.43<t_l<.44$ by (65),
$b_l<.203(.5184-.5)$ and therefore
$w_{\rm stay}(l)<.448+9(.203)(.0184)<.50$.
Even though the owner would **like** a positive
rate after a change if one occurred, it retains
its inherited goal at every date. In particular
this gives an indefinitely resistant owner when
the first and subsequent charges are identical.

With $w=.10$ and $l=.55$, we get the reverse
decoupling. Here $b_l=0$, $F_l(t)=t-9a(t)$
and $F_l(.41)<.10<F_l(.42)$. The owner
does not pay at the opening. It gains more
than $.0266/(1-.9)=.266$ in expected current
utility from waiting for an agreement rather
than abstaining. This comes entirely from the
chance of one first change. The new goal
actively delivers to the client, then stays
in force. No later agreement ensues.
With the continuing cost the owner assigns,
even the best alternative positive-rate path
would have lower continuation value. The
possibility of a **voluntary end to further
changes** is compatible with wanting the
initial productive change.

## The same first appointment followed by ordinary cooperation

Let $d=.42$. An ordinary assignment can now
attract a survey in the future. Equation (64)
gives $q(d)\in(.3285,.3286)$ and
$a(d)\in(.02668,.02669)$. The genuine route
at $t=.40$ beats the assignment exactly below

$$
                  l_c=\frac{.2904-a(.42)}{.60}
                         \ \in\ (.4395,.4396) .                  \tag{66}
$$

Since $l_c<\psi(.40+)$, up through this point
the very same $t=.40$ is optimal even in the
larger problem with no cap at $d$. Above this
point *every* competing positive change rate
is strictly worse than ordinary direction by
the comparison at $l_c$ and its strictly positive
cost per change. Thus (66) is the actual
continuing cutoff. At the tie both fit.

Consider again $w=.10$, $l=.55$. Equations
(62)–(63) still induce waiting followed by a
first genuine agreement and selection of a
holder who keeps. Now $F_l(.35)<.10<F_l(.37)$.
A full survey is attracted for the first job
and the new holder uses the unchanged route
on more than .3285 of all subsequent seasons.
It need never accept another change to keep
cooperating. If it had instead started at
$w=.5$ with the same continuing charge, it
could already earn those ordinary returns
without making the first change at all.

Take a smaller continuing charge $.43$, which
still **exceeds** the ordinary expense $.42$.
Now $.2904-.43(.60)=.0324>a(d)$. A successor
with $w_l=.238$ and $l=.43$ keeps its standard,
obtains a full survey and agrees to a genuine
change at $X>.40$. It can do this indefinitely.
At the first $w=.10$ the opening edit is again
unattractive, but a joint opportunity eventually
brings this continuation. Simply subtracting
the two expenses on the *same* jobs would
suggest ordinary assignment. To evaluate it one
must re-solve the worker's effort and the sizes
of job actually served under that assignment.

Lowering the ordinary cost was a technology
comparison. Neither holder has been given the
power to buy all these future cost reductions
with one early payment. A manager capable of
changing site after site would have to protect
its future authority and retain the needed
client access. Its presence could change both
the probability of any first amendment and
the prevalence of cooperation.
