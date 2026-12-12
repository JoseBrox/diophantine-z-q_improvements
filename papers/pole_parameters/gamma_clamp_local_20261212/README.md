# A one-parameter norm test with ordered local witnesses

This note gives a substitute for the two ordinary pole parameters in the [six-affine construction](../../conditional_few_variables/elliptic_trace_torus_20261211/six_affine_eleven.md), conditional on its pinned carrier and prime supplier. It proves the required local comparison and the existence of canonical **local** witnesses at every completion. It does **not** prove simultaneous rational realization or a ten-variable definition.

Let \(K=\mathbf Q(\sqrt2)\), \(c\ne0\) the raw comparison scalar, and \(W\in K^\times\) the product of the [two pairs of jet tests](../../conditional_few_variables/arbitrary_precision_pair_20261209/README.md), with opposite embeddings in the two pairs. Put \(V=W-1\). The replacement uses \(\gamma\in K^\times\), with
\[
 N\gamma=c,\qquad
 U=\frac{\gamma V^2}{\gamma-V^2},\qquad
 1+\gamma U^2\in K^2,\qquad N(1+1/\gamma)\in\mathbf Q^2.
\tag{1}
\]
Require \(\gamma-V^2\ne0\) and its analogous local nonvanishing in the product of the two split fields. Once the first rational coordinate of \(\gamma\) is fixed, the norm equation gives at most two values for the second coordinate, and the roots in (1) are finite choices. In the unrestricted-degree compiler of the six-affine construction these can share its existing finite-choice coordinate. The prospective ordinary ledger, including that coordinate and the input, is \(1+6+1+1+1=10\); the only assertion about completeness here is local.

## 1. Negative odd contacts force the paired comparison

At every retained odd place with \(v_p(c)<0\) odd, each local slot of \(W\) has nonpositive valuation. If its valuation is zero it has residue one; these are the original asymmetric-factor and jet parities. At an inert unramified prime the norm equation already forbids odd \(v_p(c)\). At a split prime, suppose both slots of \(W\) are polar, hence both slots of \(V\) are polar. Exactly one slot valuation of \(\gamma\) is odd. If it is positive, the other valuation is negative; the norm \(N(1+1/\gamma)\) then has odd negative valuation. If it is negative, the corresponding valuations of \(\gamma\) and \(V^2\) are negative and distinct by parity. In this slot \(U\) is polar, so \(1+\gamma U^2\) has odd negative valuation. Both conclusions contradict (1). Thus a slot of \(W\) is a unit, which is sufficient for the pinned jet comparison. There is no new rational-point assumption in this implication.

## 2. Canonical contact preparation

In the notation of the six-affine construction, use
\[
 u=\frac{b^2(z^2-a^2)(z^2-c_0^2)}{z(z+a)^2}
   =\frac{b^2(z-a)(z^2-c_0^2)}{z(z+a)},\qquad c=\frac{(u-1)^2}{u}.
\tag{2}
\]
The squareclass and the six geometric contact divisors are unchanged. The contact \(z=-a\) is now a simple pole of \(u\) rather than a zero. For each of the six selected primes the canonical preparation still gives \(|v_p(u)|=1\) and \(v_p(c)=-1\); the pole at \(z=-a\) causes no extra depth. At a foreign prime outside fixed support, \(u\) is a unit, so \(c\) is a unit or has positive even valuation and is locally square. The change removes the unrelated polar divisor \(z=-1\).

At the real place \(u\) still grows from zero to unbounded positive values on \(z>\max(a,c_0)\), so choose the small positive \(c\) chart near a crossing of \(u=1\). For the fixed \(2,7\) Hensel preparations, the denominator factor in the scaled unit coordinate changes to \(w+p^{2B_p}a\) before cancellation; the approximation \(u\equiv b_p^2w\) and its unit derivative are unchanged. The ray conditions and the six-prime extraction therefore remain as in the pinned argument, with the following additional fixed-prime preparation.

Choose the original reference progression modulus for the real and \(2,7\) neighborhoods first. To the fixed finite support add its odd factors, the coefficient supports for this input and all small primes up to the bound in Section 3. At each prepared \(p\ne2,7\), give \(d_{\rm root}\) a sufficiently deep odd exponent. Add one fresh prime \(r\equiv d_{\rm root}^{-1}\pmod{2^L7^J}\) (outside coefficient support and chosen by Dirichlet), and replace \(d_{\rm root}\) by \(r d_{\rm root}\). Use \(D_0=b d_{\rm root}^2\) in \(z=N_0/(D_0^2Y_0)\). This preserves the full conductor congruence and gives \(v_p(D_0)\equiv2\bmod4\) for the prepared \(p\ne2,7\), including \(r\). Take \(N_0/Y_0\equiv1\) to sufficient accuracy at these places. There \(u\) is close in relative units to \(b^2z=(N_0/Y_0)/d_{\rm root}^4\), and \(c/u=(1-1/u)^2\) is close to one. All these \(c\)'s are local fourth powers of negative valuation \(4\bmod8\). At the additional \(r\), the pole depth four of \(z\) suffices since the competing roots are integral there. No new reference-point neighborhood is needed at these fixed odd primes. The additional prime and all congruences precede the six-prime supply.

