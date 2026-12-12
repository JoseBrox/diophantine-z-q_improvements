# A prime coefficient gives 42 variables through dimension three

**Theorem, conditional on Alpöge's.** There is an integer polynomial of
degree exactly four in **42 rational variables including the input**
whose first-coordinate projection is precisely \(\mathbf Z\).
The construction uses **rational-point Vojta over \(\mathbf Q\)** on varieties
of dimension at most **three**. With the
explicit version of the supplied statement it gives a terminating
choice of the coefficients. No numerical defining specialization
has been evaluated.

The [first 42-variable construction](README.md) instead uses fixed-field
Vojta through dimension five. The [sign quotient](sign.md) reduces every quadratic-point estimate here to the rational-point case. Both retain [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7),
[Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2),
the [rank-one generator](../../../docs/audits/compact_quartics_20261212/saturation.md)
and the [reviewed carrier and packet inputs](../../../docs/audits/compact_quartics_20261212/README.md).
The paired elliptic construction comes from Gabe Conant's supplied
notes with Astra 6.2 and subsequent project work. We use the intended
mathematical Vojta statements in the archive with SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`
as assumptions.

The main change is to put a prime \(\Lambda\) in the source.
Over the quadratic field it disappears by the change of variable
\(X'=\sqrt\Lambda X\). This gives a **fixed** threefold with a
canonical divisor large enough to dominate the quadratic discriminant.
There is an arithmetic cost when \(\Lambda\) divides an input
denominator. A difference-of-squares count bounds the number of
prime choices that could incur this cost. The quadratic coordinate
appears only in the proof.

## 1. Polynomial and first choices

Use exactly the [32 quadratic rows](README.md) of the smooth chart,
with the sole change
\[
 q^2q' F=B_0+8\{\kappa\Lambda^2 X_2^2+
                \Lambda(\operatorname{Tr}(\lambda hp)+6\kappa X_2)\},
 \qquad \kappa=(qq')^2.                                          \tag{1}
\]
As before \(X_2=X^2,\ p=h+s+t\). The integers \(B_0,\Lambda\)
are constants. The gate, norm offset, pole and all three contact
rows are unchanged. In particular only the input-square equation
contains the literal input. The denominator-cleared sum of squares
has coefficient one on \(X^4\).

Make the choices in [chart §§1–4](chart.md) with
\(\epsilon=10^{-5}\), using the rational-point case. Fix the list
of exceptional curves, then the second base point and the map to
\(F\). Fix the two good inert primes \(q,q'\) and the weight
\(\lambda\) as in [the first proof §2](README.md). In particular
at both places the formal leading trace unit is nonsquare and
the weight has valuation two. These choices precede \(\Lambda\).
Take the prime \(\Lambda\equiv1\bmod qq'\), outside the fixed
support, and \(B_0/8\) a square unit at both places. The proof
of even negative valuation at \(q\) and odd negative valuation at
\(q'\) applies verbatim to (1), since \(\Lambda\) is a square
unit at both primes.

On a genuine nonzero-input tuple, with \(A\) the difference point,
\[
  t_0=6+\operatorname{Tr}(\lambda x(A))/\kappa>0,\qquad
  q^2q' F=B_0+8\kappa\big((X')^4+t_0(X')^2\big).
\]
Choose \(B_0\) positive with \(B_0/(q^2q')\) larger than every
fixed real value of \(F\) excluded by the chart, including the
images of singular and intersection points of exceptional curves
when finite. The same lower bound on \(F\) holds for the zero
assignment. Impose also the finitely many congruences and exclusions
in [the canonical estimate](log3.md) for all remaining higher-degree
maps \(f=q^2q' F\). They are compatible with the inert congruences
by using fresh primes. In particular the choice is valid on every
fixed rational carrier fibre that occurs later.

## 2. Exceptional loci and comparison

The first two degree-one cases in the chart are impossible at
\(q\). Degree-one graphs tangent at \(P\) give the stronger
comparison mass in [chart §4](chart.md). The place \(q'\) excludes
maps with only even poles. For each remaining exceptional curve
of degree at least two the [canonical estimate](log3.md) puts
all possible quadratic points with sufficiently large \(\Lambda\)
on a fixed proper subset. Its dominant surfaces above the carrier
account for \(O(\sqrt{1+\log M})\) primes in \([M,2M]\).
For the remaining finite list of fixed carrier points apply the
same estimate separately on the resulting curves. This leaves
only a finite further exclusion.

Now work away from these exclusions. Write \(X=a/b\ne0\) in
lowest terms with \(b>0\), \(V=h(X')\), \(y=\tfrac12\log\Lambda\).
For an input not equal to the integer label \(m\) of the carrier,
the [uniform comparison](comparison3.md) discards another
\(O(\sqrt{1+\log M})\) primes from the source exceptional set.
At all remaining sufficiently large primes it forces
\[
 \Lambda\mid b,\qquad 1.7y\le V\le3.1y,\qquad
 h(F)\le5V,\qquad
 \sum_{p\in D}(1+\ell_p)\log p\ge2.49V-0.5y .
\]
Here \(D\) consists of the ordinary depth-one input poles away
from \(\Lambda\) where exactly one elliptic slot is polar and
\(v_p(t_0)=-2\). The depth \(\ell_p\) of cancellation is clipped
at four. The [counting lemma](count.md) with \(t=t_0,\ s_p=\ell_p\)
shows that all these possible failures together account for
\(O(M^{0.97})\) primes. In particular the number of excluded
primes is \(o(M/\log M)\). By the prime number theorem in the
fixed progression \(1\bmod qq'\), some \(\Lambda\in[M,2M]\)
survives for every sufficiently large \(M\).

For any such prime, every nonzero rational tuple therefore has
\(X=m\in\mathbf Z\). Conversely, on an integer input take the
canonical difference point before choosing the eight shifted
primes. Only the value of \(F\) changes, and its real lower
bound keeps the pencil and the contacts in the required open.
Include the new fixed support in the prepared primes. The
[ordered lifts and zero assignment](chart.md) apply with
\(F=B_0/(q^2q')\) at zero. This proves equality of the projection
with \(\mathbf Z\).

## 3. A terminating prescription

For this paragraph assume the explicit Vojta statement cited in
[the effective procedure](../../../docs/audits/compact_quartics_20261212/effective.md).
Use its §§1–2 and 4–5 for geometric searches, Weil functions and
the trace and carrier estimates. Use the [sign quotient](sign.md) for all quadratic-point estimates in
[the canonical estimate](log3.md), the dominant surfaces and
the cancellation threefold. Use relative degree one and half the
indicated error on each quotient. All applications are over \(\mathbf Q\).
Here are additional details for the present choices.

1. Enumerate the finitely presented data in length order, breaking
   ties lexicographically as in the effective procedure. Choose
   \(r,G\) by the grid tests in [the chart](chart.md). Compute
   the Vojta exceptional locus on the blowup of \(P\) before
   choosing \(P_1\) and \(N\). On the finite tangent list apply
   the same explicit procedure on the normalization with the reduced
   contact boundary. Exceptional points from that curve calculation
   give finite additional projection values excluded by \(B_0\).
   Compute good reduction conditions by clearing the certificates
   for the maps and their divisor identities. Determine the two
   formal leading directions using the first nonzero term of the
   local parameter of \([r_*]R\) at each prime, as in the first
   proof. All residue, positivity, nonsquare and critical-value
   exclusions are finite tests. Pick the first admissible \(B_0\).
2. In [the canonical proof](log3.md) take Vojta error \(1/8\)
   for the canonical lower bound. In [the comparison](comparison3.md)
   make the coefficients of the error terms at most \(10^{-4}\)
   as displayed. This may be done by successively halving the
   positive rational errors in the surface and threefold calls
   until the summed linear bounds meet those budgets. The surface
   excess and simultaneous-pole coefficients tend to zero, and
   the ample-height multiplier in the threefold call is fixed.
   All intersections, missing loci and additive constants are
   processed as in the effective procedure. For the source
   threefold use the bound on the **whole** discrepancy from its
   five blowups, including the first blowup. The sign quotient contributes
   at most \(y\) plus a computable fixed error. In the source-exception case
   record the fixed trace supports and include their costs in
   the additive constant. Compute an upper bound for
   \(m^2/(1+H+V)\) using the explicit carrier estimate.
3. Compute a lower threshold for \(y\) in all comparisons by
   rounding errors upwards. In particular terms
   \(C(1+\log(2+H+V))\) can be bounded by a fixed computable
   multiple of \(1+\sqrt{H+V}\). Eventually this is less than
   \(10^{-4}(H+V)\). After \(H\le5V\), it suffices to absorb the
   remaining bounded and logarithmic costs in \(0.001V\), with
   room in the stated \(2.49\) coefficient. Increase the initial
   dyadic interval past all resulting thresholds and fixed
   forbidden primes.
4. In each successive dyadic interval enumerate primes of the
   required class in increasing order. Remove the possible primes
   on all the exceptional surfaces by the **finite fibre** procedure
   in [the last section of the canonical proof](log3.md).
   For the remaining count one can enumerate a superset directly.
   For each candidate prime enumerate all torsion translates and
   labels in the computed square-root bound, and reduced \(a,b\)
   with \(1\le |a|,b\le(2M)^3\). This box contains every possibility
   above since \(\log b\le V+y\le4.1y\). Keep only the range and
   congruence tests of [the counting lemma](count.md), enumerating
   the finite choices \(D,(s_p)\) from the trace denominator if
   necessary. Use the actual height cutoff \(h(t_0)\le9V+C\)
   with \(C\) rounded up to the logarithm of an integer. The
   inequalities involving logarithms with rational multipliers
   are decidable by clearing exponents and comparing integers.
   For the label bound one may round \(\log(2M)\) up to the binary
   digit length of \(2M\), preserving the order of growth.
   Discard a prime if any possibility passes all the tests.
   The counting lemma applies to this superset as well. Choose
   the first prime left. The preceding asymptotic argument proves
   termination without a numerical prime-distribution threshold.

Finally output (1) with the other 31 rows and the sum of their
cleared squares. The explicit assumption supplies an algorithm,
with no claim that its tower sizes are practical. The
[algebraic checker](check3.py) uses small illustrative fixtures.
It does not evaluate these geometric searches or certify any of
its fixtures as defining.

## 4. Integer tests for the final search

Here is one implementation of the last two steps. Fix an integer
\(C\ge10^4\) bounding the additive errors in comparison (1)–(3),
in (4) with the logarithmic term written as
\(\tfrac12\log(1+|m|)\), and in \(h(t_0)\le H+4V+C\).
Also take \(m^2\le C(1+H+V)\). With \(\delta=10^{-4}\),
\[
 \tfrac12\log(1+|m|)\le C+\tfrac12\sqrt{H+V}
                   \le 2C+\delta(H+V).
\]
For \(y\ge10^4 C\), comparison (2) and (4) yield
\((1-3\delta)H\le(4+2\delta)V+4C\), so \(H\le5V\).
Writing \(U_*\) for the applicable upper bound on the numerator
and congruence costs, comparison (1) and (4) give
\[
 J\ge4V-U_*-3\delta H-2\delta V-4C
   \ge4V-U_*-0.0021V,\qquad J\le2.0007V+y .
\]
This suffices for the stated ranges.

For \(M=2^j\) in the search enumerate \(m^2\le C(1+10(j+1))\)
and all torsion translates, omitting the identity before computing the trace. For each prime test reduced \(a,b\)
with \(\Lambda\mid b,\ |a|^{20}\le\Lambda^{31}\) and
\(b^{20}\le\Lambda^{41}\). Put \(P=\max(a^2,b^2/\Lambda)\).
Retain only
\[
 \Lambda^{17}\le P^{10}\le\Lambda^{31},\qquad
 H_{\rm mult}(t_0)^2\le P^9\,2^{4C},
\]
where \(H_{\rm mult}\) is the multiplicative height. Use all
\(p\ne\Lambda\) with \(v_p(b)=1,\ v_p(t_0)=-2\), and set
\(s_p=\min(4,2+v_p(\Lambda X^2+t_0))\). These are nonnegative
and meet the counting lemma's local conditions. It suffices to
discard the prime if any retained tuple satisfies
\[
        \left(\prod_p p^{1+s_p}\right)^{200}\Lambda^{50}\ge P^{249}.
\]
Indeed \(P=\exp(2V)\) and the extra primes can only increase the
left side. These tests are a superset of the required exclusions
and still satisfy the counting lemma with an enlarged fixed
constant. The procedure does not have to evaluate the asymptotic
constant in its divisor bound.

Run `python -B papers/conditional_few_variables/smooth_quartic42_20261212/check3.py`
from the repository root. The three fixtures each give 42 coordinates,
32 quadrics and 1,165 monomials at exact degree four and content one.
The checks include 24 zero assignments, 75 modular evaluations,
4,504 denominator cases, 14,950 pair-count profiles and the exact
rational exponents. The arithmetic proof is required for the
unbounded statements.
