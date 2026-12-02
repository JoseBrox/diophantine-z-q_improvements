# Scaled residual and saturated two-torsion quotient (2 December 2026)

This continuation of [the compressed model manuscript](../compression_20261202/README.md) removes two scalar coordinates from its quartic multiplication charts, giving **137/152** under the same general/specified arithmetic premises. The four-to-one norm-root-sign quotient also attains these bounds. We independently solve the pending **point-torsion** quotient completeness problem, with a different two-to-one quotient in **143/158** quartic variables and **19/21** unrestricted variables. The torsion version is a genuine saturated construction, not a smaller record than the norm-root-sign quotient.

## 1. Exact elimination of the two reciprocal powers

Use all definitions, preparations, comparisons and pole gates of the compressed manuscript. In particular \(u c=1\), and at a consumed prime \(v(u)=\mu>0\) is odd. Write
\[
 P_L=(L_1-1)(L_2-1)-2(L_3-1).
\]
The old final failure fraction was \(J_Z=P_L^2/(u^3+P_L^2)\), compiled with separate \(u^2,u^3\), \(Z=P_L\), \(B_Z=Z^2\). Replace those equations by
\[
 uZ=P_L,\qquad B_Z=Z^2,\qquad J_Z(u+B_Z)=B_Z.
\]
Every row is quadratic and the old fraction is recovered exactly, even on a zero residual. The unit \(u\ne0\) is already present; there is no exceptional fibre of this substitution. At an odd consumed depth the denominator cannot vanish by parity. Outside consumed primes a zero denominator would force \(B_Z=0=u\), impossible. At all prepared places the fraction is exactly the old one; hence the old completeness, including foreign primes, is preserved without a new estimate. The two removed powers occur nowhere else in the parent compiler.

The resulting profiles of the three-coordinate injective code are \((3;8,\text{implicit},35,137;4)\) and \((3;8,\text{implicit},35,152;4)\). The sign quotient has equality width 11 and otherwise the same profile. The older two-coordinate ordinate alternatives have multiplication widths 140/155, using the same exact substitution. The translation bounds of the new primary quartic candidates become \(3(k+L)+26L_++128L_\times+5k_0\) and \(3(k+L)+26L_++143L_\times+5k_0\), hence \(8k+131L\) and \(8k+146L\). The addition and domain circuits are unchanged.

## 2. A torsion code with all representatives admitted

Retain \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a=3-\rho\), \(D=a^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\), and \(T_0=(0,0)\), and the retained rank-one description \(E(K)=\mathbb ZR+E[2](K)\).

Let the representatives of \(n\in\mathbb Z\) be
\[
 A=[2n+1]R+\epsilon T_0,\qquad \epsilon\in\{0,1\},
 \qquad \text{code}(A)=(X_0,X_1,Y_1),
\]
where \(X=X_0+\rho X_1\) and \(Y=Y_0+\rho Y_1\). The norm-Kummer table in [mixed poles, section 1](../direct_index_20261202/mixed_poles.md) shows that the single condition \(\mathrm N(X)=-b^2,\ b\ne0\), on a finite curve point, selects precisely these two odd cosets. The nonzero guard is essential, since it excludes \(T_0\) itself. The domain circuit uses \(X^2\) as one field register, the cubic equation using it, the norm equation and \(bb^{-1}=1\). It has eight coordinates, six quadratic rows. In particular dropping a norm root has not saved a coordinate once the required guard is counted.

The code of each such point is injective as a point code. The dyadic calculation in the compressed manuscript gives \(v_\rho(Y)=3\), \(v_\rho(X)=0\) on the unshifted odd coset. The latter follows from the same integral expansion of translation at \(R\), since \(v_\rho(x(R))=0\) and the formal parameter of any nonidentity multiple of \(2R\) has depth at least three. Translation by \(T_0\) has formulas \(X\mapsto-D/X,\ Y\mapsto DY/X^2\); it preserves both valuations. Therefore \(Y_1\ne0\) on both cosets. Given \(X\), the two possible ordinates are negatives, so the second component distinguishes them. The two representatives of each integer are distinct, since \(X^2=-D\) is impossible at a real embedding. The quotient equivalence is equality of free indices, i.e. difference in \(\{O,T_0\}\).

### Domain, equality and addition

