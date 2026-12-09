# A 46-variable quartic: moving contact curves, gcd charge and a high-power anchor

**Followup:** the [effective moving-contact transfer](../effective_moving_contacts_20261209/README.md) specifies the same 46-variable system by a terminating coefficient recipe under the explicit assumptions. See also its [fourth-power surplus](../effective_moving_contacts_20261209/fourth_power_surplus.md) and [direct log-product](../effective_moving_contacts_20261209/direct_log_product.md) partial results. The historical proof below uses only the qualitative statements.

**Conditional theorem (conditional on Alpöge's and the retained arithmetic inputs).**
There are two fixed monic quartics A,B with four distinct integer roots each,
and a sufficiently large fixed integer B_anchor congruent to 1 modulo 8
on a suitable fixed high-power progression,
for which the eighth-power member of the
[six-coordinate square-ratio chart](../square_ratio_contacts_20261209/README.md)
defines the rational integers by a single polynomial of exact degree four
in **46 total rational variables**, including the input. The polynomial
is the squared sum of the 36 existing quadratic residuals. The old
comparison precision p^2 suffices; no new precision register or pole
witness is introduced.

The threshold and the pole choice in this proof are ineffective. The
46-variable result is relative to the retained 49/47-route point-chart,
trace-height, simultaneous-prime and BB pole inputs, ordinary rational
abc, and the supplied fixed-degree Vojta and weak Bombieri--Lang
statements. The latter can also be deduced for fixed-field points from
the assumed Vojta inequality with empty boundary and a big canonical
divisor, by Northcott. No assertion that these assumptions are proved,
that the old arithmetic suppliers have been independently established,
or that an evaluated defining numerical polynomial is available is made.
The 47-variable specified construction remains a separate record.

There are three new ingredients: (i) select the contact parameters
*after* applying fixed-degree Vojta to one moving family; (ii) quantify
all remaining connected ramified contact curves by deforming their
normalizations, and cancel the trace-denominator charge by a gcd blowup;
(iii) dispose of the projected étale exceptions by choosing the anchor
on a sufficiently high fixed power progression. The latter changes
coefficients only. Neither the old universal rational-curve estimate
nor the qualitative fixed-curve mass lemma alone implies this theorem.

## 1. Carrier height bounds for the eighth-power anchor

Use the physical source and exact local implication of
[linear reciprocal 50](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md)
and [projective 49](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md).
The pinned 47 rows retain the same point chart and detector. In particular
for X!=0, the scaled difference is X^2 t where t=Tr x(A_car), and
A_car=[m]R0+T0 with integral free index m and one of finitely many
torsion translates. In the two real embeddings x>=-(3±sqrt(2)), hence
r=t+6>=0. Set

    s=X^8+X^2 r,    M=B_anchor+8s,    H=h(M).

For nonzero X, s>0; positivity and integrality of B_anchor give
H>=h(s)-log 8 and H>=log B_anchor. All constants below are uniform
in positive integral B_anchor.

The [reduced trace polar estimate](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/alpoge_linear_trace41_20261208/README.md)
gives, for any fixed epsilon>0 and f_p=v_p(den(t)),

    sum_(f_p>=3) (f_p-2) log p <= 3 epsilon h(t)+O(1),
    sum_(f_p odd>0) log p <= epsilon h(t)+O(1).

For X=a/d and r=c/f in lowest terms with d,f>0, c>=0, put
G=gcd(d^6,f). The fraction before cancellation is

    s=a^2(a^6 f/G+c d^6/G)/(d^8 f/G).

A prime dividing d can cancel only when f_p=6 v_p(d); at that prime
the lost exponent is at most 8v_p(d)<=2(f_p-2).
At primes outside d the cancellation divides f/G (the numerator
in parentheses is a unit whenever f_p>0). Positivity bounds both
the reduced numerator and denominator, giving

    h(s)>=8h(X)-6 epsilon h(t)-O(1),
    h(t)<=h(s)+8h(X)+O(1).

The case r=0 follows directly. With epsilon=1/10000 these imply

    h(X)<=gamma H+O(1), gamma=(1+6epsilon)/(8-48epsilon)<13/100,
    h(t)<=(1+8*13/100)H+O(1),      m^2=O(H+1).        (1)

The last step is the retained trace-index theorem. Write d_M=log
rad(den M). Away from 2 a depth-one pole of M, at a prime not dividing
d, requires odd f_p. At a prime dividing d it requires cancellation,
hence f_p=6v_p(d)>=6. The radical of the latter primes is at most
one quarter of the excess-depth sum. All other pole depths are at
least two, so

    d_M<=H/2+(7/8)epsilon h(t)+O(1)<=51H/100+O(1).   (2)

The parent projective gate works at every consumed good prime with
X a unit and implies X-m in p^2 Z_p. This uses exactly the existing
47-row detector; in particular the valuation proof is the unit-input
lemma and (C)--(D) in linear reciprocal 50, followed by the
projective-pole argument of 49. For the square-ratio contact put
R=sum log p over its consumed primes outside the fixed exclusions.
By the exact all-prime parity identity of the six-coordinate chart,
this is the odd-valuation radical of A(x)B(y), up to a bounded
fixed-prime contribution. Discarding primes dividing either reduced
numerator or denominator of X costs at most 2h(X). Thus for a false
tuple X!=0,m,

    R <= (5/2)h(X)+(1/2)log(1+|m|).                 (3)

This inequality also holds if the consumed set is empty. We do not
assume a consumed prime exists in order to prove its lower bound.

## 2. A fixed exceptional menu with log-degree ratio at least 1/3

Take the fixed Kummer resolution Y of (E1 x E2)/{+/-1} and pole
parameter surface T=E1 x E2 of
[universal low-pole choice](../universal_low_pole_contacts_20261209/README.md).
The elliptic factors are geometrically nonisogenous, have full
rational 2-torsion and have a rational point pair generating a
Zariski-dense cyclic subgroup. In their quotient coordinates u,v,
the two moving poles are at s=u(P), r0=v(Q), with P,Q finite
non-2-torsion. Write x=1/(u-s), y=1/(v-r0), and M=(x+y)/2-16.
Here r0 is a contact parameter, unrelated to the trace r in Section 1.

Use the very same fixed fourfold V over the good open of T, with two
blowups at each base section, and compactify and resolve as in that
note. If D is the reduced polar fiber of M, then over the good
parameter open

    K_V+D=rho^*(D_x+D_y),    L_total=[D_x+D_y].

The extension class L_total on Y x T is nef and big (pullback of an
ample bundle on the quotient product). This calculation is unchanged
if a common rational nonzero scaling and affine shift of both
contact coordinates is made *after* specialization; use the unscaled
pencil for the Vojta application, then the induced affine transform
of M. The contact polar support, degrees and asymptotic heights
are unchanged. Fixed denominators introduced by this scaling affect
truncated counting functions only by O(1).

Apply **fixed-degree Vojta** to this one fourfold, with absolute
degree bound two for actual rational parameter points and quadratic
contact lifts. Use a sufficiently small epsilon: choose an ample
height bounded by a fixed multiple of h(L_total)+O(1) off a proper
support by Kodaira's lemma, and add that support to the exceptional
set Z. After specialization at any one good rational parameter,
outside Z we obtain

    R >= 2(1-1/100) H-2 d_M-O(1).                  (4)

Indeed the Kummer point lies in Q(sqrt(A(x)B(y))), whose absolute
root-discriminant logarithm is <=R/2+O(1). The reduced pole counting
function is <=d_M+O(1), and the K+D height on the fixed fiber is
h(x)+h(y)+O(1)>=H-O(1). This repeats the contact calculation in
[contact followup](../alpoge_new_routes_20261209/contact_followup.md)
on the universal fourfold, not separately on an already chosen
surface. Fixed-degree Vojta suffices, unlike the earlier theorem
about every rational curve over fields of arbitrary degree.

We next show that the rational pole parameter can be chosen so that
every curve in the specialized Z meeting the contact open and on
which M is nonconstant has

    delta/e=(2g(C)-2+q_M(C))/deg(M|C)>=1/3.          (5)

All genera and pole counts refer to smooth normalizations. Curves
with M constant and isolated exceptional points give only finitely
many fixed M-values, hence cannot occur when B_anchor is large.

### 2.1 Families and differential contraction

Push Z to Y x T, discard its vertical components, and shrink T so
that every remaining component has fiber dimension at most one.
After finite base extension splitting generic components, normalize
the finitely many curve families and spread out their smooth
projective normalizations and maps to Y. After shrinking again their
genus, degrees of the quotient maps, and the reduced pole and
degree data of M agree with the generic fibers. One can split the
finite pole divisors by finite separable base extension and remove
the loci of collisions and order drops; the maps of smooth curves
then have constant degrees and pole multiplicities. Bad loci on
the finitely many finite base covers have proper closed images in T.
This only concerns finitely many families, not all curves on Y.

Work on one generic normalized curve C over a finite extension of
the characteristic-zero function field of T. Coordinates s,r0
give independent base derivations d/ds and d/dr0 on that field,
extended uniquely over the separable extension. Contract the
pullback of the nowhere vanishing regular two-form omega_Y with
local horizontal lifts of the two derivations, and restrict to the
curve. The resulting alpha_s, alpha_r0 are global regular
differentials on C: different lifts differ by vertical tangent
vectors, and two vertical tangent vectors pair to zero. This
argument uses smoothness of the normalized family, and does not
require that the image curve be smooth or embedded.

If alpha_r0 is nonzero and the u-map has degree a, the total
surplus of its poles at u=s, namely a-q_x, is at most 2g-2.
At a pole of order j, split the corresponding section and choose
a smooth relative parameter z so that u-s=z^j times a unit.
For the derivation fixing s, both vertical differentiation and
horizontal differentiation of u-s vanish to order at least j-1.
The fiber u=s is smooth (s is not a branch value); in local
coordinates omega_Y is a unit times du wedge dw. Its contraction
therefore vanishes to order >=j-1 at that point. Sum and use the
canonical degree of a nonzero differential. Similarly, if
alpha_s is nonzero, b-q_y<=2g-2 for the v-map of degree b.

If alpha_r0=0, the projected curve image in P1 x P1 is independent
of r0 up to algebraic extension of the field of s. To verify this
precisely, on the finite-étale contact open write an irreducible
affine equation G(u,v)=0 of its image, with one coefficient
normalized to 1. Vanishing of the contraction means the derivative
of the map is tangent to the image at its generic smooth point.
Differentiating G shows that the coefficientwise derivative dG/dr0
vanishes on the image. Its degree is at most deg G, so it is a
scalar multiple of G; the normalized coefficient forces zero.
The constants of d/dr0 in the finite function-field extension
are algebraic over the field of s (differentiate a monic minimal
polynomial to prove this). The finite Kummer cover then shows that
the curve itself is defined over such an algebraic extension.
Consequently the independent parameter r0 gives simple y-poles,
disjoint from the x-poles, on the generic normalization. Similarly
alpha_s=0 gives simple, disjoint x-poles. If both vanish the curve
is constant. This conclusion also follows for rational curves
from K3 non-uniruledness. For constant curves avoid the finitely
many critical values and simultaneous-pole incidences.

If one quotient map is constant on a nonboundary curve, the curve
is a genus-one fiber of the other double cover; the moving pole of
the other quotient is nonbranch, so e=q_M=2. This case satisfies (5)
directly, without the derivative argument.

### 2.2 The connected ramified case

For rational curves both contractions vanish; after the generic
choice just described q=e=a+b. Both maps have degree >=2: degree
one would make the normalized abelian lift isomorphic to one
elliptic factor and nonconstantly mapping to the other, contrary
to geometric nonisogeny. Hence e>=4 and (q-2)/e>=1/2.

For positive genus, if both contractions are nonzero then
e-q_M<=4g-4, since cancellation of poles in a sum cannot increase
the order-minus-one surplus. Consequently delta>=e-(2g-2) and
delta>=2g-1, giving delta/e>=1/2. If both contractions vanish the
simple disjoint poles give an even stronger bound.

Suppose exactly one contraction vanishes, say alpha_r0=0.
The y-poles are simple and disjoint, so e=a+b and q_M=q_x+b.
This is the case in which automatic transversality for x is not
justified. Pull back C to the abelian product and normalize. If
connected, this double cover has branch count R_K<=4 min(a,b),
because branch points map to simultaneous 2-torsion; the degree
of the map of the lift to each elliptic factor is the corresponding
quotient degree on C. Riemann--Hurwitz on the double cover gives
2g(lift)-2=4g-4+R_K. The pullback of x has poles above the two
non-2-torsion points +/-P. Its pole surplus is at most the total
ramification of the map to E1, and is exactly 2(a-q_x) because
the Kummer lift is unramified at these poles. Thus

    a-q_x <= 2g-2+R_K/2 <= 2g-2+2b.

For a disconnected lift the corresponding bound is even smaller
(<=2g-2). Therefore

    e <= q_M+2g-2+2b <= 3 delta.

The symmetric case is identical. This proves (5) for every member
of the finite specialized menu after removing the indicated proper
bad loci. In particular it handles the previously missing connected
ramified lifts, including projected rational and elliptic curves.
No uniform bound for *all* positive-genus curves on the K3 is claimed.

Choose a rational pole parameter from the dense cyclic subgroup
outside the finite union of proper loci. Convert to monic rational
split quartics by the formula in the earlier pole-choice note,
then clear all eight root denominators with one common positive
integer dilation. This preserves the genus, pole data and (4)
for the affine-rescaled sum. All contact coefficients and the
finite menu C are now fixed, before the anchor is chosen.

## 3. Charge the trace-denominator primes on S x C

Let S=E_d x E_d' be the original source abelian surface, P_m its
dense cyclic orbit (split the finite torsion translates). Its
reduced trace pole divisor A is the union of the two identity
fibers. Fix a curve C from Section 2, its smooth normalization,
and the morphism mu=M on it. Put D_C=(mu=infinity)_red.
Work over a fixed field containing S,C and their maps. The actual
contact point Q, after a fixed extension, belongs to a field F of
bounded degree and

    log rootDisc(F)<=R/2+O(1).

This follows directly from the quadratic discriminant formula:
at every unramified good rational prime an odd valuation of the
rational product A(x)B(y) is the only possible new tame quadratic
ramification, with absolute normalized discriminant contribution
at most (log p)/2. Fixed bad primes have bounded contribution
because degrees are bounded. Normalization introduces no varying
extension at smooth image points; the finitely many omitted
singular image points have fixed M-values.

On S x C blow up the intersections of the reduced trace fibers
with the polar points of mu, in succession, using strict transforms.
The two simultaneous trace poles cause no problem: locally the
ideal is (uv,w); blowing up (u,w) leaves residual ideal (v,w/u)
in the chart w=u w1, and the other chart is already principal.
Blow up that residual center. Thus the ideal (I_A,I_D) is
principalized and the exceptional divisor E has local height the
minimum of the local heights of A and D=pr_C^*D_C. The centers
are smooth codimension two; no later center is generically
contained in an earlier exceptional divisor. The reduced total
pullback D' is SNC, and

    K_V+D'=pr_C^*(K_C+D_C)+E

(with the maps to S x C understood). This follows from discrepancy
one for each blowup and pullback multiplicity one for the D
component through its center.

At a good prime where M has a pole and X is integral, equation
M=B_anchor+8(X^8+X^2(t+6)) implies t has a pole. Then at each
place of F above this rational prime the source reduces to A and
Q reduces to D_C, so E charges at least the normalized truncated
count of D'. At other primes contributing to that count, the
rational input has a denominator. Summing normalized local
counts, including possible ramification of F, gives

    N_D'^(1)-h_E <= log rad(den X)+O(1)<=h(X)+O(1).

The assertion compares normalized counts at each place, not a
full log p to a potentially ramified-place count. Effective divisor
heights are bounded below off their supports at the finitely
remaining places.

Apply fixed-degree Vojta on this fixed threefold, with a small
epsilon. The ample height of its actual lifts is O(H+1) by (1)
and the fixed rational inverse map (the points are in the open
where trace and contact are finite). For lambda=13/40<1/3,
positive-degree height comparison on C gives h_(K_C+D_C)>=lambda
H-O(1). Choose epsilon so the error is <=H/200+O(1).
Outside one proper closed exceptional set per curve we obtain

    R/2 >= (8/25)H-h(X)-O(1).                       (6)

The margin after (3) and (1) is

    16/25-(9/2)(13/100)=11/200>0.                  (7)

This is the promised numerical budget; no unspecified large
comparison precision is needed. Outside the ambient contact
exceptions, (4) and (2) give an even larger margin:
R >= (24/25)H-O(1), versus (5/2)h(X)+O(log(1+|m|)).
The logarithm in (3) is absorbed using m^2=O(H+1).
All these comparisons are uniform in B_anchor.

It remains to deal with the exceptional sets in (6). Project them
to S x C0, where C0 is the normalization of the image of C in
P1 x P1. Use the fixed maps and omit their lower-dimensional
birational boundaries. Actual projected coordinates x,y are
rational; the normalized projected point, wherever its birational
inverse is defined, is rational over the fixed field, even though
the Kummer point itself may lie over a varying quadratic field.

Components not dominating S give finitely many indices by the
retained dense-orbit Mordell--Lang argument. For each fixed such
index t is fixed and one applies curve Vojta directly: its
truncated pole count is <=h(X)+O_t(1), giving the same (6)
using (1), outside finitely many curve points with fixed M.
This also handles freely varying inputs at all discarded indices.

A dominating component of the projected proper set has dimension
two and yields, by normalization, a fixed finite normal cover of S.
Its actual points are rational over the fixed coefficient field
on the birational open; omitted boundaries project into proper
closed subsets of S. For a ramified cover, Kawamata's structure
theorem and proper étale Chevalley--Weil put its fixed-field points
in a proper closed subset, under weak Lang (or fixed-field Vojta
and Northcott on the general-type factor). See the fully specified
geometric and arithmetic reduction in
[the previous ramified-cover proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2b6030a9d58e9f1e6ec63a0914a709f4e29245e3/docs/exceptional47_ramified_covers_20261208.md).
Its image is proper on S, so only finitely many orbit indices
remain. This use of Lang is on the rational *projected* curve
cover, not on all bounded-degree points of a ramified cover.

For an étale cover, split finitely many residue classes of m and
torsion choices and pull the functions back along translated
isogenies as in
[étale polar degrees](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/19658d605845a8061cf4fbfcfb6256665facf520/docs/exceptional47_etale_polar_degrees_20261208.md).
We are now on S itself, with a fixed dense cyclic orbit P_n and
a fixed rational function g on S giving the contact value M,
and r=r1+r2+6 giving the pulled-back trace. Each r_i has simple
distinct double-pole fibers and no other poles. The contact
function g is nonconstant unless its fixed value already bounds
B_anchor. There are finitely many such function pairs (g,r).
We dispose of all these pairs by the next lemma, without a
discriminant estimate for a variable-field lift of their Kummer
curves.

## 4. Logarithmic pencil lemma on the remaining étale branches

Let S be as above, g nonconstant, and r have only double poles
along the fixed horizontal and vertical trace fibers. Set

    F(P,X)=g(P)-8(X^8+r(P) X^2).

There exist a fixed integer b0=1 mod 8 and an integer k>=1, chosen
simultaneously for the finite list of such pairs, so that for all
sufficiently large integers T divisible by 8 the relation

    F(P_n,X)=B_anchor=b0+T^k,
    X in Q,  g(P_n)=B_anchor+8(X^8+r(P_n)X^2),
    r(P_n)>=0

has no tuples on these branches (including freely varying X).
Here g(P_n),r(P_n) are actual rational values. The proof uses
the already established h(X)=O(h(g(P_n))+1); alternatively
any such uniform bound is sufficient.

### 4.1 Geometric log-height comparison

Choose b0 outside the finite set of critical values of F on the
open where g,r are regular and X finite (generic smoothness).
Also avoid the finitely many constant finite restrictions of g
to the generic trace-pole components where g is regular.
Resolve the pencil F on S x P1_X, and its two reduced fibers
D=(F=b0 or infinity)_red, leaving the smooth finite-value open
unchanged. Denote the resolution by V and its projection to S
by pi. Let Q_g be the reduced polar divisor of g, and omega a
nowhere vanishing regular two-form on S. The rational top form

    eta=omega wedge dX/(F-b0)

defines a canonical divisor on V. We claim that K_V+D-pi^*Q_g
has nonnegative coefficients at every divisor whose image in S
has codimension at most one. Negative coefficients can occur
only above finitely many fixed base points.

Here are all generic-divisor checks. At the generic point of a
base divisor u=0, omega/u (if it is a g-pole) is logarithmic;
otherwise use omega. Away from the poles of g,r the finite
fiber F=b0 was chosen smooth. At X=infinity over the generic
base F has order eight, so eta is regular there. For any
divisor of V over a generic base pole, use v for its order
valuation and a=v(u)>0. If g has a pole there write v(g)=-j a
with j a positive integer; if r has a pole then v(r)=-2a.
All statements about leading coefficients below concern a
characteristic-zero divisorial residue field, not p-adic
approximations.

If X is finite, dX is regular. At F=infinity the denominator
only helps. If a g-pole cancels to finite F, r has a double
pole and X has depth l=v(X)>=0 with j a=2a-2l. In particular
l<a and

    F_X=-16 X(4X^6+r),     v(F_X)=-2a+l<0.

Use the identity

    omega wedge dX/(F-b0)
       = (omega/F_X) wedge dF/(F-b0).              (8)

At F=b0 or infinity the latter logarithmic form, also with
omega/u, has at most a simple pole. At a finite value different
from b0 the vanishing factor 1/F_X removes any possible simple
pole of omega/u. If g is regular and r has a pole, a finite F
requires l>=a. For l=a, the same derivative has valuation -a.
For l>a, F specializes to g at the generic base divisor, so
F-b0 is a unit by the choice of b0 and the form is regular.
The case with no base pole was covered by smoothness.

If X=infinity put d=-v(X)>0 and Z=1/X. If F has pole depth
at least d, use

    dX/(F-b0)=-(X/(F-b0)) dZ/Z.

The multiplier is integral and wedge products of logarithmic
differentials have at most a simple pole along any one divisor:
their potential repeated d(tau)/tau factors wedge to zero.
This includes the factor 1/u in omega/u. If F has smaller pole
depth or is finite, leading cancellation is necessary. When
v(r)!=-6d, the derivative F_X has unequal term valuations
and v(F_X)<=-7d<0. When v(r)=-6d, the double trace pole gives
a=3d. A g-pole cannot also have order -8d, because 3j=8 has
no positive integral solution. If g dominates, F cannot be
small; otherwise cancellation of the two X-terms requires
r/X^6=-1 in the residue field, so 4+r/X^6 is a unit and
v(F_X)=-7d again. Apply (8) as in the finite-X case.
This verifies every codimension-zero/one base image, with no
assumption of disjoint g and trace pole components.

To bound the other coefficients, let I be the ideal of the
finite set of base points under their images. Their negative
contribution to the height is bounded by a fixed multiple of
h_I(P_n)+O(1). Indeed on a common resolution with the blowup
of I, the pulled-back ideal divisor has positive order on
each such negative component, and effectivity of the divisor
comparison gives the corresponding height inequality off
their supports. On the fixed blowup of S the ideal divisor is
bounded coefficientwise by a fixed multiple of the effective
canonical discrepancy (resolve additional points if necessary).
Empty-boundary Vojta over the fixed field along the dense orbit
therefore gives h_I(P_n)=o(n^2), exactly as in the prior resolved
pencil proof. The proper exceptional image in S has only
finitely many orbit indices. Thus, outside the support of the
effective comparison part and the finitely many base-index
exceptions,

    h_(K_V+D)(P_n,X) >= h_(Q_g)(P_n)-o(n^2)-O(1).  (9)

The argument is independent of X, T and the value B_anchor.
The error is a base-point height on S, not an uncontrolled
height on the threefold.

### 4.2 Absorb the two-fiber count and remove exceptions

By the retained conjugate CM orthogonality identity (or the
canonical-height polarization of a nonzero effective divisor
on an abelian variety with dense cyclic point),

    h_(Q_g)(P_n)=c_g n^2+O(|n|+1),    c_g>0.

Also h(g(P_n))<=C_g(n^2+1), and all actual ample heights on V
are O(n^2+1) by the bound on X and fixed inverse maps. The actual
points lie in the open where g,r are finite and F differs from
b0; all lifts are over one fixed field. At F=b0+T^k the normalized
truncated count of the two fibers satisfies

    N_D^(1)<=log rad(T)+O(1)
            <=(1/k)log |B_anchor-b0|+O(1)
            <=(C_g/k)(n^2+1)+O(1),

since g(P_n)>=B_anchor>0. Choose k with C_g/k<c_g/4 for every
pair; choose Vojta epsilon so the ample-height contribution
is <c_g n^2/4+O(1). The discriminant of the fixed field costs
a constant. Then (9) and fixed-degree Vojta contradict unbounded
n outside one fixed proper exceptional set. Include the
effective comparison support in that set.

Project the exceptions to S x P1_X. Components not dominating S
and all birational boundaries give finitely many indices.
Dominating surfaces yield finite normal covers of S, now with
both P_n and X rational over the fixed field. Remove ramified
covers as in Section 3. On each remaining finite étale cover,
split residue classes and pull back to a translate of the
dense cyclic orbit by an isogeny, so X is a fixed rational
function f on the abelian surface. The actual B_anchor is
then the value of the fixed rational function
g-8(f^8+r f^2) on that orbit. If it is constant, exclude the
one value. If nonconstant, it has only finitely many integral
values on the orbit: resolve its pencil, use the reduced polar
fiber and effective canonical discrepancy in Vojta, and bound
the correction over base points by empty-boundary Vojta as
above. The reduced polar support has positive quadratic
height and the truncated count of integral values is O(1).
Proper exceptional images again meet the orbit only finitely.

This leaves finitely many source indices, for which the
values g(P_n) are fixed; positivity bounds B_anchor by their
maximum, regardless of X. Take B_anchor large on the fixed
progression, avoiding the finite constant values. This proves
the lemma. The parameter order is essential: the pairs (g,r),
b0, resolutions, height comparisons, epsilons, exceptional
sets and k are all fixed before T (and hence B_anchor) is
chosen. We have not invoked a Vojta exceptional set depending
on the varying anchor.

## 5. Literal defining polynomial, precision and integer lifts

Equations (4), (6), and (7), the fixed-index argument and the
logarithmic-pencil lemma now cover every contact and source
exception. If X!=0,m, the upper comparison (3) contradicts
H>=log B_anchor for sufficiently large fixed B_anchor, using
m^2=O(H+1). Thus all rational zeros have X in Z. This proof
also excludes nonzero X on degenerate contact value charts:
their simultaneous roots give a finite M value, impossible
for large B_anchor. The X=0 case is an intended input.

For every integer n, use exactly the ordered integer lift in
[square ratio contacts](../square_ratio_contacts_20261209/README.md).
The input and canonical difference [n]R0 fix the positive center
before the eight-prime packet; the x^8 term changes only this
fixed center and is integral at 2. The two quartics are monic
with distinct integer roots; for sufficiently large center
their eight offsets are distinct and the leading coefficient
of A(a-z)-B(a+z) is nonzero. After fixed denominator dilation
the existing arbitrary fixed-list supplier gives eight distinct
primes, all required fixed local preparations and the compatible
formal index refinement. At the selected primes c has valuation
-1 and at all foreign primes c has even valuation. At prepared
places and at real infinity c tends to zero, with the required
dyadic square class. The unchanged detector and projective BB
pole proof therefore fill the remaining witnesses last. The
zero-input chart is the same as the parent with its fixed scaled
trace. The stronger restriction B_anchor=b0+T^k does not affect
any of these arguments; only positivity, fixed sufficiently
large center and B_anchor=1 mod 8 were required.

Count every register:
* original source coordinates 1--39 unchanged (input, all
  reference/pair, detector, reciprocal-gate, and seven projective
  pole coordinates, with c,u);
* six square-ratio contact coordinates 40--45;
* 46=X_4, with X_4=X_2^2, so the existing height row uses X_4^2
  for X^8.

The resulting 36 residuals have degree <=2; their squared sum
has exact degree four and primitive integral content, since the
coefficient of X^4 is one. The polynomial generator is literally
the eighth=True branch of
[the existing authenticated builder](../square_ratio_contacts_20261209/check.py).
No parameter choice is counted as a quantified rational variable.
The earlier 45-coordinate member with X^4 does not follow from
these inequalities. Even the one-third contact ratio and unchanged
p^2 precision require a stronger input-height budget than that
member currently supplies.

## 6. Reproduction, sources and limitations

Run from the root:

    python -B papers/conditional_few_variables/square_ratio_contacts_20261209/check.py
    python -B papers/conditional_few_variables/ramified_contact46_20261209/check.py

The second checker reuses the authenticated source and independently
counts the 46-coordinate squared sum; verifies the rational absorption
margins, the finite cancellation-order relaxation, and the numerical
pole profiles used in the local differential argument. Exact fixtures are not a numerical pole choice,
nor do they verify the geometric conjectures or the inherited suppliers.
The earlier 46 candidate's soundness gap is addressed by the proofs
in Sections 1--5; no smaller unrestricted or 45-coordinate result
is asserted.

The fixed-degree Vojta statement is the one authenticated in the
[primary-statement audit](../../../docs/audits/alpoge_source_recovery_20261209.md),
archive SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796.
The two-blowup fourfold and contact source are inherited from the
linked earlier notes. The ramified-cover theorem is Kawamata,
*Characterization of abelian varieties* (1981), Theorems 4 and 13;
the precise fixed-field Chevalley--Weil and Lang implication is
also stated in Corvaja--Demeio--Javanpeykar--Lombardo--Zannier,
[Compositio Math. 158 (2022), 2109--2155](https://doi.org/10.1112/S0010437X22007746),
Introduction and Theorem 3.8. The new contributions are the
finite-family differential bound, source-contact gcd charge and
two-fiber high-power pencil argument. Credit the preceding project
authors for the point and pole architecture, local comparison,
and all earlier height bounds.

Status at preparation: lead proof checked; independent Carbon
review requested. Local full checkout is unavailable in this
session (GitHub DNS failure). Exact-head CI is tracked separately.
The exceptional data, pole pair, high-power progression and
sufficient numerical anchor are not evaluated. This is a relative
conditional existence result, not a Lean-certified proof.
