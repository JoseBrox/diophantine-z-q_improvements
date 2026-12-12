# Eight lines and a degree ceiling of 12,545 in eleven variables

The [unit-input refinement](unit.md), [translated trace quotient](translated.md), [homogeneous input scaling](homogeneous.md), [balancing the last two factors](balanced.md), [a fourth power in the norm denominator](scaled.md) and [the cubic reference multiplier](shift.md) lower the final degree ceiling to **12,545**. This page gives the common height, coefficient and selector arguments.

**Conditional on Alpöge's.** There is a terminating prescription for an integer polynomial of total degree at most **16,385** in **eleven rational variables**, whose first-coordinate projection is exactly the integers. This improves the [26,369 ceiling](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a78bc0925dc40ea09694dff03778d8dd17f74a30/papers/conditional_few_variables/denominator_discard_degree_20261209/README.md) at the same width. Only rational-point explicit Vojta in dimension at most two is needed from the supplied conjectures. The geometric enumeration, coefficients and defining threshold have not been evaluated. No improvement to the number of variables follows.

The construction uses the [carrier and ordered arithmetic inputs](../../../docs/audits/compact_quartics_20261212/README.md), the [generator certificate](../../../docs/audits/compact_quartics_20261212/saturation.md), and §§1–2 of the [effective geometric procedure](../../../docs/audits/compact_quartics_20261212/effective.md). In particular it uses the intended explicit statement in the supplied archive with SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7) and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2). For qualitative existence, rational-point Vojta in dimensions one and two suffices alongside the two arithmetic inputs.

The new ingredients are a shifted reciprocal slope integral at an inert prime, a projective chart on eight lines that permits a constant contact numerator, and a two-term test whose common denominator is smaller than the product of the old denominators. We use the [simple-contact method](../simple_contacts_20261212/README.md) and the [23-adic separator](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/computation/affine_contact_width_20261209/separator_23.md).

## 1. Contact plane and the choice of constants

Write \(K=\mathbf Q(\rho)\), \(\rho^2=2\), \(D=(3-\rho)^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\). We use \(E(K)=\mathbf ZR\oplus E[2](K)\). For a point \(P\) with finite nonzero abscissa write \(s_P=y(P)/x(P)\) and \(f_P=1/x(P)\). Letters \(A,H,U\) denote three such points, of respective signed integer labels \(m,h,j\) modulo torsion.

In the projective plane on the chart \([1:M:x]\), take the eight lines
\[
 x=iM+i^2,\qquad 1\le i\le8 .
\]
Add the line at infinity to the boundary. The eight affine lines have distinct directions and no triple point, so all nine lines have simple normal crossings. Use rational-point Vojta with the reduced sum of all nine lines as boundary, a line as big divisor, and \(\epsilon=1/100\). Fix the exceptional set **before** choosing the inert prime. Since \(K_{\mathbf P^2}+D_{\rm lines}\sim6\mathcal O(1)\), away from that set the sum of \(\log p\) over good primes of total multiplicity exactly one is at least
\[
 (3-2\epsilon)h([1:M:x])-O(1).                                      \tag{1}
\]
Indeed, if \(j_p\) is the valuation of the product of the nine integral linear forms on primitive coordinates, \(2\mathbf1_{j_p>0}-j_p\le\mathbf1_{j_p=1}\). The total valuation sum is at most \(9h([1:M:x])+O(1)\), and the truncated count is at least \((6-\epsilon)h([1:M:x])-O(1)\). Any fixed finite list of primes can be discarded by enlarging the constant.

Omit the eight forbidden lines and the line at infinity from consideration. In \(\mathbf P^1_M\times\mathbf P^1_x\) take the closures of the other affine exceptional components. Select a rational \(a\) outside the projections of isolated points, vertical components and intersections of these closures with the eight graphs and with \(x=\infty\). All these exclusions are finite. Also avoid the pairwise graph collisions. Choose a sufficiently large prime \(q\equiv5\pmod8\), \(q>23\), with all exclusions preserved on the fibre \(M=a\) modulo \(q\). Exclude coefficient denominators and bad reduction. These choices terminate by elimination, properness, and Dirichlet's theorem. In particular \(q\) is inert in \(K\).

