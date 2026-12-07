# One rational point for scalar comparison and denominator growth

On the two-scale mixed-carrier route, the growth point can also serve as the scalar reference. This reduces the localized arithmetic problem of [4 December](../localized_gcd_20261204/README.md) from 15 to **14 ordinary rational coordinates before the denominator condition**. A rational certificate using two further coordinates would suffice for 16. We prove the reduction and its ordered arithmetic completeness below. Constructing the certificate remains open.

## The exact gain on a pair of cyclic points

Let \(E_r:y^2=x^3-2x\), \(P_r=(9/4,-21/8)\), and \(W_m=[m]P_r\) for \(m\ne0\). Write \(x(W_m)=g_m^2\) with either rational square root. Fix a finite set \(S\) of primes containing 2 and the source exceptions. Let \(B_m^\circ\) denote the part of the positive reduced denominator of \(g_m\) outside \(S\). For nonzero signed indices \(c,j\), put
\[
 d=\gcd(|c|,|j|),\qquad
 E(c,j)=\frac{B_c^\circ}{\gcd(B_c^\circ,\operatorname{den}(g_c^2/g_j))}.
\]
Then
\[
 \boxed{E(c,j)=\gcd\bigl(B_d^\circ,|j|/d\bigr).}                 \tag{1}
\]

Indeed, at a good odd prime \(p\), the reduction order \(r_p\) of \(P_r\) divides \(m\) precisely when \(W_m\) is formal. In that case its depth \(a_m=v_p(\operatorname{den}g_m)>0\) equals \(a_{r_p}+v_p(m/r_p)\), by the isometric formal logarithm. If \(r_p\nmid d\), at least one of \(W_c,W_j\) is nonformal. There is zero gain by the defining quotient, and \(p\nmid B_d^\circ\). Otherwise both are formal. The left exponent is \(\min(a_c,\max(0,a_j-a_c))\). Here \(a_j-a_c=v_p(j)-v_p(c)\). If this is nonpositive the right exponent is also zero. If positive then \(v_p(d)=v_p(c)\), so \(a_d=a_c\) and the two exponents agree. Excluded primes divide neither side. This proves (1), including cases where an individual nonformal square root has a positive valuation.

In particular \(E(c,j)\mid |j|/d\) and \(\log E(c,j)\le\log B_d^\circ\le q_r d^2+O(1)\), by the abscissa height comparison with \(q_r=\widehat h(P_r)>0\). Any positive-power gain \(\log E(c,j)\ge K|c|^\eta\) requires \(d\gg |c|^{\eta/2}\) for large \(|c|\).

## Diagonal specialization

Use the same input, arithmetic premises, good-prime set, guards, two scales and fixed coefficient progression as the [mixed-carrier proof](../mixed_carrier_all_depth_20261204/README.md). Its localized variant has rational-carrier points \(Q=W_c,T=W_j,H_r\). Replace every occurrence of \(H_r\) by the very same point \(T\), including its finite ordinate. The scalar tests now are
\[
 1/x(T),\qquad 1/x(Q),\qquad z_r(Q)/z_r(T),\qquad z_r=-x/y,
\]
with tags \(1,1,k\). Keep all six ordinary comparison tests and the aggregate \(V=\operatorname{Tr}x(N)+x(Q)+x(T)\). Its source height estimate still concerns the same three point roles. For any accepted rational characters, this specialization gives a tuple of the old comparison equations. Thus when the discrepancy is nonzero their proof gives
\[
 \log\max(1,|n|,|c|,|j|)\ll 1+|c|^{7/(3k)}+\log|c|.
\]
In fact the diagonal gives a stronger estimate. Put \(r=|c|/d\), \(s=|j|/d\) and \(B=\max(1,|n|,|c|,|j|)\). At a good odd scalar-support prime of depth \(\mu>0\), the ratio test gives
\[
 v_p(c)-v_p(j)>(k-3/4)\mu .
\]
Consequently \(v_p(r)=v_p(c)-v_p(j)\) there. The same argument at the forced prime 67 has \(\mu=L\). Writing \(N_0=\operatorname{num}(\tau-n)\), the parent divisibilities sharpen to
\[
 67^{(k-1)L+1}M_\beta^k\mid r,\qquad M_i\mid N_0 r\quad(N_0\ne0).
\]
For the second assertion each prime of the squarefree comparison radical either lies on scalar odd support, where it divides \(r\), or the ordinary comparison gives divisibility of \(N_0\). Thus \(h(\beta)\ll r^{7/(3k)}\), \(h(t_i)\ll |N_0r|^{7/6}\) and \(h(\rho)\ll 1+h(\beta)+\log r\), the last estimate using the forced divisor to absorb the coefficient term \(O(L)\). The aggregate height bound and \(|N_0|\ll(B+1)\exp(h(\beta))\) give, when \(N_0\ne0\),
\[
 B^2\ll |N_0r|^{7/6}+1+r^{7/(3k)}+\log r,\qquad
 \boxed{\log B\ll 1+r^{7/(3k)}+\log r.}                 \tag{2}
\]
Indeed the first term is bounded by a fixed multiple of \(B^{7/6}r^{7/6}\exp(O(r^{7/(3k)}))\), and \(B\ge r\ge1\). All constants have the same uniformity in \(L\) as in the parent.

