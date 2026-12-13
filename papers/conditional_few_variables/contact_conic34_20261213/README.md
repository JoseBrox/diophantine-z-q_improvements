# A 34-coordinate conic contact with complete integer direction

**Superseding result (13 December):** the [fixed-class elliptic deformation theorem](../../../docs/audits/joint_receiver34_continuation_20261213.md) proves that this candidate has actual noninteger rational solutions, under the retained packet and BB suppliers, arbitrarily close to every integer. The integer-direction proof below is retained, but this contact geometry is rejected as a definition. The proposed coupled repair is also excluded if it retains infinitely many strict prepared lifts and regular rational solution formulas; its preparation itself remains unproved. Do not treat the local or height gaps below as a sufficient list of repairs.

13 December 2026. **Partial construction, not a definition of the integers.**
Retain the twenty-coordinate scaled odd-label carrier of
[Center 35](../center35_20261212/README.md). Replace its three contact
coordinates and reciprocal register by three coordinates on a rational
conic with an attached reciprocal. The actual count is 34, including the
input. We prove that every integer has rational witnesses, the fixed
prime exclusions, and the ordinary comparison at one of the two kinds
of contacts. The other kind of ordinary contact and the global height
argument are not resolved. All suppliers are inherited from Center 35;
there is no new defining coefficient choice. This approach changes the
contact geometry, not the scaled center.

## 1. Literal rows

Use the thirteen rational carrier rows of Center 35 (six field rows and
the input square), with its W=2X+1, a=W^2, K=Q(rho), rho^2=2,
d=3-rho, theta=1+rho, b=2rho/theta, and Q=-Nm(D).

Keep the fixed positive gamma=7^10/(1+120*7^10), and the coefficient
conditions of Center 35, in particular ell=Lambda, chi=15 Theta_0,
mu=1/chi and the positive integer c congruent to 1 modulo 12. The
auxiliary prime conditions are those of Center 35; their global
exceptional-curve selection is NOT established for this new arrangement.
The following are literal rows in the three new contact coordinates
A,B,T, with y a linear abbreviation:

    y = chi T/gamma^2,
    BT = gamma^2 A^2,
    (A+y+ell)^2 - 4Ay = Q.

The first line defines an expression, not a row or a witness. Put S=gamma A.
Retain the four comparison/matrix coordinates R_g,V_g,G,Y_g, but
interchange the two comparison outputs from Center 35. With its original
J,K_c,M,N and correction

    Phi=mu A(B+T)+mu^3(1+Theta_0^2 Nm(E_c)+10c a^2),

the four rows are

    N R_g = K_c^2+2Phi,     M V_g = J^2+Phi,
    A G+B Y_g = R_g^2,      T G+A Y_g = V_g^2.

