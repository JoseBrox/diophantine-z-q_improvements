# Lead audit: moving-base pole covers and uniform intrinsic divisibility

## Disposition

Base main: 4fc248a4eaefa65a0308264dc8fe9f131422ddb5.
Carbon Antigravity: 5b874ffd2373bf963168b598452e232ed0b0f1c6,
unchanged during this continuation. Mailbox claim 7569744748.
PRs #1--#3 and latest discussion inspected; no new Carbon submission
after its previously reviewed 5b874ffd checkpoint. No merge or rewrite
of Carbon's work. Earlier Carbon audits and attribution remain intact.

1. [Nonreal-kernel detector](../../papers/elliptic_divisibility/nonreal_kernel_20261210/README.md):
   five-coordinate exact index-divisibility subrelation under weak rational
   abc of exponent 16/15, the certified fixed-curve group and BB Lemma 2.2.
   Preparation now works for every nonzero divisible pair, not just
   cofinally many references. The 18-coordinate quadratic block lacks
   the finite reference cutoff/menu compilation and input-label equality.
   It is not a literal-definition record.
2. [Generic Kummer theorem](../../papers/pole_parameters/generic_kummer_image_20261210/README.md):
   unconditional geometric generic group of order two for the double-square
   Jacobian; base-change rank bound, specialized class and torsion criteria;
   exact finite-cover elimination for genuinely constant-Jacobian torsors
   on a shrunk base. No assertion of actual Kummer-class realization.
3. [Fast-orbit theorem](../../papers/conditional_few_variables/fast_ramified_pole_obstruction_20261210/README.md):
   conditional on Alpöge's and retained arithmetic inputs. A finite
   pole cover preserving the local negative-odd implication cannot lift
   infinitely many selected canonical integer inputs. This is stronger
   than a uniform standalone scalar obstruction but is not a lower
   bound for all Diophantine definitions.

## Checks and hypothesis audit

The Cremona ecdata allgens row 432 b 1 is [0,0,0,0,-4], rank 1,
empty torsion list, generator [2:2:1]. The LMFDB alias in the interrupted
draft was not independently checked and is removed. Directly checked
BB arXiv:2611.16130v2, Lemma 2.2: square denominator, positive scalar
below one, dyadic depth at least three, positive squarefree class 7
modulo eight. The exact proof uses these hypotheses, not a local-global
principle or a prescribed point on either of the two BB twist curves.
The fixed finite correction for small reference indices is essential;
the degree depends on its cutoff. The explicit cutoff formula is relative
to explicit abc and certified fixed-curve height constants.

For the generic Jacobian, check minimality and discriminant valuations
at 0,1/A,1/B,infinity; the I4* fiber contributes D8, determinant four.
The rank-zero conclusion holds over C(t), not only Q(t). The torsion
criterion on specialized fibers uses p>=17 and Mazur; the real exclusion
of order four doubling to (0,0) is independent of the selected prime.
The s=0 branch is retained; no blanket rank jump is claimed.

For the moving-cover proof, check Kawamata's normal finite-cover
structure over the geometric generic field, spread the product
and finite etale cover after a finite base extension, and retain
properness over the entire abelian fibers. The essential discriminant
cost comes only from the slow base, its fixed complement and its
bounded-degree base-cover field; it is not assumed uniformly bounded.
The Vojta inequality used is the fixed-degree component of the
authenticated VojtaBothDegrees statement with discriminant term,
empty boundary and fixed smooth proper models. The general-type factor
height is absorbed off fixed exceptions using relative bigness,
then the quotient of the constant cyclic generator gives the
quadratic-height contradiction. For geometrically etale fibers, a
single successful lift gives an isogeny progression with a fixed
multiple of the carrier generator, sufficient to violate formality
at a consumed prime outside finitely many fixed exclusions.
The proof is for finite covers on the selected guarded base, not
exceptional positive-dimensional fibers. Literal-input soundness
without the old local implication is outside its scope.

## Exact verification

Local checkout remains blocked by GitHub DNS. The following two new
scripts were executed locally from matching source text, with Python
3 and SymPy 1.14.0:

- `python -B papers/elliptic_divisibility/nonreal_kernel_20261210/check.py`:
  24 exact isogeny multiples, 24 divisible-pair scalar preparations
  and terminal clearings, 82 local rejection profiles, 10,000 strict
  gcd-height-margin profiles.
  SHA-256 621de972f8bd4a9b8092552d2f543f455fce1eb149307e9f4987b5e129527d2b.
- `python -B papers/pole_parameters/generic_kummer_image_20261210/check.py`:
  ten symbolic identities and 200 exact ramification-index checks,
  including the rank-budget identity.
  SHA-256 07fa4c67b99f7b31bc028108a418051779fc9b7106e262f69d57a99ebf8de970.

These finite/symbolic checks are not a proof of abc, Vojta, the
retained arithmetic suppliers, Shioda--Tate or Kawamata's theorem.
An earlier larger JavaScript replay exceeded the execution limit;
the smaller Python checks above actually completed. No full local
repository verification, numerical defining anchor evaluation or
new independent arithmetic-foundation audit is claimed.
The CI workflow includes the new scripts. Independent review of
the geometric proof is requested, specifically the componentwise
spreading, moving-base discriminant bound and recurrence on the
guarded actual source.

## Record consequences and next tasks

No defining-variable record changes. Ordinary abc: 11 unrestricted
(degree <=63745), 49 quartic, 37 sextic. Conditional on Alpöge's:
11 unrestricted (degree <=26369), 45 quartic including specified 45,
35 sextic. All retain their earlier arithmetic qualifications.

The nine-coordinate direct finite-pole route within the old canonical
architecture is now excluded under its retained local implication.
Prioritize nonconstant-Jacobian positive-dimensional pole families
with a proof of rational realization on the actual image, and a
genuinely changed carrier or a complete growth mechanism for the
new exact rational divisibility subrelation. Do not equate exact
divisibility of hidden indices with the external input being an
integer. Continue genuine quartic chart reduction. No claim that
the owner's 9/19 targets are met.
