# A separating element using the two places above 23

This note gives ceilings **30,977** for the recharted signed-slope construction under the retained Vojta inputs and **63,745** for the fourth-power construction under the retained ordinary-abc inputs. Each uses eleven rational variables. The second ceiling also uses the polynomial chord clearing below. All point and terminal factors refer to the guarded eleven-variable constructions in the companion notes. The new selector is defined and separates at every rational base tuple, including where the guard vanishes.

## Six integral local signs

Write \(K=\mathbf Q(\sqrt2)\), \(D=(3-\sqrt2)^2\), and let \(\alpha=5+\sqrt2\). The rational prime 23 splits in \(K\), and \(N\alpha=23\). At either place \(D\) is a square unit and \(-1\) is a nonsquare in \(\mathbf F_{23}\). Thus on either embedding every rational-base slope \(s\) satisfies
\[
 v_{23}(1+s^2)=2\min(0,v_{23}(s)),\qquad
 v_{23}(b)=2\min(0,v_{23}(s)),\quad b^2=s^4+4D .
\]
For integral \(s\), the second equality uses that \(-4D\) is a nonsquare. The same formula includes \(s=0\). Here and below extend the valuation with \(v_{23}(23)=1\), including in the splitting field. Label the six split points by the two embeddings for each of \(A,H,U\), and put \(\gamma_A=\alpha,\gamma_H=23^2\alpha,\gamma_U=23^4\alpha\). After choosing the ordering of the embeddings, the six valuations of the conjugate coefficients are \(0,1,2,3,4,5\). In the finite coefficient algebra consider
\[
 T_*=\sum_{i=A,H,U}\operatorname{Tr}_{K/\mathbf Q}\bigl(\gamma_i b_i/(1+s_i^2)\bigr),\qquad
 D_*=\prod_{i=A,H,U}\operatorname{Nm}_{K/\mathbf Q}(1+s_i^2).
\]
The trace here sums the two split components of the field-coefficient algebra. All six denominators are nonzero at every rational base tuple. Any two different point characters differ in at least one sign \(b_{i,\sigma}\). In \(T_*\) the difference is a sum of the changed terms multiplied by signed twos. Their valuations are distinct elements of \(\{0,1,2,3,4,5\}\). Therefore its valuation is at most five.

For the ten rational base coordinates \(\xi_j\), set
\[
 V=\max(0,\max_j(-v_{23}(\xi_j))),\qquad E_m=1+\sum_{j=1}^{10}23^j\xi_j^m,\qquad N=D_*E_m .
\]
Take \(m=226\) in the signed chart and \(m=486\) in the ordinary chart. Since \(m>10\), the nonzero terms of \(E_m\) have different valuations modulo \(m\) and \(v(E_m)\le -mV+10\). The six slopes have depths \(d_{i,\sigma}=\max(0,-v(s_{i,\sigma}))\), and \(v(D_*)=-2\sum d_{i,\sigma}\).

The next sections verify \(-v(q)\le mV+2\sum d_{i,\sigma}+C\) for a computable fixed \(C\), uniformly for every geometric terminal character \(q\). In fact all coefficients in the indicated chord and gate operations are 23-integral: the fixed constants \(D,G=1/x(R),2\) are units, and the point coefficient \(F=(b-s^2)/(2D)\) uses the geometric root \(b\) itself. Overall constant scalings if used only affect \(C\). One may take any computable nonnegative bound from the fixed coefficient-operation list. Consequently \(v(q/N)\ge-C-10\). An integer \(k>C+15\) works in
\[
 \Omega=NT_*+23^k q .
\]
This is a polynomial element since every denominator in \(T_*\) divides \(D_*\) in the split coefficient algebra. Distinct point characters now give distinct \(\Omega\) by the unique least valuation in their difference divided by \(N\). Over the same point character the terminal roots are opposite, and every distinct pair also gives distinct \(\Omega\). Zero terminal roots are admitted. The product \(D_*E_m\) never vanishes at a rational base tuple.

## A shorter fourth-power chord clearing

