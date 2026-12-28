# Gaps in the distribution of patience

A uniform distribution of priorities over logarithmic
time in [1000](1000-which-values-dominate-time-averages.md)
required a quantitative condition on nearly maximally
patient partners. Could atomlessness and the familiar
one-time marginal limit suffice? Here is a class of
counterexamples. In fact **both** time averages can
have every upper-rate direction as a point mass
subsequential limit, without any atom or long-run
trend in customer selection.

## A marketplace with separated classes

Keep the game and the feasible discounted rates of
[907](907-when-there-is-always-a-more-patient-customer.md).
Write $\gamma=\log\rho>0$. For integers $j\ge j_0$
assign probability $\exp(-j!)$ to a uniform log shortfall
$X_i=\log(\rho/r_i)$ in the band
$$
      [2^{-j},2^{-j}+\exp(-2(j+1)!)] .                          \tag{633}
$$
Take $j_0$ large so these bands are disjoint and below
$\gamma/2$, the total probability is below one, and
the remaining probability can be assigned uniformly
on a compact subinterval of $(\gamma/2,\gamma)$.
Directions are independently uniform. All rates exceed
one with no atom at the upper endpoint or anywhere else.
This is a deliberately extreme case of increasingly
rare high-duration institutions with little variation
within any one generation of the technology. It
tests what follows from continuity alone. No party
chooses these frequencies. All rates can be verified
and represented as in 907, a strong premise for
resolving such fine differences.

## One departed buyer per long interval

For each band set
$$
       B_j=\lceil e^{2j!}\rceil,\quad
       T_j=\lceil e^{3j!}\rceil,\quad
       H_j=\lfloor e^{(j+1)!/2}\rfloor.
$$
With probability one, for all sufficiently large $j$,
the first band-$j$ index $i_j$ is at most $B_j$,
no higher band occurs through $H_j$, and no second
occurrence of band $j$ is within $j$ dates of $i_j$.
Indeed the respective failure probabilities are
bounded by $\exp(-e^{j!})$, $2(H_j+1)e^{-(j+1)!}$
and $j e^{-j!}$, summable by inspection. The last
bound uses independence after the first hit.

Uniformly for $s\in[T_j,H_j]$ the $i_j$ contribution
dominates the entire public goal. For a lower band
or the residual law its log rate is smaller than
$\log r_{i_j}$ by at least $2^{-j-1}$ for large $j$.
The sum of their current magnitudes relative to
the $i_j$ term is at most
$$
        (s+1)\exp(\gamma B_j-s2^{-j-1})\to0
$$
uniformly there, since the exponent's decay in $s$
already dominates both $\log(s+1)$ and $\gamma B_j$
at $T_j$. For other band-$j$ buyers the ratio sum
is bounded by
$$
    \exp(H_j e^{-2(j+1)!})\sum_{l\ge j}\exp(-\gamma l/2)\to0 .
$$
Here $l$ is the difference in purchase dates, and
the exponent uses the maximal separation in log rates.
The same bounds with an additional factor
$1/(1-\delta\rho)$ control the entire profiles.
Founder and private terms are negligible as the
leading term grows at least as
$\exp((T_j-B_j)\gamma/2)$. The leading profile has
rate tending to $\rho$. Consequently
$$
      \sup_{T_j\le s\le H_j}
                  \|Z_s-G(u_{i_j})\|_*\to0\quad\text{a.s.}      \tag{634}
$$
The interval accounts for asymptotically all of
ordinary **and** logarithmic time through $H_j$,
since $\log T_j/\log H_j\to0$. First customers'
directions in the different bands are independent
uniform draws conditional on the entire sequence
of bands. Every open cap from a countable base
is visited infinitely often almost surely. Along
subsequences of $H_j$ this proves the claim for
both clocks. In particular there is no uniform
decay of dependence on the ratio of dates across
all continuous rate laws. The qualitative dichotomy
in 907 survives this test.
