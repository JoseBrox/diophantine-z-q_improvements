# Direct two-fibre logarithmic inequality on the full product

**Partial result toward 45, conditional on Alpöge's.**
This is a new way to obtain an arbitrarily strong input-height margin
on the complement of an explicitly controlled proper exceptional set
for the fourth-power candidate. It does not settle the points in
that exceptional set and is not a smaller defining-polynomial record.
The new geometric comparison itself is unconditional in characteristic
zero. Unlike the preceding fixed-list avoidance lemma, it permits the
contact point to vary independently of the carrier point.

## 1. Geometric comparison

Let A and C be smooth geometrically integral projective varieties
over a fixed characteristic-zero field. Let r:A->P1 and mu:C->P1
be morphisms (r is allowed to be constant). Assume mu nonconstant
and D_mu=(mu=infinity)_red is SNC. These assumptions can be obtained
from rational functions by projective resolution, preserving their
regular finite-value domains. Let a be a nonzero constant and l>=2
an integer. On W=A x C x P1_X define the pencil

    F=mu-8(a X^(2l)+r X^2).

Choose b0 outside the finite critical-value sets of mu and of F on
the open where r,mu,X are finite. The latter critical-value set is
finite by generic smoothness in characteristic zero (the map is
dominant because its degree in X is 2l). Let V be a smooth projective
resolution of F with D_F the reduced SNC inverse image of {b0,infinity}.
Preserve the open on which all three coordinates are finite and
F!=b0. Write pi for the morphism from V to W and pi_A,pi_C,pi_X
for its projections.

There is an effective divisor supported outside that preserved
finite open with class

    K_V+D_F
      -pi_A^*K_A-pi_C^*(K_C+D_mu)
      -(2l-2) pi_X^*{infinity}.                         (L)

In particular no base-point error or exceptional ideal correction
is required for this comparison. The base varieties and the
coefficient a are fixed, but no nonresonance condition on a is
needed. The independent mu-direction is the reason.

### Proof of (L)

Use rational top forms omega_A and omega_C for the two canonical
divisors and on V take the rational top form

    eta=omega_A wedge omega_C wedge dX/(F-b0).

To check the coefficient of (L) at a prime divisor E of V,
use the divisorial valuation v_E. Trivialize the two base
canonical line bundles near its centre and divide the form by
the pulled-back rational factors representing those canonical
divisors. We may therefore work with regular nowhere vanishing
local top frames alpha_A, alpha_C. Divide alpha_C also by a
local equation of D_mu, when the centre lies in that boundary,
to obtain a logarithmic top form beta_C. Its pullback has at
worst logarithmic poles. We must verify that

    alpha_A wedge beta_C wedge dX/(F-b0)

has order at least (2l-2)*v_E(1/X) at an X-pole, minus one
if E belongs to D_F; at finite X the required vanishing term
is zero. Here the subtraction of the polar boundary on C
has already been incorporated in beta_C.

We use two elementary facts about differential forms. Wedges
of forms logarithmic along an SNC divisor pull back to forms
with at most a simple pole at any one divisorial valuation:
over a generic smooth point of E each d(log f) is an integral
multiple of d(log tau) plus a regular form, and two copies of
d(log tau) wedge to zero. At a centre on D_mu the local
expression mu^(-1)=u prod_i w_i^(e_i), e_i>=1, with u a unit,
shows that

    beta_C = (dmu/mu) wedge beta

with beta logarithmic along D_mu. Indeed the coefficient of
d(log w_i) in d(log mu) is a unit near the centre for any
vanishing boundary coordinate w_i, since e_i is nonzero
in characteristic zero. Choose such an i and divide by
this unit. The other coordinates form the remaining log
basis. The identity
dF=dmu-8 X^2 dr-16X(l a X^(2l-2)+r)dX
then allows dmu to be replaced by dF in the full wedge:
dr wedges to zero with the top form on A, and the dX
term wedges to zero with dX. These statements can be
checked on etale local coordinate charts and hence on all
divisorial valuations.

First suppose X is finite.
* If F has a pole, 1/(F-b0) vanishes and dX is regular.
  This suffices, including where mu has a pole.
