# Function-field degree-one sections of the fourth-power sum pencil

**Followup:** [Section 4 of the two-anchor theorem](../two_elliptic_anchors45_20261209/README.md#4-the-decisive-degree-one-obstruction-over-abelian-bases) removes the remaining projected degrees >=3 over an etale abelian carrier with nonconstant r. The fixed-r assertions here remain scoped to their stated degrees and pole signatures.

This is an unconditional geometric reduction, not a new
defining-polynomial record. Work over an algebraically
closed characteristic-zero field K, including the algebraic
closure of a carrier function field. Fix a!=0, r in K,
and a smooth projective integral curve C0 with nonconstant
rational function mu. Consider a curve in C0 x P1_X on whose
normalization the function

    F=mu(z)-8(a X^4+r X^2)

has degree one. Its normalization is P1_F. If both z and
X are constant, F is constant, not degree one. If z is
constant and X nonconstant, deg F=4 deg X>=4. If X is
constant, degree one requires deg(mu)=1 and deg(z)=1.
For the remaining case both functions are nonconstant.

## 1. Pole-count and pole-divisibility criteria

If C0 has positive genus, a nonconstant map from P1 is
impossible by Riemann--Hurwitz. Thus C0=P1. Let e0=deg mu,
q0 its number of distinct poles, m_i their orders, N=deg z
and d=deg X, all positive integers.

At each pole of X of order d_j, the fourth power dominates
the quadratic term, and F has at most a simple pole. Hence
mu(z) has pole order exactly 4d_j. Any other pole of mu(z)
must be the unique pole of F, with order one. In particular

    e0 N=4d+epsilon,   q_mu(z)<=d+epsilon,   epsilon in {0,1}.

Riemann--Hurwitz for z:P1->P1 gives
q_mu(z)>=(q0-2)N+2. Therefore

    (q0-2)/e0 < 1/4.                               (1)

At each preimage of a mu-pole of multiplicity m_i,
the ramification index of z is divisible by
4/gcd(4,m_i), with the sole possible exception of
the extra simple pole (m_i=1, index one). Thus the
ramification over these poles is at least

    N sum_i(1-gcd(4,m_i)/4) - 3/4.

The total ramification is 2N-2. This yields the strict
necessary condition

    sum_i(1-gcd(4,m_i)/4) < 2.                      (2)

In particular three odd-order poles, or two odd-order
poles and one pole of order 2 modulo 4, exclude a
degree-one section. Both (1) and (2) allow arbitrarily
high-order sparse pole signatures, so are not sufficient
for the whole contact menu. They apply over every
geometric fibre, not just generically over the carrier.

## 2. All projected degree-two maps are excluded

Assume deg(mu)=2. Up to changing its P1 coordinate, over
K it is either A z^2+C (one double pole, A!=0), or
A z+D/z+C (two simple poles, A D!=0). This follows by
moving the poles to infinity or to zero and infinity.
Constants and additive shifts below can be absorbed into
the transcendental parameter F; they never specialize F.

### 2.1 One double pole

The asserted section would give rational functions f=X,
z over K(F) with

    A z^2=8a f^4+8r f^2+F-C.

Rescale the ordinate by a nonzero constant square root
in K, obtaining y^2=f^4+R f^2+T with R=r/a and T an
affine nonconstant function of F. Since f is nonzero
and finite as a function, let s=1/f, Y=y/f^2. Then

    Y^2=1+R s^2+T s^4.

Set u=(Y+1)/s^2. Substitution gives
(u^2-T)s^2=2u+R. With V=s(u^2-T), x=2u+R, y1=2V,
obtain

    y1^2=x((x-R)^2-4T)
         = x^3-2R x^2+(R^2-4T)x.                 (3)

Since T is transcendental, u^2-T!=0, so y1!=0.
The elliptic curve (3) over K(T) has rank zero and
torsion exactly Z/2. For completeness its discriminant
and c4 are, up to nonzero constants,

    Delta=T(R^2-4T)^2,    c4=R^2+12T.

For R!=0, the finite singular fibres at T=0 and
T=R^2/4 have types I1 and I2. At infinity, use
v=1/T and the Weierstrass scaling x=v^-2 x', y1=v^-3 y';
the minimal valuations of c4,Delta are 3,9, giving
III*. If R=0, the finite fibre is III at T=0,
and infinity remains III*. These identifications are
the characteristic-zero Kodaira--Tate table.
The Weierstrass line bundle has degree one (discriminant
degree twelve on P1 and no nonminimal places), so the
relatively minimal surface is a rational elliptic
surface, with Picard number ten over K. The
Shioda--Tate formula gives rank
10-2-(0+1+7)=0 or 10-2-(1+7)=0.
At the additive fibre III* the torsion subgroup
injects into its component group of order two:
the formal group in residue characteristic zero
and the identity component (additive) have no
nonzero torsion. The point (0,0) accounts for that
torsion. Thus y1!=0 is impossible.

### 2.2 Two simple poles

Here e0 N is even, so the extra simple pole epsilon
in Section 1 is impossible. All zero and pole
multiplicities of the rational function z are
divisible by four. Since K is algebraically closed,
write z=v^4 (absorbing a fourth root of a constant).
In particular v is nonconstant. Completing the
fourth-power expression's square gives

    8a(f^2+r/(2a))^2 = A v^4+D/v^4+C-F+2r^2/a.

Multiplying by v^4 and taking the fixed nonzero
square root of 8a yields

    W^2=A v^8+(C-F+2r^2/a)v^4+D.

Scale W by sqrt(D) and v^2 by a fourth root of A/D.
This gives a finite nonzero rational point on

    Y^2=1+T s^2+s^4,

where s is a nonzero constant multiple of v^2
and T is an affine nonconstant function of F.
As above let u=(Y+1)/s^2 and V=s(u^2-1). Then
V^2=(u^2-1)(2u+T).
If u^2=1 the original identity would force
2u+T=0, impossible. Therefore V!=0.
This cubic is an affine change of the Legendre curve
over K(T), with three distinct rational roots
1,-1,-T/2. Its relatively minimal elliptic surface
has I2 fibres at T=2,-2 and I2* at infinity.
Indeed the discriminant has degree four with double
zeros at the two finite values; at infinity the
minimal scaled valuations of c4,Delta are 2,8.
Again the Weierstrass line bundle has degree one,
and Shioda--Tate gives rank 10-2-(1+1+6)=0.
The additive fibre's component group has order four,
so torsion is exactly the already present full
rational two-torsion group. V!=0 contradicts this.
Thus no degree-one section in either degree-two case.

This proof works for arbitrary r, including zero and
all fixed-index specializations. It does not assume
that the Kummer double cover has a rational section.
It operates on its projected curve C0 alone.

## 3. A polynomial projected map of degree three is excluded

If mu is a cubic polynomial after a coordinate change
on C0, complete the square in the fourth-power expression
to obtain a rational point over K(F) on

    Y^2=mu(z)-F+2r^2/a,

after rescaling the ordinate by sqrt(8a). Make the
constant affine changes in z and Y that put the equation
into the form

    y^2=x^3+A x+T,

where A in K is constant and T is affine nonconstant
in F. For A!=0 the discriminant is proportional to
4A^3+27T^2 with two simple finite zeros (I1,I1);
at infinity the minimal valuations of c4,Delta are
>=4,10, giving II*. For A=0 the finite fibre is II
and infinity II*. The degree-one Weierstrass line bundle
again gives a rational elliptic surface. The root-lattice
rank of II* is eight, so Shioda--Tate gives rank zero.
Its additive component group is trivial, so the generic
elliptic curve has no rational point except infinity.
This contradicts the asserted finite functions x,y.
No analogous claim is made for every cubic rational map:
the pole signature (2,1) is outside this argument.

References for all fibre and Mordell--Weil calculations:
Schuett and Shioda, *Elliptic surfaces*,
[arXiv:0907.0298v3](https://arxiv.org/abs/0907.0298),
Sections 4 (Kodaira table), 6 (Shioda--Tate),
7 (torsion) and 8 (rational elliptic surfaces).
The Legendre rank-zero calculation is also the elementary
modular-surface instance of the Shioda theorem in
*Unramified sections of the Legendre scheme and modular
forms*, [doi:10.1016/j.geomphys.2021.104266](https://doi.org/10.1016/j.geomphys.2021.104266).
We have rederived the required fibres and group orders,
not assumed a rank computation at individual specializations.

## 4. Further scope on the moving-contact menu

If the projected curve C0 has positive genus, Section 1
excludes degree one. For rational C0 with projected degree
one, the high-ratio argument of the companion note
applies to the vertical/horizontal nonboundary fibres:
their Kummer lift is genus one with two simple poles
and logarithmic ratio one. More generally on the
selected finite menu a projected degree-one curve
with connected double lift C has e_C=2. If g(C)>=2,
its ratio exceeds one. A rational lift C of degree one
or two in the sum map is excluded by the previous
rational-curve choice. If g(C)=1 and both quotient
maps are nonconstant, the differential-contraction
proof in the 46 note says: when both contractions
are nonzero all poles of x,y are simple; any remaining
pole of M on C is then simple. Thus e_C=2 gives q_C=2
and ratio one. If exactly one contraction vanishes,
one pole set is simple and disjoint from the other;
both x,y have degree at least two on C because they
factor through the double map to C0, giving e_C>=4,
a contradiction. Both vanishing gives disjoint simple
poles as well. If the projection C->C0 has degree
one and C0 is rational, then C itself is rational
and the earlier simple-pole choice gives e_C>=4.
Thus the degree-one projected cases on the finite
menu are removed by the earlier choice plus the new
high-ratio theorem. This uses the generic finite-family
pole properties of the 46 construction, not just
the abstract lower ratio 1/3 at an arbitrary parameter.

In summary, any still-unresolved degree-one F section
on the selected finite menu must be on rational C0
with e0>=3, not the polynomial cubic, with low logarithmic
ratio on C and satisfying both (1),(2). A simple-pole
projected map of degree >=3 is excluded by (2).
For example, the necessary tests still permit some
mixed-multiplicity profiles such as (2,1), (3,1),
(2,2,1), or (4,1,1). We do not assert that they
occur in the actual finite exceptional set or
that they possess sections. The exact checker
enumerates these small profiles and verifies the
Weierstrass discriminants and symbolic rank ledgers.
It does not classify the full finite menu or prove
the global 45-variable soundness statement.
