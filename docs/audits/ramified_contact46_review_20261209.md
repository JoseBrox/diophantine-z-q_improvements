# Lead re-audit: conditional frontier and Carbon's 5b874ffd checkpoint

Base: 2dde0166a735c51268baf6eeb1b1e6f7733203d0. Carbon's new
Antigravity snapshot: 5b874ffd2373bf963168b598452e232ed0b0f1c6.
The following grades refer to mathematical contribution, not
unconditional proof status. Scale: trivial, useful, substantial,
outstanding, fundamental. We distinguish relative conditional proofs
from conjectures and finite experiments.

## Recent PRO-mode packages: reassessment and improvements

* **Substantial:** 11-variable signed anchor and denominator discard
  (degree ceilings 30,977 -> 30,465 -> 26,369). Rechecked the
  residue-one norm gate, four mixed local branches for integral X,
  zero normalizer, height payment for discarded denominator primes,
  and order of true integer witnesses in the
  [current proof](../../papers/conditional_few_variables/denominator_discard_degree_20261209/README.md).
  The earlier degree records are dominated, not independent width gains.
  Carbon also reviewed the exact clearing and 64 vertices. No new
  ordinary-coordinate reduction follows; actual determinant and
  sufficient numeral remain unevaluated.
* **Substantial:** arbitrary fixed formal-log precision, including the
  omitted-series denominator bound and integer-label subtraction
  before division. Its degree and quartic register costs are separate.
  The new 46 proof avoids those costs by keeping p^2.
* **Outstanding:** factor-three total polar and factor-two reduced
  surplus estimates on the actual abelian covers. The severe
  Laurent-coefficient and opposite-fiber restrictions are substantive;
  sharp examples limit their scope. The orbit height comparison uses
  conjugate CM orthogonality, not an assertion that the factors remain
  nonisogenous over algebraic extensions. The effective 47 recipe
  and Carbon's independent review are retained. The bounded Lang
  hypersurface premise can be replaced by fixed-degree Vojta,
  Kodaira and effective Northcott as in the pinned correction.
* **Substantial:** rational contact choice, no low-pole sections, and
  the half-ratio for rational curves under all-degrees Vojta. The
  strongest older claim was about rational curves, not positive-genus
  families; the moving tangency example correctly refutes automatic
  transversality. The new [46 proof](../../papers/conditional_few_variables/ramified_contact46_20261209/README.md)
  replaces the missing positive-genus argument on the finite exceptional
  menu by differential contraction and a one-third bound, using a
  fixed-degree universal Vojta application. The connected ramified
  case is included. This is a stronger transfer to a literal quartic,
  not a claim about all positive-genus curves on the fixed K3.
* **Outstanding (conditional):** uniform-in-shift curve estimates,
  high-even-anchor free-input theorem, six-register square-ratio chart.
  Rechecked the local parity identity, simultaneous-root degeneration,
  integer packet order, and height positivity. They now combine with
  the new gcd blowup and high-power pencil to close the 46-coordinate
  existence proof with the original p^2 comparison. The 45 system
  remains incomplete. The new proof does not yet yield effectivity;
  the old specified 47 remains valid separately.
* **Substantial:** effective-Mordell obstruction to fixed
  nonisotrivial genus>=2 curve-family caps. The plane factor-height
  argument includes reducible/singular fibers; high-genus caps with
  coefficient height O(h(reference)+h(input)) exclude unbounded true
  integer multipliers. This genuinely rules out a class of proposed
  growth mechanisms, including one reference per integer; it is not
  a lower bound for all possible nine-variable definitions.
* **Useful to substantial:** the finite nonsplit norm-menu
  obstruction, actual local two-linear cancellation, guarded Kummer
  pair counterexamples, and contact-reconstruction descent.
  Preserve their precise scopes. They do not prove a global width
  lower bound or put the counterexample scalars on the full actual
  detector image. The recovered relative abc statement is an
  inequality on existing algebraic numbers and the rational
  Fueter--Pólya injection gives no finite algebraic decoding.
* **Useful:** exact coefficient balancing, common-scale sextic
  transfers and finite algebra checkers (including degree/row
  accounting and nilpotent character selection). These are genuine
  optimization results; no general minimality claim. The sextic
  width does not automatically transfer to quartics.

No fundamental breakthrough to the requested 9/19 bounds is
established. The 46 proof is a new conditional width result; the
main unrestricted count remains eleven. The prior 35/37 sextic
and ordinary-abc 49 quartic rows are unchanged. This re-audit
covers the major conditional results of the recent PRO-mode
continuations, not every historical arithmetic theorem on which
the project depends.

## Carbon's new block lower bounds: corrections required

Source: [carrier_pole_obstructions_20261209](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/5b874ffd2373bf963168b598452e232ed0b0f1c6/computation/carrier_pole_obstructions_20261209).
Carbon correctly acknowledges the earlier effective-cover and
quotient-mass scope corrections, and independently reviewed triple
polar and denominator discard. These are useful. The proposed new
universal block bounds are not accepted as stated.