* If mu has a pole and F is finite, use the dmu replacement.
  It yields a factor 1/mu of strictly positive valuation
  times logarithmic forms including dF/(F-b0). Thus even
  any remaining logarithmic pole is removed.
* If mu is finite, r has a pole, and F is finite, necessarily
  v(X)>0 and v(r)+2v(X)>=0. In the equality case,
  F_X=-16X(l a X^(2l-2)+r) has negative valuation.
  Replace dX by dF/F_X in the full wedge, obtaining the
  factor 1/F_X of strictly positive valuation. In the
  strict inequality case F specializes to mu. If its
  value on E is b0, mu is smooth at the centre by choice
  of b0, so write the regular frame on C as dmu wedge
  a regular complementary form and use the dF replacement.
  The only resulting pole is logarithmic over b0.
  If its value is not b0, the original finite expression
  is regular.
* If r and mu are both finite at the centre, the finite
  b0 fibre of F is smooth by choice of b0. Its reduced
  boundary gives exactly the permitted logarithmic pole.

The use of centres in these statements is justified by
the assumptions that r,mu are morphisms: valuation
nonnegativity is the finite-value case. This also covers
centres on the original base resolutions.

Now suppose d=-v(X)>0 and put Z=1/X.
If F has pole depth at least (2l-1)d, use
dX=-X dZ/Z. The factor X/(F-b0) has valuation at least
(2l-2)d. All remaining forms are logarithmic and E is in
D_F, as required.

Otherwise F has pole depth strictly smaller than (2l-1)d
(or is finite). There must be a cancellation at the largest
pole order because aX^(2l) has depth 2l*d.
If mu has pole depth at least 2l*d, use the logarithmic
dmu replacement above. The factor X/mu then has valuation
at least (2l-1)d, strictly exceeding (2l-2)d. All
remaining forms are logarithmic, including dZ/Z and
dF/(F-b0), so this extra positive integral order removes
any residual simple pole even when E is not in D_F.

In the other case mu has depth strictly smaller than 2l*d
(including finite mu). Then the leading cancellation must
be between aX^(2l) and rX^2. In particular
v(r)=-(2l-2)d and the leading residue of r/X^(2l-2) is
-a. It follows that

    v(F_X)=-(2l-1)d,

since l a-a=(l-1)a is nonzero in characteristic zero.
Use the replacement dX=dF/F_X in the full wedge; its
multiplier again has valuation (2l-1)d. This proves the
required stronger bound in all remaining infinity cases.
No assumption on the order of the poles of r was needed.

All prime divisors have been covered. The rational
divisor (L) is therefore effective. On the preserved
finite open F-b0 is a unit, D_mu and infinity_X are
absent, and the resolution is an isomorphism; the
difference has order zero there. This proves the support
claim as well.

## 2. Transfer to the fourth-power candidate off one proper exceptional set

For A use a fixed smooth resolution of the carrier S=E_d x E_d'
on which r=t+6 is a morphism to P1. Its canonical divisor is
effective, being the discrepancy over an abelian surface. For
C use the fixed resolved Kummer contact surface V of the
[four-by-four calculation](../alpoge_new_routes_20261209/contact_followup.md)
for any one good fixed contact pair. Its reduced polar fibre
is SNC and the divisor identity of that calculation gives

    h_(K_C+D_mu) = h(x)+h(y)+O(1),

where x,y are the rational contact coordinates (fixed affine
rescalings change the additive constant only). The quadratic
contact lift is over a field Fnum with absolute normalized
log discriminant <=R/2+O(1), by the square-ratio parity identity.
One may also work after a fixed coefficient-field extension,
which changes only fixed constants and the bounded degree.
Here R is the log product of consumed primes outside the
fixed finite exclusions, as in the 46 proof.

Take l=2 and any fixed positive integral a, and the unchanged
fourth-power height residual

    M=B+8s,   s=aX^4+X^2(t+6),
    M=mu,    H=h(M),   F=M-8s=B.

Choose B=b0+T^k with b0=1 mod 8 as in Section 1 and
T positive integral, 8|T. The centre is positive for X!=0,
since t+6>=0. Hence H>=log B and h(s)<=H+O(1). This
last height comparison is uniform in B: for s>=0 and
B positive integral, addition increases the positive
reduced numerator and multiplication by 8 changes
height by at most log 8.

