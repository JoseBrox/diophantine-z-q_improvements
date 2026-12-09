# Effective exceptional-grid exclusion and a specified 45-variable quartic

**Conditional result, under Alpöge's supplied explicit fixed-degree Vojta
statement and the retained arithmetic and effective inputs.**
The two-elliptic-anchor 45-variable construction admits a terminating
fixed-coefficient recipe. No additional rational coordinate is required.
The output is the sum of the same 35 integral quadratic residuals, after
the fixed rational coefficient choices and clearing denominators in the
height row. Its degree is exactly four and its content is one.

This is an effectivity improvement (specified 46 to specified 45), not
a further reduction of the existence width. The algorithm is described
and proved terminating below; it has not been implemented end to end,
and no certified numerical specialization or coefficient size is claimed.
The ordinary-abc-only and unrestricted records do not change.

The starting construction is the [two-anchor theorem](../two_elliptic_anchors45_20261209/README.md)
and its [lead audit](../../../docs/audits/two_elliptic_anchors45_review_20261209.md),
pinned at f9157735a7d41a349498bdd9154c3bc48b59d354.
We use the precise explicit Vojta input and atlas/height construction
of the [specified 46 proof](../effective_moving_contacts_20261209/README.md),
pinned at 016707aea5dce6361b38c870ce58d75f058d256f.
All arithmetic assumptions on the original carrier, simultaneous
prime supplier and BB realization remain retained, not independently
proved here. We do not assume an effective Mordell--Lang theorem or
an effective rational-point search on arbitrary varieties.

## 1. Effective proper coset cover from explicit Vojta

Let A be an explicitly given abelian variety over a number field L,
and Z a proper closed subvariety. Conditional on the fixed-degree
explicit Vojta statement in the required dimensions, one can compute a
finite list of geometric cosets a_i+H_i contained in Z over algebraic
number fields, covering Z(L). Here H_i are connected abelian
subvarieties; points are allowed. The list may cover more than Z(L).
It need not determine the exact set of L-rational points in each coset.
In particular the argument does not require enumerating generators of
A(L), deciding all rational points, or computing the full stabilizer
from an unknown Mordell--Lang decomposition.

First recall the effective general-type exclusion used in the
[ramified-cover correction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/docs/audits/carbon_effective47_20261209.md).
For a fixed geometrically integral positive-dimensional projective
general-type variety Y, compute a smooth projective resolution
Y' and an ample embedding divisor D. Bigness gives an effective
divisor E linearly equivalent to b K_Y' - D for some positive integer
b. Find such b,E and the linear equivalence by enumerating sections.
All required data may be over one explicitly computed finite extension
of the fixed field. Off Supp(E), h_D/b <= h_K + O(1), with a computable
constant. Use empty-boundary explicit Vojta with epsilon < 1/(2b).
Its exceptional set is obtained from the supplied finite polynomial
and support prescription, NOT by searching for the qualitative
exceptional set. Thus, outside the union of that set and Supp(E),
h_D is bounded by an explicit constant whenever the degree and
absolute logarithmic root discriminant are bounded.

Effective Northcott now suffices: for algebraic points of bounded
degree and height in a fixed projective embedding, normalize one
nonzero coordinate to 1. Each coordinate has bounded degree and height.
Enumerate integer minimal-polynomial coefficient boxes using the usual
elementary symmetric-function bounds. One may use an overlarge
finite box; retain the resulting algebraic points satisfying the model
equations. This includes all points at the desired bounds. Add the
proper image of the resolution's nonisomorphism locus, and project the
computed exceptional sets and the finite point list to Y. This gives
a computed proper closed subset containing the desired points of Y.
For fixed-field points use relative degree 1 and the discriminant of
the fixed field. If geometric components are separated over a finite
extension, include all original points by allowing that larger fixed
field; the new bound remains computable.

Now recursively process a geometric irreducible component W of Z,
enlarging L by a finite computable extension defining it. Dimension
zero gives a point coset. In positive dimension use the standard Ueno
structure theorem for subvarieties of abelian varieties: quotienting
by the connected stabilizer gives a general-type image unless the
image is a point. More explicitly, there is a quotient homomorphism
q:A -> A' with connected kernel H such that W=q^{-1}(Y), where
Y=q(W) has a smooth projective model of general type if dim Y>0.
See K. Ueno, *Classification Theory of Algebraic Varieties and Compact
Complex Spaces*, Lecture Notes in Mathematics 439 (1975), and
Y. Kawamata, *Characterization of abelian varieties*, Compositio
Mathematica 43 (1981), 253--276, Theorem 12.
The argument uses this algebraic structure theorem, not any
effectivity claim in the classical Mordell--Lang theorem.

