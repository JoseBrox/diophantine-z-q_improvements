# Joint receiver continuation: global failure of the conic, a four-register norm gate, and a one-slot rotation obstruction

13 December 2026. **No 34-variable definition is established.** Retain
the scaled twenty-coordinate center of
[Center 35](../../papers/conditional_few_variables/center35_20261212/README.md).
The [four-mark conic candidate](../../papers/conditional_few_variables/contact_conic34_20261213/README.md)
has the full integer direction, but also has actual noninteger rational
solutions. This note supersedes its proposed completion by local repairs.
The obstruction is global and applies under the same ordered-packet and
Bhargava--Burungale (BB) rational-point inputs as its integer direction.
We then give a different exact four-register matrix gate and a restriction
on six-witness norm rotations. Neither supplies a new defining record.

## 1. Global false positives on the four-mark conic

### The fixed-class elliptic fibers

Use the contact rows and abbreviations from the conic candidate:
BT=gamma^2 A^2, y=chi T/gamma^2 and
(A+y+ell)^2-4Ay=Q. Fix a genuine center C, with nonzero source c such
that Q=c^2 W^4 (c=1/t(C) in Center 35), and fix the two genuine
reference/moving point roles. At a true integer W=m these are the
usual roles with center label m (m is odd and nonzero). Throughout
this proof those three point choices remain fixed; W may vary.

The carrier continues to satisfy its rows for all W!=0, by setting
a=W^2, scaling D,E_c,s,t,L in proportion to W^2 and lambda,f,g,Z in
proportion to W. The fixed chord difference remains phi C. This
is the same scaling used in the reciprocal-rigidity note.

Suppose A,y,B,T are nonzero and fix beta=A/y. Then

    (beta-1)^2 y^2+2ell(beta+1)y+ell^2=c^2 W^4,
    AB=chi beta A^2.

In particular the tested squareclass is fixed along this fiber. For
beta != 0,1 set a_beta=(beta-1)c, b_beta=4ell^2 beta and

    d_beta=(beta-1)^2 y+ell(beta+1).

The exact equation and inverse are

    d_beta^2=a_beta^2 W^4+b_beta,
    y=(d_beta-ell(beta+1))/(beta-1)^2, A=beta y,
    B=chi beta A, T=gamma^2 y/chi.

The smooth quartic has rational points at infinity. It is birational
to the elliptic curve

    E_beta: Y_e^2=X_e^3-4 a_beta^2 b_beta X_e,

by X_e=2a_beta(d_beta+a_beta W^2), Y_e=2a_beta W X_e.
The inverse is W=Y_e/(2a_beta X_e),
d_beta=X_e/(2a_beta)-a_beta W^2. The exceptional x-coordinate zero
is avoided at every finite quartic point since b_beta != 0.
The new y-coordinate is nonzero at W=m!=0.

### Uniformly finitely many torsion exceptions

For fixed m,c,ell nonzero, at most 1300 rational beta != 0,1 can
give a torsion point on E_beta at W=m, independently of the sign
choice of d_beta. Indeed let k be a fourth root of
16a_beta^2 ell^2 beta over an algebraic closure. Scaling
X_e=k^2 x_e, Y_e=k^3 y_e identifies E_beta with the fixed
E_0: y_e^2=x_e^3-x_e. Mazur's rational torsion theorem bounds
the order of a rational torsion point on E_beta by 12. Its image
lies among the at most sum_{n=1}^{12} n^2=650 points on E_0
of orders at most 12 (this is an overcount). Here x_e and y_e
are nonzero. For each such image point the equality

    m^4 = ell^2 beta/(c^2(beta-1)^2) * (y_e/x_e)^4

has at most two values of beta. This proves the bound, without
specialization, generic rank, or conjectural elliptic rank claims.
The constant is not optimized.

### The noninteger rational lifts

