# Finite bad shifts for fourth-power pencils: a 43-variable quartic with Vojta in dimension at most four

## Theorem and scope

Conditional on Alpöge's fixed-degree Vojta statement in dimensions at most four,
and the retained arithmetic premises of the
[43-coordinate odd/even receiver](../odd_even_receiver43_20261211/README.md)
and [44-coordinate direct-product height proof](../ramified_counting44_20261210/README.md),
the 43-coordinate, 33-quadric circuit has a defining specialization.
The shift coefficient can be chosen as a fixed positive integer before
the remaining Vojta applications. The second moving elliptic coefficient,
and hence the old five-dimensional Vojta application, is not required.
All global integer witnesses and the fixed prime 3 zero-contact guard
of the 43 receiver transfer. This is a qualitative restriction of the
conjectural dimension budget, not a smaller count than the existing
dimension-five 43 or a numerical coefficient evaluation.

This is the reviewed continuation of the interrupted proof at
[bbe3c07d](https://github.com/JoseBrox/diophantine-z-q_improvements/commit/bbe3c07d1d917676f963d161123bd0972d4627c8).
In particular Section 2 now uses a finite CRT avoidance for all fixed-index
critical values, the higher-order gcd lemma of the companion dimension-three
proof, and the 43-coordinate receiver. The primary references Tan's
Theorem A (printed p. 2) and the Arakelov theorem (Catanese, Theorem 41,
printed p. 30) have been checked directly. No proof of the number-field
conjectures or new global point-existence assertion is inferred.

The main new input is unconditional geometry: for every fixed map
of degree at least two from a smooth proper curve to the line, only finitely
many constant shifts admit a degree-one section of the fourth-power sum pencil.
In the genus-one quotient cases we use a uniform section-height argument
on nonisotrivial fibrations of surfaces, not number-field Vojta.

## 1. Finite bad-shift theorem

Work over an algebraically closed characteristic-zero field of constants
K (for the applications take K=Qbar and embed in C). Let C0 be a smooth
proper integral curve, mu:C0->P1 nonconstant of degree e>=2, and a!=0
a fixed constant. For r in K consider finite rational functions
X in K(B) and a point z of C0(K(B)) with finite mu(z), satisfying

    mu(z)=B+8(a X^4+r X^2),                         (1)

where B is transcendental. The set of r admitting such a solution is finite.
Moreover (1) has no solution over the algebraic closure of K(r)
as constant field when r is transcendental over K.

If C0 has positive genus, a map from the B-line to C0 must be constant.
A constant mu(z) is incompatible with the right side: when X is
nonconstant its fourth-power term has degree 4 deg(X) as a rational
map, with any poles except infinity impossible to cancel against B;
at infinity a pole of order divisible by four cannot cancel the
simple pole of B. Constant X is also impossible. Thus we may assume
C0=P1. In this case e=2 is already handled for all r by the
[degree-two section theorem](../elliptic_anchor45_20261209/degree_one_sections.md).
This includes both double-pole and two-simple-pole cases, and r=0.
For e>=3 we give the new proof.

### 1.1 Geometric generic r: no section after any extension of constants

Complete the square, with

    T=B-2r^2/a,    Y=X^2+r/(2a).

The equation is equivalent to

    D_T: mu(z)=T+8aY^2,      X^2=Y-r/(2a).         (2)

The smooth proper double cover D_T of the z-line over K(T) is
geometrically integral. At the e generic simple zeros of mu(z)-T
and at the o odd-multiplicity poles of mu it is branched, and its
genus is (e+o-2)/2>=1. The total function field of this curve over K
is K(z,Y), a purely transcendental field of degree two, because
T=mu(z)-8aY^2.

Suppose (1) had a solution with coefficients in a finite extension
L of K(r), and let H be a smooth proper K-curve with function field L.
We can use T, instead of B, as the independent variable, so (2)
gives a rational map from H over K(T) to D_T. A nonconstant such map
extends to a morphism between proper smooth curves; evaluating at
a constant K-point of H supplies a K(T)-rational origin on D_T.
The induced map J(H) -> J(D_T) on Jacobians is surjective, and
its dual, using the principal polarizations, gives a nonzero map
J(D_T) -> J(H). Composing with the Abel-Jacobi map of D_T gives a
nonconstant map D_T -> J(H), over K(T). This would give a nonconstant
K-rational map from the rational total surface with field K(z,Y)
to the constant abelian variety J(H), which is impossible (restrict
to general lines in a plane). If H has genus zero the nonconstant
map to D_T is already impossible by Riemann--Hurwitz.

Therefore the map is constant: z,Y lie in K(T), by evaluation at a
constant point in its defining open. The function Y cannot be constant,
since mu(z)=T+constant would give a rational inverse of the degree-e map.
For nonconstant Y(T), the zeros of Y(T)-r/(2a) over K(r) are generic
level points of the fixed rational function Y. They have multiplicity
one even after algebraic extension of the constants K(r). Indeed,
r is transcendental and none of the finitely many critical values
of Y can equal r/(2a). Hence Y-r/(2a) is not a square in L(T),
contradicting (2). Every putative solution over the algebraic closure
of K(r) is defined over some such finite L. This proves the claimed
geometric generic statement.

### 1.2 When D_T has genus at least two

There are only finitely many D_T(K(T)) points. In the nonisotrivial
case use the function-field Mordell theorem (Manin--Grauert).
For the isotrivial case choose a finite Galois extension of K(T)
over which D_T becomes a constant smooth curve D of genus>=2.
It is the function field of a fixed smooth projective curve H.
Rational points correspond to equivariant maps H->D. Nonconstant
maps are finite by de Franchis. Constant maps must land at points
fixed by the finite descent group acting on D. The action is
nontrivial: a constant D_T over K(T) would give a dominant rational
map of its rational total surface to the constant D. A nonidentity
automorphism of D has only finitely many fixed points. This proves
finiteness also in the isotrivial case, without assuming that
isotriviality implies infinitely many sections over the original
field.

For each of the finitely many finite pairs z,Y, Y is nonconstant
by the inverse-map argument above. A constant r for which
Y(T)-r/(2a) is a square must be a critical value of Y multiplied
by 2a: otherwise its zero divisor has simple points. Hence the
set of bad r in this case is finite.

### 1.3 Genus-one quotient: classify the exceptional signatures

For e>=3, genus one for D_T means e+o=4. The possible pole
signatures of mu are (3), (2,1), (4), (2,2). All scalings of Y
by fixed nonzero constants and affine translations of T below
are harmless over K.

* Signature (3): mu is a cubic polynomial after a coordinate change.
  Its generic elliptic curve over K(T) has the rank-zero calculation
  in Section 3 of the cited degree-one note (type II* at infinity,
  rational elliptic surface, trivial torsion). There is no finite
  point.
* Signature (2,1): write mu(z)=A z^2+B1 z+C+D/z, AD!=0.
  With x=1/z, after scaling the ordinate by x, the elliptic
  equation is y^2=D x^3+(C-T)x^2+B1 x+A. After a constant
  monic normalization, c4 has degree two in T and the
  discriminant has degree three, with nonzero leading term
  proportional to A D^2 or A after monic normalization.
  In particular the j-invariant has a pole at infinity.
  (Equivalently use the discriminant of the cubic polynomial:
  its leading term in the coefficient C-T is -4A(C-T)^3.)
* Signature (2,2): write mu(z)=A z^2+B1 z+C+D/z+E/z^2,
  AE!=0. Multiplication by z^2 gives a binary quartic with
  coefficients A,B1,C-T,D,E. Put q=C-T. The standard invariants
  are I=12AE-3B1D+q^2 and
  J=72AEq+9B1Dq-27AD^2-27B1^2E-2q^3.
  The coefficient of q^4 in 4I^3-J^2 is 432AE!=0 and
  the degree-six and degree-five terms cancel. Thus the
  j-invariant is nonconstant (a pole of order two at infinity).
* Signature (4): remove the cubic coefficient by translation,
  so the quartic for D_T has coefficients A,0,B1,C,D-T,
  A!=0. Then I=12A(D-T)+B1^2 and
  J=72AB1(D-T)-27AC^2-2B1^3.
  The rational j-invariant is constant only when J=0
  identically: otherwise degrees of I^3 and J^2 are 3 and
  at most 2 and their ratio cannot be constant. The condition
  J=0 means B1=C=0. In that case the curve is Y^2=z^4+t,
  after constant changes, with t transcendental. Put
  w=Y+z^2, x=2w, y=4wz. Then w!=0 and
  y^2=x^3-4t x. The rational elliptic surface has fibers III
  at 0 and III* at infinity (minimal c4,Delta orders 1,3
  and 3,9). By Shioda--Tate its rank is zero and the torsion
  has order two (inject into the component group at III*,
  in characteristic zero); its only points are O,(0,0).
  The finite point above has x!=0, a contradiction.

We are left only with nonisotrivial genus-one D_T, for which the
following uniform boundedness argument applies. The calculations
also justify why ordinary function-field Mordell on D_T alone is
not sufficient in all cases: some of these rational elliptic
surfaces can have positive generic rank.

### 1.4 Uniform section degrees for the genus>=2 pencil

For a fixed r let F_r be the pencil on P1_z x P1_X

    F_r=mu(z)-8(aX^4+rX^2)=B.

Its geometric generic fiber is connected, being the tower of two
quadratic covers in (2). For r!=0 the second cover has simple
branching at the points Y=r/(2a) over the simple generic zeros
of mu(z)-B. For r=0 it branches at the simple zeros of Y on D_T.
The degree-four cover of the z-line has total ramification
contribution 3e at the generic finite preimages of the critical
values of the quartic in X, whether r=0 or not. At a pole of mu
of order m its contribution is 4-gcd(4,m), as seen by the tame
local equation of the degree-four leading term. Thus its genus
G satisfies

    2G-2=-8+3e+sum_(poles)(4-gcd(4,m)).

In particular G>=2 for e>=3. Its quotient under X->-X is D_T.
When D_T is nonisotrivial, F_r is nonisotrivial: after a
hypothetical trivializing finite base change the involution of a
constant genus>=2 curve is constant (its automorphism group is
finite), so the quotient would also have constant moduli.

We need a uniform bound for the degrees of z(B),X(B) of all
rational sections as r varies, away from at most finitely many
r. The following standard family argument makes the uniformity
precise. Resolve the generic pencil over the algebraic closure
of K(r) and contract its vertical (-1)-curves to obtain a smooth
relatively minimal surface fibration over P1_B. All models,
contractions and birational maps are defined over a finite
extension of K(r). Spread them over a nonempty open of the
smooth parameter curve of that extension. Shrink this open
as necessary so that the surface family is smooth and proper,
the pencils are morphisms with connected generic fibers of
genus G, and the relative minimality holds fiberwise. For the
last assertion, the finitely many singular fiber values of
the generic pencil spread, after finite base extension, to
disjoint sections of the parameterized B-line. Remove loci
with extra singular fibers; properness of the critical locus
and generic finiteness of its image allow this after shrinking.
The geometric irreducible components of each singular fiber
spread to flat geometrically integral curve families with the
same multiplicities, arithmetic genera and self-intersection
numbers. This follows by spreading their defining ideals and
cycle equality and shrinking for flatness and geometric
integrality. Thus there are no new vertical (-1)-curves on
the shrunk open. The relative canonical square and the number
of singular fibers are bounded there (indeed constant).
All removed parameter points have a finite image on the r-line.

By the relative canonical positivity theorem of Arakelov
(see e.g. Catanese, *Kodaira fibrations and beyond: methods*,
Theorem 41, https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/156.pdf),
the relative canonical divisor K_f is nef and big on the
generic relatively minimal surface. Choose a relatively very
ample divisor A and m>0 with an effective divisor
E linearly equivalent to m K_f-A on that surface, by Kodaira's
lemma. Spread E and the linear equivalence over the same
parameter open, shrinking so E remains effective and its
fiberwise supports have bounded ample degree. We apply Tan,
*Height inequality of algebraic points on curves over functional
fields*, J. reine angew. Math. 461 (1995), 123--135, Theorem A
(https://archive.mpim-bonn.mpg.de/id/eprint/1000/1/preprint_1994_55.pdf).
For a rational section C_s of any such relatively minimal
nonisotrivial fibration over P1_B, its geometric degree is one
and normalized genus zero. The weaker nonsemistable version,
also sufficient for the semistable case, bounds

    K_f.C_s <= (2G-1)(-2+3s)-K_f^2

with s the number of singular fibers (one may harmlessly
increase the bound to a fixed nonnegative constant).
This gives a single upper bound for K_f.C_s on the entire
parameter open. If C_s is not contained in E, then
A.C_s<=m K_f.C_s. Sections contained in E also have bounded
A-degree, because their support is a component of a fixed
effective divisor of bounded fiberwise A-degree. Hence all
sections have uniformly bounded A-degree.

The rational maps to z and X on the relatively minimal
surface are fixed in the spread family. On their domain,
degrees on a curve are bounded by a fixed multiple of its
A-degree: use fixed homogeneous numerator and denominator
polynomials in a relative projective embedding, of bounded
degrees. If a section lies entirely in an indeterminacy or
removed birational locus, use the fixed graph of the birational
map to the original resolved pencil. Horizontal curves in the
removed loci are components of fixed proper subsets on the
surfaces, of uniformly bounded degrees after spreading;
vertical curves cannot be sections. Equivalently cover the
nonvertical open by finitely many representations of the two
rational functions and handle the finite remaining horizontal
curve families directly on the original projective product.
All these graph and exceptional loci have bounded fiberwise
degree on a further nonempty parameter open by flatness.
Thus both deg(z(B)) and deg(X(B)) have a common bound N
independent of r there. This is a geometric function-field
bound, not an arithmetic Vojta application.

### 1.5 Constructibility completes the proof

For each degree choice <=N, parameterize z(B) and X(B) by
coprime numerator/denominator polynomials, with a nonzero
leading coefficient and resultant, including constant maps.
Substitution into (1) and coefficient comparison after
clearing denominators gives a finite-type locally closed
coefficient scheme over K with parameter r. Require mu(z)
finite as a rational function. Its image in the r-line is
constructible by Chevalley. If infinite, it is dense and
contains a nonempty open; the geometric generic fiber then
has a point, i.e. a solution over the algebraic closure of
K(r), contradicted by Section 1.1. Thus this image is finite.
Adding the finitely many removed r values gives a finite
superset of all bad shifts. This suffices for the application.
No claim of a numerical bound N or an implemented uniform
resolution computation is made here.

Together with the finite-point argument for genus>=2 D_T
and the rank-zero cases this proves the finite bad-shift
theorem. The geometric generic assertion also works with
r in any extension field transcendental over K: any given
finite-degree solution makes the corresponding coefficient
scheme dominant over K(r), hence gives a solution over
the algebraic closure of K(r).

## 2. Transfer to the literal 43-coordinate quartic

The purpose of the new theorem is to eliminate the use of
the independent moving shift elliptic factor E2 in the
[two-anchor proof](../two_elliptic_anchors45_20261209/README.md).
Here are the changes and the full dependency order.

1. Choose the fixed two split quartics and the normalized contact
   exceptional curves C by the moving-contact fourfold argument
   of Section 2 of the [46 proof](../ramified_contact46_20261209/README.md).
   Use the same small ample error as in the 44 proof and the
   strengthened joint counting with R0 (integral-centre primes)
   in [integral-centre Section 1](../integral_centre_33_20261210/README.md).
   The finite menu has logarithmic ratio lambda>=1/3; projected
   degree-one maps have lambda>=1 by the stronger generic-pole
   conditions. Constant centre values and singular image points
   remain a finite list.
2. Apply Section 1 to each projected normalization C0 with
   deg(mu)>=2. There are finitely many bad constant r values
   in total. Choose one fixed **positive integer** c_* larger
   than every real bad value (and positive). The literal height
   row is unchanged except for this fixed shift:
   
       M=B_n+8(X^4+X^2(t+6+c_*)).
   
   On every actual carrier point r=t+6+c_*>=c_* by the real
   lower bound t+6>=0. Hence no fixed-index fiber of projected
   degree>=2 admits a degree-one section, regardless of which
   index is later produced by a Vojta exceptional set. This
   removes the previous circularity: we choose c_* BEFORE the
   carrier/contact/input Vojta applications, with no restriction
   on their future finite index lists.
3. Use the fixed single-anchor height proof of
   [elliptic_anchor45](../elliptic_anchor45_20261209/README.md)
   with r=t+6+c_*. All its uniform denominator cancellation,
   trace height and reduced-polar estimates apply with this
   fixed shift. In particular with U=h(X), H=h(M), s=X^4+r X^2,
   eta=1/1000 and k>10000,

       max(h(s),h(B_n)) <= (1+eta)H+eta U+O(1),
       d_B <= h(B_n)/k+O(1),   m^2=O(1+H+U),
       d_M <= 51(H+U)/100+O(1).

   For the last bound, at integral X a depth-one pole of s
   forces an odd trace denominator depth (exclude fixed primes
   of c_*); at other depth-one primes charge d_X<=U. Other
   denominator depths cost at most half the denominator height.
   Add the anchor radical and use the preceding height bounds,
   exactly as (7) of the 44 proof, now with no moving shift.
   The same off-contact, fixed-carrier and etale-carrier height
   margins apply, using R0 in the joint count. These applications
   involve the resolved source/input threefold and lower dimensions.
4. On each C of projected degree>=2 choose b0 and the direct
   logarithmic two-fiber pencil as in Sections 5--7 of the
   single-anchor proof. Here b0 is a positive integer 1 mod8,
   chosen to avoid the finitely many finite critical values
   required by the direct-log lemma on S x C x P1_X and on
   all fixed-index fibers. One can choose this single b0 by a finite
   CRT condition, instead of an integral trace-height argument.
   For a fixed rational r, the finite critical values of F on
   the finite open of C x P1_X are among mu_crit and
   mu_crit+2r^2/a (differentiate in X and in the curve variable).
   For each rational mu_crit choose a distinct odd prime p
   avoiding the numerator and denominator of 2a and the denominator
   of mu_crit, and require b0=mu_crit+p modulo p^2 in Z_p.
   Then a(b0-mu_crit)/2 has odd p-valuation and is not a rational
   square. Nonrational mu_crit cannot produce a rational critical
   value of the latter form with rational r. Also avoid the finitely
   many critical values on the full finite open and the fixed
   values mu_crit. These conditions and b0=1 mod8 are compatible
   by CRT with arbitrary large positive integral b0. They are
   independent of all later fixed-index exceptions.

   The relevant total space now has dimension **four**,
   since r is a fixed function on the two-dimensional carrier
   S, not on S x E2. The direct-log divisor inequality is
   unchanged, and yields

       h_(K+D) >= (8/25)H+2U-O(1).

   The truncated two-fiber count is at most 2h(B_n)/k+O(1);
   the discriminant is at most (R0+d_M)/2+O(1), because every
   omitted odd product prime lies over a pole of M, and odd
   depths at finite M are positive. Choose the ample error
   at most (H+U)/100+O(1) before k, with leading constants
   independent of k as in the single-anchor proof. Then
   exactly the rational margins of (9) in the 44 proof give

       R0/2 >= H/20+17U/10-O(1).

   A false tuple has R0/2<=(5/4)U+(1/4)log(1+|m|).
   Thus all false tuples off the proper exception have bounded
   H+U, since m^2=O(1+H+U). The same holds for the fixed-index
   replacement pencils. The exceptions and their projected
   fiber-degree bounds are fixed before k.
5. The projected proper exceptions on S x C0 x P1_X have
   dimension<=3. Use the single-anchor proof's fiber dimension
   stratification and fixed-index replacements, so all relevant
   F-maps on the finitely many families have bounded degrees
   before choosing k. Nondominating image components give proper
   loci on S x E1 after anchor base change. Degree>=2 generic
   fibers ramify after the prime-degree anchor base change
   B_n=b0+xi(T_n)^k for fixed odd prime k larger than all the
   degree bounds, as in the parent. Degree-one geometric
   generic fibers are now impossible even after a finite
   carrier extension by Section 1: nonconstant r is transcendental
   over the fixed algebraically closed constants; a rational
   section over its enlarged carrier field would make a
   bounded-degree coefficient scheme dominant. The same
   exclusion holds for every fixed-index specialization, by
   r>=c_*. In the previous one-anchor proof this last case
   was precisely the gap.
   
   The ramified-cover non-density argument (Kawamata, proper
   etale Chevalley--Weil, fixed-degree Vojta on a general-type
   factor) is applied in dimension at most three, on finite
   normal covers of S x E1 or factors of them. Actual projected
   points are over fixed coefficient fields, not arbitrary
   bounded-degree fields with unbounded discriminants.
   Mordell--Lang and independence of the anchor factor give
   finitely many m or n lines. On each fixed m, F-degree>=2
   covers of the anchor elliptic curve have genus>=2, and
   Faltings excludes all but finitely many n. Any degree-one
   component of the specialized F-curve is excluded by the
   same finite bad-shift theorem. The finitely many initial
   fixed-index replacements and fiber-dimension jumps were
   handled before the degree bound and k. No new k is needed
   at the later fixed-index stage. Constant F-values exclude
   only finitely many n. The birational boundary images
   are proper and processed in the same grid argument.
6. For the projected degree-one contact curves (lambda>=1),
   use the [higher-order gcd lemma](../one_pole_dimension_three_20261211/README.md#3-higher-order-gcd-charge-both-discriminant-and-truncated-count)
   on S x C. It gives the same conclusion for a rational B_n:
   at M-pole primes where X and B_n are both integral the trace
   has a pole, so the exceptional ideal I_A+I_D^N, N at least
   the maximum contact pole order, pays a full log p. This
   covers both the discriminant and the normalized truncated
   count at omitted odd primes. At all remaining M poles charge
   d_X+d_B instead of d_X. The complete uniform estimate is

       Delta_F+N_D'^(1)-h_E_N <= R0/2+d_X+d_B+O(1).

   Thus no extra odd-M-depth assumption is necessary. For
   lambda>=1 use the curve height coefficient 99/100 and the
   fixed ample error (H+U)/100. With the preceding bounds on
   d_B, k>10000 and the [single-anchor contraction](../elliptic_anchor45_20261209/README.md),
   this gives the conservative estimates

       H>=239U/100-O(1),
       R0/2>=96H/100-102U/100-O(1).

   Their strict margin against the comparison upper bound
   is 61/2500. The projected exceptions reduce to fixed
   carrier indices and etale branches M=g(P_m), exactly as
   in the 44 proof. At fixed m use curve Vojta and the same
   joint count since outside fixed primes a pole of M forces
   a denominator of X or B_n. On etale branches the equation
   B_n=g(P_m)-8(X^4+r(P_m)X^2) has degree four in X, so the same
   prime k>4 base-change and fixed-field ramified-cover argument
   (dimension<=3) excludes them. The degrees in this stage are
   four, including at the later fixed-index specializations,
   and no arbitrary new degree bound or k-reselection is needed.
   Equivalently all high-ratio Vojta models and their errors can
   be fixed before choosing k since their leading height bounds
   are independent of k. This makes the choice order explicit.

7. Choose the final anchor index n outside the finite excluded
   lists, with arbitrarily large positive real B_n and the
   same finite-place preparation. Soundness for X!=0,m
   follows from the preceding height inequalities and
   exceptional exclusions; zero is already integral.
   Ordered integer completeness is exactly Sections 3--5 of the
   43 receiver (direct product, the same fixed-list prime packet,
   real and dyadic preparation, and the scaled projective BB pole).
   The fixed positive shift c_* does not change it, and the large
   B_n fixes a centre separating all eight contact offsets.
   All the coefficients are chosen before the input; the prime-packet
   construction uses the same fixed denominator dilation for the
   rational centre as in the direct-product parent. The existing
   43-variable compiler takes c_* and B_n as fixed coefficients
   and requires no additional coordinate. Its point chart and
   fixed-prime zero-contact guard apply unchanged. Exact degree four,
   33 quadrics, integer content one.

## 3. Conjectural dimension and degree ledger

This is a replacement of the *dimension* of the old proof,
not of its polynomial degree. The number-field Vojta
applications are on the following fixed varieties (or smooth
resolutions of them):

- dimension one: elliptic anchor depth, fixed contact curves;
- dimension two: trace/slope polar surfaces and carrier blowups;
- dimension three: resolved carrier/input, trace/anchor gcd,
  trace/contact curve gcd, general-type factors of finite
  covers of S x E1;
- dimension four: moving-contact fourfold, and the direct-log
  pencil over the fixed carrier S and one fixed contact curve
  with X-line.

The basic moving-contact lift is of absolute degree at most two.
After choosing a fixed field L defining all relevant contact
curve components and carrier maps, those lifts have degree at
most two over L (absolute degree <=2[L:Q]). Proper etale lifts
in the fixed finite-cover argument have extension degree
bounded by the fixed etale cover degrees, with discriminant
controlled as in the parent. There is no single assertion of
absolute degree two for every Vojta use. The field degrees
and models are fixed before applying each inequality.

The finite bad-shift theorem uses ordinary complex surface
geometry and geometric function-field height bounds. It is
not an application of an assumed number-field Vojta statement
in a hidden fifth dimension. The second moving elliptic
coefficient factor is genuinely absent.

We state only a qualitative dimension-four defining transfer:
the inherited higher-dimensional specified 43 recipe remains
valid, but no fully implemented dimension-four effective
coefficient algorithm or numerical defining coefficients are
claimed. The 38-variable dimension-three and 36-variable
dimension-four quartic targets remain open. No unrestricted
width reduction or one-parameter pole realization is asserted.
