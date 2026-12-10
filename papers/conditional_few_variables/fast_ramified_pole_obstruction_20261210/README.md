# A fast-orbit ramified-cover obstruction for actual canonical pole witnesses

## Result and scope

Conditional on Alpöge's, specifically the bounded-degree Vojta inequality
with empty boundary and discriminant term, and retaining the signed
eight-by-six receiver's arithmetic hypotheses, **no finite algebraic
replacement of its two free BB pole parameters can preserve canonical
completeness at infinitely many distinct integers and the original
negative-odd-pole exclusion**.

This addresses the actual canonical image, not just the set of all
prepared rational scalars. It allows arbitrary finite menus, arbitrary
fixed degrees, dependence on all point roles and the contact, and
one chosen successful lift per integer. It is not a lower bound for
arbitrary Diophantine definitions: a different point architecture,
a proof not requiring the old local parity implication, or a genuine
positive-dimensional pole fiber remains possible.

The finite-cover hypothesis means finite over the retained base on
the guarded charts, as for a tower of monic finite algebras. A system
merely generically finite over the full ambient base but with
positive-dimensional exceptional fibers is not covered on those
fibers. Nonzero guards are allowed; they must not include a hidden
nonalgebraic integrality or parity predicate.

## 1. Fast cyclic orbits on ramified covers

Let k be a number field, B a smooth projective geometrically
integral variety over k with an ample absolute logarithmic height h_B,
S a constant abelian variety, and G in S(k) with Zariski-dense cyclic
subgroup. Let b_i in B(k), n_i nonzero integers with |n_i| tending to
infinity, and suppose

    h_B(b_i) = o(n_i^2),

and (b_i,[n_i]G) is a generic sequence in B x S (each proper
geometric closed subset contains only finitely many terms).

Let f:V->B x S be a finite dominant map from an integral normal
projective variety. Suppose the geometric generic fiber over B,
after normalization of its components, is ramified over S.
If the bounded-degree Vojta inequality with empty boundary is
assumed for the fixed smooth projective models used below, then
only finitely many pairs in the sequence have k-rational lifts
to V.

Here and below, geometric generic ramification can be tested
on one component: the components of an integral generic fiber
are conjugate and have the same ramification property.

### Proof: structure over the generic base

Suppose infinitely many lifts exist, and restrict to that
subsequence. A finite dominant map sends every proper closed
subset of V to a proper closed subset of B x S. The lifted points
are therefore generic. After shrinking the base, and making a
finite extension of its function field, fix a geometrically
integral component of the normalized generic cover of S.

