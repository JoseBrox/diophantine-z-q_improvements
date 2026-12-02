# One common multiplication numerator, 99-variable ordinary-abc identity model

We replace the two independent comparison numerators of the previous 100-variable ordinary-abc quartic model by one physical point \(U\), retaining one reference \(H\). The result has **99 variables**, including the three free rational operands/result, for both ambient addition and multiplication. It uses 88 quadratic residuals. The literal integer domain and its ambient equality certificate remain unchanged. The proof transfers the actual interpolated common-numerator machinery of v155 and improves its contact cost for two input groups. It retains ordinary rational abc, the rank-one carrier, full finite-point trace-height estimate, compatible prime-pattern/CRT/recurrence, local formal estimates and BB-native realization used by the cited parent. No new arithmetic premise is asserted. The sufficient coefficient remains ineffective.

## 1. Two-input point and contact interface

Use the curve \(E:y^2=x^3-Dx\) over \(K=\mathbb Q(\rho)\), \(D=(3-\rho)^2\), \(\rho^2=2\), with primitive reference step \(R=(1+\rho,2\rho)\), as in [v125](../../undecidability/abc_interpolated_mean_v125/README.md), [v128](../../undecidability/abc_curve_chart_elimination_v128/README.md), and [v155](../../undecidability/affine_elimination_v155/README.md). Write \(h_Q=-y(Q)/x(Q)^2\), \(f_Q=1/x(Q)\). Fix free inputs \(X_1,X_2,X_3\) and impose \(X_3=X_1X_2\) or \(X_3=X_1+X_2\). The comparison targets are \(Y_i=X_i^2+1>0\) (\(i=1,2\)); their integrality forces that of \(X_i\), by the reduced denominator argument.

Keep the reference chart, common numerator chart, primary ratio \(C_0=h_U/h_H\), and common shifted-abscissa chart of v155. In particular with \(\mu\) the exact contact mean, set
\[
 d=2y(U)h_{H-R},\quad D_c=d^2,\quad I=1/D_c,\quad
 L_c=I(x(U)-d\mu).
\]
The two private points \(A_i\) have abscissas \(x(U)-d\mu+D_c e_i\); their scaled ordinates and shifted squares satisfy the two copies of the v128 curve identity. The unit \(D_cI=1\) excludes a zero common scale. Put \(D_i^{\rm fail}=\operatorname{Tr}(e_i^2)/(u+\operatorname{Tr}(e_i^2))\), compiled as in v155 with the shifted square and the common trace register. In particular \(m_i\), the free index of \(A_i\), is always an integer; torsion is permitted.

Set
\[
 T=20+\operatorname{Tr}(x(A_1)+x(A_2)+2(3-\rho)),\quad
 L=X_1^4+X_2^4,\quad
 M=B+2(L^4+T^4),\quad a=M^4+784
\]
where \(B\ge1\) is a fixed positive odd integer. Both embeddings of \(x(A_i)+3-\rho\) are nonnegative on the respective curves, hence \(T\ge20\). The equation for \(T\) uses the displayed shifted point chart and is quadratic. Because \(Y_i-1=X_i^2\), the equation for \(L\) is quadratic without two private fourth-power registers.

Write \(\gamma=1001/997\). The binary positive-power estimate of [v58](../../papers/elliptic_heights/signed_mixed_power_height_20261117_v58.tex) gives, with zeros allowed by taking the one-term limit,
\[
 h(1:X_1:X_2)\le\gamma h(L)+O(1)\le\gamma^2 h(M)+O(1),
 \qquad h(T)\le\gamma h(M)+O(1).
\]
Use absolute values for signed inputs. For the zero pair the assertion is immediate. The uniform positive-shift inequality for \(M=B+2(L^4+T^4)\) is precisely the one in v126. The finite-point trace-height bound of the parent gives \(m_i^2\ll 1+h(T)\); all constants here are independent of \(B\). The degree-four center is a dyadic square: as in [v152, section 2](../../undecidability/abc_dihedral_contact_v152/README.md), \(v_2(M)=0\) or \(v_2(M)\le-2\). In the former case \(a\equiv1\bmod8\), and in the latter \(M^4\) dominates \(784\) by sufficient depth. This uses the actual height-tree root, not an arbitrary dyadic \(M\).

