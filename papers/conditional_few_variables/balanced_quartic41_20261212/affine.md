# An affine source gives 41 variables through dimension two

**Theorem, conditional on Alpöge's.** There is an integer polynomial of exact degree four in **41 rational coordinates including the input** whose first-coordinate projection is precisely \(\mathbf Z\). The construction uses only rational-point truncated Vojta over \(\mathbf Q\) through dimension two. The explicit assumption gives a terminating coefficient prescription. The [42-variable proof](two.md) supplies the common equations and notation. All its assumptions, attribution and arithmetic inputs are retained, including [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7), [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2) and the [saturated generator](../../../docs/audits/compact_quartics_20261212/saturation.md). No numerical defining specialization is claimed.

The saving comes from deleting the source coordinate \(F\). A new comparison works even when the prime divides the input numerator. This compensates for the smaller height of the affine source.

## 1. Polynomial

Use [the 42-variable rows §1](two.md), deleting the scalar \(F\) and its source equation. **Every occurrence of \(F\)** in the other equations now denotes the affine expression
\[
           F=B+1/q+cX_2+\operatorname{Tr}(\lambda(a-Dz)).             \tag{1}
\]
In particular \(D_F=1+F^2\) is one quadratic equation and \(N=\alpha(D_F-2)+2\beta F\) is affine. All the remaining equations, including the gate and the seven pole variables, stay quadratic. This gives
\[
       2+18+5+9+7=41\text{ coordinates},\qquad
       1+12+4+9+5=31\text{ quadratic rows}.
\]
After clearing each row by the least positive common denominator, sum their squares. The coefficient of \(X^4\) is one since the only literal occurrence of \(X\) is in \(X_2-X^2\).

For \(X\ne0\) the secant and isogeny from [two.md §§1,4](two.md) give \(A_*=U-V=[m]R+\tau\ne O,T_0\), \(2\tau=O\), and \(A'=\phi(A_*)\ne O\). Thus
\[
       F=B+1/q+X^2t,\qquad t=c+\operatorname{Tr}(\lambda x'(A')),
       \qquad x'(A')=x(A_*)-D/x(A_*) .
\]
This \(t\) is a rational coefficient in the proof, distinct from the scaled \(V\)-slope in the field rows.

## 2. Compact contact and inert exclusion

Use the blown-up rational plane of [two.md §3](two.md) with the same error \(1/400\). Compute its proper exception before choosing the rotation. As in [the effective procedure §3](../../../docs/audits/compact_quartics_20261212/effective.md), choose the circle point \((\alpha,\beta)\) with \(\beta\ne0\) and \(\alpha\) avoiding the forbidden base values. Choose a large good prime \(q\equiv5\bmod8,\ q\equiv1\bmod7\) preserving the avoidance on that fibre, with good isogeny reduction.

By the formal logarithm argument in [two.md §4](two.md) choose \(\lambda\) of valuation two at \(q\), real embeddings in \((0,1)\), prescribing **nonsquare** normalized leading trace against the formal abscissa direction. Here the abscissa, without a further square, has leading residue a fixed nonzero direction up to a rational square unit. The nondegenerate pairing and weak approximation give the required weight. Take \(c\ge1\) an integer congruent to 1 modulo \(q\) such that \(-c\) avoids the finite critical values of \(\lambda_1 x'_1+\lambda_2 x'_2\) on the finite charts. Select \(B\) a sufficiently large positive integer.

At a nonformal \(A'\), \(v_q(t)=0\). At a formal \(A'\) of depth \(j\ge1\) its trace term has valuation \(2-2j\). If \(j=1\) its nonsquare residue cannot cancel \(c\), since \(-1\) is square at \(q\). Thus \(v_q(t)\) is always even. Consequently \(X^2t\) has even valuation and cannot tie \(B+1/q\). Thus \(F\) always has a pole at \(q\). Over the reals \(x'(A')=S_{A_*}^2\ge0\) at both embeddings, so \(t\ge1\) and \(F\ge B\).

At a putative exceptional point \(M\) reduces to \(\alpha\) and \(P_6\) is a unit. Thus \(v_q(u)=1+v_q(D_F)<0\) is odd. The inert calculation of [two.md §§2–3](two.md) excludes this case.

