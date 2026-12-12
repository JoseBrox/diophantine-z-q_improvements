# A unit comparison and degree at most 15,361

**Conditional on Alpöge's.** In the [eight-line construction](README.md), dispense with division by \(X^2\) in both reciprocal tests and modify the trace quotient at the inert prime. The result is a terminating prescription of degree at most **15,361** in eleven variables, under the same dimension-two rational-point Vojta and arithmetic hypotheses. This improves the degree bound at fixed width. The coefficients have not been expanded.

The references to numbered displays and sections below are to the eight-line construction. Keep its §§1–2 and all point and difference guards. The height constants, chosen after the inert prime and before raising \(B\), may be enlarged as indicated below. Use
\[
 J_i=f_{H_i}f_{U_i},\qquad E_i=Xs_{U_i}-s_{H_i},\qquad
 W_i=1+c^2J_i+cE_i^2,\qquad W=W_1\overline{W_2},
\]
\[
 t=1+q c\frac{\operatorname{Tr}W}{q+\operatorname{Nm}W},\qquad
 e=7cF^8/t^2 .
\]
Keep equation (6).

## The exceptional fibre

The fraction in the new expression for \(t\) is always integral at the inert prime \(q\). In fact if \(w=v_q(W)\) is finite then \(w\in\mathbf Z\), \(v_q(\operatorname{Tr}W)\ge w\) and
\[
 v_q(q+\operatorname{Nm}W)=\min(1,2w)\le w.
\]
The two denominator terms have distinct valuations. For \(W=0\) the fraction is zero with denominator \(q\). Thus the norm denominator never vanishes at a rational character on the point and contact guards.

As in §4, on an exceptional tuple \(v_q(Q)=8v_q(F)\) and \(v_q(F)\le0\). This gives \(v_q(qc)=-8v_q(F)\ge0\), so \(t\) is integral regardless of the input valuation. But \(v_q(7cF^8)=-1\), contradicting the parity implication of (6). In particular no point-depth argument at \(q\) is needed.

## Comparison only at units

In (4), continue to discard all primes dividing the denominator of \([1:F:z]\), meaning all poles of \(F\) or \(z\). Primes in the denominator of \(X\) other than \(q\) have already been discarded unless
\[
 v_p(T)=2v_p(X)<0 .
\]
Those equal-depth primes have total mass at most \(L\), since the excess of \(\log D_T\) over \(\log\operatorname{rad} D_T\) pays at least \(\log p\) at each. Discard these and the numerator primes of \(X\), together with all primes dividing \(q(q+1)\) among the fixed exceptions. Retain the same exclusion of the numerator primes of \(F\). The usable mass of simple contacts with both \(X,F\) units is therefore
\[
 \mathcal R_{\rm u}\ge .98 H_*-h(X)-L-O(1) .
\]
By (3), \(L\le H_*/97+O(1)\), \(h(X)\le .52H_*+O(1)\). In particular these contacts exist for every guarded nonexceptional base tuple if \(B\) is sufficiently large, independently of equation (6).

At a retained place \(v(c)=-1\) and \(v(X)=0\), removing the factor \(X^{-2}\) preserves all valuations in (7)–(9). For clarity the only tie with the constant has \(d+d'=1\), hence the absolute depths have opposite parity. The larger one is positive, so \(v(cE_i^2)<0\) and the tie cannot cancel a minimum. The two slots have nonpositive valuations, and each integral slot reduces to one. If both slots are units the new norm denominator reduces to \(q+1\), a unit. Otherwise the norm dominates as before. Since \(q\) is also a unit, (6) again forces a passing slot with both tests units. The formal comparisons give \(X-m\in p^2\mathbf Z_p\) as in §4. A false input would force
\[
 1.96 H_*\le 3h(X)+2L+\log(1+|m|)+O(1)
 \le (1.56+2/97)H_*+O(\log(2+H_*)),
\]
which still gives a strict contradiction for sufficiently large \(B\) with the same effective choice procedure.

For completeness enlarge the prepared set in §5 by the prime divisors of \(q+1\). At the selected primes \(X\) is a unit. The passing slot reduces to one. If the opposite slot is a unit, the new fraction reduces to \(2/(q+1)\), and if it is polar the fraction reduces to one. Either way \(v(t)=-1\). At every prepared place and at infinity the denominator tends to the nonzero constant \(q+1\) as \(c\to0\). Thus \(t\to1\), and every other verification in §5 is unchanged.

## Polynomial clearing

With the notation of §6 replace the four polynomials by
\[
\begin{aligned}
 L_1&=Q^2,& N_1&=L_1+P_0^2 f_H f_U+P_0Q E_1^2,\\
 L_2&=Q^2 B_2^2,& N_2&=L_2+P_0^2 C_H C_U B_-^2+P_0 Q A_2^2 .
\end{aligned}
\]
Keep \(N=N_1\overline{N_2}\), \(L_*=L_1\overline{L_2}\), and take
\[
 J=\operatorname{Nm}N+q\operatorname{Nm}L_*,\qquad
 K_*=QJ+qP_0\operatorname{Tr}(N\overline{L_*}).
\]
Then \(t=K_*/(QJ)\), with \(J\ne0\) on all rational point characters satisfying the guard by the inert argument. Use (10) with this \(J,K_*\). The weights for \(L_1,N_1,L_2,N_2\) are at most \(16,16,32,32\), those for \(N,L_*,J,K_*\) are at most \(48,48,96,104\), and the terminal root has weight at most \(120\).

At 23 in either slot the depth bounds are now \(16V+O(1)\) for \(L_1,N_1\) and \(16V+4(a+h+u)+O(1)\) for \(L_2,N_2\). Therefore
\[
 -v_{23}(Z)\le88V+4\sum_i d_i+C\le104V+2\sum_i d_i+C .
\]
Use exponent 104 in \(E_*\), choose \(k>C+15\) for the corresponding fixed constant, and replace the envelope exponent 64 by 60. The proof of separation and the translated determinant applies with weight 120. The guard still has degree at most 29. This gives
\[
 1+128\cdot120=15{,}361 .
\]
The companion `check_unit.py` checks the reduced weight bounds and terminal clearing, the inert valuation argument and the height margin, supplementing the original `check.py`.

## Reproduction and limits

Run these commands from the repository root with Python 3.12.14. Both checkers use the standard library.

```sh
python -B papers/conditional_few_variables/eight_lines_20261212/check.py
python -B papers/conditional_few_variables/eight_lines_20261212/check_unit.py
```

The first proof supplies the coordinate order, rank-four point algebras and signed chord formulas. The second changes the inert denominator and the ordinary-prime budget. The lead review checked the two denominator losses separately. The common projective denominator has already removed every input pole except for ties, so a charge of the full denominator height a second time would be unnecessary. At a retained simple prime the reciprocal and error tests force both depths positive. To check the last inference, the doubling identity kills the two-torsion terms before applying the formal logarithm. It never requires dividing a modular congruence by the reference index.

The tests cover 64 weight corners in each formulation, 216 scaled chord evaluations, 162 terminal identities per formulation and the stated bounded valuation ranges. They do not prove Vojta, the prime-pattern estimates or the BB theorem. The rank-128 determinant is a coefficient prescription, with no numerical anchor or determinant expansion claimed. The chart and separator derive from the earlier project work linked in the parent, including the point methods of Gabe Conant with Astra 6.2.
