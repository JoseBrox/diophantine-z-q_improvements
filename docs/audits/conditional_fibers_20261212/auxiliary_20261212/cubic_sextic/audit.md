# Cubic chart audit for the sextic

The cubic equations are

```text
a(Xa−r²)=D X³
h(ell²−Xa−Xh)=a(ell+r)²
```

For `X≠0`, the difference equation `a(Xa−r²)=D X³` forces `a≠0` and gives the finite point `A=(a/X, ar/X²)` on `E:y²=x³−Dx`. The moving equation is a chord equation. Its coordinate `ell` is `X` times the slope of the chord through `−A` and `U`. It cannot in general be interpreted as `X` times the elliptic slope `y(U)/x(U)`.

## Exact recovery and degeneracies

Use the line `L(x)=(ell/X)(x−a/X)−ar/X²`. From the difference equation,

```
x³−Dx−L(x)²=(x−a/X)[x²+(a/X−ell²/X²)x+(a/X)(ell+r)²/X²].
```

The cubic moving row is minus `X³` times the quadratic factor at `x=h/X`. Put `h_V=ell²/X−a−h`. Then `U=(h/X,L(h/X))` and `V=(h_V/X,−L(h_V/X))` are finite points with `U−V=A`, including repeated roots. This needs only division by the given nonzero `X`. The normalized elliptic slopes, where defined, are `X S_U=ell−a(ell+r)/h` and `X S_V=−ell+a(ell+r)/h_V`.

When `h=0`, the moving equation forces `ell=−r`. This gives `U=(0,0)` and `x(V)=−D/x(A)`. The analogous branch with `h_V=0` gives `V=(0,0)`. When `h=a`, `U=−A` and the line is tangent there, whenever the cubic permits the branch. A branch with `h=a` and `r=0` is impossible for nonzero `X`. In particular the chart can keep zero abscissae and the tangent instead of imposing a reciprocal guard.

The reference row `x0(W²−a0−x0)=a0(W+b)²` recovers `x1=W²−a0−x0` polynomially. Here the reference point is `(a0,a0 b)` and `D=a0(a0−b²)`. Its chord uses `W x−a0(W+b)`. If one abscissa vanishes, `W=−b` and the other is `b²−a0=−D/a0`. The zero point is the two-torsion point. The reference chord is nonvertical, so both recovered points are finite.

At `X=0`, the complete field-equation alternatives are `a=0` and `h ell²=0`, with `r` arbitrary, or `a≠0,r=0` and `(h−a)ell²=0`. In particular a branch with polar choices of `ell` may take `r=0,h=a` with both `a,ell` free, or `a=h=0` with `r,ell` free. If the source depends only on `X,r`, the former allows a flexible zero lift with fixed source. Either branch has `Xh=0`, so an assignment test using `Xh` alone needs an adjustment for completeness at zero.

## Leading orders

At a retained slot write `n=v(X)≥0` and `sigma=v(1/x(A))/2` with `|sigma|≤n`. The identity `ell²=X(a+h+h_V)` shows that a pole of `ell` of depth `d>0` needs a moving point formal at depth exceeding `n`. At most one of `U,V` can be that deep by the difference bound. A near-zero abscissa contributes an integral term to the identity and cannot cause the pole. Thus exactly one moving point is formal at depth `n+d`.

For formal `U`, the identity `ell−X S_U=X(y(A)+x(A)S_U)/(x(U)−x(A))` gives depth `n+beta_U−2sigma≥d`, with `beta_U=n+d`. For formal `V`, the analogous identity gives that depth to `ell+X S_V`. A point of depth `j>n` near `(0,0)` instead gives depth at least `n+j+2sigma>0` to `ell+r`, where its own abscissa is negligible compared with `x(A)` and `r` is integral. Thus the cubic chart does not need a separate exceptional-status register to decide which moving point has a formal pole. It still needs an assignment test between the two slots to subtract the integer labels.

## Possible assignment test and its remaining cost

Set `rho²=2` and `theta=1+rho` in this assignment test. With the weighted reference-square relation `theta₁² x0₁−x1₁` plus its conjugate integral to depth `1−2d`, a candidate trace for the assignment is

```
J = Tr(rho [Xh + a + (theta²−2)x0 + W²]).
```

If `a` is of smaller pole depth than `2d`, dividing the leading coefficient by `theta_i²` when `H` is formal or by `−1` when `H−R` is formal gives ratios `−1, −2, 1−theta_i^(−2), 1` for the four flags ordered `(0,0),(0,1),(1,0),(1,1)`. Because `theta₁ theta₂=−1` and `theta₁²+theta₂²=6`, only `−1` with `1` pairs at good primes away from `2,3,7`. Thus both reference and moving flags are opposite and aligned. For nonzero input, interference by `a` requires `n−2sigma≤−2d`, hence `n≥2d≥2`. The sum of those primes is at most half the numerator log-height. Using this loss requires a contact-mass bound that absorbs half the numerator log-height in addition to the other first-order comparison losses. The chart and flag computation here do not establish that transfer. At zero, take `r=0,h=a`. The free `a` can supply the missing matching abscissa residue in its designated slot and stay integral in the other, while `ell` can approximate `W` independently. Canonical nonzero witnesses need an unshifted reference CRT giving `W_r−theta_o W_o` to depth at least `d`, which is available from the formal-log relation.

The trace is quadratic, so its square cannot be inserted directly into a cubic residual. Multiplication by `Tr W` would carry its assignment depth once the reference flags are known to contribute at equal maximum depth, since `Tr W` then has depth `−d` by the displayed weighted reference relation. A new gate would still need to enforce that product without an uncontrolled cancellation with the slope-error terms. Thus the chart is verified, and the proposed trace does not yet certify a smaller complete sextic.

`cubic_sextic_chart.py` checks the symbolic factorization and inverse coordinates, 522 actual rational nonzero point lifts including both torsion-abscissa branches and tangencies, 13 reference lifts, 2,401 zero profiles, 40,344 signed-depth profiles, and 192 finite-field flag profiles. Its rational elliptic curve is illustrative. The formulas and local valuation derivations are separate from these finite replays.
