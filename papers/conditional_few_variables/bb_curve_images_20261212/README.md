# Rational images of the BB surface cannot compress the eight-line pole to a curve

**Main result.** The [Brauer kernels](picard.md) and [geometric sign test](real.md) show that for the ordinary and aligned BB surfaces any rational image of relative dimension at most one has a rational section on the generic base. This holds for the eleven-variable detector and the quartic constructions in 42, 43 and 44 variables. Such a receiver would accept all rational inputs outside a finite set. The obstruction applies to recoding a complete surface by rational formulas, even when they depend on all source variables. It leaves open genuinely new lower-dimensional families. The separate individual plus-class variants are treated in [the kernel proof](picard.md) for the eight-line base.

**Independent proof for eleven variables.** [The local-to-global argument](local.md) removes the local implication assumption for the two surfaces in (1). Every relative rational image of dimension at most one admits rational solutions for all but finitely many rational inputs, even with open guards. The first three sections below supply the geometry and norm identity for that proof. The remaining sections also give the separate obstruction using only one selected prime. The [sign quotients](sign_quotients.md) retain two dimensions and are still candidates for reducing quadratic equation costs.

**Scope.** This note addresses the [eight-line detector](../eight_lines_20261212/README.md), including its [scaled version](../eight_lines_20261212/scaled.md), at the 12 December 2026 baseline `100ebd6c133b375406cf87cf65b729d2703e33cf`. The point roles, their contact and the local implication at consumed primes stay fixed. A rational image may use **all** earlier and point data in its formulas. A rational image of the Bhargava–Burungale (BB) surface, or of its [aligned cover](../../pole_parameters/aligned_bb_pole_20261210/README.md), of relative dimension at most one cannot give such a receiver. This is a restriction on a method of producing rational witnesses. It leaves open unrelated genus-one families, novel source systems and a change of soundness argument. It gives no new defining-polynomial count.