The original 45-coordinate candidate still has its exact
local detector inequality for false inputs X!=0,m,

    R/2 <= (5/4) h(X)+(1/4) log(1+|m|).                 (U)

For controlling the ample-height term, no fourth-power
height contraction is necessary. Recover t+6=s/X^2-aX^2.
Thus

    h(t)<= H+4h(X)+O(1),
    m^2<=C(1+H+h(X))

by the retained trace-index estimate. The carrier height
on its fixed resolution is bounded by the same expression,
by the fixed rational-map height comparison on the chart.
The contact lift has height bounded by a fixed multiple
of 1+h(x)+h(y), because its additional coordinate is
the square root of the product of the fixed quartics,
and the fixed resolutions are rational maps on the
relevant open. Also H<=h(x)+h(y)+O(1).
The actual lift to V from Section 1 is in its preserved
finite open (r,mu,X finite, F=B!=b0); its ample height
therefore satisfies

    h_ample <= C'(1+h(x)+h(y)+h(X)).

By (L) for l=2, and the effective canonical discrepancy
on the carrier, the logarithmic canonical height on V
is at least h(x)+h(y)+2h(X)-O(1). At good places the
truncated counting function of D_F is at most log rad(T)
in absolute normalization, because B is integral and
B-b0=T^k. Including all fixed bad places,

    N_D_F^(1) <= H/k+O(1).

Apply supplied fixed-degree Vojta on this *fixed fivefold*
over a fixed coefficient field, with relative degree
bound two. Choose epsilon so the ample error is at most
(h(x)+h(y)+h(X))/20+O(1) and choose k>=20.
Outside its proper exceptional set this gives

    R/2 >= (9/10)(h(x)+h(y))+(39/20)h(X)-O(1).          (P)

We used H<=h(x)+h(y)+O(1) to absorb the two-fibre count.
Combining (P) and (U) yields

    (9/10)H+(7/10)h(X)
       <= (1/4)log(1+|m|)+O(1).

The trace-index bound then bounds H+h(X) by an absolute
constant independent of T. Thus every sufficiently large
B on the fixed progression excludes false tuples outside
the one exceptional set. The choices and estimates can
all be made effective in the explicit regime by the
construction in Sections 1--3 of the companion
[effectivity proof](README.md). Integer witnesses for
the 45-coordinate circuit, with any fixed positive integral
a, remain available by the original ordered packet argument.

The same comparison applies to any fixed normalized contact
curve of positive logarithmic degree: h_(K_C+D_mu) is at
least lambda*h(mu)-O(1) for any fixed positive lambda below
the logarithmic degree ratio. Choose k and epsilon small
relative to that lambda, instead of using the coefficient 9/10.
The X coefficient can still be made arbitrarily close to 2,
and hence strictly greater than 5/4. This yields a positive
margin even for the one-third contact ratio in the
46 proof. For higher even powers the corresponding input
coefficient is 2l-2.

## 3. Exact outstanding issue

The new exceptional set lives in dimension five. Its proper
image after projection from the contact quadratic lift need
not have proper image on the carrier S. A dominating
component can have two-dimensional fibres over S.
Consequently the finite-normal-cover and one-dimensional
contact arguments in the existing 46 proof do NOT dispose
of this new exceptional set. Even on a fixed normalized
contact curve the fourfold exception may have
one-dimensional fibres over S. Effective Vojta supplies
the equations of an exceptional set, not a theorem that
these dominating components carry no false tuples.

The direct log comparison removes the numerical height
margin obstruction on an open set and also avoids triple
pole resonance without coefficient choices by using the
independent contact differential. It does not prove a
45-variable definition. A next step is to classify and
bound the actual rational projected tuples on these
new exceptional families, not simply assume that
a higher-dimensional proper exceptional set has finite
intersection with a product containing the actual orbit.
This is also why one cannot yet use this inequality as
the missing global growth cap in the six-coordinate
elliptic quotient construction.

The geometric proof uses no conjectural arithmetic;
the height exclusion uses the same fixed-degree Vojta
and inherited trace/point-chart/BB assumptions as before.
No new rational point existence assumption is introduced.
