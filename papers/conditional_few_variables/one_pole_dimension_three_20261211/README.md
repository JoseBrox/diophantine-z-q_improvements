# A 44-variable quartic using Vojta only in dimension at most three

**Conditional theorem (conditional on Alpöge's and the retained arithmetic inputs).**
The 43-coordinate odd/even receiver of
[b2fc7bc](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b2fc7bc14ee11b021c730bd59d11a18100664532/papers/conditional_few_variables/odd_even_receiver43_20261211/README.md),
with one added fourth-power register, has an integer coefficient specialization
whose rational input projection is exactly Z. Its sum of 34 quadratic
residuals has exact degree four and 44 total rational variables. Only
fixed-degree, number-field Vojta on smooth proper varieties of dimension
at most three is used. Retain the certified elliptic carrier, finite-list
prime-packet (including the compatibility and approximation conditions),
trace-index, and BB square-denominator rational-realization inputs of
the earlier construction. This is a qualitative coefficient-choice theorem,
not a numerical defining polynomial or an explicit-effectivity claim.

The new hypothesis regime is weaker than the dimension-five construction,
not a smaller count than its 43 variables. Three ingredients replace the
old four-dimensional contact selection and remove the earlier need for a
two-moving-coefficient argument at this eighth-power anchor:
* a one-moving-pole Kummer threefold, with a different boundary chosen
  before the centre direction;
* a higher-order toroidal gcd blowup paying for the discriminant at every
  lost odd contact prime over a pole of the centre;
* a denominator-prime discard specific to the eighth-power anchor.

We use absolute logarithmic heights, the normalized truncated prime-ideal
count and absolute degree-normalized logarithmic discriminant as in the
[44 direct-product parent](../ramified_counting44_20261210/README.md).
The Vojta assumptions are not proved here.

## 1. The source and a cheaper upper bound for false comparisons

Use the genuine point chart, receiver, norm, projective pole and five
contact coordinates of the 43-coordinate parent. Write the physical
contact polynomials as A(x), B_c(y), monic split quartics with distinct
integer roots. They will be chosen below. Write u=A(x)B_c(y), c=1/u,
and M=(x+y)/2-16. For X nonzero the point chart is genuine, and the
fixed prime 3 guard in Section 2 of the 43 proof ensures u nonzero.
Let t be the rational trace of the abscissa of the difference carrier
point U-V, with integral free label m. The existing scaled trace
register is the quadratic expression X^2 t. Use the height row
\[
  M=B+8s,\qquad s=X^8+(t+6)X^2,\qquad
  B\in\mathbb Z_{>0},\quad B\equiv1\bmod8.
\]
Here B denotes the anchor, not the second contact polynomial.
Put H=h(M), U_X=h(X), and d_M=log rad(den M).
The height argument in Section 1 of the
[46 eighth-power proof](../ramified_contact46_20261209/README.md)
uses only the source and integer anchor, not the contact scalar.
It gives, with fixed epsilon=1/10000 in the reduced trace polar estimate,
\[
 U_X\le 13H/100+O(1),\quad d_M\le51H/100+O(1),\quad
 h(t)\le(51/25)H+O(1),\quad m^2=O(H+1).
\tag{1}
\]
All additive constants are uniform in the positive integer B. In
particular H>=log B for X nonzero, by real t+6>=0. We retain the
same proof of the reduced trace estimate (Vojta on the resolved
abelian surface with its reduced polar boundary); in particular
if f_p=v_p(den t), then
\[
 \sum_{f_p\ge3}(f_p-2)\log p\le3\epsilon h(t)+O(1).
\tag{2}
\]
All fields in this source application are fixed, and the proper
exception meets the dense cyclic carrier orbit finitely by Mordell--Lang.

Outside a fixed finite set of primes define R_0 to be the logarithmic
radical of the primes with v_p(M)>=0 and v_p(u)>0 odd. If M is integral
at a good odd prime, either x,y are both integral, or both have the
same negative valuation (since their sum is integral). In the second
case monicity and degree four give even valuation of their product.
Thus every odd valuation of u at a prime with integral M is positive.
All other odd valuations, of either sign, occur over poles of M.

The 43 receiver forces X-m in p^2 Z_p at every good prime of R_0
where X is a unit. At denominator primes of X counted in R_0 there
is a stronger bound than the old h(X) charge. Indeed write
d=-v_p(X)>0. Since B and M are integral and p is odd, s is integral,
so the two pole depths 8d and f_p+2d must agree; necessarily f_p=6d.
The fixed shift 6 does not affect a negative valuation of t.
Thus by (2) the radical of these discarded denominator primes is at most
\[
 (3\epsilon/4)h(t)+O(1)<H/1000+O(1).
\tag{3}
\]
Numerator primes of X cost at most U_X. At the remaining primes,
the squares divide the nonzero numerator of X-m if X!=m. Consequently
every false nonzero input satisfies
\[
 R_0/2 \le (3/4)U_X+H/2000+(1/4)\log(1+|m|)+O(1).
\tag{4}
\]
This bound holds when R_0 is empty; it does not presume existence
of a consumed prime. The fixed excluded-prime mass is absorbed by
the uniform constants. No condition on the receiver at nonunit X
is asserted.

## 2. Selecting one moving pole and the centre direction

Take the fixed geometrically nonisogenous split elliptic curves and
their Kummer resolution Y from the
[contact-choice theorem](../universal_low_pole_contacts_20261209/README.md).
Use only the explicit curves, rational nontorsion points, and the
Kummer geometry of that note, NOT its all-degrees Vojta application.
Write a_1,a_2 for the two quotient functions on Y. Choose a fixed
nonbranch pole position sigma=a_1(P) from a rational point P on the
first elliptic curve. The following finite preselection is unconditional.

There are only finitely many geometrically rational image curves on Y
meeting the finite nonbranch open and with a+b<=5, where a,b are the
degrees of the two quotient maps on their normalizations. To see this,
push to the singular Kummer quotient Y_0, finite over P^1 x P^1.
A sufficiently large fixed power of the pullback of O(1,1) is very
ample on Y_0. The normalized rational parametrizations then have
bounded projective degree. Morphisms from P^1 to that projective
embedding of bounded degree form a finite-type scheme (homogeneous
polynomials of bounded degree with no common zero, satisfying the
equations of the image). If any irreducible family has varying image
curves it sweeps the surface, contradicting non-uniruledness of its
K3 resolution in characteristic zero. The exceptional curves of the
resolution do not meet the stated open. Thus the relevant images are
a finite list. Choose P so that sigma is not a critical value of the
first quotient map on any of those curves with nonconstant first
projection. The forbidden set is finite; the rational nontorsion
orbit provides infinitely many distinct nonbranch choices.

Now let T be the second elliptic curve alone. Over its good open
take rho_0=a_2(Q), and x_0=1/(a_1-sigma), y_0=1/(a_2-rho_0).
In Y x T the two pole divisors D_x,D_y are smooth over this open
and meet transversely along two disjoint sections, because the two
chosen pole positions are not branch values. Blow up these sections
**once**. Denote the blowup by pi and the sum of its exceptional
divisors by E. Use as boundary D only the two strict transforms of
D_x,D_y; do not include E. They are disjoint over the good open.
Complete to a fixed smooth proper threefold V with an SNC extension
of this boundary, preserving the good open. Additional modifications
over the excluded parameter fibers affect only a fixed vertical
divisor, harmless after choosing a fixed good parameter.

Over the good parameter open the canonical and boundary identity is
\[
 K_V+D=\pi^*(D_x+D_y)-E
\tag{5}
\]
in divisor class (the canonical classes of Y and T are trivial).
On each fixed good fiber the right side is the pullback of
O(1) via the resolved map [1:x_0:y_0]. In local coordinates a=1/x_0,
b=1/y_0 the three sections are [ab:b:a], with simple common base
ideal (a,b), resolved by this single blowup. In particular its
height is h([1:x_0:y_0])+O_Q(1).

There is a uniform leading constant C for the chosen ample height
on V, on the finite nonbranch contact open:
\[
 h_{\rm ample}\le C\bigl(h([1:x_0:y_0])+h_T(Q)+1\bigr).
\tag{6}
\]
For completeness, the two original quotient coordinates are sigma+1/x_0
and rho_0+1/y_0; their heights are bounded by h(x_0), h(y_0) and a
fixed multiple of h_T(Q) plus constants. The square-root coordinate
of the fixed double cover has height bounded by half the height of
its fixed defining product. The quotient surface is finite over
P^1 x P^1, and its resolution and the blowup have fixed rational
inverse maps on the indicated nonbranch open. Applying the usual
fixed-degree polynomial height upper bounds on a finite cover of
these opens gives (6) (equivalently use a projective embedding and
homogeneous rational formulas of bounded degree). The constant
does not depend on the eventual choice of Q or the centre direction.
No assertion of bigness of the right side of (5) on the total
threefold is needed; the divisor in Vojta's ample error is ample.

Apply fixed-degree Vojta on this threefold, with degree bound two,
using epsilon so small that epsilon C<=1/1000. This gives one
proper closed exceptional set before fixing Q or the centre direction.
Push it to Y x T and remove the finitely many parameter points
where a component fills an entire fiber. Normalize the finitely
many generic curve families after finite base extension as in
Section 2.1 of the 46 proof. Shrink the parameter open to retain
their smooth normalizations, fixed projection degrees, pole
multiplicities and incidence data. A finite bad locus upstairs
has finite image on T. Components not meeting the finite nonbranch
open can be discarded. The exceptional set at the eventual
parameter consists of finitely many curves and isolated points.

We need the following ratio on all nonconstant exceptional curves:
\[
 \frac{2g(C)-2+q_M(C)}{\deg(M|_C)}\ge\frac14 .
\tag{7}
\]
The centre direction will be chosen only after the finite curve
menu is fixed. Here and below a,b mean the respective projection
degrees on the normalization C, and q_x,q_y are the numbers of
distinct poles of the two functions.

### 2.1. The one-direction contraction and the complementary degree bound

On each generic normalized curve family with both maps nonconstant,
contract the regular K3 two-form with a lift of the derivation of
rho_0 on the finite extension of the parameter function field.
This is a global regular one-form alpha on C: different lifts
differ by a vertical tangent vector, whose pairing with another
vertical vector vanishes. Since sigma is fixed, at a pole of
x_0 of order j the expression a_1-sigma is z^j times a unit,
after splitting its section. Both the vertical differentiation and
horizontal differentiation fixing sigma vanish to order at least j-1.
The fiber a_1=sigma is smooth; in local coordinates the K3 two-form
is a unit times da_1 wedge another coordinate differential.
Consequently if alpha is nonzero,
\[
 a-q_x\le k_C,\qquad k_C=2g(C)-2.
\tag{8}
\]
If alpha vanishes, the curve image is constant in Y. For the precise
descent argument, on the finite-etale quotient open normalize one
coefficient of its irreducible projected equation G(a_1,a_2)=0 to 1.
Tangency of the derivative to the image implies its coefficientwise
derivative is a multiple of G; the normalized coefficient forces zero.
The constants in the finite function-field extension under the
nonzero parameter derivation are algebraic over the constant field.
Thus over algebraically closed constants the projected curve and its
lift are constant. The same conclusion holds for rational curve
families since their regular differentials vanish. On these finitely
many constant images the moving y-poles are simple and disjoint
from the fixed x-poles, after another finite parameter exclusion.

Independently of (8), pull C back to the abelian product and
normalize. The connected double cover is ramified only above the
sixteen simultaneous two-torsion points, so its branch count is
at most 4 min(a,b). On the lift the map to the second elliptic
factor has degree b. At the poles of y_0 the pullback is unramified
(the second pole position is nonbranch) and the ramification
surplus for this elliptic map is exactly 2(b-q_y). Riemann--Hurwitz
on the double cover and on the elliptic map therefore gives
\[
 b-q_y\le k_C+2a.
\tag{9}
\]
Interchanging factors gives a-q_x<=k_C+2b. If the abelian lift is
disconnected, either component is isomorphic to C and its two
projection degrees to the elliptic factors are a/2,b/2. The total
ramification at the poles is then bounded by k_C itself, so the
same inequalities hold. All claims concern the smooth normalization,
not the singular curve in the quotient.

### 2.2. The fixed rational parameter and noncancelling direction

Choose Q in the rational nontorsion orbit of T outside all the finitely
many excluded parameter values. On this fixed finite menu, choose a
positive rational coefficient lambda so that x_0+lambda*y_0 has no
leading pole cancellation at simultaneous poles of equal order.
There are only finitely many forbidden values (minus the ratio of
the leading Laurent coefficients at each such point on each
normalization). This choice is **after** the exceptional set and
does not change D or the application of Vojta.

If the specialized curve has both maps nonconstant and alpha was
nonzero, put e=deg(x_0+lambda*y_0), q=number of its distinct poles.
The poles are the union, with maximum local pole order; in particular
q>=q_x and
\[
 e-q\le(a-q_x)+(b-q_y),\quad
 a\le q+k_C,\quad
 e\le q+2k_C+2a\le3q+4k_C\le4(q+k_C).
\]
Here k_C>=0 because alpha is nonzero. This is (7).

For the constant-image case, q=q_x+b, e=a+b. If k_C>=0, the
symmetric form of (9) gives
e<=q+k_C+2b<=3q+k_C<=3(q+k_C).
If C is rational, then both a,b>=2: a degree-one map to the first
quotient line would make the normalized abelian lift an elliptic
curve isomorphic to the first factor, mapping nonconstantly to
the second, which would give an isogeny; the disconnected case
would also force a even. The other projection is analogous.
Now e<=q_x+3b-2 and q-2=q_x+b-2. The inequality e<=4(q-2)
holds as soon as 3q_x+b>=6. The only possible failing profile is
q_x=1,b=2; then a<=3 by (9), so a+b<=5. That profile was
excluded by the initial finite preselection of sigma (all its
x-poles are simple). Thus (7) holds also for the rational curves.
If one projection is constant on a nonboundary curve, it is the
genus-one fiber over a nonbranch value of that projection; the
other projection has degree two and both poles simple. Such a
curve has ratio one. These cases exhaust the finite exceptional
menu. Constant-centre curves and isolated points, if any, have
a finite list of fixed M-values.

Finally rescale y_0 by lambda and both coordinates by one common
positive rational integer dilation to make the two split root lists
integral, using the pole conversion in the 46 parent. The two
quartics are monic, with four distinct integral roots each, and
the centre M=(x+y)/2-16 is an affine rescaling of the chosen sum.
These operations preserve (7), affect heights by fixed O(1), and
do not change the quadratic field of the Kummer point (the
rescaling of each quartic value is by a rational fourth power).
No fixed exceptional family is reselected after this rescaling.

### 2.3. Height and normalized counting off the exceptional curves

At good primes the point of the once-blown-up contact surface can
meet the strict pole boundary only if one coordinate has strictly
larger pole depth than the other (including the case that the other
is integral). If both depths are equal, its reduction is on the
exceptional divisor away from those strict transforms: the ratio
of the two local parameters is a unit. Hence meeting D requires
a pole of M, regardless of the choice of direction lambda, which
is a unit outside fixed coefficient primes. This is the reason
for using the once-blown-up strict-transform boundary rather than
the twice-blown-up polar fiber of a preselected sum.

The basic contact lift is over Q(sqrt(u)), and on a fixed good model
the normalized discriminant and truncated count at an odd good
prime are as follows. If v_p(u) is odd, the quadratic extension is
tamely ramified, so the discriminant contribution is (log p)/2
and the entire truncated count is at most (log p)/2. At even
valuation there is no new discriminant contribution and the
truncated count is at most log p. This calculation is unchanged
after adjoining any fixed coefficient field, outside its fixed
ramified primes. At a pole of M the combined count and lost
discriminant therefore cost at most log p. At integral M the
only odd valuation of u can be positive, and costs (log p)/2
in discriminant and zero in boundary count. Thus
\[
 \Delta_F+N_D^{(1)}\le d_M+R_0/2+O(1).
\tag{10}
\]
Here Delta_F=log|Disc(F)|/[F:Q]; the fixed bad primes have bounded
discriminant contribution in bounded degree, and only bounded
truncated contribution. This is a joint estimate, not the false
assertion that Delta_F<=R_0/2+O(1).

By (5),(6), after fixing Q and the direction, the logarithmic
canonical height is h([1:x:y])+O(1)>=H-O(1), with the chosen
ample error at most h([1:x:y])/1000+O(1). Vojta and (10) imply
\[
 R_0/2\ge(999/1000)H-d_M-O(1)\ge(489/1000)H-O(1)
\tag{11}
\]
off the fixed exceptional curves. This contradicts (4) and (1)
for all sufficiently large B and false nonzero inputs.

## 3. Higher-order gcd charge: both discriminant and truncated count

This is the second new geometric lemma. Let S be the abelian carrier
surface. Work over a fixed field L splitting its trace pole support
A=A_1+A_2 and defining one fixed normalized contact curve C from
Section 2, its projected normalization C_0 and all its maps. Write
mu=M:C->P^1 and D_C=(mu=infinity)_red. Let D_0 be the pullback of
D_C to S x C. Its pole support is a finite collection of disjoint
smooth horizontal surfaces. Take an integer N>=max of the pole orders
of mu on C. Consider the monomial ideal
\[
 {\cal I}=I_A+I_{D_0}^{\,N}.
\]
Take a toroidal log resolution pi:V_C->S x C of this ideal, with
I O_(V_C)=O(-E_N), and D'=(pi^*D_0)_red. The resolution
preserves the finite open away from A intersect D_0. Locally,
in parameters a,b for the trace fibers which are present and w for
a contact pole, the ideal is (ab,w^N), omitting an absent factor.

There is an effective divisor supported on the boundary giving
\[
 K_{V_C}+D'\ \ge\
 \pi^*\operatorname{pr}_C^*(K_C+D_C)+E_N
\tag{12}
\]
as a divisor-class comparison. Indeed the invariant two-form on
the abelian surface is regular and nowhere vanishing. In toroidal
coordinates, the relative coefficient at a toric exceptional
divisor of orders alpha,beta,omega (nonnegative integers) is
alpha+beta for the log pair with only w in the boundary.
This follows directly by writing the log top form as
ab dlog(a) wedge dlog(b) wedge dlog(w) (and using regular
parameters in any remaining directions). Its order at that
divisor is alpha+beta-1 when omega>0, and D' adds one.
The coefficient of E_N is min(alpha+beta,N*omega), no larger
than alpha+beta. All nontrivial modifications can be supported
over the common pole locus, so the relevant exceptional divisors
have omega>0; components with omega=0 have zero ideal order and
ordinary nonnegative discrepancy. This argument also covers
one trace fiber by omitting b. Principalization and smooth
refinement of a monomial ideal by subdivision of its fan are
standard toroidal resolution, in dimension three here.
It follows that (12) holds on the global resolution; no unbounded
negative base-point correction is hidden in it.

At a good rational prime where M has a pole and X is integral,
the integer-anchor relation forces a pole of t. At every place of
F=L(sqrt(u)) over p, normalized with v(p)=1, the reduced trace
pole height is at least log p, because the source is defined
over the fixed unramified coefficient field and at least one of
its abscissae has a pole. The contact point reduces to some pole
of mu of order e_i<=N. Thus the normalized local height of
N D_0 is at least
N*(-v_p(M))/e_i * log p >= log p. It follows that E_N, whose
local height is the minimum of these two local heights, pays
a full log p after summing normalized weights over the places
above p. In the case of ramification of F over L this is *not*
merely the half-log charge of the simple gcd blowup. The higher
power in the ideal accounts for the possibly fractional valuation
of a local parameter of C.

This pays for **both** the truncated count and any lost
discriminant at every such pole of M by the joint estimate (10).
At the remaining poles, X has a denominator; charge the full
log p to d_X=log rad(den X)<=U_X. At integral M there is no
boundary count and the odd discriminant primes are exactly R_0.
The effective ideal-height contribution at all other good primes
is nonnegative; all fixed bad places contribute at worst O(1).
Thus on this fixed threefold
\[
 \Delta_F+N_{D'}^{(1)}-h_{E_N}
       \le R_0/2+d_X+O(1).
\tag{13}
\]
This is the stronger replacement of the earlier simple gcd
count. In particular it works for arbitrary pole multiplicities
and for connected ramified contact normalizations. No condition
that all lost odd primes have odd M-depth is required.

Away from finitely many fixed singular image values, the actual
contact lift to C is defined over F as before: its image in the
Kummer surface is the point specified by x,y,sqrt(u), and the
normalization inverse is defined on a fixed smooth open.
The lift to V_C is unique off the boundary. All ample heights
on V_C are O(H+1): for C use the positive degree of mu and
height comparison on the fixed curve, for the carrier use
m^2=O(H+1), and for the fixed inverse use the height inequality.
The additive constant and the leading coefficient are independent
of B. By (7), choose the strict curve height comparison
h_(K_C+D_C)>=(49/200)H-O(1).
Apply fixed-degree Vojta with ample error <=H/200+O(1).
Combining (12) and (13) gives
\[
 R_0/2\ge(6/25)H-U_X-O(1)
\tag{14}
\]
outside one fixed proper exceptional set for each curve.
By (1),(4) the strict margin is
\[
 6/25-(7/4)(13/100)-1/2000=3/250>0.
\tag{15}
\]
Since m^2=O(H+1), the logarithmic label term is O(log(H+1)).
For sufficiently large integer B this excludes every false tuple
off these new exceptions. No larger point or comparison precision
register is needed.

## 4. Remove the projected exceptional sets, without raising dimension

Use the finite-normal-cover and étale pencil removal in Sections 3--4
of the 46 eighth-power proof, with (14) in place of its (6).
Here are the changes and the dependency order to ensure that the
transfer is not circular.

* Project each fixed proper threefold exception to S x C_0,
  where C_0 is the normalized rational-coordinate image. The
  projection of the variable-field Kummer point is a fixed-field
  point on the birational open. Any omitted singular values have
  fixed M, and any omitted base subsets give finitely many m by
  Mordell--Lang on the dense cyclic orbit. Components with
  nondominating image on S give finitely many m as well.
* At every such fixed m, t is fixed. Outside a further fixed
  prime set a pole of M now forces a denominator prime of X.
  Curve Vojta with (10), for the reduced polar boundary on C
  itself, gives (14) off a finite list of curve points, with the
  same strict margin. Those points have fixed M. This handles
  freely varying inputs at all finite carrier exceptions. The
  new use of R_0 rather than R causes no loss: the entire lost
  discriminant and count at those poles are charged together.
* Each dominating component gives a fixed finite normal cover of S.
  Over its birational open the actual projected points are over
  the fixed field, not arbitrary fields of unbounded discriminant.
  The ramified-cover theorem of Kawamata, proper etale Chevalley--Weil
  and fixed-degree Vojta on a general-type factor exclude all but
  finitely many carrier indices for the ramified covers, exactly
  as in the parent. The factor has dimension at most two.
  Treat those indices by the preceding fixed-index argument.
* On the remaining finitely many etale covers, the parent's
  residue-class/isogeny pullback yields fixed functions g,r on a
  translated dense abelian-surface orbit. We have g=M and r=t+6;
  the trace's poles are double poles along fixed horizontal and
  vertical fibers. All constant g-values are excluded by large B.
  The nonconstant pairs satisfy
  F(P,X)=g(P)-8(X^8+r(P)X^2)=B and h(X)=O(h(g(P))+1).
  These are literally the hypotheses of Section 4 of the 46 proof,
  with the **same eighth exponent**, whose proof uses only the
  resolved pencil S x P^1_X (dimension three), its fixed-field
  projected covers, and resolved abelian-surface polar pencils.
  It is independent of the contact polynomial and detector scalar.
  It gives a common integer b0=1 mod 8 and high integer exponent k
  such that all sufficiently large B=b0+T^k with 8|T avoid those
  branches. All the preceding proper exceptions, curves, functions,
  height coefficients and error choices are fixed before the
  choice of B; in the parent's pencil lemma the resolutions and
  boundary b0 are likewise fixed before T.
  The final finite m list has fixed g-values, excluded by real
  positivity M>=B. No new higher-dimensional Vojta application
  occurs in this last step.

This proves soundness for every nonzero rational input, including
all exceptional sets. Zero is itself integral.

## 5. Integer witnesses and actual polynomial degree

For each integer X=n use the ordered canonical point family of the
43 receiver, with difference [n]R0 before selecting the eight contact
primes, or its explicit X=0 chart. The scaled trace and X^8 fix the
centre before prime selection. The two monic split quartics have
fixed integer roots; positive large B separates all eight offsets.
The direct-product prime-packet construction works for any such
two quartics (it is the arbitrary fixed finite list of linear
forms in the numerator and squared denominator, with common
denominator dilation). In particular at the selected primes u
has positive valuation one and every other good prime has even
valuation. The real asymptotic c~z^-8 and the deep fixed-place
preparation are unchanged after the new root selection; exclude
3 and the finitely many point/centre-specific bad primes.
The passing slot has both errors of depth at least three, and
the reciprocal products depth at least four. The proof of
Sections 3--5 of the 43 receiver gives the actual prepared BB
scalar and the rational projective pole witnesses after all
previous choices. This is the original two-free-parameter BB
converse on the actual scalar, not a local-global assertion for
a specialized curve. The extra fourth-power register is
uniquely X_4=X_2^2, so no additional realization assumption
occurs. All coefficient choices precede the input.

The 44-coordinate row table is the exact 43 table with
one new coordinate X_4 (index 44), its quadratic row X_4-X_2^2=0,
and the height row
\[
 x+y-32=2B+16\bigl(X_4^2+6X_2+2\operatorname{Re}(h(h+s+t_{\rm pair}))\bigr).
\]
Here t_pair is the stored scaled slope, NOT the unscaled trace t
above. The other point-scale row still uses X_2^2; it is not
altered. Thus the total is **44 variables and 34 quadratic
residuals**. Only the original input-square residual contains
literal X. The coefficient of X^4 in the squared sum is one;
all coefficients are integral after clearing fixed coefficient
denominators, and degree four is exact.

Reproduce the exact compiler with check.mjs in this package.
The numerical root/anchor fixtures are illustrative, not asserted
defining coefficients. The new proof does not provide effective
bounds for the finite curve menu, coefficient choices or threshold,
even though some individual input estimates can be made effective
under the explicit conjectures.

## 6. Dimension, degree and hypothesis ledger

The Vojta applications are:
* dimension two: the fixed carrier surface (resolved trace pencil,
  base-point corrections, integral values), and general-type
  factors of ramified finite covers;
* dimension three: the one-moving-pole contact family, the
  higher-order gcd resolution of S x C, and the final resolved
  source/input pencil S x P^1;
* dimension one: fixed-carrier contact slices.

The basic contact application has absolute point degree at most two.
After adjoining a fixed field L for finitely many curves and maps,
the contact lifts have degree at most two over L. The ramified-cover
steps use fixed-field projected points and proper etale lifts of
bounded degree and discriminant as in the parent. These bounded
point degrees are not the conjectural variety dimensions.
All models and the bounds on their point degree are fixed before
their respective applications.

This establishes 44 variables under the weaker dimension-three
Vojta regime, retaining all other named arithmetic assumptions.
It does not give 38 variables, a 36-variable dimension-four
quartic, fewer than eleven unrestricted variables, or any
new one-parameter pole realization. The one-moving-pole and
higher-order gcd lemmas are independent of the particular
quadratic compiler and may be reused in a smaller core.
