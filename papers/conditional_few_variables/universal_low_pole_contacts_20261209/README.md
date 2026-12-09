# Choosing split quartics with no rational contact curve having at most two poles

**Conditional geometric theorem.** Assume the all-degrees clause of the
supplied `VojtaBothDegrees` statement, with its exceptional set chosen
before the finite set of places and the extension field. There exist two
monic quartics `A,B in Z[T]`, each with four distinct integer roots, with
this property: on the minimal Kummer resolution of

    q^2=A(x)B(y),

every geometrically rational curve meeting `A(x)B(y)!=0`, and on which
`M=(x+y)/2-16` is nonconstant, has at least **three distinct poles of M**
on its normalization.

This concerns reduced pole support, not just the degree of M. It excludes
rational sections and bisections and also rational curves of arbitrarily
large M-degree with only one or two poles. The earlier
[split-quartic choice](../alpoge_new_routes_20261209/low_degree_sections.md)
uses a classical function-field theorem to exclude only sections and
bisections. The stronger conclusion here uses the assumed all-degrees
Vojta statement in dimension four. No numerical quartic pair, smaller
defining polynomial, or complete new prime-packet transfer is asserted.

## 1. A fixed surface and moving pole positions

Use the two geometrically nonisogenous elliptic curves and nontorsion
points already checked in the earlier choice theorem:

    E_1: v^2=u(u-4)(u-6),   P_0=(8,8),
    E_2: v^2=u(u-4)(u+10),  Q_0=(8,24).

Let Y be the fixed minimal Kummer resolution of
`(E_1 x E_2)/{+/-1}`, let `Y_0` be its quotient with sixteen ordinary
double points, and let `T=E_1 x E_2` be a separate parameter surface.
Write `u_1,u_2` for the two quotient functions on Y. A parameter
`t=(P,Q)` with `s=u(P), r=u(Q)` supplies contact functions

    x=1/(u_1-s),       y=1/(u_2-r).

Shrink to an open `T_0` where P and Q are finite and are not two-torsion.
On `Y x T_0` the two pole-incidence divisors

    D_x: u_1=u(P),       D_y: u_2=u(Q)

are smooth over `T_0`. Their transverse intersection consists of the two
sections represented by `(P,Q)` and `(P,-Q)` on the Kummer quotient.
These sections avoid its sixteen singular points.

The line bundle of `D_x+D_y` on `Y x T` is

    N = pr_Y^* L + pr_T^* H_T,

where L is the pullback of `O(1,1)` under `Y -> P^1 x P^1` and
`H_T=u(P)^*O(1)+u(Q)^*O(1)` is ample on T. Thus N is nef and big;
it is the pullback of an ample line bundle on `Y_0 x T`.

## 2. One fixed logarithmic fourfold

Resolve the rational sum map `M=(x+y)/2-16` over `T_0` by two
successive blowups along each of its two base sections. This is the
relative version of the
[two-blowup calculation](../alpoge_new_routes_20261209/contact_followup.md).
Locally, with `a=u_1-s, b=u_2-r`, the pencil is

    [a+b-32ab : 2ab].

After `a=bt` it is `[t+1-32bt : 2bt]`; after `t=-1+bv` it is
`[v+32-32bv : 2(-1+bv)]`. The reduced polar divisor consists of
the strict transforms of `D_x,D_y` and the first exceptional divisors.
If the two exceptional divisors above one base section are written
`E_1,E_2`, with E_1 its strict transform, then

    K_V = E_1+2E_2,
    rho^*(D_x+D_y) = (D_x+D_y)_strict+2E_1+2E_2.

Consequently, over `T_0`,

    K_V+D = rho^*(D_x+D_y),                         (1)

where `D=(M=infinity)_red`. The canonical bundle of `Y x T` is
trivial. The displayed calculation therefore includes the parameter
directions; it is not merely a computation on one specialized surface.

Complete this to a fixed smooth projective model V over Q, resolving
the sum map and its polar divisor while leaving the described open
unchanged. Its reduced polar divisor D can be taken to have simple
normal crossings. All further changes occur above `T\T_0`. Hence
the difference in (1), on this global model, is a divisor supported
over `T\T_0`. It has degree zero on every curve in a good parameter
fiber. Its restriction to such a fixed fiber is trivial, and its
height is bounded there. No uniformity in a varying parameter is used
when this boundedness is invoked below.

Fix an ample divisor A_V on V. Bigness of the pullback of N gives an
integer `m_0>0` and an effective divisor E with

    m_0 rho^*N - A_V ~ E.                            (2)

This use of bigness only requires a nonzero section after taking a
sufficiently large multiple; E need not be exceptional. For every
vertical curve C not contained in E, (1)--(2) imply

    deg((K_V+D)|C)=L.rho_*C,
    A_V.C <= m_0 L.rho_*C.                           (3)

Exclude the inverse images of the sixteen Kummer exceptional curves
and the exceptional locus of `rho` from the contact open. A vertical
curve meeting the remaining contact open has `L.rho_*C>0`.