The standard two-isogeny of \(E\) with kernel \(\{O,T_0\}\) is
\[
 \varphi(X,Y)=(X-D/X,\ Y(1+D/X^2)),\qquad
 E':y^2=x^3+4Dx.
\]
For the elementary formula see Silverman, *The Arithmetic of Elliptic Curves*, III.4 (isogenies), and the usual degree-two isogeny for a curve with rational two-torsion. Here the identity follows by substitution into the two Weierstrass equations and the degree-two map is a homomorphism taking \(O\) to \(O\). Both outputs are finite, and the ordinate is nonzero on the domain. Store \(X',Y'\) with the two quadratic field equations \(XX'=X^2-D,\ X^2 Y'=(X^2+D)Y\). The existing square register and nonzero norm guard make this exact. Thus ambient equality uses two domain charts and two isogeny charts followed by equality of the two outputs: 24 coordinates and 24 rows.

Addition is \(\varphi(A_1)+\varphi(A_2)=\varphi(A_3)+\varphi(R)\). Use the same complete chord/tangent/identity-sum chart as in the compressed manuscript, now with curve coefficient \(-4D\), fixed point \(\varphi(R)=(24-16\rho,-160+116\rho)\), and one abscissa-square field per image point. This gives 53 coordinates, 67 rows. The kernel condition and the nonzero free-index description give both implications of the desired addition relation. Every choice of torsion representative is allowed, including for the named zero and one.

### Multiplication: torsion-invariant alternate comparison

Use the original pair charts \(U_i,V_i\) with difference \(A_i=U_i-V_i\), the primitive reference \(H,H-R\), slopes \(s_i,t_i,S,T\), reciprocals \(F_i,G_i\), norm gate and comparison poles. Retain the single norm square and its inverse from the domain. As before \(L_i s_i=S\).

At the opposite slot, \(V_i\) is no longer required to be formal at \(O\). The necessary condition is formality of one of \(V_i,V_i+T_0\). Put (bars are conjugation)
\[
 B_i=\overline{t_i^2+2DG_i}=\overline{x(V_i)+D/x(V_i)}.
\]
Replace the alternate failure fraction \(J_G\) by \(J_B(c+B_i)=c\), and the cleared alternate error by
\[
 E_i=L_iB_i-\bar T\bar t_i.
\]
Use the old squared-error failure \(J_E(u+E_i^2)=E_i^2\), with the square register. Only the two components of \(B_i\) are additional per label; all equations are quadratic.

At a consumed prime, the old gate implies \(v(c)=-\mu,\ v(u)=\mu\) with \(\mu>0\) odd. If \(v(B_i)<0\) it is even: on \(E\) the valuation of a nonzero abscissa is even at the retained good unramified primes, and exactly one of \(x,D/x\) dominates when its valuation is nonzero. If \(v(B_i)\ge0\), \(c\) dominates. Therefore \(J_B\) is integral and has residue zero exactly when \(v(B_i)<-\mu\); otherwise its residue is one. All other failures have the original Boolean properties. The successful-slot proof for their sum, including the opposite reference's formal condition, is unchanged.

At a successful slot, consider the opposite-place point \(V_i^*\) obtained from \(V_i\) by adding \(T_0\) if its abscissa has positive valuation. It is formal at \(O\), with depth \(d_i\ge1\). (The case of zero ordinate cannot occur because its abscissa would be a unit.) Translation by \(T_0\) negates \(x+D/x\) and the slope \(y/x\) simultaneously, so their ratio is unchanged. For the formalized point its slope \(t_i^*\) satisfies
\[
 \frac{x(V_i^*)+D/x(V_i^*)}{t_i^*}
 =t_i^*\bigl(1+O(p^{4d_i})\bigr).
\]
Indeed \( (t_i^*)^2=x(V_i^*)-D/x(V_i^*)\), and the relative correction is \(2D f(V_i^*)/(t_i^*)^2\). The passing error test has \(v(E_i)>\mu/2\), and \(v(B_i)=-2d_i\). It gives \(L_i-\bar T\,\bar t_i/B_i\) of valuation at least three. The relative logarithm estimate of the parent (after multiplying by the integral reference indices, before assuming the ratios integral) yields
\[
 hL_i\equiv j_i,\qquad (h-1)L_i\equiv j_i-m_i\pmod{p^2},
\]
where \(h,j_i,m_i\) are free indices on the rank-one carrier. Formalizing by \(T_0\) does not change any free index. The primary condition is the original one. Subtraction gives \(L_i\equiv m_i\pmod{p^2}\), and the unchanged scaled residual fraction gives the old divisibility for \(P_m\). The aggregate height theorem in the parent is the full finite-point torsion-sum bound, so it applies to these translated representatives without change. Both height contradictions therefore apply, with the same sufficient type of fixed coefficient.

