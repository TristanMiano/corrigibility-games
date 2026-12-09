# Entry by any number of competing partners

A production agreement can be offered together with a partner, a way to run the next line and, possibly, a way to authenticate a changed preference. What happens when applicants can choose **which service to develop** out of a whole range, and whether to look for work in that district at all?

There is a tractable case with many local tenders. Plot each design's **entry bill** against its **advantage on the job**, above what this producer can do without it. A supplier can cover its costs only on the lower convex boundary described below. The slopes along that boundary give the probabilities the corresponding quality faces no better competitor. They determine the working partnerships, the credible prices and the chance of getting no outside offer. The calculation permits an arbitrarily fine set of innovations and includes a test for a completely new kind of supplier.

## A market in which the applicants can choose their role

Keep the [order and current-goal comparisons](309-what-would-a-verifier-or-ordinary-operator-be-selling.md). There are many sites of each advertised class. An entrant can equip for a particular class, choose its design and join a random local tender in that class before the other applicants are visible. Arrival is a commitment of the required itinerary and technical time, with no fallback to another site at that date. Think of a regional service route assigned before it is known which crews will reach the same outlying plant. Repeated opportunities to offer service elsewhere arise next season. There is no numerical limit of one specialist in a profession.

An application can bring a new customer with the input, together with an operator or verification technology that makes the offer acceptable to that customer. The customer can separately refuse the assignment. An alternative implementation is a technical firm paired locally with any one of multiple identical willing input owners. For the benchmark they obtain their outside quantity on a completed job. We need this constancy for the continuation comparison. The paid applicant values its earned work less its costs. A proposal that cannot obtain voluntary participation and deliver its assigned routing has no positive score simply by claiming to be innovative. There is no exclusive license for one technology. Distinct providers can copy a design by paying its actual entry and operating expenses.

For a given state, let $a$ be the value to the producer of its best opportunity without any new partners. A feasible service has value $a+z$ to that producer **after execution expense and before the provider's margin**. This price includes the producer's value of the subsequent equipment decision. The entrant pays $f>0$ to have this capability here today, including engineering time specific to this region or batch. A cost amortized over long-lived patent protection would require a different entry test. Take a compact menu of nonnegative $(z,f)$ with a positive minimum bill, discarding weak offers at $z=0$. A finite number of service labels, including V and D, can have intersecting cost curves. Each can offer a continuum of qualities.

Use independent Poisson counts with intensity measure $\nu$ over the designs per site. A new applicant faces those same counts of **other** applicants. For instance $n$ crews each assigned independently to a particular one of $m$ sites with probability $1/m$ give probability $(1-1/m)^n$ of no rival, tending to $\exp(-n/m)$ in the fixed-ratio limit. The multinomial calculation for finitely many classes of applicants gives independent Poisson counts on disjoint classes in the same limit. Use the limiting market directly, with exact conditional proportions for the population. The total number applying to each district is determined by entry. Random assignment within a class, independent opportunities to enter and the resulting chance of duplicate applications are substantive restrictions.

### Prices and stability of the working partnership

All applicants can quote after arrival. Award the order to the highest positive score, using a published rule to split ties. The producer secures the second-highest score above $a$, counting missing scores as zero. This is the competitive clock of [note 310](310-who-enters-when-both-can-do-the-job.md). A single entrant can retain its full advantage. An applicant can still decline a loss, and the purchaser accepts a tie with its own alternative. Customer approval and any agreement to install a goal are needed on the selected job. After arrival, execution work is avoidable and access work is sunk.

This allocation has no strictly blocking pair among the reached options. The winning applicant receives the top score less the price advantage kept by the producer. The winner and producer already realize their highest joint value in the available modes of that application. Any losing applicant needs at least its execution cost, leaving at most the second score to the producer. No buyer and losing applicant can both improve. A customer receiving its reservation can switch only to another qualifying order and does not add transferable output to the two parties by doing so. This argument assumes a design specific to the current trip, a single order at a site, a separate nontransferable input requirement and no further output terms after assignment. It gives local stability against reassignment on the **actual contact graph**. Coordinating routes across the region before departure or combining lines after arrival is an additional opportunity.

## The equilibrium construction

Let $M$ be the best arriving score, zero when nobody arrives. Set
\[
         Q(z)=\Pr(M\le z)=\exp[-\nu((z,\infty))],
       \qquad H(z)=\mathbb E[(z-M)_+]=\int_0^z Q(u)\,du .          \tag{1}
\]
Here $\nu$ in score intervals sums over service labels. An additional entrant earns $H(z)$ before its fee, including the chance of losing, since it gets exactly the positive difference over the best other offer. Free entry means
\[
             H(z)\le f\quad\text{for every design},\qquad
             H(z)=f\quad \nu\text{-almost everywhere}.          \tag{2}
\]
An advertised option with no current service has the same deviation test. These comparisons are in the applicant's own units, with fees earned from the producer.

