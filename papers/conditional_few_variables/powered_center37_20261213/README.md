# A 37-variable quartic using only surface Vojta

**Theorem (conditional on Alpöge's, 13 December 2026).** Retain the ordered
five-prime packet and rational terminal inputs of the
[alternate centered carrier](../alternate_carrier_20261213/README.md),
in particular the Sun v5 Proposition 10.2 packet as specified there and
Bhargava–Burungale v2. Fixed-field truncated Vojta in dimension at most
two suffices for a polynomial of exact degree four in **37 rational
variables including the input** defining the integers in the rationals.

This is a distinct dimension/width tradeoff, not an improvement over
35 without a dimension restriction. It uses no Vojta on products of
surfaces, moving threefolds, or finite covers of parameter spaces.
The defining numerical coefficients have not been evaluated. The proof also gives a terminating coefficient prescription relative
to the explicit fixed-field Vojta assumptions, as detailed in Section 6.
No numerical threshold for the conjectural inequalities is evaluated.

## 1. Polynomial and nondegenerate carrier

Use the 35-variable polynomial of
[Alternate carrier, Transfer §1](../alternate_carrier_20261213/transfer.md#1-literal-rows-and-the-degenerate-fiber),
with W=X, including all its matrix, comparison and seven terminal
coordinates and the linear correction mu W. Add two rational scalar
coordinates Q and F. Replace its first contact equation and choose
the contact scale ell=1:
\[
 Q=\operatorname{Nm}D,\quad \Lambda F=Q^2,\quad
 4AP=1-F^2,\quad BN_3=\kappa_B N_1N_2,\qquad
 N_i=\alpha_i A+P/\alpha_i+1,\quad(\alpha_1,\alpha_2,\alpha_3)=(1,3,7).
\]
Here Lambda is a large inert prime to be chosen. These are four
quadrics in place of two. In particular the norm is computed from the
two existing rational components of D, not from an extra point.

Retain theta=-1, the alternate curve and its rank-one generator.
The reference/moving field rows recover the actual points and the
free nonzero integer label m when W lambda is nonzero. We denote the
signed label used in the ordinary comparison by n=+m or -m,
with the sign fixed throughout a tuple. Denote the scalar source
t(C) of [Deck §6](../alternate_carrier_20261213/gamma_minus_deck_20261212.md#6-the-four-source-functions)
by t_c, to distinguish it from the stored moving field coordinate t.
The identities are
\[
 Q=W^4/t_c^2,\qquad F=W^8/(\Lambda t_c^4).
 \tag{1}
\]
The four branches given by center-label parity and torsion have the
same reduced zero and pole divisor pattern as in the alternate
transfer. In particular Q>0 and F>0 at nonzero inputs.

Set
\[
 \chi=q/\Lambda,\quad \kappa_B=7\chi/3,\quad
 \mu=(q\Lambda)^{-1},\quad
 \gamma=7^{10}/(1+120\cdot7^{10}),
\]
where q is a single auxiliary split prime specified below. Retain the
alternate correction Phi=mu A(B+T_g)+mu^3 a^2+C_0 in the two comparison
rows, with the additional term mu W in the second row, and eta=2.
Tune C_0 at the zero witness
\[
 A_0=1,\quad P_0=1/4,\quad
 B_0=\kappa_B c_1c_2/c_3,\quad
 c_i=\alpha_i+1+1/(4\alpha_i),\quad
 T_{g,0}=\gamma^2/B_0,\quad C_0=-\mu(B_0+T_{g,0}).
\]
At W=0 set all the field entries, a,Q,F and the four matrix outputs
R_g,V_g,G,Y_g equal to zero. Set the first four terminal entries
P',Q',p',q' to zero and the remaining three to 1-gamma. This gives
a rational zero of all the equations. Conversely lambda=0 gives
D=0 or D=a, all four linear comparison signals zero, and hence
Phi=0 and mu W=0 by the two comparison rows, as in the alternate
transfer. Thus nonzero input requires the genuine carrier.

In the nonzero case the valuation of F at Lambda is odd, by (1).
Choose Lambda off the fixed supports of 1 and the nonzero collision
values (+/-)(alpha_i-alpha_j)/(alpha_i+alpha_j). The six roots
r_{i,+/-}=(-1+/-F)/(2 alpha_i) are consequently distinct and
nonzero. A,P are nonzero since F^2 is not 1. The matrix equation
BT_g=gamma^2 A^2 implies B is nonzero, and the contact equations
and distinct roots imply all N_i are nonzero (if one vanishes,
another must vanish). This justifies using every nonzero
squareclass and parity identity of the old local argument.

The polynomial is the sum of the squares of the 27 quadratic
residuals, split in the ordered basis 1,rho where applicable,
cleared separately of denominators and primitive content. It has
37 used rational coordinates. The input-square row a-X^2 is the
only row quadratic in X, so its fourth-power coefficient is one.

## 2. A fixed surface and two kinds of boundary

Use the fixed arrangement of [Center 35, Mass §3](../center35_20261212/mass.md#3-the-first-vojta-calls)
in the projective plane with coordinates [x:F:G_0]; our affine point
is [A:F:1]. Put
\[
 \delta=\prod_{i=1}^{3}(1+2\alpha_i x+F)(1+2\alpha_i x-F).
\]
The eight marked lines are the six primary lines in this product
and the lines F=0 and G_0=0. Blow up the five triple points:
P_+=(0,1), P_-=(0,-1), and Q_i=(-1/(2 alpha_i),0).
Mark the three exceptional divisors over Q_i and the strict
transforms of all eight lines, but not the two exceptional
divisors over P_+,P_-. Blow up the three intersections of each of
the latter exceptional divisors with the corresponding strict
primary directions. Include the six new exceptional divisors
in the reduced marked boundary D_s. Write E_0 for their sum,
H_pl for the pullback of a line, and L_x for the pullback of the
strict transform of x=0 on the first blowup. The boundary has
simple normal crossings, and the canonical-divisor calculation is
\[
 2K+D_s=H_{\rm pl}+L_x+2E_0.                         \tag{2}
\]
Indeed before the last six blowups 2K+D is 2H_pl-E_+-E_-;
each last blowup has one marked component through its center and
the new exceptional divisor is marked, contributing twice that
divisor to 2K+D. All rational points considered avoid the
supports of these effective extra classes, since A,F,delta are
nonzero.

Write H_s=h([A:F:1]) and H=h(F)<=H_s. All ample heights on this
fixed blowup are O(H_s+1) on its affine open off the centers,
by the fixed projective-coordinate formulas. Twice truncated
Vojta on the surface, followed by subtraction of h_{D_s},
therefore gives
\[
 H_s+h_{L_x}+2h_{E_0}
 \le \sum_{p:\,v_p(D_s)=1}\log p+\epsilon H_s+C_\epsilon .
 \tag{3}
\]
This uses 2 min(j,1)-j<=0 for j>=2 and equality to one for j=1,
and the lower bounds for local heights of effective divisors at
the omitted fixed places. It is an inequality at rational points
of a single fixed surface, away from a fixed proper closed set.
All heights are ordinary absolute logarithmic heights, with
bounded changes of metrics absorbed in constants.

The simple marked hits over E_0 cost at most h_{E_0}+O(1).
Every other simple hit is either a source marker (strict F=0
or G_0=0, or an exceptional divisor over Q_i), in which case
the order of the affine source F is +1 or -1, or an isolated
ordinary primary with x,F,G_0 units in the affine reduction
and outside the triple points. The last six blowups ensure this
even for points reducing to P_+ or P_- in the original plane.
At a prime other than Lambda, the order of F is even by (1);
hence there is no simple source hit there.

## 3. Exclusion of the entire surface exceptional set at one prime

Take the exceptional set in (3) and any omitted proper algebraic
loci of the fixed height comparisons. Push them down to the
plane. This is a fixed finite collection of proper closed sets
before the choice of q and Lambda. Discard components contained
in the excluded lines and include their isolated intersections
where relevant. Apply the leading-unit construction of
[Center 35, Split §1](../center35_20261212/split.md#1-leading-coefficients-on-the-curves)
to these closed sets, with the plane functions delta and F/G_0.
It produces a fixed finite Galois field L and a finite bad support
such that for every sufficiently good q splitting completely
in L and every surviving point of the closed sets,
\[
 v_q(\delta)\ \hbox{odd},\quad v_q(F)\ \hbox{even}
 \quad\Longrightarrow\quad
 q^{-v_q(F)}F\ \hbox{has square residue at }q.          \tag{4}
\]
To see the uniformity, on each curve normalization include the
square roots of the leading coefficients of F at every point
where delta has odd order and F even order. Outside fixed bad
reduction the divisor supports are disjoint sections. An odd
order of delta forces a hit at one of these points with odd
multiplicity. The even order of F then forces even source
order there. Its local expansion is an even power of a
uniformizer times a unit with square leading residue. At
isolated surviving points delta is a unit away from a finite
set. This proves (4) at all depths and for curves of arbitrary
genus, including constant-source curves.

Use the simultaneous Kummer-translation lemma of
[Alternate Locks §2](../alternate_carrier_20261213/gamma_minus_locks_20261212.md#2-simultaneous-control-at-split-primes)
to choose one such q, with both reduced generator orders
divisible by four and their last nonzero doubles equal to T.
Include K(i) in L and avoid the fixed supports of gamma and
gamma+/-1 and the constants c_i. Now choose arbitrarily large
Lambda from the inert Chebotarev class of [Alternate Locks §4](../alternate_carrier_20261213/gamma_minus_locks_20261212.md#4-a-chebotarev-choice-of-the-large-inert-prime),
with Lambda a nonsquare modulo q. The division compositum for
this inert class is unramified outside 2,3,17; its intersection
with the q-cyclotomic field is trivial because q avoids these
primes. Thus the additional nonsquare prescription is compatible
with this class and leaves infinitely many eligible Lambda.
At Lambda the generator has the prescribed last double T and
t_c is a unit or has a pole of even depth. No positive
zero order of t_c occurs there.

At q and Lambda, mu has order -1, gamma and gamma+/-1
are units, and v(C_0)>=-2. Indeed the orders of B_0 are
+1,-1, respectively, and those of T_{g,0} are -1,+1.
The alternate all-depth lock, [Locks §1](../alternate_carrier_20261213/gamma_minus_locks_20261212.md#1-the-hypotheses-on-an-auxiliary-prime),
therefore forces the order of AB to be even at both primes.
No feature of that lock uses the old height source or ell=Lambda.
The contact identity is now
\[
 4\alpha_i A N_i=(2\alpha_i A+1)^2-F^2,\qquad
 AB\sim\chi\delta ,
\]
where ~ means equality modulo rational squares. Hence delta
has odd order at both q and Lambda. This remains true in any
primitive plane frame since the product has degree six.

At q, F=Q^2/Lambda has even order and nonsquare leading residue,
regardless of the center label or the depths of Q. This
contradicts (4) on every exceptional plane component. In
particular every point under consideration satisfies (3).
**Only one split prime is required:** squaring Q removes the
dependence of the leading character on the center label.

At Lambda, the odd order of F entails a source marker and the
odd order of delta entails a primary marker as well. A simple
source marker cannot have odd primary order: the primary
multiplicity on each exceptional Q_i is two, and on the
strict source markers it is zero. The exceptional divisors
over P_+/- have unit source F. Thus no simple marked hit occurs
at Lambda, even if t_c has a pole there. Its contribution need
not be absorbed into an additive constant depending on Lambda.

## 4. The surface height budget

Use the carrier height S=h_Z on the four fixed branches, with
Z=Z_1+Z_2 and reduced polar divisor P=P_1+P_2 in
div(t_c)=Z-2P, as in [Alternate Transfer §2](../alternate_carrier_20261213/transfer.md#2-source-branches-and-all-depth-parity)
and [Center Mass §2](../center35_20261212/mass.md#2-carrier-heights).
Take S nonnegative by an additive constant. The following
estimates use only fixed-field surface Vojta on the carrier and
its fixed resolutions:
\[
 n^2\ll S+1,\qquad h(t_c)\le S+O(1),\qquad h_P=S/2+O(1),
\]
\[
 \sum_{p:\,\text{isolated simple zero of }t_c}\log p
       \ge (1-\epsilon) S-O_\epsilon(1).
 \tag{5}
\]
Moreover the primes meeting Z but not P or just one simple
zero, other than the isolated simple-zero primes, have total
weight at most epsilon S+O_epsilon(1), in the following precise
sense: discard simultaneous incidences of distinct geometric
zero or pole components by the first exceptional height of
the blowup of their finite intersections, and discard
higher-order zero hits using the difference between the full
and truncated zero-divisor heights. To bound both, use
empty-boundary Vojta on that blowup (the original abelian
surface has trivial canonical divisor) and reduced-boundary
Vojta for Z. The normalization over a fixed splitting field
gives the same rational-prime weights on the actual orbit,
as explained in the cited estimates. The exceptional proper
subsets meet each cyclic branch only finitely by simplicity
and Mordell–Lang. Those finitely many labels enlarge the
constants. All the constants here are independent of Lambda:
make the calls first, then omit the fixed supports including
q. At Lambda the source cannot have a positive zero order
by the inert class condition, so (5) does not lose a
variable logarithmic weight.

At every prime counted in (5), the order of F is
8 v_p(W)-4, and thus has absolute value at least four.
At Lambda its absolute value is at least one.
The sum of absolute finite-prime orders times log p is at
most 2h(F). Consequently
\[
 4(1-\epsilon)S+\log\Lambda\le 2H+O_\epsilon(1).
 \tag{6}
\]
Also H>=log Lambda. The product identity (1), with V=h(W),
gives
\[
 8 V\le H+4h(t_c)+\log\Lambda
       \le 3H+4\epsilon S+O_\epsilon(1).
 \tag{7}
\]
The last step is (6). In particular no cancellation
estimate or moving-carrier inequality is needed.

At each isolated ordinary primary from (3), F and x are units.
Outside q,Lambda and the fixed support, equation (1) requires
v_p(t_c)=2v_p(W). Thus an isolated simple zero of t_c cannot
occur here. Discard all primes hitting P, at cost at most
h_P+O(1)=S/2+O(1), and the simultaneous/higher-zero incidences
at cost epsilon S+O_epsilon(1). Every remaining prime has
W a unit and avoids the special carrier divisors in both
slots. Its primary order is odd and v_p(A)=0, so exactly the
ordinary unit-input comparison of the alternate transfer
applies: W is congruent to n modulo p with the same signed
integer n at every such prime. The correction terms
mu^3 a^2+C_0 and mu W are integral, since the denominator
support of C_0 is fixed apart from Lambda (its numerator
does not need to be removed). The comparison marker has
order -|v_p(B)| as in the old proof.

Let R_cmp be the sum of log p for these remaining distinct
ordinary primes. From (3) and the E_0 charge we have
\[
 R_{\rm cmp}\ge H_s-S/2-\epsilon H_s-\epsilon S-O_\epsilon(1).
 \tag{8}
\]
If W is not n, their divisibility gives
\[
 R_{\rm cmp}\le h(W-n)+O(1)\le V+\log(1+|n|)+O(1).
 \tag{9}
\]
No prime needs to be counted twice, and (9) holds for a
rational W because these primes see its denominator as a unit.
By (6), S<=(1/2+O(epsilon))H+O_epsilon(1); by (7),
V<=(3/8+O(epsilon))H+O_epsilon(1).
The logarithmic label term is O(log(2+S)) by (5).
Combining (8) and (9) now gives a strict contradiction for
sufficiently large H, with limiting leading margin
1-1/4-3/8=3/8. For example take all the indicated error
parameters sufficiently small that the total loss in this
margin is less than 1/8; all initial Vojta calls and q are
fixed before increasing Lambda. Since H>=log Lambda, a
single sufficiently large eligible Lambda excludes every
nonzero false input. This proves soundness using only
Vojta in dimension two. The proof does not involve the
higher-dimensional exceptional strata or the Gaussian
smooth-order sieve of the 35-variable proof.

## 5. Integer representation and terminal witnesses

For nonzero integer W use m=W and the torsion-free choices
of the alternate proof. Fix the center and hence Q,F before
the prime packet. The six roots are distinct and nonzero by
the odd Lambda order. At a numerator root r_* of N_1 put
\[
 a_*=\frac{7}{\chi\prod_{j\ne *}(r_*-r_j)},\qquad
 A=r_*+a_* w_0^2/N_0 .
\]
The same five-position substitution as in
[Alternate Locks §6](../alternate_carrier_20261213/gamma_minus_locks_20261212.md#6-the-selected-and-prepared-places)
applies. Clear the five shift denominators by square
dilation, use the ordered Sun packet and exclude the finite
support of the chosen nonzero center data and all fixed
coefficients. The exact product identity gives
AB squareclass 7 times the five distinct selected primes.
At the selected primes A is a unit and B has order +1 or -1.
The odd index congruences and the choice of the deep formal
slot in the alternate integer-lift proof are unchanged.
They give the same square unit for the terminal value.

The change of height source imposes no new condition on the
reference and moving labels or on their local approximations:
Q,F are fixed before the packet, and the contact marker
still has exact order -1 at the selected places. At the
prepared places 2,7,infinity the substitution makes A tend
to its fixed nonzero root and B tend to zero. The extra
correction summands are fixed for the input; hence the
leading asymptotic Phi~mu A T_g is identical. The simultaneous
odd-order congruences, nonzero denominators, real density and
the formal-logarithm step-size argument at 7 are exactly those
of the [alternate integer lifts](../alternate_carrier_20261213/transfer.md#5-integer-lifts).
The selected and prepared local square computations for
Hscr, and the unchanged matrix norm identity, therefore
satisfy precisely the hypotheses of the retained global
Bhargava–Burungale terminal construction. This is the
seven-witness realization from [Center 35 §4](../center35_20261212/README.md#4-every-integer-is-represented),
not an inference of global realization merely from a local
solubility check. It fills the seven terminal slots with
rational numbers. All equations now hold, including the two
new scalar rows. The explicit witness in §1 covers zero.

## 6. Relative specified coefficients

Use the explicit fixed-field Vojta operations of
[the compact audit, §§1–2](../../../docs/audits/compact_quartics_20261212/effective.md)
and [Center 35 coefficients, §1](../center35_20261212/coefficients.md#1-geometric-operations).
They use the supplied explicit statement (with body sorry), exact
number-field and polynomial operations, and bounded metric comparisons.
No Vojta application needs dimension greater than two.

First construct the carrier models on the four fixed branches and
the plane blowups, and choose the errors giving epsilon=1/100 in
(3), (5), (6), and (8) (decrease the error of each individual call
according to the fixed height comparisons). For the carrier
exceptions, the rationally simple abelian surface gives an effective
finite list of rational points in each fixed proper closed subset:
use geometric decomposition, the finite intersections of nonrational
components with their conjugates, and normalization of the rational
curve components. A positive-dimensional rational curve component
cannot have genus zero, and one of genus one would give a nonzero
elliptic subvariety over Q by its map from its Jacobian. Thus its
normalization has genus at least two. The explicit empty-boundary
Vojta call in dimension one bounds the height off a finite computable
set, which can also be included. Bounded-height enumeration and the
finite singular loci complete the list. This is precisely the
carrier elimination of the cited compact audit, not a new effective
Mordell–Lang assumption. Images of exceptions on the blowups are
proper on the carrier. Ample and canonical height comparisons give
a computable bound on the carrier heights of this list and on
the finitely many absorbed values of S. Use these to compute the
additive constants in (5) and the higher-zero/incidence estimates.

Construct the finite splitting field L in Section 3, including
the leading-unit square roots, by normalization and local
divisor calculations. Enumerate q splitting completely in L,
outside the computed bad supports, whose two reduction orders
are divisible by four and have last nonzero double T. These
are finite-field tests and termination follows from the Kummer
lemma. This is a one-prime search, not a search for a collection
with smooth joint order. Fix q. Increase the additive errors
in the fixed height estimates by its finite logarithmic charge.

All inequalities can now be given explicit rational additive
upper bounds independent of Lambda. In particular with the
chosen errors (6) implies S<=0.51 H+C_1, and (7) implies
V<=0.38 H+C_2 for computable constants. The label bound gives
log(1+|n|)<=0.01 H_s+C_3 by an explicit elementary logarithm
bound. For a false input, (8) and (9) then imply
\[
 0.98H_s\le 0.38H+0.51(0.51H+C_1)+C_4,
\]
hence \(0.3399H_s\le C_4+0.51C_1\) after enlarging C_4.
Use a rational upper bound for the resulting height cutoff.
Choose the first eligible inert Lambda beyond an integer
exponential upper bound for this cutoff, with (Lambda/q)=-1.
One may test the conditions in Alternate Locks §4 by exact
reduction in F_{Lambda^2}; the Chebotarev argument proves
termination. Neither a quantitative Chebotarev bound nor
an effective threshold for the prime packet is required.
Set the coefficients of Section 1 and expand the square sum.
This specifies the polynomial conditional on the explicit
assumptions of the preceding project, but the huge numerical
defining coefficients have not been computed.

## 7. Scope and attribution

This proof builds on the independent Astra 6.3 centered
construction, the Conics agent's alternate carrier and the
Sol 6.2 transfer, and Leibniz's strategy of removing the
full exceptional set with prescribed local data. The new
argument powers the contact source, fixes its auxiliary
squareclass, and closes the height budget on individual
surfaces. It is lead work requiring independent review.
The rank and saturation, ordered analytic packet, global
terminal realization and conjectural height inputs remain
the prior proofs' hypotheses and dependencies. No claim is
made here about a new absolute minimum, the 25-variable
sextic or the unrestricted-degree record. The compiler tests
are algebraic replays, not evaluations of the defining
Vojta constants.
