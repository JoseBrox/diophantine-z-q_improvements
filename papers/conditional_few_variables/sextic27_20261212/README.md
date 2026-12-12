# A 27-variable sextic from nine contact lines

**Theorem, conditional on Alpöge's.** There is an integer polynomial of exact degree six in **27 rational variables including the input** whose first-coordinate projection is precisely the integers. Retain the arithmetic inputs and qualifications of the [41-variable affine proof](../balanced_quartic41_20261212/affine.md), including the [saturated generator](../../../docs/audits/compact_quartics_20261212/saturation.md), [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7) and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2). The explicit assumptions give a terminating coefficient prescription. No defining numerical specialization is asserted. The elliptic construction originated in Gabe Conant's supplied notes with Astra 6.2. The affine comparison and source are the earlier Astra 6.3 research agents' work. The five-witness pole is the common-scale construction of the [33-variable sextic](../integral_centre_33_20261210/README.md).

The new contact lines form three matchings on six points. Their cubic products agree on a reducible conic. Blowing up the six triple points makes two kinds of simple contacts available. The gate uses one component of the conic in its last equation, and the pole block uses the other. The comparison at a triple point can be one power of the prime weaker, because of the contribution of the conic in the height calculation.

## 1. Polynomial

Use \(K=\mathbf Q(\rho),\rho^2=2\), and assign two rational coordinates in the basis \(1,\rho\) to each field variable. Use \(a_0=1+\rho,\ b=4-2\rho,\ \delta=a_0-b^2,\ D=a_0\delta\). The complete list is

|Variables|Rational coordinates|Rational rows|
|---|---:|---:|
|\(X\)|1|0|
|\(B_r,V_r,\ell,p_s,r,g\) over \(K\)|12|6|
|\(F,y,T_c,u\)|4|3|
|\(P_r,R_*,B_0,B_1,L\)|5|5|
|\(U_p,V_p,W_p,p',q'\)|5|3|
|Total|27|17|

Every non-field variable is a rational scalar. Set \(a=r^2+Xg\), a quadratic expression. The three field equations are
\[
 a_0V_r+B_r^2 V_r=B_rV_r(V_r-2b)-\delta B_r,\qquad
 p_s\ell^2=(p_s^2+a)(\ell+r)+p_s a,\qquad
 ga=DX^3 .
\]
At \(X\ne0\), \(a\ne0\) and \(a(a-r^2)=DX^4\), so
\[
                A_*=(a/X^2,ar/X^3)
\]
is a point of \(E:y^2=x^3-Dx\) away from \(O,T_0=(0,0)\), and \(r=XS_{A_*}\), where \(S_Y=y(Y)/x(Y)\) denotes the slope. Write \(A_*=[m]R+\tau\) with \(m\in\mathbf Z,\ 2\tau=O\), and \(R=(a_0,a_0b)\). This holds **even if \(p_s=0\)**.

When \(p_s\ne0\), put \(h=a/p_s,\ s=\ell-h,\ t=p_s-\ell,\ w=(\ell-h-p_s-r)/D\). The polynomial identity
\[
 \begin{split}
 D(h+p_s)w-(s-t)h+t^2
   &=Dw(s-t-Dw)-hp_s+r^2\\
   &=\ell^2-(h+p_s)(\ell+r)-hp_s
 \end{split}
\]
and the second field equation make these expressions zero. In particular \(w(s-t-Dw)=(a-r^2)/D=Xg/D\). Thus the [linear secant](../balanced_quartic41_20261212/secant.md) is recovered with \(a=hp_s,\ z_{\rm old}=Xg/D,\ X_2=X^2\). The chart applies including its tangencies. It gives \(s=XS_U,\ t=XS_V,\ A_*=U-V\), and conversely every canonical nonzero witness gives these new rows by setting \(g=(a-r^2)/X\).

