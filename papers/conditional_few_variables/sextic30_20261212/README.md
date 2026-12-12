# A 30-variable sextic from the affine source

**Theorem, conditional on Alpöge's.** There is an integer polynomial of exact degree six in **30 rational variables including the input** whose first-coordinate projection is precisely the integers. This construction keeps the arithmetic inputs, qualifications and coefficient choices of the [41-variable affine proof](../balanced_quartic41_20261212/affine.md), including the carrier, Sun v5 Theorem 7.1, and Bhargava–Burungale v2 Lemma 2.2. The same terminating prescription applies under the explicit assumptions. No defining numerical specialization is asserted. The elliptic construction originated in Gabe Conant's supplied notes with Astra 6.2. The affine comparison and source are the earlier Astra 6.3 research agents' work. The Astra 6.3 receiver agent developed this cubic projection and gate. The five-witness pole is the common-scale construction of the [33-variable sextic](../integral_centre_33_20261210/README.md).

## 1. Polynomial

Use \(K=\mathbf Q(\rho),\rho^2=2\), and assign two rational coordinates in the basis \(1,\rho\) to each field variable. Use \(a_0=1+\rho,\ b=4-2\rho,\ \delta=a_0-b^2,\ D=a_0\delta\). Let \(B,c,q,\lambda,\alpha,\beta\) be the coefficients of the [affine proof §§1–2](../balanced_quartic41_20261212/affine.md), with \(\alpha^2+\beta^2=1\) and \(q\equiv5\bmod8\). The complete list is

|Variables|Rational coordinates|Rational rows|
|---|---:|---:|
|\(X\)|1|0|
|\(B_r,V_r,s,t,h,w,z\) over \(K\)|14|8|
|\(F,D_F,A_c,T_c,u\)|5|4|
|\(P_r,R_*,B_0,B_1,L\)|5|5|
|\(U_p,V_p,W_p,p',q'\)|5|3|
|Total|30|20|

Every non-field variable is a rational scalar. Use the affine forms \(p_s=h+s+t,\ r=-h-t-Dw\). The four field equations are
\[
 a_0V_r+B_r^2 V_r=B_rV_r(V_r-2b)-\delta B_r,\qquad
 D(h+p_s)w=(s-t)h-t^2,\quad Xz=w(s-t-Dw),\quad hp_sz=X^3.
\]
At \(X\ne0\) the [linear secant](../balanced_quartic41_20261212/secant.md) is recovered with \(a=hp_s,\ z_{\rm old}=Xz,\ X_2=X^2\). Thus the chart applies including its tangencies, and
\[
   r^2=hp_s-DXz=X^2x'(\phi(U-V)).
\]
Here \(\phi(x,y)=(x-D/x,y(1+D/x^2))\), and \(U-V\) has integer free label \(m\).

Use \(c_i=2,3,4\) for \(i=1,2,3\) and substitute
\[
 N=\alpha(D_F-2)+2\beta F,\qquad L_i=T_c-c_iN-c_i^2 D_F .
\]
The four contact rows are
\[
 \begin{split}
 F&=B+1/q+cX^2+\operatorname{Tr}(\lambda r^2),\qquad D_F=1+F^2,\\
 D_F T_c&=A_c(A_c-N),\qquad D_Fu=5qL_1L_2L_3 .
 \end{split}
\]
Putting \(x_c=A_c/D_F,\ M=N/D_F,\ P_6=\prod_i(x_c+c_i)(x_c-M-c_i)\), we get
\[
       u=5qD_F^2P_6 .
\]
In particular our \(u\) is the old \(u\) times \(D_F\). The proof retains the same six shifts, simple primes and physical squareclass. The contact height argument is unchanged.

Set \(C_0+\rho C_1=s+h-V_r+b,\ J=\operatorname{Tr}(p_s-B_r)\). The five gate rows are
\[
 \begin{split}
 P_r\operatorname{Nm}(B_r)&=1,\qquad
 R_*\operatorname{Nm}(V_r)=\operatorname{Nm}(B_r)+uP_r,\\
 u^2 B_0&=R_*^2+u C_0^2,\qquad
 u(1+u)B_1=uJ^2+C_1^2+2uD_F^2,\\
 uL&=B_0^2+uB_1^2 .
 \end{split}
\]
Finally use the three pole rows
\[
 V_pW_p=1-7uL^2,\qquad U_p^2-V_p^2=7u(p')^2,\qquad U_p^2-W_p^2=7u(q')^2 .
\]
Every row has degree at most three. Clear each using the least positive common denominator of its rational coefficients and sum the squares. Over the rationals a zero is equivalent to all the equations. The only cubic pure input term is \(X^3\) in the scalar component of \(hp_sz=X^3\), where all coefficients are integers. Thus the coefficient of \(X^6\) is one, proving content one and exact degree six. Every variable occurs effectively since the leading coefficient in that variable of a real sum of squares cannot cancel.