There is a terminating way to find the required data without an
effective stabilizer classification: dovetail over finite number
fields, algebraic projective group models A', group homomorphisms q,
and certificates of the following finite algebraic conditions:

* A' is an abelian variety, q a surjective homomorphism, and ker(q)
  geometrically connected.
* W is saturated under q, equivalently q^{-1}(q(W))=W as reduced
  subvarieties. All images and equalities are tested by polynomial
  ideal operations, elimination, and the properness of q.
* q(W) is a point, or its smooth projective resolution has a positive
  canonical multiple linearly equivalent to an ample divisor plus an
  effective divisor (with section and equivalence certificates).

Smoothness, projectivity, geometric connectedness, group identities,
and morphism and dominance conditions in such finite presentations
are algebraically decidable in characteristic zero; one may work with
a computed resolution and use exact section computation. The Ueno
theorem and descent of finite algebraic data to number fields prove
termination of this dovetailed search. The point case returns the
single coset W. In the other case apply the effective general-type
exclusion above to Y over the enlarged fixed field. Let Y_bad be its
computed proper closed subset containing all the relevant points.
Every W-point over the fixed field maps into Y_bad, so replace W by

    W intersect q^{-1}(Y_bad).

This is a proper closed subset of W, of strictly smaller dimension.
Decompose it geometrically and recurse. Each step has finitely many
children and the depth is bounded by dim Z. Every field extension,
model, and height threshold in this recursion is obtained before
processing the next node. Consequently the whole procedure terminates.
Every returned coset is contained in the original proper Z, and no
point in the original Z(L) has been lost. There is no uniform
exceptional set asserted over unbounded-dimensional varieties.

## 2. Convert the cosets to effective grid bounds

Retain S and the two elliptic curves E1,E2 of the two-anchor theorem.
Over a fixed extension S is a product of the CM factors E0, while
E1,E2 are non-CM and geometrically nonisogenous to each other.
The generator of each index direction has dense cyclic subgroup
in its factor, including the two-component S direction by the
retained CM independence. Consider any subproduct of S,E2,E1,
any finite collection of fixed translates of their actual sequences,
and a proper closed subset Z. Write the grid as

    P(m_i) = (T_i+[m_i]G_i)_i.

The proper coset cover of Section 1 provides computable bounds on
the index hyperplanes covering Z's intersection with this grid.

For each proper coset a+H choose a nonzero homomorphism to a simple
elliptic factor of the ambient product annihilating H. Such a map
exists by Poincare reducibility and the isogeny decomposition of
the quotient A/H. Find it by enumeration of nonzero homomorphisms
over finite extensions, testing constancy on the coset. The distinct
isogeny types of the index directions force the homomorphism to be
zero on all directions except the one, say i, of its simple target.
For the S target it can combine both CM components; it is not
required to project to one of them. Its value f(G_i) is nontorsion,
since the cyclic subgroup generated by G_i is dense and f is nonzero.
Let Q=f(a) be the constant point on the coset, computed by the
proper image under f. Choose a certified positive lower bound
b_i for the canonical height of f(G_i), and a computable upper
bound C_i for the canonical height of Q-f(T_i). These bounds are
obtained by the elliptic duplication height comparison, refining
the approximation to the nontorsion point until its lower bound
is positive. The equality

    [m_i]f(G_i)=Q-f(T_i)

implies m_i^2 <= C_i/b_i. Return the finite list of all integers
in this interval as possibly excluded i-indices, or simply return
a symmetric integer bound on their absolute values. Repeat over
the finitely many cosets and translations. This produces a finite
cover by coordinate-index hyperplanes, computably, without deciding
which hyperplanes contain any actual grid points. For one remaining
direction it is an effective finite index bound. The identical
proof works after fixed finite extensions and multiplication
pullbacks and on slices with fixed earlier indices. A finite list
of such computed supersets can be used in place of exact lists in
the two-anchor theorem; overexclusion of a finite index interval
never spoils the final real and finite-place approximation.

## 3. Effective ramified-cover exclusion and fixed-index curves

