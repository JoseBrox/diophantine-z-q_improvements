# Exact polar surplus in the split cubic Kummer pencil

Use the resolution of \(w^2=A(x)B(y)\), \(F=x+y\) in the [Kummer logarithmic bound](moving_kummer_sharp_log_bound.md): the ordinary double points are resolved, followed by two blowups of pencil base points over \((\infty,\infty)\). Write \(H_x,H_y\) for the full inverse images of the coordinate infinity divisors. Write \(J\) for the strict exceptional curve of the ordinary double point at \((\infty,\infty)\), \(E\) for the sum of the two new exceptional sections, and \(M\) for the sum of the six exceptional curves over a coordinate infinity and a finite branch point in the other coordinate. Put \(D_\infty=(H_x+H_y)_{\mathrm{red}}\), and \(F_\infty=F^*[\infty]\). There are exact divisor identities
\[
 H_x+H_y=F_\infty+J+2E,\qquad
 2(K_Y+D_\infty)=F_\infty+J+4E+M,
 \tag{1}
\]
where \(K_Y\) is the divisor of the regular Kummer two-form. In particular the coordinates need not have comparable height to \(F\) without compensation: when their poles cancel, the sections \(E\) supply the missing height.

## Divisors on the pencil surface

At a general point of either strict coordinate infinity line the corresponding rational coordinate has pole order two. At a mixed ordinary double point the local resolution of \(w_0^2=uv\) gives multiplicity one on its exceptional curve and multiplicity two on the strict infinity line; the sum \(F\) has the same pole orders there. Over \((\infty,\infty)\) use \(1/x=s,\ 1/y=st^2\) and \(h=1+t^{-2}\), so \(F=h/s\). Along the central exceptional \(s=0\) both coordinate poles and the pole of \(F\) are of order one. At each base point \(s=h=0\), the blowup contributes order one to each of \(H_x,H_y\), and no polar order to \(F\): in the chart \(h=sv\) the pencil is \(F=v\), and the exceptional section is \(s=0\). The other chart, \(s=hv\), has \(F=1/v\), with the exceptional section \(h=0\) meeting the strict central polar curve \(v=0\) transversely.

Thus the coefficients of \(H_x+H_y\) on the two strict lines, the mixed curves, \(J\), and the two sections are \(2,1,2,2\), respectively. Those of \(F_\infty\) are \(2,1,1,0\). In particular \(2D_\infty=H_x+H_y+M\). The two-form is nonvanishing on the Kummer K3 before the two base-point blowups, and acquires a simple zero on each new exceptional section, so \(K_Y=E\). This proves (1).

The support of \(D_\infty\) is simple normal crossings. For any fixed finite value \(b\), the reduced fibre \(F=b\) is also simple normal crossings and its only intersections with \(D_\infty\) are transverse intersections with the sections \(E\), in the \(F=v\) chart. In particular
\[
 D_{\mathcal B}=D_\infty+\sum_{b\in\mathcal B}(F^*[b])_{\rm red}
\]
is an SNC divisor for any fixed finite set \(\mathcal B\) of distinct finite values.

## Pullback to a moving component

Under the dominance and cotangent hypotheses of the [global abelian carrier bound](moving_kummer_sharp_log_bound.md#a-global-bound-over-an-abelian-carrier), let \(p:Z\to Y\) be the Kummer projection of a smooth projective model, \(f=F\circ p\), and let \(\Delta'\) be the full reduced inverse boundary of \(D_{\mathcal B}\). Then for an effective representative \(K_Z\),
\[
 K_Z+\Delta'\ \ge\
 \sum_{b\in\mathcal B}f^*[b]+\tfrac12 p^*(F_\infty+J+4E+M).
 \tag{2}
\]
To see this directly, pull back the Kummer two-form and wedge with the invariant carrier forms as in that proof. At a boundary prime, all local boundary parameters may be counted together, because the differential wedge loses at most one power of a uniformizer. Adding that prime in \(\Delta'\) restores this one power. The coefficient of the pulled-back two-form also contains the local equation of \(E\), so its full order is added again. This gives \(K_Z+\Delta'\ge p^*(K_Y+D_{\mathcal B})\); (1) and reducedness of all finite fibres give (2). The same simultaneous calculation counts the carrier axes if they are included in \(\Delta'\), with the coefficients in the global abelian carrier bound. If a log resolution is needed, apply the calculation on the resolved model with its full reduced inverse boundary.

For the union-truncated counting function (one truncation per place for the whole reduced boundary), the added counting cost is bounded by
\[
 N^{(1)}(\Delta')-N^{(1)}(\Delta_{\rm old})
 \ \le\ N^{(1)}(p^*E)+O(1)
 \ \le\ h_{p^*E}+O(1).
\]
Here \(\Delta_{\rm old}\) uses just the finite fibres and the polar fibre, with any common trace boundary included in both. Indeed the only added support is over \(E\); on fixed integral models a good place counted newly must meet \(p^*E\), while truncation never exceeds the untruncated local height. The archimedean local height of an effective divisor is bounded below away from its support. Thus the extra \(2h_{p^*E}\) in (2) pays for adding these sections and still leaves \(h_{p^*E}\), in addition to the half-heights of \(J\) and \(M\), before other arithmetic losses.

## Local meaning and limit of the surplus

At a good nonarchimedean place of odd residue characteristic, use normalized valuations, and assume the coordinates are finite on the point. If \(d_x=-v(x)>0,\ d_y=-v(y)>0\) are unequal, then \(v_E=0,\ v_J=\min(d_x,d_y)\) and \(v_{F_\infty}=\max(d_x,d_y)\). If \(d_x=d_y=d\) and \(n=\max(0,-v(F))<d\), then the blowup ideal \((s,h)\) in the chart above has depth \(d-n\), since \(v(s)=d\), \(h=F/x\). Hence \(v_E=d-n,\ v_J=n\), giving the doubled boundary contribution \(4d-2n\) in (1). For monic cubics, at such a cancellation place \(A(x)B(y)\) has squareclass \(-1\), since \(y/x\equiv-1\) and the monic leading terms dominate. It therefore gives no ramified-prime saving at that place.

If \(x\) has a pole of depth \(d>0\) and \(y\) approaches a finite root \(b_0\) of \(B\) to depth \(e>0\), the corresponding mixed exceptional contribution is \(\min(d,e)\). It is the order of the ideal \((u,v,w_0)\), with \(u=1/x\), \(v=y-b_0\) and \(w_0^2=uv\) up to a unit. The doubled boundary contribution is \(d+\min(d,e)\). In contrast, if \(x\) has a pole and \(y\) stays away from those roots and infinity, only \(F_\infty\) contributes, with depth \(d\). There is no generic surplus on that divisor. Thus (2) quantifies the extra height from cancellation and mixed contacts, but neither proves containment of the discarded primes in those regions nor pays for every contribution of the enlarged truncated boundary.