Use the original seven terminal coordinates and five terminal equations
with H=(A-S)^2-2R_g V_g+G Y_g. In particular
H(A^2-P'^2)=K'^2(A^2-Q'^2) for terminal witnesses; the primed
variables have the original meanings. Every row has degree at most two.
The ledger is 20+3+4+7=34 including input, with 13+2+4+5=24 rational
quadratic residuals. Clearing denominators and primitive contents
row by row and summing squares gives a quartic of exact degree four,
with coefficient 16 on X^4. All 34 coordinates occur. It is not
claimed to define Z.

## 2. Contact algebra and nonzero strata

With z=A-y, the second contact row is
z^2+2ell(A+y)+ell^2=Q, so the exact rational formulas are

    A=(Q-(z-ell)^2)/(4ell),
    y=(Q-(z+ell)^2)/(4ell),
    T=gamma^2 y/chi,    B=chi A^2/y       (y != 0).

In particular, when Q=q_0^2 is a nonzero square, the four marks
r_j=ell +/- q_0 and -ell +/- q_0 give

    [AB]=[chi Ay]=[chi product_j(z-r_j)].

Brackets denote rational squareclasses. The product identity includes
the square factor 1/(16ell^2). Each mark is simple when q_0 != 0,+/-ell.
There is no extra coordinate for z, y, or q_0.

We first exclude A=0 in any rational solution. If y=0 also then
Q=ell^2, which is impossible: in the nonzero carrier case this positive
square forces m odd and the allowed two torsion choices by Center 35
Carrier (6). Its source t(C) is a Lambda-adic unit under the same inert
prime hypotheses, so v_Lambda(Q)=4v_Lambda(W) cannot be 2. In the case
W=0, lambda!=0 the class of Q is -7; for lambda=0 one has Q=0 or -a^2.
Thus A=0 implies y!=0, T!=0 and B=0 by the reciprocal row. The first
matrix row gives R_g=0, contrary to K_c^2+2Phi>0. Indeed at A=0 the
remaining summand of Phi is strictly positive, since
Nm(E_c)=7 Nm(lambda)^2>=0, c>0 and mu>0. Consequently A,B,T,y are
nonzero at every solution. If lambda=0 the carrier gives all four
projections zero and Q<=0. The contact identity then implies Ay>0
because 4Ay=(A+y+ell)^2-Q>=0 and Ay!=0. Thus AB,AT>0, Phi>0,
and the first comparison is impossible. The other W=0 case is
excluded by the prime 5 lock below.

## 3. Fixed-prime locks and the comparison that survives

At any odd prime of odd v(AB), the terminal forces H to have even or
infinite order. The same inverse matrix as Center 35 gives the strict
bounds, including zero outputs,

    v(R_g)>s+e/4,    v(V_g)>s-e/4,
    s=v(A), e=v(B)-s.

The interchange of the two trace rows does not alter the common
weaker lower bound L=s-|e|/4 used in the fixed-prime arguments.
For a wrong carrier class at 3 or 5, Q has even order and nonsquare
leading unit. The new contact identity implies
v(4Ay)=2 min(v(A+y+ell),v(D)), which is even. Therefore odd v(chi)
forces odd v(AB). The entire common criterion of
[Center 35 Locks](../center35_20261212/locks.md) applies with the two
output names exchanged: its two comparison right sides are still
J^2+Phi and K_c^2+2Phi. The same h, integral leading directions,
exclusion of simultaneous cancellation, and strict common L bound
are valid, including W=0, lambda!=0. Thus the original two forbidden
torsion classes and the even center label are excluded. All surviving
Q are nonzero squares, W!=0, m odd and tau=O or (0,0).

At the fixed split auxiliary primes and Lambda the original auxiliary
proofs likewise need only the reciprocal, common L bound and carrier
profiles. They force v(AB) even at every depth. Their assumptions on
gamma, mu, the correction and reduction orders are unchanged.
Since v(chi) is odd there, the sum of the four primary orders is
odd in every primitive projective frame. The source
F=q_0/ell=W^2/(ell t(C)) has odd order at Lambda. Hence the four marks
are distinct and none is zero or an identically vanishing contact.

At an ordinary good prime, with A a unit and y of positive odd order
d_0, the reciprocal has e=-d_0 and the contact summand of Phi has
order -d_0. If the carrier and W satisfy the ordinary integral-slot
conditions of Center 35 Carrier (10), the remaining correction is
integral, so both comparison rows force the two matched polar pairs
by exactly its argument. Thus W congruent to the fixed signed label
n modulo p. This includes every isolated simple hit of a y-mark
(-ell +/- q_0) with W,F units and away from the simultaneous carrier
incidences excluded in that proof.

At an isolated simple hit of an A-mark (ell +/- q_0) instead one has
s=1, v(B)=2, v(T)=0 and e=1. The output bounds become

    v(R_g)>=2,    v(V_g)>=1.

The contact summand has order +1, not -1. The extra correction in
Phi generally has order zero. Thus both trace squares can cancel
that correction with regular denominators. Even if the correction
were divisible by A, the weak output V_g of order 1 permits the
regular endpoint for a marker of order 1. The original pole-counting
implication cannot be asserted here. The exact checker supplies a
local algebraic regular-probe example; it is not an example of
actual elliptic labels or a complete false input.

## 4. Every integer has a rational lift

Fix any X in Z, take W=2X+1, C=[W]R_ell, tau=O, and set the central
field coordinates exactly as in Center 35. This fixes nonzero Q=q_0^2,
q_0 and all four distinct nonzero marks. No extra rational witness
is required for these choices. Retain the original integer reference
and moving labels H=[h]R_1, U=[i]R_1, V_mov=[i-W]R_1, with no torsion.

Choose a y-mark r_* as pivot, and put

    a_* = 7/(chi product_{j != *}(r_*-r_j)),
    c_j = a_* /(r_*-r_j),       (j != *).

Apply the [ordered packet](../sextic26_20261212/packet.md) (Sun v5
Proposition 10.2 with the two-slot Frobenius prescription) to the
three distinct rational shifts after common square dilation. It is
a finite-position supplier, not restricted to five positions.
Obtain three distinct primes p_j=N_0+c_j w_0^2, p_j=1 mod 8 and
p_j=3 mod 7, with the six odd annihilators pairwise coprime and
smaller than every selected prime. They avoid 2 and 7. As usual
exclude the fixed support and the support of the fixed nonzero
center data, differences of the marks and the nonzero rational
correction 1+Theta_0^2 Nm(E_c)+10c a^2. The square parameter can
have arbitrary prescribed divisibility at 2 and 7 and N_0/w_0^2
arbitrarily large positive. Put

    z=r_*+a_* w_0^2/N_0.

Then z-r_j=(r_*-r_j)p_j/N_0 for j != *, and exact multiplication
gives

    chi product_j(z-r_j) = 7 product_{j != *} p_j * w_0^2/N_0^4.

Set A,y,B,T by Section 2. None vanishes for sufficiently deep
preparation; the contact class j_0=7 product_j p_j is positive,
squarefree, and 7 mod 8. At 2,7,infinity, z tends to r_*,
A to a nonzero finite limit, y and T to zero, B to infinity.
At all selected primes the three unchosen differences are units.
The two A-marks give s=1,e=1 and the one other y-mark gives s=0,e=-1.

For each selected prime use the original two matched signed-root
preparation [Center 35 Selected](../center35_20261212/selected.md).
Choose h so 2h+1 and 2h-1 are annihilated in complementary slots,
and choose i congruent to W h+(W-1)/2 to the full required
annihilator and prime-power precision. Write e_o,e_r for the
actual positive depths of the f,u and g,v pairs respectively.
They can have unequal initial depths. By the extra congruence
2h-1=p mod p^2 at the A-marks make e_r>=2 while e_o>=1.
At the other y-mark use 2h+1=p mod p^2 instead so e_o>=2,
e_r>=1. These congruences are independent of all annihilators.
The exact formal logarithm argument in the selected-place proof
then gives J,K_c integral and v(M)=-e_o, v(N)=-e_r.
In particular both denominators are nonzero.

At the A-marks Phi is a unit, by the excluded support of its
fixed correction and the positive order of the contact summand.
Therefore v(R_g)>=e_r>=2 and v(V_g)>=e_o>=1 (allowing cancellation).
The inverse matrix has determinant of order 2, and gives
v(G)>=2, v(Y_g)>=1. Thus the leading term of H is (A-S)^2 of
order 2: both RV and GY have order at least 3. It is a nonzero
local square. No simultaneous improvement of the two integral
errors to positive order is required for this lift.

At the remaining y-mark Phi has order -1, so v(R_g)=e_r-1>=0
and v(V_g)=e_o-1>=1. The inverse matrix has unit determinant;
G,Y_g are integral and one is divisible by p. Again H has
leading term (A-S)^2, now a square unit.

The prepared places 2,7,infinity follow from
[Center 35 Prepared](../center35_20261212/prepared.md) by
interchanging B,T, R_g,V_g and G,Y_g. The first comparison of
that proof is now M V_g=J^2+Phi and the second is N R_g=K_c^2+2Phi.
The reciprocal matrix and the score are invariant under this
simultaneous exchange. At the pivot T->0, B->infinity, A stays
nonzero, and the dominant contact term is mu AB. Thus the
asymptotics in that proof apply literally with the exchanged
symbols. In particular at 2 the dominant score is
-AB V_g^4/(A^2-S^2)^2, a nonzero square since -AB is square.
At 7 and infinity use the quantity T R_g^2/(A V_g^2).
The original simple zero of N and the nonzero choice of M
give the real limit gamma and the 7-adic interval
4<v_7(T R_g^2/(A V_g^2))<2v_7(gamma)-4, respectively.
The denominator choice and finite approximation do not depend
on the number of selected primes. The three primes all equal
3 mod 7, so the class at 7 is the same as in the five-position
proof. All the finite progressions are compatible; meet the
real boxes last using the same two-circle density argument.
Consequently H is positive and a nonzero square at 2 and
at every prime dividing j_0.

Finally the unchanged exact norm identity

    (A-S)^2 H = ((A-S)^2-R_g V_g)^2
                  -AB (Y_g+S G/B)^2

supplies the reciprocal square conditions for the positive
squarefree class of H. In particular at a prime of odd order
of H outside j_0 a nonsquare unit class of AB is impossible
by the valuation of a nonzero quadratic norm. Hence the two
squarefree classes satisfy Bhargava--Burungale v2 Theorem 2.3
(positive, coprime, j_0=7 mod 8, k_0=1 mod 8, mutual residue
conditions). The seven original terminal witnesses are given
by that theorem and Center 35 section 4, with the square-score
case handled by zero parameters. This proves the full integer
direction, including X=0, under the retained packet and BB
suppliers. It requires no new Vojta estimate.

## 5. The precise remaining width obstruction

The four primary lines in the plane [z/ell:F:1] are
x +/- F +/- G=0. Together with the source lines F=0 and G=0
their total degree is six. Before resolution, 2K_P2+D=0,
whereas the eight-line arrangement used in Center 35 gives
a positive hyperplane contribution. Blowing up the triple
points with reduced full boundary does not create a positive
pullback hyperplane coefficient: the contribution at each
such blowup is (3-3)E=0. Other exceptional-divisor terms need
separate analysis. This does not prove a general impossibility
for the four-mark arrangement, but the prior twice-truncated
height inequality cannot simply be copied. Even the local
implication at the A-marks is missing, as explained in Section 3.

A possible *coupled* variant illustrates the local repair.
Temporarily use only the correction Psi=mu A(B+T) at ordinary
places and retain the same matrix and score. Use

    N R_g = K_c^2+2Psi,
    M R_g + A V_g = J^2+Psi.

At a simple A-mark the marker has order 1 and both R_g and
A V_g have order at least 2. Thus each denominator must be
polar; the extra term A V_g cannot cancel the odd-order
marker or the even-order error square. In detail the second
right side minus A V_g has order min(2v(J),1), and the
first right side has order min(2v(K_c),1). The common
v(R_g)>=2 gives each projection order strictly greater than
its denominator order (if the projection order j were <=m,
the output order would be <=min(j,1-j)<=0). The standard
four-pole counting and rho-weighted denominator then yield
the matched pairs. At the other y-mark Psi has order -1,
R_g>=0 and A V_g>=1; the same reasoning works.
This is a genuine two-row joint local pressure identity
without a standalone reciprocal-free matrix. It is NOT a
complete modified construction: the missing fixed-place
correction, exact zero guard, and rational integer
preparation of its new second row (including cancellation
to the needed precision after division by A) must be solved.
In particular one cannot use the integer proof of Section 4
for this variant without a new argument. Nor does it fix
the critical four-mark global height budget.

## Reproduction and status

Run python -B scripts/check_contact_conic34.py with SymPy 1.14.
The exact checks cover contact parametrization and class identity,
norm identity, literal polynomial ledger and a nondefining
coefficient fixture, and illustrative selected-place matrix
profiles with the actual contact formulas. The checker also
illustrates the unresolved A-mark regular-probe endpoint.
Its finite tests are not full elliptic or global defining
witnesses. The integer-direction proof uses the inherited
arithmetic suppliers and their preparation lemmas; independent
review of this new transfer is pending. No new defining
coefficient selection has been performed. The record remains 35.