For completeness, fix **any** of the eight choices of torsion translates of a true triple. Choose the inherited canonical \(H=[h]R,\ U_i=[hm_i]R\), and \(V_i=[(h-1)m_i]R-\epsilon_iT_0\). The reference prime supplier and depth synchronization are exactly the parent's. At a selected prime the formalized alternate point is precisely \([(h-1)m_i]R\). The selected-prime avoidance of \(m_i\) gives common depth \(d\ge1\) for the corresponding reference and numerator. The primary quotient and the corrected alternate quotient both agree with \(m_i\) modulo \(p^{4d}\) by the same formal expansion; multiplying their difference by \(B_i\), of depth \(-2d\), gives \(v(E_i)\ge2d\). Hence every required Boolean vanishing holds, and the target has the same precision as in the parent. There is no need to change the global torsion of \(U_i\).

At prepared places and real infinity keep all point functions in bounded neighborhoods of the chosen nonexceptional preliminary reference, including its nonzero reciprocal functions. The new \(B_i\) is bounded away from zero there: for any finite nonzero \(x\in K\) the equality \(x^2=-D\) is impossible. The new \(J_B=c/(c+B_i)\) tends to zero as \(c\to0\), and the remaining squared-error fractions and scaled target tend to zero in the same limits as the parent. The contact parity and actual pole preparations at all other primes are unchanged, since the nonselected valuation condition on each physical pole is still exactly the parity of its contact weight. The new equations are soluble at selected places by the parity calculation and at prepared places by the nonzero limits; rational denominators cannot be zero. Thus the original prepared BB realization applies to the actual pole inputs. This proves saturated completeness, not merely completeness for an unshifted representative.

The multiplication widths are 143/158, with 124/137 quadratic rows, giving profiles \((3;8,24,53,143;4)\) and \((3;8,24,53,158;4)\). These are larger than the new four-to-one quotient record 137/152, and are preserved as a different type of quotient.

## 3. Unrestricted point-torsion quotient without extra ordinary coordinates

A two-coordinate torsion quotient can instead encode
\[
 A=[4n+1]R+\epsilon T_0
\]
by the two components of its abscissa. Each representative has a nonzero abscissa and two possible curve ordinates. Reconstruct the ordinate by a monic field-square equation; branch on whether to subtract \(T_0\), and require the resulting point \(A^0\) to lie in \(R+4E(K)\). The finite halving chart of [the interpretation manuscript](../../interpretations/README.md) tests exactly that coset (with its identity-difference branch). In each of the two possible torsion cosets, precisely one sign of the ordinate has free index \(1\bmod4\); the retained group decomposition implies that \(A^0\) is unique whenever there is a valid lift. This recovers exactly \([4n+1]R\), including \(n=0\). There are exactly two distinct abscissa representatives of each \(n\); equivalence is tested by the field equation \((X-X')(XX'+D)=0\) and a domain test for \(X\), which also implies membership for \(X'\).

For the operations use the existing unrestricted mixed-pole detector on the canonical points \(A_i^0\) with \(m_i=4n_i+1\), exactly as for the square-root code in that manuscript. The finite branch and halving stages, including guards at the chosen character, use the same one final finite-algebra encoder. The free-code width remains two, with no added ordinary coordinates. Constants are the abscissas of \(R,5R\), one representative each. All operations hold for either abscissa representative by the exact canonical recovery. Addition can use the canonical elliptic group law \(A_1^0+A_2^0=A_3^0+R\) as in the compressed manuscript; its field equality and finite branch tests are absorbed in the same selector.

This yields profiles \((2;3,5,7,19;\mathrm{UD})\) and \((2;3,5,7,21;\mathrm{UD})\), retaining the mixed-pole hypotheses and exact unexpanded finite-algebra prescriptions. UD denotes unrestricted degree with numerical degree bound not evaluated. The arbitrary finite-stage encoder also gives exactly the existing solution-preserving translation bounds, since only the finite code recovery changes. In particular the specified \(4k+9\) direct translation applies with \(s=4\) and canonical recovery as above. No new pole-realization assumption is made.

## 4. Verification and limitations

Run `node models/torsion_20261202/compile.mjs` (or add `--write`). The executed exact sparse integer compiler and [receipt](verification.json) check the row degrees, complete support, counts and expanded coefficient profiles. The parameter value in the receipt is only a fixture. The algebra and local arguments above establish the reduction and torsion-saturation changes conditional on the parent's retained arithmetic inputs. The previous failure of naive torsion shifting is resolved by correcting the alternate slope, not by assuming the reduction of a nonzero two-torsion point can be the identity at an odd good prime.

The three general multiplication numerators are still present. A separate shared-numerator construction in the ordinary-abc identity-model route is investigated in the companion manuscript. This result is not a reduction of the literal integer-definition widths by itself.
