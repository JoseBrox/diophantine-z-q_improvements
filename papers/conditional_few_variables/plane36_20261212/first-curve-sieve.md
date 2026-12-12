# The first comparison blowup and prime sieve on a rational curve

**12 December 2026.** Use the notation of the
[exceptional-cover reduction](exceptional-covers.md).
This note concerns a fixed finite
list of rational contact curves and the first Vojta inequality on each
of them, including the separate call for every fixed m. The proof
uses the following conclusions of [the geometric argument](geometry.md).

* \(r=s+o\ge5\). For \(r=5,o=2\) at least one of the three
  simple marks is rational. This holds, for example, if the plane
  degree is at most two and the contacts are given by rational lines.
* For \(r=5,o=4\), at the variable prime \(\Lambda\) one can choose
  either two or three of the four odd marks, together forming a
  Galois-invariant set, which are missed by the reduction of t.
  If each of the zero and pole fibres consists of two simple points,
  take the one missed by the reduction. If one fibre consists of
  three simple points which are all ruled out by the large-prime
  lock, take those three.

The remaining exceptions of the product calls are fixed varieties to
which the [companion cover proof](exceptional-covers.md) applies. This note uses no effective
estimate for a newly varying number field.

The count s allows a simple contact mark at an even zero
of f off G. Such a hit also gives the gate comparison outside the
errors of the cover note. At a prime away from the support of u such a hit is
impossible outside the trace errors and primes of m. Indeed absent
a positive trace valuation the source gives positive order of X,
hence the comparison forces positive order of m. A positive trace
valuation must be even and at least two, so is already an error.
No comparison centre is blown up for this kind of mark. All other
counting below still applies, since its parameter in Section 3 is
finite and nonzero and its displayed norm with \(f_i=0\) cannot vanish.

## 1. First inequality

Write \(h=h(t)\) and \(U=h(u)\). Use the product of the t-line,
the carrier A, and the u-line. Use the r marks on the t-line, the
trace-zero divisor Z on A, and \(0,\infty\) on the u-line as boundary.
In the fixed-m call omit A and Z, with \(T=t_*(P_m)\) treated as
a fixed number. Blow up the closures of
\[
                      t=t_i,\qquad uT=f_i                   \tag{1}
\]
for each usable simple mark of nonzero image. On the open where
u and T are regular
units and the trace chart is defined, these are disjoint smooth
centres in just one boundary component each. Use a smooth resolution
that agrees with these blowups on that open. Take the reduced total
boundary except for the exceptional divisors dominating the indicated
centres. In particular take all strict transforms of the boundary.
The resulting log canonical divisor dominates the pullback of the
original one. Indeed the full reduced-boundary comparison follows by
pulling back logarithmic volume forms. Over the generic point of each
centre the discrepancy with full reduced boundary is one, exactly the
cost of removing its exceptional divisor. If necessary use a fixed
splitting field or a log crepant resolution of the transverse
intersections of the two elliptic graphs on A.

Twice fixed-field Vojta minus the height of the full t marks and Z
gives the lower expression
\[
           (r-4)h+h_Z-O(\epsilon(h+U+S_m))-O_\epsilon(1).
\]
The blowup height error is absorbed off proper subsets by bigness
of the pullback of the product ample height. All constants here
precede the choice of w and \(\Lambda\), except for harmless additive
finite support terms. In the fixed-m call omit \(h_Z,S_m\).
In a dyadic interval \(D\le\Lambda\le2D\) write \(L_D=\log D\).
Let \(j_\ell\) be the total contact order of the marked t divisor
at a rational prime, using primitive binary forms over the rationals
for each orbit of marks. Finite changes of models can affect only
a bounded additive term in the order sums.

