# Review of Carbon's 7 December submissions

Reviewed source: [Antigravity 6ad90e72](https://github.com/JoseBrox/diophantine-z-q_improvements/commit/6ad90e72ac7103cfc2079ddb9ec186fee9c8f418).
Carbon is credited for the original reciprocal-cover reduction, the six-coordinate reference chart application, the mixed 86-variable architecture, the proposed Laurent search, and the dyadic extension discussed below. The present lead-agent review preserves the original 141 package and the original 86 circuit snapshot without attributing the subsequent corrections to Carbon.

## Disposition

* **141 specified:** imported the complete original package with attribution. Independent exact coefficient expansion at exponent 84 agrees with the submitted ASCII polynomial and SHA256; the inherited rows agree with the 142 system under coordinate renumbering except for the indicated outer-cover transformation. The reciprocal substitution and its degenerate boundary can be recovered as in Carbon's endpoint proof. [Our 140 continuation](../../computation/three_label_specified140_20261207/README.md) removes one more variable and proves the sharper numerical endpoint 82 under the same retained arithmetic inputs. The exact expansions and endpoint inequalities were verified; this is not an independent proof of all the inherited arithmetic sources.
* **Mixed 86 base:** the new v40 reference application and ordinary-gate compilation are useful. The scalar parity claim is false. An exact example at 29 on actual rational carrier points disproves the local inference. [Our corrected 84 base](../../computation/mixed_base84_20261207/README.md) uses abscissa ratios, establishes the repaired local extraction, and states the remaining growth requirement. The uncorrected 86 is not accepted as a sound base.
* **Laurent search:** Carbon's finite monomial search for 121 possible guarded pivots (41 constant, 80 unit-multiplied) is a useful proposed extension of the earlier 46 direct pivots. The degree computation minimizes over representations in the existing Laurent unit registers; it is restricted to single-pivot elimination and these unit reweightings, not general nonlinear substitutions or changes of comparison architecture. The submitted entire checker was not independently replayed in this review. No unconditional lower bound on the number of variables follows.
* **Dyadic note:** the formal-logarithm isometry and clipped dyadic inequality are sound after the correction below. The claims about all denominators, binary forms and necessity of particular carriers are narrowed. We integrate the corrected results in this review rather than copying the uncorrected theorem statements.

## Corrected dyadic clipping (credited to Carbon)

For the curve \(y^2=x^3-2x\), with parameter \(Z=-x/y\),
\[
 \log_{\hat E}(Z)=\sum_{i\ge0}
       \frac{(-1)^i\binom{2i}{i}2^i}{4i+1}Z^{4i+1}.
\]
For \(v_2(Z)=k\ge1\) every term with \(i\ge1\) has valuation
at least \(5k+2\), because \(v_2(\binom{2i}{i})\ge1\).
This gives an isometry on the formal disk; the nonlinear part is a strict contraction, giving its inverse there. The multiplication identity follows from the formal group logarithm. It agrees with the isometry already used in the project's earlier all-depth source. For points of the doubled cyclic subgroup with negative \(g\)-valuations,
\(-v_2(g_c/g_j)=v_2(c)-v_2(j)\); the common logarithm factor cancels. In general one should use a common entry multiple before writing the formal logarithm of a generator.

In the notation of [late_quaternion.md](../../papers/elliptic_divisibility/high_precision_receiver_20261207/late_quaternion.md),
put
\[
 d=\frac{64a}{(1-a)^2},\quad e=\frac{64b}{(1-b)^2},
 \quad A=v_2(d),\ B'=v_2(e),\quad
 \phi(z)=(1-dz^2)^{-1},
\]
\[
 h=g_c/g_j,\quad L=\phi(g_j)^2-d\phi(h)^2,\quad
 T=t_0+2^8d^2e\tau^{2D}L .
\]
When \((a,b)_2=-1\), both \(d,e\) are nonsquare, \(A,B'\ge2\).
A norm-one quaternion in a local division algebra has integral
trace: its valuation is zero in the division-algebra valuation
and it lies in the maximal order. **It does not follow that its
discriminant belongs to the squareclass of \(d/4\).**
For example in the division algebra \((-2,-1)_2\), the generator
with square \(-1\) has norm 1 and trace 0, with discriminant \(-4\),
not of squareclass \(-2\). Carbon's claimed particular discriminant
class for arbitrary witnesses is replaced here by trace integrality.
The central \(t_0\) is integral by its formula.

At a tie of valuations in \(1-dz^2\), its unit parts differ
by valuation 1 or 2, since the nonsquare unit part of \(d\)
is \(3,5\) or \(7\bmod8\). Consequently
\[
 v_2(\phi(z))\le\max(0,-A-2v_2(z)),\qquad
 v_2(L)\le \min(2v_2(\phi(g_j)),A+2v_2(\phi(h)))+2 .
\]
Let \(t=(-v_2(\tau))_+\).
The integral difference \(T-t_0\) gives
\[
 10+2A+B'-2Dt+\min(2v_2(\phi(g_j)),A+2v_2(\phi(h)))\ge0.
\]
If \(2Dt>10+3A+B'\), both clipped valuations are positive.
Expanding their bounds yields
\[
 -4v_2(g_j)\ge2Dt-B'-10,\qquad
 -4v_2(h)\ge2Dt-A-B'-10 .
\]
Both carrier points are formal and their entry depths cancel,
giving
\[
 \bigl(Dt-(10+3A+B')/2\bigr)_+\le2\max(0,v_2(c/j)).
\]
When the hypothesis fails this inequality is trivial. Thus the
dyadic extension of the late-parameter inequality is valid,
including even depths. The local completeness proof for the
central target discriminant is a different assertion and is
unchanged.

For any fixed finite \(S\) containing 2, Carbon's explicit quaternion
ramifying at \(S\) and infinity is obtained by enlarging \(S\) to \(S'\)
so it has an even number of odd primes, taking
\(a=-2\prod_{p\in S'\setminus\{2\}}p\), and \(b=-q_0\), where
\(q_0\equiv3\bmod8\) is a prime outside \(S'\) and \(-q_0\) is a
nonsquare modulo each odd prime of \(S'\). CRT and Dirichlet give
such a prime. The Hilbert symbols at the prescribed places are
\(-1\), at the other primes except \(q_0\) they are 1, and
reciprocity gives 1 at \(q_0\). Summing the dyadic and odd penalties
and the inherited archimedean estimate gives
\[
 h_S(\tau)\le (2+C_\infty)U_B/D+O_{S,D}(1).
\]
The two extra rational witnesses of the late quaternion certificate
give this test within 16 ordinary variables. The coefficient is
independent of \(|S|\). This is a fixed-place bound, not a way of
making the ramification set follow an arbitrary input.

**Direction of the odd-mass inequality.** The high-precision
receiver gives a *lower* bound for \(U_B=\log B\) in terms of odd
mass, not Carbon's stated upper bound. In the three-linear-factor
shifted branch, for example,
\(5J(k-1)\log O_S(b)\le\log R\le U_B\), with \(R\) the reduced
numerator of \(c/j\). On false inputs the receiver gives
\(U_B\le h(\tau)/((2-1/k)s-1)+O_s(\log(2+h(\tau)))\).
Thus the two tests together make the fixed-place and exterior odd
mass an arbitrarily small fraction of \(h(\tau)\) on high false
inputs. They exclude domains in which that fraction is bounded
below by a prescribed positive number; finitely many remaining
bounded-height false inputs may be removed by the parent's finite
nonvanishing guard. They do not prove global 16-variable exactness.

## Corrected scopes of the structural obstructions

1. Carbon's double-square Pell family does show that the unshifted
quantity \(h_S(1+X^2)+2\log O_S(b)\) need not dominate
\(h(1+X^2)\). The construction has \(X_k\to0\) and square denominator.
If \(3\notin S\), omit its contribution from the displayed \(S\)-height.
This is not a family of actual full receiver zeros. It is also
not an obstruction to every fixed-place test: the subsequent
[proximity checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7472871847)
specifically proposes an additional bound on the absolute logarithm of a rational function. Here \(-\log|X_k|\) itself grows proportionally to the input height.
2. The asserted bound in Carbon's Proposition 3.2 is false for
arbitrary rational combinations of binary forms. For example take
\(P_1=A,\ P_2=b,\ X=1/t^2,\ A=1,\ b=t^2\), so both odd masses are
1. The rational combination \(q'=X+1\) introduces \(t^2+1\).
For arbitrarily large primes \(p\equiv1\bmod4\) outside the fixed
set choose \(t\) lifting a root of \(-1\) modulo \(p\) but not
modulo \(p^2\). Its new numerator has odd depth at \(p\).
Also nonproportional forms need not have nonzero resultant.
A correct restricted statement factors the actual fixed rational
function into pairwise coprime irreducible homogeneous forms
(including the denominator form at infinity), with integer signed
multiplicities. Outside fixed coefficient and resultant primes, at most
one factor contributes a nonzero depth, and a full odd-depth
extraction charges its absolute multiplicity times its odd mass
if the multiplicity is odd. This is a weighted *input* mass budget,
not an equivalence with the elliptic WM hypothesis. Additional
arithmetic estimates may be available for specific inputs.
3. Carbon's EDS gcd identity away from 2 is valid, by reduction order
and formal logarithm. The ratio \(1/r^2+o(1)\) of the stated
logarithmic masses is justified for fixed positive integer ratio
\(r=c/j\) and \(|j|\to\infty\), not automatically uniformly in
growing \(r\). It rules out a particular common-denominator
inequality on those witness sequences, not every possible ordered
preparation. Formal ratios cancel a common entry-depth factor;
inhomogeneous index equations need additional calibration, but
the submitted calculation does not prove a universal necessity
of a particular calibration chart.
4. The split-place obstruction for two formal rational points
with fixed nonformal difference is correct. The rank decomposition
on a base-changed curve explains a difficulty for the specified
conjugate-reflection proposal. It is not a theorem that every
alternative moving-prime architecture needs two independent
quadratic-field points on a rank-one non-base-change curve.
5. The proposed two-pair Pell counterexample has a correct norm
unit at \(X=1/2,\ \gamma=a/2\), but its asserted congruence
\(t-z\equiv0\bmod(193^NM)^2\) is unjustified in general.
Let \(K=193^NM\), \(D_0=a^2-4\), and raise Carbon's integer
norm-one unit to a multiple of its order in
\((\mathbb Z/K^2\mathbb Z)[\sqrt{D_0}]\).
Then \(U\equiv1,\ w\equiv0\bmod K^2\).
For \(z=2w,\ t=U-1+aw\),
\[
 (t-z)/z=(a-2)/2+D_0w/[2(U+1)] .
\]
This gives \(t/z\equiv1\bmod p\) at the retained odd scalar primes
with \(p\mid a-2\). Higher depth is limited by the fixed
\(a-2\) unless other cancellation occurs. This suffices to
demonstrate the obstruction to the proposed *integer-index*
shortcut with those weaker congruences, not an actual counterexample
to every physical two-pair quartic.

## Integration and verification boundary

The research branch carries both the credited 141 package and its
140 continuation, the original 86 snapshot and corrected 84 base,
this review and reproducibility data. No raw uncorrected theorem
from the dyadic/obstruction note is promoted. The submitted
Carbon branch is left intact. Full local checkout/CI, paper builds
and the inherited global arithmetic audit were not completed
(network/DNS prevented the direct checkout). Accordingly this
integration is into the research lineage, not main or the
published record table. Neither the 107 nor the 16 global goal
has been established. The newer PR #2 proximity and semilocal-ring
checkpoints are available for further review; no blanket
acceptance of those newer claims is implied here.
