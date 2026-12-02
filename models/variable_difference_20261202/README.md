# Variable-difference quartic chart and saturated sign-torsion code

Continuation of [the 137/152-variable models](../torsion_20261202/README.md), retaining their arithmetic assumptions. The two general quartic model widths decrease to **134/149**, and the same bounds hold for a genuine two-to-one torsion-invariant quotient. This quotient admits both signs of its code without requiring the alternate comparison to be torsion-corrected. It does not yet give a strict advantage over the new injective model.

## 1. Complete variable-difference chart

Let \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a_0=3-\rho\), \(D=a_0^2\), \(E:y^2=x^3-Dx\), and \(R=(1+\rho,2\rho)\). Write the nonzero-abscissa label point as \(A=(a,ak)\), where \(k=y(A)/x(A)\), and introduce a field register \(d\). Impose
\[
 ad=D,\qquad d=a-k^2.
\]
These two quadratic field equations enforce the exact curve equation and \(a,d\ne0\).

For each label use three new fields \(u_0,w_0,v_0\) with
\[
 u_0w_0=a,\qquad v_0(v_0-u_0-w_0-2k)=d.
\]
All three are units, because \(a,d\ne0\). Put \(s=v_0-k-u_0,\ t=w_0-v_0+k\). Then the recovered numerator points are
\[
 U=(w_0v_0,s w_0v_0),\qquad V=(u_0v_0,t u_0v_0),\qquad U-V=A.
\]
Indeed, if \(l=v_0-u_0-w_0-2k\), then \(v_0l=d\) and
\[
 s^2=w_0v_0-u_0l,\quad t^2=u_0v_0-w_0l.
\]
Since \(D=a d=u_0w_0v_0l\), both recovered points lie on \(E\). In the complete paired-secant chart of [v65, proposition 2.1](../../papers/quartic_existence/quartic_abc68_20261117_v65.tex), take
\[
 F=1/(w_0v_0),\quad G=1/(u_0v_0),\quad \eta=u_0,\quad\pi=w_0,\quad d_{\rm pair}=1/v_0.
\]
Then \(\pi=\eta+s+t,\ d_{\rm pair}=\pi F=\eta G\). The other two paired-secant equations follow from \(ad=D,\ v_0l=d\); explicitly \(D(F+G)=(u_0+w_0)l=(s-t)u_0-t^2\), and \(d_{\rm pair}(s-t)-DFG=1\). Its difference ordinate is \(-(\eta+t)a-D/v_0=ka\). This verifies the chart also at tangencies and coincident reciprocal abscissas. Conversely, for any allowed finite pair with nonzero abscissas and difference \(A\) of nonzero abscissa, the old complete chart has \(\eta\pi=a\ne0\), hence \(d_{\rm pair}\ne0\). Set \(u_0=\eta,w_0=\pi,v_0=1/d_{\rm pair}\); the difference and unit formulas give the required second row and affine slopes directly: \(s=\pi-\eta-t\), \(k=-\eta-t-Dd_{\rm pair}/a\), so \(D d_{\rm pair}/a=d/v_0\), and the unit row gives \(s-t=v_0+d/v_0\). Consequently \(s=v_0-k-u_0,\ t=w_0-v_0+k\), as claimed. This is a birational change of the complete pair chart on the nonzero-difference-abscissa locus; no finite-point or tangent branch is lost.

For clarity, the last inverse identities can also be checked without any rearrangement of the old ordinate formula. The old unit row implies \(s-t=v_0+d/v_0\). Combining \(s+t=w_0-u_0\) and \(k=-u_0-t-d/v_0\) gives \(v_0-u_0-w_0-2k=d/v_0\), then the two affine slope identities.

## 2. Shared reciprocal fraction

Use exactly the two/three projective contacts, common \(c=\sum q_j,\ u c=1\), primitive reference, error fractions, scaled target and scaled native poles of [the 137/152 construction](../torsion_20261202/README.md). For the two reciprocal-abscissa tests of a private pair, store just one field \(C_0\) with \(C_0v_0=c\), and put
\[
 J_1(C_0+w_0)=C_0,\qquad J_2(\overline{C_0}+\overline{u_0})=\overline{C_0}.
\]
These give precisely \(J_1=c/(c+x(U))=f(U)/(u+f(U))\) and its opposite-place counterpart. Denominators cannot vanish at consumed odd depths by the original parity calculation. At any rational solution the unit conditions and the fraction equations enforce the intended values. The physical quantities are unchanged, so the common successful-slot, local comparison, foreign-prime and actual-pole completeness proofs are the parent proofs verbatim. In particular use \(L s=S_H,\ E=L\bar t-\bar T_H,\ B=E^2,\ J_E(u+B)=B\). The target tests the same integer multiplication residual. All rows remain quadratic.

## 3. Injective signed slope code

