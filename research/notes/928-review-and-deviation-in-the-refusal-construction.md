# Review and deviation in the refusal construction

Verify [927](927-a-credible-refusal-can-support-slower-change.md) with any given finite number of free review slots between the agreement or rejection and the next opening. We will need to keep a **single public constraint** through those slots. Recomputing a punishment afresh after every private change could let an agent obtain by two writes what it cannot get by one.

At an exchange of the prescribed order and criterion, let $v=w^+$ and $\alpha=\angle(v,p^+)$. For all private writes following it constrain the next plan direction $z$ by
$$
                          v\cdot z\le \cos\alpha .               \tag{421}
$$
The actual next goal can be any nonnegative unit $q$ on the known set. Given final $q$, choose a nonnegative unit plan $z$ maximizing $q\cdot z$ subject to (421), with the prescribed $p^+$ on the original outcome when $q=v$. Use the fallback state $(q,z)$ when the path has been left. This is a constraint on future **play prescribed by strategies**, not a loss of physical ability to change a goal.

On rejection of a different offer impose the same rule through the private reviews with $v=w,\alpha=\theta$, selecting $cw+s e_j$ at $w$. On rejection of the prescribed proposal or absence of an offer take $\alpha=0$ and the same maximization. On acceptance of an alternative proposal, give each final goal $q$ the plan $q$ without further restriction. Neither forecast is changed by a mere choice of current assignment. At a tie after a detected departure use the indicated maximizing direction in the fallback state.

## Feasibility and subsequent reviews

On the rejection branch with $v=w$ and $\alpha=\theta$, the vector $p'$ in 927 is feasible for every $q$ and has $q\cdot p'\ge c$. On the prescribed exchange branch $\alpha\le\theta/2$. If $q$ obeys (421) it is its own best plan. Otherwise $\angle(q,v)<\alpha$. The set of available directions has at least two coordinates now, so some coordinate axis makes angle at least $\pi/4$ with $q$. Move angle $\theta$ from $q$ toward that axis along the shorter arc. This remains nonnegative and has angle at least $\theta-\alpha\ge\alpha$ from $v$ by the triangle inequality. Thus at least one feasible plan always has $q$-score $c$ or better. Compactness gives a maximum. All resulting states satisfy 927's promised condition.

At each remaining private review an intermediate holder $q$ can achieve a plan it most prefers from precisely the same fixed feasible set by retaining $q$. Any additional write produces a member of that set. This holds also for the first holder $v$ since its stipulated plan is maximizing. The current assignment is either irrevocable, already sunk, or still optimally chosen for the operative criterion. A private change cannot improve today's return to the agent making it. Thus the construction works at arbitrarily many **finite** opportunities to reconsider. It also applies if the next season begins immediately after the first review.

## Check proposals, sales and combat

After a different offer, the supplier therefore has the credible option of receiving $\delta K s$ simply by refusing. On a release it must receive at least $h+\delta K s$ in gross product in expectation. With radius at most $R$ and later projected length at most $K$, this leaves the old holder no more than
$$
        \sqrt{[(R+\delta K)^2-(h+\delta K s)^2]_+}\le K c .
$$
Use $K^2+h^2=(R+\delta K)^2$ and (420). The zero under truncation also covers impossibility of the release. A nonrelease agreement cannot yield more than $1+\delta K\le m$. This verifies deviations in the **pure release** class with all ordinary current assignments, including lotteries over implementation at a given release status. Suppliers accept feasible proposals using actual subsequent behavior and this reservation value. If an alternative is declined, the off-path gift is made by the following market and is individually credible there by the same comparison. No supplier is instructed to pass up a profitable offer in order to discipline a different agent.

A refusal before exchange, including a buyer's decision to withhold its part of the exchange at the last moment, uses the same branch as rejection of the offer then outstanding. Before any proposal the no-offer branch applies. A fight preventing exchange preserves that failure continuation. After the prescribed exchange, a subsequent attack leaves the same plan and actual preference that would carry forward under compliance with no further private write. More generally, after any agreement or withdrawal use the same continuation following combat as after retention and peaceful action with the then-operative goal. Then losing current service gives no positive gain, and the private depot loss is strict. At a gate with pending private reviews, retention is already optimal and the following reviews can all retain. Thus no one can use an assault to get a different future plan, better terms or positive current service. As in 789 use sequential gates to resolve redundant assaults.

These inequalities verify the public strategies by truncation and the actual allocation stream realizes $Kp$ by (7). The program needs reliable comparison of full terms with the prescribed ones. The special choices can be verified from the two vectors and the success record. A maximum for (421) may be searched for in a finite-dimensional compact sphere. The next calculation makes this computational requirement explicit. Exact measurement of public agreements and strategic use of their record remain assumptions.
