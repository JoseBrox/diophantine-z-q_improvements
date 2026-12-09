# Effective moving-contact 46 and the adjustable fourth-power pencil

Status: lead proof, conditional on Alpöge's and the retained arithmetic inputs.
The [46-variable theorem](../ramified_contact46_20261209/README.md) admits a
terminating coefficient-selection algorithm, with exactly its existing 36
quadratic rows. This improves the *specified* quartic count from 47 to 46.
The algorithm is not a numerical evaluation of the coefficients or an
implemented general-purpose algebraic-geometry pipeline.

A second result extends the two-fibre high-power avoidance lemma to every
even exponent at least four, including four, by a computable choice of one
positive integral coefficient. It removes the triple-pole resonance in the
fourth-power approach but does not establish that approach's global radical
margin. No 45-variable or nine-variable defining polynomial is claimed.

The hypotheses include the original arithmetic/prime-pattern/BB inputs,
the supplied explicit fixed-degree Vojta statement, effective plane-curve
Mordell and rational abc, in their previously audited intended mathematical
forms. The supplied archive has SHA-256
8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796;
see the [source recovery audit](../../../docs/audits/alpoge_source_recovery_20261209.md).
We use the pinned audit of the actual explicit statement, not an assertion
that qualitative Vojta or qualitative Mordell--Lang is effective.
The archive was not independently downloaded again for this continuation.

## 1. Effective geometric operations and fixed-field orbit bounds

Use the explicit data construction in the
[effective Vojta audit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/63c6f155e97d17b1ad2fe84d869e5e85eb5079d3/docs/alpoge_effective_vojta_20261208.md),
the [effective exceptional-locus lemma](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/docs/alpoge_effective_exception_loci_20261208.md),
the [effective 47 cover proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a60f52bc535fdd36d774dee66a224648efa12532/docs/exceptional47_effective_covers_20261208.md)
and [lead correction to its ramified part](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/docs/audits/carbon_effective47_20261209.md).
The following specifies why those operations suffice also on the new
threefolds and fourfold. No uniformity over unbounded input-dependent
varieties is used.

For each fixed smooth projective model W over an explicitly presented
number field L, choose an ample embedding divisor A and the specified
reduced SNC divisor D. Divisors, their local equations, the canonical
rational differential, and rational sections witnessing bigness of A
are computable by finite polynomial algebra. Choose a transcendence
basis of cardinality dim W and include its entries, a primitive element
of L, and generators of the affine chart rings in the atlas. Compute
algebraic relations over that basis for all the functions required by
the supplied AlgOfSize condition. A common sufficiently large integer
bounds their degrees and coefficient one-norms and the other finite
size conditions. The earlier atlas/modulus construction works with
dim W independent functions instead of two: take globally generated
bundles expressing each divisor as a difference, express the generating
sections in the local frames, and compute Bezout certificates for their
unit ideals on the charts. These give upper and lower bounds on their
maxima for the local coordinate bounds in HasModulus, uniformly over
extensions of L. Clear coefficients and increase the integral modulus
as in the pinned audit. Projective normalization, resolutions preserving
a specified smooth open, geometric component decomposition, and
projective images can either be computed by characteristic-zero
algorithms or obtained by enumeration of finite algebraic certificates
with the indicated properties. All number field extensions here are
finite and explicitly given.

For any rational 0<epsilon<1 and a fixed relative degree bound r, use
the supplied VojtaExplicitWith fiveExponentials threeFold. In the
notation of the pinned audit its size bounds include

    G = fiveExponentials(g),
    Bv = threeFold(g+r*[L:Q], floor(1/epsilon)),
    e = max(G,Bv).

Construct its full exceptional set from the listed supports and chart
complements and the bounded nonzero integer polynomials in the
transcendence basis (degree <= e, coefficient one-norm <= 2^e in the
pinned audit). These are finite enumerations, not a search for the
unknown exceptional set of VojtaBothDegrees. The transcendence basis
ensures no nonzero polynomial in this list vanishes identically.
The supplied inequality outside this set, after the absolute height
normalization of the pinned audit, has discriminant term log rootDisc(F)
and a computable additive bound from the fixed data, epsilon, degree
bound, and local modulus. Retain all the explicit-statement size and
modulus requirements; the displayed expressions are not a replacement
for those requirements. Add extra proper supports whenever a height
comparison is only valid off them. Properness is preserved by finite
unions on a geometrically integral model.

