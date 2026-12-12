# A two-isogeny transfers the prime-coefficient source

Use [the 41-variable equations](README.md) with \(X\ne0\). Throughout this note \(A\) denotes the difference point \(A_*=U-V=[m]R+T\) on the original curve, with \(2T=O\). The [secant](secant.md) gives \(A\ne O,T_0\) where \(T_0=(0,0)\). Here \(q'\) denotes the auxiliary inert prime.

The parent theorem is the [42-variable prime-coefficient result](../smooth_quartic42_20261212/three.md). Apply its chart and order of choices, using the fixed carrier below for **all** its source calculations. In particular use the blowup of the [contact surface](../smooth_quartic42_20261212/chart.md) with error \(10^{-5}\), fix the exceptional set before the second base point, and retain the same list of exceptional maps. None of the point calculations below change the contact surface, the moving parameter \(F\) on it or the good-reduction conditions on those maps. Exclude the bad primes of the isogeny when choosing the two inert primes.

## Arithmetic transfer

The degree-two isogeny over \(K\) with kernel \(\{O,T_0\}\) is
\[
 \phi(x,y)=\left(x-\frac D x,\ y(1+D/x^2)\right),
 \qquad E'\colon y'^2=x'^3+4D x'.
\]
Indeed \(y'^2=(x-D/x)(x+D/x)^2\). This rational map extends uniquely to the smooth projective curves, maps \(O\) to \(O\), and is thus a homomorphism. The pole divisor of \(x'\) upstairs is \(2O+2T_0\), proving the degree and kernel. The map is finite étale in characteristic zero and has good reduction, with the stated kernel, outside the fixed support containing 2 and the bad primes. It preserves the leading term of the formal parameter at the identity, since \(x'/x\to1,y'/y\to1\).

Put \(A'=\phi(A)\), \(R'=\phi(R)\), and \(S'=\operatorname{Res}_{K/\mathbf Q} E'\). We have \(A'=[m]R'+\phi(T)\ne O\), and \(R'\) is nontorsion. The restriction of scalars of \(\phi\) is an isogeny over \(\mathbf Q\), so \(S'\) is \(\mathbf Q\)-simple by the parent's simplicity proof. All cyclic cosets used here have the same Zariski-density and proper-subset finiteness conclusions by Mordell–Lang. No claim that \(R'\) is a free generator of \(E'(K)\) is needed. The comparison labels, CRT choices and reductions of \(H,H-R\) continue to use \(E,R\), not \(E',R'\).

The new source is exactly the parent's with
\[
 t_0=6+\kappa^{-1}\operatorname{Tr}(\lambda x'(A')),
 \qquad X'=\sqrt\Lambda X,
 \qquad q^2q'F=B_0+8\kappa\big((X')^4+t_0(X')^2\big).
\]
Both real \(x'(A')\) are nonnegative, so the real lower bound holds with room. Choose \(q,q'\), the split auxiliary prime and \(\lambda\) as there, using the reduction order of \(R'\) and the formal logarithm on \(E'\) for the leading-direction specifications. At a formal \(A'\) in either inert completion, doubling kills \(\phi(T)\), and multiplying by the reduction order puts \(R'\) in the formal group. Hence the leading abscissa is a fixed nonzero residue direction times a rational square unit after removing the even power of the prime. The formal trace constraints of the parent are thus compatible with positive small real weights and the split-prime prescriptions by weak approximation. This yields exactly the prescribed even and odd negative depths of \(F\) at the two inert primes. If the parent's auxiliary CM conditions are retained, \(E'\) is the twist of \(y^2=x^3-x\) by \(2i d_0\) over \(K(i)\), and the ratio of the two twist parameters over the same base remains \(d_0/d_0'\).

The surface estimates in the 12 December audit use only the two independent double poles of the two abscissae, an even leading Laurent expansion, simple roots in the first exceptional direction, the height of the cyclic orbit and the simplicity just checked. These are unchanged. In formal parameters near the simultaneous poles the numerator still starts with \(\lambda_1 v^2+\lambda_2 u^2\) and the denominator with \(u^2v^2\). The ordinary double blowup charts and discrepancy inequalities therefore give the same bounds, including
\[
  1+m^2\ll1+H+V,\qquad
  \sum_{p\text{ simultaneous}}\log p+
  \sum_{f_p>2}(f_p-2)\log p\le\eta(H+V)+O_\eta(1)
\]
for every \(\eta>0\), with \(H=h(F),V=h(X')\) and \(f_p\) the pole depth of \(t_0\). Inert polar reductions are included among simultaneous poles. The orbit height scales by the fixed degree two of the isogeny.

For `log3.md` the critical values of each finite-chart abscissa are again finite. The same choice of \(B_0\) avoids all critical coincidences, also on the fixed rational fibres. The divisor calculation uses the double pole, the triple pole of its invariant derivative, and the invariant differential at the identity. All three are unchanged on \(E'\). Thus \(K_Y\) is big with \(K_Y-\tfrac43 D_{X'}\) effective as a rational divisor class, and the same sign involution applies. The dominant-surface count uses the same simplicity, orbit height and ramification exclusion, giving the same \(O(\sqrt{1+\log M})\) exceptions in dyadic intervals. In `comparison3.md` the five clean-tie blowups and the clipped local estimates use only the polar depths and the nonzero double-pole leading coefficient, and are unchanged.

Here is the extra omission required by the altered receiver. Outside the fixed exclusions, reduction of \(A\) to \(O\) or \(T_0\) is exactly a polar reduction of \(A'\). At a prime with unit \(X\), if a single slot of \(A'\) is formal of depth \(j\ge1\), then \(v_p(t_0)=-2j\), and the trace contribution to the right side of the source equation has depth \(2j-\mathbf1_{p=\Lambda}\ge1\). Every other term is integral. This is impossible at a retained contact, where \(F\) is integral. All remaining omitted primes are simultaneous and their radical cost was bounded above. In particular no \(\log\Lambda\) loss was incurred.

## Applying the comparison with the same constants

For each of \(q,q'\), require \(\lambda\) to have valuation two and its normalized leading pairing just described to be nonsquare, with real embeddings in \((0,1)\). Take \(B_0/8\) a square unit at both places, \(B_0\) sufficiently large as in the parent and satisfying the [critical-value exclusions](../smooth_quartic42_20261212/log3.md). Choose the prime \(\Lambda\equiv1\bmod qq'\) last. The [inert calculation](../smooth_quartic42_20261212/README.md) applies because \(\Lambda\) is locally a square unit at both places. The [new gate](README.md) excludes the first two degree-one cases. The tangent graphs keep their stronger lower bound, and \(q'\) rules out the even-pole maps. On the other higher-degree maps use the [canonical estimate](../smooth_quartic42_20261212/log3.md) and its [sign quotient](../smooth_quartic42_20261212/sign.md) with \(S'\) and \(t_0\) as above. The sign still acts on \(X'\) alone. Hence the rational-point case over \(\mathbf Q\) suffices throughout, including on the exceptional surfaces. Dimension three is the maximum required.

In the notation of [the uniform comparison](../smooth_quartic42_20261212/comparison3.md), enlarge the discard \(D_0\) by the sum of \(\log p\) over simultaneous elliptic poles. This overcounts harmless overlaps. Choose the errors in (1) and (2) there to be at most \(\delta/2\), with \(\delta=10^{-4}\), and take \(\eta\le\delta/2\) above. Then (1) and (2) hold with the enlarged \(D_0\) and error \(\delta\). Equation (3) is unchanged. For (4), at every remaining simple contact with unit input the [balanced criterion](balanced.md) gives \(p^2\mid a_X-m b_X\), writing \(X=a_X/b_X\) reduced. This includes the prime \(\Lambda\) itself whenever it survives. Its possible simultaneous-pole loss has already been paid. If \(X\ne m\), the logarithmic comparison cost is at most \(\tfrac12\log|a_X-m b_X|\), including for \(m=0\). Thus (4) holds in precisely its original form with the enlarged discard.

The four resulting inequalities give \(H\le5V\) and the original \(1.7y,3.1y\) range and \(2.49V-0.5y\) lower bound for the clipped count in the only remaining case, with \(y=\tfrac12\log\Lambda\). The [difference-of-squares lemma](../smooth_quartic42_20261212/count.md) applies unchanged to these rational \(t_0\), since their heights and number for a given range of labels obey the same bounds. Hence in \([M,2M]\) only \(O(M^{0.97})\) primes are lost to these failures, in addition to the sparse exceptional components. The prime number theorem in the fixed progression leaves suitable \(\Lambda\). For any such choice the projection on nonzero inputs is contained in the integers.

For the specified version use the [parent search §§3–4](../smooth_quartic42_20261212/three.md) and [explicit procedure](../../../docs/audits/compact_quartics_20261212/effective.md) on \(S'\), with \(\widehat h(R')=2\widehat h(R)\). Enumerate the images of the original labels and torsion translates, omitting images equal to the identity. The auxiliary simultaneous-pole bound uses the first exceptional height in the same finite list of surface computations, with the smaller errors above. Enlarge the single integer error bound in §4 accordingly. This gives a terminating prescription relative to the explicit assumptions. No value of the cutoff was computed.

All parameters are fixed before the input. On a nonzero integer \(n\), the new \(F\) depends only on \(n,[n]R\) before the packet. Include the support of the isogeny and its values at the fixed point in the usual preparation. At zero use the [separate assignment](balanced.md) with \(a=1,z=0\), giving the real lower bound by total positivity of \(\lambda\). Neither the isogeny nor the change \(X'=\sqrt\Lambda X\) uses a witness.
