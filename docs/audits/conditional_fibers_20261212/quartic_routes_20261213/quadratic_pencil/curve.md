# Arbitrary hyperplanes over a contact curve

**13 December 2026. A stronger six-variable obstruction.** The [quadratic-family argument](README.md) can be extended to arbitrary rational coefficients in the linear row, even on a prescribed curve of public data. The relevant distinction is whether the terminal squareclass stays nonsquare on that curve. The new argument uses intersections of two moving conics in place of the second root of a quadratic.

## 1. Statement

Let k be algebraically closed of characteristic zero. Take a smooth projective integral curve B, put \(K=k(B)\), and let \(r\in K^\times\) be nonsquare. There are no three quadrics on \(\mathbf P^5_k\) and a hyperplane L over K such that the section of their common zero locus by L becomes either of the following loci by a projective linear change of coordinates over K.
\[
 \begin{array}{ll}
 {\rm I.}& U^2-V^2=r p^2,\quad U^2-W^2=r q^2,\quad VW=0,\\[2pt]
 {\rm II.}& T^2=rY^2,\quad U^2=rX^2,\quad Z^2=(T+U)^2.
 \end{array}
\]
Equality of the geometric zero sets suffices. There is no bound on the degrees of the coefficients of L, and the change of coordinates can have arbitrary poles away from the generic point. For example, on a contact line with six distinct primary marks, the ratio \(r=B_{\rm contact}/A_{\rm contact}\) has odd order at each mark, so it remains nonsquare over the geometric coefficient field. Any other public data rational on this same line can now be used in the linear row. The three ambient quadrics on the zero-score fiber must still be constant.