For every integer input X=(m-1)/2 the conic integer-direction proof
has infinitely many distinct prepared z=A-y, approaching its
chosen y-pivot. This follows from the arbitrary lower bound on
N_0/w_0^2 in the three-position supplier, with z != pivot. The
function beta=A/y in z is nonconstant for fixed q_0=c m^2 and
ell (both nonzero, q_0 != +/-ell). Thus there are infinitely
many prepared beta. The prepared choices have AB>0 and
[AB]=[j_0], with j_0 positive squarefree and 7 mod 8.
They have the strict conditions H>0 and H a nonzero local
square at 2 and all primes of j_0. The comparison denominators
and matrix determinant are nonzero.

Discard beta=1 and the at most 1300 torsion exceptions. Fix a
remaining prepared beta and one actual set of reference and moving
integer labels from that prepared witness. Let P_e be the rational
nontorsion point on E_beta at W=m.

The group E_beta(R) times the finitely many E_beta(Q_p) for p=2
or p|j_0 is compact. In this product nonzero multiples of a
nontorsion rational point approach the identity simultaneously:
for example use accumulation and differences of distinct terms
of its cyclic sequence. Equivalently every identity neighborhood
contains a positive multiple and arbitrarily many such multiples.
Consequently rational points P_e+[k]P_e, k!=0, can be chosen
arbitrarily close to P_e in every specified completion, and with
W different from m. Indeed W is a nonconstant rational function
on the elliptic curve, and any fixed W has only finitely many
preimages. Choose the real neighborhood so that |W-m|<1.
Then W!=m is not an odd integer, and X=(W-1)/2 is not integral.

The rational inverse above yields the contact coordinates for
these W. Keep the three point roles fixed and scale the carrier
as already specified. In the actual conic candidate both
comparison outputs are rational functions of this public data
(divide the two right sides by their nonzero trace denominators)
and G,Y_g are then given by the inverse matrix. All these
operations are regular at the prepared witness. The same holds
for any alternative comparison for which a rational solution
formula is regular there. Taking sufficiently small
neighborhoods preserves every required nonvanishing, H>0 and
the local square conditions. The squareclass of AB stays [j_0]
EXACTLY, not just at a prescribed finite set of primes.

The unchanged norm identity gives the reciprocal condition at
every new prime of k_0=sqf(H): outside j_0, a nonsquare unit class
of AB would give only even orders of the nonzero norm. Thus
k_0>0, k_0=1 mod 8, coprime to j_0, and the two classes satisfy
the mutual residue hypotheses of BB v2 Theorem 2.3. If k_0=1
use zero BB parameters; otherwise use the two BB points as in
Center 35 section 4. This yields actual rational terminal
witnesses, not merely points in all completions. All twenty-four
quadratic rows of the original conic candidate hold for the
resulting rational noninteger inputs.

The argument gives infinitely many such inputs arbitrarily close
to each integer in the real topology, and close at the finitely
many prepared primes. No Vojta or height estimate is used.
The conic's original fixed-prime lock proofs do not prevent this:
their hypotheses and restrictions are satisfied by the deformed
rational tuples automatically. The same argument applies to
modified comparison rows with the unchanged contact and norm
terminal if they admit infinitely many prepared contact choices
at an integer and regular rational solution formulas there.
We have NOT proved that the proposed coupled rows have this
integer preparation; the statement about them is conditional
on that precise property. It is therefore not useful to try
to repair the local comparisons of this conic using the same
integer preparation and rational-solution mechanism.

### A broader four-mark cap

For fixed genuine carrier data and W, a contact with exactly
three coordinates A,B,T, reciprocal row BT=gamma^2 A^2 and
one other quadric lies on the projective quadric cone
BT=gamma^2 A^2 in P^3 (homogenizing with a fourth coordinate).
The proof ratio B/A is the degree-one parameter of the cone's
ruling conic. On the smooth normalization of any contact curve
not a ruling, its degree is at most two: a general ruling line
meets the second quadric in at most two points counted with
multiplicity. The class AB is the class B/A. All its odd
divisors on the normalization are supported on the two fibers
over zero and infinity, so there are at most four geometric
odd marks, including marks above the cone vertex by the
normalization of the ruling map. On a ruling the ratio is
constant. This is a geometric cap for these two-row contact
systems, not for arbitrary three-slot contacts with coupled
matrix constraints. It accounts for the critical four-mark
height budget even without invoking the particular conic's
global obstruction.

