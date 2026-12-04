# Coefficient-free localized gcd charge and shared-pole limits

4 December 2026. This is a continuation of the
[mixed-carrier all-depth reduction](../mixed_carrier_all_depth_20261204/README.md).
The mixed-domain target is reduced from 16 to 15 ordinary coordinates,
with one localized gcd budget instead of two integer-membership tests.
The remaining budget is not implemented by a rational polynomial
predicate here. In particular no new 18-variable defining polynomial,
no proof of WM, and no improvement of the established record are claimed.

All transfer statements below retain the arithmetic premises of the
two-scale mixed-class and mixed-carrier sources, including the cyclic
point charts, full-domain modular contact estimates, mixed aggregate
trace-height estimate, all-sign prime supplier, simultaneous
mixed-class rational realization, and finite-character compiler. No
additional abc, OM or WM assumption is used in the arithmetic results
of this note. The sufficient general coefficient threshold is ineffective.

## 1. Exact truncated all-depth charge

Use the rational growth carrier
\[
E_r:y^2=x^3-2x,\qquad P_r=2(2,2)=(9/4,-21/8).
\]
Its nonidentity doubled cyclic points have a square-abscissa chart.
For \(Q=[c]P_r,\ T=[j]P_r\), where \(c,j\) are nonzero integers,
write \(g_Q^2=x(Q),\ g_T^2=x(T)\). The nonzero square roots are the
already stored ordinary coordinates, not new parameters. Their signs
are immaterial to denominator valuations.

Let \(\mathcal S\) be a fixed finite set of rational primes containing
2 and all required source exceptions. Write \(B_c^\circ\) for the part
outside \(\mathcal S\) of the positive reduced denominator of \(g_Q\).
Put
\[
 F=g_Q^2/g_T,\qquad
 C(c,j)=\gcd(B_c^\circ,\operatorname{den}(F)),\qquad
 E(c,j)=B_c^\circ/C(c,j).
\]
Here C and E are mathematical integer invariants, not quantified
coordinates. The notation E(c,j) is distinct from the elliptic curve.

**Theorem.** For every such pair, \(E(c,j)\mid |j|\). In particular
\[
 \log |j|\ge\log B_c^\circ-\log C(c,j). \tag{1}
\]
At every retained prime with source formal depth \(a=v_p(B_c^\circ)>0\)
and target formal depth \(t=\max(0,-v_p(g_T))\), the exact exponent is
\[
 v_p(E(c,j))=\min\{a,\max(0,t-a)\}. \tag{2}
\]
Thus the charge is truncated at the full source depth; it never
charges foreign denominator primes.

Proof. If T is not formal then \(v_p(g_T)\ge0\), so \(v_p(F)\le-2a\)
and both sides of (2) vanish. If T is formal, \(v_p(F)=t-2a\).
Subtracting \(\min(a,\max(0,2a-t))\) from a proves (2). The isometric
formal logarithm on this good odd prime, applied to \([c]T=[j]Q\),
gives \(t-a=v_p(j)-v_p(c)\). Hence the right side of (2) is at most
\(v_p(j)\). Combining the primewise inequalities proves divisibility.
No parity restriction occurs.

The full-denominator asymptotic from the
[all-depth tradeoff](../all_depth_growth_tradeoff_20261125/README.md)
gives \(\log B_c^\circ=q_rc^2-o(c^2)\), where
\(q_r=\widehat h(P_r)>0\). Removing finitely many primes costs
\(O(1+\log|c|)\). Alternatively the archimedean estimate of
[v63](../../effective_sums/elliptic_sum_heights_over_number_fields_20261117_v63.tex)
gives the requisite height comparison. Equation (1) is stronger than
using the untruncated sum of local deficit depths: even arbitrarily
large poles of F at source primes are charged at most the source depth.

At fixed Q one can make \(E(c,j)=B_c^\circ\) by choosing T with
\(t\ge2a\) at all its retained source primes. Local formal
multiplication supplies such T in an index progression, with
arbitrarily large j and compatible finite-place and real open
conditions. No integer CRT coefficient is needed. The budget of
Section 2 below is consequently arithmetically complete, but has
not been compiled into a low-width rational predicate.

## 2. Weaker sufficient budget and exact base count

Keep the mixed-carrier scalar and comparison circuit, including its
three quadratic-field point charts N,H,U, three rational-carrier
point charts Q,T,H_r, one slope, the three shared mixed-class pole
parameters and the existing finite-algebra selector. Delete the
free coefficient b of the clipped charge and its two integer tests.
The new F is computed directly from the two square-abscissa charts.

