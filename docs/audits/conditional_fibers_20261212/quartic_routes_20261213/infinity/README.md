# Local points forced in six-variable terminal systems

**13 December 2026. A restriction on the proposed 34-variable quartic.** With the twenty-coordinate carrier, three contacts and five comparison variables of [Center 35](../../../../../papers/conditional_few_variables/center35_20261212/README.md), reaching 34 by changing only the terminal leaves six witnesses. This note treats several classes of six-witness systems even when the equations are inhomogeneous. It does not impose a lower bound on arbitrary quartic definitions.

The theorem gives a local obstruction. Under the hypotheses below, a generic two-dimensional supply of witnesses from the Bhargava–Burungale (BB) method forces local points even at a prescribed odd-order failure of the parity test. For a rational one-parameter family these occur over \(\mathbf Q_p\) at infinitely many primes. A separate [global counterexample](../four_gate/README.md) concerns a different attempted saving, with four comparison variables and seven terminal witnesses.

## 1. Hypotheses and conclusions

Use \(K=\mathbf C(B)\), the function field of a smooth projective integral curve, and a place with completion \(F=\mathbf C((t))\). Public data are elements of K. For example, take a rational contact line and a place at which both the terminal parameter and the score have odd order. A parity test based on the oddness of these orders would have to rule out the unwanted local solutions. We test the system at the given public data, so all geometric assumptions must hold there.

For each affine system below assume there is a **geometrically integral surface component defined over K** on which the equations have full row rank generically in the witness coordinates. Assume a smooth projective model of this component has geometric irregularity \(q=0\), meaning that it has no regular one-forms after extending to an algebraic closure. In §2(b) apply the assumption to the indicated open set. Section 5 explains the relevance of a dominant rational formula from the BB witnesses.

**Conclusion.** Every nonempty open subset of this component has an F-point for each system in §2. For defining data over a number field on a rational parameter line, §6 gives a transfer to split primes, including simple contacts. The allowed open sets include finitely many nonvanishing guards. The conclusion depends on the existence and dimension of the component. It does not infer a dominant map merely from infinitely many rational examples.

## 2. Systems covered

### (a) Two or more independent linear rows

Take six witnesses and four equations of degree at most two in the witnesses. Two independent affine linear equations can be eliminated, leaving four witnesses with two quadrics. The coefficients in this case may all depend on the public data.

### (b) Four witnesses followed by a product and a linear relation

Take \(x=(x_1,\ldots,x_4)\) and two more witnesses \(u,v\). Use
\[
  Q_1(x)=Q_2(x)=0,\qquad uv=h,\qquad L(x)u+M(x)v=N(x),            \tag{1}
\]
where \(h\in K^\times\). The \(Q_i\) have degree at most two and their degree-two parts are constant over \(\mathbf C\). The three other forms are affine linear in x. The degree-one part of L is constant over \(\mathbf C\). Work where \(LM\ne0\). In particular this covers a score supplied as a squareclass of a ratio of two affine forms using two final variables. The constant parts of the forms may vary.

Set \(z=2Lu-N\). On that open set the equivalent three equations in five variables are
\[
       Q_1=Q_2=0,\qquad z^2=N^2-4hLM.                             \tag{2}
\]
Indeed \(u=(N+z)/(2L),\ v=(N-z)/(2M)\). The full-rank condition transfers by elimination, or by the Jacobian criterion for the isomorphic open schemes. The projective equations have an F-point at infinity. In \(\mathbf P^3_{\mathbf C}\) take a common point of the two degree-two parts and the degree-one part of L, which exists by the projective dimension theorem. Use its four coordinates and set z equal to the degree-one part of N there. Section 3 explains why this suffices even if this point is singular or there are excess components at infinity.

### (c) One linear row and three quadrics

Take six witnesses and an independent affine linear equation whose homogeneous part is \(L\) over K. The three other rows have constant degree-two parts in the witnesses. Write S for the zero set of those parts in \(\mathbf P^5_{\mathbf C}\). It suffices that \(S_F\cap\{L=0\}\) have an F-point. This holds under **any one** of the following conditions.

