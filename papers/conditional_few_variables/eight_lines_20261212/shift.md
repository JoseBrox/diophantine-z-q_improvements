# A cubic reference multiplier and degree at most 12,545

**Conditional on Alpöge's.** The [rescaled construction](scaled.md) defines the integers in eleven variables with degree at most **12,545** after changing the denominator of just one translated point. This works under the same qualitative and explicit rational-point Vojta assumptions in dimensions at most two with the same arithmetic inputs. The linear forms in the contact plane, the scalar before clearing, and the number of point characters are unchanged.

## One multiplier for three translated values

Use the notation of [the original proof](README.md) §6 and the [homogeneous chart](homogeneous.md). Work over \(K\), writing
\[
 s=s_H,\quad b=2Df_H+s^2,\quad t_0=s_R,\quad b_0=2Df_R+t_0^2.
\]
Thus \(b^2=s^4+4D\), \(b_0^2=t_0^4+4D\), and \(t_0b_0\ne0\) by the displayed point \(R\) and positivity of \(D\). Put
\[
 \beta=\frac{4D-t_0^4}{2b_0t_0^3},\qquad
 \alpha=-b_0/t_0-\beta t_0^2,\qquad
 g_H=b+\alpha s+\beta s^3 .
\]
This choice makes \(g_H\) vanish to order at least two at each of \((s,b)=(t_0,b_0),(-t_0,-b_0)\), since \(db/ds=2s^3/b\) there. Write
\[
 I=-s b_0-bt_0,\qquad C=(b b_0-s^2t_0^2-4D)/(2D),\qquad
 \delta=s^2-t_0^2 .
\]
These are the two old chord numerators and the slope denominator. In the monic point algebra reduce the numerators of
\[
 g_s=\frac{g_H I}{\delta},\qquad
 g_{ss}=\frac{g_H I^2}{\delta^2},\qquad
 g_f=\frac{g_H C}{(s+t_0)^2}
\]
by \(b^2=s^4+4D\) and divide their coefficients in \(K[s]\) by the indicated denominators.

These divisions are exact. At the two remaining points over \(s=\pm t_0\) the function \(I\) vanishes. At the remaining point over \(s=-t_0\), namely \((-t_0,b_0)\), both \(C\) and its first derivative vanish. These facts and the double zeros of \(g_H\) give the prescribed divisibilities on both sheets. The sheets separate modulo the first and second powers of \(s\mp t_0\) since \(2b_0\ne0\), so the coefficient divisions are valid. With weights one on \(s\) and two on \(b\), all four polynomials have weight at most three. On \(\delta\ne0\) their ratios to \(g_H\) give precisely \(1,s_{H-R},s_{H-R}^2,f_{H-R}\) whenever \(g_H\ne0\).

Multiply the old base guard by
\[
 \operatorname{Nm}_{K/\mathbf Q}
       ((\alpha s+\beta s^3)^2-s^4-4D).
\]
The inner expression is the product over both point signs, has constant term \(-4D\), and has degree at most six. The enlarged guard has degree at most \(29+12=41\). It excludes every zero of \(g_H\) at either embedding. For ordered witnesses it removes only a finite list of slopes on \(H=[h]R\). Each has finite fibre, so exclude these indices in the original choice of regular patches and of the initial index, before prescribing the prime packet. At a finite completion the same initial algebraic choice works. At the real places the projected component contains a circle as before, and removal of finitely many values in each projection leaves regular open patches. This does not change the selection of the fixed parameters.

## Clearing and signed depths

Keep \(L_1,N_1\) and the formulas for \(B_{U,\pm},C_U,I_U\) of the homogeneous chart. Let \(B_U=B_{U,+}B_{U,-}\). Replace the second pair by
\[
 \begin{aligned}
 L_2&=Q^2g_H B_U^2,\\
 N_2&=L_2+P_0^2g_f C_U B_{U,-}^2\\
    &\hspace{12mm}+P_0Q
      (X^2 I_U^2 g_H-2X I_U B_U g_s+B_U^2g_{ss}).
 \end{aligned}
\]
The chord identities give \(N_2/L_2=W_2\) wherever the enlarged guard is nonzero and \(X\ne0\). In particular all comparisons, the inert norm argument and the BB preparation of the rescaled proof apply to the very same rational functions. Take
\[
 L_*=L_1\overline{L_2},\quad
 A_0=L_*-N_1\overline{N_2},\quad
 D_*=P_0 L_*/Q.
\]
Use \(J,K_*\) and the balanced terminal equation of the rescaled proof with these polynomials. Cancellation in \(D_*\) is polynomial since \(Q^4\mid L_*\). The nonvanishing needed for both directions follows from the guard and the proof at the inert prime.

The respective weights of \(L_2,N_2-L_2\) are at most \(31,25\). Therefore \(A_0\) has weight at most \(\max(10+31,16+25)=41\) and \(D_*\) at most \(39\). The norm expressions have weights at most \(82,80\), giving terminal weight
\[
  \operatorname{wt}(Z^2)\le
   8+\max(8+2\cdot80,4+2\cdot82)+10+10=196 .
\]

For each split slot at 23 let \(a,h,u\) denote the signed depths in the homogeneous proof, where \(a,h\) are nonnegative and \(u\) may be arbitrarily negative. Use \(m_*=4a+3h+4u\) for the slot of \(L_2,N_2\). The four cubic polynomials cost at most \(3h\) in pole depth up to fixed constants. The two bounds for \(L_2,N_2-L_2\) become \(16V+m_*,10V+m_*\). The bounds for \(A_0,D_*\) become \(26V+m_*,24V+m_*\). Thus, writing \(S\) for the sum of all six depths, the terminal equation gives
\[
 -v_{23}(Z)\le68V+\sum_{\rm slots}m_*+C
          \le82V+2S+C.
\]
Indeed \(2a+h+2u\le7V\) in either slot. Compute \(C\) from the fixed coefficient valuations as in §6, including the new multipliers. With exponent 82 for \(E_*\) and \(k>C+15\), the same separator has weight at most 98. Take exponent 49 for the real envelope and recompute the coefficient bound of the multiplication matrix. The guard times the selector costs at most 42. Separation, exclusion of the guard zeros, the exterior factor for input zero, and the rank-128 determinant now give degree at most
\[
                          1+128\cdot98=12{,}545 .
\]

Run `python -B papers/conditional_few_variables/eight_lines_20261212/check_shift.py` with Python 3.12 and SymPy 1.14 from the repository root. The [checker](check_shift.py) performs symbolic polynomial division with generic reference data, checks both cleared terms, and samples 1,600 signed-depth profiles. No defining threshold has been evaluated and the determinant has not been expanded.
