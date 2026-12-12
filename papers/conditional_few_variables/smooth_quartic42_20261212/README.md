# An integer-defining quartic in 42 rational variables

The [prime-coefficient version](three.md) also gives 42 variables through dimension three using only rational-point Vojta over the rationals, with a terminating prescription under explicit Vojta. This page presents the fixed-field version.

**Theorem, conditional on Alpöge's.** There is an integer polynomial of
exact degree four in **42 rational variables including the input** whose
first-coordinate projection over \(\mathbf Q\) is exactly \(\mathbf Z\).
The coefficient choices here are qualitative. We use reduced-boundary
truncated Vojta for points over fixed number fields in dimensions at
most **five**, and the retained external arithmetic results in the
[carrier audit](../../../docs/audits/compact_quartics_20261212/README.md).
The [43-variable proof](../compact_six_line_43_dimension_three_20261211/README.md)
uses only dimension three. The new result improves the variable count
when the full package is available.

The included Vojta assumption is the intended fixed-field part of
`VojtaBothDegrees` in the archive with SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
We use the [generator certificate](../../../docs/audits/compact_quartics_20261212/saturation.md)
and retain [Sun v5 Theorem 7.1](https://arxiv.org/html/2610.20691v5#S7)
and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2).
As in the parent, the construction relies on the arithmetic of the
paired points in Gabe Conant's supplied notes with Astra 6.2 and
subsequent project work. The analytic input theorems are used as
external results. No numerical defining specialization is certified.

The saving comes from a rational quadric surface. Eight contact lines
on it can be evaluated with a single product register. The main
difficulty is that a Vojta inequality on this surface can omit
entire curves. We arrange for the degree-one curves either to give
enough comparison primes or to fail at one inert prime. A second
inert prime and two independently chosen integer powers eliminate
the higher-degree curves. This uses a [logarithmic volume form](log.md)
and a [specialization of a constant curve](no_section.md).

## 1. Polynomial prescription

Use the ordered rows of the [43-coordinate parent](../compact_six_line_43_dimension_three_20261211/check.mjs).
Keep coordinates 1–38, with literal input \(X\) at 1, \(X_2=X^2\)
at 26, \(W_s\) at 27–28, \(T_p\) at 29, seven pole variables at
30–36 and \(D_s,u\) at 37–38. Use the same \(q\) in the receiver.
Replace the five final coordinates by \(F,z,T_c,Q\) at 39–42.
The bilinear chart coordinate called \(T\) in [§2 of the chart](chart.md)
is denoted by \(T_c\) here. The integer power \(T\) below is a
**coefficient**.

Keep all 24 parent rows outside the following nine names.
Replace `source.F` by
\[
 q^2q' F=B+8\{\kappa X_2^2+
       T(\operatorname{Tr}(\lambda hp)+6\kappa X_2)\},\qquad
 \kappa=(qq')^2,\quad p=h+s+t .                                      \tag{1}
\]
Replace `source.den`, `contact.T`, `contact.Q`, `contact.value`
by the three quadrics of the chart
\[
 m_{00}m_{11}=m_{01}m_{10},\qquad
 LQ=l_1l_2,\qquad Lu=5qC_0 Q(Q+3l_4+l_1).
\]
Here all \(m_{ij},l_i,L\) are affine in \(F,z,T_c\).
Replace `sharedD` by
\[
 D_s\operatorname{Tr}W_s=\operatorname{Nm}(W_s-qu)+(q-q^2)u^2 .
\]
In `projective.plus`, `projective.minus`, `projective.UV` replace
the old \(D\) by \(L\). The old gate \((T_p-u)(qu+D_s)=u\)
and both pole square equations remain unchanged.

Clear each rational row by a positive common denominator, using
the least one for the input-square row, and add the squares.
This gives \(24+1+3+1+3=32\) quadratic residuals. The only occurrence
of coordinate 1 is in \(X_2-X^2\), so the coefficient of \(X^4\)
is one. This proves primitivity and exact degree for every allowed
choice of constants. The [checker](check.py) implements the recipe
at illustrative parameters.

## 2. Order of choice and the two inert primes

First choose \(P,G\) and apply surface Vojta in
[chart §§1–4](chart.md), with \(\epsilon=1/400\). Then choose the
second base point \(P_1\) and \(N\) as there. This fixes the
projection \(F=N/G\) and the finite list of exceptional curves.
On each normalization retain the actual map to \(F\).
Omit singular and intersection points by excluding their finitely
many finite \(F\)-values, along with constant components. All
these exclusions will hold by the real bound below.

