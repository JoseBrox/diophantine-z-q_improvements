# Positive-genus contact curves: useful reductions and the remaining ratio gap

This note records the final scoped check of whether the universal
contact argument supplies a small uniform lower bound for

    delta/e=(2g(C)-2+q_M(C))/deg(M|C)

on positive-genus curves. It gives exact inequalities, an arithmetic
sieve and a moving tangency example. It does **not** disprove a
uniform bound on the chosen Kummer surface, and does not establish
the bound needed to certify the 45- or 46-coordinate candidate.

## 1. The abelian lift and its exact losses

Let C be a nonboundary curve on the resolved Kummer surface, with
normalization of genus g and nonconstant M. Put e=deg(M|C), q=q_M(C).
The pole parameters P,Q are not two-torsion. Suppose the normalized
pullback D to E_1 x E_2 is connected. Let r_K be the number of branch
points of the double cover D->C, and let a,b be the degrees of the
two coordinate functions on C. Equivalently a,b are the degrees of
the maps D->E_1,E_2. Both are positive in this connected,
nonboundary case. Riemann--Hurwitz gives

    2g(D)-2=4g-4+r_K,     r_K<=4 min(a,b).           (1)

Indeed the cover branches only above the sixteen fixed points of
the involution on E_1 x E_2. Their preimages are included in the
preimage of either factor's four two-torsion points, giving the
second bound. These are geometric branch-point counts on
normalizations, not intersections with multiplicity on a singular
image curve.

Each contact coordinate on its elliptic factor has two simple poles.
Consequently the pole-order surplus of its pullback to D is bounded
by the total ramification 2g(D)-2 of the corresponding elliptic map.
At a pole of a sum, its order minus one is at most the sum of the
two individual pole-order surpluses. Cancellation cannot increase
this quantity. The double cover D->C is unramified above M-poles:
at a Kummer node both chosen coordinates, and hence M, are finite.
Thus M has degree 2e and exactly 2q poles on D, and

    e-q <= 4g-4+r_K.                               (2)

Let n_can count the points of C at which the two coordinates have
poles but their sum is regular. An individual coordinate has at
least a-(2g(D)-2)/2 distinct poles downstairs, and at most n_can
of these disappear from M. Interchanging the coordinates gives

    delta >= max(a,b)-r_K/2-n_can,
    n_can<=min(a,b),
    delta >= max(a,b)-3 min(a,b).                   (3)

Also delta>=2g-1 because M has at least one pole. Combining this
with (2) gives the sometimes useful bound

    2 delta >= e+1-r_K.                            (4)

In particular, when D->C is unramified, delta/e>=1/2. The same
half-bound holds when the pullback is disconnected: each component
is birational to C and maps to the abelian product, so the two
elliptic Riemann--Hurwitz bounds give e-q<=4g-4 directly. If one
projection is constant, use only the other bound; the conclusion
still holds.

These are positive partial bounds. What remains uncontrolled is the
branch contribution r_K on connected lifts of low-genus curves
whose projection degrees are comparable, together with actual pole
cancellation. None of (1)--(4) supplies a positive absolute ratio
in that remaining range. They do not assert that every numerically
allowed profile is realized by a curve.

## 2. A moving elliptic family need not become transverse

The failure of automatic transversality already occurs on the fixed
surface used in the contact choice. Set

    f_1(u)=u(u-4)(u-6),   f_2(v)=v(v-4)(v+10),
    v_0=-2+(2/3)sqrt(39),   beta^2=f_2(v_0).

Then f_2'(v_0)=0, f_2''(v_0)=4sqrt(39)!=0, and beta!=0.
Work over the fixed finite field containing these constants. For
P=(s,w) on E_1, put lambda=w/beta. The plane cubic

    C_P: f_1(u)=lambda^2 f_2(v)

maps birationally to its image on the Kummer surface by assigning
the Kummer square root the value lambda f_2(v). It is generically
smooth and hence elliptic. In the affine chart a singular point
would require both f_1'(u)=0 and f_2'(v)=0, and therefore one of
finitely many values of lambda^2. At infinity its cubic equation is
U^3-lambda^2 V^3=0, where the U,V derivatives cannot both vanish
when lambda!=0. This verifies generic smoothness directly.

