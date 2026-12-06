# Removing the input label admits nonintegers

Consider the precise modification of the [three-label first-order source](README.md) obtained by retaining the point pairs for \(t,z\), deleting the pair for \(n\) and its input comparison, and using the single ordinary discrepancy
\[
 (A_t+1)^2-2\gamma A_z(A_t+1)+A_z^2-1 .
\]
Retain the scalar pole, the ordinary weight and comparison machinery, and their guards. In the trace shift retain the two differences that are still present. A zero leaf can pad a comparison tree. All other choices and the order of prime selection are as in the source.

**Proposition.** For every exponent \(N\), the resulting system admits every rational \(X\) whose reduced denominator is coprime to \(2\cdot3\cdot7\cdot193\), including \(X=1/11\).

**Pell witnesses.** Write \(\gamma=A/Q\) in lowest terms with \(Q>0\). The source input polynomial is continuous at each dyadic integer. Its congruence \(\gamma\equiv0\bmod4\) on integers therefore holds on \(\mathbf Z_2\). In particular \(Q\) is odd and \(4\mid A\). The real inequalities in the source give \(\gamma>1\). The integer \(D=A^2-Q^2\) is positive and \(7\bmod8\). By the integer Pell theorem there is a unit \(u_0+v_0\sqrt D>1\) of norm one with \(u_0,v_0\) positive integers. For any positive power with coefficients \(u,v\), put
\[
 z=Qv,\qquad t=Av+u-1 .
\]
Then \(t,z\) are positive integers, \(u=t+1-\gamma z\), and
\[
 \Delta(\gamma,t,z)=0,\qquad
 \frac tz-\gamma=\frac{Dv}{Q(u+1)} .
\]
Given any finite set of finite places, choose powers arbitrarily close to the identity simultaneously and with \(v,u-1\) divisible by any specified integer. Indeed the initial unit has finite multiplicative order in each ring \((\mathbf Z/L\mathbf Z)[w]/(w^2-D)\). Along these powers \(t,z\) tend to zero locally and \(t/z\) tends to \(\gamma\) at every prescribed place. This remains true at a denominator prime of \(Q\) by making the initial precision deeper.

**Scalar pole.** Every place of positive depth \(v_p(R)>0\) sees \(X\in\mathbf Z_p\). To see this, let \(p\) divide its denominator, so that \(p\notin\{2,3,7,193\}\) and \(v_p(Y)=v_p(105)+2v_p(X)<0\). Then
\[
 v_p(r)=3v_p(Y)<0,\qquad v_p(e)\ge0,\qquad
 v_p(r-e)=v_p(r),\qquad v_p(R)=0 .
\]
At every odd positive-depth place the source divisibility \(v_p(k_N(\gamma^2-1))\ge v_p(R)\) holds by its same polynomial calculation on \(\mathbf Z_p\). The fixed computations at 2 and 7 likewise hold, as does the bound at 3. More explicitly, \(X\in\mathbf Z_2\) gives \(v_2(R)=14\) and \(R\) a dyadic square, and \(X\in\mathbf Z_7\) gives positive 7-adic depth. These identities follow either directly or by density of integers and continuity at the specified finite input. The scalar has no real pole.

Now prepare the reference at the positive-depth and fixed places. Choose the Pell powers above after fixing the preliminary reference, including the reduction orders that send \([z]P,[t]P\) into the desired formal disks. In both slots \(x([z]P)/x([t]P)\) approaches \(\gamma^2\) by the formal logarithm identity. Thus the three original scalar tests attain exactly the positive-depth bounds in the ordered integer-witness proof. At negative odd depth the pole argument uses only parity and at depth zero any pole of the native parameter has even order away from the fixed constants. The same real and dyadic conditions apply. Its native witnesses therefore exist.

**Ordinary comparisons.** The remaining differences are \([t]P,[z]P\). Their indices are nonzero, and their trace shift is at least seven because \(x(D)+d\ge0\) in both real embeddings. Prepare the two distinct lists by the original supplier with its prime cutoff above the prime factors of \(Q\). At every selected prime \(\gamma\) is integral. The canonical ratios are \(t,z\) modulo that prime in the chosen slot, so the displayed discrepancy vanishes there by the exact Pell identity. All formal, ratio and chart requirements are exactly those in the [ordered first-order proof](../ordinary_contact_conic_20261206/first_order.md). The fixed-place tests remain bounded on sufficiently small neighborhoods since they involve fixed rational \(\gamma\). Increasing the reference in the resulting progression avoids all forbidden points and chords. The ordinary poles and the conics are soluble. This proves the assertion for the stated source variant.

For the input \(1/11\) the reduced value is
\[
 \gamma=407613227814743971030418956/214358881 .
\]
Thus the obstruction includes exact algebraic discrepancies, actual integral elliptic indices, and ordered rational witnesses at the native poles. Any repair of this particular deletion must add a condition that can distinguish these Pell data.
