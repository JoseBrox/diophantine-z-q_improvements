# Capturing input odd-exponent mass in the existing fourteen-coordinate receiver

## Result and scope

Use the arithmetic inputs of the [shared scalar reference](../shared_scalar_reference_20261206/README.md), the [mixed carrier](../mixed_carrier_all_depth_20261204/README.md) and the [simultaneous mixed-class poles](../../pole_parameters/mixed_class_simultaneous_20261125/README.md). There is no new abc, OM or WM hypothesis.

For every fixed \(\delta>0\) there is one polynomial in **14 total rational variables**, including the input, accepting every integer and accepting \(O_\delta(H^\delta)\) nonintegers of naive height at most \(H\). This improves the width of the previous [sixteen-variable approximation](../reduced_index_certificates_20261206/false_input_count.md). This is **not** a defining polynomial for \(\mathbb Z\): the bound does not imply finiteness of the set of false positives.

In fact the two mixed poles themselves can charge the full odd-exponent mass of both the reduced input denominator and several translated numerators. With two more ordinary rational witnesses, the [definite quaternion test](../reduced_index_certificates_20261206/finite_places.md) can be combined with this charge to give exactness on a domain containing all rational numbers whose reduced denominator has only odd prime exponents. The domain can also allow arbitrary exponents at a preassigned finite set of primes. This is a partial sixteen-variable theorem, not a global one.

## 1. Scalar substitution and fixed preparations