* The coefficients of L span dimension at most two over \(\mathbf C\). The common kernel has vector dimension at least four, and the three fixed quadrics have a common projective point there.
* S contains a line. Each linear equation meets it over F.
* S is a smooth complete intersection of the three quadrics. See §4.

Eliminate the linear equation. The resulting three quadrics in five affine variables have the stated point at infinity. No assumption of homogeneity of their lower terms or prescribed shape of their zero-score section is needed.

## 3. Why a point at infinity suffices here

The argument uses the duality calculation of the [presentation lemma](../irregularity_20261212.md) with a pluricanonical observation. We give details to account for excess components and singularities.

Consider either two quadrics in four affine variables or three in five. Over an algebraic closure let X be the reduced projective closure of the chosen component, and let \(Z\subset\mathbf P^n\) be cut out by all the equations homogenized to degree two, where \(c=n-2\) is their number. Put \(b=2c-n-1\), respectively \(-1,0\). Take a smooth projective resolution \(\pi:\widetilde X\to X\). All statements about canonical forms in the next paragraphs are geometric.

There is a map, an isomorphism at the generic point of X,
\[
 \pi_*\omega_{\widetilde X}\longrightarrow
 \mathcal Ext^c_{\mathbf P^n}(\mathcal O_X,\omega_{\mathbf P^n})
 \longrightarrow \mathcal O_Z(b)
 \longrightarrow \mathcal O_X(b).                               \tag{3}
\]
The first arrow is trace to the dualizing sheaf. For the second, dualize the augmentation from the Koszul complex of the defining rows to \(\mathcal O_X\) and take degree c cohomology. The last cokernel of the dual Koszul complex is \(\mathcal O_Z(b)\) without a proper-intersection assumption. The generic assertion follows from the rank hypothesis. The image in \(\mathcal O_Z(b)\) is killed by the ideal of X.

If a nonzero pluricanonical form exists on \(\widetilde X\), (3) at the generic point turns it into a nonzero rational section of \(\mathcal O_X(mb)\) for some \(m>0\). On the normalization this section is regular. Here is the codimension-one check. Near the generic point of any prime divisor of the normalization the resolution of the normalization is an isomorphism. The sheaf of top forms pushed to the normalization is invertible there. Over an affine neighborhood downstairs one can choose a section of this pushforward generating that stalk, since the normalization is finite and the preimage of the affine open is affine. Its image by (3) pulls back to a regular section there. The pluriform is a regular multiple of its m-th tensor power at that stalk. Hence its transformed rational section has no pole in codimension one, which suffices by normality.

For \(b=-1\) this is impossible by ampleness. For \(b=0\) the resulting section is constant. The rational two-form corresponding to 1 under the generic identification (3) therefore has an m-th power regular on the smooth resolution, up to a nonzero scalar. The form itself is regular by the divisor criterion.

It follows that if there is any nonzero pluriform, then \(b=0\) and a global two-form maps to 1 on X. Its image on Z is a unit near every point of X. Since the ideal of X kills this image, X and Z agree there as schemes. Thus X is open and closed in Z, and connectedness of intersections of fewer than n hypersurfaces in \(\mathbf P^n\) yields \(Z=X\). In particular Z is an integral complete intersection. It is normal as well. A function regular on the normalization over an open set pulls back to the resolution. Multiply the regular two-form by this function and use (3) to descend the function to the open set, since generically the two-form maps to 1. The adjunction generator of \(\omega_X\simeq\mathcal O_X\) is regular on the resolution. Thus X has canonical surface singularities, namely at worst rational double points.

We now return to the ground field. There are two possibilities.

