# Cheaper ordinary entry can first raise, then lower combat

In a district of renewable production sites, making ordinary operators cheaper to send can move combat from **9% to 57%** of batches. Making those same operators cheap enough to cover almost every site then brings combat down to **6%**. No one values the fight. The founders gain more of their own product as crews get cheaper. The missing variable in a comparison of current offers is the disappearance of future partners who would have served the sites without another crew.

## A whole price interval with the wrong sign for a single-date prediction

Use [the free-entry market](321-does-paying-to-find-a-compatible-partner-bring-in-verifiers.md) with the old site's contested outside. A failed match leaves the old input claim in dispute that season. Use $G=1$ and the following costs and opportunities, in the same normalized units:
\[
\begin{array}{ll}
 \text{Verification} & a=0.65,\ f=0.20\\
 \text{Ordinary operation} & t=0.80,\ g=t\,\lambda,\quad 0<\lambda\le1\\
 \text{In-house equipment} & k=0.30,\ m=0.57\\
 \text{Access to a compatible customer} & h=0.10\text{ for certainty, or no search}\\
 \text{Lifetime} & s=0.9,\ \beta=0.7 .
\end{array}
\]
Here $a,t$ are gross execution advantages and $f,g$ are bills for preparing the trip. The ratio $\lambda$ is the chance an ordinary-only market would leave the site unserved. The same technology can be prepared by any number of independent crews. New firms take over vacated sites using basic images only. Holders can individually pay to reach an already compatible input owner. For example a live system has an old customer who can be recalled by running a separate communication and transport service. If a site's credential has expired, new customers require either a technical visit or a local operator.

For one offer type define
\[
   J(z,c)=
   \begin{cases}z-c-c\log(z/c),&z>c,\\0,&z\le c.\end{cases}
\]
It is the expected buyer surplus from score $z$ at trip cost $c>0$. At a new site write $x=a+\theta-k=0.35+\theta$ in the relevant interval. We will have $0<x<t$ there, no anticipatory changes, and all holders using compatible service. With $P$ the expected surplus at a basic site, its original owner's career has incremental value $W_0=P/(1-\beta)$. Equation (1) of note 321 simplifies to
\[
          \theta=0.20-\tfrac73 P,\qquad x=0.55-\tfrac73 P .        \tag{1}
\]
An incumbent receives $1+\theta-h$ at the search and assignment date over the old site and reversion. Thus anything which raises $P$ lowers the incentive to pay to maintain an interest in the partner's outcomes. This happens even when the incumbent still **keeps** that interest.

With verification alone active, $P=J(x,f)$. Denote the solution of $x=0.55-(7/3)J(x,f)$ by $x_H$. The first outside operator is viable as its bill falls through
\[
                      \lambda_H=(f+t-x_H)/t .
\]
Its payoff before the bill against the verified trips is $f+(t-x_H)$ by the slope-one part of their boundary. Numerically $0.4031<x_H<0.4032$, $0.7460<\lambda_H<0.7462$. At the other end, the ordinary-only market has $P=J(t,t\lambda)$. The verifier against that supply receives $\lambda x$ before paying $f$. Its disappearance threshold $\lambda_L$ satisfies
\[
             \lambda_L[0.55-(7/3)J(t,t\lambda_L)]=f .             \tag{2}
\]
The positive bracket rises strictly with $\lambda$ for $\lambda<1$, so there is exactly one crossing. Direct substitution brackets it between $0.5732$ and $0.5734$. The values quoted here can be bounded using $\log u=2\sum_{n\ge0}v^{2n+1}/(2n+1)$, $v=(u-1)/(u+1)$, with the geometric remainder bound.

### Both professions operate between the thresholds

For $\lambda_L<\lambda<\lambda_H$ the two points $(x,f),(t,g)$ are successive corners of the entry boundary. Its slopes and the corresponding probabilities are
\[
\begin{split}
 q_0&=f/x,\qquad q_1=(g-f)/(t-x),\qquad 0<q_0<q_1<1,\\
 P&=J(x,f)+J(t-x,g-f),\\
 \Pr(\text{no offer})&=q_0,\quad
 \alpha=\Pr(\text{verified change})=q_1-q_0,\quad
 \Pr(\text{ordinary})=1-q_1 .                                    \tag{3}
\end{split}
\]
The V and D arrival intensities are $\log(q_1/q_0)$ and $-\log q_1$. Equations (3) follow from integrating over the two successive slopes as in [note 320](320-entry-by-any-number-of-competing-partners.md). Distinct prices are permitted, and a V design at this basic site can secure a contract only when no D applicant arrives.

