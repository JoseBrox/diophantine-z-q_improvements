# A smooth contact chart with four rational coordinates

This note supplies the contact, exceptional-curve reductions, inert-prime checks and integer lifts for the [42-variable quartic](README.md). It uses the point and detector rows of the [43-variable construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e7f16e49033d4e53560c7902ff76c919a240628d/papers/conditional_few_variables/compact_six_line_43_dimension_three_20261211/README.md), the [factored-scale pole](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a78bc0925dc40ea09694dff03778d8dd17f74a30/papers/pole_parameters/factored_scale_seven_witnesses_20261211/README.md) and the [ordered packet verification](../../../docs/audits/compact_quartics_20261212/README.md). The contact argument assumes rational-point truncated Vojta in dimension at most two. The source must separately supply its height comparison and the treatment of the finite list of fixed curve maps of degree at least two identified in §4. The present note isolates precisely those remaining source requirements.

## 1. Fixed surface and coefficient order

Work on \(S=\mathbf P^1_x\times\mathbf P^1_y\) over \(\mathbf Q\), with \(x=X_1/X_0\), \(y=Y_1/Y_0\) in this section only. Set \((a_1,a_2,a_3,a_4)=(1,2,4,3)\) and
\[
 D_i=(X_1-a_iX_0)(Y_1-a_iY_0),\qquad
 L_0=5X_0Y_0-X_1Y_0-X_0Y_1 .
\]
The eight contact fibres are the components of \(D_1D_2D_3D_4\), with reduced sum \(D\). The curve \(L_0=0\) is the graph \(y=5-x\). Its intersections with the contact fibres are all grid points where two distinct contact fibres meet. Choose a rational point
\[
 P=(r,5-r)\in\{L_0=0\}
\]
off the grid, with both coordinates finite. Require that every other smooth \((1,1)\) graph tangent there to \(L_0=0\) passes through at most one contact grid point. This is possible. Such a graph has equation
\[
 y=5-r-\frac{x-r}{1+\gamma(x-r)},\qquad \gamma\ne0.
\]
To contain \((i,j)\in\{1,2,3,4\}^2\) would require
\[
 \gamma=\frac{i+j-5}{(5-j-r)(i-r)} .
\]
The nonzero rational functions of \(r\) in this array are distinct. Their pole multisets determine the ordered pair up to swapping the two poles, and a swap negates the numerator. Thus the exclusions are finite. In fact \(r=10\) works.

Choose a rational smooth \((1,1)\) graph \(G=0\) tangent to \(L_0=0\) at \(P\), distinct from it and passing through **no** grid point. Use a finite nonzero \(\gamma\) outside the preceding list. Thus the intersection divisor on \(G\) cut out by \(L_0\) is \(2P\). The reduced divisor \(D+G\) has only transverse double points. Write \(H\) for the class of \(\mathcal O(1,1)\).

Blow up \(P\), with exceptional divisor \(E_P\), and let \(D'\) be the reduced total transform of \(D+G\). Since only the smooth component \(G\) passes through \(P\), \(D'=\pi^*(D+G)\) and
\[
 2K_{\widetilde S}+D'=\pi^*H+2E_P .
\]
Use rational-point Vojta here with big divisor \(\pi^*H\) and error \(0<\epsilon<1/10\). Fix its exceptional set and project it to \(S\). Omit forbidden components of \(G=0\), the contact fibres and \(L_0=0\) as justified in §2. Keep the remaining finitely many geometric curves and points. **Only now** choose a rational point \(P_1\ne P\) on \(G\), avoiding the contact fibres and all retained curves and points. Such points exist by the rational parametrization of \(G\). Its two projections differ from those of \(P\) since both projections of \(G\) are isomorphisms. Choose a rational bilinear form \(N\) with divisor \(P+P_1\) on \(G\). For example take the product of the vertical line through \(P\) and the horizontal line through \(P_1\). The base points of the pencil \(N-FG\) are simple. In particular \(N\) cuts \(G\) transversely at \(P\).

The source variable will be \(F=N/G\). Discard finitely many fixed values of \(F\), including singular pencil members, images of grid points, retained point components and any retained curve where \(F\) is constant. These are avoided by the uniform real lower bound on \(F\). The pencil has only finitely many singular members since the member \(G\) is smooth. A smooth member is a graph with both projections isomorphisms.

