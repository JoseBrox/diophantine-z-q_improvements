# An independent elliptic anchor for the remaining fourth-power contact families

**Followup:** The [two-anchor completion](../two_elliptic_anchors45_20261209/README.md) removes the degree-one families that remain in this historical partial proof, by an independently selected coefficient of X^2. The single-anchor argument below is retained as a separate intermediate theorem.

**Partial result toward 45, conditional on Alpöge's and retained arithmetic inputs.**
This package changes the *fixed coefficient* B from an integer to a
suitably chosen rational number. No new quantified coordinate is added.
After choosing B, clearing the fixed denominators of the height row
again gives 35 integral quadrics in 45 total variables. The integer
witnesses are unchanged in their order of choice.

The new anchor reduces the dominating exceptional families on each
normalized contact curve to degree-one sections over the anchor line.
All branches of degree at least two are eliminated, including fixed-carrier specializations that still have degree at least two; degree-one specializations are part of the stated remainder. In the remaining
degree-one case, the projected contact normalization must be rational;
the separate [section theorem](degree_one_sections.md) excludes
projected sum degrees two, polynomial degree three, and a wide class
of pole signatures. We also obtain a stronger fourth-power height
bound and remove contact curves with logarithmic ratio >15/16.

The remaining low-log-ratio rational projected curves with high-order,
sparse pole divisors are NOT eliminated in general. This is not a
45-variable definition. The 46-variable existence and specified
records, the 11-variable unrestricted degree ceiling, and the sextic
counts are unchanged. The new anchor choice is qualitative here.

Retain the arithmetic source, exact 45-coordinate ledger and ordered
integer lift in the [square-ratio package](../square_ratio_contacts_20261209/README.md),
the [46 proof](../ramified_contact46_20261209/README.md), and the
[direct log-product](../effective_moving_contacts_20261209/direct_log_product.md)
and [fourth-power surplus](../effective_moving_contacts_20261209/fourth_power_surplus.md)
proofs. All arithmetic uses the same fixed-degree Vojta and retained
carrier/prime-pattern/BB hypotheses, plus classical Mordell--Lang and
the previously used ramified-cover theorem of Kawamata. As before,
the needed fixed-field weak Lang assertion follows from Vojta with
empty boundary on a resolution with big canonical divisor. No new
rational-point existence conjecture is used.

## 1. The anchor orbit and proper-subvariety intersections

Write S for the original source abelian surface, geometrically
isomorphic to a product of the CM elliptic curves with j=1728.
Its actual carrier points P_m=[m]G+T run along finitely many
translated cyclic orbits with dense cyclic subgroup (retain the
conjugate generator independence of the original source).
The trace is t(P_m) and r=t+6>=0 on the actual finite charts.

Take an independent elliptic curve

    E*: v^2=u(u-4)(u-6),   Q0=(8,8),   xi(Q)=u(Q)-8.

Its doubled point is (25/4,-15/8); the integral short-model
Nagell--Lutz test in the [earlier choice theorem](../alpoge_new_routes_20261209/low_degree_sections.md)
shows Q0 is nontorsion. Its j-invariant is 21952/9, not an
algebraic integer, hence it has no CM and is not geometrically
isogenous to the factors of S. xi has one double pole at O,
two simple zeros at +/-Q0, and precisely three finite critical
values -8,-4,-2.

For a positive integer b0=1 mod 8 and an odd prime k to be
chosen later, set

    Q_n=[n]Q0,    B_n=b0+xi(Q_n)^k.

Only one B_n will ultimately be fixed as a coefficient.
At every finite set of preparation and model primes, choose
n in a fixed congruence progression so Q_n is sufficiently
close to Q0. This makes xi integral at those primes and
xi deep at two, so B_n is integral there and is 1 mod 8
at two. At the real place Q0 is in the identity component
and multiples in this progression are dense in that component.
Consequently one can impose xi(Q_n)>0 and arbitrarily large
positive B_n, also avoiding any prescribed finite list of n.

