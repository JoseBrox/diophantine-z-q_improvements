# Mixing the matrix into an affine center

13 December 2026. Working lemmas only. These rows have not been combined into a 34-variable construction. The notation for the signed angular observations is the unscaled gamma carrier of [the alternate note](gamma19_20261212.md).

## Fibers with the matrix scale present

Suppose that, for fixed centers, the observable raw source entries are affine in the input W. Write the matrix variables as
\[
 BT=S^2,\quad A G+B Y=R^2,\quad T G+A Y=V^2,
 \quad H=(A-S)^2-2RV+G Y.
\]
Here A, B and T are three of the four contact variables and S may be a linear combination of all four variables, the source and 1. The terminal squareclass is AB. The norm calculation is
\[
 (A-S)^2 H=((A-S)^2-RV)^2-AB(Y+S G/B)^2
\]
whenever the indicated denominator is nonzero.

The case \(S=\gamma A\) has an obstruction even if both of the contact rows mix in T. On the fixed-center surface let \(t=B/A\). If t varies, fixing it generically eliminates both B and T by
\[
             B=t A,\qquad T=\gamma^2 A/t.
\]
The remaining two quadrics are in three affine variables, W, A and the remaining contact variable. Every one-dimensional component of the projective common zero locus has normalization of genus at most one. For a proper intersection of quadrics this follows from degree four and adjunction for the integral case. Proper components of lower degree are lines, conics or cubics. With a common factor the one-dimensional components are lines. Equivalently one can work with the projective closures of the affine fibers, omitting any components at infinity. On a smooth model resolving t, the reduced odd part of AB is supported over zero and infinity of t. Consequently the intersection of twice the canonical divisor plus this odd support with a general fiber component is nonpositive. This is inconsistent with bigness, since the movable fiber has positive intersection with any ample class. A similar argument with t=B applies for A constant when neither contact row uses T, independently of S.

## Taking P equal to the square of the diagonal

One independent attempt at avoiding this obstruction uses the four contact variables A, P, B, T, with
\[
           P=A^2,\quad S=A+cP,\quad BT=S^2,\quad c\ne0,
\]
and a remaining quadratic contact row. This gives unusually strong pressure at a zero of A. Write lower-case r and v for the valuations of R and V and normalize at a good odd prime away from the support of c.

If \(v_p(A)=1\), and B is a unit, then \(v_p(T)=2\), \(v_p(S)=1\), \(v_p(A^2-S^2)=3\). Direct matrix inversion gives
\[
 v_p(G)=\min(2r+1,2v)-3,\qquad v_p(Y)=\min(2r+2,2v+1)-3.
\]
Hence the product order is \(4r-3\) for \(r<v\) and \(4v-5\) for \(r\ge v\). Whenever r is less than two or v less than three this is odd and strictly below both the baseline order four and the cross-term order \(r+v\). Even or infinite order of H therefore forces \(r\ge2,v\ge3\). With B and T interchanged the bounds interchange too, by swapping the two comparison rows and the two matrix outputs. Zero values have infinite order throughout.

Let \(D=R-V\), and take the ordinary affine probes M,N and errors J,K, with a marker \(\Phi=\mu A(B+T)\). For nonzero constants \(\delta,c_1\), try
\[
 MD-\delta V+c_1 D^2=J^2+\Phi,\qquad
 ND+\delta R-c_1D^2=K^2+\eta\Phi.
\]
These rows can be solved rationally. Their sum determines D from
\[
 (M+N+\delta)D=J^2+K^2+(1+\eta)\Phi
\]
whenever the left coefficient is nonzero. The first equation then determines V linearly, and \(R=V+D\). At the preceding places with A of order one and just one of B and T a unit, each of the additional terms on the left has order at least two. The marker has order one. Thus the usual pole inequalities for M and N hold exactly as for independent comparison rows. At a simple zero or pole of B where A, S and \(A^2-S^2\) are units, matrix pressure gives \(r,v\ge0\) with one strict. The corrections are integral and the marker then has order minus one. The pole inequalities again follow.