Use code \((a_0^{\rm comp},a_1^{\rm comp},k_1)\), the two rational components of the abscissa and the second component of the slope. Impose the two norm squares \(\operatorname{Nm}(a)=-b^2,\ \operatorname{Nm}(a-a_0)=-(b')^2\). The norm-Kummer computation in the [mixed-pole proof](../direct_index_20261202/mixed_poles.md) gives exactly the odd torsion-free coset \(R+2E(K)\). The dyadic calculation in the compressed proof gives \(v_\rho(a)=0,\ v_\rho(k)=3\) for all these points, so \(k_1\ne0\). For given \(a\), the two slopes are negatives and their second components differ. Thus the code is injective, including the code of zero.

The domain uses the fields \(a,k,d\) and the two norm roots: eight coordinates. The multiplication private block uses these eight, six for \(u_0,w_0,v_0\), two for \(C_0\), four for the reciprocal fractions, eight for \(L,E,B,J_E\). Total 28 per label instead of 29. The global parent coordinates are unchanged. This gives \(137-3=134\) or \(152-3=149\). For addition, store the ordinate \(Y=ak\) and abscissa square in each domain block, then apply the parent group-law circuit with its identity and tangent branches. This uses 47 coordinates. Equality is implicit.

## 4. A genuinely two-to-one torsion-invariant code

Let \(T_0=(0,0)\). For a point in the two odd cosets \(R+2E(K)\) and \(R+T_0+2E(K)\), the map \(A\mapsto A+T_0\) sends \((a,d,k)\) to \((-d,-a,-k)\). Negation sends \((a,d,k)\) to \((a,d,-k)\). The isogeny with kernel \(\{O,T_0\}\) sends \(A\) to \(E':y^2=x^3+4Dx\) by
\[
 X'=a-d=k^2,\qquad Y'=k(a+d).
\]
Use the code
\[
 \left(X'_0,X'_1,\zeta\right),\qquad
 \zeta^2=\left((a+d)_0+2k_1\right)^2.
\]
Retain only the norm condition \(\operatorname{Nm}(a)=-b^2\); the curve unit \(ad=D\) excludes a zero norm, so this selects exactly the two odd cosets without a second norm root or a separate guard.

Let \(p=(a+d)_0,\ q=k_1\) (here these are rational components, not primes). On either coset \(v_\rho(a)=0,\ v_\rho(k)=3\). Since \(a+d=2a-k^2\), it has valuation 2, hence \(v_2(p)=1\) and \(v_2(q)=1\). Thus \(p,q\ne0\) and both \(p+2q,p-2q\) are nonzero. Their squares differ by \(8pq\ne0\). For fixed isogeny abscissa \(X'\), the two possible isogeny points have opposite ordinate. Their preimages are exactly \(A,A+T_0\) and \(-A,-A+T_0\). The two code sign sets for these opposite points are \(\{\pm(p+2q)\}\) and \(\{\pm(p-2q)\}\), disjoint by the preceding calculation. Translation by \(T_0\) changes \(p,q\) simultaneously to their negatives, so the code pair is **invariant as a set** under this translate. Hence each integer \(n\), whose free index is \(2n+1\), has exactly two code representatives, with no collision between different integers.

In the compiler use \(d=a-X'\) as an affine substitution. The old second norm root is replaced by the free sign coordinate \(\zeta\), so the domain and private multiplication block have exactly the same total coordinates as the injective chart. Most importantly, for **either** sign of the free \(\zeta\) we may choose the canonical torsion-free point \(A=[2n+1]R\) as lift. Thus the original uncorrected opposite-place formal comparison has complete witnesses for every representative. At an arbitrary rational solution, if the lift happens to have \(T_0\) added, the local index argument still recovers its free index, since all logarithm identities remove torsion. There is no need to force a particular lift in soundness. The local and height arguments use all finite-point lifts and therefore remain valid.

Ambient equality consists of equality of \(X'\) and of \(\zeta^2\), with one domain test; the other tuple is automatically valid. Its width is 11. Addition uses the isogeny group law \(A'_1+A'_2=A'_3+\varphi(R)\) with the same 47-coordinate complete chord/tangent chart, where \(\varphi(R)=(24-16\rho,-160+116\rho)\). The domain lift and group law establish both directions, for every sign representative. All displayed relations have quadratic rows. This resolves the previous cost of the alternate torsion-corrected comparison, but not a strict quotient advantage over the best injective construction.

## 5. Ledger and verification

The full new quartic profiles are \((3;8,\text{implicit},47,134;4)\), \((3;8,\text{implicit},47,149;4)\) for the model and \((3;8,11,47,134;4)\), \((3;8,11,47,149;4)\) for the quotient. The exact [compiler](compile.mjs) and [receipt](verification.json) verify multiplication row counts 115/128, domain six rows and addition 61 rows, along with complete support and coefficient profiles. The old 35-coordinate addition alternatives remain different-code tradeoffs; they cannot be silently combined with the new code. The new gate-sensitive translation bounds are \(3(k+L)+38L_++125L_\times+5k_0\) and \(3(k+L)+38L_++140L_\times+5k_0\), hence \(8k+128L\) and \(8k+143L\).

The [exact field-arithmetic regression](verify_arithmetic.mjs) was also executed on four signed odd-label quotient fixtures, sixteen pairs including both torsion lifts, and two tangent pairs. These finite checks supplement the algebraic proof, rather than establish the inherited arithmetic inputs. The arithmetic proofs use the previous height and pole hypotheses without adding ordinary abc. The specified route retains its effective height inputs. No result here deletes a physical numerator point; the companion selective-square construction treats that problem at unrestricted degree.