We will use the following elementary consequence of Mordell--Lang
on S x E*. For any fixed proper closed subset Z of this product
over a fixed number field, its intersection with

    {(P_m,Q_n): m,n integers}

is contained in finitely many lines m=m0 or n=n0. Indeed
Mordell--Lang gives finitely many cosets of subgroups of the
finitely generated group (include the translations in the group).
A subgroup having nonzero projections in both index directions
has Zariski closure whose connected part projects surjectively
onto S and E*. This follows from density of every nonzero
multiple of G, and nontorsion of Q0. Since the elliptic factor
E* has no common simple isogeny factor with S, every abelian
subvariety of their product that projects onto both is the
whole product (Poincare reducibility, or the absence of common
isogeny quotients). Thus such a coset cannot be contained
in Z. Every remaining subgroup has one zero index projection,
giving the asserted finite union. The result also holds after
fixed finite extension, finite residue-class splitting, and
translated multiplication pullback on the carrier. We do not
infer a computable line list merely from Mordell--Lang.

## 2. Denominator cancellation is uniformly inexpensive

Set

    s=a X^4+r X^2,   M=B_n+8s,   H=h(M),   U=h(X),

where a is a fixed positive integer (a=1 suffices), X!=0,
and r is the actual rational trace plus six. Let h be
absolute logarithmic Weil height. For sufficiently large
B_n in the chosen real arc, s>0, M>=B_n and H>=log B_n.
We prove the following substitute for the old integer-shift
height comparison. For any prescribed eta>0 and fixed odd k,

    max(h(B_n),h(s)) <= (1+eta)H+eta U+O_eta,k(1).      (A)

All constants are uniform in m,n,X. The coefficient on the
right is independent of k; its additive constant may depend
on the fixed k. Also, writing d_B=log rad(den B_n) and
d_s=log rad(den s),

    d_B <= h(B_n)/k+O(1),   d_M<=d_B+d_s+O(1).          (B)

For the two-fibre pencil F=M-8s=B_n we have

    N_{F=b0 or infinity}^(1) <= 2 h(B_n)/k+O(1).         (C)

Here and below the fixed bad primes are absorbed into constants;
we choose the congruence progression making B_n integral there.

### 2.1 Even-depth charge

At a good rational prime p, if Q_n is formal of positive
integral depth e, xi has pole order 2e, and B_n has denominator
depth 2k e. Otherwise xi and B_n are integral. Apply the
supplied fixed-degree Vojta inequality on E* with reduced
boundary O. The divisor height h_O equals h(xi)/2+O(1);
away from fixed bad places its local contribution is e log p.
Since the canonical divisor is trivial, the inequality gives,
for each arbitrarily small epsilon>0,

    sum_(e>0)(e-1)log p <= epsilon h(xi)+O(1).

The finitely many rational points in its proper exception
are absorbed into the constant. This is an upper bound on
the actual excess denominator height, not a prime-density
assumption. For even positive e, e<=2(e-1). The total
denominator depth of B_n at primes with even e is therefore
<=4k epsilon h(xi)+O(1). Since the degree-k map
xi -> b0+xi^k has h(B_n)=k h(xi)+O(1), the charge is
<=delta h(B_n)+O_delta,k(1) for any specified delta>0.

### 2.2 Only shared trace poles remain

At the other B_n poles the denominator depth b=2k e is
2 modulo 4. At primes outside the fixed coefficient set
the only possible cancellation in B_n+8s is when s has
the same pole depth b; its lost denominator exponent is
at most b. If X is integral, s can have a pole only from
r, whose denominator depth f is then >=b.
If X has pole depth d>0, the two terms in s have pole
depths 4d and 2d+f (or smaller if r is integral).
When f<2d the first is strictly larger, and b=4d is
impossible. When f>=2d, even allowing cancellation in s
itself, b<=2d+f<=2f. Thus every such lost exponent is
bounded by 2 min(b,f).

