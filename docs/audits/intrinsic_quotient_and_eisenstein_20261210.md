# Lead audit: intrinsic quotient jets and Eisenstein multiplication (10 December 2026)

Base: e6d8de86fd557e86c02dcbb87ab0ec8c590ce510. Research branch:
research/intrinsic-quotient-jet-20261210. These are completed subrelation
and finite-algebra lemmas, **not new literal-definition records**.

## Mathematical disposition

1. [Intrinsic quotient jet](../../papers/elliptic_divisibility/intrinsic_quotient_jet_20261210/README.md).
   Retain the certified Mordell–Weil input for 432b1, weak rational abc
   with exponent 16/15, and Bhargava–Burungale v2, Lemma 2.2.
   The source uses input X, two signed rational slopes, two independent
   rational pole parameters and a selector (six total).
   The degree-three isogeny, arbitrary fixed formal-logarithm
   truncation, no-cancellation gate and abc simple-prime margin give
   exact divisibility and the stated necessary congruences above a fixed
   cutoff. Conversely the prepared coefficient branch and BB theorem
   give actual rational pole witnesses whenever these congruences hold.
   Both directions include all odd valuation depths. The coefficient
   menu and cutoff are fixed independently of X. The exact fixed-reference
   projection is semilocal; varying the reference gives all rationals.
   This closes the isolated local-comparison approach, not the general
   nine-variable problem. The height constants and cutoff have not been
   numerically evaluated.

2. [Intrinsic Eisenstein divisibility](../../papers/elliptic_divisibility/eisenstein_intrinsic_20261210/README.md).
   Use the same rational carrier, its CM action over the fixed
   Eisenstein field, fixed-field abc at exponent 101/100 (conditional
   on Alpöge's relative-abc statement), and BB v2.
   The fixed translate of the compact real locus avoids infinity and
   the 2-torsion. The explicit conjugate difference excludes shared
   formal slots away from fixed primes. Applying abc to the integral
   Weierstrass identity gives a simple denominator mass of at least
   89/101 of the logarithmic denominator norm up to a constant.
   The Eisenstein gcd norm is at most one third of the reference norm
   when divisibility fails. The positive height margin is
   (332/303) times the generator canonical height times the reference
   norm. No contact-prime selection is required. The prepared menu
   checks the dyadic class, even exceptional depths and all remaining
   negative odd depths before using BB's global converse.
   Six ordinary coordinates (three signed slopes, two pole parameters,
   selector) suffice for the exact guarded congruence
   j = hn modulo h²-h+1. The source labels are nonzero and the
   reference is above a fixed cutoff. There is no literal rational
   input among these three labels. No claim is made for small or zero
   labels, or for equality of the integer product. The semialgebraic
   real bound permits a terminating coefficient choice; the numerical
   choice and abc cutoff have not been evaluated.

3. [Localized trace selector](../../papers/pole_parameters/localized_trace_selector_20261210/README.md).
   This is an algebraic lemma independent of the arithmetic conjectures.
   The guarded trace rank equals the number of good geometric
   characters, including nonreduced specializations. The Hankel rank
   and Vandermonde determinant impose separation only among the
   good characters, and the nonzero rational eigenvalue then identifies
   a Galois-invariant character. Empty guarded fibers, nilpotents,
   collisions and guard zeros at other characters are included.
   It permits signed cubic slope encodings of the two arithmetic
   subsystems with only one ordinary selector; their rank is 18 and
   54 respectively. The notes give deterministic product constructions
   and coarse degree ledgers including the finite coefficient menus.
   No optimized degree or expanded complete literal polynomial is claimed.

## Exact verification

Local Python with SymPy 1.14.0; the scripts are self-contained.
Run from the repository root:

```sh
python -B papers/elliptic_divisibility/intrinsic_quotient_jet_20261210/check.py
python -B papers/elliptic_divisibility/eisenstein_intrinsic_20261210/check.py
python -B papers/pole_parameters/localized_trace_selector_20261210/check.py
```

- Jet: 180000 local valuation profiles, 1093300 jet rounding profiles;
  formal logarithm coefficient identities; 54 true integer and 54
  noninteger preparations, 63 exact boundary rejections.
- Eisenstein: 56 exact CM multiple/prepared scalar examples, 68921
  modular division identities, 28 local failures on nondivisible small
  pairs. This is not a numerical cutoff certification.
- Selector: 12 specializations, 147 rank/separation branches,
  144 rational selector roots, zero-rank and collision cases.

Local script SHA-256:
```
c6bd2e4ce0b32b7518dc10a46e55abd3c14cd98678261300d2a152a891284eec  intrinsic_quotient_jet_20261210/check.py
c7ae068bddc9cc25f9ee2b0a60a402b52a1522d3b20a04cf5c20f217e5054991  eisenstein_intrinsic_20261210/check.py
98577a233b71448607780ff37b2fc506b55c677a18c0296c0b74a518e8e562da  localized_trace_selector_20261210/check.py
```

These checks establish finite identities and scalar preparation, not
independent proofs of abc, the inherited Mordell–Weil certification
or BB's global existence theorem. No enumeration of BB rational
points is needed for the theorem-based lifts, and none is claimed.
Direct GitHub git access failed DNS in this session; the full local
checkout, repository-wide verification and an independent arithmetic
review are unavailable. The connector is used for exact branch and
manifest checks; CI is configured to repeat the new scripts.

## Remaining work

Use the new CM architecture to seek an input-dependent squareclass or
a genuinely coupled positive-dimensional growth constraint. A fixed
reference-dependent squareclass with only open tests in X cannot
work, and an arbitrary fixed jet does not bound the hidden quotient.
The congruence must be upgraded to equality, or replaced by an exact
input bridge, within the remaining width budget. Both new constructions
retain the globally realized two-parameter BB surface; eliminating one
of its parameters remains open. The 11/45/35 conditional literal
frontier (specified quartic 45) and the ordinary-abc records are
unchanged. No quartic compression of these new subrelations is asserted.