## 2. A new four-register norm gate with two square-products

The reciprocal-matrix rigidity theorem used the same A on the
two diagonal entries and S=gamma A. A different construction
escapes that hypothesis. Take two public affine expressions
L_d,L_o, and coefficients A,P,B,T satisfying

    AP=L_d^2,    BT=L_o^2.

Assume AB!=0, L_d^2!=L_o^2 and L_d L_o!=0. T may be an affine
expression rather than a slot, so the two displayed rows can
in principle be imposed with three contact coordinates A,P,B.
The four comparison coordinates are R_g,V_g,G,Y_g, with
two matrix rows and the score

    A G+B Y_g=R_g^2,   T G+P Y_g=V_g^2,
    H=(L_d-L_o)^2-2R_g V_g+G Y_g.

The exact identity is

    (L_d-L_o)^2 H
      = ((L_d-L_o)^2-R_g V_g)^2
        -AT (G+(L_d L_o/(AT))Y_g)^2.

To see it expand the product of the matrix right sides and use
AP+BT-(L_d-L_o)^2=2L_d L_o and (AT)(BP)=L_d^2 L_o^2.
The class AT is the class AB because T/B=(L_o/B)^2.
Thus the old seven-witness terminal supplies exactly the
same reciprocal square condition if the score has the required
positive and local-square preparation. No hidden square-root
register is used in the displayed score.