At a good prime the upper expression has contribution at most
\[
  \big(2\,\mathbf1_{\rm hit}-j_\ell-z_\ell\big)\log\ell ,
\]
where \(z_\ell\) is the order on Z, or zero in the fixed-m argument.
A positive contribution away from the support of u would require an
isolated order-one hit. A simple hit at an odd mark alone and a
simple hit of Z alone are both impossible by parity in
\(f(t)=uT\xi_0^2\), since the trace poles have even orders. At a
simple contact alone, outside the errors allowed in the companion
note, \(uT\equiv f_i\) and the lift avoids the strict transform of
that mark. In local coordinates the two functions of (1) have orders
one and at least one, respectively. Their quotient in the blowup
chart leaves only the removed exceptional divisor. The excluded
simultaneous trace poles and input denominator errors cost at most
\(O(\epsilon S_m)+O_\epsilon(1)\). At \(\Lambda\) there is an odd
mark hit because \(v_\Lambda f\) is odd. The cost there is thus
at most \(\log\Lambda\). Other variable primes of u have total
radical at most \(\log |m|\). At every prime of order \(j_\ell\ge3\)
the contribution is at most \(-j_\ell\log\ell/3\). This remains
a valid deduction at fixed places, where the subtracted heights
retain all multiplicities and the truncated counts have bounded
cost. Archimedean local heights of the effective marked divisors
are bounded below.

It follows outside a fixed proper set that
\[
 (r-4)h+h_Z+\tfrac13\sum_{j_\ell\ge3} j_\ell\log\ell
    \le \log\Lambda+O(\log(2|m|))
       +O(\epsilon(h+U+S_m))+O_\epsilon(1).                   \tag{2}
\]
This call uses dimension four, or two with m fixed. In the fixed-m
case the constant may depend on the trace but the Vojta variety in
(1) can equivalently use the coordinate \(v=uT\), so all exceptional
data precede w. For rational tuples \(h_Z=S_m+O(1)\) with the
chosen ample height. Taking the small errors successively, we get
\[
        |m|=O(\sqrt{L_D}),\qquad
        h\le(1/(r-4)+\epsilon_0)L_D                         \tag{3}
\]
for any prescribed \(\epsilon_0>0\), after increasing the threshold.
In the separate call the label bound is automatic for each fixed m.
All tuple counts below are uniform in the indicated label range.
One can also deduce the same bound on m from the original carrier
height estimate with \(h(f)=(\deg f)h+O(1)\).

Every proper exception projects to a proper subset of the base
\(A\times\mathbf P^1_u\), or is generically finite over it by the
dimension bound. Adjoin (1) of the companion cover note to the
latter. For the separate fixed-m calls the base is the u-line.
The companion proof addresses these cases. Below we work off the
exceptions of (2).

## 2. Parity and elementary counting

Write \(t=[x:y]\) with coprime integers. The nonconstant f has the
form, up to a rational constant and a rational function square,
of a squarefree binary form P of even degree o. More precisely
the squareclass at a point away from the zeros and poles is
\(cP(x,y)\). We may change the parameter by any fixed rational
fractional linear transformation and choose no mark at infinity
when convenient. For \(o=0\) the odd valuation at \(\Lambda\)
already excludes the curve. Otherwise
\[
                      P(x,y)\in c_m\Lambda\mathbf Q^{\times2},
                                                                    \tag{4}
\]
where the nonzero rational \(c_m\) is fixed for the label, and
its numerator and denominator have size \(D^{O(1)}\) by (3) and
the canonical height bound. In particular for each m and t there
is at most one possible variable prime. Omit the prime support of
the traces and the labels in (3) when choosing \(\Lambda\). It costs
only \(O((\log D)^{3/2})\) primes. Include all fixed bad primes.
At any remaining prime the reduction can meet only one factor
of P, and away from the support of \(c_m\Lambda\) its order there
is even. In particular a Galois-stable block of factors missed at
\(\Lambda\) has value equal to a signed squarefree integer times
an integer square, with at most \(D^{o(1)}\) possibilities for that
squarefree integer by the elementary divisor bound.

