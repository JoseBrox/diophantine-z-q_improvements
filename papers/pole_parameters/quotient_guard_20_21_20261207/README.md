# Quotient norm guards for Carbon's low-degree unrestricted families

Date: 2026-12-07. Independent review and improvement of Carbon's
[41789caa9e397a016f6c58eeca8258e016cde95f](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/41789caa9e397a016f6c58eeca8258e016cde95f/papers/pole_parameters/low_degree_unrestricted20_21_20261207/README.md).
All the original arithmetic inputs are retained; this is a reviewed
snapshot, not a new independent proof of those inherited inputs.
No new arithmetic hypothesis is used.

Keep the variable ledgers, reciprocal-slope point blocks, masks, covers,
normalized BB terminal-root pole, and bounded-prefix encoder of Carbon.
The 20-coordinate family has an ineffective sufficient even N; the
21-coordinate member uses the fixed N=20. Their new degree upper bounds
are 3,209,428,992 (<2^32) and 22,882,549,760 (<2^35), respectively.
The ranks of the complete encoding algebras are still 2^17 and 2^19.

## 1. Smaller difference formulas

Use D_E=11-6 sqrt(2), slopes s,t, roots b,d of s^4+4D_E,t^4+4D_E
respectively, x=(s^2+b)/2, u=(t^2+d)/2. On the existing guard
s^2 != t^2, the difference Q of the associated two points satisfies
\[
 x(Q)=\frac{bd+s^2t^2+4D_E}{2(s-t)^2},\qquad
 f(Q)=\frac{bd-s^2t^2-4D_E}{2D_E(s+t)^2},\qquad
 S_Q=-\frac{tb+sd}{s^2-t^2}.
\]
Indeed x-D_E/x=s^2, u-D_E/u=t^2. The difference slope
lambda=(sx+tu)/(x-u)=(x+u-st)/(s-t); the usual group law gives
x(Q)=lambda^2-x-u and
S_Q=(x-u)/(s+t)-lambda. Substituting x,u gives the displayed
identities; the product of the two reciprocal numerators is
4D_E(s^2-t^2)^2. In particular these formulas are valid at all
geometric characters, not just at the selected rational one.
The old norm guard ensures all denominators here are nonzero.
They also hold with one point fixed, including H-P_gen.

After rationalizing the denominators, a moving difference abscissa or
reciprocal has numerator weight at most 6 and denominator degree 4.
For H-P_gen the corresponding numerator weight is at most 4;
the rationalized normalized slope has weights (4,4).
The aggregate sum S0+sqrt(2)S1 has a common rational denominator
of degree 12 and numerator weight at most 14.

## 2. Rank-64 quotient for the all-character guards

For each of the three moving pairs, the abscissa of its difference
depends on the two roots only through their product bd. At either
real embedding, simultaneous sign flips preserve that product; in
geometric group-law language they replace both points P by
-P+(0,0), negating their difference.

Form a separate rank-four algebra C_i for
\[
 h_i^2=(s_i^4+4D_E)(t_i^4+4D_E)
\]
by the point-block multiplication rules from Carbon's section 2.1,
with h_i in place of its rescaled root. This algebra is free of
rank four: equivalently, over Q(sqrt(2)) its two independent roots
are h_i and its conjugate, with their two monic quadratic relations;
one may use their sum, difference and product as the four-element
rational basis, clearing only fixed denominators. Both conjugate
radicands are positive for every rational base specialization.
In particular it remains etale even if the sqrt(2) coefficient of
this radicand happens to be zero. No nonvanishing assertion for
its sum generator is needed.

Assign the two linear root components weight 4 and the product
weight 8. The multiplication rules preserve the weight filtration.
For every specialized pair there are sixteen original geometric
characters, one for each of the two root signs at both embeddings
of each point. The map taking products is onto the four geometric
characters of C_i, each with multiplicity four. Therefore
C=C_n tensor C_m tensor C_z, of rank 4^3=64, represents every
geometric character value of the aggregate, and no new values.
It is unnecessary to replace the full point algebra in the actual
terminal-root encoder.

Use exactly Carbon's two shifts in the general family and the three
shifts in the specified family. The common rational denominator
D_t has degree 36, and the shifted slope numerators have weight
at most 48. Each cleared six-contact polynomial Gtilde_i
has weight at most 288. It is an element of C. Replace its old
rank-4096 multiplication norm in the scalar guard by
det_C(M_Gtilde_i). Its vanishing locus at rational guarded inputs
is exactly the old one; the old norm specializes to its 64th power.
The degree bound of the new norm is 64*288=18432, by cancellation
of row and column basis weight shifts in the determinant.

No extra coordinates have been introduced. Nonzero original point
guards are exactly as in Carbon. In completeness, t0>3 and the
nonnegative square shifts give t_i>3 at every real geometric
character, so the new norms are positive. All original nonterminal
roots are consequently nonzero. The terminal zero root remains
allowed.

## 3. Exact clearing and degree ledger

