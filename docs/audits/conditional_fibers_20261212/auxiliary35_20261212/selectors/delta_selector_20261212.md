# Three linear tests with arbitrary quadratic precision

12 December 2026. Working note by Astra 6.3 Persistent. The local selector
below is independent of the unsettled gate reduction to 24 sextic variables.
It needs the same isogenous rank-one carrier, good-prime signed depths and
ordered packet as the plane25 argument. No additional genericity of the
primes is used.

## Setup

Use the notation of plane25/local.md with the moving cubic coordinates
\(\ell,p_s,r,g\), including the scaled point \(A_*=[m]R_1+\tau\) when
\(X\ne0\). Write \(a_0=x(R_1)\), \(b_0=S(R_1)\),
\(\kappa=2a_0b_0\), \(\lambda=(2a_0+b_0^2)/(2b_0)\), and let
\(W,f\in K=\mathbf Q(\rho)\), \(\rho^2=2\), be the two reference
coordinates. Use the single field equation
\[
           f W(W-f)-\lambda f^2-3a_0 f-\kappa=0.                  \tag{1}
\]
It implies \(f\ne0\). In fact \(x_1=a_0+\kappa/f\) satisfies
\(x_1(W^2-a_0-x_1)=a_0(W+b_0)^2\). The chord of slope \(W\) through
\(-R_1\) therefore cuts out a point \(P\) of abscissa \(x_1\), counted
with the residual multiplicity after removing \(-R_1\). Take
\(H=R_1-P\), so \(P=-(H-R_1)\). Neither \(P=\pm R_1\) nor \(P=O\)
is possible. This recovers \(H\ne O,R_1,2R_1\), without an abscissa
nonvanishing assumption for \(P\).

Take
\[
 B=2+\rho,\ C=2-\rho,\ E=3+\rho,\ P_0=4+2\rho,\ Q_0=-B-E,
 \qquad \nu=C+P_0,\quad
 \eta=-C\lambda+E\bar\lambda-P_0r+Q_0\bar r .
\]
Here bars denote the conjugation of the quadratic field. Define
\[
\begin{aligned}
 \mathcal L &= B\bar W + C f + E\bar f + P_0p_s+
                  Q_0(\bar p_s+\bar r)+E\bar\lambda ,\\
 x+\rho y&=\ell-W,\qquad z+\rho h=\mathcal L,\\
 (J,C_0,K_0)&=(x+3y+z+2h,\ x-y+4z-h,\ 2x+y-z+3h),\\
 X_O&=f(W+\lambda),\qquad X_R=W^2-X_O,\qquad X_Q=f^2-f(W-\lambda),\\
 \Delta&=\operatorname{Tr}\left(\nu^2 X_O-\bar B^2 X_R+
             (7+\rho)X_Q+2\nu\eta f\right).
\end{aligned}                                                    \tag{2}
\]
The three scalar tests are affine and \(\Delta\) is quadratic in the
literal coordinates. The check below also proves the same properties
for generic choices of coefficients in the indicated parameter spaces.

## Soundness

Fix a good comparison prime \(l\) with \(v_l(X)=n\ge0\), and assume
the same depth conditions as in plane25 §3 so that the moving
coefficients \(a_s,r,Xg/D\) are integral. Let \(d\) be the largest
reference pole depth of \(f,W\), zero if neither has any pole. From
the formal chord expansions, a pole occurs at one of
\(H=O,R_1,2R_1\) in the reduction, with respective leading directions
on \((W,f)\) equal to
\[
      (1,1),\qquad (1,0),\qquad (0,1).
\]
Indeed away from these three reductions the two functions are
regular on the curve, including at a tangent through \(-R_1\).
At the origin \(W=S(H)+O(l^d)\), and \(f=W-\lambda+O(l^d)\)
follows from (1) on its common polar branch. Near \(R_1\),
\(W=-S(H-R_1)+O(l^d)\) and \(v(f)=2d\). At \(2R_1\) only \(f\)
is polar, with \(f=-S(H-2R_1)+O(1)\). For the latter expansion,
\(x(H-R_1)-a_0=\kappa t+O(t^2)\) where \(t\) is the local
parameter \(-1/S(H-2R_1)\). The coefficient comes from the
invariant differential \(dx/(2y)\). The first two slope statements
also follow by inserting \(x=t^{-2}+O(t^2)\),
\(y=-t^{-3}+O(t)\) in the chord slope.

