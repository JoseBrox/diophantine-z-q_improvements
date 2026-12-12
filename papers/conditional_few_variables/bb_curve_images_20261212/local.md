# Every rational input outside a finite set survives the curve image

**Theorem.** Use the [base and the two BB surfaces](README.md) of §1, with either the original or the rescaled eight-line detector. The cubic denominator guard of the [latest chart](../eight_lines_20261212/shift.md) is allowed. Take any finite-type receiver over the base with its open guards. Suppose it admits a rational map over the base from either \(\mathcal X\) or \(\mathcal Y\) whose image has relative dimension at most one. Then the rational input projection of the receiver **contains all but finitely many elements of \(\mathbf Q\)**.

In particular, changing the soundness argument cannot fix this kind of rational compression. The statement even allows a map defined only on a dense open of the generic surface. It does not cover cutting down the BB surface by a further equation, imposing a new algebraic extension of its function field, or changing the base or its arithmetic. This result is independent of the verification of the global BB theorem. It uses the project carrier facts, the retained Sun packet and the classical Hasse–Minkowski theorem for conics. It requires no Vojta estimate.

We use the notation \(R,T,D=T^2-R\) from §1, with \(G\) denoting the carrier generator, \(S=\operatorname{Res}_{K/\mathbf Q} E\). Only the two surfaces in (1) are used here. The individual plus-class condition in (3) is stronger and cannot be presumed for this packet.

## 1. The local point test

The following cases suffice for smooth local points on both surfaces in (1). We work throughout with \(RTD\ne0\).

* If \(D\) is a square in the completion, put \(s=w=0\). Both products are nonzero squares.
* If \(R\) is a square, take \(s=\sqrt R\) and choose \(w\) with \(w^2+R=2d^2\) and \(w^2\ne\pm R\). This auxiliary conic has the point \(w=d=\sqrt R\), so there are infinitely many choices. The plus product is a nonzero square, while the minus product has a simple zero in \(s\). This gives a smooth point also on the product surface.
* At any \(p\ge23\) with \(v_p(R)\) even, scale \(s,w,T\) by the same power of \(p\) and \(R,D\) by its square so \(R\) is a unit. The roots scale by the corresponding integral powers, giving isomorphic surfaces over \(\mathbf Q_p\). If \(T\) has a pole then \(D\) is a square. If \(R\) is a nonsquare unit and \(T\) is integral then \(D\) is a unit. We can now assume both \(R\) and \(D\) are nonsquare units. Choose residues \(s,w\) with the same nonzero quadratic character of \(s^2+R,w^2+R\) and opposite nonzero characters of \(s^2-R,w^2-R\). Both products in \(\mathcal Y\) are square units, as is their product.

Here is the finite-field justification of the last choice. Write \(\chi\) for the quadratic character, extended by zero. Every prescribed pair of signs for \(\chi(x^2+R),\chi(x^2-R)\) occurs. Indeed the two individual sums are \(-1\), by counting the factorizations of a nonzero constant as a difference of squares. The absolute value of the mixed sum is at most \(2\sqrt p+1\), by Hasse on the smooth completion of \(y^2=x^4-R^2\) with two rational points at infinity. Each of the at most four forbidden \(x\) contributes at most \(1/2\) in the expanded sign indicator. The lower bound
\[
             \frac{p-3-2\sqrt p}{4}-2>0
\]
holds for \(p\ge23\).

## 2. Choose a dense set with arbitrary input

By [§2](README.md) the zero-dimensional case and the case of a split conic give a rational section over a base open. This already suffices since the carrier powers are Zariski dense. Otherwise we have the conic \(y^2-Rv^2=f w_0^2\) and the norm identity of that section on the BB surface. Spread these over a nonempty base open with \(f\) a regular unit, so that a nonempty open of each conic maps to the guarded receiver. Shrink also so that the norm identity specializes as an identity of rational functions on each surface. This only requires preserving a finite number of nonzero coefficients after reducing formulas in the monic square-root basis. In particular at a smooth local point of the BB surface the conic has a local point by the proper specialization argument in §2. We show that this open contains a soluble conic over each rational \(X\) outside a finite set.

Fix \(X\ne0\) for which the slice of the open is nonempty. Only finitely many \(X\) can be missed, by constructibility of the projection of a dense open. Choose \(A=[m]G\) for a nonzero integer \(m\) in a nonempty open of the first carrier so that the remaining open fibre is nonempty. This uses the Zariski density of these multiples. We can avoid \(F=0\) and all collisions of the contact shifts. Indeed \(F=B+qX^2+q(r-\bar r)/\sqrt2\) is nonconstant on this carrier even for fixed \(X\), as seen on the two geometric factors. There is **no requirement that \(m=X\)**.

