# A 45-variable quartic using two independent elliptic coefficient choices

**Conditional theorem (conditional on Alpöge's and the retained arithmetic inputs).**
The 45-coordinate fourth-power square-ratio circuit admits fixed rational
coefficients (cleared to integers) for which the sum of its 35 quadratic
residuals defines Z in Q. The choices in this proof are existential,
not a terminating coefficient recipe. No numerical defining specialization
is evaluated. The 46-variable specified record is unchanged.

This is the completion of the [independent-anchor approach](../elliptic_anchor45_20261209/README.md).
Its remaining degree-one families are eliminated by making the coefficient
of X^2 a second independent elliptic coefficient. Neither elliptic index
is a quantified coordinate of the final polynomial. The two coefficients
are selected once and for all, before any input or integer witness.
All arithmetic conclusions retain the hypotheses of the 46-variable
construction, including fixed-degree Vojta in all required dimensions
and the earlier carrier and prime-packet/BB inputs. Classical
Mordell--Lang and the Kawamata finite-cover theorem are used as in the
earlier proofs. Independent proof review is requested.

## 1. Independent coefficient curves and grids

Retain S, P_m and t from the [46 proof](../ramified_contact46_20261209/README.md).
Use the two explicit elliptic curves and points from the
[low-degree choice theorem](../alpoge_new_routes_20261209/low_degree_sections.md):

    E1: v^2=u(u-4)(u-6),   G1=(8,8),
    E2: v^2=u(u-4)(u+10),  G2=(8,24).

Their j-invariants are 21952/9 and 3796416/1225, neither integral,
so neither is geometrically isogenous to the CM factors of S.
Their respective good reductions at 23 have 24 and 32 points,
one supersingular and one ordinary, hence E1 and E2 are geometrically
nonisogenous. The exact doubled-point and Nagell--Lutz proofs in the
cited note establish nontorsion of both generators.

Write

    Q_l=[l]G2,  c_l=u(Q_l),  A=S x E2,
    r(P,Q)=t(P)+6+u(Q),      r=t(P_m)+6+c_l,
    T_n=[n]G1, xi(T)=u(T)-8,
    B_n=b0+xi(T_n)^k.

Here b0 is a positive integer congruent to 1 mod 8, k a sufficiently
large odd prime. Both will be chosen below. We use indices with Q_l
in the real identity component, so c_l>=4, and with xi(T_n)>0.
In particular r>0 on the finite actual charts. We may prescribe
local proximity of the two elliptic points to G2 and G1 respectively
at any finite set of primes. This is achieved by congruence
progressions of indices, using the compact local groups.
The generators lie on the identity components, where every
nonzero multiple of a nontorsion generator is dense. Thus after
discarding any finite index list we can choose l with the required
local preparation and c_l>0, and n with arbitrarily large positive
B_n, integral at specified primes and 1 mod 8 at two.

**Grid lemma.** For a proper closed subset of S x E2 x E1 its
intersection with the actual grid (P_m,Q_l,T_n) is contained in a
finite union of coordinate-index hyperplanes m=m0, l=l0, or n=n0.
The analogous assertion holds on each subproduct, and on fixed-index
slices with the other indices free.

Indeed Mordell--Lang on the finitely generated group containing
the grid and its finite translates gives a finite union of cosets of
subgroups. If a subgroup has nonzero index projection in every
remaining direction, its connected Zariski closure projects onto
every corresponding abelian factor (use density of the carrier
cyclic subgroup and of multiples of G1,G2). As the different index
directions have no common simple isogeny factor, Poincare
reducibility implies that such a closure is the entire product.
This cannot lie in the proper subset. All other cosets have
one fixed index. Work over a fixed finite splitting field as
needed, with finitely many original carrier translates.
There is no assertion of effective Mordell--Lang here.

## 2. Uniform heights BEFORE choosing either coefficient

Use h for absolute logarithmic height, d_b=log rad(den(b)), and
put U=h(X), s=a X^4+r X^2, M=B_n+8s, H=h(M), a=1.
We consider X!=0, so s>0 and M>=B_n. We will fix both coefficients
only after establishing uniform estimates in m,l,n and free X.

First, the pairwise gcd argument of Sections 1--2 of the
[independent-anchor proof](../elliptic_anchor45_20261209/README.md)
applies to the three pairs of independent index directions:
(trace, shift), (trace, anchor), and (shift, anchor). For every
epsilon>0 it gives

    log gcd(den(t+6),den(c_l)) <= epsilon(m^2+l^2)+O(1),
    log gcd(den(t+6),den(B_n)) <= epsilon(m^2+n^2)+O_k(1),
    log gcd(den(c_l),den(B_n)) <= epsilon(l^2+n^2)+O_k(1).

For the first and third inequalities the same proof is even simpler
than for the trace: the independent elliptic coordinate has a
single double pole. In each product principalize the ideal of
the intersection of the two reduced pole supports. For the trace
the local ideal is (uv,w), handled by the two successive blowups
in the 46 proof; for two elliptic coordinates it is (u,w).
The canonical discrepancy dominates the gcd exceptional divisor.
At good primes the denominator depths are bounded by twice the
reduced pole heights for trace and shift, and by 2k times that
height for B_n. Apply empty-boundary Vojta with an arbitrarily
small ample error on this fixed blowup. Its proper exceptional
image on the pairwise grid lies in finitely many fixed-index
lines by Section 1; each such line has bounded gcd because one
denominator is fixed. Fixed bad-prime contributions are bounded
or excluded by the local preparation. This gives the displayed
estimates with any prescribed epsilon, not a prime-density
assumption.

Both t+6 and c_l are nonnegative. Before reduction their sum
has numerator and denominator at least those of either summand.
The loss upon reducing is at most the logarithmic denominator
gcd. By the retained trace-index estimate and the elliptic
height formula h(c_l)=2*l^2*hat h(G2)+O(1), the first gcd
bound, with sufficiently small epsilon, therefore implies

    m^2+l^2 <= C(1+h(r)).

For example, bound m^2+l^2 above by a fixed multiple of
1+max(h(t+6),h(c_l)), use the gcd bound in the opposite
direction and absorb its small coefficient. This also covers
bounded-index and zero trace cases. In particular

    m^2+l^2 <= C'(1+h(s)+U),

since r=s/X^2-a X^2. The constants here do not depend on k.

Next den(r) divides lcm(den(t+6),den(c_l)), so the second and
third pairwise bounds give

    log gcd(den(r),den(B_n))
        <= epsilon(m^2+l^2+n^2)+O_k(1)

with any prescribed epsilon after rescaling it.
At a good anchor pole xi has depth 2e, so B_n has depth 2ke.
The excess-depth estimate on E1 with boundary O gives
sum_(e>0)(e-1)log p <= delta h(xi)+O(1); as in the
independent-anchor proof the total depth at even e is an
arbitrarily small multiple of h(B_n). At odd e the depth
2ke is 2 mod 4. Cancellation in B_n+8s at such a prime
requires equality of the pole depths b of B_n and s.
For integral X this requires a trace-plus-shift denominator
depth f>=b; for X of pole depth d>0, if f<2d the pole depth
of s is 4d, not b. Otherwise b<=2d+f<=2f, even if the
two terms in s cancel. In all cases the possible loss is
<=2 min(b,f). Thus the total lost denominator logarithm
in adding B_n and 8s is at most

    delta' h(B_n)+epsilon'(m^2+l^2+n^2)+O_k(1),

for arbitrarily small positive delta',epsilon'. The height
formula h(B_n)=k h(xi(T_n))+O_k(1), with h(xi(T_n))
quadratic in n, gives n^2<=C(1+h(B_n))+O_k(1), C
independent of k>=1. Positivity, as in the preceding
addition of t+6 and c_l, now gives for every eta>0

    max(h(B_n),h(s)) <= (1+eta)H+eta U+O_eta,k(1).       (A)

Also d_B<=h(B_n)/k+O_k(1), d_M<=d_B+d_s+O(1), and the
normalized truncated two-fibre count for F=B_n over
{b0,infinity} is <=2h(B_n)/k+O_k(1) because
B_n-b0=xi(T_n)^k. In particular

    m^2+l^2=O(H+U+1),                                 (B)

where the leading height coefficient is independent of k.
All comparisons concern the actual rational values in a
fixed coefficient field. The positive real and local
conditions on the coefficients do not require uniform
integrality of their denominators at every prime.

## 3. Fix the finite contact menu and the universal exceptions

Choose the two contact quartics and the finite curve menu from
Section 2 of the [46 proof](../ramified_contact46_20261209/README.md),
with its full generic pole conditions (not merely the inequality
lambda>=1/3). Use contact epsilon 1/1000 instead of 1/100;
the moving-contact construction works for any such fixed
positive epsilon. Its exceptional set and good parameter open
are fixed before either new coefficient. Let C be each normalized
nonboundary exceptional curve, with nonconstant mu=M and
logarithmic degree lambda=(2g(C)-2+q_mu)/deg(mu)>=1/3.
Constant-M components and exceptional singularities of the
finite menu give finitely many fixed M-values, excluded by
large B_n. Let C0 denote its projected normalization in the
two rational contact coordinates. The map C->C0 has degree
one or two, and mu factors through it.

First set aside all C with deg(mu:C0->P1)=1.
For these lambda>=1. Here is why the full generic pole
conditions matter. A genus-zero C would have at most two
poles and degree at most two, contrary to the rational
curve part of the 46 theorem. A genus>=2 C has ratio at
least 3/2. For genus one the degree-one lift case gives
lambda=1; if the lift has degree two and both deformation
contractions are nonzero, both coordinate pole sets are
simple, hence mu has two simple poles and lambda=1.
If one contraction vanishes the other pole set is simple
and disjoint; with both coordinate functions nonconstant
each has degree at least two on the double lift, so the
sum would have degree >=4, a contradiction. Both vanishing
also gives disjoint simple poles. A vertical or horizontal
nonboundary curve is the genus-one fibre with two simple
poles, by the chosen nonbranch pole. These arguments are
exactly the finite-family deformation conditions of the
46 proof. The set-aside curves will be removed in Section 7
after c_l is fixed.

For the other C use the
[direct log-product inequality](../effective_moving_contacts_20261209/direct_log_product.md)
with A replaced by a smooth projective resolution of
A=S x E2 carrying the morphism r, preserving the open where
the two trace summands and u(Q) are finite. Its canonical
divisor is effective, supported outside this open. Use
F=mu-8(a X^4+r X^2) and the reduced boundary of
{b0,infinity}, resolving the pencil as in that proof.
There is no requirement that r have poles of multiplicity
at most two on this three-dimensional base resolution:
the direct log comparison explicitly works for any r
which is a morphism to P1. Its lower bound is

    h_(K_V+D_F) >= (1/4)H+2U-O(1),

since 1/4<lambda and the canonical divisor of the resolved
abelian base is effective away from the finite-chart
boundaries. On C the degree of mu is positive, so any
fixed ample height is O(H+1). On the resolved base use
(B); on the fixed pencil resolution use the rational
inverse on the preserved open. Thus the ample error
can be taken <=(H+U)/100+O_k(1) with a single epsilon
fixed BEFORE k. The discriminant of the actual contact
lift over the fixed splitting field is <=R/2+O(1), R
the logarithm of the consumed-prime product. This is
the same square-ratio parity and normalized quadratic
discriminant calculation as in the 46 proof. The consumed-prime product and detector exclusions are the original fixed ones: neither the moving shift's nor the moving anchor's denominator primes are discarded from R. Only fixed model/preparation primes enter the Vojta additive terms.
With eta=1/1000 in (A) and k>=10000, Vojta therefore gives

    R/2 >= (23/100)H+(198/100)U-O_k(1)                (C)

off a fixed proper exception in the resolved
A x C x P1. The exceptional set does not depend on k,
since all geometric data and the Vojta epsilon have been
fixed; the anchor exponent is used only in bounding the
truncated counting term after this application. For false
tuples the unchanged detector gives

    R/2 <= (5/4)U+(1/4)log(1+|m|).                   (D)

Together (B),(C),(D) bound H+U, since log(1+|m|)
grows only logarithmically in H+U. Thus for large B_n
any false tuple must be in the fixed proper exceptions.

The choice of b0 can be made simultaneously for these
pencils and ALL fixed-carrier-index versions (where A
is replaced by E2 and r=t(P_m)+6+u(Q)).
Avoid the finite critical values of each full pencil
and of mu. For a fixed m the finite critical values of
the pencil lie among mu_crit and
mu_crit+2r_crit^2/a, with r_crit=t(P_m)+6+u_crit
rational (the finite critical values of u on E2 are
0,4,-10). For each rational mu_crit select a different
odd prime p not dividing its denominator or 2a and
require b0=mu_crit+p mod p^2 in Z_p. Then
a(b0-mu_crit)/2 has odd p-valuation and is not a
rational square. Nonrational mu_crit cannot yield
a rational critical value of that form. The Chinese
remainder theorem allows all these conditions with
b0=1 mod 8, b0 positive and outside the finitely many
other prohibited values. No search over infinitely
many critical-value conditions is needed.

Project the proper exceptional set of each universal
application to A x C0 x P1_X, using the fixed finite
normalization map from C and the graph of F on the
actual open. Projected actual points are rational over
a fixed number field, even when the lift to C is
quadratic. The image dimension is <=dim(A)+1. Components
not dominating A and the locus where fibre dimension
over A exceeds one lie over a fixed proper subset of A.
Its grid intersection is in finitely many fixed l or
fixed m lines. Discard these finitely many l. For each
of these finitely many m use the fixed-index E2 pencil
from the preceding paragraph and apply the same direct
log comparison and Vojta with (A),(B). Its projected
exception has dimension <=2 and hence generic fibre
dimension <=1 over E2. Omit the finitely many E2 points
where this fails or where a component does not
dominate E2; this excludes only finitely many l.
All these operations precede the choice of k.

On the remaining fibres over A (and over E2 in the
fixed-index lists) there are curves and points only.
There is one finite upper bound D0 for the degrees of
all nonconstant F-maps on their normalized irreducible
curve components. For instance take the graph of F
in the product with P1_B and a projective embedding
of C0 x P1_X x P1_B; a finite affine cover of the base
gives finitely many fixed equations for the graph
closure. Specialization and Bezout bound degrees of
curve components uniformly, hence bound the degree
of their projection to P1_B. Restrict to components
meeting the actual open, not extraneous graph pieces
at indeterminacy. Equivalently use finite-type
stratification and bounded degrees of the generically
finite maps in the fibre. Include the finite fixed-index
lists in this bound. Choose an odd prime
k>max(10000,D0,4). The nonconstant F-map degree bound
on every fibre, not just the generic one, will permit
the final fixed-m exclusions without reselecting k.

## 4. The decisive degree-one obstruction over abelian bases

The following geometric fact is unconditional.

Let K be algebraically closed of characteristic zero, J a product
of elliptic curves, r a nonconstant rational function on J,
a!=0 a constant, C0 a smooth proper curve and mu a nonconstant
rational function of degree e0>=2 on it. There are NO rational
functions z in C0(K(J)(B)) with finite mu and X in K(J)(B)
satisfying

    mu(z)=B+8(a X^4+r X^2).                           (E)

Here B is transcendental over K(J). The same is true if J is
replaced by any finite etale cover of J with r pulled back:
over K it is an abelian variety up to translation and a suitable
multiplication map on J factors through the cover. Pulling back
a section gives one on a product of the original elliptic curves
with a still nonconstant r.

**Proof.** If C0 has positive genus, a map from the B-line
over K(J) to C0 must be constant. Then the right side cannot
have degree zero: if X is constant it has degree one, and if
X is nonconstant its fourth-power term has degree 4 deg(X)
and cannot cancel the degree-one B. So C0 must be rational.

If e0=2, apply both cases of the unconditional
[degree-two section theorem](../elliptic_anchor45_20261209/degree_one_sections.md)
over the algebraic closure of K(J). A constant X would require
degree-one mu, already excluded; otherwise those elliptic-surface
rank-zero arguments apply with the fixed scalar r in that
algebraic closure. They handle both a double pole and two simple
poles, including r=0.

For e0>=3, identify C0 with P1 over K and complete the square:

    T=B-2r^2/a,    Y=X^2+r/(2a),
    mu(z)=T+8aY^2.

The field K(J)(B) equals K(J)(T), with T transcendental over K(J).
The smooth projective curve D_T over K(T) defined by the
last equation is geometrically integral: the generic zeros
of mu(z)-T are simple, so its double cover of P1 is branched.
By Riemann--Hurwitz its genus is (e0+o-2)/2, where o is the
number of odd-order poles of mu. In particular its genus is
positive. Its total surface is rational over K: its function
field over K is just K(z,Y), since T=mu(z)-8aY^2. This
rationality, rather than a claim of nonisotriviality for every
genus-one family, is essential.

The putative z,Y define a rational map from J over K(T) to D_T.
This map must be constant. To verify this, if nonconstant,
its restriction to at least one elliptic factor, after fixing
the other coordinates at suitable K-points, is nonconstant.
Indeed if every such restriction were constant, successive
factorwise constancy on dense opens would make the original
map constant. K-points of the fixed factors remain Zariski
dense after extending scalars to K(T). A rational map from
the smooth proper elliptic curve to D_T extends to a morphism.
For genus >=2 this contradicts Riemann--Hurwitz. For genus 1
the image of its identity supplies a K(T)-rational origin
on D_T; after translation the nonconstant morphism is an
isogeny. Its dual gives a nonconstant map from D_T over K(T)
to the CONSTANT elliptic factor over K. On function fields
this is a nonconstant rational map from the rational total
surface K(z,Y) to that constant elliptic curve, impossible
by restricting to general lines in P2. This argument also
covers isotrivial nontrivial twists of genus-one D_T, and
does not require identifying their j-invariants.

Thus z,Y lie in K(T): a constant rational map on the
geometrically integral J over K(T) factors through a
K(T)-point (evaluate at a K-point in the domain). Moreover
Y is nonconstant in T. Otherwise mu(z)=T+constant gives
a rational inverse of the degree>=2 map mu, impossible.
The remaining equation

    X^2=Y(T)-r/(2a)

cannot hold in K(J)(T). Since Y(T) is nonconstant, the
level r=2aY(T) is a generic level of r. On a nonempty
open where r is a morphism, its generic fibre is
nonempty and smooth in characteristic zero (generic
smoothness); after base extension along the finite
separable map T->2aY(T) it has multiplicity one on
each component. Equivalently a simple generic
zero divisor of r-2aY(T) in J over K(T) gives an
odd divisorial valuation. It cannot be the divisor
of a square. This contradiction proves (E).

For the genus-one argument the dual isogeny is taken after identifying D_T with an elliptic curve over K(T) using the image of the identity. Its map to the constant factor is over K(T), not over a varying algebraic extension of that field; hence it does induce the forbidden rational map of the rational total surface.

The proof only needs nonconstant r on J. This is why the
shift c_l is a varying independent elliptic coordinate
until after all exceptional-fibre analysis. In particular,
on a fixed m slice J=E2, the function r=t(P_m)+6+u(Q)
is still nonconstant. With only a single elliptic anchor
the fixed-m step would have r constant and the argument
would not close the degree-one families.

## 5. All dominating families are now eliminated

Apply the [prime-degree base-change lemma](../elliptic_anchor45_20261209/README.md#6-prime-degree-anchor-base-change-preserves-ramification)
with the fixed k of Section 3: every geometrically integral
F-curve of degree 2<=d<k, base-changed by
beta:E1->P1_B, beta(T)=b0+xi(T)^k, stays integral
and becomes ramified over E1. The proof uses the absence
of a quadratic intermediate field of beta, the prime k
larger than d, and survival of a finite branch value;
it works over the algebraic closure of the function
field of any carrier.

For clarity the following finite-cover procedure specifies
the exceptional-line handling and the order of choices.
Work over a fixed number field containing the geometric
components and all original carrier translates.

* For each projected exceptional component W of Section 3
  use its map (P,Q,z,X)->(P,Q,F) to A x P1_B. If its
  image is not dominant, pull back its proper closed image
  under beta. The grid lemma yields finitely many fixed
  l,n or m hyperplanes.
* Otherwise the map is generically finite. In its function
  field take the relative algebraic closure of K(A) (over
  a fixed field of definition, then geometrically). This
  is a finite extension; over its algebraic closure the
  generic F-curve has degree d, with 1<=d<=D0. If d>=2,
  normalizing A x E1 in the base-changed field produces
  a finite normal cover ramified in the anchor direction
  by the preceding lemma. Every geometric component is
  so ramified, since over the algebraic closure of the
  carrier the F-curve is integral of that degree.
* If d=1, the component is generically birational to
  J' x P1_B, where J' is the finite normal carrier cover
  corresponding to the relative algebraic closure.
  If J'->A is geometrically ramified, the actual fixed-field
  points lie over a proper closed subset of A by the
  ramified-cover argument below. If it is geometrically
  etale, Section 4 excludes the generic degree-one
  section: its r is nonconstant, also after a surjective
  isogeny pullback. This uses e0>=2, the condition in
  Section 3. Thus there is no such etale component.

In each generically finite case remove the proper target
locus where the original variety and its finite normal
model are not identified on the birational open. For an
actual point outside that locus the lift is defined over
the SAME fixed coefficient field, since both the carrier
and projected contact coordinates are so defined.
Images of removed loci are proper (restrict the target
to the finite locus of the generic graph and to the
open of the birational comparison).

For a ramified finite normal cover of an abelian variety,
use exactly the earlier Kawamata--Vojta argument: a finite
etale cover has a dominant morphism to a positive-dimensional
general-type factor; by proper etale Chevalley--Weil the
lifts of fixed-field rational points have bounded degree
and discriminant; Vojta with big canonical divisor and
Northcott makes their image non-dense on the factor.
The inverse image is proper and the finite maps to the
abelian base preserve properness. For the precise structure theorem see Corvaja--Demeio--Javanpeykar--Lombardo--Zannier, *On the distribution of rational points on ramified covers of abelian varieties*, Compositio Math. 158 (2022), 2109--2155, introduction. This is not a weak Lang
assertion about arbitrary bounded-degree points with
unbounded discriminant. The argument applies to
dimension four as well as two or three. It puts the
remaining actual index triples over a proper closed
subset of A x E1 (or of A in the ramified constant-field
case). By the grid lemma there are finitely many excluded
l,n and finitely many fixed m hyperplanes.

Now handle EVERY remaining fixed m hyperplane in this
finite list. If it was one of the initial fixed m
indices from Section 3, use its separately constructed
E2 exceptional curves/families. Otherwise restrict the
original projected exceptions to {P_m} x E2; outside
the already discarded finite l and the finitely many
new dimension-jump points on E2 the fibres are curves
or points. Their nonconstant F-degrees are <=D0 by
the uniform fibre bound fixed before k. In fact for m
not in the initial list, the original jump locus on
the actual grid can occur only at the initially
excluded l. Decompose the restricted families
geometrically. Use the same three-case procedure with
J=E2: non-dominating image, degree>=2 ramified after
anchor base change, and degree-one constant-field
extension (ramified or etale). Section 4 applies
with nonconstant r=t(P_m)+6+u(Q). The grid lemma
on E2 x E1 now leaves only finitely many l or n
lines, NO further free carrier index. Include these
in the excluded lists. Components with F constant
over a carrier fibre map to a proper locus; in
dimension-zero index slices their finitely many
values exclude only finitely many n. Singular points
and exceptional birational boundaries have already
been included in the proper target loci of this
same procedure.

This analysis terminates after the finite fixed-m step:
only l and n need be discarded after it. In particular
there is no circular choice of a new k for later fixed
carrier indices. The entire degree bound, including
the earlier dimension-jump replacements, was chosen
before k. The cases where a generic high-degree
component specializes to degree one are not silently
discarded: the fixed-m analysis treats them by Section 4.

It follows that for each C with e0>=2, after excluding
finitely many shift and anchor indices, all false
tuples with sufficiently large B_n are excluded.
This is the required elimination of the dominating
families on the normalized contact curves, except
for the e0=1 curves deliberately set aside.

## 6. Fix the shift, then use the off-contact proof

Choose l outside the total finite excluded list in
Section 5, with c_l positive and the specified local
preparation; fix c=c_l. The centre is now

    M=B_n+8(X^4+X^2(t+6+c)).

For this fixed c, Sections 2--3 of the independent-anchor
proof apply unchanged to exclude ALL false tuples off the
fixed contact curves. The trace t+6+c differs from the
old one only by a fixed rational constant; its poles and
their leading orders, the reduced-trace estimates outside
the fixed denominator primes of c, the trace-index
estimate, and the positivity argument are unchanged.
In particular the fixed-source surplus and full-polar
inequalities use the same trace resolution, whose pole
multiplicities are at most two. The etale carrier
exceptions use the same two-variable polar estimate:
adding c does not change the required double-pole
principal parts. The strict off-contact margin
(9/100)(H+U) is the same. In the fixed-shift proof one
may enlarge all additive constants depending on c.
The numerical restriction k>=10000, chosen earlier,
already suffices; no new generic-F degree choice is
involved in this off-contact part.

## 7. The projected degree-one contact curves

We set aside only e0=1 curves with lambda>=1, a fixed
finite list. With c fixed, Section 4 of the independent
anchor proof applies to them. To state the numerical
margin explicitly, its full-polar contraction and
trace-contact gcd estimate give, with small enough
fixed errors,

    H >= (239/100)U-O(1),
    R/2 >= (97/100)H-(101/100)U-O(1).

The second inequality is off a fixed proper exception
on S x C and also accounts for the anchor denominator
radical d_B<=h(B_n)/k+O(1). Comparing with (D) has strict
margin because (97/100)*(239/100) - 226/100 = 583/10000>0.
The same inequalities at fixed m follow directly from
curve Vojta and the fourth-power height formula.
As in Section 4 of that proof, projected exceptions
reduce to finitely many fixed carrier indices or
etale branches M=g(P_m). The freely varying X on each
remaining branch is governed by

    B_n=g(P_m)-8(a X^4+(t(P_m)+6+c)X^2).

The F-map of the X-line is degree four for every finite
r and g; this is true also at every fixed-index
specialization. The anchor base-change lemma with the
already chosen k>4 gives a ramified finite cover over
S x E1; the proper-image and grid argument leaves
finitely many n and fixed m, and the latter give
genus>=2 curves over E1, hence finitely many fixed-field
points by Faltings. Constant contact values and finite
birational exceptions are excluded by large B_n.
Thus all these set-aside curves are removed with no
further coefficient choice other than discarding
finitely many n and increasing the eventual B_n.

## 8. Final polynomial and integer completeness

Now choose n outside the total finite excluded anchor
list, with B=B_n sufficiently large positive real,
integral at the finite prepared primes and 1 mod 8
at two. The real recurrence and local progressions
of Section 1 guarantee such a choice; all constants
from the fixed c proof are fixed before this choice.
Every rational zero with X!=0 and X!=m is excluded
by Sections 3--7, so any rational zero has integer
input. At X=0 soundness is automatic.

For integer completeness take the canonical source
integer witness family with difference [X]R0,
as in the [square-ratio chart](../square_ratio_contacts_20261209/README.md).
The centre M+16 is fixed before contact-prime selection.
The rational shifts c and B do not change the
ordered point preparation, local detector or pole:
choose B large enough to separate all eight offsets
and make the leading coefficient nonzero on every
true nonzero input (t+6+c>=0). At zero the old
explicit scaled-trace value is fixed and its centre
also becomes sufficiently large. Clear the
denominators of the eight fixed offsets by the
temporary fixed-list dilation of the retained prime
supplier. Choose the slope and point refinements
in the original order; the actual BB input has
the same negative-odd exclusions, foreign-prime
parity and real/dyadic preparation as in that proof.
Thus the same native-pole theorem supplies the
final witnesses. In particular there is no new
rational point realization assumption. These
statements use the earlier arbitrary-fixed-list
supplier, not a uniform prime selection with
coefficients depending on already selected primes.

For the compiler use the 45-variable fourth-power
system of the square-ratio package. Its only modified
row is the doubled height row

    x+y-32-2B-16(X_2^2+(6+c)X_2+scaled trace)=0,

where the original scaled trace is X^2 t. Equivalently
add -16c X_2 to the original row and specialize the
old anchor parameter to B. Clear the fixed rational
denominators of that row only. All other 34 quadratic
residuals are unchanged. Coordinates 1--39 are the
retained source, 40--45 the six contact registers;
there is no X_4 register. The input-square residual
X^2-X_2 is unchanged, and no other residual contains
X. Thus the sum of squares is an integer polynomial
of exact degree four with coefficient of X^4 equal
to one, hence primitive. It has exactly 45 total
variables including the input. The [companion checker](check.py)
constructs this specialization and expands fixture coefficients by both ordered and unordered convolution. Run it from the repository root with `python -B papers/conditional_few_variables/two_elliptic_anchors45_20261209/check.py`; use --write with chosen coefficient arguments to emit the quadrics. The coefficient fixtures
are not asserted to be defining members.

## 9. Scope and verification

This completes the 45-variable existence theorem
conditional on Alpöge's and the retained arithmetic
inputs. The new choices of c and B are rational fixed
coefficients, not extra existential variables. The
new geometric no-section argument is unconditional;
the height and exceptional-set eliminations use the
assumed Vojta package, with fixed degree and fixed
models at each stage. The grid/Mordell--Lang and final
Faltings exclusions are qualitative in this proof.
We neither claim a specified 45-variable member nor
change the 46-variable specified record. A full
effective implementation of these finite-index
arguments is a separate task, as is obtaining a
numerical root pair and coefficients. No smaller
unrestricted construction follows from this theorem.

The substantive novelty is the independent shift
in addition to the high-prime-degree elliptic anchor.
The square-completed double-cover family has rational
total space, even if an elliptic generic fibre is
isotrivial. This removes every degree-one section
over an etale abelian carrier and remains valid on
the fixed-source E2 slices. That is the missing case
in the single-anchor checkpoint; the latter's
partial results and negative pole theorem are retained.