If P is irreducible of positive even degree, the curve can be
excluded entirely by choosing one more fixed prime factor of w.
There is an element in the Galois group of the splitting field
composited with \(\mathbf Q(\sqrt{-14})\) which is a derangement
on the roots and acts nontrivially on the quadratic field. Indeed
the mean number of fixed roots outside the quadratic kernel is
two minus the number of orbits of that kernel by Burnside. If
there is no such derangement, every element outside fixes exactly
one point. But an element of two-power order outside exists by
taking the odd part power, and it fixes an even number of points on
an even set. This is impossible. Take a sufficiently large unramified
prime realizing the resulting class by Chebotarev. At this prime
the trace has even order by interchange of the two zero graphs
as in Smooth 38, and f has even order at every point by the absence
of rational odd roots modulo the prime. Putting this prime in w to
odd order contradicts the square identity. Do this at distinct
primes for the finite list, adjusting the final residue class of
\(\Lambda\) at 3 and 19 to compensate for the unit w. These
prime factors are chosen distinct from the [graph-lock primes](graph-locks.md).

For \(r\ge7\), simply count primitive pairs of height (3). There
are \(O(D^{2/3+2\epsilon_0})\), sufficient even after summing over m.
For \(r=6\) with P reducible use any irreducible factor B missed
at \(\Lambda\). For a possible signed squarefree part b, hold y
fixed and solve
\[
                         B(x,y)=bZ^2 .
\]
For nonzero y this is irreducible of degree two in Z over the field
of rational functions in x, since the nonconstant polynomial in
x has simple roots. We avoid infinity as above. There are
\(O(D^{1/2+\epsilon_0})\) values of y and \(|x|\) is bounded by the
same quantity. The determinant proof of Section 4 in the companion
note gives \(O(D^{1/3})\) solutions per y provided \(\epsilon_0\)
is small. To see the exponent, use primes of size \(D^{1/3}\)
and a sufficiently large fixed N, since
\((1/2+\epsilon_0)/2<1/3\). The variable Z and all coefficients
have size \(D^{O(1)}\). Thus the total is \(o(D/\log D)\).
Terms with y zero give at most one parameter.

## 3. Five marks, two of odd order

Use the irreducible exclusion or take a rational Möbius parameter
in which the two odd points are 0 and infinity. We still denote
it by \(x/y\). Invert if necessary, so \(\Lambda\mid x\).
We have
\[
              x=\Lambda a,\qquad y=b z^2>0,
   \qquad 0<|a|\ll D^{\epsilon_0},\qquad
                  z\ll D^{1/2+\epsilon_0}.
\]
The squarefree positive b is determined by m and a from (4).
Also \(h\ge\log\Lambda-O(1)\), so (2) implies that the
contribution of orders at least three for all simple marks is at
most \(\epsilon_1\log D\) for arbitrarily small fixed
\(\epsilon_1>0\), by taking the errors sufficiently small first.

Fix m, a and z. Put \(C_m=57w m^2T\). For each Galois orbit of
simple marks with primitive binary form B and representative
\(t_i\), consider the norm of
\[
                  C_m b z^2 t_i-a f_i .
\]
If this vanishes, \(t=(t_i/f_i)v\), a fixed graph as in the
companion note. Its composed f has odd order at zero, including
when the parameter was inverted. This graph can therefore be
included in the same [graph locks](graph-locks.md). Otherwise the norm, after
clearing denominators, is a nonzero integer of size \(D^{O(1)}\).
Each good prime dividing \(B(x,y)\) to order one divides this
integer by (2) of the companion note, or belongs to the support of
the label, fixed coefficients or the trace. If needed include the
supports of the two slot abscissae, of size \(D^{O(1)}\) in
product by the height bound. This accounts in particular for all
simultaneous poles and input denominator errors. The prime
\(\Lambda\) cannot divide the mark values at good reduction.
Thus we can write
\[
                  B(x,y)=d_B u_B^3 Z_B^2,
\]
where \(d_B\) is signed squarefree and supported on these possible
order-one primes, with \(D^{o(1)}\) choices, and
\(1\le u_B\le D^{\epsilon_1}\). Indeed put each odd exponent
at least three into the cubic factor once, and use (2). All
estimates also allow fixed denominators and supports.