A sufficient arithmetic certificate now only needs to force \(\log\max(|c|,|j|)\ge K r^\eta\), for uniform \(K>0,\eta>7/(3k)\) at sufficiently large \(r\). The forced 67 divisor takes \(r\) past this threshold by increasing \(L\) in the permitted progression. This criterion has no elliptic denominator in its statement. Either \(\log d\ge K r^\eta\) or \(\log E(c,j)\ge K r^\eta\) suffices separately, since \(d\le B\) and \(E\mid s\le B\). The stronger previously requested bound \(\log E\ge K|c|^\eta\), for \(\eta<2\), also remains arithmetically attainable as proved next.

## Simultaneous integer completeness

The original choice of \(T\) deep at **every** denominator prime of \(Q\) would fail on the diagonal. At scalar primes the ratio test requires \(Q\) deeper than \(T\). We use an entire elliptic denominator whose index avoids the scalar preparation moduli.

Fix an integer input in the nonexceptional branch, its label \(n=\tau\), the fixed coefficient exponent, and its scalar data. As in the mixed-carrier preparation, choose a reference index \(h\ne0\) and a source index \(C>0\) such that \(W_h,W_C\) satisfy all the finite and real scalar neighborhoods, with \(W_C\) deep compared with \(W_h\). Use small product neighborhoods around this pair; all scalar requirements are open there. They include all fixed places needed for the comparison poles. At finitely many nonarchimedean places the corresponding conditions on the two indices contain residue classes \(h,C\pmod M\) for a common positive integer \(M\). This follows by passage to a sufficiently small open subgroup of each compact local elliptic group and taking a common multiple of its finite quotient orders. Enlarge \(M\) to include the residue characteristics of these places. Neither \(M\) nor \(C\) is required to be uniform in the input.

Choose arbitrarily large positive \(u\equiv1\pmod M\) so that \(W_{Cu}\) lies in the prescribed real neighborhood of \(W_C\). This is possible since the nonzero multiple \([CM]P_r\) generates a dense subgroup of the real identity circle. Set \(c=Cu\), and let \(D_u\) be the part of \(B_u^\circ\) coprime to \(M\). The fixed finite-prime removal and the full denominator height estimate of the [all-depth source](../all_depth_growth_tradeoff_20261125/README.md) give, for this fixed input,
\[
 \log D_u=q_r u^2-o(u^2).
\]
At every removed good prime the formal logarithm bounds the depth by \(O_p(1+\log u)\). The estimate unconditionally concerns all depths of this cyclic denominator, with the fixed curve and generator of the source. Choose \(u\) so large that \(\log D_u\ge K(Cu)^\eta\); the constant \(K\) can be fixed in advance for all inputs because \(\eta<2\).