The needed height comparisons are effective: algebraic linear
equivalences give computable bounded differences; globally generated
sections and their unit-ideal certificates bound height errors.
A positive-degree line bundle on a curve or a big divisor is treated
by finding a positive multiple with the stated effective remainder
using Riemann--Roch or Kodaira's lemma. The search for a nonzero section
of the appropriate bundle terminates by positivity or bigness.
A rational-map height upper bound is obtained from its fixed polynomial
expressions on finitely many domain charts. These operations apply to
fixed projective blowups and to variable points of bounded degree,
including the quadratic contact lifts. None requires finding a
rational point on an arbitrary curve.

On the carrier S, after the fixed conjugate rescaling to E0 x E0,
E0: y^2=x^3-x, the actual sequence P_m=[m]G+T has the retained
independence of the two generators over Z[i], including after extension
of the coefficient field. For every fixed proper closed subset Z of S
one can compute a bound on all indices hitting Z, uniformly over the
finite permitted translations. Indeed, decompose geometrically:
point components have computable coordinate heights; genus >=2 curve
components have effective height bounds by the supplied plane Mordell
statement over their fixed fields of definition and the inverse
normalization chart (the finitely many excluded points are computed
separately); genus-one components are elliptic translates. For the
last case, find a nonzero homomorphism
ell=beta pr1-alpha pr2 constant on the curve by the finite degree
test or by the terminating enumeration of Gaussian integers from
the pinned proof. The canonical height of ell(G) is positive by
independence and has a computable positive lower bound by duplication.
The equation ell([m]G+T)=constant now bounds m, using the canonical
height triangle inequality if T is not torsion. There is no
nonconstant genus-zero curve on an abelian surface. An image or an
exceptional support is always taken after geometric decomposition
over a fixed finite extension. This gives bounds on finite subsets
of the *actual* orbit, not all rational points on the ambient surface.

For any fixed pencil g on S the reduced polar support Q_g has
positive quadratic height coefficient on the dense cyclic sequence
when g is nonconstant. More generally the fixed divisor height
comparison is the effective conjugate CM bidegree formula of the
effective 47 proof. Its constants come from algebraic Picard
relations and duplication-height bounds on the factors; equivalently
one can enumerate rational-function certificates of the relevant
linear equivalences after finite extension. Resolve its finitely
many base points. The resulting base-point correction is bounded
by a fixed multiple of the canonical discrepancy of the point
blowups. Apply explicit Vojta with empty boundary, over a fixed
field, with the ample height upper bound C(1+m^2). The explicit
exceptional image is proper on S and has the index bound just
proved. Thus for every specified eta>0 a correction bound
eta*m^2+C_eta is computable. Points where the inverse blowup
map is not defined are treated as finitely many fixed indices,
not evaluated using an undefined height. In particular every
nonconstant rational function on S takes integral values on
the actual sequence only at effectively bounded indices:
use its resolved reduced polar boundary, with nonzero
quadratic leading height coefficient, and apply explicit Vojta
with empty-boundary correction already bounded and with
truncated polar count O(1) on integral values. Take epsilon
small enough that the quadratic term dominates. The exceptional
image is bounded by the same orbit argument. This is the
effective form of the last step of the old logarithmic pencil proof.

## 2. Selecting the two contact quartics effectively

Use the fixed parameter surface T=E1 x E2 and Kummer surface Y
of Sections 2--2.2 of the 46 proof, with

    E1: v^2=u(u-4)(u-6),   E2: v^2=u(u-4)(u+10),

and the dense cyclic pair generated by ((8,8),(8,24)).
The nonsingular non-2-torsion pole parameters are rational.
Use exactly the universal resolved sum pencil V over a good
parameter open, including its compactification and resolution.
Its reduced polar divisor D is SNC. In that open the identity is
K_V+D=rho^*(D_x+D_y), where the extended class of D_x+D_y on
Y x T is nef and big. Choose a very ample A_V on V and a positive
integer m such that m*rho^*L_total-A_V has an effective
representative, by enumerating sections. Shrink the parameter open
to omit all vertical differences in the divisor identity; include
the effective remainder in the exceptional set. Thus the required
upper bound on h_A in terms of h_L_total holds on every retained
fibre off the enlarged exceptional set. This comparison uses
one fixed big class before any parameter is chosen.