## 2. A two-group split pencil with a common derivative

Take the disjoint signed radii \(\pm(2,16,21,25)\) and \(\pm(5,14,23,24)\). Their monic polynomials in the squared argument have the same four leading coefficients:
\[
 P_0(r)=r^4-1326r^3+553809r^2-72754084r+282240000,
 \quad P_1(r)=P_0(r)+1210809600.
\]
These identities follow by multiplying the four factors for each radius set (equivalently the first three power sums of the squared radii agree). Set \(G_i(t)=P_i(t^2)\), \(F_i=G_i(a-z)G_i(a+z)\) and \(r_i=-\partial_a F_i/(16F_i)\), with \(z\) held fixed. Impose \(r_1+r_2=2c,\ uc=1\) and eliminate the second weight by the affine substitution \(r_2=2c-r_1\) (the implementation uses zero-based subscripts).

For each \(t=a\pm z\) store \(r=t^2,\ s=r^2,\ A=P_0(r),\ K_*=P_0'(r),\ \partial_t G_0=2tK_*\). Each evaluation is quadratic in the stated registers, since \(r^3=rs,\ r^4=s^2\). Store the common product \(A_x A_y\). For \(s_i=0,1210809600\), the derivative row is
\[
 16r_i(A_x A_y+s_i(A_x+A_y)+s_i^2)
  +D_x(A_y+s_i)+D_y(A_x+s_i)=0.
\]
The first product here is the shared stored coordinate. Each row is quadratic. All divisors \(F_i\) are nonzero: a zero would be a single simple factor since \(a>25\), so its derivative would be nonzero, contradicting the derivative row. Thus the intended normalized weights are exact. The pencil uses only eleven evaluation helpers, one independent group weight, and the common center and slope.

## 3. Denominator-sensitive radical estimate

Let \(x=M^4-z,\ y=M^4+z\); the contact factors are \(x+d\) and \(y+d'\) for fixed positive shifts \(d,d'\in[759,809]\). Define \(H_*=h(M)\), \(d_x=\log\operatorname{rad}\operatorname{den}(x)\), and \(d_y,d_M\) analogously. All shifts, their nonzero differences and sums, the normalizing integers and bad primes are put in a fixed finite exceptional set. Work outside it.

For a fixed split polynomial of degree \(l\) with distinct integral roots, use the standard binary-form consequence of abc (as cited in [v63, Lemma 1.1](../../papers/conditional_few_variables/derivative_detector11_20261117_v63.tex)) on the homogeneous polynomial *including the denominator factor*. For \(t=A/B_t\) reduced, its degree is \(l+1\), and \(\gcd(B_t,\prod(A+dB_t))=1\). Hence the numerator radical has logarithm at least \((l-1-\varepsilon)h(t)-d_t-O(1)\). Subtracting from the logarithmic numerator size, at most \(l h(t)+O(1)\), bounds the multiple-prime weight by \((1+\varepsilon)h(t)+d_t+O(1)\). Subtract this again to get the simple-prime weight at least
\[
 (l-2-2\varepsilon)h(t)-2d_t-O(1).
\]
This is the denominator-sensitive argument of [the 52-variable unary source, section 2](../../computation/denominator_radical52_20261125/README.md), applied here to each group and the full opposite-side product.

Start with a simple prime of group \(i\) on the \(x\) side. If the opposite side is nonintegral, the logarithmic derivative contributions of all its factors are integral, so the primary simple factor is the unique pole. This is the denominator-prime recovery of v155. If the opposite side is integral, discard its multiple primes, bounded by the preceding estimate for the full sixteen-factor polynomial. If both sides have simple factors, derivative cancellation can occur only if their sum is zero mod \(p^2\), i.e. \(p^2\mid 2M^4+d+d'\). The power-multiple lemma of v63 bounds the logarithmic multiple support of the product over the distinct positive sums \(d+d'\) by \((2+\varepsilon)H_*+O(1)\). All nonvanishing hypotheses follow from positivity. At a surviving prime \(v_p(u)=1\), the normalized weights \(\omega_i=r_i/c\) are integral, each active group has unit weight, at most two groups are active and their weights sum to 2 mod \(p\). This is the same logarithmic derivative argument as in v152; it does not require the two roots to belong to the same group.

Let \(R_i\) be the product of the primes satisfying these conditions with group \(i\) active, before removing any input-denominator or label prime. Starting on either side proves
\[
\begin{split}
 \log R_i&\ge (6-2\varepsilon)h(x)-(1+\varepsilon)h(y)
              -2d_x-d_y-(2+\varepsilon)H_*-O(1),\\
 \log R_i&\ge (6-2\varepsilon)h(y)-(1+\varepsilon)h(x)
              -2d_y-d_x-(2+\varepsilon)H_*-O(1).
\end{split}
\]
Taking the average gives \((5/2-3\varepsilon/2)(h(x)+h(y))-\tfrac32(d_x+d_y)-(2+\varepsilon)H_*-O(1)\).

The elementary denominator inequality of the 52-variable source (section 3) is
\[
 d_x+d_y\le d_M+h(x)+h(y)-4H_*+O(1).
\]
For clarity, if the denominator exponents of \(x,y,x+y\) are \(e_1,e_2,e_3\), then
\(\mathbf1_{e_1>0}+\mathbf1_{e_2>0}\le
\mathbf1_{e_3>0}+e_1+e_2-e_3\).
Also the logarithm of \(\operatorname{den}(x)\operatorname{den}(y)/\operatorname{den}(x+y)\) is at most \(h(x)+h(y)-h(x+y)+\log 2\), by reducing the ordinary sum of fractions. Since \(x+y=2M^4\), its denominator radical is bounded by \(d_M+O(1)\), and its height is \(4H_*+O(1)\). This proves the claimed inequality. Using \(h(x)+h(y)\ge4H_*-O(1)\) and \(d_M\le H_*\) in the average, with \(\varepsilon=1/100\), gives
\[
                         \boxed{\log R_i\ge(643/100)H_*-O(1).}
\]
Unlike the coarse simple-prime estimate, this is enough at the degree-four center, even though we are discarding primes on the entire opposite product. It also avoids introducing a higher power of each individual input into the height tree.

## 4. Two-group local extraction with one common numerator

Retain the v155 common selector
\[
 R_c=c f_U+c^2 f_H^2+\overline{f_{H-R}}^2,\quad
 V=R_c^2+c(C_0-\mu)^2,\quad D_h\operatorname{Tr}V=\operatorname{Nm}V.
\]
Use the exact mean \(2c\mu=r_1Y_1+r_2Y_2\). At a retained simple prime we discard input-denominator primes and the primes dividing any nonzero \(m_i\), as in v148. After these exclusions, all \(Y_i,\mu\) are integral locally. In the fixed chart the trace selector yields \(v(D_h)>0\) exactly when there is a successful slot with \(H,U\) formal, \(H-R\) formal at the opposite slot, and \(C_0\equiv\mu\) mod \(p\); the parity and uniqueness proof is v145/v148. At that slot the primary-depth calculation of [v123, section 3](../../undecidability/abc_scalar_failures_v123/README.md) shows that the two private shifted errors have strictly positive primary valuation, without yet assuming the opposite unit condition. In particular the rational failure fractions \(D_i^{\rm fail}\) are then Boolean, residue zero precisely for passing opposite shifted error. This order of deduction is necessary.

For the two groups there is no need to store the full weighted variance. Put \(s=\operatorname{Tr}(h_U)\), \(T_s=(s+s^{-1})^2\) with the old inverse guard, and define the following rational registers:
\[
 F=r_1D_1^{\rm fail}+r_2D_2^{\rm fail},\qquad
 cW=r_1(Y_1-\mu)+F^2+T_s^2,\qquad
 Z=D_h^2+cW^2,\quad \alpha=u+Z^2.
\]
In the implementation \(W^2\) is stored. The terminal normalizer and scaled native pole are literally the v155 rows, with \(\tau=\alpha/(1+\alpha)\), \(b_{\rm pole}=7c\tau^2\). Equations are quadratic. Set \(J=F/c\), \(B_{\rm loc}=\omega_1(Y_1-\mu)\) as physical expressions. Then \(W=B_{\rm loc}+cJ^2+uT_s^2\).

At the retained simple prime the negative-odd pole obstruction forces \(v(\alpha)>0\), hence \(v(Z)>0\); the two terms in \(Z\) have opposite valuation parity, so \(v(D_h)>0\) and \(v(W)>0\). This gives the common slot first, allowing application of the primary-depth calculation. Now \(B_{\rm loc}\) and \(J\) are integral. If \(s\) is not a unit then \(v(uT_s^2)=1-4|v(s)|\le-3\), while \(v(cJ^2)\ge-1\) and \(v(B_{\rm loc})\ge0\), contradicting \(v(W)>0\). Thus \(s\) is a unit. Next \(v(J)>0\), since otherwise the unique negative term has valuation \(-1\). It follows that \(B_{\rm loc}\equiv0\bmod p\). Since the sum of active weights is 2 and a single active weight is a unit, the Boolean sum \(J\equiv0\) forces each active failure zero. The exact mean and \(B_{\rm loc}\equiv0\) force every active \(Y_i\equiv\mu\pmod p\) (if both are active, divide by each unit weight; if one is active, use the mean). The unit condition on \(s\) makes the opposite value of \(h_U\) a unit, as in v125, because its primary value is formal and positive in valuation. All hypotheses of the signed abscissa extraction of v123/v119 now hold. Thus \(Y_i\equiv\pm m_i\pmod p\) at every active retained prime. No assertion about a preferred sign is necessary.

The total logarithmic cost of the input-denominator exclusion is at most \(h(1:X_1:X_2)\le\gamma^2 H_*+O(1)\). That of the label-prime exclusion is at most \(\sum_i\log(1+|m_i|)\). If \(Y_i\ne\pm m_i\), the nonzero numerator of \(Y_i^2-m_i^2\) has logarithm at most \(2h(Y_i)+2\log(1+|m_i|)+O(1)\le4\gamma^2 H_*+2\log(1+|m_i|)+O(1)\). Therefore
\[
 \left(\frac{643}{100}-5\gamma^2\right)H_*
 \le\sum_j\log(1+|m_j|)+2\log(1+|m_i|)+O(1).
\]
The coefficient is the positive rational \(138147287/99400900\). By the trace-index bound the right side is \(O(\log(2+H_*))\). This contradicts \(M\ge B\) for sufficiently large fixed \(B\). Hence both \(Y_i\) are integral and so are both \(X_i\). The result coordinate is then integral and satisfies exactly the requested ring operation.

## 5. Completeness, including every foreign denominator prime

For any integer inputs choose \(A_i=[Y_i]R\) with the nonzero positive labels \(Y_i=X_i^2+1\). Fix the height data and contact center before choosing the prime pattern. There are 32 distinct positions of the form \(\pm(a+d)\) in the slope, or equivalently the roots of the two products \(G_i(a-z)G_i(a+z)\). The supplied compatible finite-prime theorem and all-sign two-index CRT apply as in v125/v155. At each selected prime exactly one group is active. The exact mean is congruent to that group's target. The formal-group interpolation of v125 (section 1, using the supplied Sun audit) now chooses the same \(H\) and the **same \(U\) for both groups**, satisfying each active opposite shifted-error condition and the common primary comparison. It uses arbitrary prime-power accuracy in the opposite numerator congruence, not a simultaneous multiplication identity for two distinct labels at the same prime. All selected primes avoid the nonzero label factors and fixed excluded point coordinates; the primary-depth and opposite unit conditions hold. Hence the selected primes have \(v(u)=1\), \(D_h\) positive, \(J\) positive, \(B_{\rm loc}\) positive and \(s\) a unit. Then \(W,Z\) are positive in valuation and \(v(\alpha)=1\), so \(v(b_{\rm pole})=1\).

At a foreign prime outside temporary preparation, an integral slope gives all contact factors units; hence \(c\) is integral and \(v(u)\le0\). A nonintegral slope and unit center give \(c\sim a/z^2\) in the precise valuation sense of v152, so the valuation of \(u\) is even. This follows by the symmetric monic radii of each polynomial, whose sum is zero; the leading term of \(-(\partial_a F_i)/(16F_i)\) is \(a/z^2\). At a negative odd valuation of \(u\), \(\alpha=u+Z^2\) has negative valuation by parity, and \(\tau\) is a unit. Thus \(b_{\rm pole}\) has positive valuation there; even valuations of \(u\) give even valuations of the pole outside 7. These checks are independent of new point denominators.

At the fixed finite places and real infinity the same bounded reference/numerator neighborhoods and large-slope preparation as v125/v152 can be used, with nonzero \(d,s\) and nonzero reciprocal functions. We have \(c\sim a/z^2\), \(\omega_i\to1\), and \(\mu\to(Y_1+Y_2)/2\); the shifted errors remain bounded and the private fractions tend to zero. The limiting common field selector is \(\bar f_{H-R}^4\), of nonzero trace (both real fourth powers positive); choose nonvanishing bounded neighborhoods. Consequently \(D_h\) is bounded, \(W\sim uT_s^2\), \(Z\sim uT_s^4\), and \(\tau\to1\). These limits give the old native BB preparation for the actual \(b_{\rm pole}\sim7c\), including its class at 2 since \(a\) is a dyadic square and its real range \(0<b_{\rm pole}<1\). All odd foreign valuations and all prepared primes have therefore been accounted for. The old BB-native theorem supplies the terminal witnesses; the v155 scaled rows follow by the same substitutions, and are equivalent to the physical native pole whenever \(u\ne0\). This proves full completeness for every integer input pair, including zeros and negative inputs.

## 6. Exact circuit and complexity

The [compiler](compile.mjs) reads the pinned v155 parent coefficient table (Git blob a573be1b1fe0c5fd457ba4ea6acfbc359af7be08). It copies precisely 62 source-independent reference, numerator, two private point, selector and native pole rows, reindexed by variable names, and replaces the source equations, height tree, twelve-input derivative weights and variance by the displayed two-input equations. It checks full support and exact quadratic degree. For each of addition and multiplication the result is 99 variables, 88 rows, degree four after the sum of squares. See the [executed receipt](verification.json). The fixture coefficient \(B=1\) is not a certified defining choice. The complete arithmetic profile is \((1;52,\text{implicit},99,99;4)\) with ambient equality width 53 (or a separately specified identity equality chart). The two-input integer tuple certificate of width 98 follows by deleting the result coordinate and operation row. It improves the fixed-uniform quartic translation to
\[
                    N_{\mathcal T}(k,L)\le98\lfloor k/2\rfloor+52(k\bmod2)+L
\]
for the literal identity model. Here \(k\) external integer inputs are partitioned into pairs and any single input, followed by the rational arithmetic circuit of \(L\) operations. All original input coordinates remain identifiable. The sufficient pair coefficient is fixed but ineffective, just as in the parent.

The previous 100-coordinate two-numerator circuit remains a useful coefficient-height alternative. The new shared pencil has larger integer coefficients, but the variable saving takes precedence under the adopted protocol. The one-numerator mechanism in this manuscript is specific to the identity model: the equality of the two actual rational input values with their integer labels is enforced separately by selective primes, and multiplication of those rational values is a literal quadratic row. It does not by itself remove a numerator in the general three-elliptic-code multiplication test. For unrestricted degree the earlier [v110](../../undecidability/abc_selective_pole_v110/README.md) already shares a physical numerator among all input comparisons and gives ambient width 15; no new reduction to that bound follows just from this quadratic pencil.
