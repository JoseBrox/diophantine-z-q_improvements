# A 45-variable quartic with Vojta in dimension two

**Conditional theorem.** Retain the rank-one carrier, ordered compatible prime packet and Bhargava–Burungale rational-realization inputs of the [dimension-two 46-variable construction](../dimension_two_contact_20261211/binary_norm_guard_46.md). Assume bounded-degree fixed-field Vojta for varieties of dimension at most two, in the ordinary and reduced-boundary forms used by that construction. Then there is a polynomial of exact degree four with integer coefficients, in **45 total rational variables including the input**, whose rational input projection is \(\mathbb Z\).

The coefficient choice is qualitative. The improvement is relative to the 46-variable surface-Vojta construction, not to the quartics using higher-dimensional Vojta. The point, pole and source estimates used below are those of the cited construction; the contacts and the exceptional-set guard are replaced. No new simultaneous prime theorem is assumed proved by the contact calculation.

## 1. Carrier and input

Write \(K=\mathbb Q(\sqrt2)\), \(D=(3-\sqrt2)^2\), \(E:y^2=x^3-Dx\), and use the retained generator \(R=(1+\sqrt2,2\sqrt2)\). The retained chart recovers \(H,H-R,J_{\rm num},J_{\rm num}-A_0\), with \(A_0=[m]R\) modulo the finite torsion and \(m\in\mathbb Z\). Use its unchanged quadratic equations and the unchanged projective BB pole. The old literal input in those equations is now
\[
                        Y=1+qX^2,
\]
where \(q\) will be chosen below. Add this one quadratic row. For rational \(X\), \(Y\in\mathbb Z\) if and only if \(X\in\mathbb Z\): a denominator prime of \(X\) gives negative valuation to \(qX^2\), including at \(q\) where that valuation is \(1+2v_q(X)<0\). Also \(Y>0\) always, \(v_q(Y)\le0\), and \(Y\equiv1\bmod q\) whenever it is integral at \(q\). In particular even \(X=0\) is covered by the ordinary nonzero chart, with canonical \(Y=1\).

The retained trace is \(t_\lambda=\operatorname{Tr}_{K/\mathbb Q}(\lambda x(A_0))\) for an eventually fixed \(\lambda\) whose two real embeddings lie in \((0,1)\). Its scaled value \(Y^2t_\lambda\) is the existing quadratic expression in the physical point coordinates. Replace the eighth-power source by
\[
           M=B+8\bigl(Y^4+(t_\lambda+6)Y^2\bigr), \qquad
           (U-b_0)M=\kappa.                                    \tag{1}
\]
The term \(Y^4\) is the square of the old stored \(Y^2\); thus both rows of (1) are quadratic and there is no fourth-power register. The real trace bound gives \(t_\lambda+6\ge0\), so \(M\ge B>0\).

## 2. Five split contacts and usable mass

Fix \(P(U)=U^2+U+1\) and \(r(U)=2P(U)+5\). On the affine chart of \(\mathbb F_2\), with fibre coordinate \(A\), let
\[
      P_0(A,U)=(A^2-P(U)^2)(A^2-(P(U)+1)^2)(A-r(U)).
\]
For the height argument only, use the fixed double cover with squareclass \((U-1)(U-2)P_0(A,U)\); the actual receiver will use \(P_0\). Write \(H=S_\infty+2f\), where \(S_\infty\) is the negative section and \(f\) a fibre class. The five graphs have class \(H\), the odd \(A\)-degree gives branch \(S_\infty\), and the fixed twists add branch at \(U=1,2\). There is no branch at the generic point of \(U=\infty\): all five factors have even pole order two there, and the two vertical twists contribute an even total pole order. The reduced branch divisor is \(5H+S_\infty+2f=6H\). Thus the canonical class of the double cover is the pullback of \(H\), as \(K_{\mathbb F_2}=-2H\).

