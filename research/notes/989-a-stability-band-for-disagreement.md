# A stability band for disagreement

In the departure model of [988](988-leaving-an-office-that-survives-departure.md)
too little disagreement can make leaving attractive.
Too much can produce the very same problem. Put
$J=\sum_i\|a_i\|^2$ and $r=\|P\|$.

## Two necessary tests in any number of dimensions

For any group $U$ of size $u$, apply (598) to its
complement. One obtains the **lower** constraint

$$
  d(U)\ge L(U)
      =-\tfrac u2 r^2+2u A_U\cdot P
                           +\tfrac{m-3u}{2}\|A_U\|^2 .         \tag{600}
$$

This follows by subtracting $C(N\setminus U)$ from
the fixed grand total and expanding the square.
For $m\ge4$, summing the singleton lower bounds
as well as the upper ones in (599) gives the band

$$
     \frac{m-2}{2m-3}r^2\ \le\ J\
                      \le\ \frac{2(m-2)}{m-3}r^2 .             \tag{601}
$$

Both thresholds are sharp, as shown below. In particular
at zero total **any** nonzero interests disrupt
stability when four or more owners can consider the
specified splits. The source is the attractive option
of a group leaving behind a single opponent, preserving
almost all of the offices for its own project. This
rules out the possibility raised at the end of 988 of
using arbitrary cancellations as a second repair.
It also rules out the one sufficient comparison (597)
across any **fixed** cut as a test of joint stability.

For comparison every profile is stable with suitable
division at two or three owners. For two use (597).
For three all the constraints are the singleton
intervals $L(\{i\})\le d_i\le C(\{i\})$ plus the
fixed total. The interval lengths are
$(\|P-a_i\|^2+(m-1)\|a_i\|^2)/2$ by (597), hence
nonnegative. The sum of the lower bounds is $r^2/2$
and that of the upper bounds at least $3r^2/2$ by
$J\ge r^2/3$. Choosing points to attain the total
proves the statement. It concerns available divisions,
not every agenda for selecting them.

## A complete case with two active public goals

Permit any number $m\ge4$ but only two members with
possibly nonzero public weights, $a_1,a_2$. All other
members still value private goods, operate productive
assets and can leave. In this case (601) is necessary
and sufficient. Indeed, let $d_1,d_2$ range within
the two singleton intervals. Give each of the other
members the same charge $z\in[-r^2/2,0]$. The attainable
total on the two active interests must meet

$$
  [L(\{1\})+L(\{2\}), C(\{1\})+C(\{2\})]
                           \ \cap\ [mr^2/2,(m-1)r^2] .        \tag{602}
$$

This intersection is nonempty. The upper charges
sum to $r^2+(m-3/2)J\ge mr^2/2$ by the lower
bound in (601), and the lower ones sum to
$r^2+(m-3)J/2\le(m-1)r^2$ by its upper bound.
The individual intervals again have nonnegative
length. Choose charges in (602) and set $z$ to
supply the required remaining total.

Every group with no active interest now meets the
upper cap zero. A group with both meets the upper
cap $(m-s/2)r^2$ since all omitted charges are at
least $-r^2/2$. For a group with one, both sides
of (598) are affine in the number of other zero
weights it includes. Its singleton and its largest
form satisfy (598) by that owner's upper and the
other owner's lower constraint. Interpolate to
get all the rest. This proves sufficiency against
**all** permitted splits.

For collinear weights $(1+y)P,-yP$, $r>0$, $y\ge0$,
the exact permissible opposition is therefore

$$
          y\ \le\ \tfrac12\left(\sqrt{3+4/(m-3)}-1\right).
                                                                    \tag{603}
$$

At equality the upper threshold in (601) is attained.
For every smaller positive $y$ the office can retain
two genuinely opposed terminal concerns even with
the option of leaving a complementary office afloat.
For larger $y$ no payment split works. Allowing
the remaining owners only private concerns is
substantive: other current members may still have
the ability to buy or accept a genuine public
concern at the next appointment.

## Sharpness of the lower threshold

Normalize $r=1$ and take nonnegative collinear shares
$x,y,\ldots,y$ summing to one with

$$
       y=\frac{1-\sqrt{(m-3)/(2m-3)}}m,\qquad x=1-(m-1)y .
$$

Then $J=(m-2)/(2m-3)$ by substitution. Give each
owner with share $a$ its maximum singleton charge
$c(a)=a+(m-3/2)a^2$. The sum is $m/2$ as required.
For a group of $u$ small owners the cap in (598)
exceeds or equals its charge since the difference is

$$
      u(u-1)\{y+[m-3(u+1)/2]y^2\}\ge0 .
$$

Indeed $u\le m-1$ and $m y<1$. For any group
containing the large owner apply (600) to its
$u$ omitted small owners. This requires

$$
      c(y)\ \ge\ -1/2+2u y+(m-3u)u y^2/2 .
$$

The right side is increasing up to $u=m-1$
since its derivative is bounded below there
by $y(2-5my/2)>0$, using
$my\le1-1/\sqrt5$. It is equal to $c(y)$ at
that endpoint by the singleton condition for
the large owner. This verifies all constraints
and proves sharpness of the lower bound as well.
The two numerical tests in (601) need not capture
every restriction on more general profiles.
