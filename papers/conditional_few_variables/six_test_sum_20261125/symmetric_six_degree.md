# Six-by-six contacts and cleared slope comparisons: eleven variables, degree at most 215041

This is a continuation of [the reciprocal-slope construction](slope_field_denominators.md), retaining all its stated arithmetic inputs, including ordinary rational abc. The sufficient coefficient is a fixed positive integer \(B\equiv7\pmod8\), with ineffective threshold. No new ordinary coordinate or arithmetic hypothesis is used. The result is a family of eleven-variable integer polynomials defining the literal integers, of total degree at most **215041** (previous bounds 257153 and 304001).

## 1. Shorter difference functions and cleared errors

Retain the three rank-four reciprocal-slope point algebras and the positive anchor
\[
 \beta=X^2+B,\qquad T=20+\operatorname{Tr}(S_A^2),\qquad M=\beta^4+T^4.
\]
Use the same notation as the preceding manuscript: a point of slope \(s\) and reciprocal abscissa \(F\) satisfies \(DF^2+s^2F=1\). For two points of slopes \(s,t\) and reciprocals \(F,G\) with \(s^2\ne t^2\), their difference has
\[
 f(Q_1-Q_2)=
 \frac{2DFG+Ft^2+Gs^2-2}{(s+t)^2},\qquad
 S_{Q_1-Q_2}=
 -\frac{st(s+t)+2D(Gs+Ft)}{s^2-t^2}.
\]
Indeed \(1/F=s^2+DF\) and \(1/G=t^2+DG\), which give the first formula from the preceding formula \((G-F)^2/[FG(s+t)^2]\). Also \(s^2-t^2=(G-F)(1/(FG)+D)\); multiplying the previous formula for the difference slope by this identity gives the second. These are exact identities on the stated guard, not local expansions.

Use the primitive reference \(H,H-R\), and \(U,U-A\) for the numerator. The six tests are the four reciprocal abscissas in the preceding manuscript, followed by
\[
 C_5=XS_U-S_H,\qquad C_6=X\overline{S_{U-A}}-\overline{S_{H-R}}.
\]
Only the field guards \(S_H^2-S_R^2\ne0,\ S_U^2-S_A^2\ne0\) are necessary. Their norms give a whole-character scalar guard of degree at most 8, since these expressions depend only on ordinary slope coordinates. In particular no resultant guard on the ordinate signs is necessary. For a passing slot, the four reciprocal tests imply formality of both pairs in the respective places. Their slopes have negative valuation. Dividing the two passing errors by their numerator-point slopes gives the corresponding ratio congruences to \(X\) modulo \(p^2\). The order-four relative logarithm estimate, multiplied by the integral reference indices \(h,h-1\), gives
\[
 hX\equiv j,\qquad (h-1)X\equiv j-m\pmod{p^2}.
\]
Thus \(X\equiv m\pmod{p^2}\), including local integrality, without assuming it before the comparison. The weaker congruence modulo \(p\) suffices for the height contradiction below.

For true integer witnesses \(X=m\ne0\), use \(A=[m]R,\ H=[h]R,\ U=[hm]R\). At the selected primes avoid the nonzero \(m\), as in the preceding preparation. Relative log accuracy at formal depth \(d\ge1\) gives the cleared errors valuation at least \(3d\) at their intended slots (the numerator and reference depths on each side agree). The squared-slope guards are secured by avoiding finitely many preliminary reference fibers, including all geometric sign choices; indeed they depend only on the ordinary slopes. Hence the changed tests preserve the canonical local preparation. The input factor still supplies zero.

## 2. Symmetric six contacts: a uniform height estimate

Take \(a=M+16,\ x=a-z,\ y=a+z\) and
\[
 G_6(t)=(t^2-1)(t^2-4)(t^2-9),\quad A_c=G_6(x),\quad H_c=G_6(y),
\]
\[
 c=3(H_c/A_c-1+3/H_c)=P_c/Q_c,\qquad
 P_c=3H_c(H_c-A_c)+9A_c,\quad Q_c=A_cH_c,\quad u=1/c.
\]
Guard \(P_cQ_c\ne0\). As in the preceding unequal-contact proof, outside a fixed bad set a simple \(x\)-contact survives as a negative odd valuation of \(c\) except possibly at a multiple \(y\)-contact; a simple \(y\)-contact survives except possibly at a multiple \(x\)-contact. The extra integral term \(-1\) and outer unit 3 do not change a unique negative minimum. At a nonintegral opposite argument its degree-six polynomial has even valuation. These statements follow by comparing the two valuations \(v(H_c)-v(A_c)\) and \(-v(H_c)\). At a lost simple contact both arguments are integral and both polynomial values vanish modulo the prime.

