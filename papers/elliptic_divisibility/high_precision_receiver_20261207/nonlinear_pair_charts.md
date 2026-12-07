# Difference-first nonlinear point-pair charts

Date: 2026-12-07. Independent continuation of the nonlinear chart search for the [129-coordinate quartic](../../../computation/one_conic_quartic129_20261206/README.md). These are exact chart identities, not a smaller completed defining quartic.

Work over \(K=\mathbb Q(\sqrt2)\), with \(D_E=11-6\sqrt2\). The unscaled finite-difference chart has six field coordinates \(s,t,F,G,h,d\) and equations
\[
 d=(h+s+t)F=hG,\quad D_E(F+G)=(s-t)h-t^2,\quad
 1=d(s-t)-D_EFG .
\]
On \(FG\ne0\) the two physical points are \(U=(1/F,s/F)\), \(V=(1/G,t/G)\). The difference abscissa is \(h(h+s+t)\), with the original chart's tangent convention.

## 1. Store the difference abscissa directly

On the open subset \(q=x(U-V)\ne0\), set \(S=hs,T=ht\). Replace the six old field coordinates by \(h,q,S,T,F,G\), with the four quadrics
\[
 h^2=q-S-T,\qquad qF=(q-S-T)G,
\]
\[
 D_E(q-S-T)(F+G)=(q-S-T)(S-T)-T^2,\qquad
 1=G(S-T)-D_EFG .
\]
The forward map follows from the original equations; conversely, on \(hFG\ne0\), recover \(s=S/h,t=T/h,d=hG\). Dividing the second and third equations by \(h\) and \(h^2\), respectively, recovers the original chart. The last equation is the original unit row. Thus this is a bijection on the guarded open sets. In particular \(q\ne0\) and \(F\ne0\) imply \(h\ne0\) by the second equation.

The guard matters: the new quadrics admit \(h=0,\ q=S\ne0,\ T=F=0,\ G=1/q\). Therefore one cannot simply drop the original unit/finite-point checks. This degenerate solution is not a physical elliptic pair.

For the two nonzero difference roles of the current quartic, the scalar/aggregate interface now obtains the stored difference abscissa without a separate field register. This removes two field registers (four rational coordinates) from that interface alone, with the original comparison-error rows still to be replaced. In those rows the substitution \(s=S/h,t=T/h\) requires denominator clearing; products with the reference slopes can become cubic. No net saving of four rational coordinates is asserted.

## 2. Square-root difference chart

There is another six-field-coordinate chart on the sublocus where \(F=a^2,G=b^2\) for \(a,b\ne0\). Define coordinates \(a,b,q,\ell,A,S\) by four quadrics:
\[
 A=a^2,\qquad S=qb+\ell a,\qquad
 q^2-\ell^2=D_E(A+b^2),\qquad S^2+D_E A^2=1 .
\]
Set \(T=-qa-\ell b\) as an expression (not a stored coordinate). The identities
\[
 T^2+D_E b^4=S^2+D_E a^4=1,
 \qquad q(bS-aT)-D_Ea^2b^2=1
\]
follow by substituting \(q^2-\ell^2=D_E(a^2+b^2)\).
The inverse physical coordinates are
\[
 s=S/a,\quad t=T/b,\quad h=qa/b,\quad d=qab .
\]
Indeed \(h+s+t=qb/a\), hence \(d=(h+s+t)a^2=hb^2\), and
\[
 (s-t)h-t^2=q^2-\ell^2=D_E(a^2+b^2).
\]
The unit row follows from the displayed identity for \(q(bS-aT)\). This proves physical recovery and \(x(U-V)=q^2\). Since \(D_E\) is totally positive, \(q\ne0\) on this guarded chart. Conversely, starting with the original chart with nonzero square reciprocal abscissae, choose their square roots \(a,b\), set \(q=hb/a\), \(\ell=s-qb/a\), \(A=a^2\), \(S=as\), and all four quadrics follow. The chart excludes the zero difference abscissa, as it should.

This second chart stores the square root of the difference abscissa rather than the abscissa and removes the separate alternate normalized ordinate coordinate. The stored variables and the four equations are all quadratic over the field, but the physical comparison gate still needs a simultaneous scaling/denominator treatment, and the forward square-class condition has to be justified for any chosen point-preparation roles. In particular it is not legitimate to assert an unrestricted replacement on arbitrary old witnesses solely because a canonical subfamily has square abscissae.

## 3. Verification and status

The independent BigInt rational checker [check.mjs](check.mjs) verifies 324 instances of the square-root chart polynomial identities, including vanishing \(\ell\), nonintegral entries and differing signs. These are identity specializations, not a computational test of elliptic rank or a completeness theorem for the ambient 129-coordinate system. The algebraic proofs above establish the chart maps. The remaining research task is a simultaneous quadratic compilation of the three ordinary comparison errors and the two scalar comparisons, with all nonzero conditions. Neither chart in isolation changes the certified variable count.
