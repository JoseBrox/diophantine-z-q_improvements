# Can the reciprocal already in the comparison matrix save a terminal variable?

**13 December 2026. A restriction on a six-variable quartic approach.** The current centered quartic supplies three quantities \(A,B,T\) with \(BT=\gamma^2 A^2\). For \(r=B/A\), these supply a row linear in the terminal variables with coefficients in the span of \(1,r,r^{-1}\), up to a common factor. This is a quadratic family of hyperplanes after clearing r. It falls outside the dimension obstruction for a linear family.

Here we rule out using that row in either of two homogeneous six-variable implementations. The proof even permits arbitrary rational changes of basis of the five remaining witnesses and arbitrary rational combinations of the three homogeneous equations, including changes singular at zero. The result concerns the stated families with r varying freely. It gives no lower bound for arbitrary quartic definitions. The argument works with free public coefficients and the indicated identities after restriction to the hyperplane. It need not apply to a construction valid only on special public data.

## 1. Precise statement

Let k be an algebraically closed field of characteristic zero and \(K=k(r)\). Let \(L_0,L_1,L_2\) be constant linear forms in six variables, and put
\[
                        L(r)=L_0+rL_1+r^2L_2\ne0 .
\]
There are no three constant homogeneous quadrics in the six variables whose common zero scheme on \(L(r)=0\), over K, becomes either of the following projective schemes by a K-linear isomorphism of the underlying five-dimensional vector spaces.
\[
 \begin{array}{ll}
 \text{I.}& U^2-V^2=r p^2,\quad U^2-W^2=r q^2,\quad VW=0,\\[2pt]
 \text{II.}& T^2=rY^2,\quad U^2=rX^2,\quad Z^2=(T+U)^2.
 \end{array}
\]
These are the zero-score fibers of the common-scale product and the aligned torus test, respectively. A scale with \(r\) replaced by \(1/r\) has the same obstruction by rescaling the two square coordinates. We treat ordinary homogeneous systems, with no division by the score.

In either case there is no K-point, since r is nonsquare. In I a vanishing V forces \(U=p=0\) and then \(W=q=0\), using that \(-1\) is a square in k. The other choice is symmetric. In II all five entries vanish. Consequently no nonzero constant vector in the common kernel of the three linear forms can annihilate all three constant quadrics. By projective dimension this forces the \(L_i\) to be independent.

## 2. A second root on each component

Let S be the zero scheme of the three constant quadrics in \(\mathbf P^5\). The three linear forms define a finite morphism
\[
                  S\longrightarrow\mathbf P^2,\qquad
                  x\longmapsto[L_0(x):L_1(x):L_2(x)].
\]
There is no base point, and the pullback of a line is ample, so no complete curve can be contracted. Every component has dimension at least two by the number of equations, hence maps onto the plane. In the plane coordinates the hyperplane condition is that the quadratic polynomial with those three coefficients, in increasing order, have root r.

Over \(k(a)\), \(a^2=r\), the section in I consists of four smooth conics. They are the two conics \(V=0,\ U=\pm a p\) and the two \(W=0,\ U=\pm a q\), each with the remaining quadratic relation. In II it consists of eight lines. Every such component maps to the line of polynomials with root r with degree its ordinary projective degree, since the map is by linear forms. On this line the other root s is a projective coordinate.

In the function field of any one component s is a square. To see it, the same six coordinates lie in the hyperplane with parameter s, which is transcendental over k. Evaluate the given K-linear identification there. If s were nonsquare in this field, the anisotropy argument of §1 at s would give a contradiction. This immediately rules out II, because the other root has degree one on a line.

## 3. The surface forced by the conics

In I use the conic \(V=0,\ U=a p\), called the horizontal conic. On it s has degree two and is a square. Thus \(s=b^2\) for a rational parameter b of degree one on the conic over \(k(a)\). The point of S so obtained gives a dominant map from \(\mathbf P^1_a\times\mathbf P^1_b\) to a surface component \(S_0\) of S. Its composite to the plane is
\[
                   [a^2b^2:-(a^2+b^2):1].
\]
This is a finite map of degree eight, using the bihomogeneous forms of bidegree \((2,2)\). The map to \(S_0\) extends everywhere. On the inverse image of each affine open of the plane the regular functions from its finite preimage in \(S_0\) are integral over the plane coordinates. Their rational pullbacks are regular by normality of the product. In particular the six ambient coordinates pull back to sections of \(\mathcal O(2,2)\) with no common zero. Normalize the three displayed forms exactly as above.

In fact the map to \(S_0\) is birational. Write F for the image of \(k(S_0)\) in \(k(a,b)\). We have \(F(a^2)=k(a,b)\), since the ambient point and the root \(a^2\) recover a as \(U/p\) and then the chosen rational parameter b on the conic. If F is smaller, this is a quadratic extension, and the nonidentity automorphism must interchange \(a^2,b^2\). It sends \((a,b)\) to \((\epsilon b,\epsilon a)\) with the same sign \(\epsilon=\pm1\), since it is an involution. Hence the morphism to \(S_0\) is invariant under that swap. At \((a,-\epsilon a)\) its value is therefore fixed under \(a\mapsto-a\), giving a \(k(r)\)-point on the section with root r. This is impossible by §1.

The section at the second root \(b^2\) must generically be on a conic of the other type, \(W=0\). Otherwise the incidence space obtained by adjoining a root whose point is on a V-zero conic would have degree two over \(S_0\), contrary to birationality. Explicitly, the two V-zero conics form a single irreducible family over \(k(r)\) because conjugation exchanges them, and its function field is exactly \(k(a,b)\) above. A second V-zero root at the generic point would supply two distinct points of this family over that point. Choose the sign of b so \(U=b q\) in the identification at the second root. The horizontal and vertical identifications use the same rational change of coordinates at their respective parameters.

