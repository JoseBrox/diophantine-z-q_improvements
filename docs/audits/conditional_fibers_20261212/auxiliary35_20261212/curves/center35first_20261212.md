# Fixed-curve comparison and the first prime sieve

12 December 2026. This is the first-call argument for the central
chart, using the notation of the plane and threefold argument.
It uses one fixed rational function $t$ on the carrier for each of
the finitely many alternatives. The finite-cover and graph arguments
are separate.

## 1. The curve data

A fixed integral curve of genus at least two leaves only finitely
many normalization points by the assumed Vojta inequality over
the rationals. A singular image gives a fixed plane value as well.
Such values and curves of constant F are excluded by the large
height forced at $\Lambda$.

On the normalization of a fixed rational curve, use a rational
parameter $z=[x:y]$, with the letters x and y in this note
denoting primitive integers, independent of the affine plane
coordinate of the main proof. Without a rational normalization
point there is nothing to treat. Put
$$
  g(z)=1/F,\qquad
  u=k_*\Lambda/n^2,\qquad v=u t,\qquad
                   g(z)=v\, (n/W)^2 .                         \tag{1}
$$
The integer label n is nonzero and fixed up to its global sign.
The $o$ odd marks are the geometric points where g has odd order.
There are s additional comparison marks at values
$g_i=g(z_i)$. A simple hit with $g_i$ a unit off the carrier, label
and fixed supports gives
$$
                          u t\equiv g_i\bmod l .               \tag{2}
$$
In the local comparison these may come from any odd intersection
order of the primary product for which the gate applies, including
an odd tangency. Only the order of the hit at the point $z_i$ of
the normalization matters in this note. Marks with $g_i=0$ or $g_i=\infty$ at
even-order zeros or poles of g are allowed only under the stronger local
condition that simple hits there are impossible off the same
exceptional supports. At these marks no comparison center is needed. Take the Galois-stable lists
from the geometric argument. We use $r=s+o\ge5$ and the following
information.
* The odd marks have at least two Galois orbits. Indeed one must
  have odd primary-product order at the $\Lambda$ hit. At a fixed
  fresh inert prime with $v(k_*)$ odd and the prescribed opposite
  parity condition on $\chi$, the order of g is odd and the
  primary-product order is even. These two types are Galois
  invariant. To use a fresh prime after all curve data have been
  chosen, take it off the finite bad supports so that all orders
  and distinct images on the normalization spread out. The same
  parity conclusion holds then for each good reduction of a point:
  at an odd-order source hit the parameter order is odd too.
* In the case $r=5,o=4$, one may choose a Galois-stable block of
  two or three of the odd marks missed by reduction at $\Lambda$.
  If the hit mark is rational, the complementary three always
  suffice. With a two-point orbit hit, its complement of size two suffices.
  A larger hit orbit would have to be a cubic consisting of all
  odd-primary odd-source marks, since there is also a mark of the other
  type. This is excluded by the separate inert and split
  Frobenius argument, using an auxiliary prime for that orbit.

For $r=5,o=2$ this proof does not require the three comparison
marks to include a rational one. The extra cubic case uses the
projective determinant argument below.

## 2. First Vojta estimate

Take the product of the z-line, the carrier $\mathcal A$ and
the u-line. Use the r marks on the first factor, the reduced
zero divisor Z and the reduced pole divisor P on the carrier,
and $0,\infty$ on the last line. The total dimension is four.
On the open where $u,t$ are regular units and the carrier avoids
the other discarded incidences, blow up the disjoint smooth centers for the nonzero finite comparison values
$$
                        z=z_i,\quad u\,t=g_i .
$$
Each lies in a single boundary component. Resolve the closures,
keeping the smooth blowups on that open. Take the reduced total
boundary except for the components dominating the displayed
centers above the open. The resulting log canonical divisor is at
least the pullback of the previous one. With full boundary this is
the logarithmic discrepancy inequality, and at each omitted divisor
the discrepancy is exactly one.

