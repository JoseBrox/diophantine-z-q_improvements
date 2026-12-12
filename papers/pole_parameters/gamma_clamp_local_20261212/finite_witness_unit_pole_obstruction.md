# Finite algebraic witnesses cannot uniformly separate units from odd poles

Let \(L\) be a number field and \(c(t)\in L(t)^\times\) have a pole of odd order at \(t=0\). Consider a fixed finite collection of algebraic witness spaces over the \((t,u)\)-plane, with generically finite maps on their dominant components. A witness is a point in one of these spaces satisfying the specified Zariski-open guards. In a split comparison the parameter \(u\) may represent a polar path, for example \(V_1=1/u,\ V_2=\lambda/u\) for a fixed nonzero \(\lambda\).

The following two requirements are incompatible:

* At every sufficiently large rational prime splitting completely in \(L\), each generic unit residue of \(t\) has local witnesses with \(t\) in that residue class and nonzero \(u\) arbitrarily close to zero. Here “generic” means outside a fixed finite algebraic exclusion, spread out at good primes, in particular excluding zeros and poles of \(c\). Completeness is required on a dense open part of the base; near \(u=0\) the witnesses cannot rely solely on base curves that do not dominate the plane.
* At every such prime and any \(t\) with \(v_p(c(t))\) negative odd, there are no local witnesses for all sufficiently small nonzero \(u\), with \(t\) fixed.

The obstruction is local. It does not assert that the actual comparison scores of a Diophantine construction range independently over the chosen polar path. It does not exclude positive-dimensional algebraic witnesses, valuation guards restricting that path, or completeness required only on a smaller arithmetic family.

## Specializing the witnesses to the polar boundary

Discard components that do not dominate the plane and normalize \(\mathbb A^2_L\) in each of the remaining function fields. This gives a finite union of finite normal surfaces over the plane. On a dense open of each component, the normalization and the original witness space are birationally identified over the base, and the original guards hold. Shrinking the base by a proper closed subset ensures this identification for its inverse image: in a finite model the image of the excluded proper closed locus is proper. At \(u=0\), let \(D_j\) be the reduced divisor components of the finite models, and \(W_j\) their normalized curves finite over the \(t\)-line. Each such divisor dominates that line. By deleting finitely many \(t\)-values one can use smooth disjoint boundary curves on the surfaces, with the maps \(W_j\to\mathbb A^1_t\) finite étale there. The surface singularities and the discrepancies between a divisor and its normalization are also avoided there. These properties spread out at good primes. The reduced boundary over the open \(t\)-line is the union of the reductions of these curves, as a set; any boundary multiplicities are immaterial.

Continuity of \(c\) shows it is a unit for any \(t\) in a residue avoiding its reduced zeros and poles. At such a residue, take a local witness with \(u\in p\mathbb Z_p\setminus\{0\}\) and base in the birational identification. By finiteness the lift to the normalized plane model extends over \(\mathbb Z_p\). Its reduction is an \(\mathbb F_p\)-point of some \(W_j\) above the specified residue of \(t\). Consequently the reductions of the \(W_j\) jointly cover every remaining generic residue.

## Finding an unramified branch at the odd pole

Pass to a finite extension of \(L\) containing the constants of a joint Galois closure of the function fields of the \(W_j\), and use just rational primes splitting completely in this extension. Over the \(t\)-line with finitely many values deleted, the resulting joint Galois cover is geometrically connected. Its group acts on the disjoint union of the sheet sets of the \(W_j\). After good reduction the cover is still geometrically connected with this same action.

If some element of the group fixed no sheet in this union, it would occur, up to conjugacy, as the Frobenius at some generic \(t\)-residue for every sufficiently large such prime. Indeed, twist the Galois cover over the finite field by that group element. The twist has the same geometric genus, and Hasse–Weil gives a rational point away from the deleted fibres for all sufficiently large primes. Its image has the desired Frobenius class, up to inversion according to the twist convention; inversion does not affect the fixed-point condition. Such a residue has no rational point in any \(W_j\), contrary to the preceding covering property. This is the finite-field covering argument used in [Guralnick–Tucker–Zieve, *Exceptional covers and bijections on rational points*, §3](https://websites.umich.edu/zieve/papers/imrn.pdf). The twist has \(p-O(\sqrt{p})\) points and bounded degree over the base, so the contradiction persists if completeness misses \(o(p)\) residues along an unbounded sequence of good primes splitting the joint constant field.

In particular a generator of geometric inertia over \(t=0\) fixes a sheet of some \(W_j\). In characteristic zero this inertia is cyclic; the size of its orbit on a sheet is the ramification index of that branch. Thus there is an unramified branch of some \(W_j\) over \(0\).

## Deforming a local point along that branch

Choose a sufficiently large good rational prime splitting completely also in the residue field of the unramified branch. The map from the normalized curve to the \(t\)-line is étale at that branch. Hensel's lemma, or the local-field inverse function theorem, therefore gives points \(w\in W_j(\mathbb Q_p)\) over \(t=p^k\) for all sufficiently large \(k\). Choose \(k\) odd, large enough also to give
\[
 v_p(c(p^k))=k\,\operatorname{ord}_{0}(c)<0
\]
odd, and avoid the finitely many bad \(t\)-values. The point \(w\) is now on a smooth single boundary component in a smooth normalized surface, with \(dt\) nonvanishing along that component. Use \((t,s)\) as local analytic coordinates, with \(s=0\) the boundary curve. In that neighborhood \(u=s^e U\) with \(e\ge1\) and \(U\) an analytic unit.

Keeping \(t\) fixed and taking nonzero \(s\) arbitrarily small gives an arbitrarily deep sequence of nonzero \(u\) with local witnesses. The dense open guards can be retained: after excluding finitely many \(t\)-values, their complements have only finitely many points on the fixed local fibre. This contradicts negative-odd rejection. The argument does not prescribe \(v_p(u)\) modulo \(e\), or its squareclass. Accordingly the rejection hypothesis must apply throughout the deep polar path, not just for a separately prescribed sequence of transverse parameters.

## Scope for square tests and split charts

A finite menu of conjunctions of rational square tests and nonvanishing guards is a finite collection of generically finite covers. It is included in the theorem. For rational tests on a free pair \((V_1,V_2)\), a generic choice of \(\lambda\) in \((1/u,\lambda/u)\) retains all the nonzero rational formulas under restriction. For the scalar contact itself one can use \(c(t)=1/t\). The theorem also applies to a free oriented number-field contact chart if a fixed algebraic transverse path makes exactly one conjugate slot have a simple pole, the other slot stays regular and nonzero, and the stated foreign-unit completeness holds along that path. The chart and the actual score values still have to be checked before invoking this conclusion.
