# A sufficiently high even anchor controls the free-input fibers

**Conditional theorem.** Assume the fixed-degree clause of the supplied
Vojta statement. Fix a smooth projective geometrically integral curve
C over a number field K and a nonconstant morphism mu:C->P^1. Put

    e=deg(mu),  D=(mu=infinity)_red,
    delta=2 genus(C)-2+deg(D)>0.

Fix an even integer k>=4 with

    k>e/delta,                                      (1)

a rational r_0>=0, a field-degree bound r, and constants a,b>=0.
Let X be rational, let Q belong to C(F) for [F:K]<=r, and suppose

    mu(Q)=B+8(X^k+r_0 X^2),  B a positive integer,
    log rootDisc(F)<=a R+b,  R>=0.

Then a fixed constant c gives

    h(mu(Q))+h(X) <= c(R+1).                        (2)

The constant may depend on the displayed fixed data, including r_0,
but is independent of X, Q, F and B. There is no exceptional set of
B-values in this theorem. Finitely many exceptional curve points have
bounded heights and are included by increasing c.

This closes the freely varying input issue left explicitly outside the
[fixed-orbit mass theorem](fixed_curve_contact_mass.md), once a
sufficiently high anchor exponent has been chosen from a fixed finite
contact-curve menu. The result is a height estimate, not an integer
witness construction or a numerical quartic variable saving.

## 1. The truncated count uses only input denominator primes

Choose a fixed finite set of places containing the bad places of
the curve, the map mu, and the coefficients 8,r_0. At any remaining
rational prime p, if X is p-integral then

    B+8(X^k+r_0 X^2)

is p-integral because B is an integer. Thus a place where Q reduces
into D must lie over an input denominator prime. Normalize all
heights and counts absolutely. For the places of F over one rational
p, the sum of the residue degrees is at most [F:Q]; hence their
total normalized truncated contribution is at most log p. It follows
that

    N_D^(1)(Q) <= log rad Den(X)+O(1)
               <= h(X)+O(1),                       (3)

uniformly in F and B. The fixed bad-prime contribution is absorbed
into O(1), or removed by the fixed set of places in Vojta. Cancellation
in the rational sum can remove denominator primes and cannot add any
outside this set. No squarefreeness or prime-existence assertion is
used in (3).

## 2. A positive height margin on the fixed curve

Write H=h(mu(Q)). The pullback mu^*O(1) has degree e, whereas
K_C+D has degree delta. For every fixed lambda<delta/e, the
positive-degree divisor

    K_C+D-lambda mu^*O(1)

has height bounded below. Thus

    h_(K_C+D)(Q) >= lambda H-O(1).                 (4)

Use the ample divisor mu^*O(1) in fixed-degree Vojta. Its height can
be taken to be H by functoriality. The exceptional set is a fixed
finite set of geometric points, chosen before B. Outside it, (3)
and (4) give

    (lambda-epsilon)H <= h(X)+a R+O(1).            (5)

There is a uniform lower bound in the opposite direction. The
polynomial g_k(X)=X^k+r_0 X^2 defines a degree-k morphism P^1->P^1,
so

    h(g_k(X))=k h(X)+O_(r_0,k)(1).

It is nonnegative at every rational X because k is even and r_0>=0.
The same positive-rational-sum calculation used in the fixed-orbit
note therefore gives

    H=h(B+8g_k(X)) >= k h(X)-O_(r_0,k)(1),
    H>=log B.                                      (6)

By (1), choose constants satisfying

    1/k < lambda < delta/e,
    0 < epsilon < lambda-1/k.

Substituting h(X)<=H/k+O(1) into (5) gives

    (lambda-epsilon-1/k)H <= a R+O(1).

The coefficient is strictly positive, proving (2) outside the finite
curve exception. This uses ample-height comparison rather than an
O(1) identification of arbitrary equal-degree curve heights.

At an exceptional point Q, the value mu(Q) is fixed. Infinite values
are impossible in the defining equality. For a finite value, H is
bounded; (6) then bounds h(X) as well. Increasing c handles all these
points. In particular positivity also bounds B at them.

## 3. Quantifier order for the contact construction

Suppose the contact geometry gives finitely many fixed curves C_j
with nonconstant maps mu_j and positive logarithmic degrees delta_j.
First choose one even integer

    k>=4,  k>max_j deg(mu_j)/delta_j.                (7)

The contact curves are fixed before this choice. Their degrees alone
determine an admissible exponent; no carrier value r_0 is needed.
One may then analyze the source exceptional covers for that anchor.
If the source analysis leaves finitely many carrier indices, their
values r_0 are now fixed, and the constants in (2) can be maximized
over that finite list. They do not change the exponent required by
(7). Finally choose the comparison precision and the integer B.

For example, on a false tuple suppose the detector gives

    p R <= h(X)+log(1+|m|)+O(1),

and m is in the fixed finite list. Once the constant c in (2) is
fixed, choose p>c. The inequality and (2) then bound H and h(X)
independently of B. A sufficiently large B contradicts H>=log B.
Any constants depending on p are harmless because p is chosen before
B. As in the fixed-orbit theorem, this is a finite but potentially
large precision choice.

The abstract example in the fixed-orbit note does not contradict
this result. There mu(t)=t+8h(t)^k+8r_0h(t)^2 with
h(t)=1/t+1/(t-1). It has poles of orders k,k,1, so e=2k+1 and
delta=1. The required inequality k>e/delta fails.

## 4. Exact scope

This theorem proves the previously missing positive-mass estimate on
the finite carrier fibers with freely varying X, after enlarging the
anchor exponent as in (7). Together with the fixed-orbit mass theorem
and the universal choice excluding rational curves with at most two
mu-poles, it supplies the qualitative exceptional-curve height steps.
It does not by itself establish the full revised source construction,
the contact prime packet, its prepared real and local conditions, or
the literal elimination and quartic circuit.

In particular (7) gives no presently evaluated small exponent. A
larger exponent and a larger comparison precision can require more
quartic registers. Neither the old p^2 or p^4 detector nor a proposed
45- or 46-variable circuit receives a soundness certificate merely
from this qualitative argument. Those claims require a known
compatible margin or a complete count for the selected exponent and
precision.

There is a useful quantified exception to this limitation. The
stronger rational-curve corollary of the
[universal contact choice](../universal_low_pole_contacts_20261209/README.md)
gives delta/e>=1/2 for every rational contact curve. Therefore k=4
satisfies the strict condition (1) on those rational curves. The
positive-genus part of the finite exceptional menu still needs a
quantified degree ratio, and the fixed-orbit mass constants still
need a compatible comparison precision. The rational-curve bound
alone consequently does not certify either candidate circuit.

The input is precisely fixed-degree Vojta with a reduced
simple-normal-crossing divisor on a curve and an ample height. All
field degrees are bounded and the root-discriminant dependence is
linear. The result does not assume the existence of rational points
on a higher-genus curve. No computational experiment substitutes for
the proof, whose decisive inequality is the positive coefficient in
Section 2.
