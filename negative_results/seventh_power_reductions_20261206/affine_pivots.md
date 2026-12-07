# No affine-linear pivot in the 159- and 173-variable row spaces

For every value of the coefficient parameter in either [seventh-power system](../../computation/seventh_power_scalar_20261206/README.md), its homogeneous quadratic parts are linearly independent over the rationals. Further, their symmetric Hessian matrices have zero common kernel. Both properties persist under invertible affine changes of coordinates and invertible constant linear combinations of equations. In particular, no nonzero constant combination of the displayed rows gives an affine-linear equation to substitute. No affine direction enters every row with only a constant coefficient in that direction.

To verify the first assertion, use the monomials of degree two as columns. Delete every column with any parameter-dependent coefficient anywhere in the system. For the second assertion, discard every equation having any parameter-dependent coefficient and stack the Hessian matrices of the remaining equations. A diagonal square contributes twice its coefficient. The two integer matrices have the following ranks modulo the prime 101.

| System | Quadratic coefficient rank | Stacked Hessian rank |
|---|---:|---:|
| 159 variables, 133 equations | 133 | 159 |
| 173 variables, 145 equations | 145 | 173 |

In each case the computed rank equals the full possible rank. A nonzero minor modulo 101 remains nonzero over the rationals for every parameter since only constant entries were used. Under an affine coordinate change with linear part $A$ a Hessian becomes $A^t H A$. A direction $v$ can enter each row with a constant coefficient only if $Hv=0$ for each Hessian, by taking the directional derivative. This proves the stated invariance and the obstruction. Elimination using variable multipliers, guarded division, rational parametrizations or different arithmetic equations remains possible.

The [rank certificate computation](affine_pivots.py) performs sparse Gaussian elimination directly on the published parameterized integer rows. Run `python3 -B negative_results/seventh_power_reductions_20261206/affine_pivots.py` from the repository root.
