# A sextic in 26 rational coordinates by comparing two traces

**Theorem, 12 December 2026, conditional on Alpöge's.** There is an integer polynomial of exact degree six in **26 rational variables including the input** whose first-coordinate projection is precisely \(\mathbf Z\). The coefficient prescription terminates under the explicit assumptions. No defining numerical specialization has been computed.

Use the assumptions and notation of the [27-variable sextic](../sextic27_20261212/README.md), including the [saturated generator](../../../docs/audits/compact_quartics_20261212/saturation.md), rational-point truncated Vojta through dimension two and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2). For the selected primes use [Sun v5 Proposition 10.2](https://arxiv.org/html/2610.20691v5#S10) with the fixed Frobenius condition of [the prime selection proof](packet.md). This permits the choice of which of the two reductions of the reference point to put at the identity. The two traces then distinguish the possible assignments of the moving points, saving the coordinate that used to store an inverse.

## 1. Polynomial

Use exactly the [parent equations §1](../sextic27_20261212/README.md), with the following changes. Omit \(P_r\) and its equation, and set
\[
  Z=\operatorname{Tr}(V_r+B_r),\qquad
  J=\operatorname{Tr}\big(\rho(p_s-4B_r+V_r)\big),\qquad
  C_0+\rho C_1=\ell-V_r+b .
\]
These are affine substitutions. The full four gate rows are now
\[
\begin{aligned}
 R_*\operatorname{Nm}(V_r)&=1+u(u-\eta A_1)+u Z^2,\\
 u^2 B_0&=R_*^2+u C_0^2,\\
 u(1+u)B_1&=uJ^2+C_1^2+uF^2,\\
 uA_1L&=B_0^2+uB_1^2 .
\end{aligned}                                                    \tag{1}
\]
The remaining rows and the order of coefficient selection stay as in the parent, with the additional fixed exclusions \(p<13\). The literal coordinate list is

|Coordinates|Number|Rational equations|
|---|---:|---:|
|\(X\)|1|0|
|\(B_r,V_r,\ell,p_s,r,g\) over \(K=\mathbf Q(\rho)\), \(\rho^2=2\)|12|6|
|\(F,y,T_c,u\)|4|3|
|\(R_*,B_0,B_1,L\)|4|4|
|\(U_p,V_p,W_p,p',q'\)|5|3|
|Total|26|16|

Use the basis \(1,\rho\), and clear each rational row by the least positive common denominator before summing its square. Every row has degree at most three. The monomial \((p_s)_0^4\ell_0^2\) has coefficient one by the same scalar secant row as in the parent. Thus the degree is six and the content is one. Each variable occurs effectively, since the highest power in any one variable of a real sum of squares cannot cancel.

## 2. The two reference tests

Take \(X\ne0\). The direct point \(A_*\) from the parent exists even before the chart inversion at \(p_s\). Independently of the reference cubic, \(u=0\) would force \(R_*=0\) from the second equation of (1) and simultaneously \(R_*\operatorname{Nm}(V_r)=1\). Hence \(u\ne0\). The geometry and inert exclusion of [§3 of the parent](../sextic27_20261212/README.md) apply. They need no reference inversions. At the inert place \(J\) is rational, so \(J^2+F^2\) has even valuation at most \(2v_q(F)\) since \(-1\) is nonsquare. The original mass estimate (7) guarantees at least one retained ordinary or triple prime for \(B\) sufficiently large. We also give a [stronger unweighted estimate](axes.md) for variants that use only first-order congruences.

At such a prime write \(\mu=v_p(u)\), equal to 1 in the ordinary case and \(-1\) in the triple case, and \(\sigma=(1+\mu)/2\). The pole inequality and the unchanged last three gate rows give, as in the parent,
\[
                 v(R_*)\ge1+\mu,\qquad v(J)\ge0,\qquad v(C_i)\ge\sigma .
\]
In the first row of (1), \(1+u(u-\eta A_1)\) has valuation \(2\min(0,\mu)\), since \(\eta A_1\) is integral. The other term \(uZ^2\) has odd valuation if nonzero. Thus the right side is nonzero even when \(Z=0\). Consequently \(V_r\ne0\), and \(B_r=0\) would force \(a_0 V_r=0\) in the cubic, impossible. The entire reference chart of the parent now applies. With \(n_V=v(\operatorname{Nm} V_r)\), the two summands each have valuation at least \(n_V+1+\mu\), giving
\[
                        n_V\le-2,\qquad 2v(Z)\ge n_V+1.          \tag{2}
\]

Work in the two embeddings into an unramified extension of \(\mathbf Q_p\), writing \(V_i,B_i'\) for the images of \(V_r,B_r\). At each slot the reference gives
\[
 a_0/B_i'+B_i'+\delta/V_i+2b=V_i,\qquad
 x(H)=B_i'V_i,\qquad x(H-R)=a_0 V_i/B_i' ,
\]
where the coefficients are taken in that embedding. At \(v(V_i)=-d<0\), exactly one of \(B_i'\) and \(a_0/B_i'\) has valuation \(-d\). In the first case \(B_i'-V_i\) is integral and \(H\) is formal of depth \(d\). In the second \(B_i'\) has valuation \(d\) and \(H-R\) is formal of depth \(d\). Thus \(V_i+B_i'\) is polar of depth \(d\), with leading multiplier 2 or 1. At \(v(V_i)=e\ge0\), any pole of \(B_i'\) has depth at most \(e\).

At least one \(V_i\) is polar. If the other has valuation \(e\ge0\), then \(d\ge e+2\) by (2). The sole largest pole in \(Z\) would have depth \(d\), violating \(2v(Z)\ge e-d+1\). If both are polar but of distinct depths, the larger depth strictly exceeds half their sum and again violates (2). Both therefore have the same polar depth \(d\ge1\) and \(v(Z)\ge1-d\).

## 3. The possible assignments

Write \(b_i=1\) for \(H\) formal and \(b_i=0\) for \(H-R\) formal, so \(B_i'=b_iV_i+O(1)\), where the error is integral. For the putative branch \(p_s=0\), put \(q_i=0\) in both slots. If \(p_s\ne0\), restrict for the moment to primes with \(n=v(X)\ge0\) satisfying the signed-depth hypothesis (3) of the parent. There \(\ell\) agrees with \(V_i-b\) up to an integral error. The [four cases at a scaled secant](../balanced_quartic41_20261212/affine.md) give exactly one of \(U,V\) formal at depth \(n+d\). Put \(q_i=1\) for \(U\), \(q_i=0\) for \(V\). Then
\[
                              (p_s)_i=q_iV_i+O(1).
\]
Here the index denotes an embedding. For \(U\) formal the identity \(p_s=\ell+t\) has \(t\) integral. For \(V\) formal \(p_s\) has positive valuation. On the putative zero branch the same display holds at **every** retained prime without any hypothesis on \(n\).

Let \(w_i\ne0\) be the residues of \(p^d V_i\). From \(v(Z)\ge1-d\) and \(v(J)\ge0\), using the opposite images of \(\rho\),
\[
 (1+b_1)w_1+(1+b_2)w_2=0,\qquad
 (q_1-4b_1+1)w_1-(q_2-4b_2+1)w_2=0 .
\]
Thus the values of \((q-4b+1)/(1+b)\) must be opposite. For \((b,q)=(0,0),(0,1),(1,0),(1,1)\) they are \(1,2,-3/2,-1\). Outside the fixed exclusions only the first and fourth can pair. In particular \(p_s=0\) is impossible at the first retained prime, and the moving secant now recovers \(U,V\) globally. At any retained comparison prime an inert reduction could not give different \(b_i\), so the prime splits. The formal pairs are aligned.

The [formal logarithm argument](../sextic27_20261212/README.md) now gives \(X\equiv m\bmod p^{n+1+\sigma}\) with \(A_*=[m]R+\tau,\ 2\tau=O\), without dividing by the labels or assuming \(m\ne0\). The ordinary and triple masses, bounds for the omitted primes and height contradiction in §§3–5 of the parent give \(X=m\). The case \(X=0\) is already integral.

## 4. Integer witnesses

Choose the canonical secant for nonzero \(X=n\in\mathbf Z\), or the separate zero branch of the parent. Fix the source and prepared places before choosing the primes. Use [the ordered prime selection and CRT](packet.md) to choose the nine primes and \(k\). At each prime choose the indicated slots \(o,r\) with \(H=[k]R\) formal at \(o\) and \(H-R\) formal at \(r\). Their depths agree, say \(d\), and \(Z\) is integral. For \(n\ne0\), \(U=[n]H\) is formal at \(o\) and \(V=[n] (H-R)\) at \(r\). The canonical errors \(C_i\) have valuation at least \(d\) as in the parent. At zero set \(g=0,r=1,\ell=p_s+1+1/p_s\), using the coordinate \(r\) of the secant here. Approximate \(p_s\) by \(V_r-b-1\) at the \(o\) slot and \(1/p_s\) by \(V_r-b-1\) at the \(r\) slot to depth \(d\). Impose the same regular patches at all prepared places. These conditions are compatible by weak approximation in \(K\).

At \(o\) both \(p_s-B_r\) and \(B_r-V_r\) are integral. At \(r\) both \(p_s\) and \(B_r\) are integral. Thus \(p_s-4B_r+V_r\) equals \(-2V_r\) modulo integral terms at \(o\) and \(V_r\) at \(r\). The integrality of \(Z\) says \(2V_r(o)+V_r(r)\) is integral. The opposite images of \(\rho\) now give \(v(J)\ge0\) in either orientation. As \(n_V=-2d\), the first row of (1) gives \(v(R_*)=2d\). The remaining lifts at the selected primes follow from §6 of the parent.

At the prepared places and over the reals the reference and secant patches bound \(Z,J,C_i,1/\operatorname{Nm} V_r\). One may take initial \(k=2\) and preserve regularity by a preliminary congruence, since the new annihilators are odd. As before \(u-\eta A_1\) stays bounded while \(u\) grows, so \(R_*=O(u)\). The remaining estimates of the parent give \(L\ne0\) and \(e=7uL^2/A_2^2\) positive, less than one and sufficiently deep at every prepared place. Its squareclass is \(21q\prod_{i,j}p_{ij}\), with positive squarefree representative 7 modulo 8, square denominator and the required dyadic depth. The actual rational lift of all three pole rows follows from the same BB criterion. This proves both inclusions.

## 5. Attribution and reproduction

The Astra 6.3 terminal agent developed the two-trace test, the selection of odd orders at both slots and the [stronger height bound](axes.md), building on the paired points of Gabe Conant's notes with Astra 6.2 and the cited project constructions. The lead checked the Frobenius and CRT arguments against Sun v5, the two types of contact, the order of the two chart inversions and the canonical lifts.

Run `python -B check26.py` from this directory using Python 3.12 and SymPy 1.14. The [compiler](check26.py) reproduces the [receipt](trace26_receipt.jsonl). Each of the three illustrative positive-prime expansions has 793 monomials. The digest hashes the UTF-8 compact JSON list of exponent vectors and coefficients sorted by exponent vector, using the order in the checker. The tests include the Frobenius certificate, 30,528 choices of local leading units and exponents, 82,806 reference profiles, 151,875 gate profiles, 328,125 inert profiles, 208,080 signed-depth cases and 75 modular evaluations. Separate soluble fixtures change \(q\) to a negative number and adjust the constant so \(7u\) is a negative square. They test all sixteen rows on twelve zero and twelve nonzero lifts. These computations do not certify the defining coefficients or the global arithmetic.

The [separate replay](independent26.py) reconstructs the rows and compares every illustrative expansion against its digest with another 75 modular evaluations. The [independent audit](../../../docs/audits/conditional_fibers_20261212/README.md) also checks the two finite-field examples and both choices of CRT congruences.