To bound the resulting common denominator gcd, use the
blowup on S x E* of the ideal of the intersection of the
reduced trace pole support A (the two identity fibres)
with the anchor identity fibre O. Principalize it by
the same two successive smooth codimension-two blowups
as in the [46 gcd proof](../ramified_contact46_20261209/README.md):
locally the ideal is (uv,w). The effective exceptional
divisor has height equal to the sum of local minima of
the two reduced pole heights, up to a fixed bounded
error. The canonical divisor of this smooth blowup is
effective and dominates that exceptional divisor.

At good primes the trace denominator depth is at most
twice the sum of the two source formal depths; cancellation
in the trace can only decrease this upper bound. The
anchor depth is 2k e. Thus
min(denominator depths of B_n and r) is at most 2k times
the corresponding minimum of reduced pole heights.
Use the normalized place counts over a fixed splitting
field, as in the trace-contact gcd argument; at good
rational primes the rational valuations are unchanged
in unramified extensions. Vojta with empty boundary
on this fixed blowup, and the ample height upper bound
O(1+m^2+n^2), show that for every epsilon'>0,

    log gcd(den B_n,den r) <= epsilon'(m^2+n^2)+O(1).

Its proper exceptional image in S x E* meets the index
grid only on finitely many lines by Section 1. On a
fixed m line the gcd is bounded by the fixed trace
denominator, and on a fixed n line by the fixed anchor
denominator. Hence the displayed bound is uniform on
the entire grid. This argument uses a fixed k and
arbitrarily small Vojta epsilon; it does not assert
that the factor 2k disappears geometrically.

Let L be the logarithm of the actual lost denominator
in adding B_n and 8s with their common least denominator.
The preceding two steps give

    L <= delta h(B_n)+2 epsilon'(m^2+n^2)+O(1).

The retained trace-index estimate and the anchor
canonical-height estimate give

    m^2 <= C(1+h(r)),   n^2 <= C'(1+h(B_n)),
    h(r)<=h(s)+4U+O(1).

For the last inequality recover r=s/X^2-aX^2. The
constants in the two quadratic-index height comparisons
can be chosen independently of k>=1, except for
additive errors. For B_n, this follows directly from
h(B_n)=k h(xi)+O_k(1) and the fixed elliptic duplication
height comparison.

Both summands in M are positive. Before cancellation,
their common numerator and denominator dominate those
of either summand. Hence
H>=max(h(B_n),h(s))-L-O(1). Taking delta and epsilon'
sufficiently small in terms of eta, and absorbing the
small coefficient of max(h(B_n),h(s)) to the left,
proves (A), including its uniformity. More explicitly,
one may choose them so that
L<=epsilon'' max(h(B_n),h(s))+epsilon'' U+C with
epsilon''<eta/(2+2eta).
Finally, the pole radical of B_n is supported on that of
xi, and its two-fibre count on the numerator and denominator
support of xi, since B_n-b0=xi^k. This proves (B),(C)
by the degree-k height formula.

## 3. Complete off-contact-curve soundness with the rational anchor

The following numerical choices are for convenience only:
eta=1/1000 in (A), k>=10000, a=1, and all prescribed
Vojta/trace errors sufficiently small as below.

Retain the geometric surplus inequality on the resolved
carrier/input pencil in the [fourth-power proof](../effective_moving_contacts_20261209/fourth_power_surplus.md).
Empty-boundary Vojta there, off a fixed proper source
exception, gives

    h(s)-d_s >= (3/2)U-(h(s)+U)/1000-O(1).

This is applied to the rational function s before the
anchor shift; its exceptional set is independent of k,n.
The ample height upper bound follows from the trace-index
bound and h(r)<=h(s)+4U+O(1). Use (A),(B) to replace h(s)
by H and d_s by d_M in the lower bound. The total additional
loss can be taken below 1/300 times H+U.

Choose the contact pair and its fixed proper contact exception
by the moving-contact proof. Outside that exception the
same inequality holds for any rational M:

    R >= 2(1-1/1000)H-2d_M-O(1),

where R is the log product of all consumed good primes.
Combining with the preceding surplus gives the safe bound

    R >= 3U-(H+U)/100-O(1).                         (D)

