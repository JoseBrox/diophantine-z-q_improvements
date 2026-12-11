# A quartic definition using Vojta only in dimension at most two

The [binary-norm guard](binary_norm_guard_46.md) lowers the count to 46.
The [weighted-trace construction](weighted_trace_47.md) uses 47 variables under the same Vojta dimension.
The [automatic-residue construction](automatic_residue_48.md) uses 48 variables under the same Vojta dimension.
The [symmetric contact variant](symmetric_49.md) lowers the count from 50 to 49 under the same hypotheses.

**Conditional theorem.** Assume fixed-degree number-field Vojta in dimension at most two, in the ordinary and reduced-boundary forms used below, and retain the elliptic carrier, trace-index, compatible finite prime-packet, and Bhargava–Burungale rational-realization inputs of the pinned receiver cited below. Then an integer polynomial of exact degree four in **50 total rational variables**, including the input, has rational projection \(\mathbb Z\).

The coefficient choice is qualitative. The result lowers the dimension of Vojta required by the 44-variable three-dimensional construction, not its variable count. It does not evaluate a defining specialization.

## 1. The source and receiver

Retain the carrier, local comparison, norm and pole equations of the [43-coordinate odd/even receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b2fc7bc14ee11b021c730bd59d11a18100664532/papers/conditional_few_variables/odd_even_receiver43_20261211/README.md), but not its five contact coordinates or its height equation. Retain the scalar \(u\). For \(X\ne0\) the carrier supplies its integer index \(m\) and the trace \(t\) of the abscissa of its difference point. The receiver forces \(u\ne0\) by its prime-3 guard, independently of the contact equations. At good odd primes where \(X\) is a unit and \(v_p(u)>0\) is odd, it forces \(X-m\in p^2\mathbb Z_p\).

Use the eighth-power source of [the 44-variable construction, §1](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d5a2cf4530e8ec6deb77407c88802ee3e1f2ffc/papers/conditional_few_variables/one_pole_dimension_three_20261211/README.md):
\[
 M=B+8(X^8+(t+6)X^2),\qquad B>0,\quad B\equiv1\bmod8 .
\]
Only its source estimates and the resulting false-input upper bound are used; none of its contact geometry or threefold arguments is invoked. The reduced trace estimate is on a fixed resolved abelian surface; the trace-index estimate gives \(m^2=O(h(M)+1)\). The positivity gives \(h(M)\ge\log B\). The source inequalities give \(h(X)\le .13h(M)+O(1)\). At a good prime where \(M\) is integral but \(X\) is not, cancellation in the source forces \(v_p(\operatorname{den}t)=6v_p(\operatorname{den}X)\), so the total logarithmic radical of such primes is at most \(h(M)/1000+O(1)\).

In particular, for fixed \(\lambda\in\mathbb Z_{>0},b\in\mathbb Z\), put \(U=\lambda M+b\) and \(H_U=h(U)\). Define \(R\) to be the sum of \(\log p\) over good primes with \(U\) integral and \(v_p(u)>0\) odd. Away from the fixed primes of \(\lambda\), \(U\) is integral exactly when \(M\) is integral. Thus the same estimates apply with \(H_U\) in place of \(h(M)\), since these heights differ by a bounded amount. The unit-input \(p^2\) comparison and the numerator/denominator discard give \(R/2\le .75h(X)+H_U/2000+.25\log(1+|m|)+O(1)\) if \(X\ne0,m\). Consequently
\[
 R\le .196 H_U+O(\log(H_U+2))\qquad(X\ne0,m).
 \tag{1}
\]
The constants are uniform in the positive integer \(B\). This estimate applies to any choice of \(u\), since it uses only the receiver implication at primes counted in \(R\).

## 2. A fixed double cover and its discriminant

Put \(r_i(U)=iU^2+i^2\) for \(1\le i\le5\), and set
\[
 u=\prod_{i=1}^{5}(k-r_i(U)).
 \tag{2}
\]
Compactify the \((U,k)\)-plane in \(\mathbb F_2\), the compactification of the total space of \(\mathcal O_{\mathbb P^1}(2)\) obtained by adjoining the negative section \(C_\infty\). Write \(F\) for a fiber class and \(H=C_\infty+2F\). Each graph in (2) has class \(H\); since the polynomial has odd degree in \(k\), the reduced branch divisor also contains \(C_\infty\). There is no vertical branch at \(U=\infty\): there one replaces \(k\) by \(k/U^2\), changing (2) by a square factor \(U^{10}\). The five graphs have distinct values there, are disjoint from \(C_\infty\), and meet one another only in pairwise transverse crossings. In fact the \(i,j\) crossing has \(U^2=-i-j\) and \(k=-ij\); neither value of \(U\) is zero, and equality of sum and product determines the pair.