For a fixed finite normal geometrically ramified cover Y -> A
of an abelian variety, use precisely the effective finite-cover
construction of Section 4 of the specified 46 proof. For completeness
the termination step is the Kawamata structure theorem: after a
finite etale cover there is a dominant map to a positive-dimensional
general-type factor. Enumerate certificates of the finite etale
cover and such a map over finite extensions, including bigness of
the canonical class of a resolution of the factor. The structure
theorem ensures termination for each geometrically ramified component.
Proper finite etale Chevalley--Weil gives bounded relative degrees
and bounded absolute discriminants of lifts of the relevant
fixed-field points: compute a finite set of primes where the proper
models or etale cover fail to spread out, and bound the local
different by the bounded degree at these places. Pull back the
proper exclusion on the general-type factor supplied by Section 1
at these bounds. Its image under the two finite maps is proper and
contains the base images of all the relevant fixed-field points.
Omitted birational loci are included in proper images before this
procedure. Apply Section 2 to the result. This argument is NOT a
claim that all bounded-degree points on a ramified abelian cover
are nondense without a discriminant bound.

For a fixed genus >=2 curve, the same general-type exclusion with
fixed field gives a computed finite superset of all its rational
points: the proper exception now has dimension zero. In particular
one can compute the finite anchor-index exclusions in the
fixed-carrier degree-four branches of Section 7 of the 45 proof.
Alternatively one may use the supplied effective plane-curve
Mordell input on a suitable plane model, accounting for its
birational exceptions. If a resulting point has finite image T
on E1, bound |n| by its canonical height divided by a positive
certified lower bound for the height of G1. Identity and undefined
values are excluded or handled on the original finite chart.

## 4. Terminating choice of all 45-variable coefficients

Here is the complete dependency order. In each step an additive
height constant may be replaced by a larger nonnegative rational
upper bound. All geometry, section searches, explicit Vojta data,
Weil-height comparisons, local comparison constants, and
characteristic-zero finite covers are obtained as in Sections 1--4
of the specified 46 proof. In particular no numerical bound is
inferred merely from the word "effective" in a qualitative theorem.

1. Use the fixed moving-contact fourfold and its explicit Vojta
   exception at contact loss 1/1000. Enumerate the dense rational
   parameter pair as in the specified 46 proof, testing the finite
   normalized contact-curve menu. Require both the log-degree ratio
   (2g-2+q_mu)/deg(mu) >= 1/3 and the stronger ratio >=1 on every
   member with projected degree e0=1. These are exact finite
   genus, degree and reduced-fibre tests. The full generic open
   established by the moving-pole deformation argument and Section
   3 of the two-anchor theorem satisfies both conditions, so the
   search terminates. Record finite contact exceptions and constant
   contact values, then make the common dilation to monic integral
   quartics. This gives a computable contact menu and fixed local
   exclusions. One does not need to compute the generic open
   before searching.

2. Apply empty-boundary explicit Vojta to the pairwise gcd blowup
   for the trace and the independent shift. Compute its proper
   exceptional image and use Sections 1--2 to bound the relevant
   m or l on each possible exceptional line. On a fixed-index line
   use the corresponding fixed denominator as a bound for the gcd.
   Obtain the pairwise estimate for any prescribed epsilon with a
   computed additive constant. This gives a computed leading
   coefficient for m^2+l^2 in terms of h(r)+1. It is independent
   of the eventual k. Choose the coefficient of every prospective
   anchor-gcd and anchor excess-depth error small enough to yield
   eta=1/1000 in (A) of the two-anchor proof. Their *additive*
   constants, and even the explicit Vojta calls for the anchor
   gcd, can be computed later, after k is fixed. Indeed the
   coefficients for n^2 in terms of h(B_n)+1 have a uniform
   upper bound for k>=1, by the degree-k height identity and
   the fixed elliptic duplication estimate; its additive constant
   may depend on k. Thus the leading coefficient in (B), and
   in the ample-height comparison needed for the next step, is
   computable before k. Restrict allowed l,n by the computable
   finite sets of local preparations; bad places of a later
   model can be added when known. All denominator exceptions of
   actual moving coefficients remain counted by the detector.