## 2. Reference recovery and local implications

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
This choice of \(W'\) changes the two affine slope errors from the earlier balanced comparison by \(-E_r\).

At a prime with \(v(7u)\) odd the pole rows imply \(v(7uL^2)>0\), where \(v(0)=+\infty\). Otherwise \(v(7uL^2)\) is negative odd and \(V_pW_p\) has this same odd valuation. In particular neither factor is zero. A difference of squares with unequal valuations has even valuation. Hence the last two rows force \(v(U_p)=v(V_p)=v(W_p)\), a contradiction. This argument requires no division by \(L\).

At a good simple prime we have \(v(u)=1\) and \(D_F\) a unit. Thus \(L\) is integral. Since \(B_0^2/u,B_1^2\) have valuations of opposite parity whenever finite, \(v(B_0)\ge1,\ v(B_1)\ge0\). The terms of \(R_*^2+u C_0^2\) also have opposite parities. The third gate row then gives \(2v(R_*)\ge3,\ 1+2v(C_0)\ge3\). Subtract \(2D_F^2\) from \((1+u)B_1\) and use opposite parity once more. Altogether
\[
           v(R_*)\ge2,\qquad v(J)\ge0,\qquad v(C_i)\ge1 .
\]
Set \(n_B=v(\operatorname{Nm} B_r),\ n_V=v(\operatorname{Nm} V_r)\). In the second gate row \(n_B,1-n_B\) differ in parity. Therefore
\[
           n_V\le\min(n_B,1-n_B)-2<-|n_B|.
\]
As \(\operatorname{Nm}(a_0)=-1\), the valuations of \(\operatorname{Nm} f(H)\) and \(\operatorname{Nm}f(H-R)\) are \(-n_B-n_V,\ n_B-n_V\), both positive. Each reference must reduce to the identity somewhere over the prime. They cannot do so in the same slot since the fixed step \(R\) is nonformal there. Thus the prime is split. Orient its slots so that \(H\) is formal in slot 1 and \(H-R\) in slot 2, at positive depths \(d_1,d_2\). In the opposite slots they reduce to \(R,-R\) respectively with unit abscissae. From the displayed identities for \(f\) and \(AB_r=a_0\) we obtain
\[
 (v_1(A),v_2(A))=(d_1,-d_2),\quad
 (v_1(B_r),v_2(B_r))=(-d_1,d_2),\quad
 (v_1(E_r),v_2(E_r))=(d_1,d_2).
\]
In slot \(i\), \(W'\) thus has pole depth \(d_i\), and \(W'-S=A\) in the first slot and \(W'+T=B_r\) in the second have positive valuation there.

## 3. Comparison and soundness

Assume \(X\ne0\). At a retained simple prime with \(n=v_p(X)\ge0\), discard simultaneous polar slots of \(\phi(U-V)\) as in the [affine comparison §§3–4](../balanced_quartic41_20261212/affine.md). The bound \(\left|\tfrac12v_i f(U-V)\right|\le n\) of that proof applies since the source is unchanged. Its four signed-depth cases apply separately in each slot using \(d_i\) in place of \(d\). In detail, the difference bound permits at most one of \(U,V\) near \(O\) or \((0,0)\) at depth greater than \(n\). If neither is, or the deep point is near \((0,0)\), that calculation makes \(s+h\) integral. This is impossible by its agreement with \(W'\) to positive order. The deep point must therefore be formal of depth \(n+d_i\). When it is \(U\), \(h\) has positive valuation and \(s+h\) agrees with \(s\) to positive order. When it is \(V\), \(p_s\) has positive valuation and \(s+h=p_s-t\) agrees with \(-t\) to positive order. The other scaled slope is integral.

If both slots select \(U\), then in slot 1
\[
            p_s-B_r=C_0+\rho C_1+t+A+b+E_r
\]
is integral. In slot 2, \(p_s\) has pole depth \(d_2\) while \(B_r\) has positive valuation. This contradicts integrality of \(J\). If both select \(V\), \(p_s\) has positive valuation in both slots and \(B_r\) has a pole only in the first, again impossible. Thus the [formal logarithm comparison](../balanced_quartic41_20261212/affine.md) gives \(X\equiv m\bmod p^{n+2}\) in either assignment, since it is separate in the two slots and \(d_i\ge1\). This handles nonunit integral inputs and \(m=0\), and requires no equality between the two depths.

For the exceptional-set exclusion the affine coefficient choices force \(F\) to have a pole at \(q\), and give the same real lower bound. On a putative exceptional component \(P_6\) is a \(q\)-unit. Write \(d=v_q(D_F)=2v_q(F)<0\) and \(\mu=v_q(u)=1+2d<0\), odd. The terms of \(J^2+2D_F^2\) cannot cancel at a tie, since \(-2\) is nonsquare modulo \(q\). Thus this sum has even valuation at most \(2d\). The term \(C_1^2/u\) has odd valuation if nonzero. Since \(v_q(1+u)=\mu\) this gives
\[
              v_q(B_1)\le 2d-\mu=-1,\qquad v_q(L)\le-2 .
\]
The latter inequality uses the opposite parities once more. This contradicts the pole implication. In particular no condition on \(1+u\) anywhere else is needed. The branch exclusions, contact mass, trace height and resulting choice of \(B\) of the affine proof are now unchanged. They imply \(X=m\) for every nonzero solution. Zero is integral.

## 4. Integer completeness

For a fixed nonzero integer \(n\), fix \(U-V=[n]R\) on the carrier and hence \(F\) before the packet. On the canonical secant take \(z=z_{\rm old}/n\). At zero take \(w=z=0\), \(h=1/p_s,\ s=p_s+1,\ t=-h-1\) with \(p_s\ne0\) to be chosen later. The three secant rows hold since \((s-t)h-t^2=hp_s-1=0\). The slope \(r=1\) gives the same fixed \(F=B+1/q+\operatorname{Tr}\lambda\) as in the affine proof.

Use the six ordered shifts, the same prepared places and exclusions including the support of \(D_F\), and the [balanced CRT and zero approximation](../balanced_quartic41_20261212/balanced.md). Then \(u>0\), each active prime has \(v_p(u)=1\), and the references have matched depths \(d_1=d_2=d\) there. Thus \(n_B=0,\ n_V=-2d\) and \(v_p(R_*)=2d\). The old \(J\) is integral. Both \(C_i\) have valuation at least \(d\) by the same lifts, since \(W'=A+B_r+b+E_r\) and \(E_r\) has valuation \(d\) in both slots. This applies also at zero by the old weak approximation. It follows that \(v_p(B_0)\ge1,\ v_p(B_1)\ge0,\ v_p(L)\ge0\). All five gate registers are uniquely defined. Since \(D_F\ge1,\ u>0\), the \(2D_F^2\) summand gives \(B_1>0\), hence \(L>0\).

At every prepared place, including the reals, \(|u|\) tends to infinity since \(D_F\) is fixed. The prescribed regular patches keep \(P_r,J,C_0,C_1,\operatorname{Nm} B_r,1/\operatorname{Nm} V_r\) bounded, since the nonzero reference products give inverses on the chart. Consequently \(R_*=O(u),\ B_0=O(1),\ B_1=O(1/u)\) and \(L=O(1/u)\) in each of those absolute values. The physical scalar
\[
                       e=7uL^2
\]
is positive and tends to zero there. At the six selected primes its valuation is positive odd. Its squareclass is \(35q\prod_i p_i\) since \(D_F^2\), the shifted denominator and \(L^2\) are squares. Thus all other nonprepared primes have even valuation. With sufficiently deep preparation its denominator is a square, its dyadic valuation is at least three, its positive squarefree representative is seven modulo eight and \(0<e<1\). Bhargava–Burungale Lemma 2.2 applies.

For clarity, the common-scale lift can be written directly. The criterion supplies rational \(s_0,t_0\) and a square root of
\[
            (1-e)(1-P^2)(1-Q^2),\qquad P=s_0^2/e,\quad Q=t_0^2/e.
\]
Neither \(P\) nor \(Q\) equals \(1\) or \(-1\), because \(e\) is positive and nonsquare. Divide that square root by \((1-P)(1-Q)\) to obtain \(U_p\). Take
\[
 V_p=U_p\frac{1-P}{1+P},\qquad W_p=U_p\frac{1-Q}{1+Q},\qquad
 p'=\frac{2U_ps_0}{7uL(1+P)},\qquad q'=\frac{2U_pt_0}{7uL(1+Q)} .
\]
Direct substitution proves all three pole rows. All divisions here are only in the construction of integer witnesses. This includes the stated zero branch.

## 5. Replay and review

From the repository root run

```sh
python -B papers/conditional_few_variables/sextic30_20261212/check_sextic30.py
python -B papers/conditional_few_variables/sextic30_20261212/independent.py
```

The checker expands all 20 rows on three illustrative coefficient fixtures with independent sparse multiplication and 75 modular evaluations. Each expansion has 937 terms and input coefficient one in degree six. It verifies the common-scale lift symbolically and checks 10,201 reference, 50,625 simple, 328,125 inert and 208,080 signed-depth valuation profiles. Its 24 additional full rational lifts use separate fixtures with \(q=35,\ M=x_c=0\) and an adjusted additive coefficient giving \(7u\) a negative square value. These exercise the polynomial, including the zero branch. Their parameters are not asserted to define the integers. Ordered completeness uses the positive nonsquare class proved above.


The lead review verified the secant scaling, recovery of the original chart, signs in both assignments, the nonunit comparison with unequal depths, the exceptional prime and the change of pole scale. The earlier product was \(7u_{\rm old}D_F/T_p^2\), so the new product has exactly the same squareclass. The six selected primes are 1 modulo 8, as required in the [ordered packet](../balanced_quartic41_20261212/two.md). The shift from the old comparison to \(W'\) adds \(E_r\) to the old target, so the slope errors with the target subtracted change by \(-E_r\). Nothing depends on \(1+u\ne0\) outside the prepared lifts and the two local tests.

The [independent replay](independent.py) uses the verifier’s separate field arithmetic and a direct expansion of the 20 equations. It compares all three coefficient digests with the [primary receipt](sextic30_receipt.jsonl), runs 75 further modular evaluations and verifies twelve adjusted zero lifts. The [second receipt](independent_sextic30.json) records these checks.
