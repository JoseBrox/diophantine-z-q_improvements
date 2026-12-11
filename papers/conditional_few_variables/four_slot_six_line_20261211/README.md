# Four quadratic contact coordinates on a split genus-two cover

This combines a split six-contact surface, a four-coordinate quadratic block and a positive height margin. Substitution in the retained dimension-two Vojta receiver with its binary norm guard gives the same 46-variable ledger, not a smaller quartic. It reduces the prime packet to six contact forms plus two guard forms.

## The fixed cover

On the affine chart of \(\mathbb F_1\) with base \(U\) and fibre \(t\), take
\[
  (r_1,\ldots,r_6)=
   \left(1+U,\ 1-U,\ -1+U,\ -1-U,\ 1+\frac{U}{U-3},\ -1+2U\right)
\]
and \(P=\prod_i(t-r_i(U))\). Let \(H=S_\infty+f\), where \(S_\infty\) is the negative section and \(f\) a fibre class. The five affine graphs have class \(H\); the remaining graph has class \(H+f\) because it meets \(S_\infty\) transversely at its simple pole \(U=3\). The branch divisor consists of the six graphs and that vertical fibre. On the negative section \(t\) has pole order one, so \(P\) has even pole order six. At the generic point of the fibre \(U=\infty\), use \(t/U\); \(P\) again has even pole order six. Thus the branch class is \(6H+2f\). Since \(K_{\mathbb F_1}=-2H-f\), the canonical class of the double cover is the pullback of \(H\).

The resolution is crepant. There are two ordinary triple points, both at \(U=0\). At \(t=-1\) the intersecting graphs have slopes \(1,-1,2\), and at \(t=1\) the slopes are \(1,-1,-1/3\). The other finite intersections of pairs among the five affine graphs are at \(U=\pm1,2,2/3\); the corresponding collision ordinates are \(0,0,3,1/3\), respectively. The rational graph there has ordinates \(1/2,5/4,-1,5/7\), so makes no additional triple. At infinity it has leading value zero in \(t/U\), while the affine graphs have leading values \(1,-1,1,-1,2\). At \(U=3\) the affine section values are distinct and the graph pole lies on \(S_\infty\), transverse to the vertical branch fibre. Hence every other intersection is a pair of finite tangency order. A pair of order \(j\) gives the double-cover singularity \(xy=s^{2j}\). Blowing up an ordinary triple adds the exceptional as a branch curve, with zero canonical discrepancy, and leaves transverse pairs only. This proves the canonical assertion on a smooth resolution. The generic fibre is a genus-two cover of the \(t\)-line, since its six roots are simple.

On the affine chart
\[
                  h_H(U,t)=h([1:U:t])+O(1).
\]
The class \(H\) is nef and big, and its pullback dominates a fixed positive multiple of an ample height off fixed closed support. Empty-boundary [Vojta for degree-at-most-two points](https://arxiv.org/abs/math/9806171) on the resolution therefore gives, off a fixed proper projected exceptional set,
\[
           \sum_{v_p(P)\ {\rm odd}}\log p
               \ \ge (2-\varepsilon)h_H(U,t)-O(1).
\]
Indeed a lift uses at most the quadratic field of the squareclass of \(P\), with normalized discriminant at most half the odd prime mass plus a fixed constant.

## The quadratic block and usable prime mass

Put \(U=\kappa/M,\ t=A/M\) and \(L=\kappa-3M\); \(L\) is affine and need not be a new coordinate. Keep the receiver's scalar \(u\). In the four additional coordinates \(A,T,Q,J\) impose the quadratic equations
\[
\begin{aligned}
    T&=A^2-M^2,\\
    Q&=(T-\kappa^2)^2-4\kappa^2 M^2,\\
    J&=L[T-2\kappa(A-M)]-\kappa M(A+M-2\kappa),\\
    Lu&=QJ.
\end{aligned}
\]
The first four scaled factors give \(Q\); the last two scaled factors give \(J/L\). Thus \(u=M^6P\) exactly on \(ML\ne0\), with the same squareclass as \(P\). The fixed positive source may be chosen so \(M>\kappa/3\), excluding \(L=0\).

Outside fixed coefficient primes, discard only \(v_p(M)<0\) and the tube \(v_p(L)>0\) where \(M\) is integral. They cost at most \(d_{\rm den}(M)+h(M)+O(1)\), where \(d_{\rm den}\) is the logarithmic radical of the reduced denominator. In the remaining places all six scaled roots \(M r_i\) are integral, including when \(v_p(M)>0\), because \(L\) is a unit. If \(A\) is integral then \(u\) is integral; if \(A\) has a pole then its valuation is repeated in all six factors and \(u\) has even valuation. Hence every retained odd place has positive odd depth in \(u\) and integral \(M\). Since \(h_H(U,t)\ge h(M)-O(1)\), the usable mass is at least
\[
             (1-\varepsilon)h(M)-d_{\rm den}(M)-O(1).
\]
For the [retained weighted source and binary guard](../dimension_two_contact_20261211/binary_norm_guard_46.md), \(d_{\rm den}(M)\le0.51h(M)+O(1)\), whereas the false-input upper bound on the same integral-\(M\) comparison primes is \(0.196h(M)+O(\log(2+h(M)))\). This gives a strict margin. No numerator-of-\(M\) radical has to be discarded.

## Interface with the ordered receiver

For the fixed exceptional set use the two-prime binary norm guard of the cited construction on \(t=A/M\). Choose its carrier-split primes \(q,q'\) after fixing the exceptional set and take \(\kappa=qq'\); the retained weighted trace preparation gives \(v_q(M),v_{q'}(M)\le0\), so \(U\) reduces to zero at both. At this fibre the six contact reductions are \(\pm1\), and the vertical pole is elsewhere. The binary norm row is
\[
    A_1^2-qq'A_2^2=\alpha(A-s_1M)(A-s_2M).
\]
As in the cited proof, its fixed signs avoid the finitely many projected exceptional residues, leaving a permissible finite residue away from \(\pm1\) at each guard prime. For canonical points \(M\) is a unit there by the retained preparation. Choose the fixed shifts \(s_i\) distinct and sufficiently large and \(M\) sufficiently large; the two shifts and the six contact roots are then distinct on every canonical real fibre.

For fixed genuine input and carrier point, \(M,U\) are fixed before the prime choices. Write \(t=N/(Dw)^2\) with \(D\) clearing the six rational roots and two guard shifts and prime to the prepared guard primes. The eight forms \(N-D^2\theta_i w^2\) are exactly of the same type as in the pinned compatible prime packet. Take the retained congruence, reference and avoidance conditions for that packet; in particular each selected prime can be chosen beyond the support of \(M,L\) and the distinct-root differences. A selected prime cannot divide \(w\): it would also divide \(N\) and force all selected prime values to coincide. The exact identity
\[
                u=\left(\frac{M}{(Dw)^2}\right)^6
                       \prod_{\rm six\ contacts}p_i
\]
gives the six selected depths one and even depth at the other unprepared primes. The two guard primes in the packet are used for the norm row as in the pinned proof; the retained local and real preparation makes the reciprocal contact small before applying the square-denominator criterion. This does not assert an independent proof of the simultaneous prime/reference supplier.

The substitution in the retained ledger uses \(38\) receiver coordinates, \(X_4,M\) for the weighted source, the four contact coordinates, and two norm witnesses: \(46\) in all. All four displayed contact rows are quadratic. Their replacement does not claim a new fully specified coefficient list, a new bound on total variables, or a new treatment of the retained zero-input branch.
