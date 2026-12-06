# A primitive choice of the three reference multipliers

In the [three-label chart](../../../computation/three_label_abscissa_20261206/README.md) the integer preparation sets \(n=\gamma=4q\), \(m=t-z\), and writes
\[
 y+z w=(n+w)^j,\qquad w^2=n^2-1,\qquad t=nz+y-1.
\]
Here \(P=2R_0\) on \(E:y^2=x^3-(11-6\sqrt2)x\), and \(q>1\). The three ordinary multipliers of the moving reference \(H\) and its translate \(H-P\) are \(q,m/2,z/2\).

**Why changing only the Pell exponent or the two-torsion translates fails.** On the entire progression \(X\equiv2\bmod31^2\), the input specialization gives \(Y\equiv124\), \(r\equiv713=23\cdot31\bmod31^2\), and \(e\equiv26\bmod31\). Hence \(v_{31}(R)=1\), \(31\nmid k\), and \(n\equiv1\bmod31\). The scalar comparison forces both \(Q_z\) and \(Q_m\) into the formal group in the same slot. The exact doublings of \(R_0=(1+\rho,2\rho)\) are as follows, with \(O\) the identity.

| \(\rho=\sqrt2\bmod31\) | \(R_0\) | \(2R_0\) | \(4R_0\) | \(8R_0\) | \(\operatorname{ord}(R_0)\) |
| --- | --- | --- | --- | --- | --- |
| 8 | (9,16) | (14,10) | (5,0) | \(O\) | 8 |
| 23 | (24,15) | (8,3) | (25,18) | (20,0) | 16 |

These follow from \(\lambda=(3x^2-D)/(2y)\), \(x'=\lambda^2-2x\), \(y'=\lambda(x-x')-y\), with \(D=25,28\) respectively. Even after adding arbitrary global two-torsion, formal reduction of \([z]R_0+T_z\) and \([m]R_0+T_m\) implies \(4\mid z,m\), by doubling in the residue group. Modulo 31, \(w^2=0\) and the constant coefficient of \((n+w)^{\pm j}\) is one. From \(31\mid z,m\) and \(y=t+1-nz\), the overall sign of the Pell unit must be positive. Now work in the quadratic ring modulo \(4q\). There \(n+w=w\), \(w^2=-1\), so its powers are \(1,w,-1,-w\). An odd \(j\) makes \(z\) odd. At \(j\equiv2\bmod4\), \(m\equiv-2\bmod4\). Therefore \(4\mid j\), and then \(4q\mid z,y-1,m\). The gcd of the three old multipliers is exactly \(q\).

For fixed labels the six points \([\ell]H,[\ell](H-P)\) with those old multipliers are consequently invariant under \(H\mapsto H+T\) for every geometric \(T\in E[q]\). A rational formula in the six points and input constants cannot recover \(1/x(H)\) on an infinite permissible reference progression: the equality would hold as an identity on the elliptic curve, but \(1/x(H)\) has a unique double pole at \((0,0)\), moved by every nonzero such translation.

**A half-generator shift makes two indices primitive.** Put \(a=m+1=t-z+1\). On every *integral* Pell solution, without restrictions on the exponent, the exact norm identity becomes
\[
 a^2-2(n-1)az-2(n-1)z^2=1.
\]
In particular \(\gcd(a,z)=1\), with the explicit Bézout coefficients \(a-2(n-1)z\) and \(-2(n-1)z\). In the branch used for integer witnesses write \(H=[h]P\) and \(H_*=[h]R_0\). The canonical ordinary numerators for the changed pair are \([a]H_*,[a](H_*-R_0)\). Their difference is \(Q'_m=[a]R_0=Q_m+R_0\). The other moving pair has multipliers \(z\) on \(H_*,H_*-R_0\). These primitive multipliers are compatible with all previous simultaneous congruences, including arbitrarily deep Pell powers at 7 and 193. On \(E^2\) the map \(H_*\mapsto([a]H_*,[z]H_*)\) has trivial geometric translation kernel; the displayed Bézout combination recovers \(H_*\) at each fixed norm-one triple. This feature also holds for the integer indices of an arbitrary solution *after* the norm identity is known.

The scalar comparison uses \(x(Q'_m-R_0)\), preserving its old formal disks. The ordinary local label would be \(2\nu(Q'_m)-1=m\). At 7 the unshifted \(Q_m\) tends to the identity in both formal disks, so the translated abscissa tends to the finite \(x(R_0)\). In the shifted aggregate the uniquely deep moving point at each slot is now \(Q_z\). Its leading unit is a square. At tied slot depths their trace cannot cancel because \(-1\) is a nonsquare modulo 7. The fixed \(Q_n\) is bounded there. The real separation also survives since each abscissa is at least \(-3-\sqrt2\) and \(16-3(3+\sqrt2)/2>77/16\). The fixed change by one in the integer label preserves the positive-trace height bound up to constants. Ordinary primes are chosen after these labels, away from their fixed nonzero multipliers. As \(p\) is odd, dividing the reference index by two changes no formal depth at an ordinary prime.

On the guarded finite-difference chart the translated abscissa is computable through quadrics. Write \(x'=h(h+s+t)\) for \(x(Q'_m)\) and use its existing coordinate \(d\). Its slope quotient is \(s'=1/d-s-h\), since the secant from \(U\) to \(-V\) has slope \(s+h\), with the same formula at the tangent. Pin \(d(s'+s+h)=1\), then pin \(\lambda(x'-x(R_0))=s'x'+y(R_0)\) and \(x(Q'_m-R_0)=\lambda^2-x'-x(R_0)\). The canonical \(a>1\) avoids the excluded \(d=0\) and \(Q'_m=\pm R_0\) fibers.

This translation supplies a cofinal primitive model and a polynomial Bézout identity in the *integer indices*. Multiplying elliptic points by those variable coefficients is a separate operation. An index-independent low-degree chart for that operation, or a proof that invariant local ratios suffice before exact Pell descent, remains open.
