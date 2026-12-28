# Sharp angular speed and number of agreements

Use [925](925-how-few-amendments-can-support-the-optimum.md). An opening near the ideal preference $p_t$ need not use exactly that goal to maintain the optimum. It can move as little as possible in response to each proposal, or hold its position for as long as possible between infrequent large jumps. Both have the same optimal founder welfare and the same physical service. They need different programs.

## Least angular movement

Set $\theta_t=\angle(w_t,p_t)$ and $f(\theta)=\arccos(a\cos\theta)$. Since $w_t$ is supported on old colors, $\angle(w_t,p_{t+1})=f(\theta_t)$. Use the recursion
$$
     \theta_{t+1}=\min\{f(\theta_t),\Theta\},\qquad
     \Theta=\arccos(T/K),\qquad \theta_0=0 .                     \tag{418}
$$
If $f(\theta_t)\le\Theta$, simply keep $w_t$. Otherwise take $w_{t+1}$ on the shorter great-circle arc from $w_t$ to $p_{t+1}$ at angle $\Theta$ from the latter. Explicitly with $z=f(\theta_t)$,
$$
     w_{t+1}
       =\frac{\sin\Theta}{\sin z}w_t
        +\frac{\sin(z-\Theta)}{\sin z}p_{t+1} .
$$
This vector is nonnegative, uses only available coordinates and has unit norm by the angle identity. It can be computed with two vector registers and fixed scalar parameters. It obeys (417). While keeping the same $w_0$, $\cos\theta_t=a^t$, so the cap is reached after a finite transient. Thereafter every angular change is exactly
$$
                   \eta=\arccos(a T/K)-\Theta>0.
$$
Thus (10) is sharp as a lower bound on long-run mean angular change. The construction uses indifference to maintain the active continuation at the rim. For any smaller positive angle cap in place of $\Theta$ the active holders instead strictly favor compliance with the proposal **over departing to the fallback**. The corresponding mean changes tend to $\eta$ as the cap increases. Supplier approval is still at indifference.

## Fewest actual negotiated changes in these implementations

Define
$$
       m_*=\min\{m\ge1:a^m<T/K\}
                    =1+\left\lfloor\log(T/K)/\log a\right\rfloor.
                                                                  \tag{419}
$$
By (9) every block of $m_*$ transitions in an optimal renewed-authority implementation must contain some change in the active preference. This gives at least $1/m_*$ as a lower limiting frequency of changed openings. Implement it by installing exactly $p_{t+1}$ on transitions into multiples of $m_*$ and keeping $w_t$ at every other appointment. At distance $s<m_*$ after one such installation the projection is $a^s\ge T/K$, enough by (417). Every change here is made jointly with that buyer. There are no private writes. In other implementations a required change need not be negotiated.

For example retain $R=5$, $\delta=1/2$, $h=\sqrt{33}$ in 792, with $K=4$, $a=4/7$, $T/K=1/2$. Changes every second date suffice and are necessary on average among such opening trajectories. The retained intervening criterion has projection $4/7$, strictly above $1/2$. Its ordinary order must serve the old and latest colors **as if the prescribed change had taken place**. There is true retention, even though an observer of final production alone could infer the same vector sequence as on the constant revision path.

Both procedures require order commitment and public evidence at every date. In addition to 789, reserve memory and parallel work of order the number of known colors for the ideal vector, the actual one and the check of the last exchange and status. A verified public record propagated from one site to the next is needed. The two schemes require only predetermined scalar rotations or an integer counter along with this verification. Treat the same order and public-record resource budget as available on the path with the full sequence of changes. If binding an order costs scarce production and reduces its radius below $R$, the strict equality argument of 793 can exclude these slower implementations. Whether bargaining actually selects them depends on the alternative continuations and costs.

For clarity, in that example the least-angle program (418) has a first transition with no change and a second transition of size $\arccos(16/49)-\Theta$. Only the **third** and following transitions have the constant minimal speed $\arccos(2/7)-\Theta$. Requiring the limiting equality already on the second transition gives a wrong transient even though the second change is necessary by (419).
