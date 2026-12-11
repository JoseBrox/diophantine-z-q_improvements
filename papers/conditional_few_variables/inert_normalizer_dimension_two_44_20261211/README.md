# A 44-variable quartic with Vojta in dimension two

**Conditional theorem.** Under the same conjectural and arithmetic inputs as the [45-variable surface-Vojta construction](../inert_guard_dimension_two_45_20261211/README.md), there is an integer polynomial of exact degree four using **44 total rational variables, including the input**, whose rational input projection is \(\mathbb Z\).

The change absorbs the stored base parameter into the homogeneous contact block. The price is that the contact scalar now has the wrong sign of valuation at the inert prime when the source has a pole. A change to two receiver coefficients, the norm offset and the pole scale handles that case without additional coordinates. This is a qualitative coefficient choice, not a fully evaluated instance. The arithmetic and compatible prime-pattern hypotheses are unchanged.

## 1. Four homogeneous contact coordinates

Keep the input preprocessing, carrier, weighted trace and source
\[
  Y=1+qX^2,\qquad Y_2=Y^2,\qquad
  M=B+8\bigl(Y_2^2+\operatorname{Tr}(\lambda hp)+6Y_2\bigr)
\]
of the 45-variable proof. In particular \(M>0\). Use \(U=b_0+q/M\) only in the proof, and write \(N=b_0M+q\). In the new four contact coordinates \(A,L,T,Q\), put
\[
\begin{gathered}
 L=M^2,\qquad
 P_N=(b_0^2+b_0+1)L+(2b_0+1)qM+q^2,\\
 LT=A^2-P_N(P_N+L),\qquad LQ=T^2-A^2,\qquad
 Lu=5q\,Q(A-2P_N-5L).
\end{gathered}                                                    \tag{1}
\]
The displayed expression \(P_N\) is affine in stored coordinates, not a new variable. At \(t=A/L,\ P(U)=U^2+U+1\), one has \(P_N=LP(U)\), and
\[
 u=5q\,M^2 P_0(t,U),\qquad
 P_0(t,U)=(t^2-P(U)^2)(t^2-(P(U)+1)^2)(t-2P(U)-5).
\]
In particular the squareclass used for the height calculation is unchanged. The four rows are quadratic and there is no stored \(U\).

## 2. Modified normalizer and rescaled pole

