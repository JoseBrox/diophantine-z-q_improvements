# A 107-coordinate mixed growth circuit: absolute source-index anchor and three shared trace tests

**Conditional research circuit; not an unconditional defining quartic.**
Starting from Carbon's mixed-carrier architecture (86 coordinates, Antigravity
[6ad90e72](https://github.com/JoseBrox/diophantine-z-q_improvements/commit/6ad90e72ac7103cfc2079ddb9ec186fee9c8f418))
and its [84-coordinate repair](../mixed_base84_20261207/README.md), use a third
rational-carrier point and the amplified scalar tag to make the *shallower*
growth point's absolute index large. This avoids the earlier incompatibility
of deepening the target at denominator primes of the already deeper point.
The three quaternion tests are actual rational quadratic equations, not
integer-index conditions. The remaining mass lower bound is explicitly
identified below and is **not proved**.

## 1. Scalar anchor with three rational carrier points

Retain the repaired ordinary gate, the norm-seven point chart, input scalar
\(F>0,J=1/F\), masks, native pole and two slope lists from the 84 base. Use
\(W_i=[i]P_r,\ i=c,j,h,\ P_r=(9/4,-21/8)\) on \(y^2=x^3-2x\).
Write \(x_i=g_i^2,\ \eta_i^2=x_i^2-2\). The three charts force \(g_i\ne0\)
and describe nonidentity points in the doubled cyclic subgroup.
Replace the aggregate by
\[
 A=\tfrac14\operatorname{Tr}x(Q_n)+x_c+x_j+x_h,\qquad
 B=\max(1,|n|,|c|,|j|,|h|).
\]
The same mixed trace-height argument applies with three positive
rational-carrier weights instead of two. The quadratic-field blocks are
unchanged; torsion labels give only fixed constants. All points entering
the aggregate are fixed before the ordinary primes are selected.

Set \(D=F+J,\ C=193^N\) with positive even fixed \(N\).
Four extra quadratic registers compute \(D^2,D^4,D^8,L=c_s D^8\).
Replace the old row for cs2 by \(a_2=L^2\), retain \(a_4=a_2^2\).
Use the old ratio register \(Z_c\), the old reciprocal helper now denoted
\(T_h\), and a new ratio register \(Z_j\):
\[
 x_h T_h=c_s,\quad C^2 x_c Z_c=a_4 x_j,\quad
 C^2 x_j Z_j=a_4 x_h,\quad c_s I_s=1.
\]
Store the squares \(Z_c^2,Z_j^2\). The new scalar is
\[
 S=1+T_h^2+c_s Z_c^2+I_s Z_j^2.
\]
This needs six more registers (the three coordinates for \(W_h\),
\(Z_j,Z_j^2,I_s\)), so the base is now **94** coordinates.

At a consumed prime \(p\) of odd raw weight valuation, both effective
weights have odd valuation. At either sign of \(v_p(c_s)\), the three
nonconstant terms in \(S\) occupy respectively classes \(2,v_p(c_s),
-v_p(c_s)\) modulo four. This follows from even valuations of the
abscissas, the fourth power \(a_4\), and the square coefficient \(C^2\).
Thus the scalar is nonzero, of nonpositive valuation, with residue 1
if it is a unit. The ordinary comparison is unchanged.

At scalar primes, write \(\mu=v_p(F)\ne0\) odd and
\(v_p(c_{\rm raw})=-\delta,\ v_p(c_s)=-e\) with \(e\ge\delta>0\) odd.
The 129-type cover and mask argument gives these assertions also at
193, including polar input there. The native pole gives a slot with
product valuation greater than \(-\delta/2\), and each scalar term
has that strict lower bound. Now \(v_p(D)=-|\mu|\), so
\[
 v(1/x_h)>e-\delta/4,\quad
 v(x_j/x_c)>2v(C)+32|\mu|+(9e-\delta/2)/2,\quad
 v(x_h/x_j)>2v(C)+32|\mu|+(7e-\delta/2)/2.
\]
All three points are formal. The isometric good odd-prime formal
logarithm cancels the entry depth, giving
\[
 v_p(j)-v_p(h)\ge v_p(C)+16|\mu|+2,\qquad
 v_p(c)-v_p(j)\ge v_p(C)+16|\mu|+3.
\]
In particular, for \(M\) the exterior scalar radical, and
\(r=|c|/\gcd(|c|,|j|)\),
\[
 193^{N+18} M^{18}\mid |j|,\qquad
 193^{N+19} M^{19}\mid r.
\]
Both the source index and reduced index are now anchored. No
assumption about the first formal entry depths at moving primes
is needed.

## 2. Three trace equations, sharing one rational parameter

Let \(K=g_j^2/g_c\), with one quadratic row \(g_cK=g_j^2\).
For \(a\in\{-1,-2,5\}\) put \(t_a=0,2/3,-3\), respectively.
Each \(t_a^2-4\) is a nonzero rational square multiple of \(a\).
Use the four private registers \(u_a,v_a,w_a,Q_a\) and two quadrics
\[
 Q_a=v_a^2-a w_a^2,\qquad
 (t_a+K)^2-4=a u_a^2+g_j Q_a .
\]
This is exactly the reduced-trace norm-one condition in the
quaternion algebra \((a,g_j)\). The total growth cost is \(1+3\cdot4=13\),
and the complete quadratic system has **107** coordinates, including
the original input.

At an odd good prime \(p\) outside the fixed coefficient exceptions,
suppose \(v_p(g_j)=-b_p<0\), \(b_p\) odd, and at least one of the
three Legendre symbols \((a|p)\) is \(-1\). That quaternion is division
by the odd-prime Hilbert symbol formula. The trace of its norm-one
element is integral. Its central trace \(t_a\) is integral at \(p\)
(or the algebra would not ramify there). Hence \(v_p(K)\ge0\), so
the depth of \(W_c\) is at least \(2b_p\). Both points are formal and
the entry-depth cancellation gives
\(v_p(c)-v_p(j)\ge b_p\).
For the denominator \(B_j=\operatorname{den}(g_j)\) define
\[
 \mathcal L(j)=\sum_{\substack{p\notin S,\;v_p(B_j)>0\ {\rm odd}\\
                      \exists a\in\{-1,-2,5\}: (a|p)=-1}}
                         v_p(B_j)\log p ,
\]
where \(S\) contains the fixed exceptions. We have the unconditional
arithmetic implication for the displayed growth tests
\[
                         \log r\ \ge\ \mathcal L(j).
\]
This charges the **whole depth**, not merely the radical, at those primes.
The three fixed quadratic characters are independent; the union detects
odd depths outside the completely split congruence classes. It does
not detect every odd-depth prime, and it does not detect arbitrary even
depths. The field \( \mathbf Q(\sqrt{-1},\sqrt{-2},\sqrt5)\) has degree eight;
the excluded residue classes must not be identified with an upper bound
on their actual elliptic denominator mass.

## 3. Ordered integer completeness

For integer input use the 84 source preparation, with \(n=\gamma\).
Choose \(W_h\) in the required deep formal neighborhoods at the scalar
places. Choose \(W_j\) sufficiently deeper by a divisible multiple of
that index. Fix \(W_j\) and take the positive sign of \(g_j\).
The three algebras \((a,g_j)\) are now fixed; each has finite ramification
and is split over the reals. Choose \(W_c\) as a sufficiently divisible
multiple of \(W_j\), deep enough at *all* these finite ramification
places, including any numerator primes, as well as at the scalar places.
At a ramified finite place \(K=g_j^2/g_c\) tends to zero and the
discriminant \((t_a+K)^2-4\) retains the nonzero nonsquare class of \(a\).
This permits embedding the corresponding quadratic field in the
quaternion algebra by the local-global embedding theorem. If the
algebra is split everywhere a determinant-one companion matrix realizes
any trace. Thus all three trace equations have rational witnesses
for the same \(K\), independently. No claim of weak approximation
on a product of ramified elliptic covers is used.

The additional scalar ratios can be made arbitrarily deep in the
prepared scalar places. Choose \(W_c\) sufficiently deep that its
abscissa dominates the fixed contributions to the aggregate there
and at 7. The 129 mask and prime-pattern preparation then work
in their existing order, with this enlarged positive aggregate.
The scalar unit and ordinary comparison boxes are as in the
repaired 84 base; at ordinary primes the new scalar is suppressed
by making \(c_s\) small. At the real and fixed places both gates
tend to one in the same small-weight boxes. The two odd scalar
terms now include \(c_s^{-1} Z_j^2\), but \(Z_j\) is a multiple of
\(c_s^4\) with the other fixed entries bounded, so this term tends
to zero as \(c_s\to0\) as required. The finite rational masks never
vanish by the existing guards. This establishes integer completeness
relative to the inherited comparison and prime-supply inputs.

## 4. Exact remaining arithmetic premise

For a false input comparison the old mixed trace height, ordinary
radical bounds and \(M_i^2\mid I\) imply
\[
                   \log B\ll 1+M\log(2M).
\]
The additive scalar height is absorbed using the forced
\(193^{N+19} M^{19}\mid r\); the constants are independent of \(N\).
If, for some \(\eta>1/18\) and \(\kappa>0\), one had
\[
                   \mathcal L(j)\ge\kappa |j|^\eta
                         \quad\text{for all sufficiently large } |j|,
 \tag{G}
\]
then the growth tests and scalar anchor would imply
\(\log B\ge\kappa 193^{(N+18)\eta} M^{18\eta}\).
Since \(18\eta>1\), this contradicts the preceding upper bound
uniformly in \(M\ge1\) for sufficiently large fixed even \(N\).
Thus (G) would close this 107-variable quartic family. It would
suffice to prove (G) only for the actual scalar-admissible indices,
or to replace the three tests by a comparably cheap certificate
charging sufficient all-depth mass.

**(G) is not proved here and is an additional arithmetic premise.**
Silverman's primitive-divisor theorem, finiteness of perfect powers
in a fixed elliptic divisibility sequence, and the density estimates
of the elliptic sieve do not establish this uniform quantitative
odd-depth mass bound. See also the existing
[ramified norm comparison](../../papers/elliptic_divisibility/reduced_index_certificates_20261206/ramified_norm.md).
This is not a new unconditional record or a solution of WM. Its
advantage is the explicit quadratic budget and compatible source-target
ordering, not an asserted global mass theorem.

## 5. Reproduction

Run node computation/mixed_growth107_20261207/build.mjs.
The system is compiled from the reviewed 84 table, with all coordinates
counted, and expanded exactly at the coefficient fixture \(N=20\):
107 variables, 87 integral quadratic residuals, degree four,
1012 distinct monomials, maximum coefficient bit length 608, all
coordinates supported and content 1. The fixture exponent is not
certified to be sufficient even under (G). The exact expansion and
row ledger were executed; the full inherited global arithmetic
review and repository CI remain outstanding. Credit Carbon for the
mixed-carrier architecture and the variable-bounds chat for the
scalar-depth amplification methods; the new absolute-source anchor
and three shared trace equations are this continuation.
