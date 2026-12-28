# How small can self-selection make the actual changes?

The monotone virtual magnitudes of [968](968-screening-demands-for-a-permanent-interest.md)
simplified the menu. With arbitrary finite laws the appropriate
procedure is the usual averaging of adjacent violations of
monotonicity, here applied on **each side of the chosen goal**.
It leads to a sharp universal relation between the size of
negotiated change at successive reviews under hidden and
public values.

## Finite laws, including irregular demand

On a tail of (536) start with the coefficients $d_i$ in
separate blocks. While adjacent blocks have a strictly
decreasing pair of values, replace them by one block with
their $p$-weighted mean. Each step reduces the number of
blocks, so the procedure ends. Denote the final values by
$\bar d_i$ and now put $\lambda(sa_i)=s[\bar d_i]_+$.
All conclusions of 969 hold with this replacement.

Indeed for any nondecreasing sequence $z_i$ the weighted
sum of the coefficients times $z_i$ can only increase on
each merge. The amount removed from the earlier block is
placed on later entries, with no change in the total.
At a schedule constant on every final block all those
comparisons are equalities. Apply this to $z_i=[y_i]_+$
of (539). Moreover

$$
       p_i d_i=P_i a_i-P_{i+1}a_{i+1},\qquad
       \bar d_i=\frac{P_j a_j-P_{k+1}a_{k+1}}{P_j-P_{k+1}}
                       \le a_j\quad (i\in[j,k]) .              \tag{547}
$$

Here $[j,k]$ is a final block, and missing tail products
are zero. This identity follows from (536) and telescoping.
Even after merging, $0\le[\bar d_i]_+\le a_i$. Thus the
negative-increment terms in (539) are bounded just as before,
and the menu (541) attains (540) at equality. It has constant
service on each pooled block and zero on all clipped blocks
relative to withdrawal. The strict quadratic optima in
(543) also imply independence of any merge order for the
resulting **positive parts**, since two such solutions
must give the same actual service at every type.
In particular this procedure handles missing signs, point
masses and ties of the pooled values, with no regularity
assumption about the hazard of customer arrival.

## A sharp bound at one signal

For any real center $c$ write $u$ for the actual draw and
$\lambda$ for its signed score. Then

$$
  \mathbb E (u-c)^2\ \le\ 4\mathbb E(\lambda-c)^2,
       \qquad
  \tfrac14\operatorname{Var}u
         \ \le\ \operatorname{Var}\lambda,\qquad
  \mathbb E\lambda^2\le\mathbb E u^2 .                          \tag{548}
$$

The middle inequality uses $c=\mathbb E\lambda$,
then minimization of the true squared loss over constants.
The last holds pointwise. For proof of the first, the
monotone indicators $z_j=\mathbf 1_{\{j\ge i\}}$ and
(547) give on each sign separately

$$
              a_i\le \frac1{P_i}\sum_{j\ge i}p_j\lambda_j,
             \qquad \lambda_j=[\bar d_j]_+.                    \tag{549}
$$

Indeed this tail sum was exactly $P_i a_i$ before merging
and clipping, and neither can lower it. Subtract $s c$
inside the mean and take positive parts. Then
$(a_i-sc)_+$ is at most the tail mean $h_i$ of the
nonnegative nondecreasing sequence $y_j=(\lambda_j-sc)_+$.
The part on the opposite side, $(sc-a_i)_+$, is at most
$(sc-\lambda_i)_+$ directly.

Here is the weighted tail inequality needed for these
means. Set $h_0=0$. Since $h_i$ is nondecreasing,

$$
 \begin{aligned}
  \sum_i p_i h_i^2
      &=\sum_i P_i(h_i^2-h_{i-1}^2)\\
      &\le 2\sum_i(h_i-h_{i-1})\sum_{j\ge i}p_j y_j\\
      &= 2\sum_j p_j y_j h_j
          \le 2\sqrt{\sum_jp_j y_j^2\sum_jp_j h_j^2}.
 \end{aligned}                                                  \tag{550}
$$

This is a finite Hardy inequality. Divide when the sum
is positive. The two positive-part comparisons then give
the first bound of (548) after adding the two contributions
in squares, both signs and the possible mass at zero.
Using a single center across signs is important when the
private forecasts are biased.

For sharpness take independent fair signs of the same
finite law of absolute demands. For $r>1$ and $h\ge2$
take $a_i=r^{i-h}$ and conditional tail probabilities
$r^{-2(i-1)}$ on each sign. By (536) each nonfinal
coefficient is $r a_i/(1+r)$, and the final one is one.
No merger or clipping is needed. Each nonfinal term in
the second moment of the true magnitude has the same
weight $(1-r^{-2})r^{2(1-h)}$. The final term has weight
$r^{2(1-h)}$. Thus at fixed $r$ the ratio of the variances
tends to $r^2/(1+r)^2$ as $h$ grows. Let $r$ decrease toward
one. This proves the factor four is optimal even with
bounded magnitudes, both signs equally likely and increasing
virtual demands. It is a worst-case ratio in a finite-law
class, with no claim about typical values.

## What the comparison controls

At a given review, (541) cancels the predictable component
of the installed increment. With complete demand observation
**at the proposal** the residual variance would be
$\operatorname{Var} u$ by (192). With private demand it is
$\operatorname{Var}\lambda$. Thus a private market at the
same signals retains at least a quarter of the variance
of the review displacement. With symmetric signs and
matched magnitude laws it also retains at most all of
that variance since both means vanish. The upper bound
in (548) in general compares **uncentered** moments, an
important distinction for highly predictable arrivals.