Apply twice the fixed-field truncated Vojta bound and subtract
the original full heights of the r marks, Z and P. The lower
expression up to errors is
$$
                      (r-4)h+S+h_P ,
$$
where $h=h(z)$ and $S=h_Z$. Pullbacks of the product ample height
are big, so all error heights on resolutions can be absorbed
off proper subsets. At each good rational prime l write $j_l$
for the total order of the r marks, computed by the primitive
binary forms for their individual Galois orbits. Write $z_l,p_l$
for the respective local orders of Z and P. In logarithmic units
the upper expression contributes at most
$$
            2{\bf1}_{\rm hit}-j_l-z_l-p_l .
$$
An isolated simple odd-mark hit or Z hit is impossible away
from the support of u, by parity in (1). The poles of t have order
two. The cost of isolated simple P hits is bounded above by
$h_P+O(1)$. At a simple comparison hit of nonzero finite image off the other supports,
(2) implies that the lift avoids the strict transform of the
marked component. Indeed the two generators of the center have
orders one and at least one, respectively. All simultaneous
incidence errors from the carrier have cost at most
$\epsilon S+O_\epsilon(1)$ as in the main height argument.
The only varying supports of u are $\Lambda$ and primes of n.
An odd mark occurs at $\Lambda$, so the cost there is at most
$\log\Lambda$. The other primes cost at most $O(\log(2|n|))$.
Whenever $j_l\ge3$ one may deduct $j_l\log l/3$ from these
bounds. At fixed places this follows as well from the untruncated
subtracted heights and the bounded truncated terms. Archimedean
heights of effective divisors are bounded below. We obtain
$$
 (r-4)h+S+\tfrac13\sum_{j_l\ge3} j_l\log l
 \le \log\Lambda+O(\log(2|n|))
  +O(\epsilon(h+S+h(u)))+O_\epsilon(1).                         \tag{3}
$$
In the separate call for a fixed label use the z-line and the
v-line, omitting the carrier. The constant may depend on the
label, but the exceptional data are independent of $k_*,\Lambda$.
That call gives (3) without S.

In a dyadic interval $D\le\Lambda\le2D$, after shrinking errors
we deduce for every prescribed $\epsilon_0>0$
$$
    |n|\ll\sqrt{\log D}, \qquad
    h\le(1/(r-4)+\epsilon_0)\log D .                            \tag{4}
$$
In particular all fixed carrier height supports in this range
have product of size $D^{O(1)}$. This includes the support of
the reduced pole divisor, not just the value of the rational
function t. A proper exception to (3) has proper projection to
the carrier and u-line, or is generically finite over them.
The companion cover argument, adjoining the square identity in
(1) when necessary, deals with both types. The same alternatives
hold over the v-line in the fixed-label call. The rest of the
present note treats (4) off those exceptions.

The genus-one normalization case needed above has a simpler proof.
If $o=0$ the odd valuation at $\Lambda$ rules it out. Otherwise
use only the odd marks on the genus-one factor and Z and P on
the carrier, with no u-line. The identical parity estimate gives
$o h_C+S\le\log\Lambda+\epsilon(h_C+S)+O_\epsilon(1)$,
where $h_C$ is a degree-one height from a rational origin.
Without such an origin only singular images must be considered.
The proper exceptions project properly to the carrier or are
generically finite over it, as treated in the main plane argument.
The separate fixed-label call gives the corresponding bound without S.
There are only $D^{o(1)}$ rational points of this height on each
fixed elliptic curve by Mordell–Weil and the positive definite
canonical height. Each choice of label and curve point determines
at most one prime $\Lambda$ by the squareclass in (1). As before,
computing a rank is not required: the points below an explicit
height bound can be enumerated for an individual candidate prime.

## 3. Parity and elementary counts