In this circuit, the parent proof gives, if the input discrepancy is
nonzero,
\[
 \log B\ll 1+|c|^{7/(3k)}+\log|c|,\qquad
 B=\max(1,|n|,|c|,|j|).
\]
Here k is the fixed scalar precision, and the implied constant has
the same uniformity in the coefficient exponent L as in the parent.
It suffices to add an arithmetic certificate which implies, for
some fixed \(K>0,\eta>7/(3k)\) and all sufficiently large |c|,
\[
 \log E(c,j)\ge K|c|^\eta . \tag{3}
\]
This is weaker than a fixed positive fraction of the full
denominator mass. A gap of order \(|c|^\eta\) between
\(\log B_c^\circ\) and \(\log C(c,j)\) is enough, even when their
ratio tends to one. One can choose k sufficiently large for a given
positive eta. Combining (1) and (3) contradicts the displayed
comparison inequality for nonzero discrepancy. The parent's forced
prime at 67 excludes the finite initial indices, provided the new
certificate has the corresponding uniform threshold and constants
before the fixed L is increased.

For a valid transfer, the certificate must also admit the required
ordered integer witnesses: after preparing Q at the scalar primes
one may take T deep at the retained source primes before fixing
the comparison scales and selecting their primes. The arithmetic
condition (3) is satisfied by such choices for any fixed \(0<\eta<2\)
and K, for sufficiently large |c|. The rational certificate of it
must actually have witnesses in the chosen preparation, rather
than merely being locally soluble.

| Component | Ordinary coordinates |
|:--|--:|
| Input | 1 |
| Quadratic-carrier N,H,U | 6 |
| Rational-carrier Q,T,H_r | 3 |
| Slope | 1 |
| Shared mixed-class comparison poles | 3 |
| Finite-algebra selector | 1 |
| Base total | **15** |

Thus a certificate with J additional ordinary rational coordinates
beyond the retained encoder would give 15+J. In particular J<=3
would give 18, and J<=2 would give 17. These are targets, not
defining-polynomial bounds. There is no new finite-root or guard
cost in F itself. The point and pole algebra before adding the
certificate is the same as in the mixed-carrier parent.

It is not legitimate to replace (3) by global integrality of F.
Indeed if \(F\in\mathbb Z\setminus\{0\}\) then, at the real place,
\(|g_T|\ge2^{1/4}\) (the doubled points lie on the real identity
component). Therefore
\[
 h(F)=\log|F|\le2h(g_Q)+O(1),\qquad
 h(g_T)\le2h(g_Q)+h(F)\le4h(g_Q)+O(1).
\]
Canonical height comparison gives \(j^2\le4c^2+O(1)\). On the
other hand F integral gives \(E(c,j)=B_c^\circ\), so (1) implies
\(\log|j|\ge q_rc^2-o(c^2)\). These inequalities are incompatible
for sufficiently large |c|. Foreign denominators are not a
technical nuisance that can be removed by strengthening the
certificate indiscriminately: localization is essential.

## 3. What adding F to the existing comparison poles actually does

Use the physical source notation of the
[18/20 mixed-pole source](../mixed_pole_odd_mass_20261125/README.md)
and the [mixed-carrier transfer](../mixed_carrier_all_depth_20261204/README.md).
For the two scales write \(R_i\) for the contact weights,
\(Q_i=\rho R_i\), and \(e_i=4Q_i/\operatorname{Tr}(W_i^{-1})^2\).
The three shared pole parameters exclude negative odd valuations
of the actual e_i outside fixed exceptions.

For any fixed tag \(k_F\ge1\), append F as another scalar test,
with the existing scalar normalization. The new factor in W_i is
\[
 \mathcal F_i
 =1+\frac{R_i^{2k_F}}{Q_i^{2k_F-1}}
        \left(\frac{R_iF}{1+R_iF}\right)^2
 =1+\frac{R_i}{\rho^{2k_F-1}}
        \left(\frac{R_iF}{1+R_iF}\right)^2. \tag{4}
\]
Guard the indicated divisions. The nonconstant term has odd
valuation whenever \(v_p(Q_i)\) is odd. Its inverse is integral,
with residue 0 or 1, just like the original factors. At a retained
odd scalar prime, the old scalar-unit alternative gives an i with
R_i a unit. The same pole argument forces \(\nu=v_p(\rho)>0\),
and at least one slot has product valuation greater than
\(-\nu/2\). Every individual factor has nonpositive valuation,
so (4) gives
\[
 2v_p(R_iF/(1+R_iF))>(2k_F-3/2)\nu.
\]
The right side is positive, which forces \(v_p(F)>0\) and
\[
 v_p(F)>(k_F-3/4)\nu. \tag{5}
\]
Thus the extra factor rigorously enforces an all-depth gain at the
**scalar odd-support primes**, not just a parity test on F.