Apply the *explicit* statement from Section 1 to this one
fourfold with absolute degree bound two over Q (or relative
degree bound two over a fixed extension defining the model);
epsilon is chosen to yield loss at most 1/100 times the
contact height. Compute the exceptional set and push it down
to Y x T. It is proper since the resolution is birational.
Enlarge by the omitted parameter boundary and the exceptional
images of the rational chart on the contact open if necessary.
These extra images are fixed and proper.

Here is a terminating parameter search that avoids the need to
compute a stratification of every moving exceptional family.
Enumerate positive multiples of the fixed rational generator
pair. Skip bad pole parameters and fibres where the specialized
proper exceptional set on Y has dimension two. Decompose
each other fibre geometrically. On every curve component
meeting the finite nonbranch contact open, normalize it,
compute the degree e of the sum function, its genus g, and
the number q of geometric points in its reduced polar fibre.
Accept the parameter exactly when every such nonconstant sum
function satisfies

    3(2g-2+q) >= e.

Keep the constant-function components and isolated points
for the finite exceptional value list. This is a finite test
at each parameter: normalization and morphism degree,
ramification and reduced-fibre calculations are effective
over algebraic number fields.

Termination is a separate geometric fact, not inferred from
numerical searches. Sections 2.1--2.2 of the 46 proof work for
ANY fixed proper closed subset in the moving fourfold.
The differential contraction in the two parameter directions,
with the Riemann--Hurwitz calculation for connected ramified
lifts, proves this test holds on a nonempty parameter open.
The dense cyclic pair meets that open. The dimension test and
the curve tests are therefore sufficient certificates without
knowing the open's equations in advance. Use the same common
integer dilation as in that proof to turn both resulting
quartics into monic integer-root quartics. The dilation is
computed from the rational roots and affects only fixed
height constants and bad primes; it preserves the logarithmic
degree ratio. All fixed pole coefficients are now computable.
This is the key new effectivity step: applying a qualitative
theorem separately after guessing each pole pair would not
provide such a terminating selection algorithm.

## 3. Uniform effective height and radical bounds

Use H=h(M), M=B+8(X^8+X^2(t+6)), where B is still variable
positive integral. Retain the reduced trace polar estimate
from [linear trace 41](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/alpoge_linear_trace41_20261208/README.md).
Its constants are computable by explicit Vojta on the
resolved trace pencil and the preceding effective
exceptional-index procedure. The local excess-pole estimate
uses the retained trace double-pole multiplicities, with
the exceptional crossings and cancellations charged by the
fixed blowups. Effective rational abc and the earlier
height comparisons are used as in the pinned carrier proofs.
Choose epsilon=1/10000 in the trace estimate. The rational
cancellation and positivity calculation of Section 1 of
the 46 proof now gives computable additive constants in

    h(X) <= (13/100) H + Cx,
    h(t) <= (51/25) H + Ct,
    m^2 <= Cm (1+H),
    log rad(den(M)) <= (51/100) H + Cd,
    H >= log B.

The normalized discriminant bound for a contact lift is also
effective. After a fixed extension L, the contact field is
F=L(sqrt(A(x)B0(y))) of relative degree <=2; at a good rational
prime, the new discriminant contribution divided by [F:Q] is
at most (log p)/2 if the rational radicand has odd valuation,
and zero otherwise. The finitely many bad primes have an
effective bound, for example by the local discriminant exponent
bound in bounded degree; include 2, the primes ramified in L
and the fixed detector exclusions. Thus

    log rootDisc(F) <= R/2 + Cdisc.

Here R is the log product of consumed good primes in the
square-ratio chart, and B0 denotes the fixed right quartic.
Changing the fixed number field or the finite bad-prime set
increases only a computable constant. At a smooth point of a
projected exceptional curve the lift to its normalization
does not require another extension; omit singular/intersection
points with their computable finite sum values.