The moving pair \((\ell,p_s)\) has the same three possible directions
by its cubic, using only the integral coefficients. The following
two assertions hold after deleting finitely many fixed primes.

* At a maximum moving pole depth strictly larger than \(d\), at least
  two of \(J,C_0,K_0\) have that pole depth.
* Suppose \(d>0\) and
\[
     v(J),v(C_0),v(K_0)>-d,\qquad v(\Delta)>-2d.                 \tag{3}
\]
  Then the conclusions of plane25 §4 hold. In particular
  \(X\equiv m\bmod l^{n+1}\) and \(p_s\ne0\).

Here are the finite tests. At each slot let the directions numbered
\(0,1,2\) in displayed order have respective scalar amplitudes
\(x_i\) for the reference and \(t_i\) for the moving coordinates.
At the first slot put \(s=\rho\). In the unprojected four components
of \(\ell-W,\overline{\ell-W},\mathcal L,\bar{\mathcal L}\) the
reference columns can be taken as
\[
  (-1,0,C_s,5-2s),\quad (-1,0,0,2-s),\quad(0,0,C_s,3-s),
\]
and the moving columns as
\[
  (1,0,(P_0)_s,-5+2s),\quad (1,0,0,0),\quad(0,0,(P_0)_s,-5+2s).
\]
At the second slot replace \(s\) by \(-\rho\) and swap the first
two, and last two, components, then use (2) to project the columns.

The three rows of (2) on every two moving columns have every
two-row minor nonzero. This gives the first assertion. In the
second assertion the three tests therefore suppress every larger
moving depth, so all four columns make sense at depth \(d\).
At either slot the coefficient of \(x_i^2\) in the leading
quadratic \(\Delta\) is
\(\nu_i^2,-(\bar B)_i^2,(7+\rho)_i\), respectively.
Among the 81 patterns of four directions only
\[
              (0,1,0,1),\qquad (1,0,1,0),\qquad (2,2,2,2)
\]
can have a nonzero common solution. The first two have a
one-dimensional kernel with every amplitude nonzero and \(x_i=t_i\).
The last has a two-dimensional kernel parametrized by \(t_1,t_2\).
On it the quadratic \(\Delta\) has nonzero coefficients at
\(t_1^2,t_2^2\), and has no common projective zero with
\(x_1t_2-x_2t_1\). These assertions can be checked modulo 1009
with \(\rho=439\), since the required nonvanishings are polynomial
in the fixed constants. The canonical kernels hold identically
by (2), and the all-third columns are structurally of rank at most two.

All three possible patterns force \(p_s\ne0\), so invert the secant.
In the last, both \(t_i\) are nonzero and both \(x_i\) are nonzero,
the latter by the now nonzero diagonal coefficients of \(\Delta\).
In both slots \(X S(V)=p_s-\ell\) has a pole of depth \(d\).
If \(V\) were formal rather than near \(T_0\), \(p_s\) would be
small by the signed-depth calculation of plane25. Thus \(V+T_0\)
is formal of depth \(n+d\). For the reference \(H-2R_1\) is
formal of depth \(d\). The leading amplitudes are the reductions
of \(-l^d S(H-2R_1)\) and \(-l^d X S(V+T_0)\). Hence
\(t_i/x_i\) is the same in both slots. Indeed multiply each formal
point by two to remove torsion. Their formal logarithms have the
ratio of their nonzero free labels, by multiplying across by the
other label, and the formal parameter agrees with the logarithm
in leading residue. This contradicts the last coprimality test.
The two remaining cases give \(X\equiv m\bmod l^{n+1}\) by the
same formal-logarithm comparison as plane25.