The proof uses the carrier and ordered arithmetic inputs of the [carrier audit](../../../docs/audits/compact_quartics_20261212/README.md), in particular [Sun v5, Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7) and [Bhargava–Burungale v2, Lemma 2.2 and Theorem 2.3](https://arxiv.org/html/2611.16130v2#S2). Those external results are taken as in the project. The construction of the defining eight-line family is conditional on Alpöge's. The argument here uses its integer-witness direction and a local comparison, with no new height conjecture. The proof of the obstruction needs no Vojta inequality once those data are fixed. The recurrence step extends the [finite-cover obstruction](../fast_ramified_pole_obstruction_20261210/README.md) to a particular class of positive-dimensional images.

## 1. Statement

Use the carrier
\[
 K=\mathbf Q(\sqrt2),\quad E:y^2=x^3-(3-\sqrt2)^2x,\quad
 S=\operatorname{Res}_{K/\mathbf Q} E,\quad
 G=(1+\sqrt2,2\sqrt2)\in S(\mathbf Q).
\]
Every nonzero multiple of \(G\) generates a Zariski-dense subgroup, by the simplicity and nontorsion arguments in the carrier audit. On the open chart of
\[
 \mathcal B=\mathbf A^1_X\times S_A\times\mathbf A^1_z\times S_H\times S_U
\]
retain the point and contact guards of the detector. To avoid a collision of notation use \(R\) for the *physical* pole numerator and \(T\) for its normalizer. They equal \((7cF^8,t)\) in the original construction or \((7cF^4,t)\) in the scaled version. In particular \(R\) is independent of \(U\). Put \(D=T^2-R\), restrict to \(RTD\ne0\), and write \(b=R/T^2\). The restriction discards no prepared integer witness. Over \(M=\mathbf Q(\mathcal B)\), consider either surface
\[
 \begin{array}{ll}
 \mathcal X:& Z^2=D(s^4-R^2)(w^4-R^2),\\[2mm]
 \mathcal Y:& A_+^2=(s^2+R)(w^2+R),\qquad
 A_-^2=D(s^2-R)(w^2-R).
 \end{array}                                                    \tag{1}
\]
Scaling the BB parameters at \(b\) by \(T\) and the root by \(T^5\) gives \(\mathcal X\). The reciprocal change of variables to the detector's factors \(1-49c^2v^4\) is birational on the corresponding nonzero open. For example \(s=F^{2}/v\) in the scaled version gives \(s^4-R^2=F^8(1-49c^2v^4)/v^4\).

A proposed receiver is a finite-type family over \(\mathcal B\) with algebraic equations and open guards. All its rational witness coordinates, including any finite root choices, are understood as part of the family. Suppose every rational solution implies, at every retained simple prime,
\[
                    2v_p(T)<v_p(R)=-1 .                            \tag{2}
\]
In fact it suffices to assume the resulting paired-formality implication in §5. A fixed finite set of primes can be omitted. A **rational image** means a rational map over \(\mathcal B\) from one surface in (1) into the receiver, defined on a nonempty Zariski open, with image satisfying the guards. The dimension is the transcendence degree over \(M\) of the field generated by its output coordinates. We allow a map with smaller image than the whole receiver and allow rational formulas with denominators.

**Theorem.** No such rational image has dimension at most one. A finite list of such recipes does not help. This excludes dropping a free BB coordinate by rationally recoding BB witnesses over the unchanged source while retaining (2). The statement is independent of whether the recipe is surjective on the proposed receiver.

There is an extension to the individual plus-class lift
\[
 \mathcal Y_\beta:\qquad a^2=(s^2+R)/\beta,\quad
 d^2=(w^2+R)/\beta,\quad A_-^2=D(s^2-R)(w^2-R)                     \tag{3}
\]
if \(\beta=2R\) or \(2\) up to a nonzero square, provided that the requisite true base tuples with rational lifts are Zariski dense as in §4. In particular \(\beta=2R\) works in the aligned BB argument when every prime of \(\operatorname{sqf}(b)\) splits in \(\mathbf Q(\sqrt2)\). We make no such additional assertion about the fixed primes of the eight-line detector. The extension requires the indicated density hypothesis. The surfaces (1) require no extra individual-class hypothesis.

## 2. The only possible curve is a conic

Each surface is geometrically integral. For (1) and (3), the squareclasses in the defining equations are independent even over algebraically closed constants. For example the simple factors above \(s^2=R\), \(s^2=-R\), \(w^2=-R\) separate the three classes of (3). The other cases use the corresponding subsets of tests. Monic equations give the free square-root basis over the polynomial ring, so there are no vertical components of these affine surfaces.

Over an algebraic closure, \(\mathcal X\) is dominated by the product of the two curves \(u^2=s^4-R^2\) and \(v^2=w^4-R^2\) via \(Z=\sqrt D\,uv\). The simultaneous sign change fixes the surface coordinates. Each smooth completed curve has genus one, and its sign change acts by minus one on its regular differentials because the quotient has genus zero. For \(\mathcal Y\) and \(\mathcal Y_\beta\), use the two curves with both square roots of \(s^2+R,s^2-R\) and of \(w^2+R,w^2-R\), respectively. Each degree-four map to the line has four branch values, each with two points of ramification index two, and no ramification at infinity. Its genus is one by Riemann–Hurwitz. Simultaneously changing just the two minus-root signs fixes the target coordinates and acts by minus one on each curve's differentials, since the quotient retaining the plus root is a conic.

Thus on the smooth completed product the invariant subspace of regular one-forms under the indicated involution is zero. Any dominant rational map from the surface to a smooth proper curve of positive genus would give a nonzero invariant regular one-form by pullback. Indeed the composite from the product is defined in codimension one by properness, and its pulled-back form extends over codimension two on the smooth product. Separability in characteristic zero ensures nonvanishing. This proves the claim without any assertion about specializations of elliptic ranks.

Replace the image by its closure and keep the open on which its equations and guards hold. Dimension zero gives an \(M\)-point because \(M\) is algebraically closed in the function field of the geometrically integral surface. In dimension one its smooth projective model is a geometrically integral genus-zero curve, hence a smooth conic \(C/M\) by the anticanonical embedding. A nonempty open of the conic maps to the guarded image. This birational description can be spread after shrinking the base, as all maps and identities use finitely many rational functions. In particular a nonempty fibrewise open of the conic suffices at every remaining base point. If \(C\) already has an \(M\)-point, its parametrization supplies a rational section into the guarded image on some base open, just as in dimension zero.

Otherwise the conic splits over \(M(\sqrt R)\). To see this, the surface has a smooth point over that extension. Set \(s=\sqrt R\) and choose \(w\) away from the four roots in \(\mathcal X\). For (3), the first plus root exists because \(2R/\beta\) is a square in the extension. The conic for \(w,d\) has the point \(w=\sqrt R\) and hence infinitely many points, so choose \(w\) avoiding the four roots. This also supplies a smooth point for \(\mathcal Y\) via the plus product. At the vanishing minus root the derivative in \(s\) is nonzero and the plus roots are nonzero. A rational map into a proper curve specializes at a smooth rational source point by the Lang–Nishimura lemma. Here one can see this by taking a formal arc through the point with rational tangent data and generic point in the domain, then using properness over the power series ring. Such an arc is obtained in smooth local coordinates by choosing a line on which the first nonzero homogeneous part of a denominator does not vanish. This proves splitting even if the original formulas are undefined at those particular points.

A nonsplit conic split by \(M(\sqrt R)\) admits the model
\[
                          y^2-Rv^2=f w_0^2,\qquad f\in M^*.          \tag{4}
\]
Indeed if \(B\) is its quadratic form, write a nonzero isotropic vector over that extension as \(P+\sqrt R\,Q\). The vectors are independent, orthogonal and satisfy \(B(P)=-R B(Q)\ne0\). Diagonalizing the complement gives (4). In particular there are rational functions \(y,v\) on the surface with \(y^2-Rv^2=f\), after working in the affine chart \(w_0=1\). Dominance ensures this chart is available.

## 3. An elementary norm recurrence on the last carrier

Fix rational earlier data \((X,A,z,H)\) at which the identities of §2 restrict over the generic last point. Denote by \(R\in\mathbf Q^*\) the resulting constant. In the application it has odd valuation, so is nonsquare. Write \(L=\mathbf Q(\sqrt R)\) with involution \(\sigma\) and \(F_U=\mathbf Q(S_U)\).

**Divisor parity.** At every prime divisor \(P\) of \(S_U\) with \(R\) nonsquare in \(\kappa(P)\), the order of \(f\) is even. At the discrete valuation of \(P\) the nonzero rational constants are units. If \(T\) is integral then \(D=T^2-R\) is a unit. If \(T\) has a pole then \(D/T^2\) is a unit, so divide the minus root or the product root by \(T\) in that model. After this change each surface has geometrically integral reduction. This follows by exactly the disjoint simple factors used in §2, because both \(R\) and the new discriminant factor are units in residue characteristic zero. In (3) remove the square in \(\beta\) first.

More explicitly, extend the valuation by the Gauss valuation on the independent variables \(s,w\) and adjoin the displayed square roots. Their independent residue squareclasses give a valuation above it with ramification index one and geometrically integral residue function field over \(\kappa(P)\). This follows by adjoining the monic roots one at a time, with irreducible separable reduction at each stage. In particular \(R\) remains nonsquare in that field. In the identity \(y^2-Rv^2=f\), the extended valuation of the left side equals \(2\min(\operatorname{ord} y,\operatorname{ord}v)\), including a zero summand. This proves the parity claim. Divisors with \(T^2=R\) residually already have \(R\) square and need no parity argument.

**Recurrence.** Take \(U_0\in S(\mathbf Q)\) where \(f\) is a regular unit and the conic (4) has a rational point. Replace \(f\) by \(f_0(V)=f(U_0+V)\), which preserves divisor parity. On \(S_L\) there is a divisor \(J\) with
\[
              \operatorname{div}(f_0)=J+\sigma J.
\]
For a nonsplit divisor take half its multiplicity. For a split pair put the whole multiplicity on one member. The constant quadratic extension is étale, so these exhaust the cases. The support avoids the origin. On the smooth variety these are Cartier divisors. The theorem of the cube gives
\[
 [4]^*J\sim10J+6[-1]^*J\sim
                  (1-\sigma)(5J+3[-1]^*J).
\]
Here \([n]^*J\sim n(n+1)J/2+n(n-1)[-1]^*J/2\) for line bundles on an abelian variety, and \(\sigma J\sim-J\). These equivalences hold over \(L\). Thus there is a function \(g\in L(S)^*\) with
\[
 \operatorname{div}g=[4]^*J-(1-\sigma)(5J+3[-1]^*J).
\]
It is a regular unit at the origin since all displayed supports avoid it. Adding the conjugate identity proves
\[
                     f_0([4]V)=c_0 g(V)\sigma(g)(V),\qquad
                     c_0\in\mathbf Q^* .                            \tag{5}
\]
Indeed a rational function on a proper geometrically integral variety with zero divisor is constant. The given rational point of (4) lies in \(w_0\ne0\) because \(R\) is nonsquare. Thus \(f_0(0)\) is a norm, and evaluating (5) at zero shows that \(c_0\) is a norm as well. This gives solubility for every rational \(V\) in a nonempty open. At any such point the conic is parametrized by a rational line, so every nonempty open of it has a rational point. In particular all the retained open guards can be imposed.

## 4. The rational domain meets actual integer data

Here one needs only the full set of ordered choices of the original construction. No assertion about a deliberately sparse selection of one witness per integer is needed.

For every nonzero integer \(m\) take \(A=[m]G\). The ordered construction in [§5](../eight_lines_20261212/README.md) and its refinements gives infinitely many distinct \(z\) with selected simple split primes avoiding **any additional fixed finite set**. Indeed its prescribed ratio tends to infinity. For each such sufficiently large choice there are infinitely many \(h\) with \(H=[h]G\), \(U=[mh]G\). The congruences specify a progression, its real orbit returns infinitely often to its chosen open patch, and the original point guards remove only finitely many indices. Every infinite set of these multiples is Zariski dense in \(S\), by Mordell–Lang and density of each nonzero-step progression. All such tuples have \(0<b<1\) and the full BB preparation.

The base tuples just described are Zariski dense in \(\mathcal B\). For each \(m\) their closure contains every \(z\) and the entire graph \(U=[m]H\) over \((X,A)=(m,[m]G)\), by the two successive infinities. For any residue class \(m=r\pmod n\), the pairs \((m,[m]G)\) are dense in \(\mathbf A^1\times S\). Indeed after translation their closure is the algebraic subgroup generated by \((n,[n]G)\) in \(\mathbf G_a\times S\), projecting onto both factors. Its kernel above \(S\) is a subgroup of \(\mathbf G_a\). If trivial it would be isomorphic to \(S\) in characteristic zero and could not project onto the additive group. Thus it contains \(\mathbf G_a\) and is the full product. Removing finitely many integers has no effect on density.

For any geometric torsion point \(H\) of order \(n\), restricting those graphs to \(m=r\pmod n\) therefore puts the whole earlier product over \((H,[r]H)\) in the closure. Torsion is dense in \(S\), so for each integer \(r\) this holds for the whole graph of \([r]\). These graphs together are dense in \(S^2\): above every nonzero \(H=[j]G\) their second coordinates are dense, and those first coordinates in turn are dense. This proves the base assertion.

For completeness the lifts to either surface (1) are also dense over every such rational tuple. The aligned proof gives a common pair of twists \(E_n,E_{nk}\) for \(k=\operatorname{sqf}(1-b)>1\), with nontorsion rational points of abscissa class \([b]\) and the same normalized second Kummer class. Independently taking odd multiples preserves both squareclasses. The formula \(s^2=R(x+n)/(x-n)\) for the first point and its analogue for the other give infinitely many distinct rational parameters in each factor, since the abscissas are infinite and the fractional-linear transformations invertible. Every pair lifts to (1), with both products nonzero, by the BB identities and alignment. For \(k=1\), take a positive auxiliary prime \(k'\equiv1\pmod{8\operatorname{sqf}(b)}\) and use the point from \(E_n\) for both factors with independent odd multiples. The same argument applies because \(1-b\) is a square. Thus the rational projections to \((s,w)\) contain a product of two infinite sets. The finite maps to that plane and geometric integrality give density on the surface. The same reasoning applies to (3) when individual plus classes are supplied as indicated in §1.

Consequently any fixed nonempty rational domain on (1) meets genuine integer data. To justify the specialization in §3, shrink the base so all fixed rational identities and nonempty open conditions of §2 persist. For the functions on (1), reduce their numerators and denominators in the square-root basis over \(M(s,w)\) and retain nonzero coefficients of the polynomials in \(s,w\) as necessary. A nonempty open remains because there are only finitely many expressions. At a selected point in this open the identities also hold over the whole generic \(S_U\) with the earlier data fixed, since they are identities of rational functions and all specialized denominators are generically nonzero there. In the conic case choose the true tuple so that \(f\) is a regular unit at \(U_0=[mh]G\). The rational map on an actual BB lift then supplies the required conic point. Equivalently a smooth rational source point and properness of the conic suffice by the specialization argument in §2.

## 5. Contradiction at a single selected prime

Fix one of the selected primes \(p\) after excluding the fixed bad set and the finitely many primes where \([4]G\) reduces to the identity in either slot. At this prime \(X,F\) are units, \(v_p(c)=-1\) and \(v_p(R)=-1\). The paired local comparison of [§§3–4](../eight_lines_20261212/README.md), or its [homogeneous](../eight_lines_20261212/homogeneous.md) and [scaled](../eight_lines_20261212/scaled.md) versions, gives the following consequence of (2). In an orientation of the split slots, \(H,U\) reduce to the identity in the first slot and \(H-G,U-A\) reduce to the identity in the second. Its proof uses the point equations, the noncancellation of the two tests and the normalizer inequality. It does not need the existence of the BB roots once (2) is known. The orientation is unique because \(G\) does not reduce to the identity. Fix it using the true tuple.

Keep \(X,A,z,H\) fixed and replace \(U_0\) by
\[
                       U'=U_0+[4k]G,
\]
where \(k\equiv1\) modulo the reduction orders of \([4]G\) in both slots. There are choices avoiding all open failures in §3 and in the original base, since any such progression of \([k]G\) is Zariski dense. In the rational-section case of §2 one simply avoids its own closed failures. In the nonsplit case (5) supplies a soluble conic and thus a rational point in the guarded receiver. The same prime is still consumed. Its prescribed first slot for \(U'\) is no longer formal, and the opposite orientation is still precluded by \(H\). This contradicts (2) and proves the theorem.

The obstruction concerns the **old prime-by-prime implication**. The modified tuple still has an integer input. The separate [local-to-global proof](local.md) obtains a noninteger projection without that implication for the two surfaces in (1). The proof also does not apply to a rational recipe that needs an extra independent algebraic extension of the generic BB function field, a further equation cutting down the BB surface before applying the recipe, or a differently chosen point source.

## Reproduction and references

Run `python -B check.py` from this directory. The standard-library checker verifies independence of the geometric branch classes, both scaled BB transformations, an aligned BB example and odd multiples, the divisor coefficients, norm recurrence examples from elliptic tangents, and the incompatible reduction move on split primes. The checks are illustrative. The geometric extension and divisor proofs, density and the arithmetic inputs are separate.

For the theorem of the cube and its multiplication formula see Milne, [*Abelian Varieties*](https://www.jmilne.org/math/xnotes/AVs.pdf), Corollary 6.6. For the subgroup and Mordell–Lang uses see the carrier audit linked above. The paired source, aligned-cover argument and the BB formulas have the project and external attributions in the opening paragraphs. The first proof and checker are due to Astra 6.3 Persistent in the terminal investigation, with lead review. The sign analysis is due to the independent conics investigation using the same model. The independent local-to-global argument and sign extension are by the lead. The kernel proof is by Astra 6.3 Persistent with lead review. Run all five scripts in this directory with Python 3.12. The sign quotient checker uses SymPy 1.14.

```sh
python -B check.py
python -B check_local.py
python -B check_picard.py
python -B check_real.py
python -B check_signs.py
```
