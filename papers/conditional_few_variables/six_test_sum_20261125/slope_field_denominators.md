# Reciprocal-slope point charts and field denominators: eleven variables, degree at most 257153

This continuation of [the unequal-contact construction](asymmetric_degree.md) replaces the three point algebras and the denominator-clearing circuit. It retains ordinary rational abc, the rank-one carrier, finite-point aggregate trace bound, compatible Gaussian prime supply and recurrence, and the prepared Bhargava--Burungale pole theorem already used in the project. It needs no new arithmetic premise. The sufficient fixed positive odd coefficient \(B\) remains ineffective. The construction uses **11 total rational variables**, with an exact unexpanded integer polynomial of degree at most **257153**, improving 304001.

## 1. Three reciprocal-slope charts and a polynomial height anchor

Write \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a_0=3-\rho\), \(D=a_0^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\). Retain \(E(K)=\mathbb Z R+E[2](K)\). Use three ordinary field slope coordinates \(S_A,S_H,S_U\), i.e. six ordinary rational coordinates. For each slope \(s\) take the finite root
\[
 D f^2+s^2f=1.
\]
It is equivalent to \(f\ne0,\ Q=(1/f,s/f)\in E(K)\); conversely every finite nonzero-abscissa point is covered, including its zero-ordinate cases. The root is obtained from
\[
 b^2=s^4+4D,\qquad f=(b-s^2)/(2D).
\]
Fixed denominators in \(K\) cause only fixed rational coefficients, never extra variables. All point roots \(b\) are nonzero in both real embeddings, since \(D\) is strictly positive in both.

Let \(A,H,U\) be the recovered points. Use the primitive reference step \(R\), rather than \(2R\), and define \(m\in\mathbb Z\) to be the free index of \(A\). The source of this step and its compatible prime preparation is [v65, section 2](../../quartic_existence/quartic_abc68_20261117_v65.tex) and [the half-generator annihilation lemma](../../trace_heights/weighted_trace_20261114_v27.tex), Lemma 5.1. No condition that \(A\) is a double is needed, since the free index is an integer.

Use the positive scalar height data
\[
 \beta=X^2+B,\quad T=20+\operatorname{Tr}(S_A^2),\quad M=\beta^4+T^4.
\]
On every point character, \(s^2=x(Q)-D/x(Q)=x(Q)+x(Q+(0,0))\). In particular \(T\) is an ordinary rational polynomial of degree two in the slope code, independent of the two finite sign choices in each embedding. The finite-point trace theorem of [v27](../../trace_heights/weighted_trace_20261114_v27.tex), applied to the two finite points \(A,A+(0,0)\), gives \(m^2\ll1+h(T)\). The theorem includes finite torsion points. This changes neither the uniformity in \(B\) nor the positive fourth-power height proof. Indeed \(T\ge20\) and \(\beta\ge B\); the argument in [asymmetric_degree.md](asymmetric_degree.md) bounding denominator primes of \(M\) uses only rationality of \(T\), not its old abscissa formula.

## 2. Short rational difference formula

For two points with reciprocal abscissas \(F,G\) and slopes \(s,t\), write
\[
 b_*=G-F,\quad k_*=s+t,\quad
 N_*=2+st(F+G)-2DFG,\quad D_*=b_*k_*.
\]
On \(b_* k_*\ne0\), the difference \(V=Q_1-Q_2\) has
\[
 f(V)=\frac{b_*^2}{FG k_*^2},\qquad S_V=-N_*/D_*.
\]
To verify, use the exact finite-pair chart in v65 with
\(\eta=k_*F/b_*,\ \pi=k_*G/b_*,\ d=\eta G\).
Then \(x(V)=\eta\pi\) and \(y(V)=-(\eta+t)x(V)-Dd\). This gives
\(S_V=-(sF+tG)/b_*-D b_*/k_*\).
On the curve \(s^2F=1-DF^2,\ t^2G=1-DG^2\), so
\((sF+tG)k_*+D b_*^2=N_*\).
No approximation is used.