1. If all positive plurigenera vanish, then \(q=P_2=0\). A smooth projective model is geometrically rational by Castelnuovo's rationality criterion in characteristic zero. It has a K-point by the Graber–Harris–Starr theorem on rationally connected varieties over a complex curve function field. Indeed spread the model out over a dense open in B and take a smooth projective compactification of the total space over B by closure and resolution. Its general fiber is rationally connected by geometric rational connectedness of the generic fiber and openness in a smooth proper family. A section gives the point at the generic fiber.
2. In the canonical case use the F-point at infinity on Z. Now it belongs to X. It lifts to an F-point on a smooth projective model over F. For a singular point, the geometric exceptional locus in the minimal resolution of a rational double point is a finite tree of smooth rational curves of ADE type. The minimal resolution descends by uniqueness in characteristic zero. Its finite graph has a Galois-invariant central vertex or central edge. In the edge case the unique point of intersection descends. An invariant vertex gives a genus-zero curve over F, which has a point. Indeed a smooth conic over F diagonalizes, two nonzero coefficients have the same order modulo two and all units are squares. This also handles the case of one exceptional component.

In both cases an F-point on a smooth model suffices. The formal implicit function theorem over the complete field gives a local analytic ball in the smooth surface. Such a ball is Zariski dense in the geometrically integral surface, since a regular function vanishing on it has zero power series. It meets every required nonempty open in the common birational chart. This proves the claimed conclusion in (a), (b) and (c) whenever the required point at infinity has been established.

## 4. Every hyperplane of the smooth fixed surface meets it locally

Let S be a smooth complete intersection of three quadrics in \(\mathbf P^5_{\mathbf C}\), and H its hyperplane class. By adjunction and the Koszul resolution S is a K3 surface, \(H^2=8\), and the embedding is given by the complete linear system. The case of a line is already settled, so assume S contains none. Scale the F-linear row to have integral coefficients with at least one unit. Its reduction cuts a divisor of class H since S is nondegenerate.

This divisor has a component of multiplicity one. Otherwise, each component has degree at least two and multiplicity at least two. The only possible lists of pairs (degree, multiplicity) summing with weights to eight are
\[
             (2,4),\qquad (4,2),\qquad (2,2),(2,2).
\]
All would make \(H=2D\) in the Picard group. Here D would be ample with \(D^2=2\). Riemann–Roch and Kodaira vanishing give \(h^0(D)=3,\ h^0(2D)=6\).

For completeness there is no quadratic relation on a basis of \(H^0(D)\). Otherwise the image of its rational map to the plane would be an irreducible nondegenerate conic. The moving part of a general member of \(|D|\) would then consist of the pullbacks of two general points on that conic. Their divisors on S have the same numerical class P, by resolving the map and pushing forward the linearly equivalent fibers. Writing \(D\equiv 2P+E\) with E fixed and effective gives
\[
             2=D^2=2D\cdot P+D\cdot E .
\]
Ampleness gives \(D\cdot P\ge1\) and forces \(E=0\). Then \(D^2=4P^2\), impossible. Thus the six quadratic products form a basis of \(H^0(2D)\). The embedding would factor through the Veronese surface in \(\mathbf P^5\), which has degree four. This contradicts degree eight.

Choose a smooth point of a multiplicity-one component away from the others. The reduced linear equation cuts S transversally there, so Hensel lifting gives the desired F-point on the F-hyperplane section. This proves the last assertion of (c). The enumeration and the smoothness hypothesis matter. For a singular surface the halving divisor need not be Cartier.

## 5. When the irregularity hypothesis is automatic

It is enough to have a dominant rational map from any of the following generic parameter surfaces to the component in question. Work over an algebraic closure, absorb nonzero constant square factors, and write \(z\ne0\) for the public BB parameter. The points needed for a true lift alone do not prove dominance.