3. Choose positive b0=1 mod 8 by the finite CRT test of Section
   3 of the two-anchor theorem. At each rational critical value
   mu_crit of a contact map choose an odd prime away from its
   denominator and the fixed coefficients, and force valuation
   one of b0-mu_crit there. Avoid the remaining finitely many
   algebraic critical values of the full pencils. The resulting
   finite test avoids the indicated critical values on ALL
   fixed-m E2 pencils, not merely a list guessed in advance.
   Construct the universal explicit direct-log exceptions on
   resolved A x C x P1 for e0>=2, with A=S x E2, using a fixed
   ample epsilon giving loss at most (H+U)/100 plus an additive
   constant. Step 2 ensures this epsilon does not depend on k.
   Compute all projected exceptions, using the rational projected
   normalization C0 and the omitted finite contact values.
   The carrier, projected contact and input points are over fixed
   fields; the quadratic contact lift contributes at most R/2
   plus a computed constant in the absolute root discriminant.
   By fibre dimension and elimination compute the proper base
   locus of all nondominating or dimension-jump components.
   Sections 1--2 give computable finite supersets of its exceptional
   m and l indices. Exclude the latter. For EVERY index in the
   former superset with finite defined trace, construct its
   fixed-m E2 pencil and explicit exception, with the same b0.
   On E2 compute its finite bad base points and corresponding
   l bounds. Ignore indices outside the original actual finite
   carrier chart. All these operations precede choosing k.

4. Obtain a uniform integer D0 bounding the nonconstant F-degrees
   on the curve fibres of all the computed projected exceptions,
   including the fixed-index lists. Take the graph closure of F
   in each finite affine base chart and projective fibre embedding.
   A Bezout bound from its fixed defining equations bounds the
   degree of every geometric curve component after specialization
   over the retained open, where the actual fibre dimension is
   at most one. A component meeting the actual graph has degree
   of its F-map no greater than its Segre degree. Equivalently
   one can compute a finite stratification with bounded fibre
   degrees. Use the maximum of these effective upper bounds.
   Select the first odd prime k>max(10000,D0,4). The geometric
   exceptions already constructed in step 3 are unchanged.
   Now compute the two anchor-gcd estimates and the even-depth
   anchor excess-depth bound using explicit Vojta and Sections
   1--2, completing the computable additive constants in (A),(B).
   The estimate of N_D^(1) uses d_B <= h(B)/k+O_k(1) and the
   numerator/denominator radical bound for B-b0=xi^k. No
   new geometric exception is used to redefine D0 or k.

5. Perform the finite-cover procedure of Section 5 of the
   two-anchor theorem. All finite maps, relative algebraic
   constant fields (or geometric generic fibre components),
   their degrees, normalizations, branch loci and open birational
   comparisons are obtained by exact algebra over number fields
   and their finitely generated function fields. One may search
   finite certificates of the required field and geometric
   decompositions. For positive F-degree >=2 the prime-degree
   lemma proves ramification after base change; use step 3
   of the present note. For F-degree one, determine whether
   the constant-field carrier cover is geometrically etale:
   the ramified case is excluded as above; the etale case
   contradicts the proved degree-one no-section theorem.
   Components with nondominating image or an omitted comparison
   open give computed proper closed images. Use Section 2 to
   compute finite supersets of excluded l,n,m on all these
   images. Process EVERY m in the resulting finite superset
   on its E2 slice (using the preconstructed exception of
   step 3 if necessary). Degree drops cause no problem:
   the uniform fibre bound D0 already covers them, and
   r=t(P_m)+6+u(Q) is still nonconstant on E2, so the same
   degree-one theorem applies. New exceptions on E2 x E1
   need only add finitely many l or n. Thus the procedure
   never loops back to choose k. The computed superset
   of excluded shift and anchor indices suffices.

6. Select a positive integer l by enumeration of multiples
   [l]G2, outside the excluded shift interval(s), satisfying
   all prescribed finite-place preparations and real c_l>0
   in the identity component. This is a finite rational test
   (one may restrict to the appropriate congruence progression).
   The established compact-local-group and real recurrence
   guarantees termination. Fix c=c_l. Compute all fixed-shift
   off-contact height and source-exception bounds of Section 6
   of the two-anchor theorem and Sections 3--4 of the single-
   anchor proof. The canonical divisor and polar bidegrees
   and fixed error constants are effective as in the earlier
   effective 47/46 proofs. In the etale cases compute translated
   multiplication pullbacks and use the exact surplus inequalities;
   fixed-index and ramified cases use Sections 1--3 of this note.
   Obtain computable constants in the off-contact margin
   9(H+U)/100 <= C+(1/2)log(1+|m|). The uniform estimate (A)
   and the trace-index bound give a computed m^2 <= C_m(1+H+U).
   The same fixed-shift procedure gives H >= 239 U/100-O(1)
   for the remaining projected-degree-one list. Nothing in
   this step requires changing the already fixed prime k.

