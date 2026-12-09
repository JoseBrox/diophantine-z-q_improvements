# A contact reconstructed from the later point roles must descend to earlier data

**Status.** This is a new conditional restriction on the existing signed
8-by-6 construction and its fourth-order paired-comparison variant. It
excludes a fixed rational or finite algebraic reconstruction of the contact
from the later point roles unless its relevant component already descends
to the input and the first point. It does not exclude a new prime supplier
for a contact determined by those earlier data. No defining-variable
reduction is claimed.

The repository inputs used here are the [selected canonical density theorem](../../../computation/affine_contact_width_20261209/canonical_density.md)
and the [height-hierarchy theorem](../../../computation/affine_contact_width_20261209/height_hierarchy.md),
as present in main commit `7d4cd8f33c1399a671d3aef551c8e9d833d43cce`,
together with the unchanged contact inequalities and the local formality
consequence of the [fourth-order paired comparison](../reduction_under10_20261209/fourth_order_pair.md).
The Vojta hypotheses are those of the cited height-hierarchy note;
dimensions at most seven suffice. The canonical point and pole assumptions
remain precisely those of the receiver. This is not a result from ordinary
rational abc alone.

## 1. Statement

Let `S=Res_{K/Q}(E)` and let `G in S(Q)` be the fixed generator used by the
receiver. Fix one sufficiently large admissible anchor `B`. For each
nonzero integer `m`, a canonical tuple has

    X=m,    A=[m]G,    H=[h]G,    U=[mh]G,

and a rational contact `z`, satisfying all source equations and guards.
Retain either the original paired comparison or its new p^4 version.
Write

    K_0=Q(P^1_X x S_A),
    L=Q(P^1_X x S_A x S_H x S_U)=K_0(S_H x S_U).

These are function fields, not auxiliary number fields or coordinates.

**Rational reconstruction theorem.** Suppose a fixed rational function
`F in L` is defined at one successful canonical tuple for each of
infinitely many distinct integers m, and those tuples satisfy

    z=F(X,A,H,U).

Then `F in K_0`. Thus F is independent of H and U as a rational function.
In particular, if F genuinely depends on either later point role, only
finitely many input integers can have a successful canonical lift with
that substitution.

There is a finite-algebraic version. Let `P(Z) in L[Z]` be fixed,
irreducible, and of positive Z-degree. Evaluate its coefficients on the dense open where all are defined and
its leading coefficient is nonzero, so the specialized equation has its
stated degree. Suppose `P(z)=0` at infinitely many such canonical tuples.
The selected canonical-density theorem permits discarding the finitely
many inputs outside this open.
Then, after multiplying P by an element of `L^*`, its monic form belongs
to `K_0[Z]`. Hence a contact encoded by a finite root, instead of an
ordinary coordinate, also has to descend to the earlier data on its
relevant irreducible component.

The theorem covers any choice of one canonical lift per input. It does
not require the free contact to have been chosen cofinally, or the later
index to be a prescribed function of m. The finitely many exceptional
inputs depend on F or P.

## 2. Height hierarchy valid for every successful canonical tuple

Write `R` for the logarithmic consumed radical. The common-reduction
argument in `canonical_density.md` places every consumed good prime on
the fixed codimension-two center of the abelian surface evaluated at H.
The boundary-zero Vojta blowup estimate gives

    R=o(h^2),    |h| -> infinity.                        (1)

Its little-oh is uniform in all contact and pole data. The signed anchor
and contact estimates also imply

    m^2=O(1+R),    |m| -> infinity,

and therefore every selected family has

    |h| -> infinity,    m^2=o(h^2).                    (2)

Crucially the same source bounds the entire contact height, without a
cofinal-choice assumption. In its notation `x=a-z`, `y=a+z`,
`M=a-16`, `d_M=log rad(den(M))`, one has

    R >= (93/500) h(x)+(48/125) h(y)
         +(8/5)(h(M)-d_M)-O(1).

The last parenthesis is nonnegative, and
`h(z)<=h(x)+h(y)+O(1)`. It follows that

    h(z)=O(1+R)=o(h^2).                                (3)

The p^4 replacement retains the same contact scalar and both formal-kernel
conditions, so (1)--(3) hold for it unchanged. The stronger false-input
inequality `4R<=h(X)+log(1+|m|)+O(1)` does not weaken the completeness-side
hierarchy.

## 3. Appending the later point roles

We use the moving-curve lemma proved in `height_hierarchy.md`:
if `(b_i)` is a generic sequence on a fixed smooth projective variety T
and `h_T(b_i)=o(n_i^2)`, then, under its Vojta hypothesis,
`(b_i,[n_i]G)` is generic in `T x S`. Here generic means that each proper
closed subvariety contains only finitely many terms. That lemma explicitly
handles generic fibers of dimension zero, genus one, and genus at least
two; no rational parametrization assumption is made.

