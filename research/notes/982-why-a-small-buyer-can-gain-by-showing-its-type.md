# Why a small customer can gain by showing its type

## A disclosure comparison

Compare [S. Nageeb Ali, Greg Lewis and Shoshana Vasserman,
*Voluntary Disclosure and Personalized Pricing*](https://shoshanavasserman.com/papers/voluntary_disclosure_and_personalized_pricing.pdf#page=13),
June 4, 2022 version, §2 example around pp. 6–7 and
§§3.1–3.2 including Proposition 1. Read on 28 December
2026. The authors compare silence or exact proof with
richer messages. Their monopoly bound for simple evidence
uses that a consumer who fully discloses has zero surplus,
and a sufficiently high valuation therefore stays silent.
In their illustrative richer technology a verifiable group
can instead get a beneficial price reduction. I inspected
the example, model, statement and immediate argument, with
no reliance on a later version or a review of all extensions.

In 980 the seller too can take **all** the surplus over
withdrawal after exact disclosure. Yet the buyer can gain
even after paying to supply that evidence. The difference
is measurable using the same benchmark of no communication.
The service on refusal changes with the operator's actual
preparatory preferences, and a nonbuyer's public interest in
it survives. This is an outside-option effect as well as
an effect of self-selection. For a comparison, fix the
bargaining weight before receiving any message and remove
all intervening public write slots. The customer can
always secure the same service on refusal. Under full
type disclosure it obtains exactly that payoff before
the cost of evidence, by (195). Silence with any menu
gives at least that much. Hence in this control no type
would pay a strictly positive cost for simple disclosure.
The result depends on the timing of the power to select
a different operative weight.

## What changes on the disclosure path?

Use the disclosure equilibrium **constructed by deletion**
in [980](980-a-customer-can-disclose-before-bargaining.md) for $m_0>0$. Reflect signs
for a negative initial difference. Let $D$ be all the
removed types, $d=\Pr(D)>0$, $S$ the others, and put
$\mu_D=\mathbb E[u\mid D]$, $\mu_S=\mathbb E[u\mid S]$.
Then the new silent difference is $m=m_0/(1-d)$. Compare
with no opportunity to give evidence before preparation.

On the two silent tails, the **unnormalized** positive
score distributions and all information rents stay exactly
as they were. Every removed type had zero virtual score.
Here is a proof. The smallest price selling positive
service in the prior is the start of the strictly positive
coefficient tail in (574), a revenue maximizer at zero
reservation cost. It remains a maximizer after every
deletion because no deleted value has reached that
price, as in 980. At a hypothetical unit cost $z\ge0$
one can use an optimizing price at least that large
or obtain zero. Indeed any smaller price sells to at
least as much mass, so the higher price's advantage
at zero cost cannot decrease on deducting $z$ per sale.
No buyer ever removed is reached by this maximizing
price. Thus neither $B_+(z)$ nor $B_-(z)$ changes
at any $z$, in the original probability units.
By (574) the right derivative gives minus the mass
with score on that side strictly greater than $z$,
by differentiating finitely many positive parts.
These masses are unchanged at every level and so
the scores are unchanged for surviving types by
monotonicity in magnitude. The price schedule (541)
on positive increments is therefore also unchanged,
as all removed increments were zero and below the
first sale. This proves the assertion.

The change in buyer payoff conditional on type, in
units of $H$, is consequently

$$
          \begin{cases}
            u(m_0-u)-k_u,&u\in D,\\
            -u(m-m_0),&u\in S .
          \end{cases}                                          \tag{582}
$$

For a removed buyer compare the fully known charge
and public service to the former refusal service.
For a survivor use the same information rent over
the new silent withdrawal option. With two magnitudes
as in 981, $p>a$ and $k<k_0$, every low type gains
strictly by $a(p-a)-k$ and the high types lose $1-p$
each before multiplying by $H$. Any type of the
opposite sign that stays in this market also gains
strictly in (582). A type disclosing in equilibrium
may well prefer a regime with no disclosures: its
incentive against returning to silence at $m$ can be
positive even if its gain at the initial $m_0$ is
negative.

## The ex ante comparison and the movement of values

The change in expected customer payoff and the holder's
gain in units of $H$ are respectively

$$
 \begin{aligned}
    \Delta U/H&=d\{m_0(\mu_D-\mu_S)
                             -\mathbb E[u^2+k_u\mid D]\},\\
    \Delta Q/H&=d\{\mathbb E[u^2\mid D]+(1-d)m^2/2\}.
 \end{aligned}                                                 \tag{583}
$$

The first is (582) averaged with $m-m_0=dm$.
For the second, averaged $q$ increases exactly by
$d\mathbb E[u^2\mid D]$, since the removed types
now buy their whole value. Averaged squared revenue
imbalance rises by this amount plus
$(1-d)m^2-m_0^2=d(1-d)m^2$. Apply (576).
In particular the immediate probability of a genuine
negotiated amendment **increases by $d$**, yet the
review variance **falls by $d(1-d)m^2$**. The seller
strictly benefits even if $\mu_S$ is large. The additional
gains of the former silent types themselves require
a different test.

With one common sign the survivor mean is at least $m$
since the best posted price times its sale probability
cannot exceed the mean magnitude. And $\mu_D<m$ by
(577). Hence customers as a group strictly lose in
(583) even with a zero disclosure fee. With both signs
they may instead strictly gain. For instance use

| $u$ | $1$ | $1/25$ | $-1$ | $-1/4$ |
| --- | --- | --- | --- | --- |
| Probability | $3/10$ | $1/10$ | $9/50$ | $21/50$ |

Here $m_0=3/10-9/50=3/25$. At common
$k=1/2000$ only the small positive type discloses,
giving $\mu_D=1/25$, $m=2/15$ and $\mu_S=1/60$.
Directly (583) gives gain $7/100000$ in units of $H$
to the customer **before** learning its type. All
price and evidence tests relevant to this pattern
are strict. A buyer with funding authority before
drawing the type could thus pay even a small setup
expense to obtain the evidence option, separately
from the later fee for actually exercising it,
while the controller would pay to open the channel
as well. The same authority on the single-sign
market would instead prefer to close that option.
Earlier customers see the same mean service $Hv$ at
the original review. Each of these results concerns
the same current market with the same future
opportunities under either regime.

There is no claim here that all disclosure equilibria
are generated by deleting exclusively below the original
selling price. At $a>p$ in 981 low disclosure at moderate
cost may be sustained by a different equilibrium even
though the lower magnitude would have bought a positive
amount on the original menu. The direct test (577)
still applies.
