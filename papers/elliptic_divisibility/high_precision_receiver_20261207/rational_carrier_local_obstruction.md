# Local squareclass obstruction for late rational-carrier coefficients

Date: 2026-12-07. This is a local obstruction to one proposed way of
closing the 16-variable moving-prime gap; it is not a counterexample
to the full 16-variable predicate.

The earlier input-only parity obstruction is not limited to functions
of the input. Fix a finite list of nonzero rational functions of X and
any fixed finite number of rational-carrier witnesses
\[
 W_i=[k_i]P_r,\quad g_i^2=x(W_i),\quad
 \eta_i^2=g_i^4-2,\quad y(W_i)=g_i\eta_i.
\]
Assume the functions are nonzero in the function field of the product
of the input line and the square-abscissa point charts. They may
include quotients and any finite menu of alternative coefficients.
There are infinitely many odd good primes p for which all these
functions can simultaneously take nonzero square values in Q_p,
at rational X of arbitrarily large even pole depth and actual
rational cyclic points with arbitrarily large even formal depths.
One can prescribe the strict ordering of those formal depths
and any fixed minimum size of their relative differences.

## Proof

Compactify the input line at infinity, with parameter u=1/X.
For each square-abscissa chart use the rational infinity with
v_i=1/g_i=0 and eta_i/g_i^2=1. The second coordinate there is
the formal power series sqrt(1-2v_i^4) with constant term one.
These are smooth rational boundary points. Consequently the completed
local ring of their product has parameters u,v_1,...,v_k, and
is a formal power series ring over Q. All the finitely many
rational functions can be expressed as quotients of nonzero
power series in these parameters with coefficients integral away
from a fixed finite set: use a local affine chart and the
binomial expansion, which here only introduces the prime two
in its denominators. Nonzero rational functions give nonzero
series by injectivity of the local completion.

For each numerator and denominator series, its support has
finitely many componentwise minimal exponents (Dickson's lemma).
Every minimum for strictly positive weights occurs among those
exponents. Choose a positive integer weight vector e avoiding
the finitely many equality hyperplanes between distinct minimal
exponents. This is possible in the open cone specifying the
desired strict ordering of the point depths. Each series has a
unique least-weight term, with a nonzero rational coefficient.
Enlarge the finite excluded set to include all prime divisors
of these leading coefficients' numerators and denominators.

There are infinitely many odd primes at which every such leading
coefficient is a unit square: take primes splitting the fixed
finite multiquadratic field they generate (equivalently, a
sufficient rational congruence progression). At any such prime,
evaluate the parameters in neighborhoods of p^{2Le_i} for
positive integers L. More precisely choose each parameter
to have valuation 2Le_i and leading unit 1 modulo p.
The unique minimum implies that each numerator and denominator
has even valuation and square leading unit. Higher-weight
terms cannot cancel the minimum, since all series coefficients
are p-integral. Their quotients are therefore nonzero squares
in Q_p by Hensel's lemma.

These parameter boxes can be realized by actual cyclic rational
witnesses, not only arbitrary local curve points. For a fixed
good p let d be the order of the reduction of P_r, and write
the formal logarithm of [d]P_r as p^b times a unit. It is
nonzero because P_r is nontorsion and the formal logarithm
is injective on the odd-prime formal group. Integer multiples
of that logarithm are dense in p^b Z_p. For sufficiently large L,
the desired v_i-box lies in its inverse formal-log disk:
the formal parameter of W_i is -g_i/eta_i=-v_i+O(v_i^5).
Thus a suitable nonzero integer multiple of [d]P_r realizes
each box. The rational square-abscissa chart allows the sign
of g_i to be chosen accordingly. The actual ordinate fixes eta_i.
By choosing L large all the required strict relative formal
depth differences exceed any prescribed finite bounds.
The input box is realized by a rational X with denominator
p^{2Le_0} and numerator a unit congruent to 1 modulo p.
Its real value may be kept in any fixed open interval by
choosing the numerator in the indicated progression, once L
is large.

## Consequence and scope

Every quaternion whose coefficients are among such a fixed
finite list splits at these p and therefore cannot yield a
division-algebra trace integrality restriction there. This includes
late coefficient functions of the rational carrier witnesses
and the input, even when the carrier depths are ordered as in
the scalar circuit. It applies to the whole finite menu at once.

This is strictly a local coefficient-coverage obstruction.
The constructed rational cyclic points and X are not asserted
to satisfy the complete ordinary comparison, prime supplier,
or height inequalities, or arbitrary other auxiliary equations.
The argument does not cover coefficients depending on independent
late auxiliary roots constrained by a new global coupled system,
or the correlated conjugate slots of a nonrational rank-one carrier.
In particular, it does not prove that the 16-variable approach
is impossible. It indicates that a proof must use global arithmetic
or a genuinely new coverage mechanism, rather than a blanket
pointwise assertion that fixed rational functions of these
carrier points ramify at every moving even-depth prime.
