# A homogeneous input scaling with degree at most 13,825

**Conditional on Alpöge's.** The [eight-line construction](README.md) with its [unit comparison](unit.md) admits a degree bound of **13,825** in eleven rational variables. The [translated quotient](translated.md) suggests subtracting the constant in the comparison. Here we also divide the difference by the contact scalar and store the input-scaled slope of the numerator point. The proof uses the same arithmetic inputs and the same rational-point explicit Vojta statement in dimensions at most two. The fixed coefficients have a terminating prescription. No expansion or evaluated threshold is claimed.

Keep §§1–2 and the carrier notation of the eight-line construction, including \(A,H,U\), \(F,Q,P_0,c=P_0/Q\), and the height estimate of the unit comparison. In particular every retained contact has \(v(c)=-1\) and \(F,X\) are units. For nonzero input put
\[
 Y_U=Xs_U,\quad g=X^2 f_U,\qquad J_1=f_Hg,\quad E_1=Y_U-s_H,
 \qquad J_2=f_{H-R}f_{U-A},\quad E_2=Xs_{U-A}-s_{H-R}.
\]
Define
\[
 W_i=1+c^2J_i+cE_i^2,\qquad W=W_1\overline{W_2},\qquad
 B_*=\frac{1-W}{c},\qquad
 t=1-q\frac{\operatorname{Tr}B_*}{q+\operatorname{Nm}B_*}.
\]
Use the original square condition (6) on
\[
 (t^2-7cF^8)(1-49c^2v^4)(1-49c^2w^4).                             \tag{H1}
\]
All displayed traces and norms are from \(K=\mathbf Q(\sqrt2)\) to \(\mathbf Q\). The inert-prime argument of the unit comparison applies to **any** \(B_*\). Thus \(q+\operatorname{Nm}B_*\ne0\) and \(t\) is integral at \(q\). In particular all exceptional tuples are excluded by (H1), which would force \(2v_q(t)<-1\).

## Ordinary comparison

At a retained simple prime, multiplication of the first reciprocal by \(X^2\) leaves its valuation unchanged. The noncancellation proof of the unit comparison applies to both tests. Each has nonpositive valuation equal to the minimum of the three valuations, and integral values reduce to one.

We need one more consequence of the same proof. A slot of \(W\) of valuation at least \(-1\) makes each of its two paired tests have valuation at least \(-1\). Hence in each corresponding pair the half-reciprocal depths satisfy \(d+d'\ge1\) and \(v(E_i)\ge0\). Indeed the reciprocal term has valuation \(2(d+d')-2\), and the error term valuation \(2v(E_i)-1\). At least one depth is positive. If the other depth were nonpositive, the positive depth would strictly exceed its absolute value, and since \(X\) is a unit the slope of greater pole depth would make the error have negative valuation. Thus both points in each pair are formal. Both slots of \(W\) cannot have valuation at least \(-1\), since that would make \(H\) and \(H-R\) formal at the same place, contradicting nonformality of \(R\).

Suppose now that both slots of \(W\) are polar. Then both valuations of \(B_*\) are nonpositive since they equal the corresponding valuations of \(W\) plus one. At least one is strictly negative by the preceding argument. Thus its norm dominates \(q\), and \(\operatorname{Tr}B_* /(q+\operatorname{Nm}B_*)\) is integral. This contradicts (H1), which requires \(v_p(t)<-1/2\). Hence one slot of \(W\) is a unit. That slot supplies the two **positive** error valuations, and the formal logarithm argument of §4 gives \(X-m\in p^2\mathbf Z_p\). The unit comparison's strict height margin \(184/485\) again forces equality for sufficiently large fixed anchor.

## Ordered witnesses

