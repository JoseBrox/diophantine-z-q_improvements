# A single ordinary gate using the even abscissa valuations

The [three-label quartic](../../computation/three_label_abscissa_20261206/README.md) tests eight reciprocal abscissas and five cleared errors at an ordinary contact. The following polynomial in the physical tests has the same required local implications. Its compilation into a smaller system of rational quadrics is open.

Write \(c\) for the source's common ordinary weight, and \(\mu=-v_p(c)>0\) at a consumed prime. Exclude the same fixed bad primes as the source. At a normalized unramified slot \(v\), the six reciprocals \(A_i=1/x(U_i), B_i=\overline{1/x(V_i)}\) and the two reference reciprocals \(f,B_0\) have even valuations. Use \(G=B_0^2\), the available squared reference after conjugation, so \(v(G)\in4\mathbf Z\). Reserve \(A=A_n\) and pair the other six reciprocal inputs, for example as
\[
 P_1=f+cB_n,\qquad P_2=A_m+cB_m,\qquad P_3=A_z+cB_z .
\]
With \(D_c(x,y)=x^2+c y^2\), define a balanced binary tree on the ordered leaves
\[
 P_1,P_2,P_3,cN_{\rm in},cE_n,cE_m,cE_z,cH_*.
\]
At each level apply \(D_c\) to consecutive ordered pairs, and call its final value \(T\). Use the single field element
\[
                        W=1+cT^2+c^2 A^2+c^4G^2 .              \tag{1}
\]
The five errors, their denominators and ordinary comparison precisions are those of the source. The coefficient \(c\) is nonzero by the existing ordinary chart.

**Soundness at odd depth.** For either odd sign of \(v(c)\), the nonzero terms of \(F+cF'\) in each pair have different parities. The same holds for the terms of \(D_c(x,y)\). In (1) the valuations lie, in order, in \(0\bmod8\) for the constant, the odd integers, \(2\bmod4\), and \(4\bmod8\). Therefore \(v(W)\le0\) and \(W\bmod p=1\) whenever \(v(W)=0\). A zero term can be omitted. These assertions also hold in the single unramified slot at an inert prime.

The [joint native receiver](../../computation/joint_contact_pole_20261206/README.md) gives some slot with \(v(W)>-\mu/2\) at every consumed prime. Indeed if both failed, \(v_p(\operatorname{Tr}(1/W))\ge \mu/2\), hence at least \((\mu+1)/2\); the receiver would give a pole parameter with a forbidden negative odd valuation. The unique minimum in (1) forces
\[
                v(T)>\mu/4,\qquad v(A)>3\mu/4,\qquad v(G)>7\mu/4 .
\]
At every tree vertex, positive valuation of the result forces positive valuation of both children, by the unique-minimum rule. This reaches all eight leaves. From \(v(P_i)>0\) both underlying reciprocal abscissas are positive, while each of the five cleared errors has valuation strictly greater than \(\mu\). Thus all eight reciprocal abscissas have valuation at least two, and every error has valuation at least two, including at a simple contact.

**Canonical and boundary behavior.** At a selected simple prime the designated slot has reciprocal valuations at least two and five error valuations at least two. Thus each \(P_i\) and each \(c\)-weighted error has valuation at least one; so does every internal vertex since \(2-1=1\). The nonconstant terms in (1) have valuation at least \(1,2,4\), respectively. This gives \(W\equiv1\) in that slot. In the opposite slot \(1/W\) is integral with residue zero or one, so the rational trace is a unit at these odd primes. At primes of positive odd \(v(c)\), both reciprocal slots are integral by the previous calculation, giving the original positive-depth conclusion of the receiver. At even \(v(c)\) the receiver keeps its original parity property. For the prepared fixed places and real embeddings the point tests are fixed before \(c\) tends to zero. All expressions in (1) are polynomials in \(c\) with no negative exponents, so \(W\to1\) and the trace tends to two. The original cover preparation, finite exceptions and real inequality therefore apply. A putative global \(W=0\) cannot coexist with a consumed prime. When both exterior radicals are empty or the corresponding slopes are fixed contacts, the original height and scalar-anchor argument excludes this boundary for sufficiently large even exponent.

**Cost.** The arithmetic tree has seven binary field nodes, and (1) supplies the eighth field output. At this count the three \(P_i\) and the five \(c\)-weighted errors are substituted as linear expressions in the leaves with coefficients in \(\mathbf Q[c]\). A field register in this chart has two rational components. This arithmetic count does not establish sixteen additional rational coordinates in a quartic: the coefficients depend on the quantified \(c\). For example \(2w_x\) and \(1+2w_y\) have opposite parities under any integer assignment of \(c\)-weights to \(x,y\); the two quadratic terms of \(D_c\) cannot both lose their \(c\) factor by a single row scaling. A literal quadratic implementation can pin \(c y\) and use \(x^2+y(cy)\). For an explicit gate-only upper count on unscaled input tests, pin the three paired leaves and five weighted errors (eight field registers), then \(cy\) and the output at each of seven nodes (fourteen). Finally, using the receiver's already stored \(u=1/c,u^2\), pin \(uT,cG\), and its expected scaled output
\[
                   u^2 W=u^2+T(uT)+A^2+(cG)^2
\]
(three). These twenty-five field registers suffice without changing the mathematics; this is not an improvement on the compiled gate. An optimized joint \(c\)-weight assignment, with the existing point chart and shared lifts, is needed to determine the physical census for this design.