**Boundary rule.** On the nonnegative axis take the greatest convex, nondecreasing, one-Lipschitz function that vanishes at zero and lies below **every** point $(z,f)$ of the menu. This is exactly $H$. Equivalently, with $q$ a proposed slope, compute
\[
 \begin{split}
      B(q)&=\max\left(0,\max_{(z,f)}\{qz-f\}\right),\\
      H(v)&=\max_{0\le q\le 1}\{qv-B(q)\}.                        \tag{3}
 \end{split}
\]
For an empty menu use $B=0$. The right derivative $H'_+(z)$ is $Q(z)$. Thus $-\log H'_+(z)$ gives the expected number per site **strictly better** than $z$. A slope jump from $q_-$ to $q_+$ at a positive score means an atom of entrants of mass $\log(q_+/q_-)$. At identical score and bill the use of different service labels can be indeterminate. The distribution of best offers and the expected net return of the producer are unique.

**Proof.** Every supporting line of an admissible function has slope in $[0,1]$ and intercept at most $-B(q)$. Conversely the maximum in (3) is admissible, including at zero. It equals the greatest function described. With fees bounded below by $f_*>0$ and scores bounded above by $Z>0$, the line of slope $\min(1,f_*/Z)$ through zero is feasible. Hence the right slopes are bounded away from zero. They are one to the right of $Z$ since there is no further constraint and the function can be continued with slope one.

On any open interval with no point of contact, the boundary is linear. Otherwise on a small closed subinterval with room below all the points, replace a nonstraight piece by its chord. Convexity gives the correct left and right slopes at the joins. The increase can be made small enough for feasibility by compactness and the Lipschitz bound. This contradicts maximality. It follows that the finite measure with tails $-\log H'_+(z)$ is supported at contact scores. Assign each score to a cheapest feasible design there, in any fixed label order when needed. For compact label menus this selection can be made measurably by taking the first label whose point lies on the graph. The measure satisfies (1)–(2), establishing existence.

Conversely an entry equilibrium gives an admissible function by (1)–(2). Its slope is constant between points in the support of entry, where it touches the corresponding constraints by continuity and compactness. On each gap no convex function below those endpoint values can exceed their chord. This includes the first gap starting at zero. After the last support point the slope is already one. An empty support gives the identity function. Thus the equilibrium function is already the greatest one. The arguments also apply to an accumulation of technologies, since the entire closed support lies in the contact set.

### Output kept by the producer and a limit on what a better auction can do

For any finite measure $\nu$, set
\[
 \Phi(\nu)=\int_0^Z(1-Q(v))\,dv-\int f\,d\nu .
\]
The first term is the expected best advantage after execution costs. At a free-entry measure the entry bills equal
\[
      \int H(z)\,d\nu=\int_0^Z Q(v)\nu((v,\infty))\,dv
                     =-\int_0^Z Q(v)\log Q(v)\,dv .
\]
The chance of at least two applicants strictly above $v$ is $1-Q(v)+Q(v)\log Q(v)$. Integrating gives the producer's expected increment, the expected second score. Hence
\[
  \boxed{\quad \Pi=\int_0^Z[1-Q(v)+Q(v)\log Q(v)]\,dv
                  =\max_{\nu\ge0}\Phi(\nu) .\quad}                \tag{4}
\]
For maximality, the integrand $1-\exp(-n)$ is concave in the tail intensity $n$. Its supporting line at the equilibrium intensity bounds the gain in $\Phi$ from any different finite measure by
$\int[H(z)-f]\,d(\nu'-\nu)\le0$ using (2). This proof identifies the **producer's** expected payment result, without adding utility across the two goal systems. In a different tender with independent Poisson assignment and voluntary entry, expected receipts of the applicants must still cover the bills, and the chosen score cannot exceed the best available one. Such a change of pricing rule alone cannot exceed (4).

A principal who can appoint a crew ahead of the draw has another choice. With just one reproducible score $z>f$, entry gives intensity $\log(z/f)$ and return $z-f-f\log(z/f)$. A single certain invitation at cost $f$ plus execution yields $z-f$ before the scheduling bill. Competing identical crews can bid for that invitation at cost. The producer is willing to purchase scheduling at any bill below $f\log(z/f)$, and doing so eliminates the $f/z$ chance of no applicant in this one-design example. With several deterministic designs the comparable appointment earns $\max(0,\max(z-f))$ before scheduling. This can be at least (4) by choosing only the best design and paying its entry bill once. Whether it changes the **mode** of cooperation depends on the designs. A known, identifiable site and enough lead time to name a partner are real additional technologies.

This calculation will let the present owner choose the operating goal and its trading partner together. A high-quality design can be unprofitable to develop because a slightly weaker service is cheap to send. Conversely, when a high-quality design attracts its own customers, a cheaper one can still be viable on the routes it misses.
