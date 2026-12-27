# How many high-price jobs are lost?

Independently operating local installations can make a joint license
look almost costless **per site** while losing a growing number of
jobs across the whole agreement. This is an analytic size comparison
under a funded, technically scalable implementation. In particular it
does not by itself imply that the original parties can agree on the
large advance required.

## Independent fit

Use [568](568-the-service-threshold-with-many-sites.md) with
$K\sim{\rm Bin}(n,p)$, $0<p<1$ fixed, $s,v>0$ fixed. Each of $n$
interfaces has a separate compatibility draw, identically distributed.
No common shutdown in this first calculation. Write $P_i=\Pr(K=i)$.
Choose the earliest maximizing threshold $r_n$. Compare L182 for
the sign test under independent identical valuations. With the
resale interpretation a direct proof is short:
$$
 \frac{\Pr(K>i)}{(n-i)P_i}=
 \sum_{j=1}^{n-i}\frac{[p/(1-p)]^j}{i+1}
    \prod_{l=1}^{j-1}\frac{n-i-l}{i+1+l},\qquad i<n .
$$
This follows by expanding successive ratios of binomial masses.
Each positive term decreases strictly with $i$, and the number of
terms falls. Thus $r_n$ is the first $i<n$ at which this ratio
is at most $s/v$, or $n$ if none. At exact equality the next
threshold ties. The following results hold for either selection.
Put $m=np$, $V=np(1-p)$ and $d_n=m-r_n$. For large $n$,
$d_n>0$ and
$$
 \begin{aligned}
 \frac{d_n^2}{V}
 &=\log n+\log\frac{1-p}{2\pi p}+2\log\frac{s}{v}+o(1),\\
 \Pr(K<r_n)&\sim \frac{v}{s}
     \sqrt{\frac{p}{(1-p)n\log n}},\\
 Q_{r_n}&\sim \frac{v}{s}\sqrt{\frac{V}{\log n}} .
 \end{aligned} \tag{62}
$$
Here $\log$ is natural and $Q$ counts withheld opportunities,
so the expected number of lost **actual high-type jobs** is
$q Q_{r_n}$. Dividing by $n$ or counting the event that any
slot is withheld gives still different measures.
**Locating the boundary.** At integer $i$ with
$|i-m|\le 2\sqrt{V\log n}+2$, factorial Stirling expansion gives,
uniformly on this range,
$$
 \log P_i=-\tfrac12\log(2\pi V)
          -\frac{(i-m)^2}{2V}+o(1).
$$
In detail, with $u=i/n$ the main exponent is
$-n[u\log(u/p)+(1-u)\log((1-u)/(1-p))]$.
Its quadratic Taylor remainder after subtracting the displayed
term is bounded in absolute value by a constant times
$|i-m|^3/n^2=o(1)$ because $p$ is fixed inside the interval.
The factorial prefactor has logarithm
$-\tfrac12\log(2\pi n u(1-u))+O(1/n)$, with the replacement
of $u$ by $p$ also costing $o(1)$.
At $i$ within one integer of $m-c\sqrt{V\log n}$,
$c=1/2$ or 2, Chebyshev gives $\Pr(K>i)=1-o(1)$.
For the score
$$
 Z_i=\log\frac{s(n-i)P_i}{v\Pr(K>i)}
$$
we therefore get $Z_i=(1-c^2)(\log n)/2+O(1)$, positive
at the nearer end and negative at the farther. By monotonicity
the crossing is in this band, throughout which the tail
$\Pr(K>i)$ is uniformly $1-o(1)$. At the crossing and its
neighbor, consecutive main exponents differ by
$O(\sqrt{\log n/n})$, so the scores differ by $o(1)$.
They straddle zero and either threshold selection therefore
has $Z_{r_n}=o(1)$. This proves the first line of (62) with
the stated constant, and in particular
$$
 P_{r_n}\sim \frac{v}{s n(1-p)} .
$$

**Summing the lost cases.** Put $r=r_n,d=d_n$.
The exact downward ratio
$$
 \frac{P_{i-1}}{P_i}=\frac{i(1-p)}{(n-i+1)p}
