# The sign involution reduces the proof to rational-point Vojta

The prime coefficient makes the auxiliary coordinate
\(X'=\sqrt\Lambda X\) quadratic. Only \(X'\) changes under
conjugation. This allows all degree-two estimates in
[the canonical argument](log3.md) and
[the comparison](comparison3.md) to be proved from the
rational-point inequality over \(\mathbf Q\) in the same dimension.

## A quotient estimate

Let \(V/\mathbf Q\) be smooth projective geometrically integral,
with a nontrivial birational involution \(\iota\) over \(\mathbf Q\).
Let \(A\) be a big divisor. Fix \(\epsilon>0\). Assume truncated
Vojta for rational points over \(\mathbf Q\) on smooth projective
models of the same dimension with reduced normal-crossings boundary.
There is a fixed proper closed subset outside of which
\[
           h_{K_V}(P)\le \epsilon h_A(P)
                          +\tfrac12\log\Lambda+O_\epsilon(1)          \tag{1}
\]
for every prime \(\Lambda>0\) and every point \(P\) of field
\(\mathbf Q(\sqrt\Lambda)\) satisfying \(P^\sigma=\iota(P)\),
where \(\sigma\) is the nontrivial field automorphism. The
constant and exception are independent of \(\Lambda\).

Resolve the closure of the graph of \(\iota\) equivariantly for
exchange of factors, using characteristic-zero equivariant
resolution. This gives a smooth projective modification on which
the involution is regular. Each component of its fixed locus is
smooth and the action in normal directions is multiplication by
\(-1\). This follows by choosing eigenparameters in the completed
local ring, lifting a basis of the cotangent space by averaging.
Blow up the fixed components of codimension at least two. In the
blowup charts one normal parameter remains anti-invariant and
the ratios of all other normal parameters to it are invariant.
Thus the resulting smooth model \(U\), with morphism \(p:U\to V\),
has disjoint smooth divisorial fixed components only, possibly none.
The quotient variety \(W\) is smooth and projective. The quotient map \(\pi:U\to W\) is finite flat of degree two. Locally at a
fixed point its completed coordinates replace the one anti-invariant
parameter by its square. Away from the fixed locus the action is
free. The reduced branch divisor \(B\) has disjoint smooth geometric
components and \(\pi^* B=2R\) for the reduced ramification divisor
\(R\). In particular
\[
 K_U\sim\pi^*K_W+R=\pi^*(K_W+B)-R .
\]
Exclude from \(V\) the complement of a common isomorphism open
and the images of the ramification and exceptional divisors.
Then \(P\) lifts uniquely to \(\widetilde P\), also satisfying
the conjugation condition. Its image \(Q\) on \(W\) is rational.
The effective relative canonical divisor of \(p\) gives
\(h_{K_V}(P)\le h_{K_U}(\widetilde P)+O(1)\).

Take \(A_W=\pi_*p^*A\). Its pullback is
\(p^*A+\iota_U^*p^*A\), where \(\iota_U\) denotes the regular
involution. Both summands are big, so \(A_W\) is big by finite
surjectivity. Absolute heights of conjugate points agree up to
bounded error and \(h_{A_W}(Q)=2h_A(P)+O(1)\).
Apply rational-point Vojta on \(W\) with boundary \(B\), big
class \(A_W\) and error \(\epsilon/2\). Pulling its exception
back and projecting to \(V\) adds only a proper closed subset.
The resulting bound on \(h_{K_V}\) has the extra term
\[
                   N_\Sigma^{(1)}(B,Q)-\tfrac12 h_B(Q).
\]
Choose the fixed bad places \(\Sigma\) to include 2, infinity
and all primes needed to spread out the models and the pullback
identity. If the local multiplicity of \(B\) at \(Q\) is \(j>0\)
at a good prime \(l\), then \(e_l j\) is even by pulling back to
the section over the valuation ring of the quadratic field.
Here \(e_l\) is the ramification index. At every \(l\ne\Lambda\)
outside \(\Sigma\) this gives \(j\ge2\). Its contribution
\((1-j/2)\log l\) is nonpositive. At \(\Lambda\) the contribution
is at most \(\tfrac12\log\Lambda\). The fixed-place terms are
bounded above since the effective boundary has local heights
bounded below. This proves (1).

## Application and explicit choices

In both threefolds the sign change fixes the rational carrier
point \(A\), the point \(z\) of the normalized contact curve
when present, and every coefficient. It is defined on the
original chart, so it induces a birational involution on every
smooth model used there. The same holds for the fixed-carrier
curves. Use (1) with the big classes and errors of their proofs.
Any loss of the isomorphism open is simply part of the computed
proper exceptional set on the original chart.

For a dominant exceptional surface in
[the surface count](log3.md), work on the original chart. If
its image under sign change is distinct, the candidate points
on the surface lie in the intersection with this image. Indeed
we have already reduced to components defined over \(\mathbf Q\),
so they contain the conjugates of all their quadratic points.
This gives a proper image on the carrier and hence finitely
many carrier points. Otherwise the involution acts birationally
on the surface and thus on its smooth model. It is nontrivial
since \(X'\ne0,\infty\). Apply (1) there as well. The further
proper exceptions have proper image on the carrier. In (1)
the only Vojta application is to a rational point on a fixed
model over \(\mathbf Q\). The original rational-point surface,
curve and trace calculations are unchanged.

For the specified version use the
[explicit procedure](../../../docs/audits/compact_quartics_20261212/effective.md)
§1 with relative degree one on these quotients. The models are
computable by equivariant resolution or by search for the graph
modification, regular action, fixed locus, smooth quotient and
finite degree-two map with the displayed pullback and branch
identities. The projective quotient exists by finite group
invariants. One may certify it by checking invariance, finiteness,
generic degree and normality. The divisors, canonical comparisons,
common opens and bad places are all computed before \(\Lambda\).
Metric and local-height differences are bounded by the same
effective presentation procedure. This gives the uniform
exceptions and additive bounds of (1) under the explicit
rational-point hypothesis.