7. Compute all the remaining projected-degree-one curve estimates
   of Section 7 of the two-anchor theorem. Use explicit Vojta
   on the fixed trace/contact gcd blowups with computable
   additive constants, and apply Sections 1--3 to their finite
   cover exceptions on S. On etale branches M=g(P_m) the
   F-map of the X-line is degree four, so the already chosen
   k>4 eliminates those ramified covers over S x E1, with
   computable finite-index bounds. Every remaining fixed m
   has the same degree-four cover of E1; use the effective
   genus>=2 curve exclusion in Section 3 of this note.
   At fixed m the direct curve Vojta estimate controls free
   X, not just finitely many X. All finite contact values,
   boundary exclusions, and additional n intervals are now
   computed. The margin on these curves comes from
   R/2 >= 97H/100-101U/100-O(1) and H >= 239U/100-O(1);
   with the local gate it yields 97H/100-226U/100
   <= C+(1/4)log(1+|m|). For example leave H/100 on
   the left and apply the latter H bound to 96H/100:
   96*239/10000-226/100 = 344/10000>0.
   This gives a simultaneous positive margin in H+U.

8. Compute a common bound for H+U in every surviving
   off-exceptional false-input estimate, including (C),(D)
   in Section 3 of the two-anchor proof. Explicitly, with
   V=H+U, a rational positive a0, C>=0, b>=0, and
   m^2 <= C_m(1+V) with C_m>=1, every inequality
   a0 V <= C+b log(1+|m|) implies
   a0 V <= C+b log(1+C_m)+b sqrt(V), using
   1+|m| <= (1+C_m)(1+V) and log(1+V)<=sqrt(V).
   A rational upper bound C' for the constant then gives
   V <= max(1,2C'/a0,(2b/a0)^2), enlarged by 1
   to avoid equality. Thus no ineffective numerical
   threshold remains. Take a common positive rational
   B-bound exceeding exp of all the resulting H-bounds
   (a power of 2 with sufficiently large integer exponent
   suffices), all fixed contact values, and the finite
   offset/zero-input/leading-coefficient lower thresholds
   in the ordered integer lift. Choose n by enumeration
   of the elliptic multiples [n]G1, outside all excluded
   finite intervals, satisfying the local preparation,
   B_n=b0+(u([n]G1)-8)^k above this bound, and the
   dyadic congruence. Real recurrence in the prescribed
   index progression makes this search terminate.
   Fix B=B_n.

9. Apply the [authenticated 45-coordinate builder](../two_elliptic_anchors45_20261209/check.py)
   with the computed root lists and fixed c,B, clearing the
   rational denominators of the height row only. Output the
   sum of squares. The original source- and BB-witness
   preparation is exactly Section 8 of the two-anchor
   theorem, so every integer still has a witness. Every
   false input has been excluded by the computed thresholds
   and finite index sets. The input-square row remains
   unchanged, giving coefficient one of X^4 and hence
   degree exactly four and primitivity. Both elliptic
   indices, k, all coefficient choices, fields and finite
   lists are construction data, not quantified variables.

All finite-index exclusions in the 45 proof have thereby been
replaced by explicit algorithms with termination proofs.
The new coset-cover argument depends on the explicit Vojta
statement in the same fixed dimensions needed for this proof;
it does not require any additional uniform height conjecture.
Effectivity is relative to the intended mathematical statements
and retained arithmetic inputs. The supplied Lean declarations
remain unproved hypotheses, not kernel-certified results.

## Verification and remaining obligations

The exact arithmetic of the 45-coordinate compiler is unchanged;
use its existing three fixtures and independently checked polynomial
expansions. This continuation supplies the termination argument,
not a new numerical coefficient fixture. The accompanying checker
only verifies the rational absorption and logarithm-bound ledger.
The enormous geometric certificate enumerations, exact Vojta
constant evaluations and final elliptic searches have NOT been
executed. Independent mathematical review of both the two-anchor
theorem and this effectivity transfer is requested.

The unrestricted 11-variable bound (degree <=26369) is not
improved. In particular the nonthin low-radical prepared-scalar
obstruction in the preceding package restricts uniform standalone
one-parameter log-general-type pole families, not the set of actual
prepared detector scalars. Neither that theorem nor effective grid
exclusion supplies the missing shared BB parameter or rational point
realization. The nine- and nineteen-variable targets remain open.