Apply these formulas for \(H-R\) and \(U-A\). Attach subscripts H and U to their \(b_*,k_*,N_*,D_*\), respectively. We may exclude \(S_U=0,\ S_H^2=S_R^2,\ S_U^2=S_A^2,\ N_U=0\) (field equalities). The two square-difference guards imply \(b_*k_*\ne0\): if the reciprocals coincide, the curve equations and their nonzero common reciprocal force equal squared slopes. Thus all the reciprocal and ratio denominators below are guarded. In particular \(U-A\) has nonzero slope. We allow \(N_H=0\) as a raw numerator; it cannot pass a formal reference test.

Take the original six physical comparison tests in the shorter form
\[
 f(H),\ f(U),\ \overline{f(H-R)},\ \overline{f(U-A)},\
 r-r',\ r-X,\qquad
 r=S_H/S_U,\quad r'=\overline{N_H D_U/(D_H N_U)}.
\]
At a consumed good odd prime, positivity of the first four tests places the reference/numerator and their differences in the respective formal kernels. If \(H=[h]R+T_H,\ U=[j]R+T_U,\ A=[m]R+T_A\), the order-four relative formal logarithm estimate of v68/v131 gives \(h r\equiv j\) and \((h-1)r'\equiv j-m\) modulo \(p^4\) after multiplication by the integer indices. Torsion is removed by doubling in the logarithm identity, allowed at these primes. Subtract using \(r-r'\) positive to obtain \(r\equiv m\bmod p\), including integrality in the successful slot. The last test therefore gives \(X\equiv m\bmod p\). This is the same local implication as the parent with a primitive reference; it does not assume integrality of a ratio before extraction.

## 3. Contact, pole and exact field-denominator clearing

Retain the unequal-degree 8/6 contact polynomials and weight from [asymmetric_degree.md](asymmetric_degree.md), now with the height anchor of section 1:
\[
 a=M+16,\quad x=a-z,\ y=a+z,\quad A_c=\prod_{r=1,4,7,8}(x^2-r^2),
\quad H_c=\prod_{r=1,2,3}(y^2-r^2),
\quad P_c=H_c^2+3A_c,\ Q_c=A_c H_c,\ c=P_c/Q_c.
\]
Their \(P_c,Q_c\ne0\) guards, full-domain contact radical lower bound, and prepared physical pole limits are unchanged. In particular the consumed radical has logarithmic weight
\(R_c\ge (693/500)h(M)-(6/5)h(X)-O(1)\).
The proof of the positive absorption margin \(140371/498500\) uses \(h(\beta)\ge2h(X)\), the positive fourth-power height estimate and the trace-index bound. All hold for the new anchor. Hence consumed primes exist independently of the pole for sufficiently large fixed \(B\). If \(X\ne m\), the same numerator-divisibility argument proves a contradiction.

Write each of the six tests as \(C_i=N_i/d_i\), **keeping \(N_i,d_i\) in the field algebra**, with the literal divisions of section 2. No separate rationalization by norms is needed in the six factors. Put \(m_i=1\) for the reciprocal tests and \(m_i=2\) for the two comparison tests, and set
\[
 L=Q_c^6\prod d_i^{m_i},\quad
 N=\prod(Q_c d_i^{m_i}+P_c N_i^{m_i}),\qquad
 J=\operatorname{Nm}N+\operatorname{Nm}L,\quad
 K_0=Q_c J+P_c\operatorname{Tr}(N\overline L).
\]
These field norm and trace operations use the two rational components over the point coefficient algebra. On the nonzero guards, \(W=N/L\) is exactly the old even-valuation product, \(\operatorname{Nm}W+1=J/\operatorname{Nm}L\), and \(\operatorname{Tr}W=\operatorname{Tr}(N\overline L)/\operatorname{Nm}L\). Thus the physical normalizer is \(t=K_0/(Q_cJ)\). Use exactly the old integral terminal root
\[
 q^2=\mathcal R=(K_0^2-7P_cQ_cJ^2)(Q_c^2 v^4-49P_c^2)(Q_c^2 w^4-49P_c^2).
\]
Only \(v,w\) are ordinary pole coordinates. At any consumed prime, the old nonpositive-valuation and residue-one argument proves \(J\ne0\); if \(K_0=0\), the first factor has finite odd valuation and both other factors finite even valuation. This contradicts the rational root, so \(K_0\ne0\). The physical normalized pole \(e=7c(Q_cJ/K_0)^2\) excludes negative odd valuation and forces a slot where all six tests are positive, exactly as in [final.md](final.md). The argument includes zero raw numerators and a possibly zero terminal root. No unproved pole condition is added.