Up to a constant and a rational function square, g is given by a
squarefree integral binary form P of even degree o. In the rest
of this note P denotes this form, not the carrier pole divisor.
Thus
$$
                      P(x,y)\in c_n\Lambda\,\mathbf Q^{\times2}  \tag{5}
$$
where the rational number $c_n$ has numerator and denominator of
size $D^{O(1)}$. We may take no mark at infinity by changing
coordinates, except where we explicitly assign two marks there
and at zero. Each parameter value and label determine at most
one variable prime by (5). Exclude from the available primes
the supports of the labels and carrier data in (4), at cost
$O((\log D)^{3/2})$ primes, and all fixed bad places. A prime
outside the fixed discriminant and resultant supports can meet
only one odd mark. Consequently the value of a Galois-stable block
missed by $\Lambda$ is a signed squarefree integer times a square,
where the squarefree factor is among $D^{o(1)}$ possibilities
by (5) and the elementary divisor bound.

For $r\ge7$ count primitive pairs directly. There are
$O(D^{2/3+2\epsilon_0})$ by (4). For $r=6$, take any missed
irreducible block B from the two or more odd-mark orbits.
For each squarefree factor b and fixed nonzero y solve
$$
                         B(x,y)=bZ^2 .
$$
The polynomial is irreducible of degree two in Z over the field
of rational functions in x, since $B(x,y)$ has distinct roots.
Use the affine determinant estimate of Section 4 of the cover
argument with $\lvert x\rvert\ll D^{1/2+\epsilon_0}$ and
$\lvert Z\rvert\ll D^{O(1)}$. Primes of size $D^{1/3}$ suffice
since $(1/2+\epsilon_0)/2<1/3$. Thus there are $O(D^{1/3})$
possibilities per y, uniformly over all coefficients. Summing
over the $O(D^{1/2+\epsilon_0})$ values of y, labels and squarefree
factors gives $o(D/\log D)$ primes. A zero y gives at most one
projective value.


## 4. Five marks with two odd marks

Both odd marks are rational by the distinct parity types. Use a
rational Möbius parameter placing them at zero and infinity.
Invert the parameter if necessary to have $\Lambda\mid x$.
Formulae (4), (5) now give
$$
     x=\Lambda a,\quad y=bz_0^2>0,\quad
      0<|a|\ll D^{\epsilon_0},\quad
      z_0\ll D^{1/2+\epsilon_0}.
$$
The positive squarefree integer b is determined by the label and
a. Since $h\ge\log\Lambda-O(1)$, (3) bounds the sum of orders
at least three by $\epsilon_1\log D$ for any prescribed small
$\epsilon_1>0$, with the initial errors chosen sufficiently small.

Fix $n,a,z_0$ and put $C_n=k_*t/n^2$. For each orbit of comparison
marks, with primitive binary form B and representative $z_i$, take
the norm over its field of definition of
$$
                         C_n y z_i-a g_i .                    \tag{6}
$$
At $g_i=\infty$ replace (6) by the nonzero constant 1, since
no good simple hit at this mark is allowed. If (6) vanishes, then $g_i\ne0$ and
$x/y=(z_i/g_i)v$. This is a fixed graph as in the companion
cover analysis, with odd order of the composed g at zero.
Include it among the graphs to which the local exclusion is
applied. Otherwise the norm, after clearing denominators, is a
nonzero integer of size $D^{O(1)}$. Every prime giving order
one in $B(x,y)$ divides that integer or is in the fixed, label
or carrier supports. Indeed at a good place the congruence
$x\equiv y z_i$ and (2) give (6) modulo a place over that prime.
At a zero- or pole-value mark a good simple hit is impossible outside
these supports. By coprimality of x,y and the fixed incidences,
$\Lambda$ cannot divide any of the B at a good place.
We may therefore write
$$
                         B(x,y)=d_B u_B^3 Z_B^2,              \tag{7}
$$
where $d_B$ is signed squarefree with $D^{o(1)}$ choices by
the divisor bound and $1\le u_B\le D^{\epsilon_1}$. Each odd
exponent at least three is absorbed by using that prime once
in the cubic factor and the rest in the square.

