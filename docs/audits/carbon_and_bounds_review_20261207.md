# Independent review: Carbon PR #3 and the variable-bounds checkpoints

Pinned Carbon submission:
[7c7ebfdb](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/7c7ebfdb1b20716e1c25cc79f458550a4f2beeff/papers/pole_parameters/three_label_unrestricted20_21_20261207)
on Antigravity. This review credits Carbon's 20/21-coordinate unrestricted
three-label transfer, rank-four point algebras and two-coordinate BB pole,
and the variable-bounds chat's subsequent effective-anchor and 138-coordinate
refinements. No unreviewed entire PR is merged into main.

## 1. Carbon's 20/21-coordinate source

The rank-four point algebra in section 2.1 is correct. Its multiplication
relations recover exactly \(y=y_0+y_1\sqrt2\) with \(y^2=x^3-D_E x\),
by \(y_0=U/2,y_1=V/2\), including nilpotent fibers. Over \(\mathbb Q\),
\(W=(U^2-2A)/2\), so the listed \(U,V\) generate. The nonzero chord
and abscissa guards are needed, and the canonical assignments avoid
them by avoiding finitely many reference points (in particular
\(x(H)=x(P)\) and equal-abscissa label pairs).

The two-coordinate native-pole lemma is correct, including \(p'=0\),
\(e=\pm1\), and \(u=0\). For negative odd depth of its argument the
first equation forces \(v(e)=0\), and the valuations in the second
difference have distinct classes modulo four, contradicting the
square equation. Its forward lift is exactly
\(p'=bp,\ q'=buq\), using \(uv=e(1-b)\).
For all prepared BB witnesses one can choose \(e,u>0\).
Thus the finite-algebra interface costs two ordinary coordinates,
two monic quadratic roots, and the shared selector, as claimed.

The scalar/ordinary overlap argument is valid in the stated form:
the strengthened scalar anchor gives \(M^3\mid z,t,\Delta\), so
\(M_i^4\mid M\Delta\), and after the Pell identity \(M_i^2\mid MI\).
The two-scale and full-field aggregate bounds are different and
must not be interchanged. Minor corrections: at dyadic input depth
4 the valuation of \(Y-1\) is 4, not 5; the reflected gamma pole
is still negative. If the aggregate in the first shift is integral,
\(16+A^2\) or \(32+S_0^2\) can have positive valuation. Only its
integrality is needed there. If polar, it has negative even valuation.

The three-list completeness retains the original irreducible-quartic
Chatelet theorem. The first conic's fiber at \(25/16\) is irreducible
of degree four because the two disjoint nonempty selected prime lists
give independent squareclasses. At odd scalar places all three weights
have class \(F\); choosing the first cover near \(1/F\) gives the
required soluble second conic by \((F,-F)=1\).
The second cover can then be moved in its local box to a simple root
of \(F c_{\rm raw}=1\), suppressing the ordinary mask, and the
selected-prime contraction gives the scalar-mask box. The finite
extra boxes at primes of the already chosen \(q\) are necessary:
one cannot impose infinitely many independent approximation
conditions. Away from the prescribed lists and fixed places,
odd \(v(q)\) arises near the inner closed point; the outer correction
makes the raw weight positive odd there. At the finitely many other
poles of the correction, choose the second cover away from its four
bad fibers by the smooth conic point count. This is the case analysis
in the parent [three-list receiver](../../computation/joint_contact_pole_20261206/three_lists.md).
At positive odd raw depth the parity gate makes every inverse
factor integral, irrespective of the sign of its masked depth.
These arguments use the inherited prime supply, Chatelet and BB
realization theorems; they are not independent reproofs of those
premises.

The generator counts and ranks are 18, \(2^{18}\) for the general
20-coordinate member, and 20, \(2^{20}\) for the specified 21-coordinate
member. The claimed decimal values of \(J\) in source section 2.4
are incorrect. The correct values are 652837519360 and 11544883101696.
The source checker labelled paired spectral actually uses the older
unpaired construction in its toy computation (all \(N^2\) tensor
differences and the old envelope). It is not a literal replay of
the paired construction. Its stated degree tracker also treats
the point generator \(W\) as having multiplication-entry degree 3
despite the \(W^2=A^2-2B^2\) relation of degree 6, and does not account
explicitly for all tensor reductions. This does not invalidate the
finite-character theorem in the pinned paired-spectral paper, but
those claims about the numerical audit require correction.

## 2. A corrected and smaller determinant degree bound

Use the equivalent guarded rational-function prescription of
Carbon's source, allowing a numerator and denominator in the
quadratic-field extension until the final trace. Give the point
generators weights \(3/2,3/2,3\) for \(U,V,W\); base variables
have weight one. Every multiplication relation is weight
nonincreasing. Give each monic quadratic root adjoined at either
later stage half the weighted-degree bound for its radicand.
This works by induction, including arbitrary tensor reductions.
Clearing fixed rational constants by integer root rescalings
does not change weights.

For a fraction record a pair \((n,d)\) of weighted-degree bounds
on numerator and denominator. For multiplication add the pairs;
for addition take \((\max(n_1+d_2,n_2+d_1),d_1+d_2)\);
for division swap the second pair first. Field conjugation does
not increase a weight. The following explicit ledger uses no
cancellation except displayed common denominators:
- A chord-difference abscissa has pair \((3,2)\) with the field
  difference as denominator. The translate ordinate has pair
  \((9/2,3)\), its normalized slope \((9/2,4)\).
  The slope of any original point is \((3/2,1)\).
  The reciprocal of the translate abscissa has pair \((2,3)\).
- Rationalize the chord denominators by norms. The common
  aggregate denominator has degree 12, numerator at most 13.
  The two shifted slopes have common denominator of degree 36,
  numerator at most 48. Hence the later list numerators have
  degree at most 288. The Stage-B radicand weights are (19,301)
  and (19,301,6,301) respectively. The common mask-sum fraction
  has pair \((303/2,110)\) and \((305/2,111)\).
- The raw cover weight has pair \((3,2)\) or \((15,14)\), using
  the common denominator for its correction. The effective
  ordinary and scalar weights have pairs \((33,32),(609,608)\)
  or \((69,68),(625,624)\).
- The cleared errors \(E_i,N_{\rm in},H_*\) have bounds
  \((8,7),(37/2,2),(25,24)\). The scalar ratios \(V,T\)
  have pairs \((99,51),(5,5)\).
- Applying the fraction rules to the actual product \(OS\)
  yields \((5904,5712)\) and \((7944,7752)\).
  For \(\Psi=N_\Psi/D_\Psi\) use the trace numerator
  \(D_\Psi\bar N_\Psi+\bar D_\Psi N_\Psi\) over
  \(\operatorname{Nm}(N_\Psi)\), with guards on both norms.
  With the raw weight \(N_c/D_c\), the numerator of the
  normalized trace has degree
  \(\max(d_c+2n_\Psi,n_c+n_\Psi+d_\Psi)\).
  The pole argument numerator and denominator consequently
  have degrees at most (23621,23620) and (31805,31804).
- The final two quadratic radicands have weights at most
  (47243,94485) and (63611,127221).
  The maximal weighted basis sizes are 71045 and 191501/2.
  All point and cover guards together have degree below 1200:
  take \(F\), the four chord norms, seven original abscissa norms,
  three difference/translate numerator norms, two ordinate norms,
  the nonzero cover factors, and the two correction numerators in
  the specified branch. Every earlier rational denominator is a
  product of these or of fixed constants. Append the two mask
  denominator numerators, the norms of the final \(\Psi\)
  numerator and denominator, and the trace numerator.
  The resulting guard weights are at most 36612 and 48878.
  This conservative bound includes surplus degree for any
  repeated guard from the displayed clearing.

For multiplication by \(g\theta_i\), the weight of an input
basis element plus that of \(g\theta_i\) bounds every coefficient
degree, since output basis weights are nonnegative. It follows
that one may use \(d=160000,215000\), respectively.
The correct paired-spectral theorem then gives strict degree
ceilings \(2^{122}\) and \(2^{133}\). These are bounds for this
equivalent clearing recipe, not exact degrees of Carbon's
original determinant. The two large determinants have not been
expanded. A weighted-ledger checker accompanies this note.

## 3. Variable-bounds chat: 138 and the newer unrestricted endpoint

The linear cover of [7484407095](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/3#issuecomment-7484407095)
is valid on its entire rational zero set, including \(q=0\).
The improved [N=24 coefficient specialization](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/3#issuecomment-7486183957)
also passes the endpoint review. Our slight interpolation variant
and balanced scalar amplification preserve exactly the absolute and
relative depth data of that endpoint while choosing \(N=10\) and
reducing the coefficient height to 413 bits. See the [complete
138 table and proof](../../computation/three_label_specified138_linear_20261207/README.md).
The independently executed ordered and unordered coefficient
expansions agree; the old N=24 specialization has 817 bits,
and the new one has 413. The separate exact endpoint script
passed 3873 input profiles and 164909 finite local assertions.

The [latest two-anchor 21-coordinate checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/3#issuecomment-7489689613)
uses 173 in addition to 193. Independently computed both finite
residue lists (366 residues); neither prime divides \(r\) on integral
input. At 173 the inert reduction order is exactly 7565: sequential
group addition reached the inverse of the generator at step 7564,
without an earlier identity. The same calculation modulo \(173^2\)
gives the submitted abscissae and ordinates, so its first formal
entry depth is exactly one. Both 193 split entry depths were
also checked. The three numerical endpoint inequalities pass
in exact rational arithmetic. The corrected dyadic reflection,
separation of scalar and ordinary exclusions, and additional
relative index depths justify the new effective endpoint subject
to the source arithmetic premises. The fixed rational substitutions
do not change the weighted degree ledger above. The specified
member retains 21 ordinary coordinates and the same algebra rank;
the 20-coordinate general threshold remains ineffective.
This is accepted on the research lineage, not asserted as an
independent verification of the full inherited global arithmetic.

## 4. Variable-bounds chat: gates towards 16

The [fixed-place proximity argument](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7472871847)
correctly uses the fixed CM archimedean logarithm estimate and
fixed-place entry depth. The stronger [multi-proximity lemma](../../papers/elliptic_divisibility/high_precision_receiver_20261207/late_multi_proximity.md)
extends it to a whole list of rational functions and coefficients
chosen late, including reciprocal values, in the same two ordinary
coordinates.

The [semilocal four-variable quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7477050814)
is a useful standalone result. The CRT construction makes
\(D=1+Nx^2,E=C+Bx^2\) positive and \(E-CD=Rx^2\);
this identity is essential to prevent unintended common odd
valuations at other places. For an odd prime of \(S\), the
right-hand side has nonsquare unit class independently of the
local u. At 2, the given a,d,c congruences make its class 5.
For a polar input at \(S\), D has odd valuation, E is a local
square, and the unramified quadratic Hilbert symbol obstructs
the norm. At integral input the stated odd-place unit conditions
and separate even/odd dyadic calculation give local solubility.
At the auxiliary q the ratio E/D has odd depth for every input;
the four residue sign patterns at q give both Brauer invariants
while respecting the available even-valued coefficient.
Away from the fixed set at least one of D,E has even valuation,
by their resultant identity, giving the required local points.
The real positive coefficient ratio makes the norm field imaginary,
so the two fixed real quadratic factors remain irreducible over it.
The cited corrected Poonen paper, Lemmas 3.1--3.2 and section 4
([primary text](https://math.mit.edu/~poonen/papers/nonsquares.pdf)),
supplies the Brauer calculation and affine implication using
CTCS80 Theorem B. The hypotheses here match that use. The resulting
auxiliary quartic and its two-ordinary-coordinate finite-root
interface are sound; no claim that finite S can follow every input
denominator is implicit.

The [local invariant classification and all-even-depth obstruction](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7478933912)
correctly distinguishes split, ramified, and unramified nonsplit
local norm classes. In particular with even \(v(D)\) an unramified
nonsplit norm can always use a nonroot residue, yielding zero
invariant; the common odd-valuation case must distinguish
the two factor splitting fields. The square-denominator family
in its global obstruction theorem is obtained by fixed local
neighborhoods and by taking zero invariant at good places.
It applies only to its stated standalone input-only gates; it
does not demonstrate an actual false witness for the elliptic
receiver or rule out coupled late-parameter geometries.
The auxiliary square-class and quadratic-descent checkpoints
likewise do not give a finite cover of all rational inputs.

## 5. Towards 107 and 16

The [amplified mixed base](../../computation/mixed_amplified_base_20261207/README.md)
allows a large increase in scalar radical divisibility using
a short square chain. The [107-coordinate growth circuit](../../computation/mixed_growth107_20261207/README.md)
uses this with a new absolute source-index anchor and three
shared quaternion trace tests. It has ordered integer completeness
and an explicit additional uniform odd-depth mass premise (G).
(G) remains unproved. It is not an unconditional record; the
exact 16 target is also open. The new late multi-proximity test
charges all depths at actual ramified primes, but still needs
sufficient moving ramification coverage.

This review records the useful corrected material on a separate
research branch. The full CI/document rebuild and all inherited
global arithmetic audits were not completed. No changes were
made to main, the Carbon branch or the published record table.