## 2. Four coordinates and exact guards

Choose two more rational bilinear forms \(Z_0,T_0\) completing \(G,N\) to a basis. For explicit formulas one can enumerate the four coordinate monomials \(X_iY_j\) in lexicographic order and add those increasing the rank. On \(G\ne0\) use the affine coordinates
\[
 F=N/G,\qquad z=Z_0/G,\qquad T=T_0/G .
\]
Inverting the constant four-by-four matrix gives affine forms \(m_{ij}=X_iY_j/G\) in \(F,z,T\). The single chart equation is
\[
 m_{00}m_{11}=m_{01}m_{10}.
\]
Conversely its rational tuples recover exactly the indicated chart. The matrix has rank one and is nonzero, since the linear form \(G\) on its entries equals one. Factoring a rational rank-one matrix recovers the two rational projective points, also in the charts where \(x\) or \(y\) is infinite.

Write \(l_i=D_i/G\), \(L=L_0/G\). Both are affine expressions. Because \(l_3-l_1=3L\) and \(l_4-l_2=L\),
\[
 f=l_1l_2,\quad g=l_3l_4,\qquad g-f=LJ,\qquad J=3l_4+l_1 .
\]
Put \(C_0=\prod_i(r-a_i)(5-r-a_i)\ne0\). For an inert prime \(q\) chosen below, impose
\[
 LQ=l_1l_2,\qquad Lu=5qC_0\,Q(Q+J).
\]
The new coordinates are exactly \(F,z,T,Q\), including the output of the separate source row. The original detector already stores \(u\). If \(L=0\), then \(f=g=0\), forcing an intersection of two distinct contact fibres. Every such grid point was excluded by its fixed \(F\) value. Thus \(L\ne0\) even before any normalizer argument. Use the factored-scale pole with \(a=7u,b=L\). The identities are
\[
 u=5qC_0\frac{\prod_iD_i}{G L_0^3},\qquad
 R_{\rm pole}=7uL=35q C_0\frac{\prod_iD_i}{G^2 L_0^2},\qquad
 \frac{R_{\rm pole}}{u^2}=\frac{7L_0^4}{5q C_0\prod_iD_i}.                  \tag{1}
\]
The last formula applies when \(u\ne0\). For nonzero input this follows from the unchanged detector obstruction at the inert prime above 3, since \(q\ne3\). Thus all contact components really are excluded. The zero-input witness is given in §6.

## 3. Ambient mass including arbitrarily large contact heights