If there is a rational comparison mark, solve its linear equation
(7) for x as a quadratic polynomial in $Z_1$, with
$|Z_1|\ll D^{1/2+\epsilon_0}$. Substituting into a second orbit
equation gives a polynomial in $Z_1$ of degree twice the second
orbit size, equal to a nonzero constant times $Z_2^2$. The
roots are simple because no other orbit contains the first
point. The determinant estimate used in Section 3 gives
$O(D^{1/3})$ possible pairs. Summing over n, a, $z_0$ and the
two cubic and squarefree parts yields
$O(D^{5/6+2\epsilon_0+2\epsilon_1+o(1)})$ possibilities.

### A cubic orbit

If all three comparison marks form a single orbit, let B be
their cubic. Write c for its leading coefficient and $\alpha$
for a root of $c^2 B(X/c,1)$, so
$$
 \operatorname{Nm}(c x-\alpha y)=c^2B(x,y).
$$
Use the ideal descent of Section 5 with the fixed support enlarged
by the primes of $d_B u_B$ in (7). It produces
$$
               c x-\alpha y=\delta Z^2,\qquad
                   Z\in\mathcal O_{\mathbf Q(\alpha)} .
$$
For each choice of $d_B,u_B$ there are only $D^{o(1)}$ possible
$\delta$, of polynomially bounded coefficients and bounded
denominators. The three coordinates of Z in an integral basis
are $O(D^{1/2+\epsilon_0})$ by the same unit reduction.

Unlike the homogeneous descent in Section 5, y is fixed here.
Use homogeneous coordinates $[Z:s]$ in projective three-space,
with the required solutions in the affine chart $s=1$. The two
nonconstant coordinates of
$$
                     \delta Z^2+\alpha y s^2
$$
in a rational basis beginning with 1 must vanish. These two
quadrics cut out a smooth geometrically integral curve of degree
four. Over the splitting field the equations express equality
of the three entries $\delta_i Z_i^2+\alpha_i y s^2$.
Smoothness follows from their Jacobian. At $s=0$ the three
$Z_i$ are nonzero. At $s\ne0$ at most one $Z_i$ can vanish, by
the distinct conjugates of $\alpha$ and $y\ne0$. At each point
the two rows of partial derivatives are independent. There is
no common surface component since over $s=1$ the projection
to the common entry has finite fibers, and the part at infinity
is finite. The smooth complete intersection is geometrically
connected, hence integral. Equivalently, on the affine chart
it is obtained by adjoining three independent square roots of
linear polynomials in the common entry with distinct roots.

Uniformly it has $O(D^{1/3})$ rational points of this size.
Choose a good prime $p\asymp D^{1/3}$ outside the support of
the basis, the conjugate differences, y and the norms of the
$\delta$ entries. These exceptional factors have polynomial size,
so such a prime exists. There are $O(p)$ residue points by the
degree-four bound (or the smooth genus-one estimate). For
a sufficiently large fixed N, use $4N$ monomials of degree N
giving a basis of the homogeneous coordinate ring in that
degree. The Hilbert function $4N$ follows from the two
quadrics of a complete intersection. In each smooth residue
class, use an affine unit chart and one local parameter. The
determinant of any $4N$ evaluation rows is divisible by
$p^{4N(4N-1)/2}$ by the integral implicit expansion, after
multiplying rows by p-adic units to use the chosen chart.
Its absolute bound from primitive coordinates is
$$
       (4N)!\,(O(D^{1/2+\epsilon_0}))^{4N^2}.
$$
For sufficiently small $\epsilon_0$ and fixed large N this is
less than the indicated divisor. Thus the rational evaluation
rows have deficient rank, providing an additional equation
not vanishing on the whole curve. Bézout bounds the number
of points in that class by $4N$. Each point in the required
chart determines x and hence $\Lambda$. Summing over n, a,
$z_0,d_B,u_B,\delta$ gives
$O(D^{5/6+2\epsilon_0+\epsilon_1+o(1)})$ possible primes.