## 3. Local points for unit \(c\) at large odd primes

When \(c\) is square at a split prime, the following direct argument works at any valuation. Choose the first slot of \(\gamma\) a square of sufficiently high positive valuation and the second equal to \(c/\gamma_1\), also square and very polar. The first square is near one in the first slot; in the second, \(U\) is close in relative units to \(V^2\) when \(V\ne0\), so \(\gamma U^2\) is a dominant square. If \(V=0\) the test is one. The norm test is a square because it is close in relative units to \(1/\gamma_1\).

For the remaining unit cases, work on the norm torus over the residue field and geometrically write its coordinates as \(x,c/x\). Use \(A=V_1^2\), \(B=V_2^2\) in the projective residue line, writing \(\infty\) for a pole. The geometric square classes are
\[
 F_A(x)=(x-A)^2+A^2x^3,\quad F_B(c/x),\quad
 f_0=\frac{(x+1)(x+c)}{cx},
\tag{3}
\]
where \(F_0\) is trivial and \(F_\infty(x)=1+x^3\). These express the reduction of (1) up to square denominators; for \(V\) polar this follows directly from \(U\) reducing to \(-\gamma\). Exclude zero, infinity, all numerator zeros and all denominator zeros before lifting. The first class (when nontrivial) has odd order at infinity and the second at zero; \(f_0\) has odd order at both, also when \(c=1\). Thus with both first classes nontrivial the only possible relation is the product of all three. If just one is trivial the other two are independent.