## 4. The six-dimensional linear system

Let \(\mathcal E\) be the span over k of the pulled-back ambient forms on the affine chart with coordinates a,b. It has dimension at most six and contains
\[
                   1,\quad a^2+b^2,\quad a^2 b^2.                \tag{1}
\]
Use an independent parameter r, extending to \(k(r)\) for all the following linear combinations. The ambient linear forms inducing \(U,V,W,p,q\) may be lifted from the hyperplane. Their values as sections of bidegree at most \((2,2)\) are determined by their restrictions to \(a^2=r\) and \(b^2=r\), up to a multiple of
\[
                 (a^2-r)(b^2-r),
\]
which lies in the span of (1). Indeed the difference vanishes on all four lines, hence is divisible by this product. Thus every interpolant of this degree belongs to \(\mathcal E\otimes k(r)\). When such an interpolant depends on r, the k-span of all its general specializations is contained in \(\mathcal E\).

The section W vanishes on \(b^2=r\), and V on \(a^2=r\). After subtracting multiples of the product we have the two sections
\[
             (w_0+w_1 a)(b^2-r),\qquad (v_0+v_1 b)(a^2-r),        \tag{2}
\]
with coefficients in \(k(r)\). Neither section vanishes identically on the other pair of lines. If \(w_1,v_1\) are both nonzero, projection to monomials odd in exactly one variable gives at least four dimensions beyond (1), from the independent families \(a(b^2-r)\), \(b(a^2-r)\). If only \(w_1\) is nonzero, the second section and (1) give the full four-dimensional even-even space, and the first adds \(a,ab^2\). These exhaust the six dimensions, so every pulled-back form is even in b, contrary to birationality. The other case is symmetric. We conclude that \(w_1=v_1=0\), and that \(\mathcal E\) contains the full even-even space. Write \(w=w_0,\ v=v_0\).

## 5. The four intersections leave too few coordinates

On the horizontal component \(a^2=r\) we have
\[
 (U+a q)(U-a q)=W^2=w^2(b^2-r)^2 .
\]
At \(b=a\) the relation \(U=bq\) on the vertical component gives \(U=a q\), and at \(b=-a\) it gives \(U=-a q\). Neither U nor q can vanish at these intersections, since \(V=W=0,\ U=a p=bq\) and the ambient point is defined. The degree-two factors are consequently
\[
 U+a q=\lambda_+(a)(b+a)^2,\quad U-a q=\lambda_-(a)(b-a)^2,\qquad
 \lambda_+(a)\lambda_-(a)=w^2 .
\]
On \(b^2=r\) the analogous two formulas for \(U\pm b p\) have coefficients \(\mu_\pm(b)\) with product \(v^2\). Comparison at the four intersections gives
\[
      \mu_+(a)=\lambda_+(a),\qquad \mu_-(a)=\lambda_-(-a).
\]
In particular
\[
 \lambda_+(a)\lambda_-(a)=\lambda_+(-a)\lambda_-(-a),\qquad
 \lambda_+(a)\lambda_-(-a)=\lambda_+(-a)\lambda_-(a).
\]
The two nonzero functions \(\lambda_\pm\) are either both even or both odd under \(a\mapsto-a\).

If they are even they coincide. Indeed the constant section 1 restricts to a linear combination of \(U,V,W,p,q\) with coefficients in \(k(r)\). At the four intersections \(1/U\) therefore equals \(c+d/a+e/b\) for fixed \(c,d,e\in k(r)\). The sum of its values at the two points \(b=a\) equals the sum at the two points \(b=-a\). As the respective values of U are \(2r\lambda_+(a)\) and \(2r\lambda_-(a)\), this proves the equality. Write the common value as l. The interpolants for p and q are now
\[
                      l a(r+b^2)/r,\qquad l b(r+a^2)/r .
\]
Their variations give four independent directions beyond the four even-even ones. This is impossible.

If the two functions are odd write \(\lambda_\pm(a)=a(c\pm d)\) with \(c,d\in k(r)\), not both zero. Then \(\mu_\pm(b)=b(d\pm c)\). The interpolants for p, q and U are
\[
 \begin{aligned}
 p &= c(a^2+b^2)+2d ab,\\
 q &= d(a^2+b^2)+2c ab,\\
 U &= c a(r+b^2)+d b(r+a^2).
 \end{aligned}
\]
These follow by restriction to the two pairs of lines using \(U=a p\) and \(U=b q\) there. The first two supply the extra direction \(ab\). Projection of the third to the monomials \(a,ab^2\) if \(c\ne0\), or \(b,a^2 b\) otherwise, supplies at least two further independent directions as r varies. Hence the dimension is at least seven. This last contradiction proves I.

## Verification and scope

The accompanying symbolic check verifies the conic equations, interpolation, sign choices and dimension counts. The geometric degree, extension and field arguments are proved above. The proof was developed by the lead following the receiver agent's constant-kernel obstruction for linear pencils and the carrier agent's aligned torus equations. The use of a second root is needed because the inverse ratio in the existing five-variable comparison permits an extra coefficient in the hyperplane. A different zero-score scheme or an inhomogeneous test would require another argument.

Reproduce the exact identities here with Python 3 and SymPy.

```bash
python -B check.py | diff -u receipt.json -
```

[Extension to arbitrary hyperplanes over a contact curve](curve.md). The coefficient functions may now have arbitrary degree and the parameter may lie on a fixed curve as long as the squareclass stays nonsquare there.