## Canonical precision

For the integer packet retain the same label notation \(k_H\)
and reference order \(o,j'\) as in plane25 §5. At its selected
split prime \(l\), a nonzero integer lift has
\[
 \ell-W=O(l^d),\qquad
 (p_s)_o=W_o-r_o+O(l^d),\qquad(p_s)_{j'}=O(l^d).
\]
The same formulas hold at zero by choosing the nonzero moving
parameter through weak approximation as there. Consequently
\[
 \mathcal L_{j'}=O(l^d),\qquad
 \mathcal L_o=\nu_o W_o+B_o W_{j'}+\eta_o+O(l^d).
\]
The first cancellation follows from \(B+E+Q_0=0\) and the last
constant in (2). Also
\[
 \Delta=(\nu_o W_o+\eta_o)^2-B_o^2 W_{j'}^2+O(1).
\]
The weights have distinct norms, 34 and 2. Thus either orientation
works at unequal initial logarithmic depths and at least one works
at equal depths for the usual nonzero derivative. More explicitly
write \(b_i'=l^d\alpha_i'\) as in plane25 §5. Choose the order so
\(\nu_o b_o'-B_o b_{j'}'\) is a unit. The product test at equal
depths uses \(\operatorname{Nm}\nu\ne\operatorname{Nm}B\).
Then solve
\[
 \nu_o b_o'(k_H-1)-B_o b_{j'}' k_H+
               l^d\eta_o k_H(k_H-1)\equiv0\bmod l^{3d}.
\]
This gives \(v(\mathcal L_o)\ge d\), since \(v(k_H(k_H-1))\le d-1\).
It follows that the three linear tests have order at least \(d\)
and \(\Delta\) has order at least zero. Any fixed generic affine
reference projection such as \(Y=\operatorname{Tr}W\) has order
\(-d\) here since \(\nu\ne B\).

In fact \(\Delta\) can be required to have arbitrarily large
positive order. Write \(e_i=d+v(\alpha'_i)\), \(e=\max e_i\).
Both \(e_i\) are nonnegative, at least one is zero, and \(e\le d-1\).
On the local label disc use \(k_H\mapsto k_H+l^e z\), with \(z\)
divisible by \(l\). In the good formal neighborhoods \(l^d W_i\)
are integral analytic functions in \(z\), with first derivatives
given modulo \(l\) by differentiating \(b_o'/k_H\) and
\(-b_{j'}'/(k_H-1)\) with respect to \(z\). This follows by the
formal inverse logarithm and the stated Laurent expansions. In
particular the derivative of
\(l^d(\nu_o W_o+B_o W_{j'}+\eta_o)\) is a unit. At unequal initial
depths the slot with \(e_i=e\) supplies it alone. At equal depths
the same linear derivative test applies after dividing by
\(k_H(k_H-1)\), a unit. The derivative of \(l^{2d}\Delta\) is
therefore a unit too, since the complementary factor reduces to
twice the nonzero first summand. All bounded error terms in the
display for \(\Delta\) are integral analytic on the disc and
vanish after multiplication by \(l^{2d}\) in this derivative
calculation. Starting with \(l^{2d}\Delta\equiv0\bmod l^{2d}\),
lift to any higher precision by corrections divisible by \(l^{2d}\)
in \(z\). These preserve the orders of the three linear tests.
The ordered CRT packet allows the additional powers of the selected
primes exactly as in plane25. The expression \(\Delta\) depends on
the fixed moving input \(r\), and not on the moving secant lift, so
the zero-case weak approximations remain available.

No use of the arbitrarily high precision is required for the
soundness of (3).

Run python -B check_delta_selector_20261212.py with SymPy. The finite output is recorded in delta_selector_receipt_20261212.txt.
