# Balancing the last two factors gives degree at most 13,057

**Conditional on Alpöge's.** The [homogeneous construction](homogeneous.md) gives an integer definition in eleven rational variables of degree at most **13,057** after a change of the two free rational pole parameters. The arithmetic inputs, rational-point Vojta dimension two and terminating coefficient choices are unchanged. No numerical evaluation of the threshold or expansion is claimed.

Keep its guard, all point data, tests and coefficients, and its rational scalar \(c=P_0/Q\). Split the eight linear factors of (2) of [the original construction](README.md) in the displayed order, putting
\[
 D_3=\prod_{i=1}^{3}(z-(ia+i^2)F-iq),\qquad
 D_5=\prod_{i=4}^{8}(z-(ia+i^2)F-iq).
\]
Thus \(Q=D_3 D_5\) and neither factor vanishes on the guarded chart. In (H1) replace the old free pair by \(D_3v,D_3w\). This bijection of \(\mathbf Q^2\) after fixing the chart changes the two occurrences of \(c^2\) in the last two factors to \((P_0D_3/D_5)^2\). It does not change \(t\), \(7cF^8\), the contacts or any preparation. At a guarded character the new terminal equation is
\[
 Z^2=
 Q(QK_*^2-7P_0F^8J^2)
 (D_5^2-49P_0^2D_3^2v^4)
 (D_5^2-49P_0^2D_3^2w^4).                                      \tag{1}
\]
The right hand side is the substituted rational product (H1) multiplied by \((QJ D_5^2)^2\). The nonvanishing of \(J\) here follows from the inert norm in the homogeneous construction. Thus the rational character conditions agree exactly in both directions. The original exterior input factor continues to supply zero.

Each of the last two factors now has weight at most \(\max(2\cdot5,2\cdot3+4)=10\). The first two terms together have weight at most \(8+8+2\cdot84=184\). Hence the root has weight at most \(102\). At 23 use the signed depths \(d_i\) and \(V\) of the homogeneous construction, computed on the new base tuple. Each last factor in (1) has pole depth at most \(10V+O(1)\). The point expressions, \(J\) and \(K_*\) have their previous bounds. Thus
\[
       -v_{23}(Z)\le70V+4\sum_i d_i+C
                    \le86V+2\sum_i d_i+C,
\]
where the second inequality uses \(\sum_i d_i\le8V\), including arbitrarily negative signed depths. Use the same coefficient-bound procedure to fix \(C\). Take exponent \(86\) in \(E_*\), \(k>C+15\) and real envelope exponent \(51\), recomputing its coefficient bound from the new multiplication matrix. The six sign coefficients and the guard are unchanged. The separator has weight at most \(86+16=102\) and the guard times the selector has degree at most \(30\). The same separation and determinant argument therefore gives total degree, including the exterior input factor, at most
\[
                           1+128\cdot102=13{,}057.
\]

The companion [checker](check_balanced.py) verifies the two-factor substitution, nonzero scaling, weights and signed-depth estimates on finite examples. It does not compute the geometric threshold.