Write \(s=S_H,\ t=S_R,\ F=f(H),\ G=f(R)\), and \(F'=-s^2/D-F\) for the other root of the reciprocal-abscissa equation. Put \(n(F)=2DFG+Ft^2+Gs^2-2=(G-F)^2/(FG)\). From \(FF'=-1/D\) and \((G-F)(G-F')=G(s^2-t^2)/D\), we get
\[
 n(F)n(F')=-(s^2-t^2)^2/D,
 \qquad x(H-R)=-D n(F')/(s-t)^2.
\]
Use \(n_S=st(s+t)+2D(Gs+Ft)\), so \(S_{H-R}=-n_S/(s^2-t^2)\). The product \(n_S n(F')\) is divisible by \(s+t\) in \(K[s,F]/(DF^2+s^2F-1)\). At \(s=-t\) the two distinct possible \(F\) are \(G,-1/(DG)\). In the first case \(n_S=0\), and in the second \(F'=G\) gives \(n(F')=0\). They are distinct since real \(D>0,G^2>0\). Reduction to the monic basis \(1,F\), followed by division of both scalar polynomial coefficients by \(s+t\), is consequently exact. Thus \(y(H-R)=D[n_S n(F')/(s+t)]/(s-t)^3\) with numerator weighted degree at most three (with \(w(s)=1,w(F)=2\)). The denominator \(s-t\) is protected by the earlier squared-slope guard. The new raw component may use the identity
\[
 (X S_{U-A}-S_{H-R})^2x(H-R)
 =X^2S_{U-A}^2x(H-R)-2X S_{U-A}y(H-R)+x(H-R)^2-D .
\]
Writing \(S_{U-A}=n_U/d_U\), a common denominator is \((s-t)^4d_U^2\). The respective ordinary weighted-degree bounds are 12 and 8 for numerator and denominator. Thus the four ordinary cleared factors weigh \(40,44,38,46\), \(N,L\) each weigh at most 168, the shared norm weighs 336, \(J'\) weighs 380, and \(K_0\) weighs 418. Each recharted quartic weighs 76, and the terminal root weighs 494. The local implications and physical gate are unchanged.

## Corner certificate for the valuation majorant

The deterministic standard-library script `check_selector.py` uses only sums and maxima in its computation of the majorant. Normalize \(V=1\) by homogeneity. If \(V=0\), the same calculation with all variable weights zero covers the integral case, up to fixed coefficient constants. Write \(a_+,a_-,h_+,h_-,u_+,u_-\) for the six normalized depths. In the signed chart their upper bounds are \((2,2,1,1,1,1)\), since the eliminated component of \(S_A\) has ordinary degree two. In the ordinary chart all bounds equal one. For each of these slopes the weight of the reciprocal abscissa is at most twice its depth. For a chord whose slope depths are \(s,t\), the numerator/denominator weights for \(f(P-Q),S_{P-Q}\) follow directly from the shortened chord formulas. They are
\[
 (2s+2t,2\max(s,t)),\qquad (s+t+\max(s,t),2\max(s,t)).
\]
For the ordinary four-power error involving the conjugate pair, if the conjugate reference slope has depth \(h\) and \(S_{U-A}\) has numerator and denominator weights \((n,d)\), the polynomial formula above gives \((4h+\max(2d,1+n+d,2+2n),4h+2d)\). The first-slot error uses \(2\max(1+u,h)+2h\) in its numerator. The signed-anchor gate retains both unweighted squared errors.

On each split slot multiply the four cleared test numerators \(N_i\) and denominators \(L_i\), then take norm and trace *across* slots. Their weights are bounded by \(n=\max(wN_++wN_-,wL_++wL_-)\), \(t=\max(wN_++wL_-,wN_-+wL_+)\). For contact weights \((P,Q)=(12,14)\) or \((32,38)\), the gate and terminal weights are
\[
 j=n+\max(P+12,Q),\quad k=\max(Q+j,2P+12+t),\quad
 w_q=\tfrac12\max(2k,P+Q+2j)+\max(2Q,2P+4).
\]
The functions obtained are convex piecewise-linear, because all operations consist of addition, positive scaling and maxima applied initially to affine functions. Subtracting \(2\sum d_{i,\sigma}\) preserves convexity. On each six-dimensional box its maximum is bounded by the largest of the 64 vertex values. The code checks the full list and gives

| Chart | Highest root weight | Highest root weight minus twice the total depth | Degree of \(D_*\) | Degree of \(\Omega\) |
|---|---:|---:|---:|---:|
| Signed-slope quadratic anchor | 242 | 226 | 16 | 242 |
| Fourth powers under ordinary abc | 494 | 486 | 12 | 498 |

For the selector polynomial weight, each term of \(D_*T_*\) replaces one factor \(1+s^2\) by a root of the same ordinary weight. Thus \(D_*T_*\) weighs at most the degree in the fourth column. Applying the real archimedean envelope and guard translation from [the signed anchor](signed_anchor.md) to this \(\Omega\) proves the stated degree bounds \(1+128\cdot242=30,977\) and \(1+128\cdot498=63,745\).
