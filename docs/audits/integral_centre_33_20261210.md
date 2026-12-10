# Lead audit: integral-centre and 33-coordinate transfer

The interrupted core session's independent checkpoint is preserved at
main e09211cac4a6856b567e2dd761c0cd6784963e5c. The new proof files were
first checkpointed on research/core-compression-20261210 at
3172c5e2866de1381faaea94d0e8c75230d1d194 and copied onto a fresh branch
based on that newer main, without rewriting either history. Carbon's
head observed at the continuation was 5b874ffd2373bf963168b598452e232ed0b0f1c6.

## Mathematical acceptance (relative to retained premises)

* The joint ramified counting argument of the 44 proof also pays for
  positive odd product depths at denominator primes of the centre.
  The degree-one exceptions use a rational function of the centre,
  so odd product depth implies odd centre pole depth there. The
  existing uniform trace, gcd and exceptional-menu bounds suffice.
* The new rescaled common-scale pole forces the successful-slot
  bound without division by the potentially zero normalizer. When
  u=0 the retained field product/scale rows imply X=0, so that
  degenerate stratum cannot produce a false literal input. For
  canonical integer witnesses, direct-product factorization and
  the simple selected-prime and fixed-place preparations yield
  the original BB hypothesis, with the rescaled rational lift.
* The resulting count is 33 total rational coordinates, 23 residuals
  (11 quadrics, 12 cubics), and exact degree six. Relative effectivity
  inherits the entire two-anchor coefficient recipe. Neither a
  certified numerical anchor nor a lower quartic count is claimed.
* The optional extra formal-difference prime discard uses the existing
  simultaneous-pole and pairwise gcd bounds before coefficient choice.
  It supplies a complete scalar-norm primary detector, but the new
  norm-recovery row is cubic. Its immediate 43-coordinate sextic
  realization is dominated by the 33-coordinate one.

## Checks and boundaries

The exact checker and receipt are in
[papers/conditional_few_variables/integral_centre_33_20261210](../../papers/conditional_few_variables/integral_centre_33_20261210/README.md).
Three complete coefficient fixtures each have 4,215 monomials, degree
six, full coordinate support and content one. Independent ordered
and triangular expansions agree. Each replay includes 143 contact
lifts, 756 absorbed-pole coefficient fixtures, 6,275 odd-depth
profiles and 143 carrier-boundary fixtures. They are exact finite
algebra tests, not proofs of Vojta or numerical defining specializations.
The parent JSON hash is checked by the committed Node entry point;
the checker was also executed in the connector JavaScript runtime.
The three CI runs 48587707727, 48575872982, 48575825057 on the previous
44 integration head b4839555d8f27c94c58b9f162fcd640c4df35aab succeeded.
No full local checkout replay or independent new-proof acceptance
is asserted. The fresh primary formal-statement normalization audit
is still outstanding, as recorded by the prior core audit.

## Record decision

Update only the two conditional-on-Alpöge sextic classes to 33.
Maintain the 44-variable quartic, 11-variable unrestricted bound
(degree <=26,369), and all ordinary-abc and no-added-hypothesis rows.
The 38-variable quartic and below-11 unrestricted targets remain
unproved. The existing relative Vojta theorem and aligned BB theorem
are retained; the present transfer does not remove a genuine free
pole parameter, and no such rational realization is asserted.
