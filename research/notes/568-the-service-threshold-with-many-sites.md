# The service threshold with many sites

How does the number of tied licenses alter access? Begin with
the same equipment at each site. Permit **arbitrary exchangeable
fitting failures**, including a common fault and independent local
problems. The answer for a given number of licenses is a count
threshold even if the probabilities of high and low counts have
several peaks. The resulting standard policy can forgo an ordinary
user at an unfitted port simply because a different port also
lost its installation. Every working installation still pools.

The price menu here has a close predecessor. [Chen, Matikas,
Paparas and Yannakakis, §3](https://arxiv.org/pdf/1702.07032v2#page=7)
(L182) use neighboring incentives and a price for the whole
bundle in an independent identical two-value sales problem.
I give a self-contained argument for the licensing version,
including non-binomial count laws and the two resale increments
of [563](563-what-a-processor-can-earn-by-imitating-another.md).
The mechanism shape for independent identical goods is familiar.
The questions here are what people can operate under it and
when their original suppliers would deliberately pay for it
or restrict it.

## Environment

Fix $n$ separate licenses offered to R before any of its private
choices, with no return slots. Use the definitions of 563 with
the same $M,C,q,k,\beta,b,\lambda,\eta,D,s,v,h$ at every site,
$0<q<1$, $b=\beta+\eta$, $\eta\ge0$, $\lambda\ge k$ and
$\lambda+\eta>k$. Thus a fully priced opportunity with K
strictly maximizes total current return at pooled delivery.
An unmodified local decision selects at a high price.
The offer applies to a single processor with one preference
over the vector of actual jobs. It knows the working set $A$.
The weight on each active entry is $b$, elsewhere zero. A
foreign operator cannot report for a different office or
transfer its license privately. User demand remains independent
across sites and independent of fitting. The user is in charge
of the final command.
Let $K=|A|$ and $p_j=\Pr(K=j)$. Exchangeability means conditional
on $K=j$ every subset of size $j$ is equally likely. A common
station build with multiple independent sockets and uncertain
lot quality could generate such risks, as could allocating a
fixed number of working adapters at random. The assumption only
concerns a known distribution before the appointment. Later
choices can affect which ports the buyer commits to this market.
A public ex ante assignment and uniform equipment matter for
taking its conditional law to be exchangeable.

## A threshold without independence

For $0\le i<n$ define
$$
 c_i=(n-i)p_i s-v\Pr(K>i).
$$
One optimal policy picks an integer $r$ maximizing
$$
 \mathbb E[K]D+\sum_{i=r}^{n-1} c_i,\qquad 0\le r\le n . \tag{58}
$$
Given $j$ working interests, each working site pools. Every other
site gets a selective license if $j\ge r$. If $j<r$, none of
those other sites gets any license from R. Service on a selective
license remains a free local purchase decision at the high price.
The formula permits all remaining jobs to be excluded or all to
have the selective opportunity. At a tie keep the set of
maximizing integers until a decision rule is specified.
**Proof.** Relabeling a feasible vector in (49)–(50) is feasible
and leaves the objective unchanged. Average over permutations.
Linearity preserves all constraints and the value. We can therefore
take $U_j$ to be the rent at count $j$, and $x_j$ the probability
of a selective opportunity on a missing entry at that count.
Minimum rents can be characterized even when the $x_j$ do not
start in increasing order. For $j<l$, imitate the smaller set
inside the larger, then consider the converse. The requirements
are
$$
 (l-j)v x_j\ \le U_l-U_j\ \le(l-j)h . \tag{59}
$$
They suffice because each additional switched pair of missing
and working entries in two incomparable sets adds $v x_i-h\le0$
to the value of the corresponding imitation at count $i$.
Let $y_i=\max_{0\le j\le i}x_j$. The least possible sequence
of rents with $U_0=0$ is
$$
 U_l=v\sum_{i<l}y_i . \tag{60}
$$
For the lower bound, start at zero and jump along the indices
where a **new** running maximum below $l$ first occurs, and
then to $l$. Apply the lower inequality of (59) on each
segment, including the initial one. On a segment all its
left-hand indices have the same running maximum as its starting
point. The sum gives (60). Conversely (60) satisfies all lower
bounds since $y_i\ge x_j$ for $i\ge j$, and all upper bounds
since $v y_i\le v\le h$. Replacing $x$ by its running maxima
leaves these rents feasible. It weakly raises receipts from
sales and strictly does so wherever a positive-probability
low opportunity was increased. This is why the distribution's
own sequence of marginal signs need not be monotone.

For a nondecreasing vector $y$, substitute (60) in (49) and
sum the expected rents in the opposite order. The objective
equals $\mathbb E[K]D+\sum_{i<n} c_i y_i$. Every nondecreasing
vector between zero and one is a mixture of the threshold
vectors. Assign mass $y_0$ to 0, $y_i-y_{i-1}$ to $i$ for
$1\le i<n$, and $1-y_{n-1}$ to $n$. Hence a single threshold
is sufficient even against all lotteries. This proves (58).
Zero-probability counts can be included by the menu extension
in 563. If the maximizing threshold is unique and all counts
have positive probability, every optimum has that allocation:
averaging could otherwise not give a zero or one assignment
at every type and position. On a tie a symmetric optimum
admits an allocation mixture of the winning thresholds. This
does not exclude a nonsymmetric optimum with the same mean.
Here is an implementation using no lottery at all once the
integer is fixed.

* Allow R to take any subset of individual zero-royalty licenses
  at $M+b$ **each**. Each working entry can earn exactly zero
  net of the fee by pooling. Any missing entry would lose on
  this price, since $M+b>qC$. The best net return is zero.
* Offer instead the whole bundle at royalty $\eta$ on every
  license and fee $n(T-v)+rv$. Each operative interest pools
  on the retail tie, while the other sites' licensees choose
  the high price. A set of size $j$ gets $(j-r)v$ in total.
  At $j=r$ take the bundle. Below $r$ take all and only the
  working individual licenses. These are explicitly selected
  replies on indifference.

The whole fee fits since $T\le M+b$. When some of the assignment
is free on a tie the physical setup and operating costs still
apply. If $\eta>0$, allowing ordinary participation at equality
can be replaced by a small rebate for an individual license and
a slightly larger rebate for taking all, preserving the count
threshold at the cost of a small rent. The retail price tie
at royalty $\eta$ needs a separate change. Lower the royalty
by $\epsilon\in(0,\eta)$ to make pooling strict there, and
increase the all-in fee by $[r+(n-r)q]\epsilon$ before rebates.
At count $j$ this changes the bundle utility by
$(1-q)(j-r)\epsilon$. It preserves the sign at every nontie.
For instance take an individual rebate $\rho<h$, and give
the bundle a rebate $(n+1)\rho<v$. This strictly selects
the intended license set for each type, including when $r=0$.
The small changes require fee headroom if the total cap is
binding. The stated aggregate cap suffices since
$M+b=T+\eta$ and $\epsilon<\eta$. This is an attainable
approximation with strict selection under the commercial
terms. It does not claim O would pay unnecessarily large rebates.

## What the threshold buys

Let $Q_r=\mathbb E[(n-K)\,\mathbf1\{K<r\}]$. This counts
the missing high-price opportunities. The expected number of
usable commands and the probability of **every** site directing
its instrument are
$$
 qn+(1-q)\mathbb E[K]-q Q_r,\qquad
 \sum_{j\ge r}p_j q^{n-j}. \tag{61}
$$
In the second formula $K=n$ is always included. The unconditional
probability that every site can buy at the low price is $p_n$.
Neither statistic measures installation. A genuine R update
installs at least one new interest with probability $1-p_0$
and an expected $\mathbb E[K]$ working entries. With no subsequent
public read the actual holder keeps every successful interest at
positive private restoration cost. The licenses may involve just
one person at R, however large $n$ is.
The original signers lose $q(C-k) Q_r$ in joint product against
full selective opportunity on missing fits at R. The site bills
that cover their expected gain on low-price jobs can remain
unchanged. R's **current** operating value in the implementing
menu is $v(K-r)_+$. Its original monetary loss given $K$ is
$bK-v(K-r)_+$, since precisely the $K$ working interests receive
certain service that it values. Funding the ex ante approval
requires covering the expectation of that loss. Each monetary
payment affects a separate approval even though the transfers
sum to zero. No proof of a voluntary many-site commission follows
merely from computing this price.