The branch class is \(5H+C_\infty=6C_\infty+10F\). The double cover has only ordinary double points, and the smooth resolution \(Y\) is crepant. The canonical divisor of \(Y\) is the pullback of
\[
 K_{\mathbb F_2}+\tfrac12(5H+C_\infty)=H-F.
\]
These assertions also follow locally from the normal forms \(y^2=x\) at a smooth branch and \(y^2=xy'\) at a transverse double crossing (with \(x,y'\) independent local parameters). On the affine plane one may take
\[
 h_H=h([1:U:U^2:k])+O(1),\qquad h_F=H_U+O(1),
 \qquad h_{C_\infty}=h_H-2H_U+O(1).
 \tag{3}
\]
In particular \(h_H\ge 2H_U-O(1)\). The first height comes from the complete system contracting \(C_\infty\). A fixed ample height on \(Y\) is \(O(h_H+1)\) off the exceptional curves of the resolution. For example, pull back \(H+F\) under the finite cover and subtract sufficiently small positive multiples of the resolution curves, giving an ample rational divisor on \(Y\). The resolution curves have effective heights bounded below off their support, and \(h_{H+F}\le (3/2)h_H+O(1)\).

For \(u\ne0\), lift \((U,k)\) in the affine chart to \(Y\) over \(\mathbb Q(\sqrt u)\). At odd \(p\), ramification of this field occurs exactly when \(v_p(u)\) is odd. The absolute degree-normalized logarithmic discriminant is therefore \(\tfrac12\sum_{v_p(u)\text{ odd}}\log p+O(1)\), including the square case. If \(U\) and \(k\) are both integral at a good prime, every odd valuation of \(u\) is positive and is counted in \(R\). Where \(U\) is integral but \(k\) is not, the local height of \(C_\infty\) equals \(-v_p(k)\log p\) for the standard integral model, and in particular pays for an odd valuation there. All good places with \(U\) nonintegral cost at most \(H_U\), or more precisely \(d_U=\log\operatorname{rad}(\operatorname{den}U)\). Summing the local contributions at the \(k\)-poles is bounded above by \(h_{C_\infty}+O(1)\), by effectivity and use of integral model metrics outside a fixed set. Thus the discriminant is at most \((R+d_U+h_{C_\infty})/2+O(1)\).

Apply ordinary Vojta to \(Y\) at degree at most two. Fix its error sufficiently small that it is at most \(\eta h_H+O(1)\), with \(0<\eta<1/20\). Off a proper closed exceptional set this gives
\[
 R/2\ \ge\ h_H-H_U-\eta h_H-\tfrac12(d_U+h_{C_\infty})-O(1)
      = (\tfrac12-\eta)h_H-\tfrac12d_U-O(1)
      \ \ge\ (\tfrac12-2\eta)H_U-O(1).
 \tag{4}
\]
This already contradicts (1) when \(B\) is large. Crucially, the surface, error and exceptional set in (4) are fixed before any coefficient of the guard or of the affine source \(U=\lambda M+b\) is chosen.

## 3. Avoiding the entire exceptional set at one prime

Project the exceptional set in (4) to \(\mathbb F_2\), include any exceptional image omitted by the chosen height comparison, and replace by the finite union of its conjugates if needed. This is a fixed proper closed set. Delete its irreducible components contained in \(C_\infty\), which cannot contain an actual point with finite \(k\). The remaining closed set meets \(C_\infty\) at finitely many points. Spread out over \(\mathbb Z[1/N]\); choose a sufficiently large good odd prime \(q\) and a residue \(b\bmod q\) such that the point over \(U=b\) on \(C_\infty\) is not in this reduction. This is possible since the intersection with \(C_\infty\) remains finite of bounded degree for all sufficiently large primes. Impose
\[
 v_q(U-b)\ge1,\qquad v_q(k)<0 .
 \tag{5}
\]
Then \((U,k)\) reduces to that point on \(C_\infty\), and lies outside the entire exceptional set on the affine chart. There is no need to classify its curves.