## 5. Five marks with four odd marks and the ideal descent

We use the descent of Plane 36, with the notation of (5). For
the cubic comparison case above the same ideal step applies using
(7), with the support enlarged by the primes of $d_B u_B$ and
the cubic variable written Z.

By hypothesis take a block B of two or three odd marks missed by
$\Lambda$, and write $d=\deg B$. We explain the elementary
descent with controlled sizes, allowing B reducible. Choose
coordinates with no root at infinity and B integral, with leading
coefficient c. Use the degree d étale algebra L, the product of the
fields of the irreducible factors, and let $\alpha$ be the tuple
of roots of the monic integral polynomial
$c^{d-1}B(X/c,1)$. Then
$$
       \operatorname{Nm}_{L/\mathbf Q}(c x-\alpha y)
                              =c^{d-1}B(x,y).
$$
At every prime outside fixed support at most one prime ideal of L
can divide $c x-\alpha y$, and it has residue degree one. Indeed
y must be a unit there and $cx/y$ gives one simple rational
root, with no other factor meeting it. By (5) and the choice of B,
the ideal of this element is $\mathfrak a\mathfrak b^2$ with
$\mathfrak a$ squarefree supported over the fixed places and
the prime support of $c_n$. There are $D^{o(1)}$ choices for
$\mathfrak a$ since the field degrees are fixed and the product
of possible rational primes is $D^{O(1)}$.

Choose a fixed integral ideal representative $\mathfrak c$ of
the inverse class of $\mathfrak b$ from a finite list. Writing
$\mathfrak b\mathfrak c=(z)$ gives
$$
                    c x-\alpha y=\delta z^2 ,
$$
where $(\delta)=\mathfrak a\mathfrak c^{-2}$ and z is integral.
Choose the generator $\delta$ with each archimedean absolute
value comparable to the appropriate field-component norm to the
reciprocal field degree. This is the ordinary bounded fundamental
domain in the unit logarithm lattice, done component by component.
The finite quotient of units by squares permits adjustment by one
of finitely many unit factors and a reciprocal unit change in z.
Thus $\delta$ has a bounded denominator and size $D^{O(1)}$,
its archimedean absolute values are bounded below by a positive
constant, and every coordinate of z in a fixed integral basis has
size
$$
                             O(D^{1/2+\epsilon_0}).
$$
There are only $D^{o(1)}$ choices of $\delta$.

For $d=3$ the requirement $\delta z^2\in\langle 1,\alpha\rangle$
is one nonsingular ternary quadratic condition on z. After splitting
the algebra it is diagonal with nonzero coefficients because a
linear relation killing $(1,1,1)$ and the three distinct entries
of $\alpha$ has no zero coefficient. Count only projective
z, since the ratio x to y depends on these alone. Uniformly the
number of rational points on the conic of this height is
$O(D^{2/3})$. For a direct proof use primes of size
$D^{2/3}$ avoiding the nonzero discriminant of polynomial size.
There are $O(D^{2/3})$ residue points. In each smooth class take
the $2N+1$ monomials of degree N remaining after reduction by the
leading monomial of the conic equation. Determinants of these many
rows are divisible by $p^{N(2N+1)}$ by the one-parameter
implicit expansion in a unit chart, scaling each row by a p-adic
unit. The absolute bound from the coordinates is
$(2N+1)!\,(O(D^{1/2+\epsilon_0}))^{N(2N+1)}$.
This gives a second equation independent modulo the conic, and
Bézout bounds the number per residue class. This proves the
required estimate.

For $d=2$ solve for x and y as binary quadratic forms in the
coordinates $(z_1,z_2)$ of z. Their denominators divide a fixed
integer M. Write $Q$ for the complementary binary quadratic of
the two odd marks, with integral coefficients. The integral quartic
$$
                  P_4(z_1,z_2)=Q(Mx,My)