At a selected ordinary contact prime with \(v_p(R_i)=1\),
rho and F units, the nonconstant term in (4) has valuation
\(2(k_F+1)-(2k_F-1)=3\). The new factor is congruent to one in
both slots. This is the positive compatibility needed for the
actual comparison-pole realization. The prime supplier may avoid
the numerator and denominator of the already fixed F.

This interface uses no new ordinary witness. It still leaves the
main question open: the consumed primes need not account for a
sufficient part of \(B_c^\circ\).

## 4. A global counterfamily for this shared-pole extension

The following is conditional only on the same retained prime
supplier and mixed-class realization used by the parent. It
constructs actual accepted tuples of the augmented circuit
(4), not just synthetic local valuation profiles. It is not a
counterexample to integrality of its external input.

Fix an integer input with the parent's permitted root label
\(n=\tau\), and fix the source exponent L and scalar rho. Fix the
tag \(k_F\). There exist a fixed positive integer m and arbitrarily
large positive indices c with actual shared-pole witnesses for
the parent comparison circuit plus (4), for which
\[
 j=mc,\qquad E(c,j)=\gcd(B_c^\circ,m)\le m. \tag{6}
\]
In fact all odd-support primes of the two physical pole inputs
outside the fixed exceptional set have \(v_p(F)\ge0\) on these
tuples. Thus even imposing this latter, stronger arithmetic
condition on the consumed support, while preserving the original
source preparation, would not yield (3).

To construct the family, take the finite set of preparation
primes to contain the original fixed places and the entire
support of the now fixed rho, including the marker primes.
Choose H_r and a preliminary Q_0 by the parent scalar
preparation, deep in the rational carrier formal groups there,
and fix an index progression for c preserving these depths and
the required scalar tests. These are finite open conditions,
so the progression can be chosen by increasing its modulus.
In particular the depth of Q is fixed at each of these primes.

Choose m so divisible at those finitely many primes that
T=[m]Q has F of sufficiently large positive valuation there.
The local multiplication formula gives \(t=a+v_p(m)\)
on the deep formal groups (or use entry into a sufficiently
deep subgroup at a fixed bad place). Hence
\(v_p(F)=v_p(m)-a\); every fixed-place requirement on (4),
including closeness to 1 after the slope is chosen polar,
is available by enlarging m. It is fixed before c varies.

There is also a compatible real preparation. Keep H_r in
its original nonidentity real neighborhood. Enlarge m by
a further positive integer factor. The real identity component
of E_r is a circle, so there is a nonidentity real m-torsion
point Q_* in any prescribed neighborhood of O. Choose it
sufficiently close to O that the original scalar tests involving
Q pass in a neighborhood of Q_*. When Q approaches this
particular Q_*, T=[m]Q approaches O while g_Q stays bounded
on a sufficiently small neighborhood of Q_*. Thus F tends
to zero at the real place. Since P_r is nontorsion, the multiples
in the fixed index progression are dense in this circle and
give arbitrarily large c in the required neighborhood. Use
positive signs for the real square-abscissa roots. All
nonvanishing guards hold by the old neighborhood conditions
and the actual nonidentity multiples; (4) tends to one
when the real slope is made large after F has been fixed.

For each such c, fix Q,T,H_r,N and the mixed aggregate V before
using the prime supplier. Its bounded-at-seven scale rechart
is unchanged, so the 7-adic position separation and all-sign
preparation remain available. Include the support of F, Q's
and T's coordinate denominators and the already fixed scalar
tests in the finite avoidance outside the separately handled
preparation primes. Choose the ordinary contact primes by the
parent theorem, and the K-reference H and U=[n]H by its
simultaneous reference CRT. At every selected prime F is
a unit; the new factor has residue one by Section 3.
At scalar and fixed places the earlier choice of m and the
polar slope make the new factors as close to one as needed.
The real preparation also preserves the strict real pole range.

The exact contact squareclass identities of the parent imply
that the raw odd support of each Q_i is contained in the
scalar support and the selected primes of its list. The
new factors are followed by the same trace-square normalization,
so no new odd support is introduced. Every required odd prime
has the prepared positive valuation; the foreign primes of
even raw depth remain even. The marker-menu and complementary
class arguments of the simultaneous mixed-class theorem
therefore apply to the actual new pole inputs: their prescribed
fixed residues and squareclasses are unchanged, and the
eleven-entry menu avoids the ten opposite-list primes exactly
as before. This gives actual rational shared pole witnesses.
The argument uses the parent's retained global realization
theorem, not an inference from local checks.

Finally, at every source prime outside the fixed exceptions
the formal multiplication identity gives \(t=a+v_p(m)\).
Substitute in (2) to get \(v_p(E)=\min(a,v_p(m))\), proving
(6). The full source denominator mass grows quadratically in
c on this unbounded family, but the certified gain is bounded
by log m. In particular neither a positive quadratic margin
nor even an unbounded gcd gain follows from (4). The same
construction works for any finite list of fixed positive
powers of F with fixed scalar tags, by making F sufficiently
small at the fixed places and a unit at the selected primes.

