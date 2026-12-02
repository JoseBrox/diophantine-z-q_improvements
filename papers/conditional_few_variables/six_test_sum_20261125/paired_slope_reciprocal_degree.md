# Guard outside the norm: eleven variables, degree at most 179969

This improves the [five-factor paired-slope construction](paired_slope_degree.md) without changing its four elliptic tests, shared rational factor, contact arguments, height anchor, point algebras or ordinary rational abc and other retained arithmetic premises. The fixed positive shift \(B\equiv7\bmod8\) remains ineffective. The new determinant has eleven rational coordinates and degree at most **179969**, improving 192769.

## 1. Reciprocal gate with the guard outside the field norm

For nonzero \(X\) keep \(b=1+X^2,\ g=(b/X)^2\) and the four paired tests \(J_1,J_2,E_1,E_2\) of the preceding manuscript. Put
\[
 W_0=(1+cJ_1)(1+cJ_2)(1+cE_1^2)(1+cE_2^2),\qquad
 G=1+u/b^6,\quad u=1/c.
\]
Previously the reciprocal gate took the field norm and trace of \(G W_0\). Instead define
\[
 t=1+\frac{c\operatorname{Tr}W_0}{G(\operatorname{Nm}W_0+1)},\qquad e=7c/t^2 .
\]
This change moves the rational guard out of the norm, which removes one copy of its cleared numerator/denominator from the leading determinant weights.

Take a consumed prime \(v(u)=\mu>0\) odd. The four factors of \(W_0\) and the scalar \(G\) have nonpositive valuation and residue one whenever integral, by the parity proof of the preceding manuscript. In particular \(G\ne0\) and \(\operatorname{Nm}W_0+1\ne0\): if the norm were \(-1\), both slot valuations of \(W_0\) would be zero, giving norm residue 1 rather than \(-1\). The cleared BB terminal equation excludes \(t=0\), as below. The negative-odd pole obstruction forces
\[
 v(t)<-\mu/2 .
\]
In particular \(\operatorname{Tr}W_0\ne0\). Write \(D_0=(\operatorname{Nm}W_0+1)/\operatorname{Tr}W_0\). If both slots of \(W_0\) are integral, their residues are one, so \(D_0\) is a unit. If just one is a pole, the trace and norm-plus-one have the same negative valuation, again making \(D_0\) a unit. If both are poles of valuations \(w_1,w_2<0\), the numerator has valuation \(w_1+w_2\) and the trace has valuation at least \(\min(w_1,w_2)\). Thus in every case
\[
 v(D_0)\le0,\qquad v(D_0)\le\max(w_1,w_2).
\]
The inert case uses the repeated slot valuation. Since the new gate is \(t=1+c/(G D_0)\), its negative valuation gives
\[
 v(G)+v(D_0)>-\mu/2 .
\]
Both summands are nonpositive. Hence \(v(G)>-\mu/2\), and a maximizing slot of \(W_0\) has valuation greater than \(-\mu/2\). Every individual factor there has that same strict lower bound. The entire local paired-formality proof of [paired_slope_degree.md, §1](paired_slope_degree.md) now applies literally: \(v(b)<\mu/4\), the two paired products and errors pass, both point pairs are formal, and \(X\equiv m\bmod p^2\). All arbitrary-witness soundness statements, including the independent existence of a consumed prime and the height cutoff, are preserved.

## 2. Canonical and foreign-prime preparation

At a selected simple contact the successful slot of \(W_0\) has residue one, and the other slot is a pole or has residue one, giving \(v(D_0)=0\). The scalar \(G\) is a unit by the avoidance of \(1+X^2\) for the fixed nonzero integer input. Thus \(v(t)=-1,\ v(e)=1\) at every selected prime.

At a foreign prime with negative odd valuation of \(u\), the same four-factor parity argument applies to \(W_0\) and gives \(v(D_0)\le0\) whenever its trace is nonzero. The numerator \(\operatorname{Nm}W_0+1\) cannot be zero, by the same residue-one argument. If the trace is zero, the ratio \(\operatorname{Tr}W_0/(\operatorname{Nm}W_0+1)\) is simply zero. In either case it has nonnegative valuation. On canonical integer inputs \(v(G)=v(u)-6v(b)<0\) and \(v(c)>0\), so the correction term in the new \(t\) has positive valuation. This makes \(t\) a unit and \(v(e)>0\). Even valuations of \(u\) give even valuations of \(e\) outside seven; the parent contact factorization excludes any other positive odd valuation at unprepared primes.

At fixed places and positive real slope infinity, \(W_0\to1\), \(G\sim u/b^6\), and \(t=1+O(c^2)\to1\), with the fixed input held constant. Thus the actual \(e\sim7c\) has exactly the former dyadic, real and denominator preparation. The same BB product-pole theorem supplies the two ordinary pole coordinates and the terminal square root. No vanishing of the new rational denominators occurs in the prepared witnesses. This argument uses the parent prime pattern and no extra avoidance depending on later chosen pole witnesses.

## 3. Exact clearing and degree bound

Use the four raw weight pairs and exponents from the paired-slope construction. Their four factor weights sum to
\[
 98+102+96+104=400.
\]
Write \(W_0=N/L\) by multiplying those four cleared factors in the field algebra. Put
\[
 J_0=\operatorname{Nm}N+\operatorname{Nm}L,\quad
 T_0=\operatorname{Tr}(N\bar L),\quad
 J'=J_0(P_cb^6+Q_c),\quad
 K_0=Q_cJ'+P_c^2 b^6 T_0 .
\]
Then the new \(t=K_0/(Q_cJ')\) exactly on the guard. Use the same terminal square-root prescription
\[
 q^2=\mathcal R=(K_0^2-7P_cQ_c(J')^2)
                  (Q_c^2v^4-49P_c^2)(Q_c^2w^4-49P_c^2).
\]
At a consumed prime, \(J'\ne0\) by §1. If \(K_0=0\), the first factor has finite odd valuation while the two other factors each have finite even valuation. This proves nonzero \(t\) at a rational character with a terminal square root. Conversely clearing the denominator of the genuine normalized product pole gives precisely this monic equation, with its zero-ordinate cases allowed.

The point prefix, bounded-prefix separator, exterior input factor \(X\), and whole-character guard are the previous ones. The guard degree is at most \(8+89+96=193\); \(X=0\) is covered by the exterior factor, \(b=1+X^2\ne0\), and the shared factor numerator is automatically nonzero at every nonzero-input rational character passing a consumed prime. Thus it does not require an additional whole-character norm guard. In prepared witnesses it is also nonzero by the selected-prime/real preparation.

Since \(w(P_c),w(Q_c)\le89,96\), the operator weight ledger is
\[
 N,L:400,\quad J_0,T_0:800,\quad J':901,\quad K_0:997,
\]
\[
 w(\mathcal R)\le1994+2\cdot196=2386,\qquad w(q)\le1193.
\]
The point envelopes total 18; the terminal positive matrix envelope can be \(M_q=L_0r_0^{597}\), of degree 1194. Thus the separator has weight at most 1212. The rank remains 128, giving
\[
                 \boxed{1+128(1+193+1212)=179969}.
\]
This is an exact finite coefficient prescription (clear fixed rational denominators and normalize content), not an expanded polynomial or an assertion of its exact degree. The sufficient numerical \(B\) remains unevaluated. The old 192769 prescription remains valid. The accompanying [degree replay](verify_paired_slope_reciprocal.mjs) checks the finite weighted ledger and the gate inequalities; it does not independently establish the inherited arithmetic inputs.