Take an infinite selected family satisfying the proposed contact relation.
Pass to a subsequence generic in a minimal closed subvariety W containing
infinitely many triples `(m,A,z)` in `P^1 x S x P^1`. The selected triples
are rational. Every Galois conjugate of W therefore contains the same
infinite generic subsequence; minimality forces the conjugates to coincide.
Thus W descends to Q. Resolve W over Q. On its birational open the lifted points remain
generic, and an ample height on the resolution is bounded by a fixed
multiple of the ambient height. The latter is

    O(1+log(1+|m|)+m^2+h(z))=o(h^2)                    (4)

by (2)--(3). The required upper bound on the resolution height is the
same generically finite height fact used in the moving-curve lemma.

Append H using (4). The resulting points are generic on `W x S`.
Its ample height is `O(h^2)`. Since `|m|` tends to infinity on distinct
integer inputs, that height is `o((mh)^2)`. Append U using the lemma
again. The full selected tuples are consequently generic in

    W x S_H x S_U.                                    (5)

The first invocation uses dimension at most five, since `dim W<=4`.
The second uses dimension at most seven. Resolutions and finite constant
extensions are those permitted by the cited lemma.

Independently, the earlier hierarchy theorem makes `(m,A)` generic in
`P^1 x S`. Thus the projection of W onto this three-dimensional base is
dominant, and `dim W>=3`.

## 4. Descent of a rational or finite algebraic contact

For the rational case, the selected full tuples lie on the closure of
the graph of F. That graph has dimension seven. By (5), the entire
`W x S_H x S_U` lies in it. Hence `dim W+4<=7`, and therefore `dim W=3`.
The projection `W -> P^1 x S_A` is generically finite, so its function z
is algebraic over `K_0`.

The graph identity says that F is this algebraic element when pulled back
to the common function field. But `S_H x S_U` is geometrically integral,
so the extension `K_0 -> L` is regular: `K_0` is algebraically closed in
L. Consequently `F in K_0`. The argument may first be made over an
algebraic closure of Q; the original rational definition of F gives the
same descent over Q.

For the finite-algebraic case, the closure of `P(z)=0` over the open
where its leading coefficient is nonzero again has dimension seven.
The same dimension argument gives `dim W=3`. Let `D(Z)` be the monic
minimal polynomial of z over `K_0`. Since `L/K_0` is regular, it is
linearly disjoint from the finite separable extension generated by z;
therefore D remains irreducible over L. The identity of P on
`W x S_H x S_U` gives `D | P` in `L[Z]`. Irreducibility of P implies
that its monic form equals D, proving the claim.

If a proposed equation is reducible, pass to one irreducible factor on
an infinite subsequence. A finite fixed menu of reconstructions thus has
the same restriction: every component supporting infinitely many
canonical inputs must descend to the earlier data.

## 5. Consequence for the requested supplier removal

A contact selected by a fixed formula in H, U, their coordinates, or
fixed rational combinations of them cannot preserve the existing
canonical completeness on infinitely many integers, unless that formula
actually simplifies to one in `(X,A)`. This is a restriction on sparse
one-per-input choices, stronger than an obstruction only to a cofinal
family at a fixed input.

A formula or finite cover over `(X,A)` remains logically possible. In
that case the contact is fixed before the reference is chosen. Every
negative-odd contact prime must still admit the compatible pair of
elliptic reduction-order congruences, all fixed-place conditions, and
actual pole preparation. The retained prime-pattern theorem selects a
fresh free contact after `(X,A)` are fixed; it does not assert these
properties for the forced values of such a formula. This note proves
neither their existence nor their impossibility.

Removing the contact coordinate alone would give ten, not nine, variables
in the present ledger. A sub-ten construction must also remove another
ordinary coordinate, or change the point roles. The theorem leaves open
new, noncanonical point constructions and equations coupling the contact
with genuinely free pole data; those are not rational or finite-algebraic
reconstructions from `(X,A,H,U)` alone.

## 6. Verification and attribution

This deduction is geometric and uses no finite computation as evidence for
a universal assertion. The two independent reviews checked the uniform
contact-height hierarchy, both applications of the moving-curve lemma,
the graph dimension, and the rational and finite-algebraic descent. The
arithmetic hypotheses and the moving-curve lemma are inherited from the
linked notes. The new conclusion is the descent restriction for every
sparse selected canonical family, including finite algebraic contact
reconstruction. No global existence conjecture for new pole fibers is
assumed.