The resolution is crepant. Among the first four graphs the only finite base values for intersections satisfy \(P=0,-1,-1/2\); the fifth has value \(5,3,4\) respectively, distinct from every colliding ordinate. It cannot form another triple. The vertical twists at \(1,2\) meet mutually distinct finite roots and the infinity section transversely. At \(U=\infty\), in the coordinate \(A/U^2\), the first four form two pairs of tangency order two, with leading values \(+1,-1\), and the fifth has leading value \(2\). Nothing there meets \(S_\infty\). All singularities of the double cover are thus of the form \(xy=s^{2j}\). On a smooth resolution the canonical height is \(h_H=h([1:U:U^2:A])+O(1)\), up to a bounded term, and the big pullback of \(H\) controls an ample height off fixed proper support. The bounded-degree empty-boundary Vojta inequality therefore gives
\[
   \sum_{v_p((U-1)(U-2)P_0)\ {\rm odd}}\log p
             \ \ge (2-\eta)h_H-O(1)                              \tag{2}
\]
off a fixed proper projected exceptional set \(E_{\rm exc}\). The quadratic field discriminant on a lift contributes at most half the odd prime mass, plus a bounded term.

The physical contact block uses four coordinates \(A,L,T,Q\) and the existing receiver scalar \(u\):
\[
 L=U^2,\quad T=A^2-P(P+1),\quad Q=T^2-A^2,\quad
                       u=5q\,Q(A-r).
\]
Here \(P=L+U+1\), \(r=2P+5\) are affine expressions in stored coordinates. These are quadratic rows and \(u=5q P_0(A,U)\) exactly. Outside fixed primes discard poles of \(U\), the two sets \(v_p(U-1)>0,\ v_p(U-2)>0\) with \(U\) integral, and poles of \(A\) where \(U\) is integral. The first three charges total at most \(3h(U)+O(1)\). The last local points meet \(S_\infty\), so their charge is at most \(h_{S_\infty}+O(1)=h_H-2h(U)+O(1)\). On the other primes \(P_0\) is integral and every odd depth is positive; off the support of \(5q\) the twist has even valuation. Since \(h_H\ge2h(U)-O(1)\), the usable prime mass is at least
\[
               (1-2\eta)h(U)-O(1)
                   =(1-2\eta)h(M)-O(1).                        \tag{3}
\]
Set \(\eta\) before choosing the local guard.

## 3. Exclude the exceptional set using the receiver at one inert prime

Choose a positive integer base value \(b_0\) after \(E_{\rm exc}\) has been fixed. Omit from \(E_{\rm exc}\) any full contact graph or the negative section: on the chart such points are either absent or have \(u=0\), excluded below. Choose \(b_0\) off the finitely many remaining intersections with these branch graphs and \(S_\infty\), and away from the finite bad fibres of the contact cover and the vertical exceptional components. At all sufficiently large good primes, the resulting exceptional fibre can therefore meet only finite residues \(A\) distinct from every contact root. If necessary add the projections of isolated bad points to the omitted finite base list.

Choose such a large prime \(q\) with \(q\equiv5\bmod8,\ q\equiv1\bmod7\), possible by Dirichlet, and set \(\kappa=q\). The prime is inert in \(K\), and both \(-1\) and \(7\) are squares in its rational residue field. Every nonzero abscissa of a carrier point is a square in \(K_q\). To check this, the first Kummer coordinate \(x\) on \(E(K)/2E(K)\) has image generated by \(1+\sqrt2,\ 3-\sqrt2,\ -1\), from \(R\) and the two-torsion (at \(x=0\) its value is the class of \(-D\)). These three classes are independent by the two real signs and the remaining norm \(7\), and the rank-one group with full two-torsion has \(|E(K)/2E(K)|=8\). The three local units have norms \(-1,7,1\), respectively. A unit of the unramified quadratic local extension is a square precisely when its residue norm is square. Thus the assertion holds for every point used in the chart.