Keep \(\omega=2+\sqrt2\) and the detector rows of the 45-variable proof, except that \(Q_r^2\) in the last row is replaced by \(q^2Q_r^2\). Thus at \(c=1/u\) its value is
\[
 W=1+c^3 C^4+q^2c^4\bar I^{\,4}+\omega cJ+3\omega c^2\overline{K'}.
\]
Use the two quadratic rows
\[
 D_s\operatorname{Tr}W_s=\operatorname{Nm}(W_s-qu),
 \qquad (T_p-u)(qu+D_s)=u .                                     \tag{2}
\]
The original \(u=0\) contradiction at the prime above \(3\) still applies: \(q^2,\omega\) are units there and the term \(3\omega\overline{K'}\) has odd valuation. Thus on the physical chart \(W_s=uW,\ D_g=D_s/u\), and
\[
 q+D_g=\frac{\operatorname{Nm}W+q^2}{\operatorname{Tr}W},
 \qquad
 T_p=u\tau,\qquad \tau=1+\frac{c}{q+D_g}.
\]
The trace is nonzero on any solution of (2) with \(u\ne0\): if zero, the norm equation gives \(W=q\), a contradiction. The second row excludes \(q+D_g=0\).

In the projective pole replace just \(U_0V_0=T_p^2-7u\) by
\[
                         U_0V_0=T_p^2-7uL .                   \tag{3}
\]
The rows \(p_0^2=7uP_0'\), \(q_0^2=7uQ_0'\) stay as they are. At \(R_{\rm pole}=7uL\) these two rows are precisely the usual projective pole rows with the two witnesses \(p_0,q_0\) divided by \(M\), since \(L=M^2\). Consequently the physical scalar when \(T_p\ne0\) is
\[
                       e=\frac{7uL}{T_p^2}
                          =\frac{7M^2c}{\tau^2}.
\]
The local odd-depth argument also applies if \(T_p=0\): for every good prime where \(v_p(R_{\rm pole})\) is odd, each nonzero \(P_0',Q_0'\) has odd valuation and the two signed products \(1\pm P_0',\,1\pm Q_0'\) give an even valuation in total. The last two pole rows force \(v_p(T_p)<v_p(R_{\rm pole})/2\), as in the paired receiver.

At an ordinary retained prime with \(M\) a unit, the added factor \(q^2\) is a unit and the original non-cancellation by the unit-\(Y\) inequalities is unchanged. If both slots had valuations at most \(-\mu/2\), where \(v_p(u)=\mu>0\) is odd, then the norm in the displayed quotient would dominate \(q^2\). Hence \(q+D_g\) would have valuation at most the larger slot valuation, contradicting (2) and the pole bound. The same passing slot therefore gives \(p^2\) comparison as before.

## 3. The inert guard at both signs

Keep the choice of \(q,b_0,\lambda,B\) and of the fixed exceptional set from the 45-variable proof. In particular \(v_q(M)\le0\), \(U\equiv b_0\bmod q\), all the carrier abscissa squareclasses are squares in \(K_q\), and at an exceptional tuple \(t\) reduces to a finite noncontact residue. Therefore \(P_0(t,U)\) is a unit and \(v_q(u)=1+2v_q(M)\), odd.

For any odd \(v_q(u)\), the two potential same-parity ties among the four nonconstant terms of \(W\) do not cancel. Their leading ratios are nonsquares, as in the 45-variable proof; the extra \(q^2\) in the even pair only changes a square factor. Moreover **\(W\) cannot have positive valuation**: if all terms are integral, the odd-valuation terms cannot have unit depth, and the term \(q^2 c^4\bar I^{\,4}\) has valuation \(2\bmod4\) so cannot have unit depth either. The only possible nonconstant unit term is \(3\omega c^2\overline{K'}\), whose residue is nonsquare and therefore cannot be \(-1\) in \(\mathbb F_{q^2}\). If some term has a pole, a negative minimum cannot cancel by the same ratio test.

If \(M\) has a \(q\)-pole then \(v_q(u)<0\) and \(v_q(c)>0\). Since the two slots have the same valuation \(w\le0\) at this inert prime, \(\operatorname{Nm}W\) dominates \(q^2\), while \(v_q(\operatorname{Tr}W)\ge w\). Thus \(v_q(q+D_g)\le w\le0\), so \(\tau\) is a unit and \(v_q(T_p)=v_q(u)\). It follows that
\[
                 v_q(e)=2v_q(M)-v_q(u)=-1 ,
\]
which the pole equation forbids.

If \(M\) is a \(q\)-unit then \(v_q(u)=1\) on the exceptional tuple. The norm and pole argument again gives a passing slot. The inequality for the second slope error is now \(v_q(\bar I)>7/8-1/2>0\); the inequalities on the first slope error and on both reciprocal products are unchanged. The argument of the preceding proof at \(v_q(Y)\le0\) forces both \(H\) and \(H-R\) formal in the single inert completion, impossible. Thus neither type of exceptional tuple can occur. The contact geometry, coefficients and exceptional set are fixed before the inert guard exactly as in the 45-variable proof.

## 4. Height margin after discarding source poles

Use the identical fixed twisted five-contact surface. In addition to the discards in the 45-variable proof, discard the denominator primes of \(M\), charging at most \(d_M=\log\operatorname{rad}(\operatorname{den}M)\). A numerator prime of \(M\) outside fixed support already gives a pole of \(U=b_0+q/M\), and was discarded there. Thus the retained odd primes have \(M\) a unit, positive odd \(u\) and the old unit-\(Y\) comparison at the ordinary good places. The logarithmic mass is at least
\[
                     (1-2\eta)h(M)-d_M-O(1).                   \tag{4}
\]

Here the same weighted source gives \(d_M\le0.51h(M)+O(1)\). For completeness let \(f_p=v_p(\operatorname{den}t_\lambda)\). Outside the fixed set, a depth-one pole of \(M\) with \(Y\) integral requires \(f_p=1+2v_p(Y)\), an odd trace depth. A depth-one pole with \(Y\) nonintegral requires a tie \(f_p=2v_p(\operatorname{den}Y)\ge4\), since the latter depth is even outside \(q\). The weighted trace bounds charge the total support of these two cases by \(\varepsilon h(t_\lambda)+(3\varepsilon/2)h(t_\lambda)+O(1)\). All other poles have depth at least two. Together with \(h(t_\lambda)\le h(M)+4h(Y)+O(1)\) this gives the stated \(0.51\) estimate for small fixed \(\varepsilon\).

On a false comparison \(Y\ne m\), the retained unit-\(Y\) primes contribute at most \(\tfrac12 h(Y-m)\), and the numerator primes of \(Y\) cost at most \(h(Y)\). Its denominator primes with \(M\) integral require the same ties \(f_p=2v_p(\operatorname{den}Y)\ge4\) and cost at most \((3\varepsilon/2)h(t_\lambda)+O(1)\). Using the inherited quartic-source bound \(h(Y)\le(1+12\varepsilon)h(M)/(4-48\varepsilon)+O(1)\), the total is less than \(0.38h(M)+O(\log(2+h(M)))\) for small fixed \(\varepsilon\). This contradicts (4) for small fixed \(\eta\) and sufficiently large \(B\). Thus \(Y=m\) and \(X\) is integral.

## 5. Completeness and census

For integer \(X\) choose the same canonical \(Y,m,M,U\) as in the 45-variable proof. Use the same five-root prepared packet for \(t\) and set \(A=M^2t\). Selected primes avoid the support of \(M\). At a selected prime the passing slot has \(W\equiv1\), while its opposite has a pole by the same avoidance of the fixed reference and difference points. Hence \((\operatorname{Nm}W+q^2)/\operatorname{Tr}W\) is a unit there. The added coefficients are units, so \(v(T_p)=0\) and the physical \(e\) has depth one.

At the fixed prepared places and over the reals, \(M\) is fixed for the input, \(c\to0\) and \(W\to1\); the quotient in (2) approaches the nonzero constant \((1+q^2)/2\), hence \(\tau\to1\). Include its fixed prime support in the preparation if necessary. Therefore \(e\) has the same required positivity and deep fixed-place behavior. Outside fixed and selected primes its valuation is even, since all scalings by \(M^2\) and \(T_p^2\) are squares. Its squarefree class is \(7\bmod8\) just as before. The same [BB realization](https://arxiv.org/html/2611.16130v2#S2) then supplies the witnesses, using the explicit \(M\)-rescaling for the first two pole variables.

There are 38 core variables, \(Y,M\), and \(A,L,T,Q\): **44 total**. There are 34 quadratic residuals, one fewer than the 45 construction. The only occurrence of the literal input is still \(Y-1-qX^2\); the sum of squares has exact degree four. These replacements are within dimension-two Vojta and the original retained arithmetic, not a new specified numerical choice of the coefficients.

Run [the integer compiler check](check.mjs) with `node papers/conditional_few_variables/inert_normalizer_dimension_two_44_20261211/check.mjs` from the repository. In three illustrative fixtures it independently expands the squared sum twice and obtains 44 variables, 34 quadratic rows, 1,062 monomials and degree four. It also checks the homogeneous contact identities and the inert depth calculation. The samples test the compiler, not the qualitative arithmetic choices.
