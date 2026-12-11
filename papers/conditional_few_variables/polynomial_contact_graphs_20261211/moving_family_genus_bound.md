# Genus bounds for families mapping to a surface with a regular two-form

Let \(k\) be algebraically closed of characteristic zero. Let \(Y\) be a smooth projective surface with a nonzero regular two-form \(\omega\), and let \(f:Y\to\mathbb P^1\) be a morphism. Suppose \(f^{-1}(b)\) is smooth for a fixed finite value \(b\), and the support of \(f^*(\infty)\) has simple normal crossings with component multiplicities at most \(m\).

Let \(T\to D\) be a fibration of a smooth projective surface over a smooth curve, with smooth geometrically integral generic fibre \(C\) of genus \(g\). Suppose \(G:T\dashrightarrow Y\) is dominant and on \(C\) we have
\[
 f\circ G=b+P(X),\qquad P\in k(D)[V],\quad \deg P=d,\quad \operatorname{ord}_{V=0}P=k_0\ge1,
\]
where \(X\) is a nonconstant rational function on \(C\). Put \(N=\deg(X)\), and let \(n_\infty\) count the distinct poles of \(X\) on the geometric generic fibre. Then
\[
 2g-2\ \ge\ (k_0-1)N+\max\{0,\,(d/m)N-n_\infty\}.
\]
In fact the pole contribution is at least the sum over its distinct poles of \(\max(0,\lceil d\,\operatorname{ord}(X^{-1})/m\rceil-1)\).

**Proof.** Resolve \(G\); the smooth generic curve is unchanged. The pullback \(G^*\omega\) is a nonzero regular two-form by dominance and characteristic zero. Its zero divisor has intersection \(2g-2\) with the generic fibre, by adjunction over the base curve. This counts horizontal orders, with geometric points counted separately.

Work at a horizontal prime of the source after passing to geometric generic points; a finite base extension splitting those points is étale at the generic point of the base and does not change the calculation. If two local target parameters \(u,v\) pull back with respective orders \(a,c\ge0\), the Jacobian has order at least \(a+c-1\). Indeed, writing the pullbacks as \(t^aU,t^cV\) for the source parameter \(t\), a wedge of their differentials can differentiate the powers of \(t\) at most once. A regular coefficient of \(\omega\) contributes no negative order. This calculation applies at a contracted horizontal curve as well, using parameters at the image point; for a divisor image one uses a local equation and a transverse choice of the second parameter at a general point of that divisor.

At a zero of \(X\) of order \(r\), the pullback of \(f-b\) has order \(k_0r\), since the first nonzero coefficient of \(P\) is a unit at every horizontal prime. Smoothness of \(f^{-1}(b)\) allows \(u=f-b\). Thus the order of the pulled-back form is at least \(k_0r-1\ge(k_0-1)r\).

At a pole of \(X\) of order \(r\), \(f\circ G\) has pole order \(dr\). At the image, take local parameters for the polar components that are present. Locally \(1/f\) is a unit times \(u^{m_1}v^{m_2}\) with \(0\le m_i\le m\), interpreting an absent component as exponent zero. Consequently \(m(a+c)\ge dr\), and the pullback form vanishes to order at least \(\max(0,\lceil dr/m\rceil-1)\). The zero and pole points of \(X\) are disjoint, and the sum of the orders at either set is \(N\). This proves the bounds.

## Application to a Kummer surface of two split cubics

Let \(A(x),B(y)\) be separable cubics. On the smooth Kummer surface obtained by resolving \(w^2=A(x)B(y)\), take \(f=x+y\). Resolve the rational pencil \(f\) to a morphism, keeping the regular pullback of the Kummer two-form. Its polar divisor has normal-crossing support and every multiplicity is at most two:

* Each of the two proper transforms over \(x=\infty\) and \(y=\infty\) is double, since the elliptic double covers are branched at infinity. At their crossings with finite branch lines, the local \(A_1\) resolution gives an exceptional pole of order one, meeting the corresponding double pole transversely.
* Over \((\infty,\infty)\), in local coordinates \(u=1/x\), \(v=1/y\) the double cover is, up to a local square unit, \(w_0^2=uv\). On the resolution chart \(u=a,\ v=ac^2,\ w_0=ac\), one has \(f=(1+c^{-2})/a\). The exceptional curve \(a=0\) is simple in the polar support and meets the double proper transform \(c=0\) transversely. The symmetric chart accounts for the other double component. There are just two base points, \(a=0,\ c^2=-1\); each is the quotient of two transverse simple local parameters, and one blowup at each resolves \(f\). The new exceptional curves map with degree one to the pencil base and introduce no extra polar components.

A general finite fibre is smooth by generic smoothness. It has genus two: substituting \(y=b-x\) gives the double cover of the \(x\)-line branched at the six distinct finite roots of \(A(x)B(b-x)\), with no branch at infinity.

Now consider a family of curves with moving images on this surface and the relation
\[
 x+y=b+\lambda_2 X^2+\lambda_4 X^4,\qquad \lambda_4\ne0,
\]
with the coefficients functions on the family base and \(b\) a fixed smooth fibre value. For a family over a higher-dimensional base, work on its smooth locus and slice the base by a curve. At a general point of the total space, where the surface map has rank two and its differential on the fibre has rank one, choose the tangent of the slicing curve so that the restricted map still has rank two. Compactifying and resolving this slice gives a dominant map from a fibred surface as above. If \(X\) is nonconstant on the geometric generic curve, the bound with \(k_0\ge2,d=4,m=2\) gives
\[
 2g-2\ge 3N-n_\infty\ge2N,\qquad\text{hence}\qquad g\ge N+1.
\]
If \(X\) is constant on the generic curve but the image curves move, the values of \(f\) must vary, and the generic image is a genus-two fibre. Riemann–Hurwitz then gives \(g\ge2\). Thus no moving image of geometric genus-zero or genus-one source curves occurs. The statement concerns moving images only, not curves mapping into a fixed curve on the Kummer surface.

The surface description uses the classical quotient \((E_A\times E_B)/\{\pm1\}\): its invariant two-form is the product of the elliptic differentials and extends across the \(A_1\) resolutions. For background on Kummer surfaces see Daniel Huybrechts, [*Lectures on K3 Surfaces*](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), Chapter 1, §1; the polar multiplicities and the genus bound are computed above.