Write \(x=a/b\) in lowest terms, \(b>0\), and retain
\[
 X=G(x)=\prod_{i=0}^{465}(x-i),\quad
 \tau=1+X^2=A/b^{932},\quad
 \beta=1632X^2+2477=1632\tau+845.
\]
Here \(A>0\), \((A,b)=1\), and \(h(\tau)=\log\tau+932\log b\). In particular \(\tau\in\mathbb Z\) implies \(x\in\mathbb Z\). Use the original zero-product branch. Set \(L=3\); this belongs to the allowed progression for the marker menus. Put
\[
 T=(1224(67^2+1))^2,\quad
 q=T\frac{\beta(\beta-1)}{(\beta-2401)(32\beta+343)},\quad
 P=2\cdot3\cdot7\cdot17\cdot67\cdot113\cdot233,\quad K_0=P^8 .
\]
For either fixed sign \(\sigma\in\{-1,1\}\) make the following substitution throughout the scalar, its scale, its comparison factors and the physical mixed poles:
\[
 \ell_{\sigma,i}(x)=1+K_0(i+\sigma x)\quad(1\le i\le5),\qquad
 q'=q\tau\prod_{i=1}^5\ell_{\sigma,i}(x),\qquad
 \rho'=(7/9)^2\,102^2\,67^3\,\frac{7q'}{(1+7q')^2}.
\]
This is a finite union of two source systems, not a sign variable. Guard \(q'\), \(1+7q'\), and all substituted denominators, in particular both scales. The height bound is
\[
 h(\rho')\ll1+h(\tau).
\]
Indeed \(h(q)\ll1+h(\beta)\), \(h(\beta)\le h(\tau)+O(1)\), and \(932h(x)=h(\tau)+O(1)\) by the height formula for a fixed rational polynomial map of degree 932.

For integer \(x\) choose a sign with \(\sigma x\ge0\). Then \(q'\ge q>1\), so \(0<\rho'\le\rho<1/167\), where \(\rho\) is the original mixed scalar. At each prime of \(P\), the multiplier \(\tau\prod\ell_{\sigma,i}\) is congruent to 1 modulo at least \(p^2\), and modulo \(2^3\) at 2. This follows from \(G(x)\in466!\mathbb Z\). At these places the original \(q\) and \(1+7q\) are respectively of nonnegative depth and a unit. Thus
\[
 \frac{\rho'}{\rho}
 =\left(\tau\prod_i\ell_{\sigma,i}\right)
   \left(\frac{1+7q}{1+7q\tau\prod_i\ell_{\sigma,i}}\right)^2
\]
is a unit congruent to 1 to the same precision. In particular the dyadic squareclass and depth, the depths at 3 and 7, the odd depth 3 at 67 and the two marker residues modulo \(113^2,233^2\) are preserved. The finite computations at \(X=0,L=3\) and the valuation margins for all integral \(X\in466!\mathbb Z\) are checked by [check.py](check.py).

Every negative valuation of \(\rho'\) on these integer data is even. For \(p\ne67\), the prefactor is a rational square and the map \(s\mapsto s/(1+s)^2\) has valuation \(|v_p(s)|\) if \(v_p(s)\ne0\), and \(-2v_p(1+s)\) otherwise. At 67 the preserved valuation is 3. Thus the positive squarefree part \(J\) of \(\rho'/7\) is odd, congruent to 1 modulo 8, coprime to 7, and contains 67. These are precisely the scalar class conditions in sections 3--4 of the mixed-class pole theorem.

For arbitrary rational data we allow either sign branch even if \(\rho'<0\). Only the nonzero guards are imposed; positivity is needed for canonical witnesses, not for the local extraction or the scale height inequality. We do not claim that the anchor valuation is still 3 on all rational inputs, and do not use that assertion. All parameters, including \(L\), are fixed before the input height varies.

## 2. Soundness estimates for the modified receiver

Keep the mixed carrier's three quadratic-field points and two rational-carrier points \(Q=W_c,T_r=W_j\), with nonzero integer indices \(c,j\), and put \(r=|c|/\gcd(|c|,|j|)\), \(B=\max(1,|n|,|c|,|j|)\). The input label is the genuine integer \(n\) of the root point, not a quantified integer variable. Keep the two scales with \(\alpha_1=1+\rho'\psi(V)^2\), \(\psi(v)=v/(1+7v^2)\), and the fixed ten-contact lists and poles, including the fixed shifts. Keep the three scalar tests \(1/x(T_r),1/x(Q),z_r(Q)/z_r(T_r)\) of tags \(1,1,k\), respectively, for a fixed integer \(k\ge3\). Use the same six ordinary tests, the same clipping formula, the same three ordinary mixed-pole coordinates and all their finite-root equations.

Exclude the fixed bad primes of the original proof and enlarge the exclusions by the finite set specified below. All valuation arguments here are outside this enlarged set. In particular 67 may be excluded. If \(v_p(\rho')\) is odd, the scalar-unit argument still gives at least one unit \(R_i\). It uses the two disjoint contact/pole sets at that prime and the fact that \(\alpha_1\) either has negative valuation or is 1 modulo \(p\) when the scalar has odd valuation; this follows by comparing \(1\) and \(\rho'\psi(V)^2\). It does not need \(\rho'\) positive. The negative-odd pole exclusion forces \(\mu=v_p(\rho')>0\). By the same local product estimate as in section 3 of the mixed-carrier proof, the scalar tests put both rational-carrier points in the formal group and give
\[
 v_p(r)=v_p(c)-v_p(j)>(k-3/4)\mu .
\]
This uses additivity and the isometry of the formal logarithm on the rational curve at good odd primes; the initial formal depth cancels. At a reduced ordinary contact prime with even scalar valuation the original six-test extraction is unchanged. With \(N_0=\operatorname{num}(\tau-n)\ne0\), the squarefree ordinary radicals \(M_i\) therefore satisfy \(M_i\le |N_0|r^{1/k}\).

The ten-contact height estimate is \(h(t_i)\ll1+M_i^{7/6}\), including the bounded fixed contacts (and the guards where the parent omits exact contacts). The mixed aggregate estimate \(B^2\ll1+h(V)\) and
\[
 4h(V)\le h(\alpha_1)+h(\rho')+O(1)
\]
remain valid for the signed nonzero scalar; the latter is the height inequality for squaring, multiplying by \(\rho'\), and translating by 1. Since \(h(\alpha_1)\le h(t_0)+h(t_1)\), we obtain on a false comparison
\[
 B^2\ll1+h(\tau)+(|N_0|r^{1/k})^{7/6}.
\]
Using \(r\le B\) and \(|N_0|\le 2B\exp h(\tau)\) gives exactly the exponent absorption of [input_height.md](../reduced_index_certificates_20261206/input_height.md):
\[
 \log B\le\frac{7k}{5k-7}\,h(\tau)+O_k(1)
          \le\frac{21}{8}h(\tau)+O_k(1). \tag{1}
\]
The constants here may depend on the fixed scalar and the enlarged exclusions. Unlike the earlier argument we do not need uniformity in \(L\).

## 3. Full odd-exponent charge at the input primes

For a fixed finite set \(S\) of primes, write
\[
 O_S(d)=\prod_{\substack{p\notin S\\v_p(d)\ {\rm odd}}}p^{v_p(d)}
 \qquad(d\in\mathbb Z_{>0}).
\]
Use \(S\) containing all old exclusions and all primes of \(P,T\), \(1632\), \(32\), and the nonzero constants obtained by specializing the old four beta factors at \(\beta=845\). For each sign and each of the five rational roots of the linear forms, include the prime factors of the numerators of \(\tau,\beta,\beta-1,\beta-2401,32\beta+343\) at that root. These are all nonzero: \(\tau\ge1\) and \(\beta\ge2477\) on the real axis. Include the primes of the pairwise nonzero differences of the linear roots and their fixed denominators. This is a fixed finite enlargement, independent of \(x,c,j\) and of the slope. It can be enlarged further by any prescribed finite set.

Put \(D_{\sigma,i}=\sigma K_0 a+(1+K_0i)b\); the branch guards imply these integers are nonzero. Outside \(S\), the supports of \(A,b,D_{\sigma,1},\ldots,D_{\sigma,5}\) are pairwise disjoint. Indeed at a prime of \(b\) each linear numerator is a unit. At a prime of a linear numerator the reduced input is integral, equals its fixed rational root modulo \(p\), and by the exclusions all the other factors and old beta contacts are units. At a prime of \(A\), \(\beta\equiv845\bmod p\) and all linear factors are units.

* If \(p\mid A\), outside \(S\), then \(v_p(q')=v_p(A)\).
* If \(p\mid D_{\sigma,i}\), outside \(S\), then \(v_p(q')=v_p(D_{\sigma,i})\).
* If \(p\mid b\), outside \(S\), set \(e=v_p(b)>0\). The polar beta factors give \(v_p(q)=0\), since the ratio of their leading terms is a unit. Thus \(v_p(q')=-937e\), from the degree 932 of \(\tau\) and the five degree-one factors.

The scalar normalization converts each nonzero depth of \(q'\) into its absolute value at these primes. In particular all their odd depths give the index divisibility proved above. Combining coprime factors yields the new bound
\[
 \left[
   O_S(A)\,O_S(b)^{937}
      \prod_{i=1}^5 O_S(|D_{\sigma,i}|)
 \right]^{k-1}\mid r . \tag{2}
\]
This holds with all exponents retained, not merely with the radicals of the contributing primes. The fifth linear factor is important for denominator parity. From (1)--(2), by choosing \(k\) sufficiently large, every accepted noninteger obeys
\[
 \log O_S(A)+937\log O_S(b)+\sum_i\log O_S(|D_{\sigma,i}|)
 \le \frac{21}{8(k-1)}h(\tau)+O_k(1). \tag{3}
\]
For every fixed \(\epsilon>0\) one may make the right-hand side strictly less than \(\epsilon h(\tau)\) for all sufficiently large input heights. To impose the strict bound at every noninteger, add the nonvanishing guard
\[
 \prod_{\substack{u/v\notin\mathbb Z,\ (u,v)=1,\ v>0\\
                  \max(|u|,v)\le H_0}}(v x-u)\ne0
\]
for a sufficiently large fixed integer \(H_0\). This is a finite polynomial guard on the existing input and uses the existing common selector. This ineffective finite deletion does not remove any integer. It replaces the former uniform-in-anchor argument; it is not an explicit numerical threshold.

## 4. Integer realization and polynomial count

For a nonexceptional integer input choose the positive sign branch of section 1 and fix the root label \(n=\tau\). All odd-depth scalar primes, and all old finite preparation primes, now form a fixed finite set for this input. The ordered multiple preparation of the shared-reference proof chooses \(T_r=W_j\) deep and \(Q=[m]T_r\) still deeper at these places. At the real place use the neighborhood of a nonidentity \(m\)-torsion point near the identity and then real recurrence as in that proof. This makes the three scalar tests as small as required. Fix both points and the aggregate before choosing the ordinary primes.

The remaining completeness proof in the mixed-carrier source applies without the deleted growth constraint. To spell out its dependence on the new scalar, \(\alpha_1>0\) and \(\alpha_1\equiv1\bmod49\) by the seven-integral rechart and \(v_7(\rho')=3\). Thus the shifted positions retain their distinctness and the even negative 7-adic cross-list difference valuations. Include the finite support of \(\rho'\) and the three fixed scalar tests in the prime supplier's avoidance and preparation (with seven handled by the original separate residue rule). At the selected ordinary primes the scalar tests are units; the clipping expression gives valuation 3 for the nonconstant scalar terms there. The six ordinary terms have the original successful-slot witnesses by the reference CRT. At the fixed scalar and marker places prepare the polar ordinary slopes so \(R_i\to1\), and take the ordinary tests small as in the original construction. All scalar tests are already fixed and small at their prescribed places. Thus the physical \(e_i=4\rho'R_i/\operatorname{Tr}(W_i^{-1})^2\) have square reduced denominators, are between zero and one, have dyadic class seven and adequate depth, depth 3 at seven and the two required marker residues after dividing by seven. The two ten-prime classes are disjoint from \(J\) and from one another, and have the same required mutual residue symbols. The marker choices still have eleven entries for ten opposite-list primes. Sections 2--4 of the simultaneous mixed-class pole theorem therefore supply the actual three ordinary pole coordinates and three finite quadratic roots, with the original selected-character guards. In particular no new rational-point realization theorem for these poles is invoked.

The exact polynomial recipe is the guarded source of the shared-reference proof with the literal rational scalar substitution above, for each sign and each of the original finite marker-menu pairs. Use the same finite point and pole algebra, rescale roots after clearing denominators and use the same common rational-character selector. Include any fixed finite exclusion guard in that selector. Take the product of the finitely many branch polynomials, with common variables, and retain the original explicit exceptional-integer factors. This has a finite integer-coefficient prescription, and introduces no quantified choice of sign, prime, rank, index, residue, or cutoff. The numerical total degree has not been optimized or evaluated. The selector guard is part of the polynomial prescription; clearing denominators alone would not give the asserted equivalence.

| Component | Ordinary coordinates |
|:--|--:|
| Input | 1 |
| Quadratic-carrier \(N,H,U\) | 6 |
| Rational-carrier \(Q,T_r\) | 2 |
| Slope | 1 |
| Two mixed-class poles | 3 |
| Common finite-algebra selector | 1 |
| Total | **14** |

The finite algebra rank bound is unchanged, \(4^3 2^2 2^3=2048\) per branch. No degree restriction is asserted.

## 5. Counting the residual inputs

For either sign the signed squarefree part \(d_x\) of \(\prod_{i=1}^4\ell_{\sigma,i}(x)\) is bounded by the odd mass in (3), up to a fixed factor from \(S\). Its denominator is a fourth power, hence does not affect that squarefree part. Given any \(\eta>0\), choose \(k\) so large that \(|d_x|\ll_\eta H(x)^\eta\) on false inputs, with \(H(x)=\max(|a|,b)\); here \(h(\tau)\le932\log H(x)+O(1)\). This holds for each sign separately.

Set \(w=-\sigma x-1-1/K_0\). The four-factor product is \(K_0^4w(w-1)(w-2)(w-3)\). Thus we are exactly in the fixed-curve situation of the [previous counting proof](../reduced_index_certificates_20261206/false_input_count.md), on
\[
 E: v^2=(u+6)(u+3)(u+2)
\]
using \(u=-6/w\). The guarded branches have no zero factor; the height of \(u\) is at most \(\log H(x)+O(1)\), and distinct \(x\) give distinct abscissae for each sign. The rational twists have rank at most \(2\omega(d_x)+6\) by the same complete two-descent. The positive canonical height gap on the one fixed curve in degree at most two follows from Northcott; packing the corresponding Mordell--Weil lattices gives \(O((1+C\sqrt{\log H})^{2\omega(d_x)+6})\) points per twist. Since \(s!\le |d_x|\) for \(s=\omega(d_x)\), summing over twists of size \(O_\eta(H^\eta)\) gives \(O_\eta(H^{6\eta})\), as in that proof. Take \(\eta=\delta/7\) and sum over the two sign branches. No uniformity of constants in \(\delta\) is claimed. This proves the fourteen-variable assertion.

## 6. Combining the charge with two quaternion witnesses

Include any desired fixed finite set of primes in \(S\), and impose the [definite quaternion trace equation](../reduced_index_certificates_20261206/finite_places.md) on the same rational point \(Q\), with ramification including \(S\) and infinity. It costs two ordinary rational coordinates and one further finite root in the existing common selector. Its proof uses Ably's CM logarithm estimate in addition to the retained arithmetic inputs. It does not need the old scalar or a uniformly growing anchor: (1) is sufficient. Choose its exponent so large, and enlarge the fixed finite deletion of noninteger inputs if necessary, that every accepted noninteger satisfies
\[
 h_S(\tau)=\log\tau+932\sum_{p\in S}v_p(b)\log p
             <\epsilon h(\tau).
\]
The real/finite preparation of the quaternion is simultaneous with section 4: add its fixed ramified places before choosing the index multiplier \(m\) and use the same real recurrence. The trace can then be made arbitrarily close to its fixed nonsplit central value, and the same local-global embedding theorem supplies the two ordinary witnesses before choosing the ordinary primes.

Fix \(0<\theta\le1\). Choose \(k\), the quaternion exponent and the finite deletion so that (3) and this last inequality hold with \(0<\epsilon<\theta/(1+\theta)\). If \(b_{S^c}=\prod_{p\notin S}p^{v_p(b)}\) and
\[
 \log O_S(b)\ \ge\ \theta\log b_{S^c},
\]
then
\[
 h(\tau)=h_S(\tau)+932\log b_{S^c}
 <\epsilon(1+1/\theta)h(\tau),
\]
a contradiction. The polynomial consequently defines the integers on the stated domain of rational inputs, with its witnesses still ranging over all of \(\mathbb Q\). In particular it works for arbitrary exponents at primes of \(S\) and arbitrary odd exponents elsewhere, with either sign and without a size restriction on the numerator. The same polynomial can retain the \(O_\delta(H^\delta)\) false-input bound by increasing \(k\) first. This stronger partial result leaves even-exponent denominator mass at unprescribed primes uncontrolled. It gives no global sixteen-variable defining record.

## Verification

Run the standard-library [check.py](check.py). It checks the fixed scalar preparations, the two marker menus, the nonzero resultant constants and finite polar examples. These checks are not a proof of the analytic inputs; the mathematical transfer and the scope of the remaining gap are as stated above.