Off the ambient contact exceptional set, the explicit Vojta
inequality from Section 2 yields R >= (24/25)H-C.
On any normalized remaining curve C of the computed finite
menu, resolve the gcd ideal on S x C exactly as in Section 3
of the 46 proof. The exceptional divisor E has height equal,
up to a bounded fixed error, to the gcd of the reduced trace
and contact pole heights. The identity
K_V+D'=pr_C^*(K_C+D_C)+E is the same discrepancy calculation.
For all actual points the effective local comparison gives

    N_D'^(1)-h_E <= log rad(den X)+C <= h(X)+C.

At the good places, if M has a pole and X is integral then t
has a pole, so the exceptional divisor charges the truncated
contact count. The comparison at ramified places uses absolute
normalization, not a count of one full log p for each place.
At bad places the spread-out models and the bounded degree
give computable additive allowances.

By the accepted logarithmic degree ratio, the difference
K_C+D_C-(13/40)mu^*infinity has positive degree. A suitable
integral multiple has an effective representative by Riemann--Roch.
The height comparison off its support has a computable
constant; points of that finite support have computable
mu-values. By the carrier estimates above the ample height
of the actual lift to the fixed threefold is bounded by
C_A(H+1), with computed C_A. Invoke explicit Vojta with
relative degree bound two and epsilon <= 1/(200 C_A), using
the actual fixed coefficient field of the models. We obtain

    R/2 >= (8/25)H - h(X) - C

outside an explicitly computable proper exceptional set.
Project this set to S x C0, the normalization of the rational
coordinate image of C. On the chart where (x,y) is finite
and the normalization inverse is defined, that projected
coordinate is rational over the fixed coefficient field.
The finite curve map preserves properness of the exceptional
image (dimension <=2). The omitted chart boundaries with
fixed contact values are handled by bounding B. Non-dominating
components over S, and omitted birational loci with proper
image in S, give computed finite index bounds. At each fixed
remaining index t is fixed and one applies explicit curve
Vojta directly; away from the finite exceptional points it
gives the very same displayed inequality since the truncated
contact pole count is at most h(X)+C_t. Its finite exceptional
points have computable mu-values. This step does not bound X
merely because m is bounded.

## 4. Effective treatment of the projected covers

For each dominating surface component of the preceding
projected exceptional set, normalize S in the function field
of a geometric component over a fixed extension. This gives a
finite normal cover; the birational comparison is used only
over an open whose complement has proper image on S. The
boundary images are computed and receive the effective index
bounds. The actual points on the cover are over a fixed field:
the rational (x,y) projection was essential for this reduction.

The ramified-cover proof and its effective simplification
cited in Section 1 apply without new uniform Lang assumptions.
In more detail, determine whether the geometric finite cover
is etale. In the ramified case the Kawamata structure theorem
used in the 47 proof provides a finite etale cover of it and
a dominant map to a positive-dimensional general-type factor
W. Enumerate fixed finite extensions and equations and
morphisms certifying the finite etale cover, domination and
general type (on a computed smooth model, exhibit an ample
divisor plus effective remainder in a positive canonical
multiple). The structure theorem ensures termination.
Compute a finite set of primes of bad models by spreading
out the etale cover. Proper etale Chevalley--Weil bounds the
relative degrees and the absolute discriminants of all lifts
of the actual fixed-field points. For discriminants use
unramifiedness outside the computed finite set and bounded
local different exponents in bounded degree. Pull back the
computed proper set on W consisting of its explicit Vojta
exceptional set, the chosen effective remainder and birational
boundary, and the finitely many remaining bounded-degree
bounded-height points. Those last points can be enumerated
effectively by Northcott, via the integer coefficient bounds
for their coordinate minimal polynomials. To get the height
bound apply explicit Vojta with D=0 and sufficiently small
epsilon relative to the big canonical divisor comparison.
The resulting proper set on the etale cover has proper
closed image on S by finiteness. Section 1 bounds the indices.
This is the previously checked effective ramified-cover
argument applied to a new finite list. It does not assert
that all bounded-degree points of a ramified abelian cover
are non-dense regardless of discriminant.