Follow the ordered choices of [§5 of the eight-line proof](../eight_lines_20261212/README.md), preparing all primes below 23, all fixed bad primes, and the supports of \(X,m,F\), the nonzero shifts and their differences and the required point data, including the abscissae of \(G,A\). Use two indices
\[
                      H=[h]G,\qquad U_0=[j]G .
\]
Choose initial regular indices \(h_0\equiv1,\ j_0\equiv m\pmod{64}\) independently. This is possible by density in each progression, avoiding the point guards. At \(c=0\) the original normalizer tends to one. For the rescaled normalizer the limit has numerator \(q(1-\operatorname{Tr}B_0)\), denominator \(qF^4+\operatorname{Nm}B_0\), with
\[
 B_0=-(Xs_U-s_H)^2-\overline{(Xs_{U-A}-s_{H-G})^2}.
\]
Both limiting quantities are positive at the real place and nonzero rationals at the initial indices. Choose the simultaneous finite-place neighborhoods by fixing both indices modulo one sufficiently divisible integer \(N\) divisible by 64. Use bounded regular real patches with compact closure in each component, independently for \(H\) and \(U_0\). One may take products of patches since the point and chord guards separate these two roles for fixed \(A,X\). The limit is bounded away from zero there. This is the same compactness argument as for the original ordered preparation.

Take the prime packet for \(z\) sufficiently far in these neighborhoods, avoiding the finitely many \(z\) for which the remaining open is empty. At each selected prime the two annihilators of \(G\) from the [carrier audit](../../../docs/audits/compact_quartics_20261212/README.md) allow residues zero and one for \(h\) in the respective slots. Prescribe zero and \(m\) for \(j\) in those slots. The compatibility for \(j\) is exactly the compatibility for \(h\) multiplied by \(m\) at the packet primes, since the overlap with the original preparation divides 64 and \(j_0\equiv m\bmod64\). The two progressions can thereafter be used independently. Each has infinitely many returns to its real patches, and each such infinite subset is dense on \(S\) by the carrier simplicity and Mordell–Lang argument. Their product therefore meets the required open over \(X,A,z\).

At the resulting tuple \(P=(X,A,z,H,U_0)\), \(D\) is a square at all prepared places, including infinity. Indeed \(R/T^2\) is arbitrarily small there with positive real value and arbitrarily high positive depth also at 2. At every other unselected prime \(v_p(R)\) is even by the square denominator of the packet and the fixed supports. Thus §1 gives local solubility of the conic there. The selected primes have \(v_p(R)=-1\), so \(R\) is nonsquare globally.

## 3. Correct the last point separately at each selected prime

Fix one selected \(p\). The prime splits, giving two local elliptic curves for the two slots. In the first slot \(H,U_0\) are formal and in the second \(H-G,U_0-A\) are formal. Multiplication by \(X\in\mathbf Z_p^\times\) on the formal group is defined by the logarithm and its inverse. Define \(U_p\in S(\mathbf Q_p)\) by the independent prescriptions
\[
       (U_p)_1=[X]H_1,\qquad
       (U_p)_2=A_2+[X](H-G)_2 .
\]
Both components of \(U_p-U_0\) are formal. Multiplication by 4 is an automorphism on those formal groups, so \(U_p=U_0+[4]V_p\) for some \(V_p\in S(\mathbf Q_p)\).

The selected-prime calculation of the original proof now applies at \(U_p\). In each passing pair the depths agree and the slope error has valuation at least three times that depth by the formal logarithm expansion. The opposite pair reduces to \(G,A\) or \(-G,-A\) and has unit reciprocals by preparation. Hence \(v_p(T)=-1\) in the original comparison and \(v_p(T)\le-3\) in the rescaled comparison, by the [homogeneous calculation](../eight_lines_20261212/homogeneous.md) and [rescaling](../eight_lines_20261212/scaled.md). For the latter the two slots of \(B_*\) have valuations at least three and exactly \(-3\), so the trace has valuation \(-3\) and the norm denominator is integral. Even if a denominator should vanish at the local point, these valuation requirements on the slots persist on an open neighborhood, and we take a nearby point at which the denominator is nonzero. All the indicated local estimates hold there. Consequently \(D=T^2(1-R/T^2)\) is a square over \(\mathbf Q_p\).

Enforce the other nonempty algebraic opens on this neighborhood by varying \(V_p\). The pullbacks of their complements are proper since multiplication by 4 is dominant and the original tuple is in the chosen open. A nonempty smooth local open is Zariski dense here. By §1 and specialization, the conic is soluble at this nearby last point. Apply the [norm recurrence of §3](README.md), now **in reverse**. Its identity
\[
       f(U_0+[4]V)=c_0 g(V)\sigma(g)(V)
\]
holds whether or not the conic at \(U_0\) is soluble. Evaluate at the nearby \(V\) and at zero, requiring the norm factors to be units as rational functions at both points. This proves that \(f(U_0)\) is a norm locally. In particular the conic over the original tuple \(P\) has a point over \(\mathbf Q_p\).

Repeat this for every selected prime. The auxiliary \(U_p\) need not be the same global point. The conic tested for local solubility **is** the same rational conic at \(P\) throughout. Hasse–Minkowski supplies a rational point on it. Its rational points are then dense and meet the open mapping to the receiver. This proves the theorem.

The [local checker](check_local.py) verifies the finite-field choices and sample formal logarithm substitutions. These calculations are separate from the Hasse bound, the global prime-packet theorem, the geometric norm recurrence and Hasse–Minkowski. The local-to-global argument is a lead follow-up to the Astra 6.3 Persistent curve-image argument in the parent note.