Use the canonical points of §5, adding the abscissa supports of \(R,[m]R\) to the preparation set. At each selected prime the passing slot has \(v(1-W)\ge2\), by the synchronized positive formal depths and \(v(E_i)\ge3\). In the opposite slot, the first pair reduces to \(R,[m]R\) and the other to the corresponding conjugates of \(-R,-[m]R\). The reciprocal products are units, and the slopes are integral, so both tests have valuation \(-2\). Hence the two slot valuations of \(B_*\) are at least three in the passing slot and exactly \(-3\) in the opposite one. Its norm is integral, its trace has valuation \(-3\) and \(v_p(t)\le-3\). The global nonvanishing of the denominator was already proved at \(q\).

For fixed canonical labels before taking limits, put
\[
 B_0=-E_1^2-\overline{E_2}^2.
\]
At the prepared places and at infinity, \(B_*=B_0+O(c)\) uniformly on the bounded regular patches of §5. Both real embeddings of \(B_0\) are nonpositive. Thus \(q+\operatorname{Nm}B_0\ge q>0\) and
\[
 t_0=1-q\frac{\operatorname{Tr}B_0}{q+\operatorname{Nm}B_0}\ge1
\]
at the real place. For the finite-place preparation take the regular initial index \(h_0\equiv1\pmod{64}\) of §5. The denominator and \(t_0\) at that index are **nonzero rational numbers** by the real inequalities, so each has fixed finite valuation on sufficiently small neighborhoods at every prepared finite place. Impose those neighborhoods in the choice of the modulus of §5, before using the prime packet. At such places and for sufficiently small \(c\), the actual denominator and \(t\) then have the same finite valuations as at that initial limit. On the real patches \(t\) stays bounded away from zero. Consequently \(e=7c F^8/t^2\) still tends to zero through positive values at infinity, has arbitrarily positive depth at the prepared finite places, and retains dyadic squareclass seven. In particular the square \(t^2\) does not affect the dyadic class, even if \(v_2(t)\) is nonzero. Its valuation is bounded there, so the positive dyadic depth still grows without bound. The factor \(t^2\) preserves parity outside the selected and prepared sets. This proves all hypotheses of the same Bhargava–Burungale theorem, giving rational witnesses for (H1).

## Clearing with a homogeneous slope

In §6 replace the two base components of \(s_U\) by the two of \(Y_U\). The terminal selector remains separate. Use the root pair \((l,k)=(Y_U,X)\) for \(U\). Thus \(g=(b_U-Y_U^2)/(2D)\), with \(b_U^2=Y_U^4+4DX^4\), and \(s_U=Y_U/X\), \(f_U=g/X^2\). These recover a point and all its coordinates on the nonzero input branch. Keep the two other point blocks unchanged. All three are free of rank four just as before.

Write \(L=1+\lambda r\), \(g_A=r^2 f_A\), and update the second chord expressions of §6 to
\[
 \begin{aligned}
 B_{U,\pm}&=rY_U\pm XL,\\
 C_U&=2Dg g_A+gL^2+g_A Y_U^2-2X^2r^2,\\
 I_U&=-Y_U L(rY_U+XL)-2D(XY_Ug_A+rLg).
 \end{aligned}
\]
These are the old expressions multiplied by \(X,X^2,X^2\), respectively. They have weights \(3,6,6\). The formulas for \(B_\pm,B_2,A_2\), the guard \(G\) and the chords remain valid, with unchanged weight bounds. The unit comparison's clearing becomes
\[
 \begin{aligned}
 L_1&=Q^2,& N_1&=L_1+P_0^2 f_Hg+P_0Q E_1^2,\\
 L_2&=Q^2 B_2^2,& N_2&=L_2+P_0^2 C_H C_U B_-^2+P_0Q A_2^2,\\
 N&=N_1\overline{N_2},& L_*&=L_1\overline{L_2}.
 \end{aligned}
\]
The weights of \(N_1-L_1,N_2-L_2\) are at most 10 and 26, since \(E_1=Y_U-s_H\) has weight one. Thus
\[
 N-L_*=(N_1-L_1)\overline{L_2}+N_1\overline{(N_2-L_2)}
\]
has weight at most \(\max(10+32,16+26)=42\). Cancel the contact denominator before forming the norm. Define
\[
 A_0=L_*-N,\qquad D_*=P_0 L_*/Q=P_0Q^3\overline{B_2}^2,\qquad
 J=\operatorname{Nm}A_0+q\operatorname{Nm}D_*,\qquad
 K_*=J-q\operatorname{Tr}(A_0\overline{D_*}).
\]
Here \(D_*\) denotes the new polynomial denominator of \(B_*\). We write \(D_{23}\) for the unrelated separator denominator of §6. Then \(B_*=A_0/D_*\), \(t=K_*/J\), and \(J\ne0\) at all guarded rational point characters by inertness. Weights of \(A_0,D_*,J,K_*\) are at most \(42,40,84,84\). The terminal monic equation becomes
\[
 Z^2=Q(Q K_*^2-7P_0 F^8J^2)(Q^2-49P_0^2v^4)(Q^2-49P_0^2w^4).
\]
The radicand is \((Q^3J)^2\) times (H1). Its weight is at most \(8+176+16+16=216\), so the root weighs at most 108.