Write \(H=h(M)\), \(S=h(x)+h(y)\), \(D_*=d_x+d_y\), \(d_t=\log\operatorname{rad}\operatorname{den}(t)\), and let \(R_c\) denote the log of the consumed positive odd radical of \(u\). The denominator-sensitive simple-prime lower bound for degree six is \((4-2\epsilon)h(t)-2d_t-O(1)\), and the multiple-prime upper bound is \((1+\epsilon)h(t)+d_t+O(1)\). Both were proved from the ordinary abc binary-form estimate in [asymmetric_degree.md](asymmetric_degree.md). Average the two simple-minus-opposite-multiple estimates:
\[
 R_c\ge \tfrac32(1-\epsilon)S-\tfrac32 D_*-O(1).
\]
Using \(D_*\le d_M+S-H+O(1)\) gives
\[
 R_c\ge\tfrac32(H-d_M)-\tfrac32\epsilon S-O(1). \tag{1}
\]
The remaining negative \(S\) coefficient cannot be dropped. We repair it as follows.

Every lost simple prime divides one of the thirteen fixed translates \(2M+32+k\) for \(-6\le k\le6\): indeed \(x+y=2M+32\) and the two roots are from \(\{\pm1,\pm2,\pm3\}\). These translates are nonzero for positive \(M\). Their reduced numerators have log size at most \(H+O(1)\), so the entire collision support has log weight at most \(13H+O(1)\), uniformly in \(B,M,z\). In place of subtracting the opposite multiple-prime weight, subtract this collision bound on each side and average. This gives
\[
 R_c\ge(2-\epsilon)S-D_*-13H-O(1)
 \ge(1-\epsilon)S-12H-d_M-O(1). \tag{2}
\]
With \(\delta=3\epsilon/[2(1-\epsilon)]\), substitute the upper bound for \(S\) from (2) into (1):
\[
 (1+\delta)R_c\ge(3/2-12\delta)H-(3/2+\delta)d_M-O(1).
\]
The denominator structure of \(M\) gives \(d_M\le H/4+3h(X)/4\), exactly as before. Hence
\[
 (1+\delta)R_c\ge
 (9/8-49\delta/4)H-(9/8+3\delta/4)h(X)-O(1). \tag{3}
\]
The fourth-power lemma gives \(2h(X)\le \gamma H+O(1)\), \(\gamma=1001/997\), and the finite-point trace theorem gives \(m^2\ll1+H\). Taking \(\epsilon=1/1000\) in (3) proves \(R_c>0\) independently of the pole for sufficiently large fixed \(B\), since \(H\ge4\log B\). If a rational witness has \(X\ne m\), the local implication gives \(R_c\le h(X)+\log(1+|m|)+O(1)\) (indeed twice \(R_c\) has this upper bound). Substitution into (3) now yields
\[
 \left(\frac98-\frac{49\delta}4-
       \left(\frac{17}8+\frac{7\delta}4\right)\frac{\gamma}2\right)H
 \le (1+\delta)\log(1+|m|)+O(1).
\]
The exact coefficient is \(51161/1328004>0\). Thus the trace bound forces \(H\), and hence \(B\), bounded independently of the rational tuple. This proves soundness for every sufficiently large fixed \(B\). The constants in (1)--(3) depend only on fixed polynomial forms and exclusions, not on \(B\) or the slope. The argument works even when \(h(z)\) is arbitrarily larger than \(h(M)\).

## 3. Prepared pole, including the dyadic squareclass

The twelve positions of the two six-root lists are distinct since \(a>16\). Use precisely the inherited finite prime-pattern theorem, with the original square-denominator slope \(z\), all twelve positions, prescribed finite avoidance and the same compatible reference preparation. At a selected simple contact \(v_p(c)=-1\); the actual passing tests give the usual \(W\equiv1\) in the successful slot. At a foreign prime outside temporary preparation, an integral slope gives \(A_c,H_c\) units, and a nonintegral slope gives \(c\sim36a/z\) in the valuation sense (the temporary fixed-for-this-tuple set includes primes of \(a\), 2 and 3). The latter has positive even valuation since the actual selected slope has square reduced denominator. The old negative-odd-\(u\) reciprocal-gate argument handles the other foreign primes. Thus no new foreign-prime obstruction occurs.

