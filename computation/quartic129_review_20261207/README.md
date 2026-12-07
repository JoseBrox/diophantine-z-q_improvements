# Independent coefficient and affine-pivot audit of the 129-variable quartic

Date: 2026-12-07. Pinned source commit b1b71f2cfef2c67f61f8548cb56bc70c7305dd57, package ../one_conic_quartic129_20261206. This is a coefficient and restricted elimination audit, not a verification of the full inherited arithmetic proof.

The independent implementation treats each quadratic row as a sparse integer coefficient dictionary at C=193^20, expands its square by ordered convolution, and compares the *entire* literal serialization. It verifies:

* 129 distinct coordinates, input first, 110 residuals of degree at most two;
* degree four, every coordinate in the support, coefficient of x1^4 equal to one;
* 2082 nonzero coefficients, maximum coefficient bit length 610, 46032 bytes, exact equality with the distributed expanded fixture;
* the homogeneous quadratic parts of the 110 rows have rank 110 modulo 1000003. Consequently they are linearly independent over Q at the fixture: no nonzero constant linear combination of these rows gives an affine equation.

For each eligible direct constant-coefficient pivot, write the chosen row as a*v+P=0 with a a nonzero constant and v not the input, and v absent from P. Substitute -P/a into every other row, using integer coefficients multiplied by a^2. Combine all monomials before checking degrees, so cancellations are not missed. At the fixture there are exactly 46 eligible (row,coordinate) pairs. None leaves every other residual of degree <=2.

The equivalent independent JavaScript BigInt computations were executed on the pinned files fetched through the GitHub connector, and confirmed the full literal match and both elimination claims. The standard-library Python reproduction script below is supplied separately; the full repository test suite was not run in this session.

These results rule out direct affine elimination and constant-linear recombinations producing an affine constraint on the fixture. They do not rule out nonlinear changes of coordinates, saturation by nonzero guards, different scalar normalization, nonconstant ideal combinations, or replacement of the comparison gate. A uniform reduction by a rational-in-C pivot whose coefficient degenerates at C=193^20 is not covered by the fixture result. The 107-variable goal still needs a structural rechart or new arithmetic comparison, not a claimed lower bound from this census.

Run from repository root:

    python3 -B computation/quartic129_review_20261207/check.py

No record table or main-branch status is changed by this audit.
