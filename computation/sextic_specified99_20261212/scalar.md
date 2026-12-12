# Removing the specified scalar trace coordinate

Here \(p=193,\ C=p^8,\ A=9,\ B=15,\ k=2^{26}3^4 7^2p^{12}\). Write \(R\) for the physical scalar weight and \(r_{\rm inv}\) for the balanced coordinate called rinv. In the [balanced 138-variable source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/f4705766b5ff5336440221dc1be428cc641a98fa/computation/three_label_specified138_balanced_20261207/README.md),
\[
 r_{\rm inv}=1/(pR),\quad Z_{\rm phys}=p^{20}Z_{\rm ratio},
 \quad R^{-1}T_*=p^{-3} Z_{\rm err},\quad T_*=k\,x(Q_z)/x(Q_m).
\]
Use the new unscaled reference square \(F_2=f(H)^2\). Delete the constant term of the physical scalar factor and define
\[
 V=R(W_s-1)=R^{-1}p^{-36}F_2+p^{-60}Z_{\rm phys}^2+R^{-2}T_*^2
   =p^{-35}r_{\rm inv} F_2+p^{-20}Z_{\rm ratio}^2+p^{-6}Z_{\rm err}^2 .
\]
This is a quadratic expression, with no quantified entries of its own. In the previous balanced rows the physical \(J_s=C^2R W_s\) was \(p^9\) times the stored ScW. Thus their field equation, after the reference rescaling, is precisely \(\mathrm{ScW}=p^7(R+V)\). Their rescaled trace argument was \(1+p^7\operatorname{Tr}(1/\mathrm{ScW})\).

Use the two cubic equations \(I V=1\) for \(I\in\mathbb Q(\sqrt2)\), instead of the two ScW equations. Use the linear expression
\[
 s=1+\operatorname{Tr}(I),\qquad D_s=7/(9 C^2 R)=7r_{\rm inv}/(9p^{15})
\]
in the five-coordinate scalar native pole. This saves one rational coordinate. No division at a zero of \(V\) is permitted or needed. For any rational witness the displayed product forces \(V\ne0\) in the field and under every local embedding. The quotient equations use the same nonzero physical abscissae as before.

## Scalar soundness

At a consumed prime away from \(p\) let \(\mu=v(R)>0\) be odd. These primes exclude the bad and ramified places, and \(k\) is a unit. The three terms of \(V\) have valuations congruent to \(-\mu,0,-2\mu\bmod4\) because all the nonzero tested abscissae have even valuation. They cannot cancel at their minimum. The native inequality \(2v(s)<-\mu\) implies \(v(\operatorname{Tr}(I))<-\mu/2\), so some slot has \(v(V)>\mu/2\). The trace step uses only the ultrametric inequality and works at an inert prime as well. This gives
\[
 v(f)>3\mu/4,\qquad v(Z_{\rm phys})>\mu/4,\qquad v(T_*)>5\mu/4 .
\]
These imply the original successful-slot bounds. At \(p=193\) one has \(\mu=17,\ v(D_s)=-33\). Thus \(v(s)\le-17\), so some slot has \(v(V)\ge17\). The valuation classes at that slot are \(3,0,2\bmod4\), excluding \(17\). Every term therefore has valuation strictly greater than 17. This yields exactly
\[
 v(f)>35,\qquad v(Z_{\rm phys})>77/2,\qquad v(x(Q_z)/x(Q_m))>27/2 .
\]
The three formal-depth bounds and the balanced effective endpoint are unchanged. The parity comparison does not use a local curve argument at 2 or at bad reduction.

## Prepared integer witnesses

On integer input let \(n=\gamma_*=1+3p^7 r g/32\) and put \(\Lambda=k(n-1)^2\ne0\). Before choosing the reference, include in its finite preparation every place in the numerator or denominator of \(R\) together with \(2,3,7,193\). At each such rational prime \(l\), set \(\mu=v_l(R)\), \(\tau=v_l(\Lambda)\). Prepare the reference in both slots deeply enough that the first summand of \(V\) is arbitrarily small relative to \(\lambda=(\Lambda/R)^2\). Fix the reference provisionally and choose a sufficiently divisible Pell power. Then \(Z_{\rm phys}\) tends to zero, \(m/z\to n-1\), and \(T_*\to \Lambda\) in both slots. Consequently \(V/\lambda\) can be made arbitrarily close to one in both slots. The limiting denominator and the limiting ratio are nonzero.

These finite conditions use the same order as the [three-label source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/three_label_abscissa_20261206/README.md#order-of-integer-witnesses). They hold also at bad or ramified places. Indeed over each finite completion a sufficiently small formal subgroup is open of finite index by compactness, and its logarithm is an analytic coordinate with \(x\log^2\to1\) at the origin. A common multiple puts the fixed nontorsion generator in all these subgroups. The two moving indices are \(z/2,m/2\), so the ratio of abscissae tends to the square of the limiting index ratio. This uses no assertion of good reduction at these places. The reference may be chosen by divisibility and narrowed to an open disk. The later reference CRT preserves all those disks. Only finitely many places have been added, and all are fixed before the ordinary primes are supplied.

Choose the relative accuracy so that \(\operatorname{Tr}(1/V)\) has valuation \(v_l(2)-2(\tau-\mu)\), using accuracy strictly better than \(v_l(2)\) in both slots. In particular at the dyadic place one takes more than one digit. In the following cases this valuation is negative, so \(v_l(s)\) is the same and
\[
 v_l(D_s/s^2)=4\tau-5\mu+v_l(7/9)-2v_l(C)-2v_l(2).
\]

* At 2, \(\mu=14\) and \(R\) is a local square by the original preparation. Since \(n\) is divisible by four, \(\tau=26\). The displayed valuation is 32 and the squareclass is seven.
* At 193, \(\mu=17,\ \tau\ge26\), giving valuation at least three.
* At 3, \(\mu=v_3(r)+3,\ \tau\ge4+2(v_3(r)+1)=2\mu\). At 7, \(\mu=1+v_7(r),\ \tau\ge2+2v_7(r)=2\mu\). Both give positive valuation.
* At any other positive \(\mu\), the input formulas give \(v_l(n-1)\ge v_l(r)\ge\mu\), hence \(\tau\ge2\mu\). At negative \(\mu\), integrality gives \(\tau\ge0\). In both cases the displayed valuation is positive.

At all other places \(D_s\) is a unit and the valuation of \(D_s/s^2\) is even. Each real value of \(V\) is positive, as \(R>7p^{17}\) and \(f\ne0\). Hence \(s>1\) and \(0<D_s/s^2<1\). This verifies the square reduced denominator, real, and dyadic conditions of the native realization without changing the ordinary primes or the effective inequalities.
