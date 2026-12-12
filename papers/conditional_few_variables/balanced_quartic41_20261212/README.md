# A quartic in 41 variables using balanced elliptic comparisons

**Theorem, conditional on Alpöge's.** There is an integer polynomial of exact degree four in **41 rational coordinates including the input** whose first-coordinate projection is precisely \(\mathbf Z\). The construction uses the rational-point case over \(\mathbf Q\) of the supplied truncated Vojta inequalities through dimension three. The explicit version gives a terminating coefficient prescription. The [affine source](affine.md) now gives the same 41-variable bound using only dimension two, improving the [intermediate construction](two.md). No numerical defining specialization is certified.

We retain the [arithmetic inputs and their qualifications](../../../docs/audits/compact_quartics_20261212/README.md), in particular the rank-one carrier with [saturated generator](../../../docs/audits/compact_quartics_20261212/saturation.md), [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7) and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2). The Vojta statements in the archive with SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` are assumptions. The paired elliptic idea comes from Gabe Conant's supplied notes with Astra 6.2 and the subsequent project constructions. The two Astra 6.3 research agents working on the source and receiver supplied the new secant, trace transfer, balanced CRT and affine comparisons. The lead supplied the final gate, inert and preparation adjustments, compiler and integration audit. The auxiliary verifier checked the equations and exceptional cases independently.

## 1. The polynomial

Use the following list, in order. A field coordinate means exactly two rational coordinates in the basis \(1,\rho\) of \(K=\mathbf Q(\rho)\), \(\rho^2=2\). All others are rational scalars. Each field equation means its two components. Write \(a_0=1+\rho,\ b=4-2\rho,\ D=11-6\rho,\ \delta=a_0-b^2\). The point \(R=(a_0,a_0b)\) lies on \(y^2=x^3-Dx\). Norm and trace are the usual quadratic-field operations.

| Coordinates | Names | Number of rational equations |
|---|---|---:|
| 1–2 | \(X,X_2\) | 1 |
| 3–20 | \(S,T,A,s,t,h,w,a,z\) over \(K\) | 12 |
| 21–25 | \(F,Z_c,T_c,Q,u\) | 4 |
| 26–34 | \(M,R_*,Y_0,Y_1,B_0',B_1',G_1,G_*,T_p\) | 9 |
| 35–41 | \(P',Q',p',q',K_p,U_p,V_p\) | 5 |

Primes on the seven pole variables here indicate names. Use \(q_{\rm aux}\) for the *second inert prime* called \(q'\) in the parent. There is no overlap with the pole variable.

Put \(X_2=X^2\). With affine expressions \(B=A+S+T,\ E=-A-T-b,\ V_0=S+A+b,\ p_s=h+s+t\), impose
\[
 AB=a_0,\qquad EV_0=\delta,\qquad a=hp_s,\qquad
 D(h+p_s)w=(s-t)h-t^2,\qquad z=w(s-t-Dw),\qquad az=X_2^2.
\]
Use the two [reference equations and their inverse](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md) and the [new secant proof](secant.md). For \(X\ne0\) they give \(H,H-R,U,V\) with difference \(A_*=U-V\) away from \(O,(0,0)\), and \(a-Dz=X^2(x(A_*)-D/x(A_*))\). The signed free label of \(A_*\) is denoted by \(m\).

Use \(\kappa=(q q_{\rm aux})^2\) and fixed parameters chosen in the [source proof](source.md). The source row is
\[
 q^2 q_{\rm aux} F=B_0+8\{\kappa\Lambda^2 X_2^2+
                \Lambda(\operatorname{Tr}(\lambda(a-Dz))+6\kappa X_2)\}.
\]
Use the affine forms \(m_{ij},L,l_i\) in \(F,Z_c,T_c\) from [the smooth contact chart §§1–2](../smooth_quartic42_20261212/chart.md) with its coefficient \(C_{\rm grid}\) called \(C_0\) there. The three remaining contact equations are
\[
 m_{00}m_{11}=m_{01}m_{10},\qquad LQ=l_1l_2,\qquad
 Lu=5q C_{\rm grid} Q(Q+3l_4+l_1).
\]
Use three affine expressions \(C_0+\rho C_1=s+h-(A+B+b)\) and \(J=\operatorname{Tr}(p_s-B)\). The nine scalar receiver equations are
\[
 \begin{aligned}
 u M&=\operatorname{Nm}(E),& R_*&=M+\operatorname{Nm}(A)+2\operatorname{Nm}(B),\\
 u Y_0&=C_0^2,&uY_1&=C_1^2,\\
 B'_0&=Y_0+R_*^2,&B'_1&=Y_1+J^2,\\
 G_1&=(B'_1)^2,&G_*&=(B'_0)^2+uG_1+2u^2,\\
 (T_p-u)G_*&=1 .
 \end{aligned}
\]
Finally the [factored pole](../../pole_parameters/factored_scale_seven_witnesses_20261211/README.md) uses
\[
 (p')^2=7uP',\qquad(q')^2=7uQ',\qquad U_pV_p=T_p^2-7uL,\qquad
 (L+P')U_p=(L+Q')K_p,\qquad (L-P')V_p=(L-Q')K_p.
\]
Clear each of the 31 rows by the least positive common denominator of its rational coefficients and sum their squares. This is equivalent over the rationals to all rows vanishing. Every row has degree at most two and \(X\) occurs only in \(X_2-X^2\), so the coefficient on \(X^4\) is one. This proves content one and degree four independently of the tests.

## 2. The gate at all required primes

Since \(EV_0=\delta\ne0\), the first receiver row forces \(u\ne0\) at **every** input. For nonzero input the real bound on \(F\) excludes all exceptional grid values, giving \(L\ne0\) by the contact proof. Thus the pole rows force \(2v(T_p)<v(7uL)\) whenever the latter valuation is odd, even when it is negative. The gate forces \(G_*\ne0\).

At a good simple contact \(v(u)=v(7uL)=1\) and \(F\) is integral. Hence \(v(T_p)\le0\) and \(v(G_*)\ge0\). Write \(c_i=v(C_i), r=v(R_*), j=v(J)\), allowing infinite valuations for zero terms. With \(\mu=v(u)\) odd the two terms in each \(B'_i\) have opposite parity whenever finite. The outer squares have opposite parity after weighting the second by \(u\). Before adding the term \(2u^2\), the valuation is therefore the minimum of
\[
                4r,\qquad 4c_0-2\mu,\qquad 4j+\mu,\qquad 4c_1-\mu .
\]
They have distinct residues modulo four. At \(\mu=1\) the extra term is integral, so nonnegative valuation is equivalent to
\[
                 r,j\ge0,\qquad c_0,c_1\ge1 .
\]
The [balanced comparison](balanced.md) now gives \(X\equiv m\bmod p^2\) at every such unit-input prime where the difference avoids \(O,(0,0)\) in both slots. It handles the swapped assignment, torsion translates and \(m=0\). The [source proof](source.md) accounts for all omitted primes.

At the fixed inert \(q\equiv5\bmod8\) suppose \(\mu\) is odd of either sign. Set \(N=\operatorname{Nm}(A)\). The norm of \(B\) is \(-1/N\). Both \(N\) and \(\operatorname{Nm}(E)\) have even valuation by inertia, so \(M\) has odd valuation. If \(N\) is a unit, \(N-2/N\) is a unit since 2 is nonsquare. Otherwise its valuation is \(-|v(N)|\). Thus \(v(R_*)\le0\). The extra \(2u^2\) can tie the minimum only with \(4c_0-2\mu\) when \(c_0=\mu\). The corresponding leading part is \((C_0^2/u)^2+2u^2\), with no cancellation since \(-2\) is nonsquare. Consequently \(v(G_*)\le\min(0,2\mu)\) and
\[
 v_q(T_p)\ge\min(0,\mu),\qquad v_q(T_p)=\mu\quad\text{if }\mu<0 .
\]
In each of the first two degree-one exceptional cases of [the chart §5](../smooth_quartic42_20261212/chart.md), \(v_q(F)=-k\) with \(k>0\) even. The possibilities for \((v_q(u),v_q(7uL))\) are \((1-k,1-2k)\) and \((1,1-k)\). Both contradict the pole bound. The tangent and higher-degree cases are dealt with in the [source proof](source.md). That proof supplies fixed coefficients for which every nonzero rational input admitted by the polynomial equals the integer \(m\).

## 3. Integer completeness including zero

For \(X=n\ne0\) fix \(A_*=[n]R\) first. This fixes \(F\) before the packet. For \(X=0\) fix \(a=1,z=w=0\), so \(F=(B_0+8\Lambda\operatorname{Tr}\lambda)/(q^2q_{\rm aux})\). Both values meet the strict real lower bound. Use the smooth graph, real and finite preparations, shifted primes and exclusions of [the chart §6](../smooth_quartic42_20261212/chart.md), including the supports of the new fixed coefficients and of any required regular point patches. Choose the [balanced progression and point lifts](balanced.md) after those primes. The zero lift uses weak approximation on \(p_s\) after choosing \(H\), with the fixed \(a,z,w\) above. All prescribed coordinates before the gate stay bounded on the prepared patches apart from the varying contact coordinates themselves. In particular \(E,J,C_0,C_1,\operatorname{Nm}(A),\operatorname{Nm}(B)\) stay bounded. When choosing the patches in the nonzero case use \(a=n^2x([n]R)\ne0\) and exclude zeros and poles of the secant denominators. These exclude only finitely many values on each projected elliptic curve, and for fixed \(n\) the secant is regular on an open about each chosen point.

At every selected prime \(u\) has depth one and \(L\) is a unit. The four inequalities above hold, so the scalar computed for \(G_*\) is integral there. At every prepared place, including the real place, \(|u|\to\infty\), \(M\to0\), the two \(B'_i\) stay bounded, and \(G_*/u^2\to2\). This ensures nonvanishing for sufficiently deep simultaneous preparations and gives \(T_p/u\to1\). In particular \(T_p\ne0\), and at selected primes the gate gives \(v(T_p)\le0\), which is sufficient.

The squareclass of \(e=7uL/T_p^2\) is \(35q\prod_i p_i\) by the contact identity. Its selected depths are positive, and at prepared finite places its depths can be made arbitrarily large since \(7L/u\to0\). Every other prime has even valuation. Over the reals \(0<e<1\) after preparation. Thus its denominator is a square, its dyadic depth is at least three, and its positive squarefree representative is seven modulo eight. Bhargava–Burungale supplies the rational lifts, and the factored block realizes them with \(L\ne0\). This proves both directions, including at zero, with the same 41 coordinates.

## 4. Verification

Run the following from the repository root using Python 3.12 and SymPy 1.14.

```sh
python -B papers/conditional_few_variables/balanced_quartic41_20261212/verify41.py
python -B papers/conditional_few_variables/balanced_quartic41_20261212/independent41.py
python -B papers/conditional_few_variables/balanced_quartic41_20261212/independent41_selected.py
python -B papers/conditional_few_variables/balanced_quartic41_20261212/check_secant.py
python -B papers/conditional_few_variables/balanced_quartic41_20261212/check_balanced.py
```

The [compiler](verify41.py) uses the parent's three illustrative parameters. Each expansion gives 972 monomials, and the two multiplication methods agree. It also checks 75 modular evaluations and 12 full zero lifts on **separate** fixtures with the additive coefficient adjusted to give a square physical scale. These lifts exercise the polynomial, including the singular pole factors. Ordered completeness for the defining family uses the nonsquare BB class above. The [secant checks](check_secant.py) include 756 lifts, of which 24 are tangent and 24 have torsion differences. The [comparison checks](check_balanced.py) include exact points at 41 and 313, swapped signs, balanced depths and zero, as well as finite valuation profiles. The proofs cover unbounded depths and the choice of constants.

The [independent audit](audit41.md) gives the three sorted coefficient digests and checks the comparison and zero assignment. Its [second compiler](independent41.py) reconstructs the rational rows directly from the formulas.