For a rational chart point let \(H_s=h(x)+h(y)\), \(H_F=h(F)\), and \(d_F=\sum_{v_p(F)=-1}\log p\). Here \(h(x),h(y)\) are projective heights. Off the fixed exceptional set, twice the truncated Vojta inequality minus \(h_{D'}\) gives a logarithmic mass at least
\[
 (1-2\epsilon)H_s+2h_{E_P}-O(1)                                    \tag{2}
\]
at primes of total multiplicity one on \(D+G\). Indeed \(2\mathbf1_{j>0}-j\le\mathbf1_{j=1}\), and the pullback preserves total multiplicities. Choose effective-divisor local heights nonnegative up to fixed errors. Enlarge the fixed bad set to cover all coordinate and blowup data. The equality of multiplicity on the good model follows also directly from \(D'=\pi^*(D+G)\).

The simple primes supported on \(G\) have mass at most
\[
 d_F+H_s-H_F+O(1).
\]
To see this use primitive coordinates for \(x,y\). At a simple zero of \(G\) in a primitive frame, either \(N\) is a unit and \(F\) has pole depth exactly one, or \(N\) vanishes modulo that prime as well. This is why only simple denominator primes enter \(d_F\). The full common-height loss of the two sections, including archimedean losses up to fixed errors, is \(H_s-H_F+O(1)\). More precisely on the blowup of \(P,P_1\) the resolved map to \(\mathbf P^1\) has pullback of a point linearly equivalent to \(H-E_P-E_{P_1}\). Thus
\[
 H_s-H_F=h_{E_P}+h_{E_{P_1}}+O(1).
\]
At good primes the local exceptional orders are exactly the minimum valuations of \(N,G\) in a primitive frame because their two simple base points are transverse. Since both coordinate fibres through \(P_1\) contain it,
\[
 h_{E_{P_1}}\le\min(h(x),h(y))+O(1)\le H_s/2+O(1).
\]
The displayed minimum estimate follows from the effective strict transforms of the two fibres and is used only off them. These fibres have constant \(F\) on the chart, since the restrictions of the two sections vanish at \(P_1\) and the restriction of \(G\) is linear and nonzero. Discard these two fixed values of \(F\).

Subtracting the \(G\) contribution from (2) gives
\[
 H_F-d_F-2\epsilon H_s+2h_{E_P}-O(1)
 \ \ge\ (1-4\epsilon)H_F-d_F-O(1).                                  \tag{3}
\]
Indeed \(h_{E_P}\ge H_s/2-H_F-O(1)\) and \(h_{E_P}\ge-O(1)\). Thus no boundedness of the contact height in terms of the source height has been assumed.

At each remaining prime exactly one affine \(l_i\) has a simple zero and all others are units. In particular \(L\) is a unit since a contact meeting \(L_0=0\) is a double contact. Also \(F\) is integral because \(G\) is a unit in the primitive frame. Equations (1) give \(v(u)=v(R_{\rm pole})=1\). These are usable comparison primes, subject only to the nonunit-input discard of the source proof.

## 4. Exceptional curves

The retained finite list was fixed before choosing \(P_1\). On an integral curve \(C\) of bidegree \((a,b)\) in that list, the induced map from the normalization has degree
\[
 d=a+b-\operatorname{mult}_P C\ge\max(a,b)
\]
unless \(C\) is a coordinate fibre through \(P\), when it has degree zero. This follows by the base-point formula, since \(P_1\notin C\) and the ideal of \(N,G\) is the maximal ideal at \(P\). On a branch the loss is the smaller of the orders of the two local parameters, and the sum over branches is the multiplicity. Intersecting with the two coordinate fibres through \(P\) bounds that multiplicity by \(\min(a,b)\) when neither fibre is the curve.

It remains for the source argument to handle only the fixed nonconstant maps of degree \(d\ge2\). For a degree-one map the possibilities are the following.

* A coordinate fibre missing both base points has a unique simple pole of \(F\), the point where it meets \(G\).
* A \((1,1)\) graph through \(P\) transverse to \(G\) has its simple pole at the other intersection with \(G\).
* A \((1,1)\) graph through \(P\) tangent to \(G\) has its simple pole at \(P\) itself, since \(G\) vanishes twice and \(N\) once there.

In the first two cases the pole is disjoint from \(L_0=0\), since \(G\cap\{L_0=0\}\) is supported on \(P\). It lies on at most one contact fibre because \(G\) misses the grid. If it lies on a contact fibre, the restriction has a simple zero. Indeed a nonconstant projection of a coordinate fibre or a smooth \((1,1)\) graph has degree one, and components contained in the contact locus have already been excluded. The inert argument in §5 rules out these two cases entirely.

In the third case the graph is tangent to \(L_0=0\) at \(P\) and distinct from it. Both \(L_0,G\) restrict with divisor \(2P\), so \(L\) is constant nonzero. The eight contact points counted with multiplicity on this rational curve have at least seven distinct values, all away from \(P\), by the choice of \(r\). In the coordinate \(F\) on its normalization the product \(\prod_i l_i\) is a polynomial of degree eight with those roots. Vojta on this curve with the reduced contact boundary gives a truncated count at least \((5-\epsilon)H_F-O(1)\). The total finite-prime multiplicity sum away from \(F\)-poles is at most \(8H_F+O(1)\). The boundary misses \(F=\infty\), so at good primes counted by the boundary \(F\) is integral. Thus the simple contact mass is at least \((2-2\epsilon)H_F-O(1)\), stronger than (3), and \(L\) is a unit outside a fixed finite set. This includes all tangent graphs on the finite list.

For curves not individually defined over \(\mathbf Q\), rational points belong to intersections with a distinct conjugate. These are finite and removed by the real bound. All additional fixed point removals and discarded values of \(F\) here and above precede the large source constant.

## 5. The inert normalizer at both signs

Choose the sufficiently large inert prime \(q\equiv5\pmod8\), distinct from 3, 5 and 7, after the above curve analysis. It must preserve the simple poles and all indicated nonintersections in the first two degree-one cases. More explicitly, on each such curve write \(s=1/F\). Near \(s=0\), in a projective chart where both coordinate vectors are primitive, \(G\) is \(s\) times a unit, \(N\) and \(L_0\) are units, and \(\prod_i D_i\) is a unit or \(s\) times a unit. All these conditions persist at sufficiently good primes by clearing the finitely many coefficients and nonzero constant terms. Take \(q\) prime to \(C_0\). Any additional fixed congruences from the source can be imposed simultaneously.

Use the source
\[
 q^2 q' F=B+8\big(q^2(q')^2X^4+\mathcal T X^2(t_\lambda+6q^2(q')^2)\big),
\]
where \(\mathcal T\) denotes the positive square **coefficient** called \(T\) in the main proof, \(q'\) is the auxiliary prime in the source argument and \(t_\lambda=\operatorname{Tr}(\lambda x(U-V))\) on its nonzero-input chart. The requirement here is that \(v_q(F)=-k\) for a positive **even** integer \(k\) at every nonzero-input tuple. The second requirement used above is the uniform growth \(F\ge B/(q^2q')\) at the real place.

Write \(W\) for the unchanged odd/even detector, \(W_s=uW\), \(D_g=D_s/u\). Replace the two rational normalizer equations by
\[
 D_s\operatorname{Tr}W_s=\operatorname{Nm}(W_s-qu)+(q-q^2)u^2,
 \qquad (T_p-u)(qu+D_s)=u .
\]
For \(u\ne0\) the first equation gives
\[
 (q+D_g)\operatorname{Tr}W=q+\operatorname{Nm}W .
\]
The right side never vanishes at a rational character. In the inert completion, if \(w=v_q(W)\) is finite then it is integral, and the valuation of the right side is \(\min(1,2w)\le w\) because the two summands cannot tie. For \(W=0\) the right side is \(q\). In particular the trace and \(q+D_g\) are both nonzero on any solution, and
\[
 T_p=u+\frac{\operatorname{Tr}W}{q+\operatorname{Nm}W},\qquad
 v_q(T_p)\ge\min(v_q(u),0) .                                      \tag{4}
\]
This conclusion is independent of the valuation and squareclass of \(u\), and of the input valuation.

On the first two degree-one exceptional cases put \(j=v_q(\prod_i D_i)\) in the preceding primitive frame. Thus \(j=0\) or \(j=k\), and (1) gives
\[
 v_q(u)=1+j-k,\qquad v_q(R_{\rm pole})=1+j-2k .
\]
The latter is odd. The factored-scale pole therefore forces \(2v_q(T_p)<1+j-2k\), also excluding \(T_p=0\). If \(j=0\), the lower bound (4) gives \(2v_q(T_p)\ge2-2k\). If \(j=k\), it gives \(2v_q(T_p)\ge0\), but \(1-k\le-1\). Both cases are impossible.

At an ordinary retained simple contact, exclude \(q(q+1)\) from the good primes. The detector comparison for unit input is unchanged. Indeed if both slots had valuation at most \(-1/2\), the norm would dominate \(q\) and their trace divided by \(q+\operatorname{Nm}W\) would be integral. Equation (4) would give integral \(T_p\), contradicting the pole inequality at \(v_p(R_{\rm pole})=1\). A passing slot yields the same two formal comparisons modulo \(p^2\) by the odd/even detector proof. No hypothesis about \(v_q(X)\) was used in excluding the exceptional curves.

## 6. Ordered lifts and zero input

For an integer \(X=m\ne0\), first choose the canonical difference \([m]R\) on the carrier and hence \(F\). The fibre \(N-FG=0\) is a smooth graph. Use a rational parameter \(t\) on it with \(P\) at infinity, for example \(x=r+1/t\). Take homogeneous linear representatives in \(t\) for both projections, with leading vectors \((1,r)\), \((1,5-r)\) respectively. This is possible by separately scaling the two pairs. All bilinear forms now evaluate to polynomials of degree at most two. The functions \(G(t),L_0(t)\) are nonzero and of degree at most one since both vanish at \(P\). Neither vanishes identically since the fibre is distinct from both curves. Their only possible finite roots avoid all contact roots. For \(G(t)\) the finite intersection is \(P_1\). For \(L_0(t)\) any intersection with a contact would be a grid point. The eight homogeneous contact factors have distinct finite rational roots \(r_i'\) because the two projections have degree one and the fibre misses all grid points. Their leading product is precisely \(C_0\), and
\[
 \prod_i D_i(t)=C_0\prod_{i=1}^{8}(t-r_i').
\]
This leading coefficient explains the factor \(C_0\) in the equation for \(u\).

Use [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7) with these eight rational shifts after clearing denominators by a common square, and add a dummy shift zero if needed. Thus \(t=N_0/(D_0 w)^2\) with the eight shifted numerators distinct primes \(p_i\equiv1\pmod8\). Use the same ordered congruences on the reference label, with regular neighborhoods at the finitely many prepared places and on all real orbit components, as in the carrier audit. Include the fixed and input-specific coefficient support, \(q,q',2,3,5,7\), the nonzero contact differences, the values and resultants needed to avoid the finite roots of \(G(t),L_0(t)\) at the contacts, and the point data of the reference and the canonical difference. The packet makes \(t\) arbitrarily large positively over the reals and gives arbitrarily deep poles at all prepared finite places. The dummy zero shift ensures a numerator unit at those finite places.

At the selected primes the three expressions in (1) have the required simple-contact valuations with \(L\) a unit. In the passing slot the detector reduces to one. In the opposite slot, \(H,U\) reduce to the reference point and the canonical difference, and the conjugated second pair to their negatives in the corresponding slot. All these abscissae are units by the exclusions. For the odd/even detector with coefficient \(q^2\) on its second fourth-power term, the opposite slot is polar by the unit-input noncancellation proof. Consequently the ratio in (4) is a unit, giving \(v_{p_i}(T_p)=0\).

At every prepared place and at infinity, \(|u|\to\infty\) by (1), since its numerator in \(t\) has degree eight and its denominator degree at most four. The bounded regular patches give \(W\to1\), so \(q+\operatorname{Nm}W\to q+1\ne0\) and \(T_p/u\to1\). The last quotient in (1) tends to zero since \(L_0(t)^4\) has degree at most four. Thus \(e=R_{\rm pole}/T_p^2\) is positive and less than one at infinity for sufficiently large positive \(t\), and has arbitrarily high positive depth at the prepared finite places. In particular \(T_p\) and the detector trace are nonzero as rational numbers, so the two normalizer coordinates lift.

Outside the selected and prepared primes no extra obstruction occurs even if \(G(t)\) or \(L_0(t)\) vanishes modulo a new prime. The exact squareclass of \(R_{\rm pole}\) is
\[
 35q\prod_{i=1}^8 p_i .
\]
Indeed its denominator contains only squares of \(G(t), L_0(t)\) and an even denominator power from the eight factors. The two copies of \(C_0\) multiply to a square. Thus \(e\) has even valuation at every foreign prime regardless of the parity of \(v(u)\). Since \(5q\equiv1\pmod8\), its dyadic squareclass is seven. The [Bhargava–Burungale theorem, v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2) supplies the rational pole witnesses, and the factored block applies since \(L\ne0\).

At zero input take the [old zero point chart](../compact_six_line_43_dimension_three_20261211/README.md), and \(F=B/(q^2q')\). On its smooth graph choose \(x=1\), with \(y\) given by the unique projective solution. The point belongs to the chart since \(G\) misses contacts at both pencil base points. It is not a grid point, hence \(L\ne0\). Set \(Q=u=0\), satisfying both contact equations since \(l_1=0\). Use the old zero detector, \(W_s=D_s=T_p=0\) and all seven pole variables zero. The normalizer and factored-pole equations vanish, including the terms containing \(L\). No disjunctive factor is needed.

This chart saves one coordinate and one quadratic equation compared with the compact 43-variable contact chart. Its arithmetic completeness and the above exceptional reductions do not replace the required source analysis for nonconstant maps of degree at least two or the quantitative comparison against (3).
