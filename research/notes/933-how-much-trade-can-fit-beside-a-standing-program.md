# How much trade can fit beside a standing program?

The smooth implementation in [812](812-when-more-service-is-always-better.md) uses a strictly positive lower bound on how much unscheduled bargains must cost in missed service. Can this bound be calculated? We give a second proof which prices the room for **an entire competing market** over an infinite tail. It leads to a finite test. The possibility of that market must be addressed because even expensive suppliers can sustain each other by successive contributions.

Use the finite Markov regimes and pure releases of 812, with transition matrix $P$, $R=\max_i R_i$, fresh orthogonal ends, and the optimal program satisfying 810–811 at every state. Let $K_i$ be the sharp static bound before negotiation in state $i$. The program projected on any original set realizes $K_i p$, where $p$ is its starting direction. We use the bound for arbitrary finite earlier sets as in 790. On a state $i$ specifying withdrawal set
$$
                       D_i=\sqrt{R_i^2-1}.
$$
This is the residual radius for **all** extra suppliers on an unscheduled attachment if the ordinary program still gets its target. Then
$$
                            h_i>D_i                              \tag{427}
$$
at every such state. Indeed strict static withdrawal gives
$h_i^2>R_i^2-1+2\delta(R_i-1)(PK)_i$, and a static tie with positive continuation gives the strict comparison to $D_i$ as well.

## A separate projected bound

Define an operator on nonnegative state vectors $y$ by starting with $(Ay)_i=\delta(Py)_i$ at all states. At a prescribed refusal replace that entry by
$$
             (Ay)_i=\max\left\{\delta(Py)_i,\
               \sqrt{[(D_i+\delta(Py)_i)^2-h_i^2]_+}\right\}.
                                                                  \tag{428}
$$
For a terminal regime with no more sales and no residual radius use just the first entry. Put $y^{(0)}_i=RT$ and iterate $y^{(n+1)}=Ay^{(n)}$. These bound service in the residual coordinates at zero shortfall. More strongly, the decreasing iterates converge to **zero**.

To see this, $A$ is continuous, increasing and maps the initial upper vector below itself. If its limiting fixed point $Y$ has a positive entry, construct the following allocation schedule. Use one extra old coordinate orthogonal to the original program. This is only a bound argument, with the old-set dimension free in (2). Maintain one unit vector $v$ on this coordinate and already taken extra colors. At every prescribed release operate exactly the standing program with no residual assignment. At a prescribed refusal where (428)'s first term is selected, withhold and retain $v$. Where the second wins strictly, take the extra input. Rotate the residual direction to
$$
   v^+=\frac{Y_i v+h_i e_j}{D_i+\delta(PY)_i}.
$$
This is unit by (428). Produce the original program's unit direction and the vector $D_i v^+$ together. They are orthogonal since no extra contribution enters the standing program. Thus they fit exactly in the increased radius. Continue from $v^+$.

Conditionally at any state and direction, expected future residual service on previously used residual coordinates is $Y_i v$ by substitution, with bounded discounted remainder. A new extra firm gets exactly $h_i$ in expectation. All planned firms still get their full service. A withholding branch need give nothing to a missed fresh color. Thus this is a schedule satisfying the participation conditions used in the **upper bound**, even though we do not assert anyone voluntarily chooses it as a whole. With original direction $p$ and old residual direction $v$, its projected value has length $\sqrt{K_i^2+Y_i^2}$. That contradicts the sharp static bound wherever $Y_i>0$. This argument rules out every positive residual fixed point, including one reached only under a favorable infinite-horizon selection.

Consequently the finite list of margins in (427) permits stopping the iteration at some finite $n$ with $D_i+\delta(Py^{(n)})_i<h_i$ at all prescribed refusals. Our next task is to control the error from small **expected** shortfalls, since a positive marginal value for production above the target need not exclude arbitrarily small losses.