Take \(B>2+4/|\beta|\). The branch lines are excluded as in [two.md §3](two.md) and the mass of good simple contacts with \(F\) integral and \(D_F\) a unit is at least
\[
                           .99h(F)-O(1).                             \tag{2}
\]
The bounded term is independent of \(B\). Only fixed supports other than the varying additive integer \(B\) are removed.

## 3. Comparison at all integral inputs

Let \(p\) be such a simple contact, \(X\ne0\), \(n=v_p(X)\ge0\). Discard primes with simultaneous polar slots of \(A'\). Then in each slot
\[
                        |\sigma|\le n,\qquad
                        \sigma=\tfrac12 v(f(A_*)).
                                                                    \tag{3}
\]
Indeed a nonzero \(\sigma\) corresponds to reduction to \(O\) or \(T_0\). At that slot \(v(x'(A'))=-2|\sigma|\) by the isogeny formula, since the two terms have unequal valuations. If it is the only polar slot, then \(v_p(t)=-2|\sigma|\). Integrality of \(F\) in (1), with \(q\) a unit and \(B\) integral, forces (3).

The simple gate implies \(v_p(C_i)>0\) and \(R_*,J\) integral. The [balanced reference argument](balanced.md) uses none of the input conditions up to its calculation of reference depths. It gives a split prime with \(H\) formal in slot 1 and \(H-R\) formal in slot 2, both of depth \(d\ge1\). In these slots \(v(A)=(d,-d)\), \(v(B_r)=(-d,d)\) and \(W_0=A+B_r+b_0\) has pole depth \(d\) in each. Also \(v_1(W_0-S),v_2(W_0+T)\ge d\).

Work in one slot. Write \(\beta_Y=\tfrac12v(f(Y))\) for \(Y=U,V\). These are integers by the curve equation. A positive value means depth at \(O\), a negative value means the negative of the depth at \(T_0\) after translation by \(T_0\), and zero means a unit abscissa. Translation by \(T_0\) negates this signed depth by \(x(Y+T_0)=-D/x(Y)\). Write \(s=X S_U,\ t_V=X S_V,\ p_s=h+s+t_V\). The secant identities give
\[
 v(h)=n-\sigma+\beta_U-\beta_V,\qquad
 v(p_s)=n-\sigma-\beta_U+\beta_V,\qquad
 v(hp_s)=2(n-\sigma)\ge0.                                           \tag{4}
\]
If \(\beta_Y\ne0\), its scaled slope has valuation \(n-|\beta_Y|\). Otherwise the scaled slope is integral.

At most one of \(|\beta_U|,|\beta_V|\) exceeds \(n\). Otherwise both points are within the depth-\((n+1)\) formal subgroup of a point in \(\{O,T_0\}\), so their difference is too, contradicting (3). If neither exceeds \(n\), then both scaled slopes are integral, and \(p_s-h=s+t_V\) integral with \(hp_s\) integral implies \(p_s,h\) integral. This is impossible since \(s+h\) agrees with \(W_0\) to positive order and hence has pole depth \(d\).

Suppose \(|\beta_U|>n\), so \(|\beta_V|\le n\). If \(U\) is near \(O\) then \(\sigma=\beta_V\), since adding a formal point of strictly greater depth to \(-V\) preserves the signed depth. If \(U\) is near \(T_0\) then \(\sigma=-\beta_V\) by translation. The same statements apply to \(V\) with the names exchanged. In detail the four cases in (4) are as follows.

* \(\beta_U>n\) gives \(v(h)=n+\beta_U-2\beta_V>0\). Thus \(s+h\) agrees with \(s\) to positive order and \(\beta_U=n+d\).
* \(\beta_U<-n\) gives \(v(p_s)=n-\beta_U+2\beta_V>0\). Then \(s+h=p_s-t_V\) is integral, impossible.
* \(\beta_V>n\) gives \(v(p_s)=n+\beta_V-2\beta_U>0\). Thus \(s+h\) agrees with \(-t_V\) to positive order and \(\beta_V=n+d\).
* \(\beta_V<-n\) gives \(v(h)=n-\beta_V+2\beta_U>0\). Then \(s+h\) is integral, impossible.

