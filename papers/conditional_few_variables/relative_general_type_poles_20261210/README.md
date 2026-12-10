# Relative general type, Vojta, and dimension lowering of pole witnesses

## Result and scope

Assume the fixed-degree, empty-boundary Vojta inequality used in
[fast_ramified_pole_obstruction_20261210](../fast_ramified_pole_obstruction_20261210/README.md).
Here the discriminant has its absolute degree-normalized meaning.
There is an exact dimension-lowering mechanism for rational witness
families whose canonical divisors are big in the fast-carrier
direction. In relative witness dimension at most one, it leads to
a new obstruction, not to a complete smaller receiver.

In particular, on the actual signed eight-by-six canonical
family, a proposed one-parameter pole whose generic fast total
space is of general type cannot preserve the old negative-odd
exclusion and infinitely many canonical integer witnesses.
This includes the possibility that all witnesses lie in the
exceptional set of Vojta. The hypothesis concerns the *total
space over the fast carrier*, not just the genus of a curve
fiber of the pole.

## 1. A relative dimension-lowering lemma

Work over a fixed number field \(k\). Let \(B\) be a smooth
projective geometrically integral variety with ample height
\(h_B\), \(S\) an abelian variety, \(G\in S(k)\) a point whose
cyclic subgroup is Zariski dense, and \(L_S\) a symmetric ample
line bundle. Suppose that a sequence
\[
 (b_i,[n_i]G)\in (B\times S)(k)
\]
is generic (every proper closed subset contains only finitely
many of its terms), with \(|n_i|\to\infty\) and
\(h_B(b_i)=o(n_i^2)\).

Let \(Y^\circ\) be an integral locally closed witness variety
with a morphism to \(B\times S\), dominant of generic fiber
dimension \(d\). Use a smooth proper resolution \(Y\) of a
projective compactification of its graph, with morphisms
\(\pi:Y\to B\), \(f:Y\to S\). Suppose the canonical class of
its smooth geometric generic fiber over \(B\) is big. Then,
outside a fixed proper closed subset of \(Y^\circ\), there
are only finitely many indices of the sequence admitting a
\(k\)-rational lift. In particular, if infinitely many indices
admit lifts, they admit them in a finite union of subvarieties
of generic witness dimension at most \(d-1\), after removing
a proper closed subset of the base.

Proof. Take the resolution to be an isomorphism over a dense
smooth open of \(Y^\circ\). Include its complement among the
proper exceptional subvarieties; this handles rational points
on singular loci without assuming that they lift rationally
under resolution. On \(Y\), choose an ample divisor \(L\).
The restriction of \(K_Y\) to the generic fiber of \(\pi\)
is its canonical class. By bigness, for some \(a>0\) the
restriction of \(aK_Y-L\) has a nonzero section. This can be
taken over \(k(B)\) by scalar extension for coherent
cohomology, or separately on the components over a finite
extension if necessary. Clearing its poles on the base gives
an effective divisor
\[
 E\sim aK_Y-L+\pi^*(cA_B)
\]
for a sufficiently ample multiple \(cA_B\) on \(B\).
One justification is to extend the generic section in the
direct image of the line bundle and twist by a sufficiently
ample line bundle on the projective base; the resulting
nonzero global section has the indicated divisor.

Off its support the height inequality is
\[
 h_L(y)\le a h_{K_Y}(y)+c h_B(\pi(y))+O(1).
\]
Apply Vojta to \(Y\) with empty boundary, ample divisor \(L\)
and \(\epsilon<1/(2a)\). For \(k\)-rational points the
discriminant term is constant. Off the additional proper
Vojta exception,
\[
 h_L(y)\le 2c h_B(\pi(y))+O(1).
\]
Functorial height bounds for \(f\) now imply
\[
 n_i^2\widehat h_{L_S}(G)+O(1)
 \le C h_L(y_i)+O(1)
 \le O(1+h_B(b_i)).
\]
The canonical height on the left has positive leading
coefficient, since \(G\) is nontorsion. This contradicts the
slow-base hypothesis for sufficiently large \(i\).

The proper exceptions, projected back onto \(Y^\circ\) using
the isomorphic open, together with the original excluded
locus, have dimension at most \(\dim Y^\circ-1\). Decompose
them into their finitely many irreducible components. A
nondominating component maps into a proper closed subset of
\(B\times S\), hence can carry witnesses for only finitely
many sequence terms. Each dominating component has generic
fiber dimension at most \(d-1\). Fiber-dimension jumps of these
fixed components can likewise be discarded on a proper
base locus. This proves the assertion.

