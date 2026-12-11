# Fixed-curve ramification and descent through an elliptic trace

Work over an algebraically closed field \(k\) of characteristic zero. Let \(C\) be a fixed smooth projective curve, let \(f\in k(C)\) be nonconstant, and let \(B,c\in k\) with \(c\ne0\). Consider the geometric normalization of
\[
 f=B+c(X^4+T X^2)
\]
over \(k(T)\), where \(T\) is indeterminate. The following counts are valid independently of how the fixed curve or the constant \(B\) was chosen.

## The two quadratic maps

Write \(d=\deg f\), let \(o\) be the number of odd-order poles of \(f\), and let \(e\) count its poles with order congruent to \(2\bmod 4\). Let \(z\) count the points of \(f^{-1}(B)\) whose multiplicities are odd. The first map, given by \(Z=X^2\), is connected with branch count \(b_1=d+o\). In fact its discriminant is proportional to \(f-(B-cT^2/4)\), whose moving zero level has \(d\) simple points. The other branch points are exactly the odd poles. Thus its genus is \(g_1=2g(C)-1+(d+o)/2\).

Over \(f=B\) this map is étale, and exactly one of the two branches has a zero of \(Z\), with the multiplicity of \(f-B\). At an odd pole of \(f\) of order \(j\), the map ramifies and \(Z\) has pole order \(j\). At an even pole of order \(j\), the two geometric branches each have \(Z\)-pole order \(j/2\). These are all the zeros and poles of \(Z\). Consequently the second branch count is
\[
 b_2=z+o+2e .
\]
When \(b_2>0\) the second map is connected, with genus \(2g_1-1+b_2/2\). Otherwise it is geometrically étale and has either two genus-\(g_1\) components or one genus-\((2g_1-1)\) component.

In particular, genus at most one is possible only when \(C\) is rational, in the following cases:
* \(d=1\): genus zero.
* \(d=2\), with one double pole: genus zero if the fibre over \(B\) is even, genus one otherwise.
* \(d=4\), with one quadruple pole and even fibre over \(B\): genus one on each geometric component.

Indeed for \(d=3\) the first cover already has genus at least one, and an odd pole forces a second branch. For \(d\ge5\) its genus is at least two. For \(d=2\) with two simple poles the first genus is one and the second map is branched. For \(d=4\), genus at most one first requires \(g_1=1\), and then \(b_2=0\), forcing the indicated pole and zero patterns. Positive genus of \(C\) forces \(g_1\ge2\).

## A descent test for the genus-one cases

Let \(S=E_1\times E_2\), for elliptic curves with Weierstrass abscissae \(x_i\), and put \(T=t_0+\lambda_1 x_1+\lambda_2 x_2\) where \(t_0\ne0\) and \(\lambda_i\ne0\). Assume that the finite set
\[
 \Sigma=\{t_0+\lambda_1 e_1+\lambda_2 e_2:
          e_i\text{ is a finite branch value of }x_i\}
\]
contains neither zero nor an opposite pair. These restrictions on the weights consist of avoiding finitely many proper linear conditions.

Resolve the trace pencil on \(S\). Its finite critical values lie in \(\Sigma\): away from the single common pole this follows from the differential in the two factors. At the common pole, choose local square-root parameters so that \(T-t_0=a^{-2}+b^{-2}\). After \(b=ac\), the numerator \(1+c^{-2}\) has two simple zeros on the exceptional curve. At either zero the model is \(u/a^2\); two more blowups give a chart in which the finite-level parameter is a local coordinate. The generic fibre is geometrically connected: its projection to the first abscissa line is the composite of two double covers with disjoint generic finite branch triples, hence independent squareclasses. The same branch argument gives connected smooth fibres outside \(\Sigma\) at finite values.