For completeness let \(X=m\in\mathbb Z\setminus\{0\}\), \(A=[m]R\). Fix the height data and contact positions. Choose \(H=[h]R,\ U=[hm]R\) using the primitive compatible reference preparation of v65/v27, after the prime-pattern and fixed-place choices. At every selected simple contact the intended two formal groups have the required log ratios and all six tests positive. At the fixed prepared places and real infinity the parent contact asymptotics \(c\sim z^{-2}\) hold; the bounded test neighborhoods give the same physical limit \(e\sim7z^{-2}\), and the unchanged foreign-prime parity proof gives square reduced denominator. The BB theorem realizes the actual \(e\).

For whole-character guards, changing the sign of a root \(b\) at one embedding exchanges \(Q\) with \(-Q+(0,0)\), without changing its slope. The alternative difference indices of \(H-R\) and \(U-A\) along the canonical family are therefore of the forms \(\pm h-1,\ \pm hm\pm m\). These are nonconstant as functions of the reference multiple for nonzero \(m\). The finitely many exclusions from equal squared slopes, zero slopes, and zero \(N_U\) are finite fibers of nonconstant elliptic point maps at both embeddings. For fixed \(A\), the fixed forbidden values of \(S_U\), \(S_H\) and the difference point are finite. Avoid them in the preliminary point neighborhoods before choosing primes and refining the reference. This secures all the guards at every point-prefix character of the final tuple. The parent foreign-prime check concerns only the actual selected character; it need not hold on the other choices. The outer input factor \(X\) supplies zero exactly as before.

## 4. Free point algebra and low-degree whole-character guard

A minor scaling makes the old bounded-prefix separator applicable without any exceptional zero point generator. Use \(\alpha=5+\rho\) of norm 23. Instead of \(b\), use the root \(\tilde b=\alpha b\) with radicand \(A+B_1\rho=\alpha^2(s^4+4D)\). For every rational specialization of the two slope components, \(B_1\ne0\): 23 splits in \(K\), \(-1\) is a nonsquare modulo 23, \(D\) is a unit at both places, and \(v(s^4+4D)\) is a multiple of four at each place (zero if \(s\) is integral). Multiplication by \(\alpha^2\) shifts the valuation by 2 at exactly one slot since \(N(\alpha)=23\); the two slot valuations cannot be equal. A rational radicand would have equal valuations. This also proves the radicand nonzero (independently, both real values are positive).

Use the rank-four algebra of [v110](../../../undecidability/abc_selective_pole_v110/README.md) with basis \(1,U_0,V_0,W_0\):
\[
 U_0^2=2A+2W_0,\ V_0^2=A-W_0,\ U_0V_0=2B_1,\ 
 U_0W_0=AU_0-2B_1V_0,\ V_0W_0=B_1U_0-AV_0,\ W_0^2=A^2-2B_1^2 .
\]
Then \(\tilde b=(U_0+\rho V_0)/2\); the table is the tensor product of the two quadratic root algebras after base extension to \(K\), descended to this rational basis. Weights of \(U_0,V_0,W_0\) are \(2,2,4\). The table respects the weighted filtration because \(A,B_1\) have weight at most four. The ordered generators \(W_0,U_0\) are nonzero at **all** geometric characters at rational base specializations; indeed \(W_0^2\ne0\), and \(U_0=0\) would give \(A^2=W_0^2\), contradicting \(B_1\ne0\). Their values distinguish the four root pairs, since \(V_0=2B_1/U_0\). The scalar \(\tilde b/\alpha\) recovers \(b\) with fixed coefficients only.

For the whole-character guard, use
\[
 G_0=\operatorname{Nm}(S_U)
 \operatorname{Nm}(S_H^2-S_R^2)
 \operatorname{Nm}(S_U^2-S_A^2)\operatorname{Nm}(G_N).
\]
Here \(G_N\) is the product over the two \(f_U\) roots and two \(f_A\) roots of the field polynomial \(N_U=2+S_U S_A(f_U+f_A)-2Df_U f_A\). Compute it by successive monic quadratic resultants over \(K\) (constant denominators only). This is a polynomial over \(K\) in the ordinary slope components. At both embeddings this product is nonzero exactly when all four choices give nonzero \(N_U\). It is **not** necessary to take the norm of the field norm in a rank-sixteen rational point algebra. The smaller product is exact because each sign combination at either embedding occurs among the geometric characters of the corresponding rational algebras. Thus the guard \(G=G_0 P_cQ_c\) is an ordinary rational polynomial, nonzero at the prepared tuples and enforcing every necessary nonzero divisor at every selected character. Its weighted degree is at most \(2+4+4+32+96+112=250\).

