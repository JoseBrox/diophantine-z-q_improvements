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

## Uniform affine-rechart obstruction (continuation)

The only parameter-dependent quadratic monomials are (48,89), (49,90), (48,90), (49,89), all in rows 46 and 47 in one-based numbering. Delete these four columns from the quadratic coefficient matrix: its rank is 110 modulo 101. Stack all Hessian rows of the other 108 parameter-free quadratic forms: this matrix has rank 129 modulo 101. Both rank computations have been independently run using exact modular arithmetic. Thus the original forms are independent and their common Hessian kernel is zero at **every rational parameter**, without relying on the \(N=20\) fixture. The appended Python checker reproduces these parameter-free tests.

These facts also exclude an entire class of nonlinear-looking single-coordinate substitutions after arbitrary invertible affine changes of coordinates and invertible constant row recombinations. In the new coordinates, suppose a pivot gives \(v=P(z)\) with \(P\) of degree at most two and coefficient of \(v\) a nonzero constant. If \(P\) is affine, the pivot is an affine equation, contradicting independence of the quadratic parts. If \(P\) is genuinely quadratic, write any other row as \(a v^2+v L(z)+Q(z)\) with \(a\) constant, \(L\) affine, and \(Q\) at most quadratic. Its substituted degree-four term is \(aP_2^2\), so \(a=0\) is necessary to remain quadratic. Then its cubic term is \(P_2 L_1\), forcing \(L_1=0\). The pivot itself has no quadratic \(v\)-dependence. Consequently the direction of \(v\) must lie in the common Hessian kernel of all recombined rows, hence also of all original rows, a contradiction. This proves the claimed obstruction even after mixing all coordinates linearly, provided the proposed elimination uses one constant-coefficient pivot and leaves each recombined residual quadratic.

It does not exclude nonlinear rational charts, guarded variable coefficients, nonconstant ideal recombinations, simultaneous substitutions with higher intermediate degrees, or a new arithmetic gate. In particular it is not a variable-count lower bound for all quartic definitions.
