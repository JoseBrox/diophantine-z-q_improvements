# A 42-variable quartic through dimension two

**Theorem, conditional on Alpöge's.** There is an integer polynomial of exact degree four in 42 rational variables including the input whose first-coordinate projection is precisely the integers. This construction uses reduced-boundary truncated Vojta only for rational points over \(\mathbf Q\) in dimensions at most two. Under the explicit version the coefficients admit a terminating prescription. No defining specialization has been computed.

Use the assumptions, attribution and arithmetic inputs of the [carrier audit](../../../docs/audits/compact_quartics_20261212/README.md), including the [generator certificate](../../../docs/audits/compact_quartics_20261212/saturation.md), [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7) and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2). The paired elliptic construction comes from Gabe Conant's supplied notes with Astra 6.2 and subsequent project work. The Astra 6.3 source agent supplied this surface proof, using the [balanced criterion](balanced.md) and the [gate checked by the lead](README.md). The assumption is the intended mathematical reading of the Vojta statements in the archive with SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796.

A degree-two isogeny turns the square of a slope into an abscissa. Its square is available in one quadratic row. This gives a fourth-power source in the literal input with a coefficient whose zeros have controlled multiplicities. Only surface estimates are needed.

## 1. Quadratic rows

Write \(K=\mathbf Q(\rho)\), \(\rho^2=2\), \(a_0=1+\rho\), \(b_0=4-2\rho\), \(\delta=a_0-b_0^2\), \(D=a_0\delta=(3-\rho)^2\). The elliptic curve is \(E:y^2=x^3-Dx\), with step \(R=(a_0,a_0b_0)\) and \(T_0=(0,0)\). Use coordinates \(X,X_2\) and the row \(X_2=X^2\). Give each of the nine field variables \(S,T,A,s,t,h,w,a,z\) two rational coordinates in the basis \(1,\rho\). Write
\[
 B_r=A+S+T,\qquad E_r=-A-T-b_0,\qquad p_s=h+s+t.
\]
Use the two reference quadrics and four linear-secant quadrics over \(K\)
\[
 \begin{split}
 AB_r&=a_0,\qquad E_r(S+A+b_0)=\delta,\\
 a&=hp_s,\qquad D(h+p_s)w=(s-t)h-t^2,\\
 z&=w(s-t-Dw),\qquad az=X_2^2 .
 \end{split}
\]
Use the [balanced reference](balanced.md) and its notation \(H,U,V,A_*=U-V\). For \(X\ne0\), \(h,p_s,w,a,z\) are nonzero. Setting \(F_U=hw,F_V=p_sw,d=aw\) gives
\[
 p_sF_U=hF_V=d,\quad D(F_U+F_V)=(s-t)h-t^2,\quad d(s-t)-DF_UF_V=X^4 .
\]
Thus the secant proof in [the audit](../../../docs/audits/compact_quartics_20261212/README.md) applies, including its tangencies and finite zero ordinates. It gives \(s=XS_U,t=XS_V,F_U=X^2/x(U),F_V=X^2/x(V)\) and \(a=X^2x(A_*)\), where \(S_Y=y(Y)/x(Y)\). In particular \(A_*\ne O,T_0\) and \(z=X^2/x(A_*)\). Conversely, on the old secant chart with nonzero \(a=hp_s\), take \(w=F_U/h=F_V/p_s\), \(z=w(s-t-Dw)\). The original difference \(A_*=[m]R+\tau\) has \(m\in\mathbf Z, 2\tau=O\). The label \(m=0\) is allowed in soundness.