At an ordinary odd prime where L_d,L_o,L_d-L_o,L_d+L_o are
units, put s=v(A), b=v(B), r=v(R_g), v'=v(V_g). Suppose
v(AB)=s+b is odd. The inverse matrix has unit determinant and

    v(GY_g)=min(4r-s-b,4v'+s+b)

when at least one output is nonzero. Indeed the two numerators'
competing terms have opposite parities and the same threshold
2(r-v')<s+b. If the smaller expression is negative it is odd
and strictly below both 0 and r+v'. The terminal would give an
odd score order, impossible. Including zero outputs (infinite
valuation), we therefore have

    r>(s+b)/4,    v'>-(s+b)/4.

Use the original trace denominators and errors, with marker

    Phi=mu(AB+PT)+integral correction,
    M_trace R_g=J^2+Phi,   N_trace V_g=K_c^2+eta Phi.

Here mu,eta are units at the ordinary place. Since v(AB)=s+b
and v(PT)=-(s+b) are distinct odd orders, Phi has exact order
-|s+b|. Both comparisons now satisfy the original all-odd-depth
pole-matching proof (Center 35 Carrier (10)) whenever its carrier
integrality and slot-exclusion hypotheses hold. In particular
this is a four-coordinate matrix with genuine two-output
pressure, not a local endpoint estimate. Its comparison and
matrix outputs are rationally solvable once the contact and
carrier data are fixed. The determinant and norm identity
also give the usual final BB lift if the score is prepared.
This new local theorem by itself does not construct the required
contacts, fixed-prime locks, or archimedean/dyadic preparation.

There is a variant in which the public squares L_d^2 and L_o^2
are Q_0=-Nm(D) and gamma^2 Q_1=-gamma^2 Nm(D-a), with positive
proof roots q_0,q_1 on the surviving odd-label branches. Since
D(D-a)=E_c^2 and Nm(E_c)>0, q_0 q_1=Nm(E_c), and the quadratic
score baseline is Q_0+gamma^2 Q_1-2gamma Nm(E_c).
The norm identity and ordinary unit-pressure proof remain
literal quadrics on this branch without adding q_0,q_1 slots.
This variant is NOT a zero-branch or wrong-squareclass proof.
Both of these square-product constructions require a different
contact arrangement from Center 35.

### Why the immediate affine contact completion fails

Suppose T=c_A A+c_P P+c_B B+c_0, with fixed coefficients, and
all three c_A,c_P,c_B are nonzero. At good primes where these
coefficients and L_d,L_o are units and c_0 integral, the affine
relation forces s+b even. In fact P has order -s and T has
order -b. If either s or b is nonzero, the least order in its
pair of reciprocal terms is uniquely -|s| or -|b|. In the
linear relation cancellation requires |s|=|b|; if only one
is nonzero there is a unique lowest term. Therefore no odd
class at any such good unit prime. This proof includes all
depths, not just simple contacts.

If one of the three coefficients is zero and the other
coefficients needed to solve the relation are nonzero,
the fixed-carrier contact is rational, but has at most two
geometric odd marks. For c_B=0 parametrize by A:
[AB]=[AT]=[c_A A^2+c_0 A+c_P L_d^2]. For c_A=0 parametrize
by B and use [AB]=[BP] with
BP=(L_o^2-c_B B^2-c_0 B)/c_P. For c_P=0 similarly
AB=(L_o^2-c_B B^2-c_0 B)/c_A. Each polynomial has degree
at most two, counting infinity when degree is odd. Further
degeneracies either fix a contact coordinate, leave only one
free reciprocal with at most two marks, or fail to give the
intended contact curve.

So this is a constructive local gate escaping the previous
standalone reciprocal rigidity, but its simple affine
completion has insufficient moving odd support. Odd primes
over nonunit L_d or L_o need a different source-supply and
valuation argument. Another possible escape is T affine in
comparison outputs, with a genuinely coupled system and a
rational-lifting proof. Neither is established here.

## 3. A one-slot norm-rotation obstruction beyond the linear pencils

The aligned BB terminal can be written, using r=A/B, as

    Bp'=Ap, Bq'=Aq,
    W_t^2-pp'=H, U^2-V^2=pp', V^2-H=qq'.

This is the width-neutral seven-slot aligned Pythagorean
terminal from the earlier audits. The matrix already supplies
a rational norm point for H. One natural six-slot plan retains
U,V,W_t,p,p', then uses a new single coordinate t for arbitrary
norm rotation of the missing pair q,q'. The following theorem
excludes exact rational recoding of this kind, even allowing
inhomogeneous quadrics and all the earlier public coordinates
as affine coefficients. It is not a general six-slot lower
bound.

Let F be the characteristic-zero function field of the
public data; assume r,H nonzero and r is not a rational
constant times a square in F. This holds for the original
six-mark contact at its generic slice, since r has simple
odd divisors, even after extending the constant field.
We require all equations to have total degree at most two
in the actual complete list, public and existential together;
in particular coefficients of products of two new variables
are fixed rational constants. Any matrix-derived norm point
already rational in F is allowed. Introduce no independent
finite extension of F for free.

Keep exactly the five indicated terminal coordinates and their
three displayed rows, and let t be a rational function on
the full aligned surface. Require that t and the retained
data recover the omitted norm pair generically by rational
formulas. We show no list of quadratic rows can realize that
recoding. This includes use of a rational rotation parameter
or a square-root generator instead of q'.

After elimination of p', the retained-coordinate base has
projective model X in P^4_F with coordinates [U:V:W_t:p:Z]:

    W_t^2-rp^2=H Z^2,   U^2-V^2=rp^2.

This is a geometrically integral normal complete intersection
of two quadrics, of degree four. For clarity, over an
algebraic closure the affine conic in W_t,p is integral, and
over its generic point (p!=0) the U,V equation is a split
hyperbola. The loci p=0 and Z=0 in the projective equations
have dimension one, so there is no additional surface
component. The generic scheme is reduced by the row ranks.
The Jacobian shows that the singular locus consists of just
four points: W_t=p=Z=0, U=+/-V, or U=V=p=0,
W_t=+/-sqrt(H) Z. The complete intersection is thus normal
by Serre's criterion. In particular F is relatively
algebraically closed in F(X).

The missing norm pair is precisely the nontrivial quadratic
extension F(X)(sqrt((V^2-H)/r)). Its branch divisor on X
has four distinct geometric prime curves, given by

    V=+/-sqrt(H) Z,   U=+/-W_t,

with both signs independent. Each is a nonsingular plane
conic of degree two (the remaining equation is
W_t^2-r p^2=H Z^2). Each occurs to multiplicity one in the
zero divisor of V^2-H Z^2, as is seen on the open with
Z,p,U nonzero and varying V. The poles of the affine
expression occur with even multiplicity. These are four
geometric odd divisors, of total hyperplane degree eight.

A single generator t that recovers the missing pair must
generate this same quadratic field. A nontrivial polynomial
equation of total degree at most two for it has the form

    a t^2+b t+c=0,

where a is a nonzero fixed rational constant, b is affine,
and c is quadratic in the retained and public data. A linear
equation with nonzero coefficient cannot generate the field.
If all proposed equations are identities in t, they do not
recover this algebraic norm pair as an exact chart. For a
quadratic generator its discriminant D=b^2-4ac has degree at
most two in the full list and must have the squareclass
of (V^2-H)/r in F(X).

After substituting p'=r p and homogenizing in the retained
coordinates and Z, D gives a section of O_X(2). It is nonzero
because its squareclass is nontrivial. The odd divisors of
that section include all four geometric conics just
identified, since homogenizing changes orders by even
multiplicities. Their degrees already exhaust
deg O_X(2)=2 deg X=8. Consequently each has multiplicity
one and there are no other zeros, including at infinity.
The ratio of D to V^2-H Z^2 has zero divisor on the normal
proper integral X, hence is a nonzero constant f in F.
This reasoning over the geometric field descends to F
by geometric integrality.

The homogeneous quadratic difference
D-f(V^2-H Z^2) is in the ideal of the two defining quadrics.
It is an F-linear combination of them, since they are a
complete intersection of degree two. Compare coefficients
of U^2 and V^2. Their sum is exactly f. Both coefficients
of D are fixed rationals by the total degree requirement;
the substitution p'=rp cannot alter either coefficient.
Thus f is a nonzero rational constant. Equality of the
two squareclasses would now require f r square in F(X),
hence in F by geometric integrality. This contradicts
the assumed nonconstant squareclass of r.

This proves the restriction without making any fixed-norm
specialization or assuming that a linear pencil preserves
a prescribed zero-score section. It also permits any known
rational norm point in the public data. It does NOT rule
out a quotient that abandons recovery of the missing pair,
a different selection of retained coordinates, a new
surface, or a six-slot receiver with a distinct arithmetic
realization theorem. In particular it does not prove a
general lower bound on terminal width.

## 4. Verification, scope and next directions

The previous conic receipt (934 monomials, 327-bit height
for its nondefining fixture, 60 selected matrix profiles,
regular-probe example at 233, fixed-norm obstruction at 17)
was independently replayed using sparse coefficient
convolution, SymPy 1.14 and exact rational arithmetic.
It agrees with the recorded receipt. This does not certify
a defining polynomial, and the new global counterexample
shows why it cannot.

Run python -B scripts/check_joint34_continuation.py.
The new replay verifies the quartic-to-elliptic identities,
an exact fixed-ratio deformation W=1 to W=-35201/12352
on a genuine-center illustrative contact (not a prepared
full witness), the two-product norm identity, 5832 exact
local matrix profiles including 4416 bad-pressure odd
scores, and the four rotation branch conics and coefficient
identity. The torsion bound, global weak approximation
and divisor-degree arguments are proofs on paper. The
finite examples do not test trace comparison or a
complete defining projection. Independent review of
the new arguments remains pending.

External inputs: Mazur, *Modular curves and the Eisenstein
ideal*, Publ. Math. IHES 47 (1977), and the rational-torsion
classification as in Silverman, *The Arithmetic of Elliptic
Curves*, second edition, VIII.7.5; the retained
[Bhargava--Burungale v2 Theorem 2.3](https://arxiv.org/html/2611.16130v2#S2)
and the [ordered packet](../../papers/conditional_few_variables/sextic26_20261212/packet.md).
The new obstruction does not require the Alpoge hypotheses.
The records under the full Alpoge regime remain 35 quartic,
25 sextic and 11 unrestricted. No new defining coefficient
specialization has been evaluated.

The immediate work should no longer try to finish the
four-mark conic using the same open local preparation.
A genuinely coupled 34-coordinate system must evade
the fixed-class rational deformation (e.g. have a
different contact geometry with a sufficiently constrained
fixed-class fiber), and a six-slot terminal must avoid
the one-slot exact rotation chart above. The scaled
twenty-coordinate center is retained as requested.