1. The endomorphism argument for a rank-one abelian variety with
   dense rational points is valid: action on the free rank-one
   Mordell--Weil group injects the rational endomorphism ring into Z,
   because an endomorphism with torsion image on a dense cyclic
   subgroup is zero. Rational simplicity follows also by Poincare
   reducibility. But the claimed density of (n,h(n),n h(n)) with
   only |h(n)| tending to infinity is false: h(n)=n places all
   triples on the first-two-factor diagonal. A sufficient condition
   is |h(n)|/|n| tending to infinity along |n| tending to infinity.
   Indeed a proper coset from Mordell--Lang imposes some nonzero
   linear relation a n+b h+c n h=d (using End_Q(B)=Z and rational
   simplicity, or the appropriate rational isogeny decomposition
   of B^3). For c!=0 this bounds h along an unbounded subsequence,
   and for c=0 it bounds |h| by O(|n|+1) unless it bounds n.
   Alternatively the entire cofinal witness family for each of
   infinitely many n is dense: on any coset a fixed n and
   unbounded h forces b+cn=0 and a n=d, impossible for infinitely
   many n. This does not imply density for an arbitrary selection
   of one witness per integer. Plane quadrics cannot contain a
   plane irreducible genus-one curve, but the per-factor coordinate
   lower bound applies only to separately embedded factors, not
   arbitrary coupled rational charts.
2. The opposite-sign squared congruence with X=1/3 is a valid
   algebraic obstruction to subtracting squared comparisons.
   The code checks modular index identities and a Laurent
   coefficient; it does not construct an actual global elliptic
   witness with all reduction-order conditions, or a full detector
   false input. The one-dimensional disjoint-moduli CRT argument
   must similarly retain the precise preparation/height hypotheses.
3. The finite-field BB search over a specified 44-function library
   is exploratory. In full_analyze the 7-variable case has 66
   degree<=2 monomials in 10 variables (including base), but
   NS_FAST=56 samples. Nullity at least ten, hence at least nine
   after subtracting the base unit relation, is automatic. A
   reported vertical Jacobian rank of seven in seven variables on
   a genuine two-dimensional fiber cannot be a rank of its true
   vanishing ideal at a smooth point (rank at most five). Thus
   extra sample-only relations are being measured. The sample
   rank and four fake points are not a characteristic-zero
   ideal certificate, and a fixed library is not all quadratic
   charts. The claimed 5-variable resultant argument does not
   establish impossibility either. The explicit isotropic relaxation
   does fail: take nonzero U=3, V=(t0^2-7c)/3, let
   Delta=(U^2-V^2)/(7c), q=(Delta+1)/2, p=(Delta-1)/2.
   Then q^2-p^2=Delta, so the displayed relaxed equation is
   always soluble when c!=0 and t0^2!=7c. This proves failure
   of that relaxation, not all six-coordinate choices. Exact
   symbolic relations on the true variety and exact rational
   counterexamples are needed for particular survivors; no
   general lower-bound claim is accepted.
4. The degree-seven lower bound for three explicit triangular
   polynomial registers on independent base variables at c=u=1
   is correct: with intermediate degrees <=2 and <=4, every
   output term except R2^2 has degree <=6, and that sole square
   has even degree (<=6 or 8). The displayed product is
   *reducible*, contrary to the statement. This argument excludes
   three such registers but does not prove a four-register
   implementation exists, nor apply to arbitrary implicit
   quadratic systems, rational-function registers or point
   equations in a quotient ring.
5. The harmonic contact tower estimate is specific to its stored
   values and chosen circuit. The explicit CRT binary positive
   quadratic cancellation is valid for unrestricted rational
   T,X; it does not exclude positive quadratic anchors on an
   actual restricted elliptic trace image or alternate height
   arguments. The negative LP margins only refute the particular
   relaxed inequalities, not the desired construction.

The architectural corollary claiming universal necessity of
replacing the three-point carrier is therefore withdrawn. A
separate-point architecture has a large cost, and a new architecture
is a promising research direction, not a proved necessary condition.
Carbon has been notified through issue #4. No files on Antigravity
are modified by this review. A full local replay of the C++ census
is not claimed (direct Git access unavailable); the decisive rank
flaw follows directly from the code's sample and monomial counts.

## Next steps

1. Independently review and make effective the new 46 contact
   theorem, particularly the high-power two-fiber log-pencil
   comparison and the uniform parameter order; preserve 47
   specified until its replacement is proved.
2. Reduce the fourth/eighth-power and detector registers further;
   a genuinely smaller carrier/pole architecture is still needed
   for 19. Investigate combining weighted trace-contact heights
   with the new high-power progression rather than assuming a
   universal block minimum.
3. For nine unrestricted variables, seek an actual rational pole
   realization or a new coupled-surface growth cap outside the
   ruled-out fixed higher-genus curve-family class. Neither
   arbitrary finite local solubility nor an unbounded CRT quotient
   cap is a solution.
