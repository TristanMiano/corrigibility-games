# How little of the first contribution must be dedicated?

**E12, a way to construct the stronger alternative without a joint order.** A small change in the physical use of the first investment can be much cheaper than making an entire project indivisible. Let the second owner keep the ability to put **all its own new work** into a smaller project. Permit it to reuse some of the first contribution too. How much of the first work has to be useful only on finishing the larger project? In a quadratic model we find the exact minimum. Choosing the right project size, as well as what to dedicate, can sharply reduce the requirement.

## Two real uses of early work

Take the two equally willing owners from [474](../notes/474-what-paid-in-stages-can-do-without-an-enforcer.md), with $w_1=w_2=1$ and output $D(x)=h_0+\sqrt{2x}$ up to at least two units of work. Use outputs **above $h_0$** in this note, and prices where the incumbent still wants the operation. Let H go first and the other beneficiary go last. A holder of a negotiated concern can have this second weight. The same theorem applies to two human groups with the stated normalized incentives. At a posted floor $y$ each wants to increase the common usable price and pays personally for its contribution. No one binds the final contributor to completing.

H can choose a project with full output $d>0$, requiring $q=d^2/2$ units of work. It puts in $0\le x\le q$, of which $0\le l\le x$ is specific to completing that project. A finite capability $L$ imposes $l\le L$. The second owner can complete the project at further cost $q-x$. Alternatively it can redirect the $x-l$ other units and any new work $v\ge0$ toward the ordinary smooth technology, getting $\sqrt{2(x-l+v)}$. It can also decline. The best comparison under either option includes the already posted floor. A completed option can be used to demand the same output in A's deal. Take a sufficiently large but finite capacity supporting the maxima. Extra effort beyond a completed project is a separate smooth choice if it requires abandoning the dedicated part. We require **one** operating window. If the two products can be combined in the same run the technology needs modification.

For example, the initial work could include calibrating a specific complete configuration. Test fixtures already matched to that configuration are valuable upon completion, while a smaller operation can use the ordinary preparation and its own freely allocated labor. The *unusable* amount is measured against the best way to repurpose the work before this cutoff. It is not a penalty imposed for refusing to cooperate. A supplier able to reconstruct the missing parts cheaply makes the effective amount smaller. A modular input useful on every smaller run would have $l=0$. Some batch sizes may be technically feasible while others are impossible. These are the two engineering variables that will matter.

For a freely reusable stock $z$ the last owner's best net output from its smooth alternative before the floor is
$$
      \phi(z)=\max_{v\ge0}\{\sqrt{2(z+v)}-v\}
          =\begin{cases}
              1/2+z & z\le1/2,\\
              \sqrt{2z} & z\ge1/2 .
            \end{cases}                                             \tag{1}
$$
The best total is $\max(z,1/2)$. The net from the completed project is $d-q+x$. Thus for H to induce completion against a lower floor, the decisive comparison is
$$
                           d-q+x\ \ge\ \phi(x-l).                    \tag{2}
$$
We use completion on an inner tie or arbitrarily small strict slack. An uncompleted project by itself gives no better price than $3/4$ from 474. Indeed H could leave just $x-l$ freely usable, saving $l$, and the second owner's best smooth output would be the same. The smooth option remains available to H. If A can preempt with an earlier offer, a project reaching net returns of at least $t$ for both owners and satisfying (2) forces A to pay at least $t$. At a lower floor, H can obtain at least that much net by choosing the project and the other owner finishes. Conversely, for any strictly higher floor than the best attainable common net, the full project cannot be a strictly profitable inducement for both. Posting such a floor also preempts any smooth-only alternative if it exceeds $3/4$. The price is an infimum, attained when the earliest unneeded investment is withheld at indifference as in 474.

## Least dedicated work and the price it buys

For $3/4<t\le1$ define $d_t=2-2\sqrt{1-t}$. With ample budgets and choice of the project size, the exact least dedicated amount is
$$
                   \boxed{L_{\min}(t)=\tfrac12(d_t-1)^2}.             \tag{3}
$$
Take $d=d_t$, split work equally, $x=q-x=d_t^2/4$, and dedicate the amount in (3). This is feasible. $1<d_t\le2$ and $x-l=t-1/2\in(1/4,1/2]$. Both owners' net returns are $t$. The last one's smooth alternative is exactly $t$ by (1), as required. An increase in $l$ makes (2) strict while $x-l>0$. For full assurance on the boundary retain the choice convention or approximate from inside.

