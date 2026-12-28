# A complete test when all owners favor the same product

In [989](989-a-stability-band-for-disagreement.md) the relative strength of
public interests mattered even for owners with a common
ideal direction. Here is a full departure test on that
domain. Take $m\ge4$ and write each weight as a
nonnegative scalar share $x_i$ times $P$, $\sum_i x_i=1$,
normalizing charges and values by $\|P\|^2>0$.
Let $h$ have a largest share and
$c_i=x_i+(m-3/2)x_i^2$.
For a group $U$ let $u$ be its size, $\beta_U$
its summed share.

Then (598) is feasible iff the following hold:

$$
 \begin{aligned}
       &\sum_i c_i\ge m/2,\\
       &\sum_{i\in U} c_i
          \ \ge\ -u/2+2u\beta_U+(m-3u)\beta_U^2/2
          \quad (h\notin U,\ 0<\beta_U<1/3).
 \end{aligned}                                                 \tag{604}
$$

In that case one can actually give each other member
its maximum charge $c_i$ and choose the remaining
balance at $h$. Thus after proper provisioning even
an asymmetric allocation of proposal rights can
implement a stable grand division here.

Necessity follows immediately from singleton caps
and (600). For sufficiency, if the first condition
holds then $x_h\ge\sum_i x_i^2\ge(m-2)/(2m-3)>1/3$.
Take the stated charges. All singleton upper bounds
hold. At any $S$ with $\beta=\beta_S\le2/3$,

$$
 C(S)-\sum_{i\in S}c_i
    =(s-1)(\beta-3\beta^2/2)
              +(2m-3)\!\sum_{i<j\ \mathrm{in}\ S} x_i x_j
    \ge0 .                                                      \tag{605}
$$

This follows by expanding the square of the sum
of shares. Any other $S$ contains $h$. Thus its
complement $U$ either has zero share and meets
the lower bound directly or is included in (604).
But $d(U)=\sum_{i\in U}c_i$, so by (600) the
desired upper bound on $S$ holds as well.
This proves the equivalence including all ties.

For a failure beyond the band, take $m=49$ with
one share $3/4$, three of $1/12$ and all others
zero. The squared shares sum to $7/12$, inside
(601). For $U$ the three small shareholders,
the excess of the required lower bound over
their available singleton caps is $m/96-1/2=1/96$.
The large group can preserve its remaining
membership while leaving behind three working
plants. This test is strict and continuous in
the shares, so the zero-membership weights
can be made slightly positive while preserving
failure and both strict band inequalities.
One cannot use dispersion alone to decide the
feasibility of a stable service distribution.

## Behavior implementing the test

For a one-site selection at the renewal, an operator
$h$ could make the proposal before any pooled purchase
by customers. Give each other owner a veto that causes
its **own** departure and leaves the others together.
The two-office response upon a departure is exactly
(596). One implementation asks the owners sequentially
to ratify a proposed division. On the first veto the
others retain their office, with no additional departure
slot. Earlier ratifications are conditional on agreement
of all. If all remaining responders would ratify, an
owner compares the proposal against its individual
exit. Use assent in that comparison on equality. If
a later owner would veto, let earlier responders maximize
their actual payoffs on that branch by backward induction.
For the proposer, withdrawal from negotiation gives
its own departure value. A failed proposal could
instead induce **another** departure. That threat
too must be tested.

For example with nonnegative shares, if the remaining
office after a departure divides its gains in a way
particularly favorable to the original proposer,
intentional failure could be profitable. A sufficient
arrangement is that whenever that proposer stays after
someone else's veto, it receives its **fully separate**
reservation within the remaining group, plus the
public service from the outsider. This is implementable
by making a different member proposer for the first
remaining internal renewal, since at least two remain.
The two-office negotiation has no other outside threat
under 988, and the new proposer can use (585). The
old proposer then gets, above common constants
and its $S_n/2$, exactly
$T_n(x_h-x_h^2/2)$ on this branch. It is at most
its singleton departure claim
$T_n[(m-1)x_h-(m-3/2)x_h^2]$: the difference is
$T_n(m-2)x_h(1-x_h)\ge0$.
Changing who sends this first internal proposal
does not prevent the surviving office from using an
unequal agenda later.

Consequently when (604) holds the original proposer
prefers the indicated grand division weakly over any
failure branch. Every successful proposal must give
each responder at least its individual exit claim
by its veto, so cannot give the proposer more.
The division is supported with no veto and is also
stable to the broader one-fork group opportunities
of (598). This remains a separate coalition test.
The sequential individual-veto procedure itself does
not implement joint group moves on every off-path
proposal. The order of proposals and distribution
on a failed agreement are real assumptions. They
can be determined by integrated versus reduced
offices having distinct transmission priority, with
funding and security for the additional approval
messages. They need not arise from the owners'
private interests without such a procedure.