Use the following common denominators, not a product of the individual
denominators with unnecessary repetitions. Fixed rational constants
do not contribute to any of the weights.

* The general raw cover N_c,D_c has weights (3,2); the specified
  linear-inner/cubic-outer cover has weights (7,6). The numerator
  and denominator of the sum of cover roots have weights (152,110)
  or (153,111). These follow by multiplying each root by the
  missing factors of the common denominator; the root weights are
  10,151 or 10,151,2,151.
* The ordinary and scalar weights c_o,c_s consequently have
  numerator/denominator weights (33,32),(611,610) or
  (45,44),(619,618).
* The cleared E_i have weights (6,4); N_in has weight 17 with
  constant denominator. The Pell expression H_* has weights (8,6):
  clear by Nm(s_m)^2 Nm(s_n). The base point reciprocals have weight 2;
  the translated reference reciprocal B_0 has weights (4,4).
* V=D^4 x(H) f(Q_z) times a fixed constant has weights (104,52).
  T=x(Q_z) f(Q_m) times a fixed constant has weights (12,8).
* Write D_H=Nm(s_H-s_Pgen) Nm(s_H+s_Pgen).
  For the first ordinary factor use the common denominator
  D_co^7 D_H^4. The numerator exceeds its weight by at most 15.
  For the second use D_co^7 times a fourth power of the Pell
  denominator (weight 24) and the product
  Nm(s_H-s_Pgen)^4 Nm(s_H+s_Pgen)^8 (weight 24).
  This last product clears both E_z^4 and B_0^4.
  Its numerator likewise exceeds its denominator weight by at most 15.
  For the third use D_co^7 (the B_n+c_o A_z term is already
  cleared by this); the numerator exceeds that weight by at most 75.
  This bounds O by (841,736) or (1093,988).
* The scalar common denominator is D_cs^3 D_V^2 D_T^2, of
  weight 1950 or 1974. Its numerator exceeds it by at most 105,
  attained in the c_s V^2 term.

Hence Psi=N_Psi/L_Psi has weights (2896,2686) or (3172,2962).
With J=Nm(N_Psi)+Nm(L_Psi), K0=D_c J+N_c Tr(N_Psi bar(L_Psi)),
the terminal radicand from Carbon's section 2.3 has weight at most
\[
 4w(N_\Psi)+\deg N_c+\deg D_c+
       2\max(2\deg D_c+4,2\deg N_c).
\]
The bounds are 11605 and 12733. The sum-of-coefficient majorant
envelopes of the root can be taken to be L r_0^ceil(w(R)/4)
with positive integer L sufficiently large and
r_0=1+sum(base coordinates squared).
For an explicit computable L, induct on the monic tower and bound
each polynomial's absolute value at its characters by summing
the absolute coefficients multiplied by the previously chosen
basis-generator majorants. The generator weight bounds the
r_0 exponent by half that weight; taking a square root and
rounding the exponent upward gives the stated terminal envelope.
For the point and earlier cover roots retain Carbon's envelopes.
The envelope degrees for the terminal root are 5804 and 6368;
the other envelope degrees sum to 204 and 358.

Carbon's bounded-prefix separator Omega is thus bounded in
weight by 6008 and 6726. Its proof works for complex terminal roots
and nilpotent terminal fibers, since it separates the actual
geometric characters and its nonterminal roots are all nonzero.
The scalar guard degrees are bounded by
20+4+15+6+18432=18477 and
20+7+2+19+6+2*18432=36918. The first 20 is the existing
point guard. All non-terminal radicands remain nonzero.
The determinant det(I-U_enc g M_Omega), cleared by fixed denominators
and made primitive, has degree at most rank*(1+deg g+w(Omega)),
again by weighted-basis cancellation. This proves the claimed bounds.

## 4. Arithmetic review and corrections

The argument retains Carbon's arithmetic interface, with the following
details supplied to close gaps in the new manuscript.

* At a consumed odd good prime, L_o may vanish at scalar places.
  In that event O(0)=1, and its residue and nonpositive valuation
  property is immediate. Otherwise the original separated valuation
  classes apply. L_s is nonzero globally by the 193-adic squareclass
  of F. Use the same scalar/ordinary overlap inequality.
* For an odd inner depth when the outer cover has positive odd depth,
  the inner coordinate can also be polar, not merely near 0 or 1.
  In this case L_cov is polar and S_corr is a unit. The raw pole
  still has negative odd valuation. At a positive odd outer
  difference depth with even inner q depth, a polar L_cov has even
  depth, so the correction's term cannot have valuation zero.
  This is the same local parity argument in both signs of the pole.