Independently, the depth-one denominator count from the
fourth-power proof gives
d_s<=h(s)/2+U/2+h(r)/2000+O(1).
Indeed outside the input denominator a depth-one pole of s
requires odd trace depth. All other depths are at least
two. With (A),(B), this gives

    R >= (99/100)H-(101/100)U-O(1).                 (E)

Nine tenths of (D) plus one tenth of (E) yields
R >= (9/100)H+(259/100)U-O(1).
The retained local gate for false X!=0,m yields

    R <= (5/2)U+(1/2)log(1+|m|).                   (U0)

Consequently (9/100)(H+U) is bounded by a constant plus
(1/2)log(1+|m|). By (A) and the trace-index estimate,
m^2=O(1+H+U), so H+U is uniformly bounded in n.
Large real B_n rules out these tuples.

Dispose of the source exception exactly as in the earlier
fourth-power proof: project to S x P1, use Mordell--Lang
for proper carrier images, Kawamata--Vojta for ramified
finite covers, and split etale covers by translated
multiplication. At a fixed index r is fixed, h(s)=4U+O(1)
and d_s<=U+O(1). Thus (A),(B) give a strict margin against
(U0) using the contact inequality, with all constants
uniform in n and X. On an etale branch X=f(P_m), s=g(P_m)
use its reduced polar bidegrees p,q,d and the proved
2(p-q)-(5/2)d >=(3/10)p, with p>=3d. By (A),(B) the
coefficient of h(s) in the contact lower bound after
substitution is at least

    2((1-1/1000)/(1+1/1000)-1/k) > 199/100;

the additional input-height loss is <1/100 U.
The effective or qualitative canonical polar height formulas
then leave a strictly positive quadratic margin
(3/10-1/100)p-(1/100)d>0 whenever p>0. This bounds the
remaining carrier indices. For the finite indices the
contact inequality again bounds H uniformly; if p=0,
d=0 and g constant, the nonconstant trace forces X=0
or gives a contradiction as in the old proof.
This settles the full branch outside the fixed contact
curves for the new rational anchors.

## 4. The stronger fourth-power contraction and high-ratio curves

There is a second elementary divisor inequality on the
same resolved carrier/input pencil:

    D_s+(4/5)K_V >= (12/5)D_X.                     (S)

Here D_s is the full polar divisor of s, D_X the pulled
back infinity divisor of X, and K_V is the divisor of
the invariant base two-form wedged with dX. Use the
same valuations d=-v(X)>0 and e=max(0,-v(s)) from the
fourth-power surplus proof. For e>=4d, K_V coefficient
is >=-d-1; the left side is >=(16/5)d-4/5>=12d/5.
For 1<=e<4d, K_V coefficient is >=4d-e-1, and the
left side is >=(16/5)d+e/5-4/5>=12d/5.
For e=0 use K_V>=4d-1. At finite X both relevant
coefficients are nonnegative. This proves (S) on all
divisorial valuations and its effective difference
is supported outside the original finite open.

Using empty-boundary Vojta, finite source exceptions,
and the triple-polar estimate on the etale source
branches as above, (S) gives

    h(s) >= (12/5-epsilon)U-O_epsilon(1)

for every fixed epsilon>0, uniformly in the source
and free X. At fixed indices the coefficient four
is immediate. Since eta in (A) can be arbitrarily
small, for the new anchors also

    H >= (12/5-epsilon)U-O_epsilon,k(1).            (T)

Use this result on a normalized contact curve C with
logarithmic degree ratio lambda0=(2g-2+q_M)/deg M
strictly greater than 15/16. The original trace-contact
gcd blowup gives, off a proper exception on S x C,

    R/2 >= (lambda0-epsilon)H-U-d_B-O(1).

At a good prime where X and B_n are integral, a pole
of M requires a trace pole, so the same exceptional
divisor charges the contact pole count; only the
input and anchor denominator radicals are uncharged.
The ample error uses (A) and (T). Choose all small
errors and 1/k sufficiently small using the strict
inequality (12/5)lambda0>9/4. The comparison with
(U0) divided by two has a positive margin in H+U.
Project the remaining proper exception to S x C0,
where C0 is the normalized rational-coordinate image.
Its dominating components give finite normal covers
of S as in the 46 proof. Ramified covers give finitely
many carrier indices. At any fixed index, direct
curve Vojta has truncated pole count <=U+d_B+O(1);
(T) proves the same strict margin, and its finite
exceptional points have fixed M-values.

