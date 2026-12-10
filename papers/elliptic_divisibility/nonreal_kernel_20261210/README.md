# A uniformly prepared intrinsic 3-isogeny divisibility detector

## Status

This is an exact improvement to the **subrelation** studied in
[the v82 prepared detector](../prepared_eds_divisibility_20261120_v82.tex).
It is not a definition of Z with a free rational input. In contrast to
v60 and v82, every prescribed nonzero divisible pair is accepted, not
just cofinally many references chosen after fixing the quotient.
Weak rational abc with exponent 16/15 suffices for eventual soundness;
the previously used class-seven BB pole theorem supplies the global
witnesses. The finite exceptional-index correction below gives an exact
five-coordinate unrestricted-degree relation for *all* nonzero pairs.
No new independent prime-selection assumption is used.

## 1. Carrier and intrinsic pole

Use E: y^2=x^3-4 and G=(2,2). The Cremona tables identify E as 432b1,
rank one, trivial torsion and generator G:
[allcurves](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999)
and [allgens](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allgens/allgens.00000-09999),
row 432 b 1. This is the external certified-group input; we do not
claim a new independent saturation computation.

Write H=[h]G and U=[j]G, h,j nonzero integers. Put a=x(H), b=x(U).
The degree-three isogeny

    phi:E -> E',   E': y^2=x^3+108,
    x'=x-16/x^2,  y'=y(1+32/x^3)

has kernel O and (0,+/-2i). The displayed formulas satisfy the target
equation and define a nonconstant morphism of smooth projective
elliptic curves sending O to O. Its pullback of dx'/(2y') is dx/(2y);
its abscissa has poles of order two at the three kernel points, hence
its degree is three. At rational nonidentity points the affine
formulas are defined, since x>=cube_root(4)>1.

Define

    c=1/a,  u=x(phi(U)),  t=1+u^2,
    e=lambda*c/t^2.

Use the following fixed eight-element menu of positive coefficients:

    lambda=(2^8/11^4)*r,    r in {1,2,3,6,7,14,21,42}.

Every lambda is less than one. All rational point pairs have 0<e<1,
and t is nonzero. Let S={2,3,7,11}. Outside S all coefficients are
units.

## 2. Soundness and completeness of the local test