For necessity consider **any** project delivering the target. Both net requirements are
$$
                d-x\ge t,\qquad d-q+x\ge t.                          \tag{4}
$$
Therefore $d-q/2\ge t$, so $d_t\le d\le 2+2\sqrt{1-t}$. In particular $d\ge1$. Write $A_d=d-d^2/2$. Inverting (1) at $A_d+x\ge t$ in (2) gives
$$
         l\ge \tfrac12-A_d-\tfrac12[A_d+x-1]_+^2 .
$$
This is weakest at $x=d-t$ by (4). Put $r_d=2d-d^2/2-t$. The resulting lower bound as a function of $d$ has derivative
$$
                   d-1-[r_d-1]_+(2-d)\ \ge\ 0.
$$
For $1\le d\le2$ use $r_d-1\le d-1$ since $d-d^2/2\le1/2<t$. Above two the sign follows immediately. Thus the smallest requirement occurs at $d_t$, where $r_d=t$ and the bound is (3). For $t>1$ the two demands (4) alone are impossible. The price above the home level as a function of available dedication is consequently
$$
           T(L)=
           \begin{cases}
             3/4+\sqrt{2L}/2-L/2 & 0\le L\le1/2,\\
             1 & L\ge1/2 .
           \end{cases}                                               \tag{5}
$$
Only half of the first owner's contribution must be dedicated even at the joint optimum. The last owner is free to spend its next input elsewhere. A small capability near zero has a particularly large effect measured per unit of that capability.

If only the full-size project $d=2$ can be selected, the least requirement above $3/4$ is instead
$$
                              t-t^2/2 .                              \tag{6}
$$
Indeed the same inversion with $x=2-t$ attains the bound there. At $t=0.96$ the flexible procedure needs $0.18$ dedicated out of $0.64$ first work, with the other owner providing $0.64$. The fixed project needs $0.4992$ dedicated out of $1.04$, with $0.96$ remaining. A single proposed large project could make it appear that appreciable bargaining gains require nearly the full dedication capacity even for a modest improvement. For a finite set of feasible sizes, use the least one meeting (4) with the stated budgets and the inversion at the largest permissible $x$. If the lower bound or feasibility changes under additional constraints, minimize over the permitted set. In particular an increased requirement for the **wrong** project size is not a general price of collective action.

## Will anyone create the capability?

Suppose H can buy capability $L$ at price $f+cL$ for positive $L$, $f,c\ge0$, **before** A's chance to preempt. Say this price equips the local equipment with a way to prepare the specified amount of project-specific input, independent of whether the alternative is then exercised. The operation itself still costs exactly the work counted above. Against the smooth route the maximum net extra gain to H before the fee is
$$
       \max_{0\le L\le1/2}\{\sqrt{2L}/2-(1/2+c)L\}
                     =\frac{1}{4(1+2c)}
            \quad\text{at}\quad L=\frac1{2(1+2c)^2}.                 \tag{7}
$$
Use the quadratic in $\sqrt{2L}$. The early capability is purchased if $f$ is strictly below this amount and avoided when it is higher. A quantity limit truncates the optimum. H needs available funds for the purchase and for the first contribution on a lower offer. The second owner needs the ability to finish the selected project. The actual physical work expended on the unexercised investment route is zero. These are three different burdens.

Giving A an **additional** chance to preempt before the capability purchase, retaining the later chance to top up after any purchase, turns the positive part of (7) less the fee into the addition to the human price while avoiding the actual installation expense. This uses the same reasoning as 473. Given an early floor $y$, each later capability choice earns $\max(y,T(L))$ before purchase cost. H has to be free to buy against a lower offer and have the cash to do so. Without the second price opportunity both the level of actual work and the investor's return against a lower offer can change. If A can instead neutralize a chosen design, reoptimize against that response. Neither a fall in the price of dedication nor the gross gap between the full and smooth awards is a sufficient adoption test without the timing.

The special payoff shape provides numbers for a mechanism with a wider interpretation. The later contributor must value the actual difference between completion and what it could use anyway. A holder that values only its own immediate product might choose the smooth alternative at once. A negotiated preference can make that same holder valuable at the margin, even though actual human supply by the incumbent is achieved without making it carry out a single costly investment on the selected path.