* The reciprocal gate has no zero J at a consumed prime: if both
  slot valuations sum to zero, both slots are units congruent to
  one, so Nm(Psi)+1 is a unit at odd p; otherwise its valuation is
  the negative norm valuation. If Tr(Psi)=0, the resulting gate
  t=1 is incompatible with the BB negative-odd-depth exclusion.
  Thus the quotient D0 is valid when required. K0=0 is excluded
  by the terminal equation's odd valuation argument. At a split
  prime v_p(D0) <= max slot valuation; the inert case uses equal
  conjugate valuations and v_p(Tr(Psi)) >= v(Psi). These give
  precisely the strict bound needed for the inherited comparison
  and scalar gates. At positive odd raw depth the reciprocal
  correction is integral by the same reasoning.
* At p=193 the absolute entry-depth calculation in both embeddings
  gives a_z=1+v_p(z) and 26|z after doubling away torsion.
  Carbon's new reciprocal tag f_sc=193^{-N}f yields
  a_H>=N/2+1; the V and T tags give
  a_z-a_H>=N+3 and a_m-a_z>=15. In the N=20 member
  P=193^33, A0=26P, A0 M^3|z,t,Delta and
  B >= B0 M^3, B0=(193^15+1)A0/2. For every other scalar
  prime the relative depth argument cancels the entry depth,
  giving the same M^3 divisor and m/z=0 modulo p.
* The specified third shift S1^2 is justified by an exact 7-adic
  computation rather than merely the nonsquareness of -1:
  [14]P_gen has formal depths 1 and 2 at sqrt(2)=3,4 mod 7.
  Choose the Pell exponent so the labels m/2,z/2 are sufficiently
  divisible multiples of 14. The deeper branch of x(Q_m)
  then dominates the other branch by two valuation units, by
  the local formal logarithm, and Q_m dominates Q_z and Q_n
  at both branches since 7|n-1. Thus S0 and S1 have the same
  negative valuation, and their squares cannot cancel at 7
  (where -1 is nonsquare). All cross-list shifts have negative
  valuation at 7 and are positive over the reals.
* The specified effective endpoint uses the previous full-field
  height inequality B^2 <= 32 h(Zagg)+672 and Carbon's new
  h(Zagg) < (h(t0)+2h(t1)+h(t2))/2+h(F)+16.
  Thus B^2 < 64 max_i h(t_i)+32h(F)+1200. Absorb the scalar
  term into B^2/2 using B>=B0 M^3, and one obtains in particular
  the looser 288 A_ord max M_i^{65/32} bound of the manuscript.
  This repairs the intermediate absorption computation.
  With A0 M_i^4|M Delta, the checked inequality
  B0^256>(288 A_ord)^128 (10 B0^3/A0)^65 excludes Delta!=0.
  If Delta=0, the Pell congruences give n=1 mod 193^15 M
  and the Pell exponent divisible by P M^3, so
  log B>=75(P-1)M(1+log M). This contradicts the false-I bound
  [300+(65/63)(1+C_star)]M(1+log M) with
  C_star=8*2^237*75601+200, as checked exactly. The general
  version uses the inherited ineffective trace bound and P_N
  tending to infinity. The dyadic reflection at input depth four
  uses the corrected v_2(r)=4 from the prior review.
* Completeness is ordered as in Carbon. The two-stage norm/Chatelet
  condition is unchanged under the reciprocal inner-squareclass
  change. At the two first lists choose Z=q(w) locally and the
  unit fixed point for the sum of cover roots, choosing signs so
  the residue of the selected root is nonzero; the derivative
  contraction follows because w differs from its endpoint by
  positive depth. At the third list choose w near 25/16 and the
  outer root near the prescribed unit. At scalar primes of odd
  F choose w near 1/F; the outer equation Fc_raw=1 has a simple
  unit root in FZ, allowing the ordinary mask to vanish locally.
  At newly created odd q-primes use Z of depth one, obtaining
  positive odd raw depth by S_corr=0 mod p. At other newly
  encountered primes where L_cov has positive valuation impose
  the finite second-conic avoidance box (avoid 0,1,25/16,infinity
  after removing even valuations). This is available at p>23
  since p+1>16, and is imposed after the first stage has been
  fixed. At fixed even-F places choose polar inner/outer
  coordinates of even negative depths and squareclass F if F
  is not square. At 2,3,5,7 and over R take the small positive
  square-weight box near 25/16; the finitely many denominator
  guards can be avoided, choosing root signs when necessary.
  This gives the prepared BB argument, and its two parameters
  and terminal root lift by the fixed scaling in Carbon.
  The prime-pattern supplier, Chatelet theorem and prepared
  BB converse are inherited, not reproved in this audit.

## 5. Checks and status

Independent exact finite checks: 1280 chord and torsion-invariance
equalities on cyclic points and their translates, enumeration of
the product-sign quotient, the 7-adic unequal formal depths,
the 193-adic entry depth in both embeddings, and the rational
N=20 endpoint and weighted-degree ledger. See check.py.
These checks were executed; they are not proofs of the retained
global arithmetic. Carbon receives credit for the 20/21-variable
low-degree transfer and new N=20 construction; the quotient
guard, shortened identities, degree ledger and repairs above
are the independent lead review. Neither the 107 nor 16
unconditional target follows from this degree improvement.