Take a rational simple mark first, given by the linear form
\(B_1(X,Y)=c_1X+c_2Y\) with both coefficients nonzero. Its equation
expresses \(\Lambda\) as a quadratic polynomial in \(Z_1\),
where \(|Z_1|\ll D^{1/2+\epsilon_0}\). Substitute directly
\(x=(d_1u_1^3Z_1^2-c_2y)/c_1\) into the equation for
any other orbit \(B_2\). The resulting polynomial in \(Z_1\)
has degree \(2\deg B_2\) and simple roots, since the original
roots are distinct and none is the first mark. After clearing
denominators it equals a nonzero fixed multiple of \(Z_2^2\).
The preceding determinant estimate gives \(O(D^{1/3})\)
possibilities uniformly. Summing over the labels, a, z and the
two cubic and squarefree parts gives
\[
           O(D^{5/6+2\epsilon_0+2\epsilon_1+o(1)}),
\]
which is sufficient.

## 4. Five marks, four of odd order

By hypothesis take a block B of two or three odd marks missed by
\(\Lambda\), and write \(d=\deg B\). We explain the elementary
descent with controlled sizes, allowing B reducible. Choose
coordinates with no root at infinity and B integral, with leading
coefficient c. Use the degree d étale algebra L, the product of the
fields of the irreducible factors, and let \(\alpha\) be the tuple
of roots of the monic integral polynomial
\(c^{d-1}B(X/c,1)\). Then
\[
       \operatorname{Nm}_{L/\mathbf Q}(c x-\alpha y)
                              =c^{d-1}B(x,y).
\]
At every prime outside fixed support at most one prime ideal of L
can divide \(c x-\alpha y\), and it has residue degree one. Indeed
y must be a unit there and \(cx/y\) gives one simple rational
root, with no other factor meeting it. By (4) and the choice of B,
the ideal of this element is \(\mathfrak a\mathfrak b^2\) with
\(\mathfrak a\) squarefree supported over the fixed places and
the prime support of \(c_m\). There are \(D^{o(1)}\) choices for
\(\mathfrak a\) since the field degrees are fixed and the product
of possible rational primes is \(D^{O(1)}\).

Choose a fixed integral ideal representative \(\mathfrak c\) of
the inverse class of \(\mathfrak b\) from a finite list. Writing
\(\mathfrak b\mathfrak c=(z)\) gives
\[
                    c x-\alpha y=\delta z^2 ,
\]
where \((\delta)=\mathfrak a\mathfrak c^{-2}\) and z is integral.
Choose the generator \(\delta\) with each archimedean absolute
value comparable to the appropriate field-component norm to the
reciprocal field degree. This is the ordinary bounded fundamental
domain in the unit logarithm lattice, done component by component.
The finite quotient of units by squares permits adjustment by one
of finitely many unit factors and a reciprocal unit change in z.
Thus \(\delta\) has a bounded denominator and size \(D^{O(1)}\),
its archimedean absolute values are bounded below by a positive
constant, and every coordinate of z in a fixed integral basis has
size
\[
                             O(D^{1/2+\epsilon_0}).
\]
There are only \(D^{o(1)}\) choices of \(\delta\).

For \(d=3\) the requirement \(\delta z^2\in\langle 1,\alpha\rangle\)
is one nonsingular ternary quadratic condition on z. After splitting
the algebra it is diagonal with nonzero coefficients because a
linear relation killing \((1,1,1)\) and the three distinct entries
of \(\alpha\) has no zero coefficient. Count only projective
z, since the ratio x to y depends on these alone. Uniformly the
number of rational points on the conic of this height is
\(O(D^{2/3})\). For a direct proof use primes of size
\(D^{2/3}\) avoiding the nonzero discriminant of polynomial size.
There are \(O(D^{2/3})\) residue points. In each smooth class take
the \(2N+1\) monomials of degree N remaining after reduction by the
leading monomial of the conic equation. Determinants of these many
rows are divisible by \(p^{N(2N+1)}\) by the one-parameter
implicit expansion in a unit chart, scaling each row by a p-adic
unit. The absolute bound from the coordinates is
\((2N+1)!\,(O(D^{1/2+\epsilon_0}))^{N(2N+1)}\).
This gives a second equation independent modulo the conic, and
Bézout bounds the number per residue class. This proves the
required estimate.