* **Nonsquare \(c\), split.** \(F_A(-c)\) cannot vanish, because its quadratic equation for \(A\) has discriminant \(4c^5\), and \(c^3\ne1\) if \(A=\infty\). Likewise for \(B\). The candidate relation then forces \(F_A(-1)=F_B(-1)=0\), so \(A,B=-1/2\) or \(\infty\). After removing the roots \(-1,-c\), the monic quadratics have coefficients \((l,1),(l'c,c^2)\), respectively, with \(l,l'\in\{3,-1\}\) (linear and constant coefficients). Both are squarefree for \(p>5\), and equality would require \(c=-1,\ l=-l'\), impossible for \(p>5\).
* **Nonsquare \(c\), inert.** Here \(B=A^p\). The same direct cases \(A=-1/2,\infty\) cannot work. In the alternate case \(F_A(-c)=0\) write \(s^2=c\) in the quadratic residue extension, \(A=-c/(1+sc)\), \(B=-c/(1-sc)\), with either sign of \(s\). The remaining monic quadratics now have coefficients \((c^{-2}+2s/c,1/c),(1-2sc,c^3)\); their discriminants \(c^{-4}(1+4sc),1-4sc\) are nonzero. Their equality needs \(c^4=1\), and the linear coefficients disagree both when \(c=-1\) and when \(c^2=-1\).
* **Square \(c\), inert.** It is enough to show that any geometric dependence descends with square constant. For finite nonzero \(A,B\), put \(P=F_A/A^2\), \(Q=x^3F_B(c/x)/B^2\). Both are monic cubics. Dependence is \(PQ=(x+1)(x+c)S(x)^2\) with \(S\) monic. A square root of the product of the first two tests **divided by** \(f_0\) is
\[
       \sqrt c\,AB\,S(x)/((x-A)(c-Bx)).
\]
Frobenius interchanges the slots and acts by \(x\mapsto c/x\) on this geometric coordinate. It sends this root to itself times \(S(0)/c\): indeed \(x^2 S^{(p)}(c/x)=S(0)S(x)\) by the product identity, with leading coefficient fixing the sign. Thus it suffices that \(S(0)=c\). If \(c\ne1\), a dependence requires \(F_A\) to have odd order at exactly one of \(-1,-c\). The direct cases \(A=-1/2,\infty\) have no relation for \(c\ne1\), by the quadratic comparison above; \(A=\infty\) with \(c^3=1\) instead contains both roots and cannot give the relation. In the alternate case \(A=B=-c/(1+sc)\) with \(s^2=c\) in the base field. The remaining quadratics have coefficients \((c^{-2}+2s/c,1/c),(1+2sc,c^3)\). Their discriminants vanish together exactly when \(1+4sc=0\); then \(S(0)=1/(16c^2)=c\). Otherwise equality implies \(c^4=1\). The case \(c^2=-1\) would force \(p=17\), from \(sc=-1/2\). For \(c=-1\), \(S(0)=1/c=c\). If \(c=1\) and \(P\) is squarefree, dependence gives \(P=Q\) and \(S=P/(x+1)\), so \(S(0)=1\). A repeated monic cubic \(P=x^3+a'x^2+b'x+1\) has \((b')^2=4a'\); a double root \(r\) therefore obeys \(r^3=-4\) and the simple root is \(r/4\). Sharing that unique odd root with the conjugate reciprocal would force \(N(r)=16\), whereas \(N(r)^3=16\). This is impossible for \(p>17\). When \(A=B=\infty,c=1\), choose the residue \(\gamma=1\): the first value 2 is square in the quadratic residue field and the norm test is 4. When \(A=B=0\), just use the nontrivial \(f_0\) cover.

In the inert case the two first classes are conjugate. Independence gives a geometrically connected normalized cover over the base field; in a compatible dependence the invariant square root gives a component over the base field. The same holds for the split cases handled by geometric independence. Such a component has degree at most eight, at most ten distinct geometric branch locations, and genus at most thirteen by Riemann–Hurwitz. A crude allowance of twenty excluded base points removes at most 160 geometric points upstairs. Thus \(p>10000\) suffices by the Hasse–Weil bound to find a residue point away from the exclusions. Exact norm-one lifting (smoothness of the norm torus at unramified primes) and Hensel lift the nonzero squares.

## 4. The other local places

* At each selected split prime the passing slot has \(V\) of positive depth. Choose the other \(\gamma\) slot a square of depth two, and the passing \(\gamma\) slot of depth \(-3\) via the norm constraint. If the opposite \(V\) is polar, its clamp \(U\) has depth two; if that \(V\) is integral, choose the leading square unit of the depth-two \(\gamma\) to avoid a tie when \(V^2\) has depth two. The opposite \(U\) then has positive depth when \(V\ne0\) (or is zero). The passing clamp has depth at least two or is zero. Both first-square corrections are thus of positive depth, and the norm test has the squareclass of the inverse of the depth-two square.
* At foreign inert \(p\) with \(v_p(c)=2r>0\) and \(c\) square, choose \(\gamma\) of depth \(r\). Its leading unit can vary on the residue norm torus, so avoid equality with the leading \(V^2\) in case of tied valuations. Then \(U\) has positive depth or vanishes, and \(N(1+1/\gamma)=(1+\operatorname{Tr}\gamma+c)/c\) is square.
* At any prepared odd \(p\ne7\) in Section 2, take a rational local square \(\gamma=\sqrt c\) of negative depth \(2\bmod4\); perturb on the square norm-one torus to avoid exact zero denominators if needed. If \(v_p(V)\le0\), \(v_p(U)\le0\), so the square \(\gamma U^2\) dominates. If \(v_p(V)>0\), then \(v_p(U)=2v_p(V)\), so \(v_p(\gamma U^2)\ne0\bmod4\) and one square term dominates. The norm test is square because \(c\) is square and dominates the trace at these depths. The square claim is also immediate for \(V=0\).
* At \(2,7\) use the bounded point neighborhoods and \(u\) arbitrarily close to one. Then \(c\) is arbitrarily small and square, and \(W-1=O(c)\). Take \(\gamma=\sqrt c\) rational locally; the clamp and the first square are prepared by closeness to one, and the norm square is automatic. At the real place positive split slots for \(\gamma\) of product \(c>0\) give both squares, avoiding the finite set of denominators.

Thus the same canonically supplied point and contact data admit a terminal solution over every completion, once the revised fixed-prime preparations are used. The \(\gamma\) used over different completions need not come from one \(\gamma\in K\). In fact already the norm and last square alone, writing \(\gamma=a'+b'\sqrt2\) and \(N(1+1/\gamma)=t^2\), give the necessary quartic
\[
 8(b')^2=c^2t^4-2c(c+1)t^2+(c-1)^2 .
\]
This is generally genus one; the full generic curve from (3) has genus thirteen. Local existence is not a rational-point theorem for these curves.

## Reproduction

Run `node papers/pole_parameters/gamma_clamp_local_20261212/check.mjs`. It checks finite-field branch dependence and the descent constant on exact finite fixtures; the general statements are proved above, not inferred from that finite test.
