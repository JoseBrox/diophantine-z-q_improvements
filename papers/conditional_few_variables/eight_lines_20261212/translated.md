# Subtracting the constant in the trace quotient

**Conditional on Alpöge's.** The [eight-line construction](README.md) with its [unit comparison](unit.md) admits a further degree reduction to **14,337** in eleven total variables. The arithmetic inputs are unchanged. Only rational-point explicit Vojta in dimension at most two is used from the supplied conjectures. All fixed coefficients have a terminating prescription under these hypotheses. No numerical evaluation of the threshold or expansion is claimed.

Use the unit comparison without division by \(X^2\), including its height estimate and prime exclusions. Keep the two tests and their product \(W\), but put
\[
 A_*=1-W,\qquad
 t=1+qc\frac{\operatorname{Tr}A_*}{q^2c+\operatorname{Nm}A_*},\qquad
 e=7cF^8/t^2 .
\]
Equation (6) of the eight-line construction is unchanged on this chart. We use its polynomial clearing below, allowing the denominator in the new expression for \(t\) to vanish. We handle this possibility in the forward implication without dividing by the denominator.

## Soundness

At an exceptional point the lock gives \(n=v_q(c)=-1-8v_q(F)\) odd and at least \(-1\). Set \(w=v_q(A_*)\) in the unramified inert slot. If \(A_*=0\), the fraction is defined and zero. Otherwise the denominator has valuation \(\min(2+n,2w)\), since the two valuations have opposite parity. The trace has valuation at least \(w\), so
\[
 v_q\left(qc\frac{\operatorname{Tr}A_*}{q^2c+\operatorname{Nm}A_*}\right)
 \ge 1+n+w-\min(2+n,2w)\ge (1+n)/2\ge0 .
\]
The middle inequality uses integral \(w\) and odd \(n\). Thus \(t\) is integral and equation (6) is impossible because \(v_q(7cF^8)=-1\).

At a retained simple contact of the unit comparison, the two valuations \(w_1,w_2\) of \(W\) are nonpositive. If both were negative, the valuations of \(A_*\) would be the same, and the norm would have valuation \(w_1+w_2\le-2\), strictly below \(v_p(q^2 c)=-1\). Thus the denominator would be nonzero and the fraction would have valuation at least \(-\max(w_1,w_2)\ge1\). This would make \(t\) integral, impossible because \(v_p(7cF^8)=-1\). Hence at every such prime one slot of \(W\) is a unit. This conclusion also holds if the denominator vanishes as an algebraic number, since two negative slots would have made it nonzero. Each unit slot supplies both formal comparisons directly, independently of \(t\). The proof of the unit comparison now forces \(X=m\), with the same margin \(184/485\).

## Completeness

For integral \(X=m\ne0\) include the prime supports of the abscissae of \(R\) and \(A=[m]R\) in the fixed and input-specific exclusions. At the selected primes the canonical passing slot gives \(W\equiv1\), hence positive valuation of \(A_*\). In the opposite slot, the first pair reduces to \(R,A\) and the conjugated second pair to the corresponding conjugates of \(-R,-A\). Each reciprocal product is a unit, and each slope is integral. Both tests there have valuation \(-2\), so the opposite valuation of \(W\) and of \(A_*\) is \(-4\). Thus the trace has valuation \(-4\) and the denominator valuation is at least \(-3\). Whenever the fraction is defined it has valuation at most \(-1\), more than sufficient to give \(v_p(t)<-1/2\) and positive \(v_p(e)\).

The fraction is defined on the ordered witnesses for sufficiently large contact parameter. Indeed at the real place and every prepared place, the original boundedness gives \(A_*=O(c)\), so
\[
 q^2c+\operatorname{Nm}A_*=q^2c+O(c^2),\qquad t=1+O(c)
\]
with fixed nonzero \(q\). In particular the real denominator does not vanish. The rest of the original parity, dyadic and real preparation applies without change, and the Bhargava–Burungale theorem supplies the two ordinary witnesses.

## Degree

Use the polynomials of the unit comparison through \(N=N_1\overline{N_2}\) and \(L_*=L_1\overline{L_2}\), so \(W=N/L_*\). Replace the remaining expressions by
\[
 A_0=L_*-N,\qquad J=\operatorname{Nm}A_0+q^2P_0(\operatorname{Nm}L_*)/Q,\qquad
 K_*=QJ+qP_0\operatorname{Tr}(A_0\overline{L_*}).
\]
The division by \(Q\) is polynomial since \(L_*=Q^4\overline{B_2}^2\). Apply (10) of the eight-line construction with these polynomials. If \(J\ne0\) on a guarded point character then \(t=K_*/(QJ)\) and (10) implies (6). The only two uses of (6) in soundness above occur where \(J\ne0\) has already been proved. Conversely the prepared lifts have \(J\ne0\) and give (10).

The cancellation is exact in
\[
 N-L_*=(N_1-L_1)\overline{L_2}+N_1\overline{(N_2-L_2)} .
\]
Here \(N_1-L_1\) and \(N_2-L_2\) have weights at most 12 and 26 respectively. Consequently \(A_0\) has weight at most \(\max(12+32,16+26)=44\). The other term of \(J\) has weight at most \(8\cdot7+32=88\), so \(J,K_*\) have weights at most 88 and 96. The three factors of (10) now have weights at most 192, 16, 16. The terminal root weighs at most 112.

In the 23-adic calculation write \(s=a+h+u\) for the three split depths of the slot used in \(L_2,N_2\). Up to the same computable fixed coefficient errors, \(N_1-L_1\) has pole depth at most \(12V\), and \(N_2-L_2\) at most \(10V+4s\). This bounds \(A_0\) by \(28V+4s\). Over the six depths the bounds for \(J,K_*\) are \(56V+4\sum_i d_i\) and \(64V+4\sum_i d_i\). For the polynomial quotient in \(J\) use the explicit factor \(Q^7\) after cancellation. Hence
\[
 -v_{23}(Z)\le80V+4\sum_i d_i+C\le96V+2\sum_i d_i+C.
\]
Use exponent 96 in \(E_*\), \(k>C+15\) in the selector and exponent 56 in the real envelope. The guard has unchanged degree at most 29. The translated rank-128 determinant therefore has total degree, including the exterior input factor, at most
\[
 1+128\cdot112=14{,}337.
\]
The companion `check_translated.py` checks the new valuation inequalities, terminal identities and weight bounds. The earlier finite computations apply to the retained portions.