For an etale cover, after fixed extension it is an abelian
surface up to translation. Find a splitting after pullback
by [N] by enumerating N and rational-map sections over finite
extensions, checking the identities on function fields and
that the finite pullback is exhausted. An isogeny admits
such a multiplication factorization, so the search terminates.
Split m into finitely many residue classes modulo N and choose
the finitely many preimages of their translations. This gives
the fixed translated dense cyclic sequences P_n of Section 4
of the 46 proof and a finite list of rational functions
(g,r) on S such that g(P_n)=M and r(P_n)=t+6. Their coefficients,
finite domains and omitted boundaries are computed.
The poles of r are only double poles on horizontal and
vertical trace fibres; all multiplicities are unchanged under
the split translated multiplication maps. If g is constant,
the inequality M>=B gives a finite bound. Otherwise apply
the following effective lemma. It also isolates the
fourth-power resonance independently of the global
radical-height argument.

## 5. Adjustable even-power two-fibre avoidance lemma

Fix a finite list of (g,r) as just described, with g nonconstant,
and translated dense cyclic sequences over fixed fields.
Fix an integer l>=2. There is a computable positive integer a,
and a computable b0=1 mod 8, k>=1 and bound J such that no
sequence in this list admits rational X with

    g(P_n) = b0 + T^k + 8(a X^(2l)+r(P_n)X^2),
    T positive integral, 8|T, T>J, r(P_n)>=0.

Here g(P_n),r(P_n) are rational as in the actual chart.
This conclusion is conditional on the explicit Vojta and
effective cover inputs in Sections 1 and 4. For l>=4 we may
take a=1; the extra freedom in a is needed only for l=2,3.

### 5.1 Critical pole resonance

Write F=g-8(a X^(2l)+r X^2) as a rational pencil on S x P1.
In Section 4.1 of the 46 proof the only potential triple
leading cancellation at X=infinity occurs at a generic
trace pole of r. Here is the full calculation in the
adjustable case. For a divisorial valuation above a prime
divisor u=0 of S, put e=v(u)>0 and d=-v(X)>0. If r has a
pole there, v(r)=-2e, and

    F_X=-16 X(l a X^(2l-2)+r).

If the two terms in parentheses have distinct valuation,
v(F_X)<=-(2l-1)d<0. Otherwise e=(l-1)d. At a trace pole
where g has order j, simultaneous leading cancellation
with g requires j(l-1)=2l. This is possible only for
(l,j)=(2,4),(3,3). If g does not balance the X-terms and F
has pole depth smaller than d, cancellation of those terms
requires leading r/X^(2l-2)=-a, not -l a; the derivative
therefore still has negative valuation.

In the triple-balance case a cancellation of the derivative
at leading order would require the leading identities

    r = -l a X^(2l-2),
    g/8 = (1-l) a X^(2l).

Consequently, at that generic trace divisor,

    res(g^(l-1)/r^l)
      = 8^(l-1) (1-l)^(l-1) (-1)^l / (l^l a).       (R)

Both sides are interpreted in the geometric residue field;
the left side, where the triple pole orders match, is a
fixed nonzero rational function on the divisor. If it is
nonconstant (R) is impossible. If constant, (R) excludes
at most one positive rational a. The finite list of
trace divisors therefore excludes only finitely many
positive integers, and their test is effective in the
residue function fields. Choose the first positive integer
avoiding them. For l>=4 no j is possible, so a=1 works.

Choose b0 outside the finitely many critical values of F
on the regular finite-X open and any constant restrictions
of g to generic trace pole divisors where g is regular.
The list is effectively algebraic, and choosing a positive
integer congruent to 1 mod 8 is possible. Resolve F with
the two reduced fibres D over b0 and infinity, preserving
the smooth open away from them. Set

    eta=omega wedge dX/(F-b0)

for the invariant nowhere vanishing two-form omega of S.
Then K_V+D-pi^*Q_g has nonnegative coefficients at every
divisor with image of codimension <=1 in S. For clarity,
the local checks of the eighth-power case are unchanged
at finite X: if a pole of g cancels to a finite F, the
rX^2 term balances it, and
v(F_X)=-2e+v(X)<0 since v(X)<e. If g is regular and r has
a pole, v(X)=e gives the same negative derivative, whereas
v(X)>e specializes F to g and F-b0 is a unit at the
generic trace divisor. If both g,r are regular, use the
smooth b0 fibre and the behaviour at X=infinity on the
regular base. If X has a pole and F has depth at least d,
write dX=-X dZ/Z, Z=1/X; the multiplier X/(F-b0) is
integral. In every remaining infinity case the preceding
calculation gives v(F_X)<0.

