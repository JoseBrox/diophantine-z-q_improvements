# A sign test for the geometric squareclasses, including the quartics

The [Brauer-kernel theorem](picard.md) applies to the actual 42-variable quartic, the compact six-line quartics in 43 and 44 variables, and the eleven-variable construction. On each generic point and contact base, **any rational image of the BB surface or the aligned surface of relative dimension at most one has a rational section over a nonempty open**. Hence an existential receiver accepting the image, with the inherited open guards, admits every rational input outside a finite set.

This applies to the original and prime-coefficient versions of the [42-variable chart](../smooth_quartic42_20261212/three.md) and to the [compact 43](../compact_six_line_43_dimension_three_20261211/README.md) and [compact 44](../compact_six_line_44_20261211/README.md). It concerns the two surfaces \(X,Y\) of (1) in the kernel theorem. Projective pole coordinates defined by rational formulas from those surfaces are included. The individual plus classes have a different kernel. A new algebraic restriction on the source, another cover, a map to a surface, or a method of producing witnesses unrelated to rational images is not excluded.

## Independence by signs

Let \(M\) be the function field of a geometrically integral variety over \(\mathbf Q\). If \(f\in M^*\) becomes a square over the algebraic constants, a square root transforms under the constant Galois group through a character of order at most two. Divide by the square root of the corresponding rational squareclass. The quotient is invariant, so \(f\) is a rational constant times a square in \(M\). Consequently \(f\) cannot take opposite signs on nonempty smooth real open patches. Every such patch is Zariski dense by local analytic coordinates.

It therefore suffices that \(b\) attains values in all three intervals
\[
                        b<0,\qquad 0<b<1,\qquad b>1.
\]
Indeed \(b,1-b,b(1-b)\) all change sign. This proves precisely the independence required in §2 of the kernel theorem. Real points used for this test need not be arithmetic witnesses for the original definition.

## The physical bases

In each quartic use three independent points \(H,U,V\) on the carrier \(S\) of [the parent proof](README.md), writing \(A=U-V\). Together with the literal input \(X\) these give the reference data, the scaled secant data and \(F\) rationally on the usual nonempty open, by the [chart review](../../../docs/audits/compact_quartics_20261212/README.md). We restrict to distinct abscissae for the secant, and require the nonzero slope error \(I=nS_V-S_{H-G}\) in both slots. These are nonempty open conditions by independence of the points, where \(G\) here denotes the carrier generator, \(n=X\) for 42 and 43 and \(n=1+qX^2\) for 44. The source \(F\) is nonconstant by its input term and the difference abscissa. For the compact charts the remaining base coordinate is the contact parameter \(x\). For 42 the [smooth pencil](../smooth_quartic42_20261212/chart.md) gives \(y\) rationally from \(F,x\) on the generic fibre, which is a graph. Thus the relevant base in each case is birational to
\(\mathbf A^1_X\times S^3\times\mathbf A^1_x\).
It is geometrically integral. Rational points are dense in each factor by the nontorsion and simplicity of the carrier. A rational section on a nonempty open therefore supplies rational witnesses for every rational \(X\) outside a finite set, since the nonempty slices are open in the product of those factors.

Keep generic real data in the first four factors fixed. Use \(W\) of the chart review, with \(c=1/u\). In the notation of the quartics, the scalar supplied to the pole is
\[
 T_p=u+\frac{\operatorname{Tr}W}{\operatorname{Nm}W+\kappa},
 \qquad
 \kappa=q\ \text{in 42},\qquad \kappa=q^2\ \text{in 43 and 44}.
\]
This follows from the norm and gate rows after setting \(W_s=uW\), including the correction \((q-q^2)u^2\) in the 42-variable norm row. As \(u\to0\), \(W\) has a pole of order four in each slot by the nonzero \(I\) term. Thus \(T_p/u\to1\). As \(|u|\to\infty\), \(W\to1\), again giving \(T_p/u\to1\).

* In 43 and 44, \(b=7u(F^2+1)/T_p^2\). The six real roots of \(u=5q(F^2+1)P_6\) in the contact coordinate are distinct. The two sides of any root give opposite unbounded signs. For large positive \(x\) the leading sign of \(u\) is positive, so \(b\) is small and positive.
* In 42, write \(G_c\) for the bilinear \(G\) of the smooth chart, and \(L=L_0/G_c\). Here
\[
 b=7uL/T_p^2,\qquad u=5qC_0\frac{\prod_i D_i}{G_c L_0^3}.
\]
For generic \(F\), each of the eight contacts on the graph gives a simple real zero of \(u\) away from \(L_0G_c=0\). Indeed the graph avoids all grid points and the only base points of the pencil are \(P,P_1\) off the contacts. This gives both unbounded signs. On \(L_0=0\) the pencil meets \(P\) transversely, since \(N\) cuts \(G_c\) transversely at \(P\) and \(G_c\) is tangent to \(L_0\) there. The second intersection is real, off \(G_c\), and off the grid for generic \(F\). Approaching that point gives \(|u|\to\infty\) and
\[
       b\sim 7L/u=\frac{7L_0^4}{5qC_0\prod_i D_i}\longrightarrow0^+.
\]
The product on the line \(y=5-x\) is positive away from the contact grid, being the square of the product of the four linear factors in homogeneous coordinates. Also \(C_0>0\).

For [eleven variables](../eight_lines_20261212/shift.md), \(b=7cF^{2l}/T(c)^2\) in §3 of the kernel proof. A simple zero of \(Q(z)\) gives both unbounded signs since \(T(c)\) stays bounded at infinity. Large positive \(z\) gives \(b\to0^+\). This is an alternative to the coefficient proof for that chart.

The [finite checks](check_real.py) illustrate the three intervals and norm limits. The proof uses the displayed rational identities and smooth real open patches. It neither evaluates any defining coefficient threshold nor lowers a variable count by itself.