Tensor the three rank-four point algebras and adjoin the monic terminal root \(q^2=\mathcal R\), giving rank 128. Use the old bounded-prefix separator from [the supplied proof](../../../computation/coauthor_audit_v78/H10-quartics/fewvars/PROOF.md), with the six nonzero ordered point generators \(W_0,U_0\) in each block. This separates every geometric character, including a zero terminal root, and is nonzero on each. Let \(r_0=1+\sum_{j=1}^{10}\xi_j^2\), with the ten ordinary base coordinates (input, slopes, slope parameter, pole parameters). For the six point envelopes use \(10^6r_0^2\) for \(W_0\) and \(2000r_0\) for \(U_0\): at both real embeddings \(|s|\le3\sqrt{r_0}\), \(D\) has absolute value less than 20, and \(|\alpha|<7\), so the bounds follow by taking the square root of the radicand. The total envelope degree is 18. For \(q\) use the old weighted-matrix envelope rule with \(M_q=L_0r_0^{870}\), where \(L_0\) is a positive integer at least the sum of absolute coefficients of the point multiplication matrix of \(\mathcal R\), enlarged to at least 1.

The exact separator is the same bounded-prefix polynomial \(\Omega\) of final.md with these envelopes and generators. Use \(F=X\det(I-YG M_\Omega)\) with a single ordinary selector \(Y\). It equals \(X\) at \(Y=0\) before clearing fixed rational coefficients; clear them and divide by the integer content. The whole-character guard makes the determinant one at \(G=0\). For \(G\ne0\), a rational root supplies a rational character by separation and Galois descent, even on nonreduced specializations. Conversely the prepared rational character supplies \(Y=1/(G\chi(\Omega))\). This gives the asserted literal integer definition.

## 5. Weighted degree ledger

In the difference formulas the polynomial weights are
\[
\begin{array}{c|rrrr}
 &b_*&k_*&N_*&D_*\\\hline
 H-R&2&1&3&3\\
 U-A&2&1&4&3
\end{array}
\]
(the simplification of \(N_*\) in section 2 is used). The six raw field numerator/denominator weight pairs are
\[
 (2,0),(2,0),(4,4),(4,6),(8,8),(2,1).
\]
The termwise product weights in section 3 give \(w(L),w(N)\le700\) and then
\[
 w(J)\le1400,\quad w(K_0)\le1512,\quad w(\mathcal R)\le3480,\quad
 w(q)\le1740.
\]
Here \(w(P_c)\le96,\ w(Q_c)\le112\) as before; every trace or norm is computed in the two-component field algebra. The separator weight is at most \(1740+18=1758\). The guard degree is at most 250. In the determinant, row/column weight shifts cancel in each term. Including the selector and outer input factor, the degree is bounded by
\[
 \boxed{1+128(1+250+1758)=257153}.
\]
The count is one input, six ordinary slopes, one slope/contact parameter, two ordinary pole parameters, one selector, i.e. eleven. The full determinant is not expanded, and the coefficient bound and sufficient numerical shift have not been evaluated. The [exact verification](verify_slope_degree.mjs) checks the finite identities and numerical ledger, not the inherited arithmetic inputs.

References: [v65 finite-pair chart](../../quartic_existence/quartic_abc68_20261117_v65.tex); [v27 trace and half-generator lemma](../../trace_heights/weighted_trace_20261114_v27.tex) (von Buhren height theorem); [v68 formal logarithm](../../quartic/quartic229_compact_20261117_v68.tex); [v110 finite point algebra](../../../undecidability/abc_selective_pole_v110/README.md); [unequal-contact and BB pole source](asymmetric_degree.md), which retains the ordinary rational abc binary-form consequence and the prepared Bhargava--Burungale v2 theorem. The bounded-prefix separator is credited to the supplied source audit cited above.