These computations imply the coefficient inequality by
using omega/u at a generic pole of g (a logarithmic form),
omega elsewhere, and either the last dZ/Z identity or

    eta=(omega/F_X) wedge dF/(F-b0).

In the latter expression 1/F_X vanishes to positive order
in the cancellation cases; it removes the possible
logarithmic pole over a finite F-value different from b0.
Over b0 or infinity, wedges of the logarithmic forms have
at worst a simple pole, since all d(tau)/tau factors at
a single divisorial valuation are proportional modulo
regular differentials. If X is finite and F has a pole,
dX is regular and the denominator only improves the order.
These checks cover all divisors dominating S or a divisor
of S, including coincident poles of g and r. The possibly
negative terms lie over finitely many base points.
The proof is for the regular differential form and
divisorial orders, not an assertion that F is a smooth
pencil everywhere.

On a common resolution dominate the blowup of the ideal I
of those finitely many points. A computed multiple of the
pulled-back ideal divisor dominates the negative terms.
On the dense actual orbit its height is bounded above
by an arbitrarily small specified quadratic coefficient
plus a computed constant, by Section 1. Thus on the
domain of the lifts, outside a proper effective support,

    h_(K_V+D) >= c n^2 - eta0 n^2 - C(|n|+1),

where c>0 is a computed positive lower bound for the
quadratic coefficient of the reduced polar support of g,
and eta0>0 can be chosen arbitrarily small. The bound
depends on the fixed g,r,a,b0 and not on T or X.

### 5.2 Effective exclusion, including exceptional covers

No special height estimate for X is needed for this lemma.
For a solution with B=b0+T^k>0, positivity gives
B<=g(P_n). In particular log B<=h(g(P_n)).
A nonzero rational X is a root of

    a X^(2l)+r(P_n) X^2 - (g(P_n)-B)/8 = 0.

Clear denominators and use the rational root theorem
(remove an initial power of X if the constant term is
zero). The coefficients have height O(1+n^2), effectively,
because g,r are fixed rational functions along the
sequence. This gives h(X)<=C(1+n^2). The case X=0 has
height zero. Thus the ample height of the lift is also
<=C'(1+n^2) effectively. The finitely many base-index
indeterminacies receive fixed finite g-values wherever
the original chart is defined; the others do not give
tuples on its domain.

At the fixed-field points of the resolved pencil
the truncated count of D is <=log rad(T)+O(1), since
F=b0+T^k is integral and F-b0=T^k.
This inequality follows from pulling back the two
rational boundary values with reduced support and
spreading out the model away from a fixed finite set.
It is <=(h(g(P_n))+O(1))/k. Choose k with C_g/k<c/4
where h(g(P_n))<=C_g(n^2+1). Take eta0<c/8 and choose
explicit Vojta epsilon so its ample-height error has
quadratic coefficient <c/4. The fixed-field discriminant
is a computed constant. The displayed lower bound and
Vojta now give a computed index bound off the explicit
exceptional set and the effective-comparison support.
All these data, including k, are independent of T.

Project the exceptions to S x P1. Use Section 1 for
components with proper image on S and Section 4 for
dominating ramified covers; the actual points are over
the fixed field. On the remaining etale components
the splitting construction gives X=f(P_n) on finitely
many translated sequences, with all maps fixed.
Then B is the value of the fixed function

    g-8(a f^(2l)+r f^2).

If constant, exclude that value by making B larger.
If nonconstant, Section 1 effectively bounds every index
where its value is integral, with no constraint on the
particular positive progression of B. Every bounded index
gives a computable bound on B<=g(P_n).
Take a common bound for the finite list and solve for J
by integer arithmetic. This proves the lemma, including
the effectiveness of the earlier eighth-power case and
the new fourth- and sixth-power cases. In particular no
new free variable T or a is added to the defining
polynomial: all these are coefficient-selection devices.

## 6. Assemble the specified 46 and its coefficient recipe

For the eighth-power system use l=4, a=1 in Section 5.
Every possible projected exceptional branch has a computed
finite B bound or is already controlled by the radical
margin of Section 3. For false inputs X!=0,m the original
projective gate gives

    R <= (5/2)h(X)+(1/2)log(1+|m|).