Next choose distinct sufficiently large primes \(q,q'\equiv5\bmod8\)
with \(q\equiv1\bmod7\), meeting the chart good-reduction conditions.
Require also good reduction of all the maps to \(F\), including
their pole divisors with multiplicities, at \(q'\). This removes
only finitely many primes. Choose the asymmetric split auxiliary
prime \(\ell\) and trace weight \(\lambda\) as in the
[threefold source](../compact_six_line_43_dimension_three_20261211/README.md),
with the following local specifications in place of its inert weight.
Keep both real embeddings of \(\lambda\) in \((0,1)\) and the
prescribed odd and zero valuations at the two primes above \(\ell\).

On the nonzero-input point chart the difference
\(A=U-V=[m]R+\text{torsion}\) is nonidentity and \(hp=X^2x(A)\).
Write \(t_\lambda=\operatorname{Tr}(\lambda x(A))\). At each of
\(p_*=q,q'\) take the weight of valuation two so that on every
formal difference point the trace has even valuation and nonsquare
leading residue. To justify this prescription, let \(r_*\) be the
reduction order of \(R\). Doubling kills the torsion of \(A\).
For a formal \(A\), the logarithm of \([2r_*]A\) is
\(2m\log_E([r_*]R)\). Hence \(\log_E A\) is a rational multiple of
one nonzero local direction. The formal parameter has the same
leading term as this logarithm. The leading abscissa is its inverse
square, so after removing powers of \(p_*\) its direction is fixed
up to a rational square unit. Nondegeneracy of the residue trace
pairing lets us prescribe a nonsquare nonzero pairing with that
direction. A nonidentity formal point cannot be torsion here.
Off the formal group the abscissa is integral and the trace has
valuation at least two. All weight conditions are simultaneous by
weak approximation.

Prescribe \(B/8\) to be a square unit at both primes and \(T\) to
be a positive square integer prime to both. The valuation of the
right side of (1) is even and nonpositive at both primes. Indeed,
after division by eight, \(B/8\) and \(\kappa X^4\) have distinct
valuations \(0,2+4v(X)\) and square leading residues. The shifted
term \(6\kappa TX^2\) has strictly larger valuation than the smaller
of these. A competing trace term can tie the minimum only on the
formal branch, where it has nonsquare leading residue. Since
\(-1\) is a square at both primes this cannot cancel the minimum.
Consequently
\[
       v_q(F)<0\text{ is even},\qquad v_{q'}(F)<0\text{ is odd}.       \tag{2}
\]
At \(q\) this eliminates the first two degree-one cases by
[chart §5](chart.md). At \(q'\) it eliminates every exceptional
curve whose map to \(F\) has only even pole orders. Indeed, after
an unramified extension separating the poles, the pulled-back
polar divisor on a good model gives an even local depth at any
point reducing to one of them.

For the remaining curves of degree at least two, use
[the two-power choice](log.md) with \(f=q^2q' F\). The unscaled
map was the one used for good reduction at \(q'\). The proof applies
Vojta in dimension five and uses Kawamata's structure theorem and
Mordell–Lang. The [specialization lemma](no_section.md) supplies
the required exclusion after every isogeny, including for fixed
carrier points. It follows that one can fix a positive square
\(T=p_T^j\) and then take \(B=B_0+p_w^n\) arbitrarily large subject
to the prescribed congruences, avoiding **all** these exceptional
curves simultaneously. Choose the two primes distinct and outside
the earlier finite support. The height constants used next may
depend on the frozen \(T\).

## 3. Soundness and completeness

Both real abscissae are bounded below by the corresponding negative
roots, so \(6+t_\lambda/\kappa>0\). Thus \(F\ge B/(q^2q')\).
For \(X\ne0\) the [audited point and receiver equations](../../../docs/audits/compact_quartics_20261212/README.md)
force \(u\ne0\) by the place above 3. No chart denominator has
been assumed nonzero without a guard. By [chart §§2–5](chart.md),
(2) and the preceding exception argument, the surviving simple
contact primes with \(F\) integral have logarithmic mass at least
\[
             (1-1/100)H-D_{\rm odd}-O(1),\qquad H=h(F),
\]
where \(D_{\rm odd}\) counts odd denominator depths once. Only
depth-one poles are actually charged in the surface calculation.

Set \(U_X=h(X)\). Excluding nonunit \(X\) costs at most
\(U_X+D_0\), where \(D_0\) counts input poles at \(F\)-integral
primes. At all remaining primes \(X\equiv m\bmod p^2\) by the
unit comparison in the chart. If \(X\ne m\), these primes cost
at most \(\tfrac12(U_X+\log(1+|m|))\). The
[joint source estimate](source.md) gives
\[
  H-D_{\rm odd}-D_0\ge2U_X-0.01(H+U_X)-O(1),\qquad
  D_{\rm odd}+D_0\le 2U_X+0.01(H+U_X)+O(1),
\]
and \(m^2\ll1+H+U_X\) by the trace estimate. For \(H\le5U_X\)
the first inequality leaves a margin of at least \(0.39U_X\)
before logarithmic and bounded costs. For \(H>5U_X\) the second
leaves at least \(0.278H\). Thus a false input has bounded \(H\)
independently of \(B\), impossible once \(B\) is sufficiently large.
The input zero is already integral.

For the converse use [chart §6](chart.md). On a nonzero integer
the difference point and \(F\) precede selection of the eight
shifted primes. The reference label is selected afterwards. The
squareclass calculation uses the actual pole scalar including the
normalizer, and the same BB theorem produces rational witnesses.
At zero a separate rational assignment satisfies the identical
quadratic rows. This proves both directions.

## Reproduction and limits

Run `python -B papers/conditional_few_variables/smooth_quartic42_20261212/check.py`
from the repository root with the documented Python and Node
environment. The checker reconstructs the parent rows, expands the
new sum in two ways and checks 24 zero assignments, 75 modular
evaluations and the local valuation cases. Each of three fixtures
has 1,165 monomials and all 42 coordinates. None is claimed to
realize the large parameter choices. The proof gives neither a
numerical coefficient bound for a defining member nor a specified
selection algorithm.