This coupled variant can exclude the exact stratum A=0 by elementary real bounds. When A vanishes, \(S=BT=0\), so either R or V is zero by the matrix equations, and \(\Phi=0\). For the nonzero input gamma carrier, the reference signals f and g are bounded in both real embeddings by \(\Gamma_i^{1/4}\). Indeed \(\theta=-1\) and \(\theta f^2,\theta g^2\) are nonpositive abscissae, which belong to \([-\sqrt{\Gamma_i},0]\). The moving u and v have the analogous bound times \(|W|\). In particular all affine probes and unshifted errors are bounded by \(C(1+|W|)\). Take \(c_1>0\). The second coupled row, with \(K^2\ge0\), gives
\[
 c_1D^2\le |N||D|+|\delta||R|\le (|N|+|\delta|)|D|.
\]
Thus \(|D|\le C'(1+|W|)\). Both equations now bound the errors by \(C''(1+|W|)\) with C'' independent of any offsets added to J and K. Adding a sufficiently large constant L to J and LW to K makes this impossible, since \(\max(1,|W|)\ge (1+|W|)/2\). This argument only addresses exact exclusion. At the positive markers the two errors must usually be made small simultaneously. The common CRT mismatch in the moving index does not independently control the two finite-slot residues, and integer preparation of this variant is open.

## A split-contact obstruction for this attempt

Consider the remaining row
\[
           B L_B(A)+T L_T(A)=R_0(A,W),
\]
where \(L_B,L_T\) are disjoint quadratics with simple roots independent of W and disjoint from S. The assumption of fixed roots covers the case of two full quadratics with coefficients affine in the available entries and splitting over the rational function field in W. Indeed each has constant leading and linear coefficients and affine constant term, so a square discriminant forces the latter to be constant. At a fixed center the right side is of the form
\[
 R_0=R_4(A)+W U_2(A)+\alpha W^2
\]
with indicated degree bounds. Let \(F=4S^2 L_B L_T\), so the discriminant of the B equation is \(\Delta=R_0^2-F\).

Assume \(R_0\) varies in W. No repeated root of \(\Delta\) can vary with W. Indeed a nonconstant common factor with the W-derivative must divide \(\partial R_0/\partial W\) away from the fixed zeros of F. For \(\alpha\ne0\) substitution of \(W=-U_2/(2\alpha)\) would make F a polynomial square, which it is not. For \(\alpha=0\) every such factor is vertical over A. In homogeneous A-coordinates the same statement applies at infinity, which is already fixed.

If \(\alpha\ne0\), only the point at infinity can be a fixed multiple root, and the multiplicity there is at most four. The coefficient of \(W^2\) in the homogeneous quartic has order four there, while F is a unit at infinity in its degree-eight frame. The generic double cover therefore cannot be rational, since at least six orders of multiplicity would have to be removed from its binary octic by square factors.

If \(\alpha=0\), homogenize \(U_2\) to a section of degree four. It has at least a double zero at infinity. At any point off the zeros of F, a fixed root of multiplicity m of \(\Delta\) requires a zero of this section of multiplicity at least m by comparing the linear W-coefficient. At a simple zero of F no multiple root is possible. At either of the double zeros of F the multiplicity of \(\Delta\) is at most two, and multiplicity two consumes at least one zero of the section. Thus the only way to remove six orders by square factors is to have both double zeros of F as double roots and a double root at infinity. In particular S divides \(U_2\) and \(R_4\), and the degrees give
\[
                R_0=S(V_2(A)+k W)
\]
for a constant \(k\ne0\). On writing \(b=B/S\) the contact is then
\[
              b L_B+b^{-1} L_T=V_2(A)+kW,
              \qquad AB\sim(1+cA)b .
\]
The fixed-center surface is rational in A and b, and fixing \((1+cA)b\) gives a rational ruling with constant tested class. Again no bigness is possible by the preceding fiber argument.

The proof does not cover contact equations where some of the coefficients cease to be genuine quadratics, where the residual extension is not a double cover in A, or where the packet is produced by a different mechanism.
