# Five parity-preserving sign quotients of the aligned BB surface

Applying the lead conic substitution to the [aligned BB construction](../../pole_parameters/aligned_bb_pole_20261210/README.md) gives a projective surface with coordinates
\([h:x:y:w:k:l]\). Throughout let \(R=ab\ne0\) and \(D=T^2-R\ne0\).
Its equations are
\[
 h^2=x^2+Rw^2=y^2+Rk^2,\qquad y^2=Rw^2+Dl^2.                \tag{1}
\]
In particular \(x^2=Rk^2+Dl^2\).

## Prepared points and chart choices

Assume \(T\ne0\), and let \(e=R/T^2\) be prepared as in BB v2 Lemma 2.2.
Here \(0<e<1\), its denominator is a square, its 2-adic valuation is
at least 3 and its squarefree part is 7 modulo 8. The aligned proof supplies
\(p,q\) after multiplying its two parameters by \(T\), with
\[
 (p^2+R)(q^2+R),\qquad D(p^2-R)(q^2-R)
\]
both nonzero rational squares. This proof depends on the argument of
Bhargava and Burungale, arXiv:2611.16130v2, Theorem 2.3. We assume
that input exactly as in the aligned proof.

For nonsquare \(D\) one has \(p+q\ne0\). Put
\[
 w=1,\quad x=\frac{pq-R}{p+q},\quad y=\frac{pq+R}{p+q},
 \quad k=\frac{p-q}{p+q},\quad
 h^2=\frac{(p^2+R)(q^2+R)}{(p+q)^2},
 \quad l^2=\frac{(p^2-R)(q^2-R)}{D(p+q)^2}.
\]
These quantities are rational, choosing rational roots, and \(w,k,l\)
are all nonzero. Indeed \(p=q\) would force \(D\) square. For square
\(D\), choose \(h=y=T, x=\sqrt D, w=l=1, k=0\), or interchange
\((x,k)\leftrightarrow(y,w)\) if the chart requires \(k\ne0\).
Either choice gives (1). Thus all the separate chart requirements
below can be met.

## Reduced tests

Indices in the left column indicate the two simultaneous sign changes.
Each test uses the indicated chart of (1). Requiring a square allows
zero in every row. The last column needs its displayed product to be
a rational square. Rows obtained by exchanging \((x,k)\) and \((y,w)\)
are included for clarity.

| Changed signs | Chart | Equation | Square |
|:--|:--|:--|:--|
| \(h,w\) | \(l=1\) | \(x^2-D=Rk^2\) | \(R(y^2-D)(x^2+y^2-D)\) |
| \(h,k\) | \(l=1\) | \(y^2-D=Rw^2\) | \(R(x^2-D)(x^2+y^2-D)\) |
| \(h,l\) | \(w=1\) | \(x^2+R-y^2=Rk^2\) | \(D(x^2+R)(y^2-R)\) |
| \(x,l\) | \(k=1\) | \(h^2-y^2=R\) | \(D(h^2-Rw^2)(y^2-Rw^2)\) |
| \(y,l\) | \(w=1\) | \(h^2-x^2=R\) | \(D(h^2-Rk^2)(x^2-Rk^2)\) |

Indeed square roots on the covering surface are respectively
\(Rhw,Rhk,Dhl,Dxl,Dyl\). On each chart adjoining the product of
the changed coordinates to the unchanged ones gives all invariant
functions since the two individual squares are already polynomials
in the fixed coordinates. The equations therefore describe the
affine quotients, including zero-coordinate branches.

At any prime with \(v(R)=r\) odd, failure of
\(2v(T)<r\) forces \(v(D)=r\), including \(T=0\).
Use \(v(0)=+\infty\).

* For the first row \(2v(x)>r\). Otherwise the equation forces the
  even valuation \(2v(x)<r\) to equal the odd valuation of \(Rk^2\),
  which is impossible also at \(k=0\). Thus both other factors
  besides \(R\) have the same finite valuation \(\min(2v(y),r)\).
