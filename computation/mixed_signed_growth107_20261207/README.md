# Signed source-prime growth at the same 107 coordinates

Date: 2026-12-07. **Conditional research circuit**, not an unconditional
definition of the integers. This strengthens the earlier
[mixed growth circuit](../mixed_growth107_20261207/README.md), which
builds on Carbon's mixed-carrier architecture and the repaired 84 base.

Keep the 94-coordinate scalar/ordinary base and the three quadratic trace
tests with a in {-1,-2,5}, central traces t_a=0,2/3,-3. Use exactly the
same 13 additional registers, but change the interpretation of K:
\[
 g_cK=\eta_j^2,\qquad
 Q_a=V_a^2-aW_a^2,\qquad
 (t_a x_j+K)^2-4x_j^2=aU_a^2+g_jQ_a.
\]
Here x_j=g_j^2 and eta_j^2=x_j^2-2 are already stored in the base.
All seven rows are quadrics, after clearing the fixed denominators.
Since x_j is nonzero, division by x_j^2 identifies the trace equation
with the norm-one criterion in (a,g_j), with coordinates
U_a/x_j,V_a/x_j,W_a/x_j. Its trace is now
\[
 t_a+\frac{K}{x_j}
 =t_a+\frac{g_j^2-2/g_j^2}{g_c}.
\]
Thus we add the reciprocal pole of the source at zero without adding
an inverse register. In the actual circuit the source and scalar
registers are unchanged; only the K row and three trace rows change.

## Full depth on both detected supports

Fix an odd prime outside the original finite exception set. Write
b=|v_p(g_j)|>0, and suppose b is odd and some a has (a|p)=-1.
Then (a,g_j) is division, by the local Hilbert-symbol formula. The
norm-one trace is integral; t_a is integral at this prime. In either
sign of v_p(g_j), the two terms g_j^2 and -2/g_j^2 have distinct
valuations +2b and -2b, so
\[
 v_p(g_j^2-2/g_j^2)=-2b,\qquad v_p(g_c)\le -2b.
\]
For a denominator prime, W_j is formal of depth b. For a numerator
prime W_j reduces to the rational two-torsion (0,0). Its translate
by this torsion has abscissa -2/x_j, of valuation -2b. Consequently
[2]W_j is formal of depth b: doubling on the formal group at an
odd good prime preserves depth, and kills the translate.
Likewise [2]W_c is formal of depth a_c=-v_p(g_c)>=2b.
Cancel the common formal entry depth by the isometric formal logarithm
on [2]W_c and [2]W_j. This proves
\[
 v_p(c)-v_p(j)=a_c-b\ge b.
\]
There is no assertion about an individual moving prime's initial
entry depth. In particular with r=|c|/gcd(|c|,|j|),
\[
 \log r\ge {\cal L}_{\pm}(j):=
 \sum_{\substack{p\notin S,\; |v_p(g_j)|>0\ {\rm odd}\\
             \exists a\in\{-1,-2,5\}:(a|p)=-1}}
 |v_p(g_j)|\log p .
\]
This pointwise dominates the previous denominator-only L(j). For a
numerator prime of g_j the point equation implies (-2|p)=1; the
other two fixed fields can still ramify there. We do not infer a mass
lower bound from the density of the three characters' union.

## Ordered completeness and remaining premise

First prepare the old W_h and W_j with the necessary relative scalar
depths, and choose g_j>0. Fix this source before choosing W_c.
The three quaternion algebras are now fixed and split over R. Choose
W_c along multiples with arbitrarily deep formal neighborhoods at
their finitely many finite ramification places and the old scalar
places. The new trace perturbation (g_j^2-2/g_j^2)/g_c tends to zero
at every such place. The nonzero discriminant of the central trace
has the nonsquare class of a there. Local-global quadratic-field
embedding supplies the norm-one trace witnesses, or use a companion
matrix in the split case. Scaling their three coordinates by x_j and
introducing the norm register gives precisely the displayed quadrics.
The previously ordered aggregate and prime-supply construction can
then be used unchanged. This establishes integer completeness under
the same retained geometric and arithmetic inputs as the parent.

The same absolute index and reduced-index anchors hold:
193^{N+18} M^{18} divides j, and 193^{N+19} M^{19} divides r.
The false-comparison upper bound remains log B << 1+M log(2M).
It is therefore sufficient to replace the old (G) by the weaker
condition
\[
 ({\rm G}_{\pm})\qquad {\cal L}_{\pm}(j)\ge\kappa |j|^\eta
 \quad\text{for all sufficiently large } |j|,
 \quad\eta>1/18,\quad\kappa>0.
\]
As before, a version restricted to actual scalar-admissible indices
would suffice. This follows by exactly the previous comparison
M^{18 eta} versus M log(2M) and the large fixed 193 anchor.
No such bound is established here. Odd numerator and denominator
mass can both lie in completely split primes, or in even depths;
neither problem is resolved by the new trace. Thus this variant is
not an unconditional 107-variable record.

## Reproduction

Run node computation/mixed_signed_growth107_20261207/build.mjs
from the repository root. The exact expansion at N=20 has
107 coordinates, 87 quadratic residuals, degree four, 1012 nonzero
monomials, maximum coefficient 608 bits, full coordinate support,
and content one. This is a fixture, not a certified defining member.
The table is obtained from the pinned 107 parent by the four row
replacements; the expansion and census were executed independently
in exact integer arithmetic during the review. The global mass
premise remains open.