## 3. One exceptional set contains every rational curve with at most two poles

Apply the **all-degrees** Vojta inequality on this fixed fourfold with
`epsilon=1/(2m_0)` and the fixed divisors `K_V,D,A_V`. The supplied
statement gives one proper closed exceptional set Z, independent of
the number field F and of the finite set of places S. Its error has
the shape

    C_S (log(2[F:Q]))^b (1+Delta_F),

for a fixed b, with the local-height functions fixed. The particular
size of this expression will not matter: on any one curve used below
the field F will be fixed. Enlarge Z by E and the excluded exceptional
loci. This remains a proper closed subset of V.

Let t be any algebraic good parameter. Suppose a geometrically rational
curve C in its contact surface has nonconstant M and at most two
distinct poles on its normalization. Its strict transform in V is
again denoted by C. If it is not contained in Z, choose a fixed number
field F defining t, C, a parametrization of its normalization by P^1,
and its at most two punctures. Enlarge a fixed S so that this map
extends over the corresponding integral models. There are infinitely
many S-integral points of unbounded height on P^1 minus at most two
F-rational points: use an affine-line sequence when there is at most
one puncture, and powers of a non-torsion S-unit when there are two.
Their images have bounded truncated count for D. They avoid Z apart
from finitely many values, because C is not contained in Z.

Put `ell=L.rho_*C>0`, and let h denote the height of the parameter on
this P^1. On these points, (3) and the elementary height formula on
P^1 give

    h_(K_V+D) = ell h+O(1),
    h_(A_V) = (A_V.C)h+O(1) <= m_0 ell h+O(1).

All field-discriminant and field-degree terms are constant along this
sequence. Vojta would imply

    ell h <= (ell/2)h+O(1),

a contradiction. Thus **every** such curve, in **every** algebraic
good fiber, lies in the same fixed Z.

Both quantifier orders are essential. A fixed-degree exceptional set
would not cover rational curves whose fields of definition have
unbounded degree. An exceptional set depending on S would not permit
the common-set conclusion as the integral models vary. The recovered
source's all-degrees clause fixes Z before both choices. The source
and its normalizations were directly checked in the
[primary-statement audit](../../../docs/audits/alpoge_source_recovery_20261209.md).
This argument assumes that clause; it does not deduce it from ordinary
rational abc or from fixed-degree Vojta alone.

## 4. Specialize away from the finite obstruction

Push Z down to `Y x T`. Its image is a fixed proper closed subset.
Shrink T to avoid its vertical components and the loci where a fiber
has dimension two. Every remaining component that could contain a
curve in a fiber has generic relative dimension one.

After a finite base extension splitting generic components, normalize
and resolve these finitely many curve families. On a further open
subset of the parameter surface they have smooth proper geometrically
integral fibers, of constant genus, mapping birationally to their
images in Y. This follows by generic smoothness and the birational
open of the resolution. Thus a component of positive generic genus
cannot contain a rational curve in any fiber of this open subset.
This step does not assert transversality for moving positive-genus
curves, nor does it ignore possible genus drops: the locus of those
drops has been removed from the parameter surface.

A family with rational generic fiber has a **constant** curve image
in the fixed K3 surface Y. Otherwise its positive-dimensional family
of distinct rational curves would sweep Y, making Y uniruled. After
a finite base change the generic genus-zero fiber is parametrizable,
so this is precisely a dominant family of rational curves. A K3
surface in characteristic zero has a nonzero regular two-form and
cannot be uniruled. There are only finitely many families, hence only
finitely many resulting constant rational curves `C_1,...,C_s`.

Discard the curves lying in the branch boundary or among the sixteen
exceptional curves; they do not meet the required contact open. On
each remaining C_i, both quotient maps u_1,u_2 are nonconstant. Their
degrees a_i,b_i are each at least two. Indeed degree one for the
first would make the normalized pullback of C_i to `E_1 x E_2` an
elliptic curve isomorphic to E_1, with a nonconstant map to E_2;
after translation that would be an isogeny. The factors were chosen
geometrically nonisogenous. The second projection is identical.

Choose pole parameters avoiding the following finite closed conditions:
critical values of either quotient map on the normalizations of the
C_i, images of their singular points, and the incidence condition that
a point of C_i have simultaneously `u_1=u(P)` and `u_2=u(Q)`.
Each is a proper condition on T. Then the poles of x and y on every
C_i are simple and disjoint. There is no pole cancellation in their
sum, so

    q_M(C_i)=deg(M|C_i)=a_i+b_i>=4.                  (4)

None can be one of the curves with at most two poles forced into Z
by Section 3. We have therefore obtained a nonempty Zariski open
subset of T on which **no** nonboundary geometrically rational
contact curve has nonconstant M with at most two poles.

The subgroup generated by `(P_0,Q_0)` is Zariski dense in T, as proved
in the earlier choice theorem. Some positive multiple consequently
lies in this open subset. It gives rational pole parameters.

