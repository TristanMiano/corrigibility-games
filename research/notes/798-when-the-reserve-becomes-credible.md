# When the reserve becomes credible

A reserve in [797](797-why-buy-capacity-for-a-distant-successor.md)
can change distant behavior only through expectations.
A damaged seal or delayed transport may make a
delivered batch unusable. Hold the price, productive
technology, available evidence and probability of
physical loss fixed across two dates of revelation.
What does it take to sustain a whole chain of
voluntary preference changes?

## Two dates

Use $h_c<h<h_m$, $\delta\Delta>1$. Write
$H=K_+-T$ and $b_0=K_--T$ for the high and low
active increments. After a deposit $e$ a public
receipt will report safe delivery with probability
$\theta\in(0,1)$ and complete loss otherwise,
independently of the actions and criteria.
Destroyed stock is dispersed beyond profitable
recovery within the expedition. The additional
work is dissipated. Neither player privately
knows the outcome earlier. The report is delivered
over the existing line and checked at common
overhead. A short-range receipt may require
waiting for the expedition to reach a receiving
station. Assume $L>b_0/\theta$ initially.

If the receipt arrives before the first meeting,
the founder maximizes
$\theta [F^N(T+e)-T]-c(e)$, by conditioning.
If it arrives **after** all the meetings but before
final production the founder instead maximizes
$F^N(T+\theta e)-T-c(e)$. The second expression
follows from the terminal installment's expected
length $T+\theta e$ along the chosen criterion.
The last supplier has to buy this risk with its
attachment and can agree in expectation. All
earlier inductions in 796 go through. This
uses linearity in the product coordinate and
expected utility over trajectories, with no
further exposure to the loss.

By (23), for sufficiently large $N$ there is a
positive purchase precisely under the corresponding
strict inequality

$$
 \begin{array}{ll}
 \text{first receipt:} & c(b_0)<\theta H,\\
 \text{last receipt:} & c(b_0/\theta)<H .
 \end{array}                                                     \tag{24}
$$

For the first, divide through by $\theta$.
For the last, substitute the expected increment
for the private choice and use (23) with cost
$c(\cdot/\theta)$. The proof there uses only
strict increase, continuity and a positive lower
bound on marginal cost. Since $\theta c(b_0/\theta)
>c(b_0)$ with (21), timely evidence strictly
widens the range supporting investment. In that
range the repeated revisions occur only upon
a favorable early receipt. When both tests pass,
the **last** receipt supports repeated revisions
on both realizations and a higher limiting cost.
A favorable public result before bargaining means
less of the scarce stock is needed to fund the
suppliers. An unfavorable one can close the
entire market.

For example take the parameters at the end of 797
with $\theta=1/2$, $L=2$. At $\kappa=1/2$ the
first cost test is $8/9<1$, the last fails with
$20/9>2$. At $\kappa=1/4$ both pass. The founder's
gains in the latter case tend to $1-4/9=5/9$ and
$2-10/9=8/9$, respectively. If able to arrange
a faster report in advance at additional
private cost, the founder will pay less than
$1/9$ for it in the first example for sufficiently
large $N$ (any fixed fee strictly below that
limit is worth paying). In the second it
prefers the slower report even if both are free.
The information affects what others are willing
to give. It is public and cannot simply be
ignored by a buyer who would benefit from
continued pooling. No one is assumed to pay for
a signal just because the signal is more accurate.

## News part of the way through

Let $n$ meetings precede the receipt and $m$
follow it. Write $f(u)=F(T+u)-T$. The first
post-receipt projected service is along the
criterion already installed, in both states.
Thus the opening gain over no purchase is

$$
           f^n\!\left(\theta f^m(e)\right)-c(e).                 \tag{25}
$$

Here $f^m(0)=0$. Take **both** $n,m$ to infinity
with any relative speeds.

* If $\theta H>b_0$, the limiting optimal gain
  is $\max(0,H-c(b_0))$. If strictly positive,
  purchases approach $b_0$ from above. All the
  initial $n$ meetings trade. After revelation
  every successful delivery continues the chain
  of bargains, and every loss ends it.
* If $\theta H<b_0$, there is eventually no
  purchase or trade.
* On $\theta H=b_0$, even the relative number
  of meetings can matter for a fixed physical
  investment.

For the first claim any fixed $e>b_0$ leads
to $f^m(e)\to H$, so that the initial increment
fed to $f^n$ is bounded away above $b_0$.
Convergence to $H$ is uniform on compact
intervals strictly above $b_0$ by monotonicity.
For all $e\le b_0$ the first-stage argument
is at most $\theta b_0<b_0$. Combine uniform
convergence on this lower range and the bound
using $e=L$ on the upper range to get the
maximum as in 797. When strictly profitable,
cost and the lower range force approach from
above, and to approach $H$ in the first stage
requires $\theta f^m(e)>b_0$ eventually.
This gives the decisions claimed. At cost equality
zero is again eventually uniquely optimal. Indeed
$\theta f^m(L)<H$ eventually, while $e>b_0$
costs more than $H$. For the lower range and
for the second claim use the strictly subcritical
upper bound on $\theta f^m(e)$, and contraction
near zero to exclude even small costly deviations.

To see the third claim, fix $b_0<e<H$ and set
$\lambda=f'(H)<1$, $\mu=f'(b_0)>1$.
Let $d_m=b_0-\theta f^m(e)$. It is positive,
tends to zero and satisfies
$\log d_m=m\log\lambda+o(m)$ by the error
ratio in 796. For $0<\epsilon<\mu-1$ there is
a fixed small left neighborhood of $b_0$ on
which one more iteration multiplies distance
from $b_0$ by a factor in
$[\mu-\epsilon,\mu+\epsilon]$. The first exit
time $\tau_m$ from that neighborhood starting
at $b_0-d_m$ therefore satisfies

$$
       \tau_m/m\ \longrightarrow\
            \log(1/\lambda)/\log\mu .                           \tag{26}
$$

For precision, take logs of the two geometric
bounds up to first exit, then shrink the
neighborhood and let $\epsilon$ tend to zero.
Travel time across any intervening closed
interval strictly inside $(0,b_0)$ is bounded,
since $u-f(u)>0$ there. This makes the limit
independent of the particular small neighborhood.

If $\limsup n/m$ lies strictly below (26),
the initial-stage gross gain tends to $b_0$,
with trade at every pre-receipt meeting. Indeed
the argument stays in arbitrarily small active
neighborhoods for all $n$ steps. If $\liminf n/m$
lies strictly above, it tends to zero and the
first meetings withhold, by uniform convergence
from the exit interval. At $e=H$ the input to
the first stage is exactly $b_0$ for every $m$.
These are comparisons for fixed reserves at
the critical probability. No unique optimal
schedule or optimal reserve there is inferred.

The mechanism needs forecasts shared across
suppliers whose service depends on overlapping
future decisions. It does not require a supplier
to monitor its color after leaving. A transfer
or a binding payment in an unrelated good could
break this dependence. The reversal between the
two strict receipt comparisons is a reason to
test such alternatives.
