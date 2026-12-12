# Index two over the full reference-function field

The [one-parameter terminal](README.md) has points over all completions for the ordered, prepared integer witnesses, but that does not make the ordinate and ordinary parameter rational functions of the reference. For each fixed nonzero integer label and each contact scalar with a retained simple split pole, the terminal over the full reference-function field has index exactly two. This assertion is unconditional once the indicated scalar and prime are fixed. It does not assert a Hasse failure at a prepared reference.

## 1. A bad progression on the reference carrier

Use the [pinned paired gate](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md) with
\[
 K=\mathbf Q(\sqrt2),\quad E:\ y^2=x^3-(3-\sqrt2)^2x,\quad
 R=(1+\sqrt2,2\sqrt2).
\]
Write \(\mathcal A=\operatorname{Res}_{K/\mathbf Q}E\). Fix \(m\ne0\), \(X=m\), \(A=[m]R\), \(U=[m]H\), and the rational contact scalar \(c\). Suppose there is a good retained split prime \(p\ne2,7\) with \(v_p(c)=-1\); the retained comparison excludes the fixed bad primes and coefficient denominators. Put \(z=7c\), assume \(z\notin\{0,1,-1\}\), and use
\[
 q=\frac{\operatorname{Tr}W}{1+\operatorname{Nm}W},\qquad u=cq^2-7,\qquad
 B^2=(u^2-z)\big[(1-z)^2(a^2-z)^2-16z^2a^2\big].
\]
Here \(H\) varies on \(\mathcal A\), and \(a,B\) are the terminal coordinates. The full prepared packet supplies such a good split prime; the proof uses only one.

At \(p\), work in the two factors of \(\mathcal A(\mathbf Q_p)\). Take both slots of \(H\) in the reduction class of the corresponding \(R\), omitting the poles of the point functions. The abscissa of \(R\) is a unit in each slot because its norm is \(-1\). Hence \(F_H=1/x(H)\) is a unit there. In the first gate of each slot,
\[
 1+cF_H+c^2F_U^2,
\]
the three valuations are \(0,-1\), and \(2\bmod4\) (or \(+\infty\) for an absent term), by the pinned even valuation of a reciprocal abscissa at a good prime. Therefore this factor is polar. All other factors have nonpositive valuation by the same pinned parity argument, including a jet factor when its error vanishes. The opposite-embedding product places one of the first gates in each slot of \(W\). Thus the two slot valuations \(w_1,w_2\) of \(W\) are both negative. In particular
\[
 v_p(1+\operatorname{Nm}W)=w_1+w_2,\qquad
 v_p(q)\ge-\max(w_1,w_2)>0 .
\]
Consequently \(u\) is a unit and \(v_p(e)=v_p(z/u^2)=-1\). The terminal rejects the entire reduction neighborhood, including its projective points at infinity, by the odd-pole calculation. The chart exclusions do not empty this neighborhood: each relevant shifted multiplication map on an elliptic factor is nonconstant because \(m\ne0\). Its inverse image of the finite pole and identity set is finite.

There are also infinitely many failing *unprepared* cyclic references. Let \(L\) be the least common multiple of the two orders of \(R\) in the reductions at \(p\). Then \(H=[h]R\) satisfies the same local conditions for every \(h\equiv1\bmod L\), apart from finitely many undefined point-function values. The proof does not assert that these reference indices meet the original passing congruence conditions.

## 2. Function-field index and rational formulas

A nonempty \(p\)-adic open set of a smooth geometrically integral variety with a \(p\)-adic point is Zariski dense, as seen in local étale coordinates. A point of the terminal over \(\mathbf Q(\mathcal A)\) would therefore specialize on the indicated neighborhood after removing a proper closed set. Indeed, it is a rational section of the projective genus-one model over the nondegenerate open set: the four finite branch roots are distinct because \(z(1-z^2)\ne0\), and \(u^2-z\) is nonzero generically by the local computation. This contradicts the local rejection.

The same computation gives \(v_p(u^2-z)=-1\) throughout the neighborhood. Thus \(u^2-z\) is not a square in \(\mathbf Q(\mathcal A)\), since a putative square would specialize to a square outside its poles. The two infinity points give a closed point of degree two. If there were a closed point of odd degree, an integer combination of its divisor and the degree-two divisor would have degree one. Riemann–Roch in genus one would make that divisor linearly equivalent to an effective degree-one divisor, a rational point. Hence the index is two, and no finite odd-degree extension of the reference field can supply a point.

In fact a fixed finite list of rational formulas in \(H\) supplies witnesses at only finitely many cyclic indices \(h\) for a fixed \((m,c)\). For completeness, the density premise is intrinsic to this carrier. Over \(K\), the two factors of \(\mathcal A_K\) are the displayed curve and its conjugate. At the prime over \(7\) dividing \(3-\sqrt2\), the first is a ramified quadratic twist of \(y^2=x^3-x\), which has good reduction there; the conjugate is an unramified twist and has good reduction. Their rational \(\ell\)-adic Tate modules have different inertia actions, so the two factors are not isogenous over \(K\). A \(\mathbf Q\)-elliptic subvariety of \(\mathcal A\) would project nontrivially onto both conjugate factors and induce a \(K\)-isogeny between them. Therefore \(\mathcal A\) is \(\mathbf Q\)-simple. The two reductions of \(R\) above \(17\) have orders \(10\) and \(4\) (see the exact check alongside this note). Reduction on prime-to-\(17\) torsion is injective at both places, so \(R\) is nontorsion. The identity component of the Zariski closure of \(\mathbf ZR\) is a positive-dimensional abelian subvariety defined over \(\mathbf Q\), hence is all of \(\mathcal A\). Every finite-index subprogression is likewise dense. A given rational formula either defines a section or succeeds only on a proper closed subset of its domain. The first is impossible by the local proof, and Mordell–Lang makes the intersection of the latter with \(\mathbf ZR\) finite.