## 5. Integer-root coordinates and exact scope

For `P=(s,t)` on `v^2=u(u-a)(u-b)`, the coordinate conversion is

    x=1/(u-s),   w=v x^2/t,
    w^2=x(1+sx)(1+(s-a)x)(1+(s-b)x)/t^2.

The quartic is monic, because `t^2=s(s-a)(s-b)`, and has four
distinct rational roots. Apply this to both factors. Use **one common
positive integer scaling** of x and y to clear all eight root
denominators; scale each w by the square of that integer. Both
quartics then have distinct integer roots and remain monic.

Using the same scaling on the two contact coordinates is important:
it changes M only by a nonconstant affine transformation, so its
reduced pole support on every curve is unchanged. No assertion that
arbitrary independent rescalings preserve the conclusion is needed.

This proves the stated choice theorem. It supplies no evaluated pair
and makes no new effectivity claim. The earlier Tan-based selection
retains its separate terminating algebraic prescription and weaker
conclusion. A new complete receiver still requires the positive-mass
argument on every remaining exceptional curve, the revised contact
scalar's ordered integer realization, all local preparations, and an
actual low-degree circuit. None follows merely from the present
geometric exclusion.

## 6. A uniform logarithmic ratio on every rational contact curve

The pole choice can satisfy a stronger conclusion. For every nonboundary
geometrically rational contact curve C with nonconstant M, put

    e=deg(M|C),       q=q_M(C),       ell=L.C.

One can choose the same pair of quartics so that

    e>=4,             (q-2)/e>=1/2.                 (5)

Here and in the preceding sections all degrees and pole counts are
taken on the normalization. Repeat Sections 3--4 with
`epsilon=1/(4m_0)` in place of `1/(2m_0)`. This is a new choice of
the single all-degrees exceptional set before choosing the rational
pole parameters; it imposes no extra conjecture.

To see the improvement, let C be any rational curve outside that
exceptional set in any good algebraic parameter fiber. Work over one
fixed number field F that defines a parametrization and all q poles.
Send one pole to infinity on P^1 and write the other poles as
`alpha_1,...,alpha_(q-1)`. Take the parametrization variable to be
positive ordinary integers n tending to infinity, omitting the finitely
many undefined or exceptional values. Enlarge a fixed set S of rational
places to contain the primes below the denominators of these poles and
the bad places of the parametrization and the divisor model.

Outside S the integer n never meets the pole at infinity. At a finite
puncture, truncation removes its intersection multiplicity with D:
even if the pullback of D has multiplicity greater than one there, its
truncated local contribution is at most the valuation of `n-alpha_i`
times the prime norm logarithm. Consequently

    N_D^(1)(n)
       <= log|Norm_(F/Q)(prod_i(n-alpha_i))|/[F:Q]+O(1)
       = (q-1)h(n)+O(1).                            (6)

The product is omitted when q=1. The equality follows because each
conjugate factor is `n+O(1)`; the finite denominators have already been
absorbed into S. This argument uses a fixed field and fixed S on each
curve. The Vojta exceptional set was chosen before both, exactly as
required in Section 3.

The same degree-height identities and (3), now with this smaller
epsilon, give

    ell <= q-1+(A_V.C)/(4m_0) <= q-1+ell/4.

Thus every such curve outside the single exceptional set satisfies

    q-1 >= 3ell/4.                                  (7)

Specialize the parameter as in Section 4. Positive-genus generic
exception families cannot contribute rational curves after shrinking;
the remaining rational families have finitely many constant images.
Choose poles transverse and disjoint on each of them. They satisfy
`q=e=ell>=4`. Every other rational contact curve satisfies (7).
For all contact curves, `q<=e<=ell`, since the poles of a sum form a
subdivisor of the sum of its two polar divisors. For a curve satisfying
(7) this gives

    e>=1+3e/4,      hence e>=4,
    (q-2)/e >= 3ell/(4e)-1/e >= 3/4-1/e >=1/2.

The finitely many constant rational exception families satisfy the
same bound because `(e-2)/e>=1/2`. This proves (5) for every rational
contact curve of the chosen pair. The common integer-root coordinate
scaling of Section 5 preserves both e and q.

In particular the numerical inequality `k(q-2)>e` holds already for
the source exponent `k=4`, with `k(q-2)-e>=e`. This supplies a uniform
positive margin for the rational-curve part of the free-input mass
calculation. It does not quantify the corresponding ratio on moving
positive-genus exceptional curves and does not complete the 45- or
46-coordinate candidate receiver.

## Review and provenance

The fixed Kummer surface, explicit elliptic factors, rational pole
conversion, and two-blowup pencil calculation are inherited from the
linked contact-choice and contact-calculation notes. The new deduction
is the use of one all-degrees, all-place-independent Vojta exceptional
set on the fourfold to control all low-puncture rational curves, followed
by specialization and K3 rigidity. No finite computation substitutes
for this conditional geometric proof. No source coefficients or record
inventories are changed by this package.