Choose an integer \(v\) by
\[
 v\equiv h\pmod M,\qquad v\equiv0\pmod{D_u\prod_{p\mid D_u}p^{v_p(C)}}.
\]
These congruences are compatible even when some primes of \(C\) divide \(M\), since the second modulus is coprime to \(M\). Set \(j=uv\), taking \(v>0\). Then \(j\equiv h\pmod M\). For \(p\mid D_u\), \(W_u\) is formal, so \(a_c=a_u+v_p(C)\) and \(a_j=a_u+v_p(v)\). Thus \(a_j-a_c\ge a_u\) and \(a_c\ge a_u\). The exponent on the left of (1) is at least \(a_u\); consequently \(D_u\mid E(c,j)\). This construction handles reduction orders that might otherwise conflict with scalar congruences: the order at each selected exterior prime already divides \(u\).

For each fixed \(u\) the solutions for \(v\) form a positive-density index progression. By real recurrence the corresponding \(W_{uv}\) can be taken in the reference neighborhood of \(W_h\) with unbounded \(j\). Thus all finite and real scalar tests hold simultaneously, the growth inequality holds, and the three tests can be fixed before the prime supplier runs. The bounded-at-seven scale depends only on the indicated aggregate. The same fixed-support avoidance and ordered choice of ordinary prime pattern, quadratic-carrier comparison points \(H,U=[n]H\), and three mixed-pole parameters apply as in the parent. The zero/exceptional branch is inherited. This proves completeness for the displayed arithmetic inequality. Any proposed rational realization must allow this ordering of witnesses or supply its own completeness proof.

## Exact zero gain on the diagonal comparison circuit

The comparison equations alone still admit canonical integer tuples with \(E=1\) and unbounded indices. Fix an integer input on the main branch and choose an index progression for \(T=W_j\) deep at all finite scalar and fixed preparation places. Take a single positive integer \(m\) sufficiently divisible that \(Q=[m]T\) is arbitrarily deep relative to \(T\) throughout a small such progression. At each finite place this follows from formal multiplication after entry into the formal logarithm neighborhood, including the bad place after deeper entry. One can increase \(m\) by integer factors without losing these finite smallness conditions. At the real place take \(m\) large enough for a nonidentity real \(m\)-torsion point to lie as close to the identity as required for the reference test. As \(T\) approaches this particular torsion point, \(Q\) tends to the identity, so both reciprocal tests and the scalar ratio satisfy the prescribed real smallness. Infinitely many actual \(j\) in the finite-place progression visit the resulting real open arc. None of these positive multiples is torsion. For each pair the three rational tests are fixed before the usual comparison-prime preparation. The same two scales and mixed-pole realization therefore apply. But \(c=mj\) and (1) gives \(E(c,j)=1\) identically. Hence the diagonal comparison equations by themselves cannot even force unbounded gain for canonical witnesses. This coexists with the good choices of the previous section and explains why a certificate must select between different rational witnesses over the same integer input.

| Ordinary coordinates | Count |
|---|---:|
| Input | 1 |
| Quadratic-carrier \(N,H,U\) | 6 |
| Rational-carrier \(Q,T\) | 2 |
| Slope | 1 |
| Shared mixed-class pole parameters | 3 |
| Finite-algebra selector | 1 |
| Total before a rational denominator certificate | **14** |

The retained finite-algebra rank before a new predicate is at most \(4^3 2^2 2^3=2048\) per branch. The diagonal removes one ordinary coordinate and a quadratic finite root. The quantities \(C,M,u,v,D_u\) are used only to prove existence. No membership or gcd operation on rational parameters has been implemented by counting these proof integers as constants. All degree and effectiveness qualifications of the two-scale parent continue to apply. The outstanding research problem is a rational predicate on this diagonal that forces a uniform positive-power gain and is complete with two additional coordinates for the 16-variable goal.

For the reduced-index criterion (2), the zero-gain family has \(r=m\) and \(d=|j|\) unbounded for each fixed integer input. It therefore also proves canonical completeness of the alternative common-index requirement \(\log d\ge K r^\eta\) for every fixed \(K,\eta>0\). This alternative may use witnesses with no localized denominator gain at all. A low-width rational test for this requirement is also open.

The standard-library checker tests (1) on actual curve multiples and verifies the coprime-moduli construction. Run `python3 -B papers/elliptic_divisibility/shared_scalar_reference_20261206/check.py` from the repository root.