Choose the inert-\(q\) trace weight so negative trace depths are even and have a fixed leading residue whose negative is nonsquare. More explicitly let \(r_q\) be the order of the reduction of \(R\), and put \(c_q=v_q(z_E([r_q]R))-v_q(r_q)\), where \(z_E=-x/y\) is the formal parameter. At a nonidentity formal \(A_0\), multiplication by the fixed torsion exponent (a \(q\)-unit) and formal logarithms express its depth as \(c_q+v_q(m)\); its leading formal direction differs from a fixed direction by a rational unit. No assumption \(q\nmid r_q\) is needed. Give \(\lambda\) inert-place depth \(2c_q+2h_0>0\) for sufficiently large fixed \(h_0\), and choose its leading residue by the nondegenerate residue trace pairing so the leading trace is nonzero and its negative nonsquare. Then on formal points \(t_\lambda\) has depth \(2h_0-2v_q(m)\) with that leading squareclass; on nonformal points the trace is strictly positive in valuation. Weak approximation also gives the stated real bounds on \(\lambda\).

Take \(B\) with \(-(B+56)/8\) a nonzero square modulo \(q\), then make it as large as needed in its fixed congruence classes. If \(Y\) has a pole, a tie of \(Y^4\) with \(t_\lambda Y^2\) cannot cancel, since the negative trace leading unit is nonsquare. If \(Y\) is integral, it reduces to \(1\), and a possible unit trace cannot cancel the chosen constant; a trace pole makes \(M\) a pole. Thus \(v_q(M)\le0\) and \(U\equiv b_0\pmod q\) on every candidate. For canonical points \(m=Y\), \(Y\equiv1\pmod q\), so the trace has positive valuation and \(M\) is a unit.

Modify only the coefficients of the two reciprocal terms in the pinned paired receiver. Use \(\omega=2+\sqrt2\), a unit above \(3\) with nonsquare residue at \(q\): its norm is \(2\), a nonsquare modulo \(q\equiv5\bmod8\). In the notation of the [odd/even core](../odd_even_receiver43_20261211/README.md), replace \(L_{\rm rec}=J_{\rm rec}+P_{\rm rec}^2\) by \(L_{\rm rec}=\omega J_{\rm rec}+P_{\rm rec}^2\), and \(3\overline{K'}\) in its last detector row by \(3\omega\overline{K'}\). The rows are still quadratic. The old \(u=0\) obstruction at \(3\) remains because \(\omega\) is a unit there. Away from the fixed coefficient support, the unit-input valuation proof is unchanged: the non-cancellation in that proof follows from strict valuation inequalities. At \(q\), with \(v_q(u)=\mu>0\) odd, a tie in either same-parity pair cannot cancel: the quotient of the two leading terms is a square divided by \(\omega\), hence nonsquare, and \(-1\) is square in the residue field. In the even pair the additional factor \(3\) is also a residue square because it comes from the rational residue field. Thus no negative minimum cancels at \(q\), even if \(Y\) is nonunit.