For the dyadic preparation, normalize \(v_\rho(\rho)=1\) on \(\mathbb Q_2(\rho)\). The doubled generator has formal parameter depth three, and every nonidentity even multiple is formal at depth at least three. On the odd coset the abscissa is a unit and the ordinate has depth three, by the integral translation calculation in [the compressed model manuscript](../../../models/compression_20261202/README.md), section 4. Therefore \(v_\rho(S_A)=3\) for odd \(m\) and \(v_\rho(S_A)\le-3\) for even nonzero \(m\). The exact trace identity for any nonzero slope \(s=s_0+\rho s_1\) is
\[
 v_2(\operatorname{Tr}s^2)=1+v_\rho(s).
\]
Indeed \(2s_0^2+4s_1^2\) has two unequal valuation parities (with zero summands omitted). Thus for odd \(m\) the trace has valuation 4, so \(T=20+\operatorname{Tr}(S_A^2)\) has valuation 2; since \(B\equiv7\bmod8\), \(\beta=m^2+B\) has valuation at least 3. It follows that \(M\) has valuation at least 8, and \(a=M+16\) is a dyadic square of valuation 4. For even nonzero \(m\), \(T\) has valuation at most \(-2\), while \(\beta\) is odd. Then \(a=T^4(1+(\beta^4+16)/T^4)\) is again a dyadic square. In both cases the correction factor is \(1\bmod8\).

The retained Gaussian supplier gives the selected rational primes \(1\bmod8\), so the slope's numerator is \(1\bmod8\) when the prescribed square denominator has sufficient depth. Hence the canonical \(z\) is a dyadic square. The factor 3 in the definition of \(c\) is important: the leading coefficient is \(36a/z\), not \(12a/z\); it is now a dyadic square. At prepared places and positive real infinity choose \(z\) sufficiently large while the point functions stay in their bounded neighborhoods. Then \(c\sim36a/z\to0\), \(W\to1\), the reciprocal normalizer tends to one, and the actual physical pole \(e\sim7c\) has positive dyadic even depth in class seven, is real in \((0,1)\), and has nonnegative valuations at all other prepared primes. Together with the foreign-prime check this gives square reduced denominator. The same BB theorem supplies the two ordinary pole coordinates and the finite root. This proves completeness for every nonzero integer; the exterior input factor covers zero.

## 4. Degree census and exact prescription

Use exactly the field-denominator clearing and separator of [the reciprocal-slope manuscript](slope_field_denominators.md), changing only the six raw functions and \(P_c,Q_c\). The numerator/denominator weights are now
\[
 (2,0),(2,0),(2,2),(4,2),(2,0),(6,4).
\]
The denominator guard has degree 8. The center has degree at most eight, so the two contact polynomials have degree at most 48, and their difference is odd in \(z\) of weight at most \(5\cdot8+1=41\). Hence \(P_c,Q_c\) have weights at most 89,96. In the product of six factors with exponents \(1,1,1,1,2,2\), the weighted bounds are
\[
 L,N:588,\quad J:1176,\quad K_0:1272,\quad
 \mathcal R:2936,\quad q:1468.
\]
In particular the first terminal factor has weight at most 2544, the other two at most 196 each. The guard has degree at most \(8+89+96=193\); the total point-envelope degree remains 18 and the pole envelope may be \(M_q=L_0r_0^{734}\) in the notation of the parent. Thus the separator has weight at most 1486 and the rank is 128. The determinant with selector and exterior input factor has degree at most
\[
                  1+128(1+193+1486)=\boxed{215041}.
\]
The exact coefficient prescription is the rank-four point tables, field arithmetic, monic terminal root and bounded-prefix determinant of the preceding manuscript. Clear fixed rational denominators and divide by integer content. No ordinary coordinate is added. The new finite bound is not the measured degree of an expanded polynomial. The sufficient numerical \(B\) and expanded coefficient-height bound are not evaluated.

The [exact replay](verify_slope_degree.mjs) was executed: it checks 480 nondegenerate secant fixtures, 12 dyadic slope/trace fixtures, 12 field norm/trace clearing fixtures, both degree ledgers, all thirteen collision sums and the strict rational margin. The mathematical arguments, not these finite checks, establish the stated transfer under its inherited premises.


**Subsequent ordinary-abc degree improvement.** The [paired-slope construction](paired_slope_degree.md) gives 192769, and its [guard-outside-norm continuation](paired_slope_reciprocal_degree.md) gives 179969 in the same eleven coordinates, with the same retained arithmetic premises and ineffective coefficient convention. The present 215041 construction is preserved as an alternative.