Choose \(\lambda\in\mathbf Z[\rho]\) whose residue makes \(\lambda^4+4D\) a nonsquare in \(\mathbf F_{q^2}\). To see existence, the degree-two map \(s:E\to\mathbf P^1\) has discriminant \(s^4+4D\) at every finite value. If all finite fibres were soluble, at most four could be ramified, so \(\#E(\mathbf F_{q^2})\ge2q^2-4\), contradicting Hasse's bound. Thus
\[
 r=1/(s_A-\lambda),\qquad T=(r-\bar r)/\rho
\]
are always defined and integral above \(q\). A polar slope gives an integral reciprocal as well.

Fix a sufficiently large positive integer \(B\equiv1\pmod q\). With nonzero input \(X\in\mathbf Q\), put
\[
 F=B+q X^2+qT,\qquad M=a+q/F,\qquad x=z/F,
\]
\[
 Q=\prod_{i=1}^8\big(z-(ia+i^2)F-iq\big),\qquad
 P_0=5/q,\qquad c=P_0/Q .                                           \tag{2}
\]
Here \(z\) is a free rational contact parameter. Require \(FQ\ne0\). At \(q\), \(F\) reduces to 1 if \(X\) is integral and otherwise \(v_q(F)=1+2v_q(X)<0\). In either case \(M\) reduces to \(a\).

## 2. Uniform height estimate

All height constants in this section are independent of \(B\). The polar divisor \(D_r\) of the pair \((r,\bar r)\) on \(S=\operatorname{Res}_{K/\mathbf Q} E\) is the sum of the two pullbacks of infinity. It is defined over \(\mathbf Q\), ample, geometrically reduced with simple normal crossings since the two degree-two maps are unramified above infinity, and has height
\[
 H_r=2h(r)=4m^2\widehat h(R)+O(1)
\]
at the rational carrier point. Indeed \(h(r)=h(s_A)+O(1)\), and \(s_A^2=x(A)-D/x(A)\) gives \(h(s_A)=h(x(A))+O(1)\). The duplication estimate in the generator certificate makes the last comparison effective, including the finite torsion possibilities.

Apply rational-point Vojta on \(S\) with \(K_S=0\), boundary and big divisor both \(D_r\), and error \(1/200\). Its proper exceptional locus has effectively finitely many rational points by the simplicity and dimension-one argument in the effective geometric procedure. This gives
\[
 N^{(1)}(D_r)\ge (1-1/200)H_r-O(1).
\]
Outside fixed bad primes, local multiplicity is the sum of the two pole depths, also at inert primes where the two depths agree. The sum with multiplicities is at most \(H_r+O(1)\). Thus primes of multiplicity one contribute at least \((1-1/100)H_r-O(1)\). At each such prime exactly one slope reciprocal has a simple pole, hence \(T\) has a simple pole. For reduced positive denominator \(D_T\) this proves
\[
 \log\operatorname{rad} D_T\ge .99H_r-O(1),\qquad h(T)\le H_r+O(1).
\]
For the last bound use the height inequality for a sum over \(K\). The normal-crossings condition here is geometric. If strict normal crossings of the components over the ground field are desired, blow up all crossings. For the reduced total boundary \(D'\), \(K'+D'=\pi^*D_r\), the big divisor can be \(\pi^*D_r\), and the truncated count is unchanged at good primes. The exceptional set projects to a proper locus on \(S\).

Enlarge the constant in \(L=.01H_r+C\) so that both \(\log^+|T|\) and \(\log D_T-\log\operatorname{rad}D_T\) are at most \(L\). Put \(H_F=h(F)\). Away from \(q\), cancellation of denominator depth between \(X^2\) and \(T\) is possible only at equal depths at least two. The total loss from their least common denominator is at most \(2L\), since \(d\le2(d-1)\) at depth \(d\ge2\). At \(q\) the loss is at most \(\log q\). Therefore
\[
 H_F\ge .97 H_r-O(1),\qquad
 2h(X)\le H_F+3L+O(1),\qquad
 \log B\le H_F+L+O(1).                                               \tag{3}
\]
For the middle bound use \(\log D_F\ge2\log D_X-2L-O(1)\) and \(qX^2\le |F|+q|T|\). In particular \(h(X)\le .52H_F+O(1)\), \(m^2\ll1+H_F\), and \(H_F\) tends uniformly to infinity with \(B\).

Put \(H_*=h([1:F:z])=h([1:M:x])+O(1)\) by the invertible projective linear substitution in (2). For nonexceptional tuples discard all primes where \(F\) or \(z\) has a pole. Their logarithmic sum is at most \(H_*\) since it is bounded by the log of the common denominator. At the remaining good primes the substitution preserves primitive coordinates. The nine homogeneous forms evaluate to \(F\) and the eight factors in (2). Discard primes with \(v_p(F)>0\) at cost at most \(H_F\le H_*\), and discard the input denominator. Then good primes with \(v_p(Q)=1\), \(v_p(F)=0\), \(v_p(z),v_p(X)\ge0\) have mass at least
\[
 \mathcal R\ge .98 H_*-h(X)-O(1).                                  \tag{4}
\]
Here and below discard any required fixed bad primes. Including infinity in the boundary pays exactly for the discarded numerator of \(F\).

## 3. A common-denominator comparison

Use \((H_1,U_1)=(H,U)\) and \((H_2,U_2)=(H-R,U-A)\). Require the squared slopes of each pair used for the differences to be unequal. For \(i=1,2\), put
\[
 J_i=f_{H_i}f_{U_i}/X^2,\qquad E_i=Xs_{U_i}-s_{H_i},\qquad
 W_i=1+c^2J_i+cE_i^2,\qquad W=W_1\overline{W_2}.
\]
Set
\[
 t=1+c\frac{\operatorname{Tr}W}{1+\operatorname{Nm}W},\qquad
 e=7c F^8/t^2.                                                       \tag{5}
\]
The two ordinary pole variables are \(v,w\). Require
\[
 (t^2-7c F^8)(1-49c^2v^4)(1-49c^2w^4)
 \quad\text{to be a rational square}.                                \tag{6}
\]
The polynomial clearing is given in §6. At a prime where \(7c\) has odd valuation, the last two factors have finite even valuation since their summands cannot tie. Hence the square condition implies \(t\ne0\) and \(2v_p(t)<v_p(7c F^8)\). When \(t\ne0\) this is the usual Bhargava–Burungale product equation after scaling the variables. More explicitly the version with \(1-e^2 s^4\) and \(1-e^2 u^4\) uses \(s=tv/F^4,\ u=tw/F^4\), and the remaining square multiplier is \(t^2\). Since \(e\ne0\), replacing \(s\) by a variable divided by \(e\) also gives the version with factors \(s^4-e^2\) up to squares.

We verify the noncancellation needed for this shorter test. At a good odd unramified place write \(n=v(c)\) odd, \(b=v(X)\), \(d=v(f_{H_i})/2\), \(d'=v(f_{U_i})/2\). The point equation gives integral \(d,d'\). A nonzero depth gives slope valuation minus the absolute depth. A zero depth gives an integral slope. The terms \(c^2J_i,cE_i^2\) have respectively even and odd valuation when nonzero. The only possible tie with the constant requires
\[
 d+d'=b-n .                                                         \tag{7}
\]
We need precisely the cases
\[
 n<0,\ b\ge0\qquad\text{or}\qquad n>0,\ b\le0 .
\]
In both, \(|d|\) and \(|d'|-b\) have different parity under (7), since \(n\) is odd. For \(n<0\) their sum is at least \(-n\). For \(n>0\) it is at least \(n-2b\). Their maximum is therefore strictly greater than \(|n|/2\), and the term attaining the maximum has nonzero point depth. Indeed in the first case a zero depth contributes at most zero. In the second, if \(d'=0\) then \(|d|=n-b>-b\), and \(d=0\) contributes zero. Consequently \(v(E_i)\) equals the negative of that maximum, and \(n+2v(E_i)<0\). Thus a tie in (7) is strictly dominated by the error term. In either case the valuation of \(W_i\) is the minimum of the three valuations and its integral values have residue one.

In the two slots let \(w_1,w_2\le0\) be the valuations of \(W\), using the conjugate values at an inert prime. The norm denominator in (5) is nonzero and
\[
 v\left(\frac{\operatorname{Tr}W}{1+\operatorname{Nm}W}\right)
 \ge-\max(w_1,w_2)\ge0 .                                             \tag{8}
\]
Indeed a negative slot makes the norm dominate, while two units give denominator congruent to two. At \(n=-1\) and \(F\) a unit, outside \(7\), (6) forces \(v(t)\le-1\), so some slot has valuation zero in (8) and both its paired tests are units. In that slot, evaluating the second pair in the opposite embedding, we have
\[
 d+d'>b+1,\qquad v(E_i)\ge1.                                        \tag{9}
\]
Here \(b\ge0\). Both points must be formal. In fact at least one depth is positive. If \(d>0,\ d'\le0\), then \(d>|d'|+b\) and the reference slope strictly dominates. If \(d\le0,\ d'>0\), then \(d'>|d|+b\) and the input-scaled slope strictly dominates. Either mixed case contradicts (9).

## 4. Soundness including the inert exclusion

First suppose a guarded tuple projects to the exceptional set in §1. Then at \(q\) the coordinate \(x\) is integral and none of the affine contact lines vanish on its reduction, by the fibre choice and \(M\equiv a\). Thus
\[
 v_q(Q)=8v_q(F),\qquad n=v_q(c)=-1-8v_q(F),\qquad v_q(7c F^8)=-1 .
\]
On the unit branch for \(F\), \(n=-1\), \(b\ge0\). The two references \(H,H-R\) would both be formal by (9), at the same inert place. This would make \(R\) formal there, impossible by its coordinates. On the pole branch, \(n>0\), \(b<0\). Equation (8) yields \(v_q(t)=0\), contradicting (6). In both branches the denominator of (5) is already nonzero by (8), independently of (6).

The nonexceptional case now has the primes in (4), a nonempty set for large \(B\) by (3). At each such prime the hypotheses of (9) hold and both pairs are formal in their specified slots. The argument also proves that the norm denominator is nonzero before invoking (6). For clarity, write \(h_1=h,h_2=h-1,j_1=j,j_2=j-m\). On each formal pair the two logarithms have ratio \(j_i/h_i\), because \([2h_i]U_i=[2j_i]H_i\) and the formal logarithm is injective at good unramified primes \(p>5\). An index zero would make a nonidentity formal point torsion, which is impossible. The parameter \(-1/s\) agrees with the normalized logarithm to relative precision at least four at depth one or more, by the expansion of \(dz/\sqrt{1+4Dz^4}\) in the formal parameter \(z\). The same formula holds in the conjugate slot with the conjugated coefficient. Since \(v(E_i)\ge1\), we have \(X-s_{H_i}/s_{U_i}\in p^2\mathcal O\). The ratio is integral, so replacing it by the logarithm ratio preserves the congruence. Multiplying by the reference index yields \(j_i-Xh_i\in p^2\mathbf Z_p\), with no division by a residue label. Subtraction gives
\[
 X-m\in p^2\mathbf Z_p .
\]
For \(X\ne m\) its numerator would give \(2\mathcal R\le h(X)+\log(1+|m|)+O(1)\). By (3) and (4) this implies
\[
 1.96 H_*\le 3h(X)+\log(1+|m|)+O(1)
 \le 1.56H_*+O(\log(2+H_*)).
\]
This contradicts uniform growth for large \(B\).

The explicit choices can be made in the displayed order. The geometric procedure supplies effective errors and the finite exceptional sets or rational-point bounds used in §§1–2. The remaining height estimates use fixed polynomial heights, projective linear substitution and the fixed-curve duplication bounds. Take integer upper bounds for every additive constant, then choose a height threshold forcing positivity of (4), failure of the last false-input inequality and avoidance of all fixed collision values of \(F\). The latter are finite because \(a\) avoids all collisions. For example \(\log(1+H_*)\le\sqrt{H_*}\) converts the threshold search into quadratic inequalities. Use (3) to make \(B\equiv1\pmod q\) sufficiently large. Enumeration of the first certified data in length then lexicographic order fixes any auxiliary choice. No input-dependent threshold is used.

## 5. Integer witnesses

For nonzero \(X=m\in\mathbf Z\), take \(A=[m]R\), hence fixed \(F\) and eight distinct rational shifts \((ia+i^2)F+iq\). Include in the preparation set the prime supports of the coefficients, \(2,5,7,q\), \(m,F\), nonzero shifts and their differences, and all required point and bad-reduction data. Use the same ordered Sun packet as in the carrier audit for the eight shifts. Write \(z=N_0/(D_0 w_0)^2\), with \(D_0\) clearing the shifts, and use the square-leading forms \(N_0-D_0^2((ia+i^2)F+iq)w_0^2\). The selected values are distinct positive primes outside the preparation set with the required compatible opposite-slot orders. If zero is not a shift add the dummy shift zero so the numerator is a prime outside the same exclusions. The packet allows \(z\) arbitrarily large positively at infinity and with arbitrarily deep poles at the prepared finite places. It supplies \(h\) for \(H=[h]R\), \(U=[mh]R\) with \(H\) and \(H-R\) formal at the two specified places of each selected prime.

For the boundedness used here, at each fixed finite place one may first prescribe an integer \(h_0\ne 0,1\) with \(h_0\equiv1\pmod {64}\) for which all point and difference guards hold, then require \(h\equiv h_0\) modulo sufficiently high local group orders. Take the combined local modulus \(N\) divisible by 64. By the argument in the carrier audit under “Global completeness”, the two group orders divided by four annihilate the respective reductions of \(R\). The primary orders divided by four are odd, and the opposite orders divided by four have dyadic depth four. All primary to opposite gcds after division are one. Sun's auxiliary modulus is the odd radical of \(N\) with 7 removed, and the Gaussian ray condition at 7 makes both orders prime to 7. Thus the additional simultaneous residues zero modulo each primary order divided by four and one modulo each opposite order divided by four are compatible. In the compact real orbit closure choose a regular open patch with compact closure in each component, before selecting the primes. Such patches exist since the identity component projects onto a circle in each factor by nontorsion, and the excluded sets along canonical multiples have finite projection in each offending factor. Every finite-index subprogression has closure containing a full component. Thus all point expressions are bounded at the prepared places independently of the size of \(z\). The guard exclusions along the canonical multiples remove only finitely many integer indices, since the maps to squared slope have finite fibres. The ordered choice fixes these neighborhoods before the contact packet.

At each selected prime \(v(c)=-1\), \(F,X\) are units, and both pairs have synchronized positive depth \(d=d'\) in the designated slots. Multiplication by the integer \(m\) and the formal logarithm estimate give \(v(E_i)\ge3d\). Hence both passing tests reduce to one. The other slot has nonpositive valuation, with residue one if integral. The fraction in (8) is a unit, giving \(v(t)=-1\) and \(v(e)=1\).

Outside the selected and prepared primes the product \(Q\) is the product of the selected primes divided by \((D_0 w_0)^{16}\). Hence \(v(c)\) is even there and the parity of \(e\) is even. At every prepared finite place and at infinity, \(Q\sim z^8\), \(c\to0\), \(W\to1\), \(t\to1\). At infinity this gives \(0<e<1\). At the prepared finite places the valuation of \(e\) is arbitrarily positive. At 2 its unit squareclass is seven since \(5/q\equiv1\pmod8\), and \(Q/z^8\) is a local square. Bhargava–Burungale supplies the rational pair of pole parameters and a rational square root in (6). The exterior input factor in §6 supplies zero.

## 6. Polynomial clearing and the selector

Use ten base variables \(\xi\) in the order
\[
 X,\ F,\ z,\ r_0,\ s_{H,0},\ s_{H,1},\ s_{U,0},\ s_{U,1},\ v,\ w.
\]
Write \(r=r_0+\rho r_1\), \(r_1=(F-B-qX^2)/(2q)\), \(L=1+\lambda r\). Thus \(s_A=L/r\), with \(r\ne0\) required. For each of the three points use the pair \((l,k)\) equal to \((L,r),(s_H,1),(s_U,1)\), respectively. Adjoin the quadratic-field coefficient root
\[
 b^2=l^4+4Dk^4,\qquad \widetilde f=(b-l^2)/(2D).
\]
At a rational character, \(s=l/k\) and \(f=\widetilde f/k^2\) give \(Df^2+s^2f=1\), hence an actual point with \((x,y)=(1/f,s/f)\). Conversely every admissible point gives such a root. For clarity the rational rank-four block is the quotient by the two coefficient equations of \((b_0+\rho b_1)^2=l^4+4Dk^4\). After scalar extension to \(K\) the two split roots \(b_+,b_-\) satisfy independent monic quadratic equations, with basis \(1,b_+,b_-,b_+b_-\). The descended basis \(1,b_0,b_1,b_0^2-2b_1^2\) is related by a constant invertible matrix. Thus each block is free, even at degenerate fibres. Use weights 2 on \(l,k\) for \(A\), 1 for the other points, and twice those weights on their roots. All base coordinates have weight one.

For a difference of a first point of slope \(s\), reciprocal \(f\), and a second with pair \((l,k)\) and scaled reciprocal \(g=k^2f_{\rm second}\), define
\[
 B_+=ks+l,\quad B_-=ks-l,\quad
 C=2Dfg+fl^2+gs^2-2k^2,\qquad
 I=-sl(ks+l)-2D(gs+kfl).
\]
The [difference identities](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/computation/affine_contact_width_20261209/two_contacts.md) give \(f_{\rm diff}=C/B_+^2\), \(s_{\rm diff}=I/(B_+B_-)\). Apply to \(H-R\) and \(U-A\), with subscript \(H,U\) on the results. For \(R\) the second pair is \((s_R,1)\). Put
\[
 B_+=B_{H,+}B_{U,+},\quad B_-=B_{H,-}B_{U,-},\quad B_2=B_+ B_-,
 \qquad A_2=XI_U B_{H,+}B_{H,-}-I_H B_{U,+}B_{U,-}.
\]
In particular \(E_2=A_2/B_2\). Require the scalar guard
\[
 G=F Q\operatorname{Nm}(r B_2)\ne0
\]
of degree at most \(1+8+4+16=29\). We already handle \(X=0\) externally.

The following polynomials give \(W_i=N_i/L_i\).
\[
\begin{aligned}
 L_1&=Q^2 X^2, & N_1&=L_1+P_0^2f_Hf_U+P_0 Q X^2 E_1^2,\\
 L_2&=Q^2 X^2 B_2^2, & N_2&=L_2+P_0^2 C_H C_U B_-^2+P_0 Q X^2 A_2^2.
\end{aligned}
\]
The second reciprocal uses the slope denominator because \(B_+^2\mid B_2^2\). Put
\[
 N=N_1\overline{N_2},\quad L_*=L_1\overline{L_2},\quad
 J=\operatorname{Nm}N+\operatorname{Nm}L_*,\quad
 K_*=QJ+P_0\operatorname{Tr}(N\overline{L_*}).
\]
Then \(t=K_*/(QJ)\). Adjoin one further monic root
\[
 Z^2=(K_*^2-7P_0Q F^8J^2)(Q^2-49P_0^2v^4)(Q^2-49P_0^2w^4).         \tag{10}
\]
This radicand is \((Q^3J)^2\) times the product in (6). At a guarded rational character for \(X\ne0\), the proof in §4 first supplies either the inert test or the positive mass in (4), before using any terminal condition. Hence (8) proves \(J\ne0\), and (10) implies (6), including the exclusion of \(K_*=0\). At a true witness the same nonvanishing gives (10) from (6).

Here are the weight bounds.

| Quantity | Upper weight |
|---|---:|
| \(B_{H,\pm}, C_H, I_H\) | 1, 2, 2 |
| \(B_{U,\pm}, C_U, I_U\) | 3, 6, 6 |
| \(B_2,A_2\) | 8, 9 |
| \(L_1,N_1,L_2,N_2\) | 18, 18, 34, 34 |
| \(N,L_*,J,K_*\) | 52, 52, 104, 112 |
| Three factors in (10) | 224, 16, 16 |
| \(Z\) | 128 |

For the 23-adic separation, \(23\) splits in \(K\), \(D\) is a square unit at both places and \(-1\) is a residue nonsquare. In each split component put \(d_i=\max(0,-v_{23}(r_i'))\) where \(r_i'\) denotes the split value of \(r,s_H,s_U\), respectively. If the pair is \((L,r)\), integrality of \(\lambda\) makes \(\min(v(L),v(r))=-d_i\) by \(L-\lambda r=1\). This holds for the other pairs as well. At every rational base tuple
\[
 v_{23}(b_i)=v_{23}(l_i^2+k_i^2)=-2d_i .
\]
Indeed after removal of the common scale neither \(l^2+k^2\) nor \(l^4+4Dk^4\) can vanish in the residue field. Put \(V=\max(0,\max_j(-v_{23}(\xi_j)))\). The two depths for \(A\) are at most \(2V\), the four others at most \(V\) since \(q>23\).

Replacing the weights of the three split slope data by their depths \(a,h,u\) for one slot, we obtain \(B_{H,\pm}\) bounded by \(h\) in pole depth, \(C_H,I_H\) by \(2h\), \(B_{U,\pm}\) by \(a+u\), and \(C_U,I_U\) by \(2(a+u)\), up to computable constants for fixed coefficients. The bound for \(A_2\) is \(V+2(a+h+u)\). Thus \(N_1,L_1\) have depth at most \(18V+O(1)\), \(N_2,L_2\) at most \(18V+4(a+h+u)+O(1)\). Taking the products in opposite slots and then the trace and norm uses each slope depth once in the bound for \(J\). Consequently at every character
\[
 -v_{23}(Z)\le96V+4\sum_i d_i+C\le112V+2\sum_i d_i+C.
\]
One may compute \(C\) by applying the same valuation inequalities to every fixed coefficient and adding the resulting bounds along products, taking maxima along sums.

Set \(\alpha=5+\rho\), \((\gamma_A,\gamma_H,\gamma_U)=(\alpha,23^2\alpha,23^4\alpha)\), and use
\[
 T_*=\sum_i\operatorname{Tr}\frac{\gamma_i b_i}{l_i^2+k_i^2},\quad
 D_*=\prod_i\operatorname{Nm}(l_i^2+k_i^2),\quad
 E_*=1+\sum_{j=1}^{10}23^j\xi_j^{112},\qquad
 \Omega=D_* E_* T_*+23^k Z
\]
where these sums and products over points use the three unsplit data and \(k>C+15\). Distinct powers modulo 112 give \(v(E_*)\le-112V+10\), and \(v(D_*)=-2\sum_i d_i\) over the six slots. The valuations of the six coefficient embeddings run from zero through five since \(\operatorname{Nm}(\alpha)=23\). Two different point characters therefore have \(T_*\) difference of valuation at most five, by the unique least changed sign. The terminal term after division by \(D_*E_*\) cannot affect this distinction. Over identical point characters different terminal roots separate directly, including repeated-root fibres where there is only one possible value. Thus \(\Omega\) separates all geometric characters at every rational base tuple. The denominators in \(D_*T_*\) cancel and the result has weight at most 16. In particular \(\Omega\) has weight at most 128.

Let \(M_\Omega\) denote multiplication on the rank-128 free algebra in the indicated basis, including the terminal root. With \(r_*=1+\sum_j\xi_j^2\), take a positive integer \(C_0\) exceeding the sum of absolute coefficients of all entries of \(M_\Omega\). The required polynomial is obtained by clearing fixed denominators and dividing by content in
\[
 X\det\big((G Y+C_0 r_*^{64})I-M_\Omega\big).
\]
Indeed every matrix entry in row \(i\), column \(j\) has degree at most \(128+w_j-w_i\) for basis weights \(w_i,w_j\). Diagonal similarity with factors \(r_*^{w_i/2}\) bounds the row sums strictly below the envelope \(C_0 r_*^{64}\), excluding roots when the guard vanishes. Otherwise a rational selector \(Y\) is equivalent to a rational eigenvalue. Every eigenvalue is a geometric character value even for a nonreduced fibre. Separation forces the corresponding character fixed by all automorphisms, hence rational. Conversely every rational character gives a selector. The weight differences telescope in each determinant term, giving degree at most \(1+128\cdot128=16{,}385\). The input, nine other base coordinates and this single selector account for the full width.

The companion `check.py` verifies finite examples of the local implications, projective arrangement, difference identities, terminal clearing and weight bounds. The arithmetic existence inputs and geometric height estimates are used as described in the proof.