$$
has polynomially bounded coefficients and nonzero discriminant.
Indeed in split coordinates the quadratic map is a fixed linear
change of the two squares, multiplied before that change by the
two entries of $\delta$. Its branch values are precisely the
two roots of B, disjoint from Q. Moreover the discriminant of
the quartic equals a fixed nonzero constant times
$\operatorname{Nm}(\delta)^6$. This follows by scaling the
split variables by the square roots of those two entries, using
the twelfth power of the determinant in the transformation law of a
binary quartic discriminant. Consequently any prime outside a
fixed list dividing this discriminant must divide B at
our original primitive pair and cannot divide Q there. Thus all
nonfixed prime divisors of the value of $P_4$ are good reduction
primes of the quartic. At the fixed primes the orders of the
discriminant are uniformly bounded by the squarefree ideal formula
for $\delta$.

By (5) we have
$$
      0\ne P_4(z_1,z_2)=\Lambda a W^2,\qquad
                   |a| W^2\ll D^{1+2\epsilon_0},
$$
with $a$ signed squarefree, supported on a fixed list and
the primes of $c_n$, hence with $D^{o(1)}$ choices.
The size bound is from the original pair $(x,y)$. We may
suppose the two coordinates of z primitive up to bounded changes
of the constants. Indeed their gcd squared divides M since
$Mx,My$ are integral quadratic forms in them. Divide it out,
keeping the primitive ratio which determines the curve parameter. The fourth power
divided from $P_4$ is a square supported at fixed primes, so it
is absorbed in W. Put $N=|a| W^2$.

For $N\le D^{1/2}$, use the sublevel bound
$|P_4|\le 2D^{3/2}$. After one of finitely many unimodular changes
the coefficient of the fourth power of the first variable is a
nonzero integer. Fix the second variable. Factoring over the
complex numbers, a first variable in this range is within
$O(D^{3/8})$ of one of four roots. Thus there are
$O(D^{7/8+\epsilon_0})$ pairs in this range.

For larger N use $P_4\equiv0\bmod N$. At prime powers dividing N
there are at most four projective roots at a good prime by Hensel,
and uniformly boundedly many at each fixed bad prime by the
discriminant bound. To see the latter, work in the two unit charts.
A primitive approximate root has derivative of bounded order once
the precision exceeds a fixed bound, by the resultant identity for
the two partial derivatives. A sufficiently precise root therefore
lifts to an exact local root with only a bounded loss of precision.
The number of possible residue classes is uniformly bounded,
also at smaller precision. Hence each N uses $D^{o(1)}$
rank-two lattices of determinant N. Each projective residue specifies
one linear congruence of that index by the Chinese remainder theorem.

The number of primitive pairs of size $O(Y)$ in such a lattice
is $O(1+Y^2/N)$. For a direct proof use the shortest nonzero
lattice vector of length l and the parallel lattice lines separated
by $N/l$. If only the central line can meet the box there are
at most two primitive pairs. Otherwise $l\ll Y$ and
$N/l\ll Y$ for a nonempty box of this kind, so the counts of
lines and points per line multiply to $O(Y^2/N)$. With
$Y=D^{1/2+\epsilon_0}$, sum over positive W for fixed a. Up to
$D^{o(1)}$ the resulting bound is
$$
     O(D^{1/2+\epsilon_0})+
       O\left(D^{1+2\epsilon_0}
          \sum_{|a|W^2>D^{1/2}} \frac1{|a|W^2}\right)
             =O(D^{3/4+2\epsilon_0}).
$$
All estimates retain a strict exponent saving after taking the
errors small, summing over n and the finitely many curves, and
including the $D^{o(1)}$ choices. If the separate cover and graph exclusions hold and the stated hypotheses on marks and missed blocks are met, this leaves a prime in the required progression by the prime number theorem. See the [audit](README.md) for the precise scope.