## The signed depth at 23

It suffices to separate characters when \(X\ne0\), as the exterior factor already supplies zero. Keep the notation of §6 for \(V\) and the split depths \(a,h\) of \(A,H\). For each split slot of \(U\) use the **signed** depth
\[
 u=\max(-v_{23}(Y_U),-v_{23}(X))\le V .
\]
It can be arbitrarily negative even when \(V=0\). Since \(X\ne0\), the pair \((Y_U,X)\) is nonzero. Removing its common 23-adic scale, the two nonvanishing residue arguments of §6 give exactly
\[
 v_{23}(Y_U^2+X^2)=v_{23}(b_U)=-2u.
\]
Thus \(g\) has pole depth at most \(2u\). All pole depths below mean \(-v_{23}\), without replacing negative bounds by zero. The expressions for \(B_{U,\pm}, C_U, I_U\) are homogeneous in \((Y_U,X)\) with \(g\) assigned degree two. Their depths are bounded by \(a+u,2(a+u),2(a+u)\), up to computable constants. These bounds hold for either sign of \(u\).

Write \(s=a+h+u\) in the slot of \(N_2,L_2\). Then \(B_2,A_2\) have depths at most \(2s,V+2s\). The bounds for \(N_1-L_1,N_2-L_2\) are \(10V,10V+4s\), since for the first bound one uses just \(u\le V\). The identity for \(N-L_*\) gives depth at most \(26V+4s\) for \(A_0\), and the explicit cancellation gives \(24V+4s\) for \(D_*\). Over the six split depths \(d_i\) the resulting bounds for \(J,K_*\) are \(52V+4\sum_i d_i\), giving
\[
 -v_{23}(Z)\le76V+4\sum_i d_i+C\le92V+2\sum_i d_i+C.
\]
The last step uses only the upper bound \(\sum_i d_i\le8V\). Thus the depth estimate compensates for possible positive valuation of the separator denominator \(D_{23}=\prod\operatorname{Nm}(l_i^2+k_i^2)\), which still satisfies \(v_{23}(D_{23})=-2\sum_i d_i\). The uniform inequalities above include unbounded negative \(u\) without any compact-box argument. The constant \(C\) can be taken from the finite coefficient list as in §6.

Use exponent 92 in \(E_*\), \(k>C+15\) in the selector, and exponent 54 in the real envelope. For \(X\ne0\) the proof of separation now applies exactly as in §6. The polynomial element \(D_{23}T_*\) after cancellation is defined even on the unused \(X=0\) branch. The guard has unchanged degree at most 29. The translated rank-128 determinant therefore has total degree including the exterior input factor at most
\[
 1+128\cdot108=13{,}825 .
\]

The companion `check_homogeneous.py` independently checks the two-slot comparisons, homogeneous difference identities, terminal clearing, and depth inequalities on finite fixtures including large negative depths. The stated uniform estimates, arithmetic suppliers and geometric assumptions are separate from these computations.