* In the third row put \(A=x^2+R=y^2+Rk^2\),
  \(B=y^2-R=x^2-Rk^2\). If \(2v(x)<r\), then
  \(v(A)=2v(x)\), forcing \(2v(y)=2v(x)\), so \(v(B)=v(A)\).
  If \(2v(x)>r\), then \(v(A)=r\), so \(2v(y)>r\) and
  \(v(B)=r\). The terms \(Rk^2\) and \(y^2\) cannot have a finite tie.
* In the fourth row \(v(h)=v(y)<r/2\), hence the two factors after
  \(D\) have the same finite valuation \(\min(2v(h),v(Rw^2))\).

Consequently every square in the table has finite odd valuation at
a failing prime, a contradiction. This proves the exact parity
implication for arbitrary rational solutions. None of these equations
has yet been reduced here to six quadratic witnesses.

## Maximality among coordinate signs

There are exactly five nontrivial simultaneous sign changes preserving
the obstruction even over \(\mathbf C((t))\) with \(R=t,T=0,D=-t\).
Together with the identity they are precisely those in the table.
No rank-two subgroup of coordinate signs preserves it. This statement
concerns the **whole projective quotient**. Failure of this test alone
does not disprove global arithmetic properties of a smaller affine chart.

Put \(s^2=t\) and divide \(h,x,y\) by \(s\). Over the quadratic extension
we obtain a constant projective surface \(S\), with coordinate squares
the six linear forms
\[
 (K+W-L,\ K-L,\ W-L,\ W,\ K,\ L),\qquad
 (K,W,L)=(k^2,w^2,l^2).
\]
The twist under \(s\mapsto-s\) is the sign change \(\tau\) of
\(h,x,y\). The constant surface is allowed to be singular. A sign
change is taken modulo the common sign, which acts trivially.

For a coordinate-sign subgroup \(G\) the twisted projective quotient
has a \(\mathbf C((t))\)-point if and only if some \(\tau g\), \(g\in G\),
fixes a geometric point of \(S\). A fixed constant point gives such
a quotient point by descent. Conversely a point on the quotient lifts
over an algebraic closure, and after passing to a finite Puiseux
extension the lift has a specialization on \(S\) by properness.
A generator of the cyclic Galois group acting by a primitive root of
unity on the Puiseux parameter sends the untwisted lift to a
\(\tau g\)-translate, since geometric quotient fibres are single
orbits. It acts trivially on the residue field and specializes to
the same point. This proves the equivalence. The same necessity
argument works in residue characteristic different from two, without
Puiseux series, using an extension of the inertia element reversing
\(\sqrt{R}\) and adjoining \(\sqrt{-D/R}\) in the ground completion
when \(2v(T)>v(R)\) at an odd prime. Hensel's lemma supplies this
last root.

If the set of indices flipped by \(\tau g\) is \(I\), a fixed point
has support contained in \(I\) or its complement. Equivalently, one
of the two corresponding row sets of the six displayed linear forms
has rank less than three. For no fixed point, therefore, each set
must have size three and determinant nonzero. Direct enumeration,
recorded in `check_signs.py`, gives the identity and the five pairs
listed above. Every nonzero determinant used by these splittings has
absolute value one or two. The pairwise products of different
nonidentity survivors are all excluded, proving the rank assertion.

The natural permutation swapping \((x,k)\leftrightarrow(y,w)\)
adds no surviving element even when combined with signs.
Indeed its square flips the indices of either, neither or both
transposed pairs. For a surviving cyclic group this square must be
the identity or the class of \((h,l)\), hence the products of the
signs along the two cycles must agree. For common product \(-1\),
the twisted permutation has an \(i\)-eigenvector on those cycles
with \(K=-W\ne0, L=0\) and \(h=0\). For common product \(+1\), use
the eigenvalue on \(h\) and choose \(K=W=1,L=0,h^2=2\).
The two cycles admit the necessary relative signs in each case.
Both choices are fixed projective points over \(\mathbf C\).

## Reproduction

Run `python -B check_signs.py` with SymPy. It verifies the lift
identities symbolically, the determinant and subgroup enumeration,
and the two quotient algebra identities used in the notes. Local and
global claims require the arguments above. No record change is claimed.