The BB product pole, in the form already audited in the project
([Bhargava--Burungale v2, Lemma 2.2](https://arxiv.org/abs/2611.16130v2)),
is

    z^2=(1-e)(v^4-e^2)(w^4-e^2).                       (1)

Its elementary necessary condition is that e have no negative odd
valuation: when v_p(e)<0 is odd, the first factor has odd valuation,
and the two remaining factors have finite even valuation, since
4v_p(v) and 2v_p(e) cannot coincide. The same holds for w, including
a zero coordinate. The right side has finite odd valuation.

If p is good, outside S, and v_p(a)=d>0, then

    v_p(x(phi(H)))=-2d.

Indeed the two terms a and -16/a^2 have distinct valuations. Thus
phi(H) belongs to the formal group with depth d. If d is odd and
phi(U) is not formal, u is integral, so v_p(t)>=0, whence

    v_p(e)=-d-2v_p(t)<0 is odd.

Therefore (1) forces phi(U) formal at every such prime. The argument
does not require p to be primitive for E or for E'.

Conversely suppose j=mh, with m a nonzero integer, for an arbitrary
fixed H. If d=v_p(a)>0 is odd outside S, phi(U)=[m]phi(H) is formal
with depth d' >= d by the integral formal multiplication series.
Now v_p(t)=-4d', so v_p(e)=-d+8d'>0. If v_p(a)<0, its valuation is
even (integral Weierstrass equation); if it is zero or positive even,
the scalar also has even valuation. These cases prove the required
denominator parity at every p outside S.

At p=3,7,11, a cannot have positive valuation: reducing y^2=a^3-4
would give a nonzero nonsquare -4. Thus v_p(c) is nonnegative even.
Also -1 is a nonsquare at these primes, so v_p(t)<=0. The lambda
valuations at 3 and 7 are nonnegative, and the valuation at 11 is -4,
which is even. All negative depths there are even.

At 2, v_2(a)>=2 is impossible: dividing the equation by four gives
an odd unit congruent to 7 modulo 8 that would have to be a square.
Hence v_2(c)>=-1. For any rational u, v_2(1+u^2)<=1: equality occurs
for v_2(u)=0, and otherwise its valuation is 0 or 2v_2(u).
Consequently v_2(e)>=8-1-2=5. The eight values of r represent all
classes in Q_2^*/Q_2^{*2}. Choose the one for which lambda*c belongs
to 7 Q_2^{*2}; division by t^2 preserves that class. This choice
depends only on H, not on m. Real positivity and e<1 were already
established, and e has square reduced denominator at all primes.

The class-seven BB theorem therefore gives rational v,w,z solving
(1) for every fixed nonzero divisible pair, without choosing H or U
again. In this direction e is nonsquare, so the two fourth-power
factors cannot vanish for rational v,w. The first is positive, hence
z is nonzero. No density of BB witnesses, prescribed BB fiber,
rank-jump assertion, or local-to-global inference is used.

## 3. Weak abc proves eventual exactness

Assume a weak rational abc inequality c0 <= C rad(a0 b0 c0)^kappa for
coprime positive a0+b0=c0, with kappa=16/15. Write

    a=A/B^2, y(H)=C1/B^3, A,B positive coprime integers,
    C1^2+4B^6=A^3.

Here C1 is a nonzero integer coprime to B, and A>B^2. The gcd of
C1^2 and 4B^6 divides 4, so dividing by their gcd gives a coprime
abc triple, with radical bounded above by 2 rad(A B C1). Since
B<=A^(1/2), |C1|<=A^(3/2), we get

    log rad(A) >= (3/kappa-2) log A - O(1).

For the product L of primes occurring exactly once in A outside S,
the elementary inequality prod_{v_p(A)=1}p >= rad(A)^2/A gives

    log L >= (6/kappa-5) log A - O(1)
           = (5/8) log A - O(1).

Let q=hat h_E(G)>0 with h(x(P))=2 hat h_E(P)+O(1).
Since A>B^2, log A=h(a)=2 q h^2+O(1). Thus

    log L >= (5/4) q h^2 - O(1).                       (2)

If (1) has a rational solution, every prime of L is formal for
both phi(H) and phi(U), by Section 2. Set g=gcd(|h|,|j|).
Reduction is a homomorphism at these good primes, hence phi([g]G)
is formal at each such prime, by Bezout. If the reduced denominator
of x(phi([g]G)) is D^2, every prime of L divides D. Functoriality of
canonical height under the degree-three isogeny gives

    log L <= log D <= (1/2) h(x(phi([g]G)))
          = 3 q g^2 + O(1).                           (3)

If h does not divide j, then g<=|h|/2. Comparing (2) and (3) yields

    (1/2) q h^2 <= O(1).

The constants depend only on E, G, S and the weak abc constant, not
on j or lambda. Choose a fixed sufficiently large integer h0.
Then the pole equation for any of the eight lambdas is sound
whenever |h|>h0. No congruence restriction on h is needed. The
argument works more generally for 1<kappa<48/43. The cutoff is
ineffective under the ordinary existence formulation of weak abc.
For a precise cutoff, take K_E,K_E' nonnegative constants bounding
|h(x(P))-2*hat h(P)| on the two curves. If C is the weak abc
constant, put C_S=sum_{p in S} log p and

    C0=2*log(2)+2*log(4*C)/kappa+C_S,
    C1=C0+(5/8)*K_E+K_E'/2.

The preceding estimates give q*h^2/2<=C1 for any nondivisible
solution. Thus any integer h0>=sqrt(2*C1/q) suffices. Explicit
abc and certified fixed-curve height data make this computable;
no numerical cutoff is asserted. The coefficient C is the one
in the stated weak-abc inequality, not a separately assumed
constant.

## 4. Five-coordinate finite algebra and all small indices

The two point abscissae a,b are the two input coordinates of this
relation, not the rational input X of a literal definition of Z.
Use the affine curve equations for two finite ordinates eta,theta.
Put

    T=b^4+(b^3-16)^2,
    N=lambda*b^8, D=a*T^2,
    R=D*(D-N)*(D^2*v^4-N^2)*(D^2*w^4-N^2).

Equation (1) becomes Z^2=R by Z=D^3 z. Rational coefficients are
permitted during the construction. Clearing fixed denominators at
the end gives an integer polynomial of content one.

Over the four ordinary coordinates (a,b,v,w) the three monic
quadratics eta^2=a^3-4, theta^2=b^3-4, Z^2=R give rank eight.
Retain guards on a,b,T,R, the two point radicands, and
prod_{1<=k<=h0}(a-x([k]G)); all hold in the completeness direction
for |h|>h0. The extra R guard is legitimate by Section 2.
Use the existing separating-element construction:

    Omega_l=eta+l*theta+l^2*Z,   1<=l<=57.

On a guarded base tuple, the eight geometric characters are distinct.
Each pair excludes at most two values of l, hence one l separates
all of them. Let M_l be the multiplication matrix, Delta_l the
power-basis determinant, and c_l the product of Delta_l with all
the scalar guards. Then

    det(c_l*(Y I-M_l)-I)=0

has a rational solution Y exactly when the algebra has a rational
character on the guard for that l. When c_l=0 the determinant is
one. Otherwise a rational root gives a rational eigenvalue of a
primitive element; the associated unique geometric character is
Galois invariant. Conversely set Y=chi(Omega_l)+1/c_l.
Take the product over l and the eight lambda branches.

For a degree bound, use weights 2,2,43 for eta,theta,Z:
deg N<=8, deg D<=13, deg R<=86. The power-basis determinant has
degree at most 43*(0+...+7)=1204. The total scalar guard degree is
at most h0+100 (a,b,T have degrees 1,1,6; the two curve radicands
3,3; R degree 86). Thus deg c_l<=h0+1304. The weight differences
in a determinant term telescope; every large-index factor has
degree at most 8*(h0+1348). The large-index product has degree at
most 3648*(h0+1348). This is an upper bound, not an optimized
expansion or an evaluated coefficient height.

For each of the finitely many remaining positive k<=h0 append a
separate polynomial branch imposing a=x([k]G), b=x([k]V) for some
V in E(Q) with [k]V nonidentity. This is exact for either sign of
h and j, since E(Q)=Z G and the sign of a lift of b is immaterial.
The multiplication-by-k abscissa is a rational function A_k/B_k
with A_k monic of degree k^2 and B_k of degree k^2-1; they are
coprime, and their denominator is nonzero on any finite lift of b.
Use the monic finite algebra for A_k(zeta)-b B_k(zeta), with the
curve ordinate lift at zeta and the two input point ordinates.
Recovering the preimage ordinate by the derivative of the
multiplication map is also possible, as in v60. The general
finite-algebra separation construction (or its trace-rank version
in the two-square pole note) compiles this finite source with the
same single selector Y. Require a=x([k]G) by a squared sum with
the branch determinant equation; v,w can be unused. The product
of the finitely many small branches and the large-index polynomial
therefore gives an exact single integer polynomial on five
coordinates, including its two input abscissae. Its total degree
is finite but depends on the unevaluated h0 and multiplication
polynomials. We give no small numerical degree claim.

## 5. A small quadratic block, not a literal quartic record

For each fixed lambda, the affine point and BB equations, before
the finite reference-index guard, have 18 coordinates:

    a,b,eta,theta,A2,B2,u,d,r,e,v,w,V2,W2,f,g,L,z.

The quadratic rows are

    A2=a^2, B2=b^2, eta^2=a*A2-4, theta^2=b*B2-4,
    B2*(u-b)=-16, d=u^2, r*(1+d)=1, e*a=lambda*r^2,
    V2=v^2, W2=w^2, f=V2^2-e^2, g=W2^2-e^2,
    L=f*g, z^2=(1-e)*L.

The 14 squared residuals give a degree-four polynomial for each
branch, with no division guard needed: a,b>1 from the curve
equations and r*(1+d)=1. This count excludes a finite-menu
selector and the reference cutoff. A single fixed lambda
=7*2^8/11^4 is complete for every multiplier after choosing
H formal at 2; then a is a 2-adic square by the equation of E.
This does not make the block sound at small reference indices,
nor does it combine the eight branches into a single quartic.

## 6. Reproduction and limitation

Run python -B check.py in this directory. The exact rational tests
check finite multiples on E and E', the isogeny law on them,
the chosen dyadic classes, all-prime square reduced denominators
for finite divisible pairs, and the arithmetic margin. They
are not a proof of abc, BB, the rank computation, or the
asymptotic cutoff.

The unresolved step is still the literal rational input:
a local comparison of X with j/h, even to arbitrary fixed
precision at these reference primes, needs an additional
growth or all-depth integrality mechanism. The 5/18 counts are
not comparable to the current 11/45 literal-definition records.
