# A constant-kernel obstruction for homogeneous terminal coordinates

12 December 2026. This is a restriction on linear pencils of witness
coordinates. It does not impose a lower bound on arbitrary quartic
definitions. The argument works with free public coefficients and
allows all linear changes of basis in the witness coordinates.

## A general lemma

Let k be an algebraically closed field of characteristic zero and
let \(L=k(t)\). Write v for order at \(t=0\). Fix
\(r\in L^\times\) with \(v(r)\) odd. Consider a terminal system with
witness vector \(x\in L^n\) and a scalar score h. Its rows are
\[
  (E_0+t E_1)x=0,\qquad
  Q_i(x)=c_i h \quad(1\le i\le q),
\]
where the two matrices have \(\ell\) rows and constant entries,
the \(Q_i\) are homogeneous quadratic forms over k, and \(c_i\in k\)
are not all zero. Such rows arise when the witnesses have weight one,
the score has weight two, and each public coefficient and each witness
has ordinary polynomial degree one. The score can itself be a
quadratic polynomial in public data. For the lemma it is treated as
a free scalar after checking the row shapes.

Assume that every solution at \(h=0\) has \(x=0\). Then
\[
                         n\le 2\ell+q .
\]
If also every solution with nonzero h has odd \(v(h)\), then
\[
                         n\le 2\ell+q-1 .
\]