For a check of the branches, (1) and (3) join their monopoly formulas at both endpoints. In the interior
\[
        P_x=q_1-q_0,\qquad P_g=\log q_1,\qquad
        \frac{dx}{dg}=\frac{-(7/3)\log q_1}{1+(7/3)(q_1-q_0)}>0 .
\]
Both $x$ and $q_1$ increase and $q_0$ decreases with $g$. Starting at the lower end the first possible upper exit is $q_1=1$, which gives precisely the upper threshold. The corresponding $\theta$ stays between $-0.002$ and $0.054$, well below $k$. Throughout, $1+\min(\theta,0)>t$. At an incumbent's fresh tender even the lowest ordinary bill in the interval exceeds $f+t-(a-0.002)=0.352$. Its fresh surplus before the equipment term is at most $J(0.65,0.20)<0.215$. Securing a compatible partner yields at least $0.998$ before its $0.10$ bill, so the search choice is strict. This verifies the assumed policies including both endpoints. Uniqueness of the value in 321 excludes an alternative root. Above $\lambda_H$ all the earlier choices persist. Below $\lambda_L$ no new V application returns, by [the competition comparison](322-ordinary-entry-when-verifiers-can-innovate-too.md). Whether a legacy holder keeps paying for access there has no bearing on the stationary shares under basic replacement.

## The long-run contest rate

In the interior $\sigma=1$. The stationary fraction of sites starting basic is $(1-s)/(1-s+s\alpha)$. Therefore
\[
        \Pr(\text{contest})=
          \frac{(1-s)q_0}{1-s+s(q_1-q_0)} .                      \tag{4}
\]
As the ordinary bill falls, the numerator strictly rises and the denominator strictly falls. The chance of a missed application **at a fixed original site** rises because the original now puts a lower premium on becoming a future holder. At the same time **more sites** are exposed to this hazard because fewer have previously changed. Below the lower threshold the population eventually consists entirely of basic sites and combat is $\lambda$ itself. Thus the increase through the coexistence interval and the decrease afterward are strict over full price intervals.

| Ordinary trip bill as a fraction of score | New site's V | New site's D | Active end share | New changes per site | Contests per site | Initial $W_0$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.00 | 0.5039 | 0 | 0.9104 | 0.0910 | 0.0896 | 0.2098 |
| 0.70 | 0.4036 | 0.0977 | 0.8712 | 0.0871 | 0.1077 | 0.2128 |
| 0.60 | 0.1123 | 0.3480 | 0.5584 | 0.0558 | 0.2685 | 0.2564 |
| $\lambda_L$ | 0 | 0.4267 | 0 | 0 | 0.5733 | 0.2873 |
| 0.40 | 0 | 0.6000 | 0 | 0 | 0.4000 | 0.6226 |
| 0.06 | 0 | 0.9400 | 0 | 0 | 0.0600 | 2.0565 |

All rows already include the price response. Under the specified guarantee a compatible holder is no longer seeking an outside application. An antagonistic outside is needed to read the last probability as combat. If the local customer can productively use its existing line at the same expected returns, these are failures to form new partnerships with no corresponding fights. Combat in this example is costly at the batch level and all control rights for other batches survive. Destruction of the sites' long-term capacity would change the premium in (1).

### Would the interested parties reproduce the conditions?

A reduction in travel or integration expenses can arise as more orders move to one region. Here a particular professional has no positive pure rent left in free entry to finance a major common innovation. But the owner itself values better access. For example at the prices in the first and third rows, a new producer able to purchase career-long access to the third market for itself would pay up to about $0.0466$ in present work. It can rationally pay to increase its own access to an option that **raises** the frequency of disputes under population-wide adoption. This comparison requires an individual route to the same terms, for instance access to a large existing pool. It alone does not fund that pool.

The working customers in these rows receive the exact outside yield. One strict extension leaves the figures on the entire coexistence interval intact. Lower the old site's blue reservation by a small $\varepsilon>0$ as in note 315 and keep both qualified orders at $6.5$. A holder using the paid compatible route always succeeds and always stays active. The holder's continuation in the **original** material valuation is therefore still the same stream. A basic owner still values the same service scores and takes the same actions. The successor values the blue gain on its chosen orders as well. All comparisons for search and direct service at the incumbent are strict with a uniform margin here. Its value advantage from the additional blue component on any stream is bounded in magnitude by $4.5\varepsilon/[2(1-\beta)]$ relative to the original valuation, so the strict comparisons persist for small $\varepsilon$. This version keeps the available desk images fixed. A cheaper custom manager is a distinct alternative. The separate issue of a producer accepting an indifferent sole bid can be removed by a small compulsory price concession, with the resulting entry and value calculation adjusted accordingly.