The curve contains (u,v)=(s,v_0). At a generic parameter, f_1'(s)
is nonzero, and its local expansion is

    u-s = [lambda^2 f_2''(v_0)/(2f_1'(s))](v-v_0)^2
          +O((v-v_0)^3).

Therefore x=1/(u-s) has a double pole at that point for **every**
generic P. The remaining root of f_2(v)=f_2(v_0) is simple, giving
one more simple x-pole. Choose the second parameter Q, with quotient
coordinate r, generically and independently. Then y=1/(v-r) has
three simple poles disjoint from the x-poles. On this family

    e=6,  q=5,  g=1,  delta/e=5/6.

The double pole persists over a nonempty open subset of the full
two-dimensional parameter surface. Shrinking that surface cannot
make all these moving intersections transverse. This example has
a large positive ratio; it is **not** a counterexample to a desired
small uniform bound. Nor is the family asserted to be in the actual
Vojta exceptional set or to contribute infinitely many rational
contact-coordinate pairs. Its role is solely to show the missing
hypothesis in an automatic transversality argument.

## 3. Sieve using the rational projected coordinates

Let C_0 be the image of a fixed contact curve C in P^1 x P^1.
Actual contact coordinates x,y are rational. If C_0 is not defined
over Q, its rational points lie in its intersection with a distinct
Galois conjugate, hence form a finite set. If C_0 is defined over Q
and its normalization has genus at least two, Faltings gives only
finitely many rational image points; singular image points form a
finite additional set. Every such image fixes M. Positivity of
M=B+8g excludes it once B is sufficiently large, independently of
any radical estimate.

Thus an infinite projected branch requires a rational normalization
of C_0, or a genus-one normalization with a rational point and
positive Mordell--Weil rank. This sieve is an additional refinement;
the fixed-curve mass theorem did not need it.

There are two possibilities for the Kummer double cover over C_0.
If it splits geometrically, its two components are defined over a
fixed extension of degree at most two and are birational to C_0.
More explicitly, on the function field of the geometrically
integral Q-curve C_0 one has

    A(x)B(y)=d h^2,  d in Q*,  h in Q(C_0).

To see this descent, Galois sends a geometric square root to itself
or its negative. Divide it by a constant square root carrying the
same quadratic character. The quotient is Q-rational. Consequently
the odd squareclass radical is fixed at rational image points.

If the cover is geometrically irreducible, C is its normalization
and is defined over Q. Write g_0 for the genus of C_0, e_0 and q_0
for the degree and reduced pole count of M on C_0, b for the total
branch count of C->C_0, and b_infty for the branch count above its
M-poles. Exact double-cover formulas give

    e=2e_0,    q=2q_0-b_infty,
    delta=2(2g_0-2+q_0)+(b-b_infty),
    delta/e=[2g_0-2+q_0+(b-b_infty)/2]/e_0.          (5)

The sieve therefore leaves only double covers of rational or elliptic
projected curves, but (5) alone gives no usable absolute ratio.
One still needs a bound connecting e_0 with the branch count away
from the M-poles and the reduced pole count. Abstract double covers
can have these counts small compared with e_0; this is not a claim
that the corresponding profiles occur on the chosen Kummer surface.

## 4. Why the straightforward arithmetic-cover argument stops

The exact all-degrees clause of the authenticated
`VojtaConjecture.lean`, definition `VojtaBothDegrees`, fixes its
exceptional set before the field and the finite set of places. Its
error, however, is

    C_S (log(2[F:Q]))^B (1+log rootDisc(F)).          (6)

It does not have coefficient one on the discriminant. Producing
points of bounded degree on an arbitrary curve through a map to
P^1 makes the root discriminant grow with parameter height; the
factor in (6) remains in the resulting curve-degree inequality.
The covering degree may grow with the curve's gonality, and the
coefficient cannot be absorbed into the freely chosen epsilon.
Fixed-degree Vojta restores coefficient one, but its exceptional
set is allowed to change with the degree.

For rational projected curves the actual quadratic lift can keep
the point degree at two over Q, which is useful off its fixed
exceptional set. It does not remove positive-genus families already
contained in that set: such families may move on a K3 surface,
unlike rational-curve families. The moving example in Section 2
also shows why their reduced pole divisor cannot simply be replaced
by the full intersection degree after specialization.

The elementary geometry above is unconditional. The projected-point
sieve uses the classical Faltings and Mordell--Weil theorems; no
effectivity is claimed. Primary references are Faltings,
[*Endlichkeitssatze fur abelsche Varietaten uber Zahlkorpern*,
Inventiones 73 (1983), 349--366](https://doi.org/10.1007/BF01388432),
and Weil, [*L'arithmetique sur les courbes algebriques*, Section 13,
the finite-basis theorem](https://www.numdam.org/item/THESE_1928__95__1_0.pdf).
The discussion of (6) uses precisely the
recovered supplied conjecture with archive SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
All statements concern fixed finite menus before B. The remaining
small numerical ratio is a genuine missing step, not a disproved
possibility and not a new existence assumption.