## 3. Elliptic factors of the score family

The reduced equation over the free score parameter \(q\) also has a geometric separation. More generally put \(z=dc\) and \(u=cq^2-d\) for fixed \(d\ne0\), and assume \(z\notin\{0,1,-1,d^2\}\). The two fixed genus-one curves
\[
 H_z:\ w^2=((z/d)q^2-d)^2-z,\qquad
 G_z:\ y^2=(a^2-z)^2-\frac{16z^2}{(1-z)^2}a^2
\]
have square leading coefficient. A section over the score line would yield an equivariant map \(H_z\to G_z\) on adjoining \(w\). Their \(j\)-invariants, with \(r=z/d^2\), are
\[
 j(H_z)=\frac{64(4-3r)^3}{r^2(1-r)},\qquad
 j(G_z)=\frac{16(z^4+14z^2+1)^3}{z^2(1-z^2)^4}.
\]
These follow by inserting \(I=b^2+12ac,\ J=72abc-2b^3\) for an even quartic \(a x^4+b x^2+c\) in the binary-quartic Jacobian formula. At an odd prime with \(v_p(z)<0\) and \(d\) a unit, the first invariant is integral and the second has valuation \(2v_p(z)<0\). Potential good reduction is preserved under geometric isogeny: pass to a common finite extension where the isogeny is defined and use the good-reduction criterion on the rational Tate modules. The elliptic factors therefore are not geometrically isogenous. When \(z\) is nonsquare, an equivariant map cannot be constant either: the sign involution on \(G_z\) fixes just the finite branch roots, contained in the two quadratics whose discriminant has class \(z\); the points at infinity are exchanged.

This geometric argument is not needed for the bad-neighborhood proof over the actual reference. It identifies why the free score cannot be solved by an isogeny construction. Keeping both free coordinates \(W=s+t\sqrt2\) does not give a new generic point: their field over \(\mathbf Q(q)\) is the function field of \((qs-1)^2-2(qt)^2=1-q^2\), a smooth geometrically integral conic. Over an algebraic closure, any map from that conic to the terminal is constant by Riemann–Hurwitz, and the constant descends.

## 4. A finite list of covers cannot handle a whole progression

Fix a finite list of finite dominant morphisms \(Y_i\to\mathcal A\), each with \(Y_i\) normal and integral. Suppose a terminal point is specified over each \(\mathbf Q(Y_i)\), to be evaluated on rational lifts where that formula is defined. Then for any prescribed infinite cyclic progression \(h\equiv h_0\bmod n\), some further infinite subprogression is missed by the entire list.

For an étale cover, it is enough to consider the case \(Y_i(\mathbf Q)\ne\varnothing\); choosing a rational basepoint makes it an abelian variety and the map a translated isogeny. Here a connected finite étale cover of an abelian variety, with a chosen rational point, is an abelian variety: geometrically this is the finite-index lattice description of covers of the complex torus, and the pointed group structure descends by uniqueness. Both varieties have good reduction at the selected \(p\) by the isogeny-invariance of good reduction. The isogeny and its quasi-inverse extend over the good models by the Néron mapping property, and the translation extends by properness. The reduced map is geometrically surjective, since the composition with the reduced quasi-inverse is a multiplication map. Take a preimage of the bad reduction class over a finite residue extension; smoothness of the source model gives a lift over the associated finite unramified extension of \(\mathbf Q_p\). Its image is in the required reduction class. We need not lift a prescribed point and do not require the extended isogeny to be étale on the special fibre. The resulting open set upstairs, after removal of the point-function poles, is nonempty and Zariski dense, and the negative odd valuation remains odd. A terminal point over \(\mathbf Q(Y_i)\) would specialize on that neighborhood, which is impossible. A cover with no rational point cannot supply any rational lift.

For the ramified covers, apply [Corvaja–Demeio–Javanpeykar–Lombardo–Zannier, Theorem 1.3](https://doi.org/10.1112/S0010437X22007746) to their translates by \(-[h_0]R\) on the base, and to the Zariski-dense subgroup \(\mathbf Z[n]R\). It gives a finite-index coset avoiding all rational images. Translating back gives the asserted subprogression. A fixed proper closed exceptional locus removes only finitely many indices from this subprogression, again by Mordell–Lang. The same proof applies to a family over any abelian variety with a dense cyclic subgroup if the local obstruction holds on a residue class and persists over every finite unramified extension at a prime of good reduction.

Neither this geometry nor the index computation rules out rational points after choosing a particular prepared cyclic reference. They do not lower or bound below the variable count of a different construction.

References: [Fisher, *On binary quartics and the Cassels–Tate pairing*, §2](https://link.springer.com/article/10.1007/s40993-022-00376-z); [Serre and Tate, *Good reduction of abelian varieties*](https://annals.math.princeton.edu/1968/88-3/p05); Silverman, *The Arithmetic of Elliptic Curves*, Prop. VII.5.5; [Bosch–Lütkebohmert–Raynaud, *Néron Models*](https://link.springer.com/book/10.1007/978-3-642-51438-8); [Faltings, *Diophantine approximation on abelian varieties*](https://doi.org/10.2307/2944319).

Run `node check_reference_index.mjs` to verify the two reduction orders and the invariant formulas on 1,145 exact integer pairs. The argument above is not restricted to these fixtures.