On an etale projected branch g(P_m)=M is now a fixed
rational function of the carrier. If g is constant,
M>=B_n excludes it for large real B_n. Otherwise the
remaining equation with freely varying X is

    B_n=g(P_m)-8(a X^4+r(P_m)X^2).

As a map of the X-line over the geometric carrier
function field this has degree four. The base-change
ramification and grid argument of Sections 6--7 below
eliminates it. At a fixed m the same map has degree
four, so every remaining specialization over the
anchor elliptic curve is ramified and has genus>=2;
Faltings excludes all but finitely many n. If source
values are undefined, use the finite birational
boundary cases, as in the preceding source proofs.
Thus *all* selected curves of ratio >15/16 can be
handled without the positive-dimensional-family problem.
The finite choice of errors and k can be made before
selecting the final n.

## 5. Direct product inequality on the other contact curves

On every fixed normalized remaining contact curve C,
the selected finite menu has logarithmic ratio >=1/3.
Use the [direct log-product theorem](../effective_moving_contacts_20261209/direct_log_product.md)
on the fixed fourfold S' x C x P1_X, with
F=mu-8(aX^4+rX^2), and its reduced two-fibre boundary
over b0,infinity. The canonical/log divisor lower bound
is h_(K_C+D_mu)+2U-O(1); the canonical divisor of the
resolved carrier is effective. By (A), the trace-index
bound, and positive degree of mu on C, its fixed ample
height is <=C(H+U+1)+O_k(1), where the coefficient C
can be chosen independently of k. Taking the ample
error <=(H+U)/100, and using (C), gives, for example,

    R/2 >= (23/100)H+(198/100)U-O(1)

outside one fixed proper exceptional set. The discriminant
of the quadratic contact lift contributes at most R/2+O(1).
Use a lower log degree coefficient 1/4 (strictly below
1/3), and k>=10000. The numerical inequality follows
from (A),(C) with eta<=1/1000. This contradicts (U0)
for large B_n and false input. Crucially, the exceptional
set can be fixed before k: its geometric model, b0,
coefficient a, and the ample epsilon do not require k,
only the additive constants in the final height estimates
do.

For clarity one can choose b0=1 mod 8 outside the critical
values of all these fixed pencils and their relevant
specializations at ALL finite source indices. The latter
condition needs a justification. At a fixed finite r,
critical values in the finite regular domain of F on
C x P1_X are mu_crit or mu_crit+2r^2/a (from
X=0 or X^2=-r/(2a)). Nonrational mu_crit cannot give
a rational b0, since r is rational. For fixed rational
mu_crit, integrality of mu_crit+2r^2/a forces the
denominator of r to be supported on a fixed finite set
with bounded exponents. On the fixed dense carrier
orbit, the trace has only finitely many such values:
apply Vojta to its resolved reduced polar boundary,
whose height has positive quadratic leading coefficient,
and charge the base-point corrections by empty-boundary
Vojta as in the [previous resolved-pencil proof](../ramified_contact46_20261209/README.md).
The proper exceptional images meet that orbit finitely.
Thus only finitely many integer b0 are excluded by
all these critical values. Choose a positive one
congruent to 1 mod 8, large enough to avoid any
constant finite contact critical values. This choice
precedes the direct-product exceptional sets.

