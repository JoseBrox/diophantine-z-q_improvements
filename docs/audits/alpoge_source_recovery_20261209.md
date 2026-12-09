# Recovered primary statements: relative abc, Vojta and rational pairing

## Source identity and status

On 9 December 2026 the lead downloaded the original
[`statements_only.tar.gz`](https://alpo.ge/statements_only.tar.gz) from
Alpöge's public site. Its SHA-256 is

```text
8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796
```

This is exactly the archive already authorized in the project's
[conditional regime](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c117791329f07140dc2502f62b3ed51244c0e660/docs/alpoge_regime_20261208.md).
The archive contains 41 Lean source files; each has the final theorem
body `sorry`. Recovery and source inspection establish neither a proof
nor successful Lean compilation. The original archive is not republished.

The public [Waterloo reading notes](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)
provided the discovery link. They identify their descriptions as AI-assisted
translations. The conclusions here were checked against the recovered
Lean files themselves, not inferred from that secondary description.

The three directly reviewed file hashes are:

```text
1f5db0c4b60c98dcf3234e2df9cbca36893712fb734c7824cb16da05e023b185  AbcInequalityRelative.lean
85338fc1fa5666d25dfffaa21159c13a87d9a3db852a3f4a45e1ea6f7d69fcfd  VojtaConjecture.lean
86a32ddbafe5c734f6c135d3c512ee8f8b90f5101b6bbc52ee867118e7df6849  FueterPolyaExplicit.lean
```

The earlier continuation's statement that the relative-abc source was
unavailable describes that checkpoint. It is no longer an access blocker.
It remains necessary to verify the mathematical hypotheses and every
normalization in each proposed application.

## 1. The actual relative-abc quantifiers

Write \(h(x)\) and \(\operatorname{lrad}_F(x)\) for absolute
logarithmic height and radical, normalized by \([F:\mathbf Q]\),
and put

\[
 \Delta_F=\frac{\log|\operatorname{disc}F|}{[F:\mathbf Q]}.
\]

For number fields \(k\subset F\), relative degree \(r\), integer
\(n\ge0\), and \(x\in F\setminus\{0,1\}\), the
`AbcRelativeFixedDegree` component asserts

\[
 h(x)\le\left(1+\frac1{n+1}\right)
       \bigl(\operatorname{lrad}_F(x)+\Delta_F\bigr)
       +C_{r,n}\left(\Delta_k+
                    (1+\log[k:\mathbf Q])^{E_{r,n}}\right),
\]

where

\[
 M_{r,n}=((r+3)!)^{160}(n+2)^2,\qquad
 C_{r,n}=2^{2^{M_{r,n}}},\qquad E_{r,n}=2^{M_{r,n}}.
\]

The radical counts prime ideals at which either \(x\) or \(x-1\)
is not a unit. The source also has two bounds uniform over all number
fields: one with slope approaching two and the same coefficient on the
normalized discriminant, and one with slope approaching one but a larger
explicit discriminant coefficient. These are inequalities on existing
algebraic numbers. They do not assert rational point existence on a
prescribed curve or surface.

Taking \(k=\mathbf Q\) recovers the fixed absolute-degree version.
For an extension constructed from a proposed witness, its discriminant
must be bounded before this statement can supply a useful radical
estimate. Neither the discriminant term nor the exceptional cases
\(x=0,1\) may be omitted. This is a number-field statement; its name
does not supply a separate function-field theorem.

## 2. The fixed-degree Vojta component used in the project

`VojtaBothDegrees` quantifies over a smooth proper variety over a number
field, a canonical divisor, a normal-crossings divisor, a big divisor,
and every positive epsilon. For each fixed extension-degree bound it
supplies a proper closed exceptional set and an inequality with error
\(\Delta_F+C\). The set is fixed before the varying point and field;
the additive constant may depend on the chosen finite set of places and
compatible local-height functions. The second component permits all
degrees with a larger error involving degree and discriminant.

The explicit component additionally specifies finite data, exceptional
sets and constants. It retains the exceptional-set membership condition.
Its definitions of divisors, heights, models and moduli must be checked
for effectivity claims, as in the pinned
[effective Vojta audit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/63c6f155e97d17b1ad2fe84d869e5e85eb5079d3/docs/alpoge_effective_vojta_20261208.md).
This recovery changes no existing hypothesis regime and removes no
exceptional branch from the new four-by-four contact calculation.

## 3. Rational pairing is present, but does not give rational decoding

A scope refinement to the
[earlier bundle audit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/docs/statement_bundle_audit_20261208.md):
`FueterPolyaExplicit` concerns **rational pairs**, not only integer
packing. It asserts injectivity of

\[
 F_n:\mathbf Q^2\longrightarrow\mathbf Q,\qquad
 F_n(x,y)=x^n+3y^n,
\]

for every odd \(n\) at least the sixfold iterate of \(t\mapsto2^t\)
at 421. This is an assumed injectivity statement; it is not surjectivity
and gives no polynomial or rational inverse.

There is a precise algebraic reason why substituting the code for two
free coordinates does not automatically shorten the receiver. For every
positive integer \(n\), let \(t=x^n+3y^n\) in the function field
\(\mathbf Q(x,y)\). Then \(x\) is transcendental over
\(\mathbf Q(t)\). Indeed \(t\) is transcendental over
\(\mathbf Q(x)\): if a nonzero polynomial in \(t\) vanished after
substitution, its term of greatest degree in \(y\) would have a
nonzero coefficient. Thus \(t,x\) are algebraically independent.
The same argument applies to \(t,y\).

Consequently neither coordinate can be recovered as a rational function
of \(t\), or even as a root of a fixed nonzero polynomial over
\(\mathbf Q(t)\), on all coded rational pairs. Such an identity on
\(\mathbf Q^2\) would hold identically because rational pairs are
Zariski dense, contradicting the preceding transcendence calculation.
This remains true under the assumed injectivity: set-theoretic
uniqueness of a rational point in a fiber does not make that
positive-dimensional geometric fiber finite.

One can still use the pairing polynomial to combine equalities, or study
its image as a Diophantine set. Expressing image membership in the direct
way, however, retains both original rational witnesses. No variable-count
reduction follows from the injection alone. This is a restriction on that
decoding argument, not a lower bound for all Diophantine encodings.

## Research consequence

Relative abc is now available for direct, precisely normalized tests on
the proposed algebraic contact fields. The unresolved tasks are still
control of the actual contact exceptional curves, ordered integer
completeness and rational pole realization. The source recovery and the
pairing clarification change neither the 11-variable unrestricted nor the
47-variable quartic record.