Choose \(\lambda=q^a\) with \(a\) fixed large enough for \(U=\lambda M+b\) to satisfy the first inequality of (5) at all canonical integer inputs. Here is the uniformity check. For \(X=n\ne0\) the difference is \([n]R_0\). At each place over the good odd prime \(q\), choose a sufficiently deep open formal subgroup on which the logarithm is an isometry and the valuation of the abscissa is minus twice the parameter depth. The compact quotient by that subgroup is finite. If \(r\) is the order of the class of \(R_0\) in the quotient and \(r\nmid n\), the abscissa is bounded on the compact complement of the subgroup. If \(r\mid n\), its valuation is \(-2c-2v_q(n/r)\) for a fixed \(c\), by the formal logarithm. Thus \(v_q(n^2 x([n]R_0))\) is bounded below uniformly. Taking traces preserves a uniform lower bound. The fixed zero-input chart also gives a fixed scaled trace, so enlarging \(a\) once handles it. The terms involving \(B,n^8,6n^2\) are integral. No uniformity at a prime selected later by the packet is assumed.

Encode (5) by \(vk=1\) and
\[
 q^2 G=(U-b)^2-dv^2
\]
with \(d\) a nonsquare unit modulo \(q\), followed by the [three-witness quadratic fixed-prime test](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/51bb61362187ae76bc130c65b66dd26976613448/papers/local_tests/finite_set_integrality_quadratic_20261211/README.md) for \(v_q(G)\ge0\). Since the binary form is unramified anisotropic, \(v_q(G)\ge0\) holds exactly when both \((U-b)/q\) and \(v/q\) are integral. The reciprocal is allowed because the packet below gives \(k\ne0\). All guard constants are now fixed. Take \(B\) sufficiently large in its prescribed progression. Equation (4) applies at every nonzero-input solution and excludes \(X\ne m\) by (1).

## 4. Integer witnesses and actual degree

For any integer \(n\), form the retained ordered canonical carrier or its zero-input chart, and fix \(U\) before selecting primes. The five \(r_i(U)\) are positive distinct rationals. Choose a fixed-for-\(n\) denominator dilation \(D\) with \(D^2r_i(U)\in\mathbb Z\); also choose it deeply divisible at \(q,2,7\) and the other prescribed finite places. Apply the retained compatible prime-packet to the **six** distinct positions
\[
 N,\qquad N-D^2r_i(U)w^2\quad (1\le i\le5)
\]
and set \(k=N/(Dw)^2\). The zero position is auxiliary, not a contact. The stated scope of [Sun, Theorem 4.1](https://arxiv.org/html/2610.20691v2#S4) includes any fixed finite list, a fixed denominator dilation, and arbitrarily large real slope. Retain the same compatible reduction-order and index-refinement inputs as in the pinned receiver; do not infer them from an unconditioned prime-tuple assertion. No prescribed unit residue for \(k\) is required.

The selected primes exceed all fixed-for-\(n\) divisors of \(D\). None can divide \(w\): if a nonzero-position prime did, it would equal \(N\); if \(N\mid w\), then every position would be divisible by \(N\). Thus each of the five contact primes has valuation exactly one in \(u\). The scalar \(u\) is the product of those five positive primes divided by \((Dw)^{10}\), so all other valuations are even. At \(q\), \(k\) has a deep pole; at the other prescribed finite places \(1/u\) can be made arbitrarily small. At 2, the five selected primes are each \(1\bmod8\), so \(u\) is a local square. At the real place \(u\) is positive and arbitrarily large. These are precisely the needed scalar preparations of [the 43 receiver, §5](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b2fc7bc14ee11b021c730bd59d11a18100664532/papers/conditional_few_variables/odd_even_receiver43_20261211/README.md). Its ordered index and point choices give the same selected-prime comparison depths. The actual scalar of its pole equations then has a square reduced denominator, lies in \((0,1)\), and is in deep dyadic class seven. [Bhargava–Burungale, Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2) supplies the rational pole witnesses last.

The retained 28 quadratic residuals have 38 coordinates, including \(X\) and \(u\). Add the fourth-power register, \(U,U^2,k\), two products of paired linear factors, and their product, for seven coordinates. The fifth factor times that product is the existing \(u\). Add \(v,G\) and the three fixed-prime witnesses, for five more. The source, contact and guard add ten quadratic residuals. The sum of the squares of all 38 residuals is an integer polynomial with 50 coordinates; the input-square row is the only one involving literal \(X\), so the coefficient of \(X^4\) is one and the degree is exactly four.

Run `node check.mjs` for the coefficient compiler replay: it checks all ten branch crossing pairs, quadraticity, full coordinate support, exact quartic degree and two exact expansions of the squared sum. Its three numerical coefficient tuples are illustrative; the qualitative exceptional-set choice, not those fixtures, gives a defining polynomial.