Introduce the rational coordinates \(F,D_F,A_c,T_c,Q_c,u\), fixed constants \(c_i=2,3,4\), \(i=1,2,3\), and a rational circle point \((\alpha,\beta)\) with \(\beta\ne0\). The other constants are specified below. Use
\[
 \begin{split}
 qF&=B+8\{cX_2^2+\operatorname{Tr}(\lambda(a-Dz)^2)\},\qquad D_F=1+F^2,\\
 N&=\alpha(D_F-2)+2\beta F,\qquad L_i=T_c-c_iN-c_i^2 D_F,\\
 D_F T_c&=A_c(A_c-N),\qquad D_F Q_c=L_1L_2,\qquad D_F u=5qQ_cL_3 .
 \end{split}                                                     \tag{1}
\]
Here \(N,L_i\) are affine substitutions. In particular with \(M=N/D_F,\ x_c=A_c/D_F\) we have
\[
 u=5qD_FP_6,\quad P_6=\prod_i(x_c+c_i)(x_c-M-c_i),\quad
 1-M^2=\left(\frac{\beta(F^2-1)-2\alpha F}{D_F}\right)^2 .
\]

Define affine expressions \(C_0+\rho C_1=s+h-A-B_r-b_0,\ J=\operatorname{Tr}(p_s-B_r)\). Use nine rational coordinates \(M_r,R_*,P_0,P_1,V_0,V_1,Y,G,T_p\) with the nine rows
\[
 \begin{split}
 uM_r&=\operatorname{Nm}(E_r),\qquad R_*=M_r+\operatorname{Nm}(A)+2\operatorname{Nm}(B_r),\\
 uP_i&=C_i^2\quad(i=0,1),\qquad V_0=P_0+R_*^2,\qquad V_1=P_1+J^2,\\
 Y&=V_1^2,\qquad G=V_0^2+uY+2u^2,\qquad (T_p-u)G=1 .
 \end{split}                                                      \tag{2}
\]
In particular \(E_r\ne0\) forces \(u\ne0\). Finally use the [factored pole block](../../pole_parameters/factored_scale_seven_witnesses_20261211/README.md) with factors \(7u,D_F\) and input \(T_p\). Its seven coordinates \(P',Q',p',q',K',U',V'\) satisfy
\[
 (p')^2=7uP',\qquad(q')^2=7uQ',\qquad U'V'=T_p^2-7uD_F,\qquad
 (D_F+P')U'=(D_F+Q')K',\qquad(D_F-P')V'=(D_F-Q')K'.
\]
Here \(D_F>0\). The pole block implies \(v(T_p)<v(7uD_F)/2\) whenever \(v(7uD_F)\) is odd, at either sign.

There are \(2+18+6+9+7=42\) variables and \(1+12+5+9+5=32\) rational quadratic rows. Clear each row by the least positive common denominator and add their squares. The sole occurrence of \(X\) is in \(X_2-X^2\), so the coefficient of \(X^4\) is one.

## 2. Gate and unit comparison

At a good simple contact \(v_p(u)=1\) and \(D_F\) is a unit. The pole bound gives \(v_p(G)>-1/2\). The two terms in each of \(V_0,V_1\) have valuations of opposite parity when nonzero. The valuations of \(V_0^2,uV_1^2\) also differ in parity and \(2u^2\) is integral. Thus \(R_*,J\) are integral and both \(C_i\) have positive valuation. By [the balanced comparison](balanced.md), for \(X\) a unit and \(A_*\) reducing to neither \(O\) nor \(T_0\) in either slot,
\[
                           X\equiv m\pmod{p^2}.                    \tag{3}
\]
This covers both possible assignments of the slots. No division by a reference label is used.

At the inert prime \(q\equiv5\bmod8\), suppose \(\mu=v_q(u)\) is negative odd. The same parity separations hold. Only \(V_0^2\) can tie \(2u^2\). Such a tie cannot cancel since \(-2\) is nonsquare modulo \(q\). Thus \(v_q(G)\le2\mu<0\), so \(v_q(T_p)=\mu\).

## 3. Rational contact surface and inert exclusion

Apply the [simple-contact calculation](../simple_contacts_20261212/README.md), or equivalently [the effective procedure §3](../../../docs/audits/compact_quartics_20261212/effective.md), with error \(1/400\). This uses the plane itself, the quotient by sign in the double-cover description, blown up at the two parallel triples. With \(H_0\) the pullback of a line, \(E_0\) the exceptional sum and \(D_{\rm red}\sim8H_0-2E_0\) the reduced inverse image of the six contact and two vertical lines, \(K+D_{\rm red}\sim5H_0-E_0\). Apply rational-point Vojta with the big pullback \(H_0\). Twice the inequality minus the height of \(D_{\rm red}\) gives
\[
 2(1-1/400)h([1:M:x_c])\le2N^{(1)}_\Sigma(D_{\rm red})-h_{D_{\rm red}}+O(1).
\]
A positive good-prime summand requires multiplicity exactly one. Remove poles of \(F\) and numerator primes of \(D_F\), of combined cost at most \(3h(F)+O(1)\). The remaining \(M\) is integral and the triple centres are avoided. An \(x_c\)-pole meets both vertical lines and an integral \(x_c\) gives even total vertical depth since \(1-M^2\) is a square. Thus multiplicity one forces a simple contact of (1). The degree-two map \(F\mapsto M\) gives \(h(M)=2h(F)+O(1)\). Off the fixed proper exceptional set, the resulting simple-prime mass is therefore at least
\[
                             .99h(F)-O(1).                         \tag{4}
\]
Only rational points occur. All these estimates precede the choice of \(B\).

Project the exception, discarding branch components. Take closures of its other affine components in \(\mathbf P^1_M\times\mathbf P^1_{x_c}\). Select \((\alpha,\beta)\) with \(\alpha\) avoiding vertical components, isolated points and the finitely many base values at intersections with the six graphs or \(x_c=\infty\). Choose a sufficiently large good \(q\equiv5\bmod8,\ q\equiv1\bmod7\) preserving the avoidance modulo \(q\). As in the effective procedure these choices are finite algebraic tests. We will ensure \(F\ge B/q>2+4/|\beta|\), hence \(M\ne\pm1\), and \(v_q(F)<0\). Then on any putative exception \(M\) reduces to \(\alpha\) and \(P_6\) is a unit. Consequently
\[
 v_q(D_F)=2v_q(F),\qquad \mu=v_q(u)=1+v_q(D_F)<0
\]
is odd. Section 2 yields \(v_q(T_p)=\mu\), so \(v_q(7uD_F/T_p^2)=-1\), forbidden by the pole block. The six other branch lines are already excluded by \(u\ne0\). This proves (4) on every nonzero-input tuple once the source conditions hold.

## 4. A source with controlled zeros

The degree-two isogeny
\[
 \phi:E\longrightarrow E',\qquad (x,y)\longmapsto(x-D/x,y(1+D/x^2)),\qquad
 E':(y')^2=(x')^3+4Dx'
\]
has kernel \(\{O,T_0\}\). Indeed the ordinate squares to \((x-D/x)(x+D/x)^2\), the map extends by properness from the smooth curve, sends the identity to the identity and the pullback of the abscissa has pole divisor \(2O+2T_0\). The same description of the kernel holds away from the fixed bad primes. Write \(R'=\phi(R)\) and \(A'=\phi(A_*)=[m]R'+\phi(\tau)\ne O\). The abelian surface \(S'=\operatorname{Res}_{K/\mathbf Q} E'\) is \(\mathbf Q\)-simple by its isogeny from the audited surface. No saturation assertion about \(R'\) is needed.

For \(X\ne0\) the source reads
\[
 qF=B+G_s,\qquad G_s=8t_*X^4,\qquad
 t_*=c+\operatorname{Tr}(\lambda x'(A')^2).
\]
Choose \(\lambda\) totally positive with \(v_q(\lambda)=2\). Choose its leading unit so that at every nonidentity formal \(A'\) of depth \(j\) the trace has valuation \(2-4j\). To see this is possible, take \(r_q\) the reduction order of \(R'\). At any such formal \(A'\),
\[
 2r_q\log_{E'} A'=2m\log_{E'}([r_q]R').
\]
The right direction is nonzero and the formal parameter has the same leading residue direction as the logarithm. Thus the leading residue of \(x'(A')^2\) is fixed up to a nonzero rational fourth power, by the inverse fourth power of the unit part of the formal parameter of \([r_q]R'\). Prescribe nonzero residue trace against that direction by the nondegenerate pairing. Weak approximation also allows both real weights to lie in \((0,1)\). A nonformal abscissa is integral at \(q\).

Choose an integer \(c\ge1\) prime to \(q\) so that \(-c\) avoids the finite critical values of \(\lambda_1(x'_1)^2+\lambda_2(x'_2)^2\) on the product of the two finite elliptic charts. Each single-variable map has only finitely many critical points, so this is a finite test. Choose \(B\) a positive integer with \(-B/(8c)\) a nonsquare unit mod \(q\), and sufficiently large as below. Then \(t_*\ge c\) over the reals, and either \(t_*\equiv c\bmod q\) or \(v_q(t_*)=2-4j\) for \(j\ge1\). In the second case \(8t_*X^4\) cannot tie \(B\) at \(q\), and in the first case a tie cannot cancel. Therefore \(v_q(F)<0\) and \(F\ge B/q\).

On \(S'\) let \(D_1,D_2\) be the geometric identity fibres and write \(P=2(D_1+D_2)\). With the affine abscissae, \(S_h=h(x'_1)+h(x'_2)\) is a height for \(P\), up to a computable bounded term by the descended Segre system in [the effective procedure §4](../../../docs/audits/compact_quartics_20261212/effective.md). Blow up the single intersection, obtaining \(\pi:W\to S'\) with exceptional divisor \(E_*\) and strict transforms \(D'_i\). The numerator of \(t_*\) in formal parameters \(u_0,v_0\) at the intersection begins with \(\lambda_1 v_0^4+\lambda_2u_0^4\), with four distinct nonzero tangent directions. Away from the intersection, its zero locus misses both identity fibres and is smooth by the choice of \(c\). Thus the strict zero transform \(Z\) is smooth and disjoint from \(D'_1,D'_2\). Over \(\mathbf Q\) we have
\[
 K_W=E_*,\quad Z\sim2\pi^*P-4E_*,\quad
 \operatorname{div}(t_*)=Z-4D'_1-4D'_2-4E_* .
\]
Here the canonical representative uses the pullback of an invariant volume form. All rational points used in this argument avoid the three polar components and \(Z\).

Apply rational-point Vojta on \(W\) with big divisor \(\pi^*P\), first with empty boundary, then with reduced boundary \(Z\), taking \(\epsilon=10^{-6}\). Since \(h_{E_*}\) is bounded below away from its support,
\[
 h_{E_*}\le\epsilon S_h+O(1),\qquad
 h_Z-N^{(1)}_\Sigma(Z)\le\epsilon S_h+O(1).
\]
The projected proper exceptional sets have only finitely many relevant points by simplicity and Mordell–Lang. For the explicit version use [the effective procedure §2](../../../docs/audits/compact_quartics_20261212/effective.md) on \(S'\), which computes a finite list using rational-point Vojta on curves. Absorb those values in the constants.

Define the simultaneous radical \(R_{\rm sim}\) by counting a good rational prime once when both elliptic slots of \(A'\) are polar, including inert poles. Let
\[
 E^+=\sum_p\max(0,v_p(t_*)-1)\log p,\qquad T_*=h(t_*).
\]
All prime masses have logarithmic weights. At each good simultaneous pole the height of \(E_*\) pays at least \(\log p\), including in the inert case by unramified base change. At good primes the positive part of \(v_p(t_*)\) is bounded by the local multiplicity of \(Z\). At the finitely many fixed places use the analogous inequality for Weil functions up to bounded errors, from the displayed divisor identity and effectivity of its polar part. Subtracting the good truncated count gives \(E^+\le h_Z-N^{(1)}_\Sigma(Z)+O(1)\). A good place meeting \(Z\) outside \(E_*\) is a positive valuation of \(t_*\), since the strict poles miss \(Z\). Hence
\[
 \begin{split}
 R_{\rm sim}+E^+&\le2\epsilon S_h+O(1),\\
 T_*&\ge N^{(1)}_\Sigma(Z)-R_{\rm sim}\ge(2-6\epsilon)S_h-O(1).
 \end{split}                                                       \tag{5}
\]
In particular \(S_h\le T_*+O(1)\). All omitted supports and constants here are independent of \(B\).

A single polar slot of depth \(j\) gives \(v_p(t_*)=-4j\) at good primes, because the two weights are fixed units there. Thus if \(X\) is a unit and \(F\) is integral at a retained prime, avoidance of \(O,T_0\) in (3) can fail only at simultaneous poles of \(A'\). This is exactly the role of the isogeny.

## 5. Uniform comparison and a terminating anchor

Let \(H_F=h(F)\) and \(V_X=h(X)\). Since \(G_s>0\) and \(B\) is a positive integer, \(h(G_s)\le h(qF)\le H_F+\log q\) uniformly in \(B\). Thus \(T_*\le H_F+4V_X+\log(8q)\). Also \(m^2\le4S_h+O(1)\). Indeed the original abscissa solves \(x^2-x'x-D=0\), so \(h(x)\le h(x')+O(1)\) by the root bound in each completion. At each finite place \(|x|\le\max(1,|x'|,|D|)\), and a factor two suffices at infinity. Now use the original duplication bound [in §4](../../../docs/audits/compact_quartics_20261212/effective.md).

At a denominator prime of \(X\) of depth \(j\ge1\), the loss in \(h(G_s)\) from \(4j\log p\) is at most \((\max(0,v_p(t_*))+v_p(8))\log p\). The first unit of loss per prime costs at most \(V_X\) and all remaining loss costs at most \(E^++\log 8\). At infinity \(G_s\ge8X^4\). Consequently
\[
                       H_F\ge 3V_X-E^+-\log(8q).                  \tag{6}
\]
At a retained prime where \(F\) is integral and \(X\) has depth \(j\) in the denominator, \(v_p(t_*)\ge4j\), since \(2,q\) are excluded. Such primes cost at most \(E^+\). Numerator primes cost at most \(V_X\). If \(X\ne m\), all remaining primes other than the simultaneous poles cost at most \(\tfrac12(V_X+\log(1+|m|))\), by (3) applied to the nonzero numerator of \(X-m\). Therefore a false comparison implies
\[
           .99H_F\le1.5V_X+E^++R_{\rm sim}
                        +\tfrac12\log(1+|m|)+O(1).                \tag{7}
\]

For a terminating prescription use [the effective procedure §§1–3](../../../docs/audits/compact_quartics_20261212/effective.md) with relative degree one, using the rational plane calculation, \(S'\) in place of its original carrier, and the two calls in (5). The descended Segre system, local metric bounds, root bound, reduction computations and finite exceptional lists there and above suffice for every constant. Choose the first data passing the indicated tests in its enumeration order. Choose an integer \(C\ge100\) dominating each additive error in (4), (6), (7) and the derived estimates
\[
 \begin{split}
 E^++R_{\rm sim}&\le .001(H_F+V_X)+C,\\
 m^2&\le4(H_F+4V_X)+C.
 \end{split}
\]
Round all errors upwards and include every fixed-prime exclusion before choosing \(B\). Then \(V_X\le .34 H_F+C\) by (6), so \(m^2\le10H_F+17C\). Equations (5)–(7) yield
\[
                .47H_F\le4C+\tfrac12\log(1+|m|).
\]
Use \(1+|m|\le28(1+H_F)(1+C)\) and \(\log(1+H_F)\le\sqrt{H_F}\). This is impossible for \(H_F\ge100C\). Choose the least positive \(B\) meeting the nonsquare condition with
\[
                 B\ge q\,2^{202C},\qquad B/q>2+4/|\beta|.
\]
This choice ensures the omitted branch values stay excluded and \(H_F\ge\log(B/q)>100C\). Thus every nonzero rational solution has \(X=m\in\mathbf Z\). The zero input is already integral.

## 6. Ordered lifts including zero

For \(X=n\in\mathbf Z\setminus\{0\}\) take \(A_*=[n]R\), \(a=n^2x(A_*)\) and \(z=n^2/x(A_*)\) before choosing the six primes. At zero take \(a=1,z=w=0\) instead. Then \(F=(B+8\operatorname{Tr}\lambda)/q\) also meets the real lower bound and has a pole at \(q\). In both cases the contact shifts \(-c_i,M+c_i\) are distinct since \(|M|<1\). Choose \(D_0\) clearing the shifts, use \(x_c=N_0/(D_0w_0)^2\) and apply the [ordered packet in the carrier audit](../../../docs/audits/compact_quartics_20261212/README.md) to the six shifts, padding by two distinct dummy shifts if desired. Only the six active primes enter \(P_6\). Include the carrier and input-specific supports, the fixed and shift supports, \(D_F\), and \(2,5,7,q\) in the preparation. Take the primes as large and \(N_0/w_0^2\) as large as required, using sufficiently divisible \(w_0\).

Apply the matched-depth CRT of [balanced.md §§2–3](balanced.md), with the same regular local patches and avoidance. For nonzero \(n\), \(H=[k]R,\ U=[n]H,\ V=[n](H-R)\) give the prescribed \(A_*\), so the linear secant substitution applies. For zero use \(p_s\ne0,\ h=1/p_s,\ s=p_s+1,\ t=-h-1\) and the weak approximation there. This yields \(a=1,\ (s-t)h-t^2=0\), so the identical four field rows hold with \(w=z=X_2=0\). In both cases at each active prime \(v_p(u)=1\) and \(C_i\) have positive valuation while \(J,R_*\) are integral. Hence \(G\) is integral. Globally \(u>0\) since all shifted primes are positive, so \(G>0\) by (2). Thus \(v_p(T_p)=-v_p(G)\le0\) at every active prime, even if \(G\) vanishes modulo that prime.

At the prepared places and over the reals the three affine tests and \(R_*\) stay bounded while \(1/u\) tends to zero. Thus \(G/u^2\to2\) and \(T_p/u\to1\), also at 2 in the 2-adic topology. Consequently \(e=7uD_F/T_p^2\) lies in \((0,1)\) over the reals and has arbitrarily large positive valuation at every prepared prime. At each active prime \(v_p(e)=1+2v_p(G)>0\). Its squareclass is \(35q\prod_i p_i\) over the six active primes, since \(D_F^2\), the total denominator power and \(T_p^2\) are squares. All denominator depths are even and the squarefree representative is 7 modulo 8, since \(q\equiv5\bmod8\) and the selected primes are 1 modulo 8. Bhargava–Burungale Lemma 2.2 and the factored block now give the actual seven rational witnesses exactly as in the carrier audit. This completes the two inclusions, including the zero lift with nonzero \(u\).


## 7. Exact checks

Run the following from the repository root with Python 3.12 and SymPy 1.14.

```sh
python -B papers/conditional_few_variables/balanced_quartic41_20261212/verify42.py
python -B papers/conditional_few_variables/balanced_quartic41_20261212/compact.py
```

The [standalone compiler](verify42.py) and the [independent reconstruction](compact.py) give the same 912 coefficients in each of three illustrative expansions. The first checks 75 modular evaluations and 24 full lifts, half of them at zero. For these lifts alone it replaces the inert prime parameter by 15 and chooses the additive coefficient for a square physical scale. They test all rows on soluble examples. Neither these specializations nor the three expansion fixtures are asserted to meet the defining bounds. The arithmetic proof uses the ordered packet and BB theorem above.