$$
is increasing with $i$. Its value at $r$ is
$1-(d/V)(1+o(1))$ since the gap from 1 is
$(d+p)/[(n-r+1)p]$. Lower in the tail all ratios are
smaller. This gives
$\Pr(K<r)\le (1+o(1))P_r V/d$ by geometric summation.
For any fixed $A>0$ the same ratio estimate holds uniformly
on $r-AV/d\le i\le r$ since $(V/d)/d\to0$. The first
$\lfloor AV/d\rfloor$ terms below $r$ therefore give a lower
bound $(1-e^{-A}+o(1))P_r V/d$. Let $A$ grow after taking the
limit in $n$. This proves the stated probability. The first
moment below $r$ of the distance $r-K$, without conditioning,
is at most $O(P_r(V/d)^2)$ by the same upper geometric series.
Compared with $(n-r)\Pr(K<r)$ this is negligible. Multiplying
by $n-r\sim n(1-p)$ gives the last line of (62).

## Interpreting a larger agreement

Among the rare withheld cases, the conditional expected fraction
of jobs without even a high-price offer approaches $1-p$.
Conditional on any such case, the chance of losing none of the
actual high-type jobs is at most $(1-q)^{n-r_n}$, tending to zero.
Unconditionally the probability of losing any of those jobs is
asymptotic to the middle line of (62), tending to zero. The
expected number lost still diverges by the last line. This is
consistent since an increasingly rare lost opportunity is
shared across more users. The average chance of actual local
operation tends to $p+(1-p)q$. The probability that every
site commands a job is asymptotic to
$$
 [p+(1-p)q]^n .
$$
Indeed normalizing the last sum in (61) by this power leaves
the probability of at least $r_n$ successes under a binomial
with larger success parameter $p/[p+(1-p)q]>p$. That probability
tends to one by concentration. The displayed power goes to zero.
Ordinary refusal, on which all sites are restricted to selective
service, gives $q^n$ joint command. Thus a strict improvement
in the ratio to the old opportunity can coexist with almost
no chance of complete joint use.

In the original vote, R needs
$$
 bnp-v\,\mathbb E[(K-r_n)_+]
 = bnp-v\sqrt{V\log n}\,(1+o(1))
$$
in expected monetary compensation. To check this,
$\mathbb E[(K-r_n)_+]=d_n+\mathbb E[(r_n-K)_+]$ and
the last term is $O(1/\log n)$ by the tail estimate.
The ordinary inclusive terms instead compensate at rate
$(b-v)np$ in total. Successful installation can therefore
be cheap in direct work but demand a large liquid advance
as the number of licenses grows. That distinction affects
the agreement before anyone learns the fitted subset.
The asymptotic statements are for a sequence of finite commercial
problems with sufficient budget, throughput, declaration time
and local redundancy, not for a fixed finite reserve funding
arbitrarily many sites. For example, replicate each site's
commercial inputs as in 537 in parallel, bound all per-job
gross exposure by a finite constant and finance the processors'
aggregate accounts separately. One physical scaling is to give
each participant enough peaceful production lines to make $35m$
where $m$ covers its worst remaining liabilities at $24m$,
using a common $m$ for all parties. Scale all ordinary-line
batches and work with that number of lines. On contest only
$m$ recovery lines remain after the common delay and per original
four-party block the same 32 ready, 48 scattered, 60 ruined
batches and up to 52 recovery work of 537 survive, with all
additional parties' lines lost as in 549. There are $m$ such
blocks, so total contest output is at most $42m$ and equal
post-connection contest value at most $10.5m$ for at least four
participants. A deliberate scaling of peaceful and destructive
capacities can thus keep the peaceful inequalities in force.
This is a sufficient construction and a demanding one.
Increasing relative recovery, asymmetry or early exposure can
make commitment before the power shift essential. The operating
technology alone does not give the agents these growing reserves.

## Scale check for a specified market

Take copies of site 1 with $p=.8$, $\lambda=3.6$, $b=1.02$,
$s=6.36$ and $v=.612$. The [exact tests](../../tests/test_r0012_bundles.py)
sum binomial masses as integers over $5^n$. Divide expected
compensation by the number of sites and round at the end.

| Sites | First winning threshold | Any opportunity withheld | Expected opportunities withheld | Transfer required per site |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | .3264 |
| 2 | 1 | .04 | .08 | .62016 |
| 3 | 1 | .008 | .024 | .528768 |
| 4 | 2 | .0272 | .0832 | .6279936 |
| 10 | 5 | .0063694 | .0391629 | .6319523 |
| 100 | 70 | .0060593 | .1938417 | .7547262 |
| 1,000 | 763 | .0018168 | .4384964 | .7933512 |
| 10,000 | 7,868 | .0005039 | 1.0798984 | .8079213 |

Small numbers can go either way when the maximizing integer
changes. In particular going from two to three reduces both
required payment per site and total expected withheld service.
The large-group equivalents are not monotone claims at every
integer.
