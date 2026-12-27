# Can a worker sometimes pay even very near the optimum?

[626](626-both-more-open-and-harder-to-change.md)
establishes two changes in opposite
directions on different jobs. We found
a qualification in checking the statement
that preparation by the worker vanishes.
A response to a public schedule can
itself be mixed, before the survey.
Optimal effort at a given incentive is
unique, but that fact does not forbid
a mixture over optimal preliminary choices.

## A profitable schedule with a tied worker

Let the owner choose $h=.90$. Write
$z=(x-k(x))_+$. On $x>.90$ set $k$ at
the constant $.95-1/9$. This is below
$h$ and gives

$$
             \int_{.90}^1 z\,dx=1/90 .
$$

On the remaining interval put $z=c_0 x$
with

$$
                   .405c_0=.1296-1/900 .
$$

Thus $0\le k(x)\le h$ throughout. Every
job of positive value can operate.
By (28) without payment, the worker
earns $.1296$ per find. Thus it searches
with probability one and nets $.0098$
after search. By (37)–(40)

$$
      Z=.1396,\qquad A_0=Z-G(.90)=.1346 .
$$

Here $z-\min(g,z)=(x-h)_+$ on all
the jobs. The worker can obtain all
of $Z$ and ensure full effort by paying
$.01$ to adopt the demand $y=(x-h)_+$.
No paid response yields more. It earns
exactly the same net profit as by waiting.
Thus **every** mixture of these two
strategies is optimal.

The owner's product is $.3704$ on
waiting and $.3604$ on payment. With
probability $.01$ of payment the mean
is $.3703$. This is a response to a
specific near-optimal preliminary
schedule. It does not make the schedule
with that mixed response an exact best
reply for the owner, which could still
attain $.3704$ before the preliminary
cost in 626.

## The sharp correction

Fix a deterministic public schedule
qualifying **in expectation** in 626.
Let $\pi$ be the probability of any
paid worker goal. Deduct losses in owner
product from $.3704$, writing $\Delta_0$
for the waiting loss, $\Delta_1$ for
the mean loss conditional on payment
if applicable. Both are nonnegative.
Let $u_0,P_0$ denote the survey effort
and the worker's net profit by foregoing
an early change.

First, the product available to the two
agents in total after any survey is at
most $u(.5)-C(u)$, increasing to $.3802$
on the feasible interval. On payment
the worker must also cover its $.01$
and obtain at least $P_0$. Thus

$$
          \Delta_1\ge .01+P_0-.0098\ge .0002 .
$$

With mean loss at most $.0001$ this
gives $\pi\le .5$. The best response
then includes waiting. In particular
there must be a waiting outcome within
the required loss since payment alone
has too large a loss.

Also $P_0\ge.0098 u_0^2$ by (10),
including at zero and full effort.
Using (23) for the waiting response,

$$
 .0098-P_0\le.0196(1-u_0)
       \le\frac{.0196}{.3508}\Delta_0 .
$$

Consequently

$$
   (1-\pi)\Delta_0+\pi\Delta_1
       \ge .01\pi+
            [1-\pi(1+.0196/.3508)]\Delta_0
       \ge .01\pi .                                             \tag{250}
$$

The sharp bound is $\pi\le .01$.
At an exact optimum it is zero.
The other conclusions of 626 hold for
the same schedule, including (43) in
the mixed response. Use the waiting
outcome to prove $h>.42$ and $F>.335$:
the profitable deviations in 626 are
available at the very same schedule.
For the counts, average (23)'s effort
and product-loss bounds over all
preparation decisions. If $\bar u$ is
mean effort, then
$\bar u\ge 1-.0001/.3508$. The mean
omitted unconditional mass is at most
$\sqrt{.0002\bar u}$ by Cauchy–Schwarz
applied to $\sqrt{2u\Delta}$.
On every positive-effort paid response,
a demand above $z>0$ on positive mass
would lose actual receipts unnecessarily:
truncating it to $z$ preserves perceived
returns and gains those sales as in 625.
Hence up to null events every $x>k(x)$
operates in either order, and omission
is independent of who moves first.
The estimates for low and high resistance
changes use $\bar u$ in place of $u$
with exactly the stated bounds.

A lottery over **initial schedules**
evaluated only by its mean is another
question. It could mix in an occasional
poor choice. At an exact optimum all
schedules in the support up to null
sets must attain the optimum, and
(250) applies to each. No claim of a
uniform lower bound on $h$ in every
component of a merely near-optimal
lottery would follow.