In each slot exactly one point is formal of depth \(n+d\). When it is \(U\), \(v(p_s)=-d\) since \(t_V\) is integral. If \(U\) is selected in both slots, \(p_s-B_r=(s+h-W_0)+t_V+A+b_0\) is integral in slot 1 while \(p_s-B_r\) has pole depth \(d\) in slot 2. If \(V\) is selected in both, only the first slot has a pole. Both contradict integrality of \(J=\operatorname{Tr}(p_s-B_r)\). As in [balanced.md](balanced.md) this leaves the aligned comparisons \(v_1(s-S),v_2(t_V-T)>0\) or the reversed comparisons \(v_1(t_V+S),v_2(s+T)>0\).

For a formal pair \(Y,Z\) of depths \(n+d,d\), respectively, \(v(\xi S_Y-S_Z)>0\) for \(\xi=\pm X\) gives
\[
          v(S_Z/S_Y-\xi)\ge n+d+1 .
\]
The formal logarithm equals the parameter \(-1/S\) through relative order at least four at the good primes \(p>5\). The slope ratio has valuation \(n\), so converting the two parameters to logarithms changes the ratio by a term of valuation at least \(n+4d\). Thus \(\log_E(Y)/\log_E(Z)\equiv\xi\bmod p^{n+2}\), including \(n>0\). For integer labels \(j,k'\), doubling to kill torsion gives \(k'\log_E(Y)=j\log_E(Z)\), so \(j\equiv k'\xi\bmod p^2\). Neither \(X\) nor a label was inverted. In the two orders the labels therefore satisfy
\[
 (j_U,j_V)\equiv (kX,(k-1)X)\quad\text{or}\quad (-(k-1)X,-kX)
             \pmod {p^2},
\]
where \(k\) is the label of \(H\). Thus
\[
                          X\equiv m\pmod{p^{n+2}}                   \tag{5}
\]
at **all** retained integral-input primes other than the simultaneous poles.

## 4. Surface estimates and the height margin

Use \(S'=\operatorname{Res}_{K/\mathbf Q}E'\), the geometric identity fibres \(D_1,D_2\), \(P=2(D_1+D_2)\) and \(S_h=h(x'_1)+h(x'_2)\) from [two.md §4](two.md). As there, \(\mathbf Q\)-simplicity follows by isogeny from the original carrier. Blow up the single intersection to obtain \(\pi:W\to S'\) with exceptional divisor \(E_*\). With the present trace the initial form of the numerator is \(\lambda_1 v_0^2+\lambda_2u_0^2\) in the two formal parameters. Its two distinct nonzero tangent directions and the finite critical-value exclusion show that the strict zero transform \(Z\) is smooth and disjoint from both strict polar transforms \(D'_i\). We now have
\[
 K_W=E_*,\qquad Z\sim\pi^*P-2E_*,\qquad
 \operatorname{div}(t)=Z-2D'_1-2D'_2-2E_* .
\]
Apply the same two rational-point surface inequalities, using \(\pi^*P\), reduced boundaries empty and \(Z\), and \(\epsilon=10^{-6}\). As in [two.md §4](two.md), let \(R_{\rm sim}\) count the simultaneous polar radical and \(E^+=\sum_p(v_p(t)-1)_+\log p\). Since positive valuations are bounded by local \(Z\) heights and every good truncated \(Z\)-hit outside \(E_*\) is a positive valuation, the same computation gives
\[
 \begin{split}
 R_{\rm sim}+E^+&\le2\epsilon S_h+O(1),\\
 T_*:=h(t)&\ge N_\Sigma^{(1)}(Z)-R_{\rm sim}
               \ge(1-4\epsilon)S_h-O(1).
 \end{split}                                                       \tag{6}
\]
In particular \(S_h\le2T_*+O(1)\). The proper exceptions have finite rational images on the simple surface as before, and the constants are independent of \(B\).

Put \(H_F=h(F),\ V_X=h(X)\). Since \(qF=qB+1+qX^2t\) and \(qX^2t>0\), \(h(qX^2t)\le H_F+\log q\) by positive integral translation. Thus
\[
 T_*\le H_F+2V_X+2\log q,\qquad
 m^2\le4S_h+O(1)\le8(H_F+2V_X)+O(1)
\]
by the root and duplication bounds of [two.md §5](two.md). At input poles the baseline contribution \(2v_p(\operatorname{den}X)\log p\) to \(h(qX^2t)\) loses at most \((\max(0,v_p(t))+v_p(q))\log p\). The first unit of loss per prime costs at most \(V_X\), and the rest costs at most \(E^++\log q\). At infinity \(qX^2 t\ge X^2\). Hence
\[
                   H_F\ge V_X-E^+-2\log q.                         \tag{7}
\]
At a retained input pole of depth \(j\ge1\), integrality of \(F\) and \(p\ne q\) force \(v_p(t)\ge2j\). Its radical cost is paid by \(E^+\).

For \(X\ne m\), write \(X=a_X/b_X\) reduced, \(b_X>0\). By (5) all remaining simple primes divide the nonzero numerator \(a_X-m b_X\) to order at least two. In particular no separate charge for primes of \(a_X\) occurs. Equation (2) gives
\[
             .99H_F\le\tfrac12 V_X+E^++R_{\rm sim}
                              +\tfrac12\log(1+|m|)+O(1).             \tag{8}
\]
For a terminating prescription take the searches of [two.md §5](two.md) with the choices of §2 here and the two divisor calculations (6). In particular all calls on the contact surface, the two carrier surfaces and their exceptional curves are for rational points over \(\mathbf Q\). Use an integer \(C\ge100\) dominating each additive error in (7), (8) and the derived estimates
\[
 E^++R_{\rm sim}\le .001(H_F+V_X)+C,\qquad m^2\le8(H_F+2V_X)+C.
\]
Then \(.999 V_X\le1.001 H_F+2C\), so \(V_X\le1.01H_F+3C\) and \(m^2\le25H_F+49C\). Substitution into (8) yields
\[
                      .47H_F\le4C+\tfrac12\log(1+|m|).
\]
Since \(1+|m|\le75(1+H_F)(1+C)\) and \(\log(1+H_F)\le\sqrt{H_F}\), this is impossible at \(H_F\ge100C\). Take the least integer \(B\ge2^{202C}\) with \(B>2+4/|\beta|\). This guarantees \(H_F>100C\). Thus every nonzero solution gives \(X=m\in\mathbf Z\).

## 5. Integer witnesses

Use the [ordered compact lifts](two.md) without a preprocessing coordinate. For nonzero \(X=n\in\mathbf Z\), \(F\) in (1) is fixed on the canonical difference \([n]R\) before selecting any shifted prime. At \(X=0\) the same \(a=1,\ z=w=0\) gives \(F=B+1/q+\operatorname{Tr}\lambda\), meeting the real bound and the inert pole condition. The weak approximation for \(p_s\) in [the balanced zero lift](balanced.md) preserves exactly these values. In both cases the contact shifts, balanced CRT, six-prime squareclass, gate preparation and factored pole lift apply verbatim with these fixed values. Every row is unchanged apart from substituting (1) and removing the redundant source row.

## 6. Review and exact reproduction

The affine substitution and the extension to primes dividing the input were developed by the Astra 6.3 source agent using the [balanced receiver](balanced.md). The lead supplied the single inert offset, checked both projections and reproduced the coefficients independently. The [auxiliary audit](nonunit41.md) gives another derivation of the comparison, including the strengthened precision in (5).

Run the following from the repository root with Python 3.12 and SymPy 1.14.

```sh
python -B papers/conditional_few_variables/balanced_quartic41_20261212/verify_affine.py
python -B papers/conditional_few_variables/balanced_quartic41_20261212/affine_replay.py
```

The [direct compiler](verify_affine.py) and the [independent substitution](affine_replay.py) give identical coefficients in each of three test expansions, each with 1,225 monomials. The checks include 208,080 signed-depth cases, 15,000 denominator losses, 9,000 inert profiles, 39,366 gate profiles and 75 modular evaluations. Separate soluble fixtures set the coefficient called q to 15 and adjust the additive constant to force square scale. They verify all 31 rows in 12 zero and 12 nonzero assignments. These fixtures have no role in selecting defining constants or establishing the nonsquare pole lift.