Off the ambient contact exceptions we have R>=(24/25)H-C;
on the curve branches in Section 3 we have
R/2>=(8/25)H-h(X)-C.
Using h(X)<=(13/100)H+Cx and m^2<=Cm(1+H), both
give, with a computable C>=0,

    (11/200) H <= C+(1/2)log(1+|m|).

The same holds for the finitely many fixed trace indices
after the curve argument. Choose Cm>=1. The elementary
bound 1+|m| <= (1+Cm)(1+H) and log(1+H)<=sqrt(H)
show that H is at most

    H0 = max( (400/11)^2, (400/11)*(C+log(1+Cm)), 1 )

after increasing the constants if necessary. Indeed for
H above these bounds the square-root and constant terms
are each less than (11/400)H; the displayed H0 deliberately
overestimates their required thresholds. Rational upper
bounds for the logarithms can be substituted.

Let L0 be an integer exceeding H0, and let B0_bound
exceed every computed finite excluded contact or cover
value, and every explicit threshold for the ordered
integer lift, including the zero-input centre and the
offset-separation and leading-coefficient conditions.
All these depend only on previously fixed data, not on
B. Choose the first T=8*2^j with j positive,
T>J and B=b0+T^k>B0_bound and log B>L0, using
certified rational log bounds or simply making B>2^(2L0).
This terminates and B=1 mod 8. The height inequalities
exclude every false input with X nonzero. The integer
lifts of the 46 proof apply at this fixed B, because
they require only its positivity, the explicit fixed
lower bound and the stated dyadic congruence, not a
particular set of witnesses or an algorithm for all
arithmetic supplier choices.

Compute the 36 existing quadratic residuals using the
authenticated [square-ratio builder](../square_ratio_contacts_20261209/check.py)
with eighth=True and the two computed lists of integer
roots. Substitute the computed integer B for its anchor
parameter and take the sum of their squares. This specifies
one integer polynomial by a terminating algorithm, with
46 total rational variables including the input and
degree exactly four. The coefficient of X^4 is one,
as in the earlier fixture check; hence it is primitive.
There is no extra variable for any of the enumerations,
fields, models, exponent k or the anchor. No new
arithmetical realization conjecture is used.
The chosen roots, k, B, number of expanded monomials
and maximum coefficient have not been evaluated.

## 7. Exact limitation for the fourth-power transfer

The original 45-coordinate candidate keeps X^4=(X^2)^2
directly in the height residual. The adjustable l=2
lemma gives a way to avoid the triple-pole resonance on
any *fixed* finite projected etale list by changing only
its positive coefficient a, hence without introducing a
register. Integer packet completeness is compatible
with this coefficient change. This is an avoidance lemma
for a previously fixed list, not a proof that a list
obtained with an a-dependent epsilon or ample-height
bound is independent of a. A future complete transfer
must either fix those choices uniformly before selecting
a, or handle the resonance on the resulting list.

More importantly, even if every projected etale branch
is removed, the 46 proof's ordinary exceptional-curve
radical inequality and unit-input detector require

    (16/25)H > (9/2) h(X) + lower-order terms.

For a fourth-power anchor with fixed t, the ratio
h(X)/H tends to 1/4 along rationals of growing height,
by the elementary height formula for a fixed degree-four
rational function followed by addition of a fixed B.
That is already beyond the allowed 32/225. In the
limiting one-third log-degree argument, the corresponding
threshold is 4/27. This proves that the displayed
comparison by itself does not absorb the fourth-power
height. It is not a counterexample to the full 45-row
system or an impossibility theorem about 45 variables.
A stronger contact margin, different consumed-prime
accounting, new detector, or an alternate register
saving is required.

## Verification and scope

Run python -B papers/conditional_few_variables/effective_moving_contacts_20261209/check.py.
This checks exact rational absorption margins, the
coefficient resonance identity and the exponent-order
classification, and the original 46-coordinate fixture
compilation. It does not execute the enormous geometric
searches or verify the conjectural arithmetic suppliers.
The earlier 46 proof was independently re-read for
effectivity; the new proof and generalized lemma await
independent review. Credit the existing effective 47
work, the conjugate CM and trace estimates, and the
moving contact proof. The new steps are the computable
moving-parameter selection, end-to-end fixed-list
effectivity, and the adjustable even-power resonance
calculation. No claim is made to solve the nine-variable
actual-fibre rational-realization problem.
