# A 303-variable quartic for the first-order norm-31 construction

For every sufficiently large fixed integer exponent $N$, the projection of the rational zero set onto $x_1$ is exactly the integers. Both systems below compile the same [point-based arithmetic proof](../../papers/contact_heights/ordinary_contact_conic_20261206/complete_source.md), including its modular realization, elliptic height, simultaneous-prime and native-pole inputs. The proof gives no numerical cutoff for $N$. The $N=21$ fixtures certify the counts and coefficients. The [159-variable family and specified 173-variable polynomial](../seventh_power_scalar_20261206/README.md) use a different curve.

| Point coordinates | Total variables | Quadratic rows | Distinct quartic-polynomial terms at $N=21$ | Largest coefficient in bits |
|---|---:|---:|---:|---:|
| Affine | 415 | 387 | 3,025 | 473,281 |
| Translated secants | 303 | 275 | 3,749 | 473,281 |

The counts include the rational input. The charts and degree are uniform for $N\ge1$. Their only variable coefficient parameter is $7\cdot193^{2N+1}$ in the scalar row. The fixtures give the distribution of rows and coordinates by section and the SHA-256 digest of every coefficient of the primitive quartic in canonical order. Both independent reconstructions confirm full variable support at the fixture exponent.

## From points to quadratic rows

The [affine chart](points.py) imposes the elementary symmetric polynomials of the three abscissas on each secant. Evaluating the line gives the ordinates of $U,-V,-(U-V)$. Distinct first two abscissas give the ordinary group-law difference even when the third intersection repeats a point. The line through $-P,H$ similarly gives $H-P$. Every ordinate is guarded, which on this cubic also excludes a zero abscissa.

The [translated chart and its proof](translated.md) expose $1/x$ and $s=y/x$ directly. A primary comparison ratio $A$ then costs the two rational coordinates of a single field quotient satisfying $s(U)A=s(H)$. The guarded reference slope forces $s(U)\ne0$ on every solution. The analogous equation works for $V,H-P$ before conjugation. This eliminates most of the affine divisions in the sixteen shared tests. The same calculation with the numerator and denominator of $s(Q_2)$ gives the scalar comparison.

The [scalar block](gates.py) uses $Z=2z(Q_2)/z(H)$ and $f=1/x(H)$. The expression $\mathrm{Nm}(Z^2+Rf^2)/(R\mathrm{Tr}(Z^2))$ equals $R^4\tau$ in the arithmetic source, so the stored native parameter is exactly $7R^7\tau^2/9$. Each slope uses the [common conic](../../papers/contact_heights/ordinary_contact_conic_20261206/implementation.md) with its normalized weight. The two slopes differ by $7+\mathrm{Tr}\sum_i(x(Q_i)+d)$. All sixteen field errors go through the [four-level binary tree](../../papers/contact_heights/ordinary_contact_conic_20261206/first_order.md) before the ordinary native pole is imposed. The calculation $1/\mathrm{Tr}(1/W)=\mathrm{Nm}(W)/(2\operatorname{Re}(W))$ uses $\operatorname{Re}(W)\ne0$, precisely the joint guard on $W$ and its inverse trace.

The [circuit](circuit.py) represents $a+b\sqrt2$ by two rational coordinates. Every product whose degree would exceed two first pins its quadratic operands with fresh equations. A rational inverse gives a row $uv=1$. A field inverse uses its rational norm, and a direct field quotient uses two rows and the denominator guard established above. Nonzero guards carried by an existing inverse are reused. Each resulting rational solution therefore recovers the source operations, and every guarded source witness extends by their values. Scaling a row by its nonzero rational content preserves its zero set. Summing the squares of the resulting primitive integer rows and removing their common polynomial content preserves their simultaneous rational vanishing.

## Coordinate budget

| Translated source block | Coordinates |
|---|---:|
| Input and free slope | 2 |
| Points, including their guards | 88 |
| Scalar, including its guard | 30 |
| Sixteen shared field tests | 24 |
| Two conics and the shifted slope computation | 19 |
| Two ordinary native-pole tests, including their final guards | 140 |
| **Total** | **303** |

The two ordinary tests cost 77 and 61 coordinates before their last guards. Their costs differ because the compiler shares expressions, including leaf squares, across slopes. These figures give a concrete target for a smaller test with the same arithmetic guarantees.

## Reproduction

From this directory, run the following with Python 3.

```sh
python3 -B check_translated.py
python3 -B check_gates.py
python3 -B check_contacts.py
python3 -B check_polynomial.py
python3 -B build.py --source translated --exponent 21 --output /tmp/norm31-quartic.json
```

The export includes coordinate names, every primitive quadratic row and the complete expanded polynomial. A term consists of its sorted, repeated variable indices and its signed coefficient in hexadecimal. The checker independently makes each quadratic row primitive, multiplies all ordered pairs of terms in every row, removes the total content, checks every coefficient against the generator and compares an independently streamed digest against the stored census for each source.