The failure is specific to these support-preserving
extensions. A predicate changing the raw odd support through
new unbounded auxiliary geometry is not covered.

## 5. Two additional restrictions on candidate certificates

### Finite covers cannot force even an unbounded gcd gain cofinally

This strengthens the [earlier finite-cover obstruction](../all_depth_growth_tradeoff_20261125/finite_cover_obstruction.md)
for this weaker target on the rational carrier. Suppose a fixed
finite menu of guarded algebraic predicates, after fixing Q,
has remaining witnesses on curve components finite over T
with degree bounded by a fixed D. Allow finitely many additional
bounded-height rational parameters before fixing the components:
for each fixed Q their choices are finite by Northcott.
Assume all rational points of the indicated guarded open
components are accepted, and the predicate has infinitely many
distinct accepted T for arbitrarily large |c|. No external
local selection of accepted points is included in this hypothesis.

On a component with infinitely many rational points and a
nonconstant map to the T-curve, its smooth projective
normalization has genus at least one by Riemann--Hurwitz and
at most one by Faltings. Components not geometrically integral
over Q contribute rational points only in the finite
intersections of conjugate curve components; choose a
geometrically integral component with infinitely many lifts.
A rational point gives it an elliptic curve structure. The map
to E_r is an isogeny followed by translation, of degree d<=D.
By its dual isogeny the image of the guarded rational points
contains all but finitely many points of an index progression
\(j=j_0+dt\), \(t\in\mathbb Z\). The deleted guards remove
only finitely many points from this nonconstant orbit.

For each retained source prime p choose t by CRT so that
\(v_p(j_0+dt)\le v_p(d)\). If \(v_p(j_0)<v_p(d)\)
this is automatic; otherwise avoid the one residue of t
that makes \((j_0+dt)/p^{v_p(d)}\) zero modulo p.
The same reasoning applies to j_0=0. The conditions leave an
infinite progression of t; avoid the finitely many removed
points and j=0. At this accepted j, (2) and the formal
logarithm give \(v_p(E(c,j))\le v_p(j)\le v_p(d)\).
Therefore \(E(c,j)\mid d\) and
\[
 \log E(c,j)\le\log D.
\]
This is a constant bound, not only an \(O(\log|c|)\) bound.
Consequently such finite-cover constructions cannot force any
uniform unbounded gcd gain at arbitrarily large c while
retaining cofinal completeness. This does not apply to a
predicate in which the free slope, the mixed-class pole
witnesses or other auxiliary geometry vary with T in a
positive-dimensional fiber. It also does not exclude
noncofinal completeness. Additional rationality or local
selection conditions not encoded by the cover must not be
silently treated as guards.

### Fixed rational functions do not resolve even depths locally

Along a fixed multiplier graph \(T=[m]Q\), any finite list of
nonzero rational functions of Q,T restricts to rational
functions on E_r (provided the restrictions are defined and
nonzero). At O their Laurent expansions in a formal parameter
have a leading nonzero rational coefficient and an integral
order. Outside a fixed finite set of primes, sufficiently deep
formal Q therefore gives valuation exactly that order times
the formal depth. This follows by clearing the fixed numerator
and denominator polynomials and applying their formal
expansions; the leading coefficients and bad primes are the
only fixed exclusions. At arbitrarily deep even depths, all
these valuations are even. For p not dividing m the local
gain (2) is zero. Such depths occur on actual cyclic
multiples by formal entry and multiplication by powers of p.
A fixed finite collection of these raw squareclass weights
cannot by parity alone detect this local deficit. This is
a local obstruction, not a global statement that all their
associated covers have rational points or that the invisible
prime mass is asymptotically full.

## 6. Reproduction and status

Run the standard-library checker:
```sh
python -B papers/elliptic_divisibility/localized_gcd_20261204/check.py
```

It was executed using exact Fraction arithmetic, with 34,716
local depth profiles, 324 actual elliptic gcd-divisibility
pairs, 108 actual fixed-multiplier pairs, 175,000 scalar
factor profiles and 10,100 CRT progression fixtures.
The exact actual point Q=T=[5]P_r has depth two at p=5
and zero gain. The checker verifies the arithmetic steps,
not the inherited modular height, prime supplier, mixed-class
realization or Faltings theorems.

The next target is a genuinely coupled rational certificate
of (3), using at most three additional ordinary coordinates.
It must either change the consumed support in a way that
captures a growing mass at arbitrary depths, or exploit a
global arithmetic restriction not captured by the
support-preserving or finite-cover schemes above. No record
is changed.