Suppose an elliptic curve over \(k(T)\) has bad reduction at a finite value outside \(\Sigma\). Every one of its \(k(S)\)-points is already defined over \(k(T)\). Indeed a point determines a morphism from the smooth projective generic trace curve. A nonconstant morphism would induce a surjection from its Jacobian to the elliptic curve. At the chosen value the trace Jacobian has good reduction, so its rational \(\ell\)-adic representation is unramified. The quotient representation is also unramified, contradicting [Néron–Ogg–Shafarevich](https://www.numdam.org/item/ASENS_1968_4_1_4_489_0/). A geometrically constant morphism factors through \(k(T)\) by geometric connectedness.

This test also holds after a connected finite étale cover of \(S\). Its pullback to the smooth trace resolution is finite étale. Every trace fibre has a multiplicity-one component: for a finite value take a point off the finite critical locus on the abscissa fibre product, and at infinity use the simple exceptional pole \(u/a\) after the intermediate blowup of \(u/a^2\). The original fibres are connected by Stein factorization. Each connected component of a pulled-back fibre surjects onto the original fibre, since the finite étale map is open and closed, so it too contains a multiplicity-one component. Ramification in the lifted Stein factor would multiply every multiplicity in one such connected component. Thus the finite Stein factor is unramified everywhere, and is trivial over the geometric projective line. The lifted smooth fibres outside \(\Sigma\) still give good reduction of the trace Jacobian and the same descent test.

For the double-pole genus-one case write \(f=L+a u^2\), where \(L\) is its finite critical value. Up to constant rescaling the lift is
\[
 w^2=X^4+T X^2+\delta,\quad \delta=(B-L)/c\ne0.
\]
Use \(v=2(w+X^2)+T,\ y=2vX\) to obtain \(y^2=v((v-T)^2-4\delta)\). This rational elliptic surface has \(I_2\) at each of \(T=\pm2\sqrt\delta\) and \(I_2^*\) at infinity (minimal orders of \(c_4,\Delta\) there are \(2,8\)). Its trivial lattice has rank ten and absolute determinant 16, so Shioda–Tate and unimodularity give rank zero and torsion of order four. These points are the two at \(X=0\) and the two at infinity. At least one of the two opposite finite bad values is outside \(\Sigma\), so over \(k(S)\) there is still no point at finite nonzero \(X\).

In the quadruple-pole case choose a coordinate \(u\) with its pole at infinity such that \(f-B=a(u^2+k_0)^2\). Let \(e^2=c/a\), \(W=(u^2+k_0)/(eX)\), and \(s=W+X\). Then \(W^2-X^2=T\), \(X=(s-T/s)/2\), and the lift is birational to
\[
 w^2=s^4-Ks^2-T^2,\quad K=4k_0/e
\]
by taking \(w=2su/\sqrt e\). The elliptic model \(y^2=v((v+K)^2+4T^2)\) has bad reduction at \(T=0\), of type \(I_2\) if \(K\ne0\) and \(I_0^*\) otherwise. Its fibre at infinity is always \(I_0^*\). These statements follow from \(\Delta\) proportional to \(T^2(K^2+4T^2)^2\) and the minimal orders of \(c_4\); for \(K\ne0\) there are also \(I_2\) fibres at the two roots of \(K^2+4T^2\). The surface is rational, with total Euler number twelve. The trivial lattices give rank zero for \(K=0\) (two \(I_0^*\), determinant 16), and rank one otherwise. When \(K=0\), all four sections are at \(s=0,\infty\), hence \(X\) has a pole. When \(K\ne0\) descent still holds, but the geometric rank-one pencil itself has sections.

There is also a real distinction for \(K\ne0\). Over \(\mathbb C(T)\), \(P=(-K,2\sqrt{-K}\,T)\) is nontorsion: torsion injects into the exponent-two component group at \(I_0^*\), since the additive identity component and the formal group are torsion-free in characteristic zero. For \(K>0\), conjugation acts on the rank-one free part by \(-1\), so over \(\mathbb R(T)\) the only points are the identity and \((0,0)\), corresponding to the two infinite points of the quartic. For \(K<0\), \(P\) is real and the real rank is one. When \(e>0\), this case has an explicit section on the source curve: with \(h=\sqrt{-K}\), take
\[
 X=(T/h-h)/2,\quad W=(T/h+h)/2,\quad u=\sqrt e\,T/(2h).
\]
Then \(W^2-X^2=T\) and \(u^2+k_0=eXW\), as required.

For the standard elliptic surface and trivial lattice facts see [Schütt–Shioda, *Elliptic Surfaces*](https://arxiv.org/abs/0907.0298). The descent conclusions are for function-field points: they do not prevent specializations from gaining rational points.