Indeed \(W=\ker E_0\cap\ker E_1\) has dimension at least
\(n-2\ell\) over k. Every constant point of W solves all the linear
rows over L. A system of \(s<\dim W\) homogeneous positive-degree
forms on W has a nonzero common zero over k by the projective
dimension theorem, also when the forms are dependent. Apply this
first with all q forms to prove the first bound. For the second,
a constant invertible row operation makes the first \(q-1\) forms
independent of h and the last row \(Q'_q=h\). Apply the same
argument with \(q-1\) forms. At a nonzero common zero the last row
defines a constant h. The case \(h=0\) contradicts the first
assumption, and any nonzero constant h has order zero.

The same proof works with a matrix of arbitrary polynomial degrees
in t, replacing \(2\ell\) by the total number of scalar coefficient
rows, or more sharply by the rank of the vertically stacked matrices.
It also works over any constant field after passing to its algebraic
closure, provided the two solution assumptions hold there. In
particular, freely varying \(A,B\) can be treated by taking \(t=A\)
and including B in the field of constants, with \(r=A/B\) or
\(r=AB\). Additional coefficients may be held fixed in this way
only when the pencil and its claimed recovery remain valid.

## The common-scale terminal

The two standard forms of the test after rational rescaling are
\[
   U^2-V^2=r p^2,\qquad U^2-W^2=r q^2,\qquad
   h=\sigma VW .
\]
Here \(\sigma\in L^\times\) has even order for the even test and odd
order for the odd test. For a solution over L, the two differences
of squares force
\[
                        v(U)=v(V)=v(W).
\]
Otherwise one of the differences has finite even order, whereas
the corresponding right side has odd or infinite order. This also
proves that \(h=0\) forces all five coordinates to vanish. When h
is nonzero, its order has the parity of \(v(\sigma)\).

Consequently no six-coordinate realization of the displayed pencil
type with one linear row and three quadratic rows can realize the
even test by an invertible linear identification of its kernel with
the five displayed coordinates. The bound would read \(6\le5\).
For the odd test even a seven-coordinate realization with two
linear rows and three quadratic rows is impossible, since the
stronger bound would read \(7\le6\). The basis identification may
depend rationally on t. It may mix all five homogeneous directions.
The proof also allows arbitrary rational row operations on the
target equations. Its only requirement on recovery is that the
stated solution assumptions hold for the resulting pencil, including
the zero score.

## The alternative three quadrics

The same conclusion holds for the test
\[
 T^2-rY^2=2F,\qquad U^2-rX^2=2F,\qquad
 Z^2-(T+U)^2=F,\qquad h=\sigma F .
\]
In fact \(F=0\) first gives \(T=Y=U=X=0\) by parity, then
\(Z=0\). If \(v(F)\) is odd, the first two equations imply
\(2v(T),2v(U)>v(F)\) by parity within the two differences. This
contradicts the last difference. Thus \(v(F)\) is even when it
is finite, as needed.

## Scope

This argument does not exclude nonlinear or nonhomogeneous changes
of chart, equations with a nontrivial zero cone, maps defined only
on an open part of the generic fiber, or contact-dependent
constructions for which the coefficient matrices cannot be varied
along the stated pencil. It uses no arithmetic existence result or
conjecture. The checker verifies the two dimension inequalities for
the displayed sizes and tests their valuation implications on finite
patterns. The proof covers all orders.

## A lattice obstruction without a free pencil

There is a second argument when the equations are identified in
a specified integral basis. It works over \(F=k((t))\), or over any
discretely valued field containing k as a field of representatives
for its residue field. Let \(\mathcal O\) be the valuation ring and
\(\pi\) a uniformizer. Fix quadratic forms \(Q_i\) over k on an
ambient n-space. Let L be a d-plane over F on which the forms
have no common nonzero F-rational zero. Put
\[
  \Lambda=L\cap\mathcal O^n,\qquad
  L_0=\Lambda/\pi\Lambda\subset k^n.
\]
Then each k-linear subspace \(W\subset L_0\) on which all the
reduced forms vanish has
\[
                              \dim W\le n-d .
\]
Indeed \(\Lambda\) is free of rank d, and saturation gives the
displayed inclusion. The forms are constant so vanish identically
on \(W_F\). If its dimension exceeded \(n-d\), the intersection
\(L\cap W_F\) would contain a nonzero F-vector.

For example, one cannot express \(rF_i(x_1,x_2,x_3)\) by constant
quadratic forms on five linear coordinates, where \(v(r)\) is odd,
the coordinate embedding is arbitrary over F, and the \(F_i\)
are constant forms with no common projective zero over k. The
assertion remains valid after a change of equation basis in
\(\mathrm{GL}_q(\mathcal O)\). For an integral ambient vector with
nonzero x the minimum order of the forms is
\[
                        v(r)+2\min_j v(x_j),
\]
since the normalized x has nonzero reduction. This minimum is
nonnegative and odd. The reduced forms vanish on all of \(L_0\),
giving the contradiction \(3\le5-3\).

For the full five directions, consider three constant ambient
quadrics which on L give
\[
 \bigl(p^2-r(U^2-V^2),\quad q^2-r(U^2-W^2),\quad rVW\bigr)
\]
up to a change in \(\mathrm{GL}_3(\mathcal O)\), in coordinates
given by any F-linear isomorphism \(L\longrightarrow F^5\).
Their common F-zero is the origin by the parity proof above.
The minimum order of the three displayed forms is
\[
             \min(2v(p),2v(q),v(r)+2\min(v(U),v(V),v(W))).
\]
Indeed the ternary forms \(U^2-V^2,U^2-W^2,VW\) have no common
projective zero over k, and their scaled minimum has parity
opposite to the minimum from \(p^2,q^2\). Thus on \(\Lambda\)
both p and q are integral linear forms, and all scaled ternary
terms are divisible by \(\pi\). Reduction gives a subspace of
dimension at least \(5-2=3\) in \(L_0\) on which all three vanish.
Consequently \(n\ge8\). The choice of linear equations defining L
was unrestricted. They can depend on arbitrarily many public data.

The same applies to the alternative three quadrics, with ternary
forms \(T^2,U^2,Z^2-(T+U)^2\) and unweighted directions X,Y.
In that case take, for example,
\[
          (rT^2-Y^2,\quad rU^2-X^2,\quad r(Z^2-(T+U)^2)).
\]
Constant rescaling and subtracting twice the third equation from
the first two are permitted. These row-basis hypotheses matter.
The lattice argument alone does not treat arbitrary singular
changes of equations at the chosen branch. The preceding
constant-kernel argument permits such changes where a free
pencil is available.