Use a fixed linear isomorphism taking the column \((1,F,y)\) to \((a_c,A_1,A_2)\). The choice is specified in §3. These three entries are affine expressions. Put
\[
 \begin{split}
 \ell_{ij}&=-a_c+jA_1+iA_2,\qquad i=1,2,3,\quad j=5,8,13,\\
 \mathcal A&=A_1A_2,\qquad \mathcal C=\ell_{1,5}\ell_{2,8}\ell_{3,13},\\
 d_2&=-11a_c+103A_1+17A_2,\qquad d_3=-13a_c+89A_1+29A_2.
 \end{split}
\]
For an affine expression \(g\) let \([y]g\) denote its coefficient of \(y\). With the nonzero constants \(a_i'=[y]A_i\), use
\[
 \kappa=\prod_{i,j}[y]\ell_{ij},\qquad k_c=3q\kappa,\qquad
 \eta=\frac{3q\kappa^2}{(a'_1a'_2)^4 a'_1}.
\]
The three source and contact rows are
\[
 \begin{split}
 F&=B+1/q^2+(c_0X+\operatorname{Tr}(\lambda r))^2
             +q^2(c_sX^2+\operatorname{Tr}(\lambda' r^2)),\\
 \mathcal A T_c&=\mathcal C,\qquad
 \mathcal A u=k_c T_c(T_c+d_2)(T_c+d_3).
 \end{split}
\]
The parameters of the first row are fixed in §§3–5. In particular \(q\equiv3\bmod 8,\ q\equiv1\bmod7\) is prime.

Set \(C_0+\rho C_1=\ell-V_r+b,\ J=\operatorname{Tr}(p_s-B_r)\). The five gate rows are
\[
 \begin{split}
 P_r\operatorname{Nm}(B_r)&=1,\qquad
 R_*\operatorname{Nm}(V_r)=(1+u)\operatorname{Nm}(B_r)+u(u-\eta A_1)P_r,\\
 u^2 B_0&=R_*^2+u C_0^2,\qquad
 u(1+u)B_1=uJ^2+C_1^2+uF^2,\\
 uA_1L&=B_0^2+uB_1^2 .
 \end{split}
\]
Finally use the three pole rows
\[
 V_pW_p=A_2^2-7uL^2,\qquad U_p^2-V_p^2=7u(p')^2,\qquad U_p^2-W_p^2=7u(q')^2 .
\]
Every row has degree at most three. Clear each using the least positive common denominator of its rational coefficients and sum the squares. Over the rationals a zero is equivalent to all the equations. Write subscripts 0,1 for the scalar and \(\rho\)-components of field coordinates. The coefficient of \((p_s)_0^4\ell_0^2\) is one. Indeed its only contribution comes from squaring \((p_s)_0^2\ell_0\) in the scalar component of the second field equation, whose coefficients are integers. No row outside that field equation has both variables, and its \(\rho\)-component has no pure term in these two variables. This proves content one and exact degree six. Every variable occurs effectively since the leading coefficient in that variable of a real sum of squares cannot cancel.

## 2. Local comparison at two kinds of primes

The first gate row gives \(B_r\ne0\). Then \(V_r\ne0\) by the reference cubic, since \(\delta\ne0\). The second and third gate rows now exclude \(u=0\) at every input. In the proof define
\[
 A=a_0/B_r,\qquad E_r=\delta/V_r,\qquad
 S=V_r-A-b,\qquad T=-A-b-E_r .
\]
Dividing the cubic by \(B_r V_r\) gives \(A+B_r+E_r+2b=V_r\). Consequently \(B_r=A+S+T\) and we have exactly the [balanced reference](../balanced_quartic41_20261212/balanced.md) with \(AB_r=a_0,\ E_r(S+A+b)=\delta\). Conversely that chart gives both nonzero coordinates and the reference cubic. In particular with \(H,H-R\) the two references and \(f=1/x\),
\[
 D f(H)=AE_r,\quad Df(H-R)=B_rE_r,\qquad
 W'=V_r-b=S+A=B_r-T .
\]

At a prime with \(v(7u)\) odd and \(A_2\ne0\), the pole rows imply
\[
                       v(7u)+2v(L)>2v(A_2),                     \tag{1}
\]
where \(v(0)=+\infty\). Otherwise \(V_pW_p\) has odd valuation \(v(7u)+2v(L)\). In particular neither factor is zero. A difference of squares with unequal valuations has even valuation. Hence the last two rows force \(v(U_p)=v(V_p)=v(W_p)\), a contradiction. This argument requires no division by \(L\).

Assume \(X\ne0\) and work at a good prime with \(F\) integral. Put \(\mu=v_p(u),\ a_i^*=v_p(A_i)\). We will use the two cases
\[
 \begin{array}{c|c|c|c}
 &\mu&(a_1^*,a_2^*)&\sigma_*\\ \hline
 \text{ordinary}&1&(0,0)&1\\
 \text{triple}&-1&(1,0)\text{ or }(0,1)&0 .
 \end{array}
\]
By (1), \(v(L)\ge0\) in the ordinary case and \(v(L)\ge1+a_2^*\) in the triple case. Thus \(v(uA_1L)\ge1\) in both cases. Since \(B_0^2,uB_1^2\) have valuations of opposite parity whenever finite,
\[
                 v(B_0)\ge1,\qquad v(B_1)\ge(1-\mu)/2.
\]
The terms of \(R_*^2+u C_0^2\) also have opposite parities. The third gate row then gives \(2v(R_*)\ge1+2\mu,\ \mu+2v(C_0)\ge1+2\mu\). Subtract \(F^2\) from \((1+u)B_1\), integral in both cases. Opposite parity once more gives
\[
 v(R_*)\ge 2\sigma_*,\qquad v(J)\ge0,\qquad v(C_i)\ge\sigma_* .
\]
Set \(n_B=v(\operatorname{Nm} B_r),\ n_V=v(\operatorname{Nm} V_r)\). At ordinary primes the valuations in the second gate row on the right are \(n_B,1-n_B\), at triple primes they are \(n_B-1,-2-n_B\). Here \(\eta\) is a unit at good primes, and \(A_1\) is integral. They differ in parity in each case. Thus in both cases
\[
                            n_V<-|n_B|.                            \tag{2}
\]
As \(\operatorname{Nm}(a_0)=-1\), the valuations of \(\operatorname{Nm} f(H)\) and \(\operatorname{Nm}f(H-R)\) are \(-n_B-n_V,\ n_B-n_V\), both positive. Each reference must reduce to the identity somewhere over the prime. They cannot do so in the same slot since the fixed step \(R\) is nonformal there. Thus the prime is split. Orient its slots so that \(H\) is formal in slot 1 and \(H-R\) in slot 2, at positive depths \(d_1,d_2\). In the opposite slots they reduce to \(R,-R\) respectively with unit abscissae. From the displayed identities for \(f\) and \(AB_r=a_0\) we obtain
\[
 (v_1(A),v_2(A))=(d_1,-d_2),\quad
 (v_1(B_r),v_2(B_r))=(-d_1,d_2),\quad
 (v_1(E_r),v_2(E_r))=(d_1,d_2).
\]
In slot \(i\), \(W'\) thus has pole depth \(d_i\), and \(W'-S=A\) in the first slot and \(W'+T=B_r\) in the second have positive valuation there.

In particular \(p_s=0\) is impossible whenever even one such good contact exists. It would give \(J=-\operatorname{Tr} B_r\) of valuation \(-d_1<0\), since \(v_2(B_r)=d_2>0\). The contact estimate in §3 ensures existence for sufficiently large \(B\), independently of the secant inversion or the input valuation. From now on at any retained contact we may therefore use \(p_s\ne0\) and the reconstructed pair \(U,V\).

Now let \(n=v_p(X)\ge0\), and assume
\[
                          \left|\tfrac12 v_i f(A_*)\right|\le n       \tag{3}
\]
in each slot. The [four signed-depth cases](../balanced_quartic41_20261212/affine.md) apply separately in each slot using \(d_i\) in place of \(d\). In detail, the difference bound permits at most one of \(U,V\) near \(O\) or \(T_0\) at depth greater than \(n\). If neither is, or the deep point is near \(T_0\), that calculation makes \(s+h\) integral. This is impossible by its agreement with \(W'\) modulo integral elements. The deep point must therefore be formal of depth \(n+d_i\). When it is \(U\), \(h\) has positive valuation and \(s+h\) agrees with \(s\) to positive order. When it is \(V\), \(p_s\) has positive valuation and \(s+h=p_s-t\) agrees with \(-t\) to positive order. The other scaled slope is integral.

If both slots select \(U\), then in slot 1
\[
            p_s-B_r=C_0+\rho C_1+t+A+b+E_r
\]
is integral. In slot 2, \(p_s\) has pole depth \(d_2\) while \(B_r\) has positive valuation. This contradicts integrality of \(J\). If both select \(V\), \(p_s\) has positive valuation in both slots and \(B_r\) has a pole only in the first, again impossible. In the aligned assignment \(v_1(s-S),v_2(t-T)\ge\sigma_*\), and in the reversed assignment \(v_1(t+S),v_2(s+T)\ge\sigma_*\).

For each formal pair \(Y,Z\) of respective depths \(n+d_i,d_i\) we have \(v_i(\xi S_Y-S_Z)\ge\sigma_*\) with \(\xi=\pm X\). Hence \(S_Z/S_Y\equiv\xi\bmod p^{n+d_i+\sigma_*}\). The [formal logarithm calculation](../balanced_quartic41_20261212/affine.md) changes this ratio only to order at least \(n+4d_i\). If the two integer labels are \(j,k\), doubling kills torsion and gives \(k\log_E(Y)=j\log_E(Z)\). Thus \(j\equiv k\xi\bmod p^{n+1+\sigma_*}\). Subtracting the two label comparisons, in either assignment, yields
\[
                      X\equiv m\bmod p^{n+1+\sigma_*}.              \tag{4}
\]
This handles nonunit integral inputs and \(m=0\), and requires no equality between the two depths.

## 3. Nine lines and the weighted contact estimate

On the projective plane with coordinates \([a_c:A_1:A_2]\) take the nine lines \(\ell_{ij}=0\) defined in §1. They join \([i:0:1]\) to \([j:1:0]\). These six vertices are ordinary triple points. An additional triple could involve only a permutation of the second indices attached to the three distinct first indices. The determinants in lexicographic order of those permutations are \(2,-13,11,-13,11,2\), all nonzero. The two other cyclic products satisfy
\[
 \ell_{1,8}\ell_{2,13}\ell_{3,5}=\mathcal C+\mathcal A d_2,\qquad
 \ell_{1,13}\ell_{2,5}\ell_{3,8}=\mathcal C+\mathcal A d_3 .
\]
Since the three matchings exhaust all nine lines, at any solution with \(\mathcal A\ne0\)
\[
                     u=k_c\frac{\prod_{i,j}\ell_{ij}}{\mathcal A^4}. \tag{5}
\]

Blow up the six vertices, and let \(H_0\) be the pullback of a line, \(E_0\) the sum of the exceptionals, and \(D_0\) the reduced inverse image of the nine lines. Then \(D_0\) has simple normal crossings and
\[
 K=-3H_0+E_0,\qquad D_0\sim9H_0-2E_0,\qquad 2K+D_0\sim3H_0.
\]
Apply rational-point truncated Vojta with the big divisor \(H_0\) and error \(\epsilon=1/400\). Outside the projected proper exception, twice its inequality minus the height of \(D_0\) gives total mass at least
\[
                            (3-2\epsilon)\mathcal H-O(1)             \tag{6}
\]
at good primes of total multiplicity exactly one on the reduced inverse image, where \(\mathcal H=h([a_c:A_1:A_2])\). Here and below a prime has mass \(\log p\). Indeed \(2\mathbf1_{j>0}-j\le\mathbf1_{j=1}\). This is the [simple-contact calculation](../simple_contacts_20261212/README.md), with the ordinary blowups specified above.

Choose the projective chart **after** this application. Omit from the projected exception components contained in the nine lines or in \(\mathcal A=0\). Choose a rational linear form \(G\) whose line contains none of the remaining components or isolated exceptional points and misses all intersections of those remaining curves with the nine lines and \(\mathcal A=0\). Also require the line to miss all pairwise intersections of the nine lines and the intersection of the two axes. Choose \(N\) so that its unique common zero with \(G\) lies on none of the nine lines, neither axis and no retained exceptional component. Complete \(G,N\) to a basis \(G,N,Y\) of linear forms. These are finite exclusions in rational parameter spaces. The inverse basis sends \((1,F,y)\) to \((a_c,A_1,A_2)\) as in §1. The conditions give \(\kappa a_1'a_2'\ne0\).

Choose \(q\equiv3\bmod8,\ q\equiv1\bmod7\) sufficiently large and good for this geometry and the carrier. Require all the stated nonintersections to persist modulo \(q\), and all nonzero fixed linear leading coefficients to be units. This is effective by the [geometric procedure](../../../docs/audits/compact_quartics_20261212/effective.md). The source of §4 ensures \(F\ge B\). Take \(B\) above the absolute values of all the finitely many complex \(N/G\) at intersections of distinct contact lines and at any isolated exceptional points on the chart. The possibility \(\mathcal A=0\) would force \(\mathcal C=0\) by the contact equation, hence a vertex, since each contact meets each axis at a vertex. Thus \(\mathcal A\ne0\). The gate forces \(u\ne0\), so (5) excludes every contact line. All omitted components were therefore legitimate exclusions.

The source also gives \(v_q(F)=-k\) for a positive even \(k\). On any putative remaining exceptional component, a primitive projective representative reduces to \(G=0\), where \(N\), both axes and every chord are units in that frame. Thus \(v_q(G)=k\) in the primitive frame. In the affine frame each chord and both \(A_i\) have valuation \(-k\). Formula (5) gives \(\mu=v_q(u)=1-k<0\), odd. The terms of \(J^2+F^2\) cannot cancel at a tie, since \(-1\) is nonsquare at \(q\). Thus this sum has even valuation at most \(-2k\). The term \(C_1^2/u\) has odd valuation if nonzero. Since \(v_q(1+u)=\mu\), we have
\[
 v_q(B_1)\le -2k-\mu=-k-1,\qquad
 v_q(L)\le 2v_q(B_1)-v_q(A_1)\le-k-2 .
\]
Here the last gate equation uses opposite parity once more. This contradicts (1). The argument requires no assumption that \(L\) or \(1+u\) is nonzero away from these local cases.

At good primes discard from (6) every hit of \(G=0\) in the primitive frame. They cost at most \(\mathcal H+O(1)\). Now all affine coordinates, including \(F\), are integral. A simple hit outside the exceptional divisors meets one chord to order one and avoids both axes, giving the ordinary case of §2. At a simple hit of an exceptional divisor the primitive point meets the corresponding vertex to order one, and its blown-up point avoids all strict chord transforms. Thus precisely the three chords through the vertex vanish, each to order one. Just one axis vanishes, say to order \(a\ge1\). If \(a=1\), (5) gives the triple case of §2. Discard \(a\ge2\).

Let \(R_o,R_t\) denote the masses of the two retained kinds. The sum of good multiplicities on the axes in the primitive projective frame is at most \(2\mathcal H+O(1)\). Every retained triple uses at least one unit of this budget. Thus the discarded deeper hits cost at most \(\mathcal H-R_t/2+O(1)\). Combining these bounds gives
\[
 R_o+\tfrac12R_t\ \ge\ (1-2\epsilon)\mathcal H-O(1)
                          \ \ge\ .99h(F)-O(1).                      \tag{7}
\]
The last step uses \(h(N/G)\le\mathcal H+O(1)\). All fixed good-prime exclusions are made before the final choice of the integer \(B\).

## 4. A source with a prescribed even pole

The carrier is \(E:y^2=x^3-Dx\), with \(D=(3-\rho)^2\). For \(X\ne0\) the source is
\[
 F=B+1/q^2+X^2 t_*,\qquad
 t_*=(c_0+\operatorname{Tr}(\lambda S_{A_*}))^2+
                q^2(c_s+\operatorname{Tr}(\lambda' S_{A_*}^2)).    \tag{8}
\]
Choose \(q\) as in §3. Since \(q\equiv3\bmod8\), it is inert in \(K\). Moreover \(7\) is nonsquare modulo \(q\) by reciprocity and \(q\equiv1\bmod7\). The reduction of \(3-\rho\) is a nonsquare in \(\mathbf F_{q^2}\), since its norm is 7. The reduction of \(E\) is therefore the nonsquare quadratic twist over \(\mathbf F_{q^2}\) of \(E_0:y^2=x^3-x\). The \(q\)-Frobenius of \(E_0\) has trace zero, by pairing \(x,-x\) in the character sum since \(-1\) is nonsquare. Its square is \([-q]\) by the Frobenius polynomial. Twisting changes the \(q^2\)-Frobenius to \([q]\), so
\[
                         E(\mathbf F_{q^2})=E[q-1].
\]
The subgroup \(\Gamma\) generated by the reduced \(R\) and \(E[2]\) has size at most \(2(q-1)\), since \(\Gamma/E[2]\) is cyclic of order at most \((q-1)/2\). The nonpolar points of \(\Gamma\) occur in pairs under \(P\mapsto T_0-P\). There is no fixed point since \(q-1\equiv2\bmod4\) and a fixed point would have order four. Translation by \(T_0\) negates \(S\), as does inversion, so the two slopes coincide. Removing \(O,T_0\) leaves at most \(q-2\) distinct finite slope residues.

At a polar reduction of \(A_*\), translate by \(T_0\) if necessary to get a nonzero formal point \(Y\) with the same signed free label \(m\). If \(a_q\) is the order of the reduction of \(R\), then
\[
                    2a_q\log_E(Y)=2m\log_E([a_q]R).
\]
Here \([a_q]R\) is nonzero formal and \(Y\) cannot be nonzero torsion. The formal parameter \(-1/S_Y\) has the same leading residue direction as its logarithm. Thus the unit part of \(S_{A_*}\) has a fixed residue direction up to a nonzero rational residue scalar. Choose \(\lambda\in\mathcal O_K\) so its trace pairing with this direction is nonzero modulo \(q\). This is possible by nondegeneracy. Now choose an integer unit \(c_0\) at \(q\) with \(-c_0\) omitted by the trace against \(\lambda\) of all finite slope residues of \(\Gamma\). The count \(q-2\) suffices for this choice. Choose a totally positive \(\lambda'\in\mathcal O_K\), for example 1. We will take \(c_s\) a positive integer.

At nonpolar reductions, \(c_0+\operatorname{Tr}(\lambda S_{A_*})\) is a unit. At polar depth \(j\ge1\) it has valuation \(-j\). In either case its square strictly dominates the second term of \(t_*\), by the factor \(q^2\). Thus \(t_*\) has even valuation and square leading residue at \(q\). In (8) the term \(X^2t_*\) cannot cancel \(1/q^2\) at a tie since \(-1\) is nonsquare. Hence \(F\) always has an even pole of depth at least two at \(q\). Also \(t_*\ge q^2 c_s\) and \(F\ge B\) over the reals.

## 5. Height and choice of the additive constant

Use the original \(\mathbf Q\)-simple surface \(S_{\rm car}=\operatorname{Res}_{K/\mathbf Q} E\). On its geometric product let \(S_1,S_2\) denote the slopes, and \(D_1,\ldots,D_4\) their four polar fibres over \(O,T_0\). Each pole is simple. Put \(P=2\sum_i D_i\), with height \(S_h=2h(S_1)+2h(S_2)\) up to bounded error. It descends as in the [effective procedure §4](../../../docs/audits/compact_quartics_20261212/effective.md), using the slope morphisms. Blow up the four intersections of distinct polar fibres, with exceptional sum \(E_*\) and strict polar transforms \(D_i'\). The leading homogeneous part of \(t_*\) as a quadratic polynomial in the two finite slope values is
\[
          Q(s_1,s_2)=(\lambda_1s_1+\lambda_2s_2)^2
                  +q^2(\lambda'_1s_1^2+\lambda'_2s_2^2).
\]
It is positive definite over the reals, hence nonsingular, with both diagonal coefficients nonzero.

Choose the positive integer \(c_s\) so that the zero divisor on the finite charts is smooth. Only finitely many values are excluded. Indeed away from critical points of the two slope maps, the two affine-linear first derivatives of the quadratic have at most one common zero in the slope plane. If one slope map is critical, its value is one of finitely many and the other derivative is a linear equation with nonzero leading coefficient, unless the other map too is critical. This leaves only finitely many critical values before adding \(q^2c_s\). At each simultaneous pole, use parameters reciprocal to the two slopes. The initial numerator of \(t_*\) after multiplying by the squared product of the parameters is \(Q(v_0,u_0)\), with two distinct tangent directions off both axes. Hence the strict zero transform \(Z\) is smooth and disjoint from all four strict polar transforms. On the blowup \(\pi:W\to S_{\rm car}\),
\[
 K_W=E_*,\qquad Z\sim\pi^*P-2E_*,\qquad
 \operatorname{div}(t_*)=Z-2\sum_i D'_i-2E_* .
\]

Apply the two rational-point surface inequalities of the [affine proof §4](../balanced_quartic41_20261212/affine.md) with big divisor \(\pi^*P\), reduced boundaries empty and \(Z\), and \(\varepsilon=10^{-6}\). The proper exceptions have finite rational images on the simple surface by the same argument there. The first inequality gives \(h_{E_*}\le\varepsilon S_h+O(1)\). The second gives \(h_Z-N^{(1)}_\Sigma(Z)\le\varepsilon S_h+O(1)\), since \(h_{E_*}\) is bounded below away from its support. Let \(R_{\rm sim}\) count primes where both slope slots are polar, including inert poles. Let \(E^+=\sum_p(v_p(t_*)-1)_+\log p\). Each good simultaneous polar prime contributes to \(h_{E_*}\), and positive valuations are bounded by local \(Z\) heights up to fixed errors. Every good \(Z\)-hit outside \(E_*\) gives a positive valuation. Therefore
\[
 \begin{split}
 R_{\rm sim}+E^+&\le2\varepsilon S_h+O(1),\\
 T_*:=h(t_*)&\ge N^{(1)}_\Sigma(Z)-R_{\rm sim}
                   \ge(1-4\varepsilon)S_h-O(1).                   \tag{9}
 \end{split}
\]
At a good prime where just one slot is polar of depth \(j\), the nonzero diagonal coefficient gives \(v_p(t_*)=-2j\). Therefore at any retained prime with \(n=v_p(X)\ge0\), (8) implies (3) unless both slots are polar. Here the depth of a pole at \(O\) or \(T_0\) is exactly \(\left|\tfrac12 v_i f(A_*)\right|\).

Let \(H_F=h(F),\ V_X=h(X)\). By positive integral translation in \(q^2 F=q^2 B+1+q^2 X^2t_*\) we have \(h(q^2 X^2t_*)\le H_F+2\log q\). Thus \(T_*\le H_F+2V_X+4\log q\). The abscissa in each slot solves \(x^2-S_i^2 x-D=0\). The root bound and the original duplication estimate in [the affine parent](../balanced_quartic41_20261212/two.md) yield \(m^2\le4S_h+O(1)\). At a denominator prime of \(X\) the loss in the baseline contribution of twice its depth to \(h(q^2 X^2t_*)\) is at most \((\max(0,v_p(t_*))+2v_p(q))\log p\). The first unit of loss per prime costs at most \(V_X\), and the rest costs at most \(E^++2\log q\). At infinity \(q^2 X^2t_*\ge X^2\). Hence
\[
                   H_F\ge V_X-E^+-4\log q.                         \tag{10}
\]
At a retained input pole of depth \(j\ge1\), integrality of \(F\) and \(p\ne q\) force \(v_p(t_*)\ge2j\). Its radical cost is paid by \(E^+\).

For \(X\ne m\), write \(X=a_X/b_X\) reduced, \(b_X>0\). Each remaining ordinary prime divides \(a_X-m b_X\) to order at least two by (4), and each remaining triple prime to order at least one. Equation (7) now gives
\[
             .99H_F\le\tfrac12 V_X+E^++R_{\rm sim}
                              +\tfrac12\log(1+|m|)+O(1).             \tag{11}
\]
For effectivity use the [affine proof's procedure](../balanced_quartic41_20261212/affine.md) with the plane and carrier blowups above, allowing the additional fixed-prime and coefficient-height errors. The search for \(\lambda\) computes the formal leading direction to sufficient precision by successive reduction since \([a_q]R\ne O\). Pick first certified data in a fixed enumeration. All geometry and fixed supports precede the choice of \(B\). Choose an integer \(C\ge100\) dominating each additive error in (10), (11) and the derived estimates
\[
 E^++R_{\rm sim}\le .001(H_F+V_X)+C,\qquad m^2\le8(H_F+2V_X)+C.
\]
Then \(V_X\le1.01H_F+3C\) and \(m^2\le25H_F+49C\). Substitution into (11) yields \(.47H_F\le4C+\tfrac12\log(1+|m|)\), impossible at \(H_F\ge100C\) by \(1+|m|\le75(1+H_F)(1+C)\) and \(\log(1+H_F)\le\sqrt{H_F}\). Include in \(C\) also the additive error of (7). Take the least integer \(B\ge2^{202C}\) exceeding the finite bound of §3. This guarantees \(H_F>100C\) and at least one retained contact, as used in §2. Thus every nonzero solution gives \(X=m\in\mathbf Z\). Zero is integral.

## 6. Integer witnesses

For a fixed nonzero integer \(n\), fix \(A_*=[n]R\) on the carrier and hence \(F\) before the packet. On the canonical secant take \(\ell=s+h,\ p_s=h+s+t,\ r=-h-t-Dw,\ g=(a-r^2)/n\). At zero take \(g=0,\ r=1,\ \ell=p_s+1+1/p_s\) with \(p_s\ne0\) to be chosen later. Thus \(a=1\) and the two secant rows hold since \(p_s\ell^2=(p_s^2+1)(\ell+1)+p_s\). The slope \(r=1\) gives the fixed \(F=B+1/q^2+(\operatorname{Tr}\lambda)^2+q^2\operatorname{Tr}\lambda'\), with the same real bound and even pole.

The nine shifts \(\theta_{ij}\) defined by \(\ell_{ij}=([y]\ell_{ij})(y-\theta_{ij})\) are distinct rationals by the avoided intersection values. Neither \(A_i\) vanishes at any shift, since every chord meets each axis at a vertex. Choose \(y=N_0/(D_0' w_0)^2\) with the nine shifted numerators distinct positive primes \(p_{ij}\equiv1\bmod8\), by the [ordered packet](../../../docs/audits/compact_quartics_20261212/README.md) with these nine shifts, adding zero as a dummy shift if needed. Use the same prepared places and exclusions, including all fixed and input-specific supports, the nonzero shift differences, leading coefficients and values of the axes at the shifts. Take all selected primes sufficiently large. The resulting \(y\) can be taken arbitrarily large positively and with arbitrarily deep poles at all prepared finite places.
By (5)
\[
             u=3q\kappa^2\,\frac{\prod_{i,j}(y-\theta_{ij})}{\mathcal A^4}.
\]
Thus \(u>0\) and all nine primes are ordinary contacts, with \(v_p(u)=1\) and both axes units.

Use the [balanced CRT and zero approximation](../balanced_quartic41_20261212/balanced.md) for all nine primes. The depth adjustment applies unchanged since the ratio of the largest to smallest selected prime can again be made less than two. The references have matched depths \(d_1=d_2=d\) there. Thus \(n_B=0,\ n_V=-2d\) and \(v_p(R_*)=2d\). The old \(J\) is integral. Both \(C_i\) have valuation at least \(d\) by the same lifts, since \(W'=A+B_r+b+E_r\) and \(E_r\) has valuation \(d\) in both slots. This applies also at zero by the old weak approximation. It follows that \(v_p(B_0)\ge1,\ v_p(B_1)\ge0,\ v_p(L)\ge0\). All five gate registers are uniquely defined. Since \(F>0,\ u>0\), the \(F^2\) summand gives \(B_1>0\), hence \(L\ne0\).

At every prepared place, including the reals, \(u=\eta a'_1 y+O(1)\) as \(|y|\) tends to infinity by the displayed product. Consequently \(u-\eta A_1=O(1)\) and each \(A_i\) grows proportionally to \(u\). The prescribed regular patches keep \(P_r,J,C_0,C_1,\operatorname{Nm} B_r,1/\operatorname{Nm} V_r\) bounded, since the nonzero reference products give inverses on the chart. Thus \(R_*=O(u),\ B_0=O(1),\ B_1=O(1/u)\) and \(L=O(1/u^2)\) in each of those absolute values. The physical scalar
\[
                       e=7uL^2/A_2^2
\]
is positive and tends to zero there. At the nine selected primes its valuation is positive odd. Its squareclass is \(21q\prod_{i,j} p_{ij}\) since the shifted denominator, \(\kappa^2,\mathcal A^4\) and \(L^2/A_2^2\) are squares. Thus all other nonprepared primes have even valuation. With sufficiently deep preparation its denominator is a square, its dyadic valuation is at least three, its positive squarefree representative is seven modulo eight and \(0<e<1\). Bhargava–Burungale Lemma 2.2 applies.

For clarity, the common-scale lift can be written directly. The criterion supplies rational \(s_0,t_0\) and a square root of
\[
            (1-e)(1-P^2)(1-Q^2),\qquad P=s_0^2/e,\quad Q=t_0^2/e.
\]
Neither \(P\) nor \(Q\) equals \(1\) or \(-1\), because \(e\) is positive and nonsquare. Multiply that square root by \(A_2/((1-P)(1-Q))\) to obtain \(U_p\). Take
\[
 V_p=U_p\frac{1-P}{1+P},\qquad W_p=U_p\frac{1-Q}{1+Q},\qquad
 p'=\frac{2U_p A_2s_0}{7uL(1+P)},\qquad q'=\frac{2U_p A_2t_0}{7uL(1+Q)} .
\]
Direct substitution proves all three pole rows. All divisions here are only in the construction of integer witnesses. This includes the stated zero branch.

## 7. Replay

From the repository root run

```sh
python -B papers/conditional_few_variables/sextic27_20261212/check_sextic27.py
python -B papers/conditional_few_variables/sextic27_20261212/independent27.py
```

The checker expands all 17 rows on three illustrative coefficient fixtures with independent sparse multiplication and 75 modular evaluations. Each expansion has 769 terms and degree-six input coefficient 157. It verifies the secant identities, matching identities and common-scale lift symbolically and checks 20,402 reference, 151,875 ordinary and triple, 328,125 inert and 208,080 signed-depth valuation profiles. Its 24 additional full rational lifts use separate fixtures with a negative value of the parameter called \(q\) and an adjusted additive constant giving \(7u\) a negative square value. These exercise the polynomial, including the zero branch. Their parameters are not asserted to define the integers. Ordered completeness uses the positive nonsquare class proved above.

The Astra 6.3 receiver agent developed the [nine-line contact argument](../sextic29_20261212/README.md) and the projection to the two cubic secant equations. The lead used the coordinate \(g=(a-r^2)/X\) to remove a further scalar while retaining the zero lift. The lead review checked the two secant identities, the order of the argument excluding \(p_s=0\), both types of contact, the exceptional-curve avoidance and the formal comparisons. In particular the first estimate in §3 that guarantees a comparison prime uses the direct point \(A_*\) from §1 and requires no division by \(p_s\). The [separate replay](independent27.py) verifies the new identities, the incidence pattern, every polynomial digest in the [receipt](sextic27_receipt.jsonl) and a further 75 modular evaluations. The [inert residue checks](../sextic29_20261212/residues.py) apply with no change. The defining theorem uses the named external arithmetic and the stated Vojta inequalities.