* The usual surface has \(w^2=(s^4-z^2)(t'^4-z^2)\).
* The aligned surface has the two square roots of \((s^2+z)(t'^2+z)\) and \((s^2-z)(t'^2-z)\).
* The individual alignment uses square roots of \(s^2+z,\ t'^2+z\) and of \((s^2-z)(t'^2-z)\).

In the first case take the product of the two curves with square roots of the two quartics. The simultaneous sign change fixes the displayed surface coordinates, and its quotient on each curve is a projective line. In the other two cases use the smooth projective curves obtained by adjoining both square roots of \(s^2+z,s^2-z\) to the s-line, and similarly for the other factor. In the second case the two simultaneous sign changes on the product fix the supplied quantities. In the third case the simultaneous minus-factor sign change suffices. The corresponding quotient of either curve is respectively a projective line or the conic with square root of the plus factor, both of genus zero.

A regular one-form on a smooth model of the target would pull back injectively under a dominant rational map in characteristic zero. Pullback is regular since the target is proper and the map is defined off a set of codimension at least two on a smooth source. On the product the pullback is a sum of forms from the two curves. Each summand is invariant under the indicated group and hence descends to a regular one-form on the corresponding smooth quotient curve. This last assertion also holds at ramification by the local parameter calculation in characteristic zero. Both summands vanish. This proves \(q=0\), including for generically finite images and for formulas using just some of the parameters.

## 6. From a Laurent series to actual primes

Suppose the public functions and defining rows are over a number field on a rational parameter line with local coordinate t at zero. Prescribe finitely many polynomial nonvanishings defined over a number field, including a full Jacobian minor. At an F-point where these hold, scale the affine unknowns by fixed powers of t to make them integral. Clear denominators in the equations and nonvanishings. The determinant of the chosen square minor in the scaled equations has finite order \(d\ge0\). Use the original rows for this step, after recovering any eliminated variables. A nonzero pivot and the rank assumption give a nonzero minor there.

Take a precision \(N>2d\), also greater than the finite orders of the scaled guard polynomials. Record vanishing of the equation coefficients below N, and the orders of the determinant and guards. These are finitely many polynomial equalities and inequations on truncated series coefficients. Since they hold over \(\mathbf C\), they hold over a finite extension of the field of definition by the Nullstellensatz. Increase N first if needed so that \(N-d\) exceeds the guard orders.

Except at finitely many primes, for every rational prime p splitting completely in a normal closure of that extension and every substitution in \(\mathbf Q_p\) with \(v_p(t)=1\), the same truncated polynomials have errors of order at least N, determinant order exactly d and the prescribed guard orders. This follows by keeping all coefficients integral and the finitely many nonzero leading coefficients units. Freeze the other variables and apply multivariate Hensel to the selected minor. The correction has order at least \(N-d\) and preserves the guards. Undo the scaling. There are infinitely many such primes by Chebotarev. In particular any fixed nonzero public functions of odd t-order retain odd p-order there. This proves local solubility. Global rational solubility does not follow. The statement concerns the given public family and adds no constraints such as integrality of a particular tuple of global elliptic labels.

## Scope and reproducibility

This is a lead argument with independent review pending. The geometric inputs include coherent duality and the Koszul complex, resolution in characteristic zero, the classification of canonical surface singularities, Castelnuovo's rationality criterion, and Graber–Harris–Starr, *Families of rationally connected varieties*, JAMS 16 (2003), 57–67. Local specialization uses multivariate Hensel and Chebotarev. No Vojta estimate is used. Nor is there a claim about a six-variable system of four fully independent quadrics with no eliminable row, a singular fixed surface without a line, a rank-deficient component or a one-dimensional arithmetic supply of points.

The [check](check.py) verifies the affine product elimination, the low-degree enumeration and sample specializations where an odd parameter and an odd score do pass the equations. Those samples illustrate the local conclusion. The geometric arguments are proofs on paper. Run from the parent directory.

```sh
python -B infinity/check.py | diff -u infinity/receipt.json -
```

For the arithmetic example consider \(rs=L,\ r^2+s^2=LZ+t,\ uv=t,\ (L-Z)(u-v)=-4(u+v)\). Here the contact parameter and the score are both t. The unweighted difference \(L-Z\) is a trial replacement for a weighted ratio in a hyperbola calculation. At
\[
 r=1,\quad s=(t-1)/(4+8t),\quad L=rs,\quad Z=(r^2+s^2-t)/L
\]
it equals \(4+8t\). Hence \(v=\sqrt{1+t},\ u=t/v\) works at \(t=p\) for every odd prime. There are also exact rational examples at \(t=(1+p)^2-1\). This verifies failure of that trial directly without relying on hypotheses about its projective model.