Only fixed models and Vojta over the fixed ground field
are needed for this lemma. It is an exceptional-locus theorem,
not a rational-point existence theorem. A version for lifts
of bounded degree works with an additional \(o(n_i^2)\)
absolute logarithmic discriminant budget. The sequence
hypothesis can also be used uniformly whenever the fast/slow
height comparison holds uniformly for all chosen witnesses.

## 2. Application in witness dimension one

Retain the hypotheses, point and contact guards of the
[fast-orbit theorem](../fast_ramified_pole_obstruction_20261210/README.md)
and the [signed receiver](../denominator_discard_degree_20261209/README.md).
For every successful canonical tuple
\[
 X=m,\quad A=[m]G,\quad H=[h]G,\quad U=[mh]G
\]
its consumed radical \(R\) satisfies \(R=o(h^2)\),
\(m^2=O(1+R)\), and \(h(z)=O(1+R)\) along any sequence of
distinct integer inputs (the common-reduction argument of
that theorem). These facts do not use the BB completeness
theorem. The earlier-data tuple \((m,A,z)\) admits a generic
subsequence on a minimal irreducible closed locus \(B_0\);
the height-hierarchy argument gives genericity of the full
base on \(B_0\times S_H\times S_U\), and the height on a
fixed model of \(B_0\times S_H\) is \(O(h^2)=o((mh)^2)\).

Suppose a fixed finite menu of proposed algebraic poles has
relative witness dimension at most one **on this retained
base**, satisfies the old pole exclusion at every rational
solution on its guards, and admits rational witnesses on
infinitely many distinct canonical inputs. Assume that for
every dominating relative-dimension-one component of the
menu its smooth proper geometric generic fiber over the
earlier base \(B_0\times S_H\) (including the \(S_U\)
direction) is of general type. Then such a menu is impossible.

Indeed restrict and decompose over the retained base.
Components of dimension zero already have generically
finite projection. For the one-dimensional components
apply Section 1 with fast carrier \(S_U\). All remaining
successful witnesses lie in finitely many generically finite
subvarieties of the original guarded menu. For each,
normalize a proper model over the base and shrink to a
dense base open over which it is finite and the original
open point data lift back rationally. The shrinking is
permitted because the base sequence is generic. All retained
rational lifts are still original solutions and hence obey
the old local exclusion. The original fast-orbit theorem now
applies: a generically ramified cover is excluded by Vojta
and the moving-base discriminant bound, whereas a generically
etale cover admits the forbidden arithmetic progression in
\(U\). To see that the new open restrictions do not invalidate
that last step, fix one successful earlier tuple outside the
proper earlier-base exceptional loci. The inverse images of
the retained guards are nonempty opens of the translated
isogeny fiber. The lifted arithmetic progression is dense
and can be restricted to the required residue progression
at a consumed prime while avoiding these closed failures.
A proper locus introduced by normalization is included in
these same fixed open restrictions.

This argument also handles the rational points initially
outside the smooth locus in Section 1: they are components of
the proper exceptional subvariety, not witnesses assumed
to lift to a resolution. The finite-cover argument uses the
bounded-degree Vojta input only at the subsequent finite
cover stage, as in the original theorem.

## 3. Consequences and limits

For a two-parameter receiver to which the general-type
hypothesis of Section 1 applied, the lemma would reduce
the generic witness dimension to at most one on the
canonical sequence. It would be necessary to encode the
exceptional components and ensure completeness at *every*
integer input, including a finite correction, before
asserting any new ordinary-variable count.

The original BB surface over its scalar has a geometric
Kummer fiber of Kodaira dimension zero. The
[aligned square-class augmentation](../../pole_parameters/aligned_bb_pole_20261210/README.md)
is likewise dominated fiberwise by a product of genus-one
curves. Hence neither is covered by the required relative
bigness over the earlier base: bigness of a canonical divisor
would restrict to bigness on general fibers over the fast
carrier, which is impossible on those fibers. A logarithmic
version with a boundary would require a separately controlled
counting term involving the pole parameters. No such bound
is established here.

This rules out a specified class of general-type
one-parameter proposals on the actual canonical image,
not all one-parameter poles. A non-general-type family
with genuine rational realization, a different canonical
source, or a new soundness argument not requiring the old
prime-by-prime pole implication remains open. There is no
change to the 11-variable unrestricted or 44-variable
quartic records, and no new minimality claim.