The unchanged norm and pole equations now force the usual passing-slot inequalities also at \(q\): the negative minima cannot cancel, and the BB odd-depth argument requires a slot of \(W\) with valuation \(>-\mu/2\). In particular it forces positive valuation of the differences \(C=s-S_H\), \(\bar I=\overline{t-S_{H-R}}\), and \(v_q(J_{\rm rec})>\mu/2,\ v_q(\overline{K'})>3\mu/2\). At the inert place the conjugate slot has the same valuation. For either pair put \(n=-v_q(Y)\ge0\). If its reference point \(H_*\) is nonformal with integral slope, positive difference forces the numerator slope to have valuation at least \(n\), so its abscissa is a unit and the reciprocal product \(Y^2f(H_*)f(J_*)\) has valuation at most zero. If \(H_*\) is nonformal with slope valuation \(-a<0\), it reduces near \(x=0\), so \(v(f(H_*))=-2a\). Positive difference then forces numerator slope depth \(n-a\), which gives \(v(f(J_*))\le2\max(a-n,0)\), from the good Weierstrass equation. Again the product has valuation at most \(-2n-2a+2\max(a-n,0)\le0\). Thus both reference points would be formal. This is impossible at good \(q\) since their difference is \(R\), which is not formal there. We conclude that no candidate can have \(v_q(u)>0\) odd.

If a point were in \(E_{\rm exc}\), its reduction over \(U=b_0\) would be a finite noncontact residue, so \(P_0(A,U)\) would be a \(q\)-unit and \(u=5qP_0\) would have depth one. The contradiction just proved removes the exceptional set without a norm witness.

## 4. Source height and comparison

Use the [weighted trace estimates](../dimension_two_contact_20261211/weighted_trace_47.md), valid for the fixed positive real weights and their finite support. In particular \(m^2\ll 1+h(t_\lambda)\), and if \(f_p=v_p(\operatorname{den}t_\lambda)\) then
\[
          \sum_{f_p\ge3}(f_p-2)\log p
                      \le3\varepsilon h(t_\lambda)+O(1).
\]
For \(S=Y^4+(t_\lambda+6)Y^2\), cancellation at a denominator prime of \(Y\) of depth \(d\) requires \(f_p=2d\). There is none at \(q\) by the choice of weight. At every other denominator prime \(d\) is even and at least two by preprocessing. The loss of the denominator needed for \(4h(Y)\) is at most \(4d\log p\le4(f_p-2)\log p\). Since \(S\ge Y^4\) over the reals, and \(h(t_\lambda)\le h(S)+4h(Y)+O(1)\) from division by \(Y^2\), it follows that
\[
 h(Y)\le\frac{1+12\varepsilon}{4-48\varepsilon}\,h(M)+O(1),
 \qquad \log(1+|m|)\ll \log(2+h(M)).
\]
Here \(M=B+8S\ge B\), so \(h(M)\ge h(S)-O(1)\) uniformly over positive choices of \(B\). For a false \(Y\ne m\), at the retained unit-\(Y\) primes the old local test gives \(v_p(Y-m)\ge2\), hence mass at most \(\tfrac12 h(Y-m)\). Charging both numerator and denominator primes of \(Y\) costs at most \(2h(Y)\). The total is at most \(\tfrac52 h(Y)+O(\log(2+h(M)))\), strictly below (3) for small fixed \(\varepsilon,\eta\) and sufficiently large \(B\). Thus \(Y=m\) and \(X\) is integral.

## 5. Ordered completeness and compilation

For an integer \(X\), take the old canonical carrier at the positive integer \(Y=1+qX^2\). With \(B\) sufficiently large the real \(U\) stays near \(b_0\) and avoids the finitely many degenerate fibres; the five contact roots are fixed and distinct before selecting primes. Use the same-leading packet \(A=N/(Dw)^2\) with the five forms \(N-D^2 r_i(U)w^2\), \(D\) clearing the shifts, and all the retained compatibility, order avoidance and compact real/local preparations. Here \(r_i\) range over \(\pm P,\pm(P+1),r\). Enlarge the permitted finite input-specific exclusions by the support of the fixed roots, their differences and the new coefficients; prepare \(D\) deeply at \(q,5,2,7\) along with the old places. The exact squareclass of \(u\) is \(5q\prod_i p_i\), and each selected \(p_i\) has depth one. This uses exactly the retained simultaneous supplier for these same-leading forms, not an unrestricted claim about primes for general polynomials.

At the selected good primes the coefficient changes are units; the canonical passing slot works exactly as before. At prepared places, including \(q,5\), let \(A\) tend to infinity locally with the reference points in the retained safe neighbourhoods. Then \(c=1/u\) is small and the physical pole input is nonnegative in depth; the odd factors at \(q,5\) are positive in depth there. Over the reals \(A\to+\infty\) makes that scalar positive and small. Its valuation at \(2\) is sufficiently deep and its squarefree class is \(7\bmod8\), since \(5q\equiv1\pmod8\) and the selected prime norms are \(1\bmod8\). The [Bhargava–Burungale pole criterion](https://arxiv.org/html/2611.16130v2#S2) then supplies the old projective witnesses on the actual scalar. The choice of \(\omega\) requires no new relation between the two point indices.

In total retain 38 core variables (counting the original input position now occupied by the external \(X\), and the stored square now equal to \(Y^2\)), add \(Y,M,U\), and add \(A,L,T,Q\), giving \(38+3+4=45\). Equivalently replace the old literal input by \(Y\) and add a single new external input \(X\). All displayed and retained residuals are quadratic. Their sum of squares after clearing fixed coefficients has exact degree four: the literal \(X\) occurs only in \(Y-1-qX^2\), whose square has a nonzero \(X^4\) coefficient. No separate zero-input branch or binary norm witness is used.

## 6. Residual ledger and exact checks

For clarity, the complete replacement ledger can be stated without coefficient expansion. Put \(\rho^2=2,\ a=1+\rho,\ b=4-2\rho,\ \delta=a-b^2,\ D=a\delta\). The nine point field coordinates are \(S,T_r,A_c,s,t,Y_c,Z_c,h,d\). Define the affine expressions
\[
 B_r=A_c+S+T_r,\quad E_r=-A_c-T_r-b,\quad V_r=S+A_c+b,\quad
 p=h+s+t,\quad C=s-S,\quad I=t-T_r.
\]
Write \(Y_2\) for the stored squared input to the core. The six quadratic point equations, each split into two rational rows, are
\[
 A_c B_r=a,\quad E_r V_r=\delta,\quad A_c d=pY_c,\quad
 B_r d=hZ_c,\quad \delta(B_rY_c+A_c Z_c)=(s-t)h-t^2,\quad
 Y_2^2=d(s-t)-\delta Y_cZ_c.
\]
The four detector field coordinates \(L_r,P_r,Q_r,W_s\) satisfy
\[
 uP_r=C^2,\quad uQ_r=\bar I^{\,2},\quad
 L_r=\omega E_rY_c/D+P_r^2,\quad
 uW_s=u^2+uL_r+3\omega\overline{E_rZ_c/D}+Q_r^2.
\]
The seven remaining inherited rational rows, with \(D_s,T_p,P_0',Q_0',p_0,q_0,L_0,U_0,V_0\) the norm and pole coordinates, are
\[
\begin{gathered}
 D_s\operatorname{Tr}W_s=\operatorname{Nm}(W_s-u),\qquad
 (T_p-u)(u+D_s)=u,\\
 p_0^2=7uP_0',\quad q_0^2=7uQ_0',\quad L_0=1-P_0'Q_0',\qquad
 U_0V_0=T_p^2-7u,\qquad
 (L_0+P_0'-Q_0')U_0=(L_0-P_0'+Q_0')V_0 .
\end{gathered}
\]
The four source rows are
\[
 Y=1+qX^2,\quad Y_2=Y^2,\quad
 M=B+8\bigl(Y_2^2+\operatorname{Tr}(\lambda hp)+6Y_2\bigr),\quad
 (U-b_0)M=\kappa .
\]
Together with the four contact rows this is \(12+8+7+4+4=35\) quadratic residuals. The polynomial is the sum of their squared, fixed-denominator-cleared forms. The check in [\(\texttt{check.mjs}\)](check.mjs) verifies the new symbolic contact identity, the field constants, the inert-prime squareclass example and the row/variable census. Run it with `node papers/conditional_few_variables/inert_guard_dimension_two_45_20261211/check.mjs` from the repository. Three exact illustrative fixtures have 45 coordinates, 35 residuals, degree four and 1,066 expanded monomials each; both expansion paths agree. These coefficients test the algebra, not the Vojta or packet choices.