Both loci lack K-points by the parity-free nonsquare argument of [§1](README.md#1-precise-statement). In particular no point of the fixed common zero set S over k belongs to every member of the hyperplane family. The same holds for any constant extension, since a common base point would solve fixed polynomial equations over k. The word “general” below excludes proper closed subsets of the indicated parameter spaces.

Write \(\widetilde B\) for the smooth projective curve with function field \(K(a)\), \(a^2=r\), and \(\iota\) for its involution. Over this field II splits as eight lines. Fix one general line from this family over k and intersect it with the generic hyperplane L. That intersection contains a K-point, contradicting the preceding observation. This proves II.

## 2. Intersections of the two conic families

In I we have the two families
\[
           C:\ V=0,\ U=a p,\qquad
           D:\ W=0,\ U=a q
\]
on \(\widetilde B\), each with the remaining quadratic equation. Each is a family of smooth conics in the fixed ambient space, using the given linear identification of the hyperplane. The other conic of the same kind at that hyperplane is obtained by applying \(\iota\). Neither family can be constant. Indeed its points would then belong to every hyperplane. The union of the general C's, and likewise that of the general D's, has no common point in the sense that no point belongs to every member of the family.

Fix a general C and intersect with the hyperplane at an independent general parameter. Over the function field of that parameter the intersection is a conjugate pair of distinct points. A full conic, a single double point or a rational intersection point would give a rational point on the section. Equivalently one may take both parameters generic. The quadratic extension for the second parameter remains nontrivial after extending the constant field by the first parameter, by geometric integrality of \(\widetilde B\). Neither intersection point lies at a node of the second section. Indeed a fixed general second section has only finitely many nodes, and if a general member of the first family passed through one, that point would be common to the family. Thus each intersection point belongs to exactly one conic of the second section. Since the two points are exchanged by conjugation, the first conic either meets each of the two C's there in one point, or meets each of the two D's there in one point. This dichotomy can be checked over the independent generic parameters. In either case the unique point for each indicated pair of conics is defined over their field of definition.

The first possibility is impossible. Otherwise there is a rational map
\[
               \operatorname{Sym}^2\widetilde B
                       \dashrightarrow S,\qquad
                       \{P,Q\}\longmapsto C_P\cap C_Q .
\]
Uniqueness gives the symmetric descent. At the generic point of the curve of pairs \(\{P,\iota P\}\) this map is defined by the valuative criterion of properness, since the symmetric square of a smooth curve is smooth. The function field of that curve is K. The value there lies on the hyperplane of the common image of P and \(\iota P\) in B. To check this membership pull back to the ordered square, where it holds off a proper subset and is a closed incidence relation wherever the maps are defined. This yields a K-point on the section, a contradiction. Exactly the same argument applies to two D's.

Consequently general independent conics of the same family are disjoint, and a general C meets a general D in exactly one point. In particular these are distinct families as sets of conics.

## 3. Recovering two ruling parameters

Use the normalizations of the two curves of **distinct conics**, for example in the Hilbert scheme, as parameter curves. A general point of the surface swept out by the first family belongs to a unique conic of that family. Indeed the subset of pairs of distinct conics that intersect has dimension at most one by the disjointness just proved. Each pair has only finitely many common points. The resulting points cannot fill a surface. The same holds for the second family.

The rational intersection map from the product of those parameter curves is birational onto the swept surface. For fixed general C its point of intersection with varying D's varies, since otherwise the D's would have a common point. It therefore fills C densely. Interchanging the families proves that both swept surfaces coincide. The preceding uniqueness gives generic injectivity and hence birationality in characteristic zero. Moreover the map from the D-parameter curve to a general C is birational. One can see this by excluding the at most one-dimensional locus of points lying on two distinct D's. A general C is not contained in that locus. Both parameter curves are therefore projective lines.

Write s,t for their affine coordinates, with C horizontal, so \(s\) is constant on C. The six projective coordinates of the intersection map are forms of bidegree \((2,2)\) without a common polynomial factor. Indeed their restrictions on a general fiber in each direction parametrize a smooth conic birationally. Once common factors have been canceled there are no base points on a general fiber, so both degrees are two. The six forms are independent. For a general parameter in B the four conics span the whole hyperplane, as is immediate from I, and the hyperplane varies. Write \(\mathcal E\) for this six-dimensional linear system.

Each general C has a unique partner of its kind in the original hyperplane family. To prove uniqueness, allow every partner obtained by choosing a general preimage in \(\widetilde B\). The two conics \(C_s,C_{s'}\) in one section span a projective three-space. Their planes meet in the line \(V=U=p=0\) in the coordinates of I. Hence the space of sections in \(\mathcal E\) vanishing on both has dimension two. Every such form contains the two corresponding horizontal factors. A second distinct partner \(C_{s''}\) would give another two-dimensional space with zero intersection with the first, since the s-degree is only two. Both spaces lie in the three-dimensional space of forms vanishing on \(C_s\), a contradiction. Thus the partner relation is a generically single-valued symmetric algebraic correspondence and defines a nontrivial involution of the s-line. The identical argument gives an involution of the t-line. Choose coordinates over k in which these involutions are \(s\mapsto-s,\ t\mapsto-t\).

Let \(s_0,t_0\in K(a)\) be the two parameters of the conics selected in §2. Both change sign under \(\iota\). Put \(A_0=s_0^2,\ B_0=t_0^2\), which are nonconstant functions in K. The ambient linear equation of the generic hyperplane pulls back, up to scale, to
\[
                         (s^2-A_0)(t^2-B_0).
\]
It contains all four factors and has exactly that bidegree. This also proves there are no base points of the six forms, since a fixed point cannot lie in all these varying unions of lines.

## 4. The even coordinates

Let E denote the space spanned by \(1,s^2,t^2,s^2t^2\). The preceding hyperplanes supply at least three independent directions in \(\mathcal E\cap E\). Indeed their coefficients span the same dimension as the four functions \(1,A_0,B_0,A_0 B_0\) over k. A span of dimension at most two would put \(B_0\) in the span of \(1,A_0\) with nonzero coefficient of \(A_0\), making \(A_0B_0\) independent of that pair.

Lifting the sections W and V to linear forms on the ambient space and subtracting multiples of the hyperplane gives in \(\mathcal E\otimes K\)
\[
                 (w_0+w_1s)(t^2-B_0),\qquad
                 (v_0+v_1t)(s^2-A_0).
\]
If both \(w_1,v_1\) are nonzero, projection to monomials odd in exactly one variable gives at least four more directions by variation of \(A_0,B_0\). Here and below a rational family of sections over K can be specialized on a dense open, and the k-span of those specializations remains in the same fixed system. If only \(w_1\ne0\), the second section supplies \(1,s^2\). Together with the hyperplanes they span all of E, since after subtracting the terms in \(1,s^2\) one gets \(s^2t^2-A_0t^2\). The first section then supplies \(s,st^2\). This exhausts the six dimensions, with every section even in t, contrary to birationality. The other case is symmetric. Thus \(w_1=v_1=0\) and E is contained in \(\mathcal E\).

## 5. Interpolating on the four lines

Change variables over K to \(x=as/s_0,\ y=at/t_0\). The scalings are nonzero elements of K by the action of \(\iota\). The four lines become \(x=\pm a,\ y=\pm a\), the conics with \(U=a p,\ U=a q\) corresponding to the positive choices, and the two sections in §4 become \(w(y^2-r)\), \(v(x^2-r)\). Since E is present, the constant section 1 is available on the affine chart.

The four-intersection calculation of [§5 of the quadratic-family argument](README.md#5-the-four-intersections-leave-too-few-coordinates) now works over K, with x and y as the two ambient parameters on the product. For clarity, write \(U\pm a q=\lambda_\pm(y\pm a)^2\) on \(x=a\), and \(U\pm a p=\mu_\pm(x\pm a)^2\) on \(y=a\). The products of the coefficients are \(w^2,v^2\). Values at \(x=y=a\) and \(x=-y=-a\) give \(\mu_+=\lambda_+\), \(\mu_-=\iota\lambda_-\). Thus the two \(\lambda\)'s have the same eigenvalue under \(\iota\), either \(+1\) or \(-1\). In the invariant case the equality of the two diagonal sums of \(1/U\) gives \(\lambda_+=\lambda_-\), since \(1/U\) is a linear combination of \(1,1/x,1/y\) at the four intersections.

In that case p and q, up to factors in \(K^\times\), interpolate to \(x(r+y^2)\) and \(y(r+x^2)\). In the other case write \(\lambda_\pm=a(c\pm d)\) for \(c,d\in K\) not both zero. Then the interpolants are
\[
 p=c(x^2+y^2)+2dxy,\qquad
 q=d(x^2+y^2)+2cxy,\qquad
 U=c x(r+y^2)+d y(r+x^2).
\]
All interpolants belong to \(\mathcal E\otimes K\) after restoring s and t. Two sections of bidegree at most \((2,2)\) agreeing on the four lines differ by a scalar multiple of the hyperplane.

Returning to the original coordinates, \(x(r+y^2)\) is a nonzero K-multiple of \(s(B_0+t^2)\), and \(y(r+x^2)\) of \(t(A_0+s^2)\). In the invariant case their variations therefore give four directions beyond E. In the anti-invariant case p and q supply \(st\) beyond E, and U supplies at least two more directions by projection onto \(s,st^2\) if c is nonzero, or \(t,s^2t\) otherwise. Both contradict dimension six. This proves I.

The proof concerns exactly one linear hyperplane and three fixed homogeneous quadrics with the indicated zero-score schemes. It leaves open inhomogeneous systems, a change of zero-score geometry, and constructions using public data that vary the ambient quadrics themselves. The calculation in [check.py](check.py) verifies the interpolation in the rescaled parameters. The normalization, specialization and dimension arguments above are mathematical proofs and have not received a separate external review.