For \(d=2\) solve for x and y as binary quadratic forms in the
coordinates \((z_1,z_2)\) of z. Their denominators divide a fixed
integer M. Write \(Q\) for the complementary binary quadratic of
the two odd marks, with integral coefficients. The integral quartic
\[
                  P_4(z_1,z_2)=Q(Mx,My)
\]
has polynomially bounded coefficients and nonzero discriminant.
Indeed in split coordinates the quadratic map is a fixed linear
change of the two squares, multiplied before that change by the
two entries of \(\delta\). Its branch values are precisely the
two roots of B, disjoint from Q. Moreover the discriminant of
the quartic equals a fixed nonzero constant times
\(\operatorname{Nm}(\delta)^6\). This follows by scaling the
split variables by the square roots of those two entries, using
the twelfth power of the determinant in the transformation law of a
binary quartic discriminant. Consequently any prime outside a
fixed list dividing this discriminant must divide B at
our original primitive pair and cannot divide Q there. Thus all
nonfixed prime divisors of the value of \(P_4\) are good reduction
primes of the quartic. At the fixed primes the orders of the
discriminant are uniformly bounded by the squarefree ideal formula
for \(\delta\).

By (4) we have
\[
      0\ne P_4(z_1,z_2)=\Lambda a W^2,\qquad
                   |a| W^2\ll D^{1+2\epsilon_0},
\]
with \(a\) signed squarefree, supported on a fixed list and
the primes of \(c_m\), hence with \(D^{o(1)}\) choices.
The size bound is from the original pair \((x,y)\). We may
suppose the two coordinates of z primitive up to bounded changes
of the constants. Indeed their gcd squared divides M since
\(Mx,My\) are integral quadratic forms in them. Divide it out,
keeping the primitive ratio which determines t. The fourth power
divided from \(P_4\) is a square supported at fixed primes, so it
is absorbed in W. Put \(N=|a| W^2\).

For \(N\le D^{1/2}\), use the sublevel bound
\(|P_4|\le 2D^{3/2}\). After one of finitely many unimodular changes
the coefficient of the fourth power of the first variable is a
nonzero integer. Fix the second variable. Factoring over the
complex numbers, a first variable in this range is within
\(O(D^{3/8})\) of one of four roots. Thus there are
\(O(D^{7/8+\epsilon_0})\) pairs in this range.

For larger N use \(P_4\equiv0\bmod N\). At prime powers dividing N
there are at most four projective roots at a good prime by Hensel,
and uniformly boundedly many at each fixed bad prime by the
discriminant bound. To see the latter, work in the two unit charts.
A primitive approximate root has derivative of bounded order once
the precision exceeds a fixed bound, by the resultant identity for
the two partial derivatives. A sufficiently precise root therefore
lifts to an exact local root with only a bounded loss of precision.
The number of possible residue classes is uniformly bounded,
also at smaller precision. Hence each N uses \(D^{o(1)}\)
rank-two lattices of determinant N. Each projective residue specifies
one linear congruence of that index by the Chinese remainder theorem.

The number of primitive pairs of size \(O(Y)\) in such a lattice
is \(O(1+Y^2/N)\). For a direct proof use the shortest nonzero
lattice vector of length l and the parallel lattice lines separated
by \(N/l\). If only the central line can meet the box there are
at most two primitive pairs. Otherwise \(l\ll Y\) and
\(N/l\ll Y\) for a nonempty box of this kind, so the counts of
lines and points per line multiply to \(O(Y^2/N)\). With
\(Y=D^{1/2+\epsilon_0}\), sum over positive W for fixed a. Up to
\(D^{o(1)}\) the resulting bound is
\[
     O(D^{1/2+\epsilon_0})+
       O\left(D^{1+2\epsilon_0}
          \sum_{|a|W^2>D^{1/2}} \frac1{|a|W^2}\right)
             =O(D^{3/4+2\epsilon_0}).
\]
All estimates retain a strict exponent saving after taking the
errors small, summing over m and the finitely many curves, and
including the \(D^{o(1)}\) choices. Together with the companion
cover analysis and the graph exclusions, this leaves a prime in the
required progression by the prime number theorem.