Project each proper exceptional set to S x C0 x P1_X
through the finite contact map C->C0 (use the normalizations
over a fixed field). Actual projected points are over a
fixed field because x,y,X are rational, away from the
finitely many fixed singular or intersection contact values.
The projected proper set has dimension at most three.
On the original finite open F is a rational function
of these coordinates. If a component does not dominate
S, only finitely many m occur. Also the locus of
two-dimensional fibres over S is proper, and meets
the orbit at finitely many m. At those fixed indices
apply the same direct-log theorem on C x P1_X, with
the b0 already chosen, obtaining the same strict margin
outside a finite list of curves. This adds only finitely
many fixed exceptional curves before choosing k.
On all other fibres over S there are finitely many
curves and points of bounded degree, with a bound
independent of m: use the fixed algebraic equations
of the projected exceptional set, projective closure
and the graph of F. In particular every nonconstant
F-map on such a curve has degree bounded by one fixed
integer. The same holds for the finitely many added
fixed-index curves. These bounds are geometric degree
bounds, not effective counts of rational points.

## 6. Prime-degree anchor base change preserves ramification

**Unconditional function-field lemma.** Let K be an
algebraically closed characteristic-zero field, let D be
a smooth projective integral curve, and f:D->P1_B a
finite morphism of degree 2<=d<k. Let E* and xi be as
above (base changed to K), and beta:E*->P1_B be
b0+xi^k, with k an odd prime >3 and k>d.
Then the normalized fibre product is integral and its
map to E* is ramified. Consequently its genus is >=2.

Indeed beta has degree 2k, ramification k above b0
(two simple zeros of xi), 2k above infinity, and at
every other finite value at least one unramified
preimage: its k distinct xi-values cannot all be among
the three finite critical values of xi. There is no
quadratic intermediate subfield of K(E*)/K(B).
Such a subfield would give a double cover of P1 ramified
at an even nonzero number of values. At each of its
branch values every beta ramification index would be
even, but only infinity has that property (at b0 the
index k is odd). Thus there is no such subfield.

Let L be the Galois closure of K(D)/K(B). Its degree
divides d!, so is prime to k. The intersection with
K(E*) has degree dividing both d! and 2k; if nontrivial
it would be quadratic. Hence it is trivial. Since L
is Galois, it is linearly disjoint from K(E*) (equivalently
the restriction of Gal(L K(E*)/K(E*)) to L has fixed
field L intersect K(E*)). This proves integrality of
the normalized fibre product. A nontrivial cover f
cannot be branched only at infinity, by Riemann--Hurwitz:
the total ramification is at least 2d-2, whereas at
one value it is at most d-1. At a finite branch value
different from b0 choose an unramified beta-preimage;
at b0 the index k is prime to every f-ramification
index. In either case the local ramification-index
formula for base change (tame, characteristic zero)
shows a nontrivial ramification index in the normalized
fibre product over E*. Riemann--Hurwitz on that cover
then gives positive canonical degree. This proves the
lemma, for all D including high genus and all finite
branch configurations.

The same lemma applies over an algebraic closure of
a carrier function field. When the original dominant
family is not geometrically integral in its generic
fibre, decompose there first. Each geometric component
of degree at least two gives ramification in the
E* direction after base change. A nontrivial constant
field extension of the carrier is not mistaken for
ramification in the anchor direction.

## 7. Eliminate all higher-degree dominating families