Kawamata's structure theorem for finite covers of abelian
varieties gives a finite etale cover of this normal projective
component isomorphic over an algebraic closure of the generic
field to A_0 x W, where A_0 is abelian and W is normal projective
of general type. Since the original cover is ramified,
dim W>0: otherwise the cover is etale over S (the composition
of the finite etale cover and the finite map from an abelian
variety to S is etale). See Kawamata, *Characterization of
abelian varieties*, Compositio Math. 43 (1981), 253--276,
Theorem 13. A precise statement of the product form appears
as Theorem 1.43 of [Jiang's habilitation manuscript](https://perso.imj-prg.fr/wp-content/uploads/debarre-pub/jiang.pdf).
For the ramified-cover implication see the introduction of
[Corvaja--Demeio--Javanpeykar--Lombardo--Zannier, Compositio
158 (2022), 2109--2155](https://doi.org/10.1112/S0010437X22007746).

The map A_0 x W -> S is finite. Its restriction to the abelian
factor, after translation, is a homomorphism with finite kernel.
It is independent of the W coordinate by rigidity (or invariance
of the Hom group under algebraically closed extension and rigidity).
Its image is an abelian subvariety T of S of dimension dim A_0,
strictly smaller than dim S. Consequently the composite to S/T
factors through W. The quotient is nonconstant and the image
of G in S/T is nontorsion, by cyclic density. The abelian
subvariety T of the constant S descends to the algebraic closure
of k: use Poincare reducibility and invariance of the endomorphism
ring under algebraically closed field extension. Enlarge k by
one fixed finite extension to define T and the quotient map.

All product decompositions for the finitely many geometric generic
components, finite etale maps, factor maps and
the required smooth projective models are defined over some
finite extension of k(B). Denote a fixed projective model of
this extension by B', with a generically finite map to B.
After resolving B' and shrinking its base open, spread all
these maps out. In particular the normalized component of the
base-changed V is finite over B' x S, and its Kawamata cover
is finite etale over it, **on the entire proper fiber**, not
merely on an affine chart. This last assertion follows by
spreading the finite etale morphism from the generic field
and then removing the projection of the closed failure locus;
properness over B' makes that projection closed. Likewise
the finite normal component and the component identifications
are valid after shrinking. If necessary use the disjoint
geometric components after a finite separable base extension;
a point away from their intersections lifts to one of them
after a field extension of bounded degree. The original points
are generic, so all discarded birational and base loci remove
only finitely many.

### Proof: bound the degrees and discriminants of the lifts

For each remaining b_i choose a lift b'_i to B' above it;
the degrees [k(b'_i):k] are bounded by the fixed base-cover
degree. The height of b'_i is O(1+h_B(b_i)) by the generically
finite height lemma (off the fixed exceptional locus), as in
[height_hierarchy.md](../../../computation/affine_contact_width_20261209/height_hierarchy.md).
The absolute field discriminant of k(b'_i) has logarithm
O(1+h_B(b_i)). For example, take a fixed primitive element
of k(B')/k(B), on a finite etale open; its specialized
polynomial has bounded degree and coefficients of height
O(1+h_B), and a root has height of that order. The field
discriminant bound follows by clearing denominators in a
bounded-degree minimal polynomial and using its nonzero
discriminant, or from the standard height--discriminant
inequality for a primitive element. One may take an
additional fixed finite extension of k without changing
this estimate.

After passing to a subsequence, fix the component containing the
base-changed original lift. Choose a lift to its finite etale
Kawamata cover over a
field L_i of uniformly bounded degree. Its absolute
discriminant is still O(1+h_B(b_i)) on the logarithmic scale,
as follows. Spread the proper morphism V'->B' and the
finite etale cover over the integers away from a fixed
finite set of rational primes, with base the chosen open
of B'. At every prime where b'_i has integral reduction
in that open, the valuative criterion for the proper
family extends the point of V' to the local integers;
pullback of the finite etale cover is finite etale there.
Thus the extension giving the lift is unramified at
these primes. The primes at which b'_i misses the open
are bounded by its intersection with a fixed effective
divisor containing the complement: take a hypersurface
in a projective embedding containing that complement
but not the whole B'. Off this divisor, the sum of log p
over such primes is O(1+h_{B'}(b'_i)), using the local
height sum and the bounded field degree. Genericity
allows removal of points lying on the divisor itself.
Include the fixed bad primes and primes ramified in
k(b'_i). In bounded absolute degree, the exponent of
any rational prime in the field discriminant is bounded
by a constant depending only on the degree (the usual
local different bound). The asserted discriminant
estimate follows.

This is the reason for requiring bounded-degree Vojta
with its discriminant term; it is not sufficient to cite
fixed-field non-density for a moving family.

### Proof: relative general type forces slow height

The chosen lifted points on the product cover remain
generic, after choosing an irreducible dominating
component and subsequence. Indeed the cover, including
the base extension, is generically finite over the
original product B x S. Their images w_i on the
W-family are generic as well by dominance. Resolve and
compactify that family over a smooth projective model
of B', and write Z for its smooth projective total
space and L for an ample divisor on Z. All the points
under consideration lie in its fixed birational open,
after discarding finitely many, so lift over the same
fields L_i. The absolute degree of the points is
bounded and their logarithmic discriminant is
O(1+h_B(b_i)), by the preceding paragraph and the
tower discriminant formula for subfields.

The restriction of K_Z to the geometric generic fiber
is big, since the smooth projective model of W is of
general type. Hence for a fixed sufficiently large a,
the bundle a*K_Z-L has a nonzero section on the generic
fiber (bigness and Kodaira's lemma; flat base change
preserves the section dimension). Twist by a fixed
sufficiently large pullback b*L_{B'} to extend that
section, giving

    h_L(w_i) <= a*h_{K_Z}(w_i)+b*h_{B'}(b'_i)+O(1)

off the resulting effective divisor. Genericity makes
the exception finite. Apply bounded-degree Vojta to Z,
empty boundary and epsilon<1/(2a). Its exceptional
closed set also removes only finitely many. The
discriminant term has the preceding bound, yielding

    h_L(w_i) = O(1+h_B(b_i)).

The quotient-coordinate map W->S/T, spread to the
total space (resolve the rational map if necessary),
therefore gives by functorial height bounds

    h_{S/T}([n_i](G mod T)) = O(1+h_B(b_i)).

For a fixed symmetric ample height on S/T, the
left side is a positive constant times n_i^2+O(1).
This contradicts the hypothesis. QED.

The proof needs Vojta only for finitely many fixed
varieties and a fixed (possibly large) absolute
degree bound, after the proposed cover has been fixed.
It does not require uniform Vojta over varying models. The precise
assumed component is VojtaBothDegrees in VojtaConjecture.lean, with
its fixed-degree discriminant term and empty boundary, as documented
in the [authenticated-source audit](../../../docs/audits/alpoge_source_recovery_20261209.md).
No proof or Lean kernel certification of that statement is claimed.

## 2. Application to the actual receiver

Use the [signed eight-by-six receiver and its denominator-discard
continuation](../denominator_discard_degree_20261209/README.md).
Its canonical points on the fixed carrier S=Res_{K/Q}(E) are
A=[m]G, H=[h]G, U=[mh]G at X=m nonzero, with contact parameter z.
Let R be the consumed radical of the contact scalar c,
excluding the fixed bad primes, and let t_0 be the norm/trace
normalizer, so the physical scalar is e=7c/t_0^2.
Retain the point and contact guards, including nonzero
normalizer wherever the pole is evaluated.

Suppose a fixed finite menu of finite algebraic pole covers
over (X,A,z,H,U) has rational witnesses on infinitely many
distinct canonical integer inputs, and every rational solution
on its guards implies that e has no negative odd valuation
outside one fixed finite set. This hypothesis includes the
local implication used in the original paired comparison,
even if the terminal cover itself is only rationally sound
rather than locally sound.

Choose one successful witness per distinct input. The original
height and local formality proofs apply without using BB
completeness: in particular the common-reduction blowup proof
in [canonical_density.md](../../../computation/affine_contact_width_20261209/canonical_density.md)
gives

    R=o(h^2),  m^2=O(1+R),  h(z)=O(1+R).

Thus |m|,|h| tend to infinity and m^2,h(z)=o(h^2).
Pass to a generic subsequence of the triples (m,A,z) on
a minimal irreducible closed variety B_0 containing
infinitely many such triples. It descends to Q by
Galois invariance of this minimal closure. Its resolution
has height O(1+log(1+|m|)+m^2+h(z)) on the chosen open.
The [moving-curve lemma](../../../computation/affine_contact_width_20261209/height_hierarchy.md)
makes (m,A,z,H) generic on B_0 x S_H; then (m,A,z,H,U)
is generic on B_0 x S_H x S_U. For the last step the
earlier base height is O(h^2)=o((mh)^2).

Restrict the pole menu to B_0 x S_H x S_U. The finite
hypothesis ensures finite fibers also after this restriction.
Pass to a component with infinitely many selected lifts.
It dominates the whole product by the preceding genericity.
Normalize and work off its birational exception; finite
maps and genericity ensure only finitely many losses,
including nonreduced algebras (take their reduced components).
Compactify the earlier base and normalize the finite cover
of its product with S_U in this function field. This agrees
with the selected guarded pole cover on a dense open.

Apply Section 1 with B a smooth projective model of B_0 x S_H,
n_i=m_i*h_i and the fast point U. If the geometric generic
cover of S_U were ramified, infinitely many rational lifts
would be impossible. Therefore that cover is geometrically
etale, on its normalization. Shrinking the earlier base
once makes the finite morphism etale on **each entire**
S_U fiber (the non-etale locus is closed and its projection
is proper). The chosen sequence meets this earlier base
open eventually.

## 3. Etale recurrence contradicts the old local pole implication

Fix a remaining successful canonical tuple, with earlier
data (m,A,z,H) fixed. Its rational lift belongs to a
geometrically connected component of the finite etale
S_U-cover over Q; because the components are disjoint
and a point is rational, that component is defined over Q.
An etale cover of an abelian variety with a rational
point above U_0 is a translated isogeny: the source,
with the chosen point as origin, is an abelian variety
and its map after translation is an isogeny. If the
total finite degree is at most M, the isogeny's kernel
is killed by N=M!; multiplication by N on S factors
through it, over Q. Consequently all U_0+[Nk]G for
integers k admit rational lifts on this component.
The corresponding lifted progression is Zariski dense,
since [N]G generates a dense cyclic subgroup and the
factor homomorphism is an isogeny. Every arithmetic
subprogression of nonzero step remains dense. Thus
all nonempty Zariski-open guards holding at the original
lift can be retained while choosing k in any progression.

Choose the original canonical tuple far enough along the
sequence that there is a consumed prime p outside all
fixed exclusions, including the primes at which either
component of [N]G reduces to the identity. The latter
set is finite (a fixed nonidentity rational point has
only finitely many identity reductions), and R tends to
infinity since m^2=O(1+R). The original local pole
implication and formality test place H at the prescribed
opposite reductions (O,G^sigma) or (G,O) of the carrier;
p must split. At most one orientation can succeed:
the other would imply G=O in reduction in a slot,
excluded by the fixed bad set. For the passing orientation,
U_0 is formal in the first prescribed slot, and U_0-A
is formal in the second.

Now vary U to U_0+[Nk]G with k=1 modulo both reduction
orders of [N]G at p. The first required U formality is
destroyed, because [N]G has nonidentity reduction there.
The alternative orientation remains impossible, since H
is unchanged. Choose k in this progression avoiding all
guard failures, using the density just proved. The input
and contact are unchanged, so p is still consumed.
All point charts and rational functions are defined by
these open guards; the modified point is in the same
cyclic carrier group. The pole cover gives a rational
lift, yet the original local valuation implication
from absence of a negative odd valuation of e would
force the required formality. Contradiction.

This proves the stated obstruction on the actual
canonical source, even with one selected witness per
input. It does not use a uniform realization assumption
on arbitrary prepared scalars.

## 4. Consequences and limits

The nine-coordinate direct single-cover strategy (input,
six slope components, contact, finite-algebra selector,
no ordinary pole parameter) cannot succeed by such a finite
algebraic replacement while retaining this canonical family
and the old pole implication. A finite menu of constant-
Jacobian genus-one pole torsors that stays smooth with
that constant Jacobian on the relevant generic earlier
base is likewise excluded, by the finite-cover elimination
principle in [generic_kummer_image](../../pole_parameters/generic_kummer_image_20261210/README.md).
Positive-dimensional nonconstant-Jacobian fibers remain
possible; the argument does not assert impossibility
for a merely generically finite family with higher-
dimensional exceptional fibers. Nor does it rule out a
new global soundness proof that abandons the original
pole's prime-by-prime implication.

The contribution is the fast-orbit ramification theorem
with a moving-base discriminant budget, followed by
etale recurrence on the actual carrier. The current
eleven-variable and 45-variable literal-definition
bounds are unchanged. No numerical defining specialization
or independent proof of the Alpoge assumptions is claimed.
