# Two one-parameter pole tests and their exact descent condition

Let \(e\in\mathbf Q^\times\). The [Bhargava–Burungale pole equation](https://arxiv.org/html/2611.16130v2#S2) is
\[
 q^2=(1-e)(s^4-e^2)(t^4-e^2).
\]
Freezing \(t=0\) or \(t=1\) and cancelling a square gives the two quartics
\[
 C_-:\ q_-^2=(1-e)(e^2-s^4),\qquad
 C_+:\ q_+^2=(1+e)(s^4-e^2).
\]
Consider their smooth projective double-cover models when \(e\ne0,\pm1\), allowing the \(s=\infty\) chart. The conclusions below separate the local test from its global solvability.

**Denominator test.** A rational point on either model implies that \(e\) has square denominator. At a prime of negative odd \(v_p(e)\), \(1\pm e\) have that same odd valuation. At finite \(s\), the valuations of \(s^4\) and \(e^2\) are distinct since the former is divisible by four and the latter is two modulo four. Their difference has even valuation. At infinity the homogenized quartic has value \(1\) or \(-1\) on the chart \(s_1=1,s_0=0\), of even valuation as well. The full right side is therefore never a square, including at the boundary.

**Local converse.** Suppose \(e\) has square denominator, \(0<e<1\), and \(v_2(e)\ge3\). Then both models have a point at every completion. The usual squarefree-part condition is not needed for this local assertion.
* At \(2\) use \(s=0\) on \(C_-\) and \(s=1\) on \(C_+\), since \(1-e\) is a square in \(\mathbf Q_2\). The same choices work at odd primes with \(v_p(e)>0\).
* At a real place, \(s=0\) works on \(C_-\), and sufficiently large \(s\) works on \(C_+\).
* At an odd prime where \(e\) is a unit, if \(1-e\) is not a unit then \(e\) is a local square and \(s^2=e\) gives a point on \(C_-\). If \(1+e\) is not a unit, use \(s^2=-e\) on \(C_+\). In each unit-coefficient case the quartic is a smooth genus-one double cover modulo \(p\), since \(s^4-e^2\) has four distinct geometric roots and the leading coefficient is a unit. The Hasse bound gives a point over \(\mathbf F_p\), and smoothness lifts it. If the residue point is at infinity, one may lift in that chart.
* At an odd prime with \(v_p(e)=-2n<0\), write \(e=p^{-2n}E,\ s=p^{-n}S,\ q_\pm=p^{-3n}Q\). The reduced quartic has unit leading coefficient and four distinct roots because \(E\) is a unit. The same Hasse and lifting argument applies.

## The exact global condition

Write \(k_\pm=1\pm e\), \(N_\pm=e(1\pm e)\), and let
\[
 E_{N}:\ y^2=x^3-N^2 x .
\]
The usual \(2\)-isogeny descent map from \(E_N(\mathbf Q)\) to squareclasses is \(P\mapsto[x(P)]\) on the non-boundary chart, with values \([1]\) at the identity and \([-N^2]\) at \((0,0)\); see [Silverman, *The Arithmetic of Elliptic Curves*, X.4, Proposition 4.9](https://doi.org/10.1007/978-0-387-09494-6). Writing \(x=k v^2\), \(y=kvY\) gives
\[
 Y^2=k v^4-\frac{N^2}{k}.
\]
This quartic has a rational point on its projective model exactly when \([k]\) is in the image of the descent map. Indeed \(v=0\) and \(v=\infty\) account for \((0,0)\) and the identity respectively, and for finite \(v\ne0\) the displayed substitution is reversible.

For \(C_+\) the quartic is this equation with \(k=k_+\), \(N=N_+\). For \(C_-\) first set \(S=s/e,\ Q=q_-/e\), giving \(Q^2=k_-(1-e^2S^4)\); then invert \(S=1/v\) and put \(Y=Qv^2\) to obtain the same descent quartic with \(k=k_-\), \(N=N_-\). These changes identify the smooth projective models. Since \(x((N_\pm,0))=N_\pm\) and the descent image is a subgroup, membership of \([k_\pm]\) is equivalent to membership of \([e]\). We have proved
\[
 C_\pm(\mathbf Q)\ne\varnothing
 \quad\Longleftrightarrow\quad
 [e]\in \operatorname{im}\bigl(E_{e(1\pm e)}(\mathbf Q)
                            \xrightarrow{x}\mathbf Q^\times/\mathbf Q^{\times2}\bigr).
\]

A finite menu of the two projective quartics uses just one ordinary pole coordinate plus a finite square-root choice (the infinity charts are separate finite branches). Thus the menu would remove an ordinary coordinate from a prepared construction if one could prove that its actual scalars always meet at least one of the displayed global conditions, or arrange the canonical witnesses to do so. Local solubility, or a positive rank assertion for either twist without control of the \(x\)-class, does not establish that conclusion. In particular this is a criterion for a possible one-variable saving, not a verified smaller defining polynomial.

The global condition is not automatic: [an elementary counterexample](double_counterexample.md) rules out both choices, and [a second certificate](cassels_counterexample.md) does so even in squarefree class seven.

[The affine-packet descent](affine_packet_descent.md) determines the selected-prime block for actual affine packets and gives a counterexample with the six selected-prime squareclass and order conditions, but not known to be an actual affine scalar.