Choose one odd prime k larger than 10000 and every
previously fixed geometric F-degree bound and large
enough for the strict high-ratio margins in Section 4.
For a dominating three-dimensional component of the
projected exception in Section 5, use the map
(P,z,X)->(P,F) into S x P1_B. If its image is proper,
the base change by beta has proper image on S x E*.
If dominant, it is generically finite. In a component
whose geometric generic F-degree is >=2, Section 6
gives a ramified finite normal cover after base change.
Take normalization in each geometric function field
over a fixed coefficient field, and use only the
birational open where the original actual points lift
over that fixed field. All omitted images in S x E*
are proper (use the graph and remove the generically
finite map's nonfinite locus). A ramified finite cover
of an abelian variety has non-dense rational points
under the retained Kawamata--Vojta argument: pass to a
finite etale cover dominating a positive-dimensional
general-type factor, apply proper etale Chevalley--Weil
and Vojta with big canonical divisor and bounded
degree/discriminant, and take its proper image on the
abelian base. This is the same argument as in the
[effective 47 cover proof and its correction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/docs/audits/carbon_effective47_20261209.md),
now in dimension three. It is not a claim that arbitrary
bounded-degree points on ramified covers are non-dense
without a discriminant bound.

By Section 1 the remaining actual index pairs lie on
finitely many m=m0 or n=n0 lines. Choose n outside
the finite n-list. For any of the finitely many fixed
m, the fibre curves of the already fixed exceptional
set have bounded F-degree by Section 5 (or by its
fixed-index replacement when the fibre dimension was
two). Constant F excludes all but finitely many n;
every degree>=2 component gives a genus>=2 curve
over E* by Section 6. Faltings gives finitely many
points over its fixed coefficient field, so exclude
their finitely many n. The degree bound was fixed
before k, avoiding a circular re-selection of k when
new fixed-index lines are encountered.

Exactly the same argument eliminates the degree-four
X-line families left in Section 4. All birational
boundary cases with fixed contact values are excluded
by M>=B_n. The finite preparation, congruence and
real recurrence from Section 1 leave arbitrarily large
B_n after discarding all the finitely many n listed.

What remains are components of geometric F-degree ONE,
possibly after carrier field extension, and their
fixed-index analogues. They have a rational normalization
over the geometric carrier function field with coordinate
F. This does not imply the Kummer contact lift is rational:
the projection from C to C0 can have degree two, and
its pullback along such a section may have positive
genus. The [degree-one theorem](degree_one_sections.md)
excludes all nonconstant projected maps of positive
genus, rational projected degree two, polynomial degree
three, and the pole-count and ramification signatures
there. Curves of log ratio >15/16 have already been
removed. A nonempty remaining class is possible from
the current inequalities: rational C0 with high-order
pole divisors, low logarithmic ratio on the Kummer
lift, and rational functions z(F),X(F) satisfying
mu(z)=F+8(aX^4+rX^2). No actual global section or
counterexample to the full 45-coordinate system has
been constructed for that class. Eliminating it requires
an additional argument, not an invocation of the
ramified-cover theorem for a degree-one map.

## 8. Compiler and completeness

The 45-coordinate ledger is unchanged: original source
1--39, six contact coordinates 40--45, and the fourth-power
height row. After fixing one rational B_n, clear its
fixed denominator in the height residual only. The
input-square row X^2-X_2 is unchanged and no other row
contains X, so the squared sum retains degree exactly
four and its X^4 coefficient one. Every true integer
uses the original canonical difference trace, and
the positive real B_n can be made large enough to
separate all contact offsets and avoid the leading
coefficient zero. The dyadic B_n congruence is retained.
All temporary rational denominators of the centre are
cleared in the same fixed-list prime supplier as before;
no additional integrality of the anchor was needed for
that supplier. The original selected primes, actual
comparison, foreign-prime parity, and final BB
realization are unchanged. This establishes integer
completeness, not global soundness of the incomplete
45-variable construction.

The choices of b0, eta, k, model resolutions, finite
geometric menu and excluded grid lines are fixed before
the final n; no n, k, anchor point or geometric parameter
is a polynomial witness. No numerical sufficient
anchor is evaluated. The qualitative grid and
fixed-index Faltings arguments have not been made
effective in this package. The previously specified
46 remains the best specified construction.

## References and checks

The geometric source is the [46 proof](../ramified_contact46_20261209/README.md)
and the [effective moving-contact package](../effective_moving_contacts_20261209/README.md).
The use of classical Mordell--Lang, Poincare reducibility,
Kawamata, Chevalley--Weil, and Faltings has their stated
fixed-variety and fixed-field hypotheses. No all-degree
uniform Mordell--Lang statement is assumed. The local
ramification calculation is just the characteristic-zero
tame index formula and Riemann--Hurwitz. The new
contributions are the independent anchor grid, the
even-depth cancellation charge, the prime-degree
base-change lemma, and the full-polar contraction (S).
The companion exact checker verifies the numerical
margins and finite divisor-order/profile relaxations.
Finite checks do not certify the conjectures or
the arithmetic suppliers. Independent geometric
review is requested.
