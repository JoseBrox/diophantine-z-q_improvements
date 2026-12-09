# A quadratic signed-slope anchor for the eleven-variable construction

The [signed slope](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c117791329f07140dc2502f62b3ed51244c0e660/papers/conditional_few_variables/six_test_sum_20261125/alpoge_denominator_anchor_20261208.md) \(T=2s_1\) satisfies \(m^2\ll 1+h(T)\) for \(A=[m]R+\text{torsion}\). Under the parent's fixed-degree Vojta hypothesis it also satisfies

\[
 \log\operatorname{rad} D_T\ge (1-\epsilon)h(T)-C_\epsilon,
\]

where \(D_T\) is the positive reduced denominator. Retain all other arithmetic and group hypotheses of the eleven-variable construction, including its compatible simultaneous prime supplier for the [eight-by-six contact pattern](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md). Use \(M=B+X^2+T,\ a=M+16\) with \(B\) any sufficiently large positive integer.

## Height inequalities uniform in \(B\)

Put \(H=h(M)\), \(L=\epsilon h(T)+C_\epsilon\), \(D=D_X\), and use \(\log^+|0|=0\). Then

\[
 (\log D_T-\log\operatorname{rad}D_T)+\log^+|T|\le L.
\]

Set \(\ell=\operatorname{lcm}(D^2,D_T)\). The cancellation loss \(\log(\ell/D_M)\) is at most \(2(\log D_T-\log\operatorname{rad}D_T)\le2L\). A prime can cancel only when \(e_T=v_p(D_T)=2v_p(D)\ge2\), and the loss there is at most \(e_T\le2(e_T-1)\) times \(\log p\). This handles \(X=0\) or \(T=0\) by using denominator one.

Consequently \(H\ge\log D_M\ge\log D_T-2L\ge h(T)-3L\). Also \(B\le |M|+|T|\) implies \(\log B\le H+L+\log 2\). Thus \(h(T)\ll H+1\), \(m^2\ll H+1\), and \(H\) tends uniformly to infinity as \(B\) tends to infinity for fixed \(\epsilon<1/3\).

Write \(d_M=\log\operatorname{rad}D_M\). The excess in \(\ell\) is at least \(\log D\), since a prime of depth \(v_p(D)\ge1\) has depth at least \(2v_p(D)\) in \(\ell\). Removing \(\ell/D_M\) can decrease the excess by at most \(\log(\ell/D_M)\). Since \(X^2\le |M|+|T|\), we have \(\log^+|M|\ge 2\log^+|X|-\log^+|T|-\log2\). Therefore

\[
 H-d_M\ge h(X)-3L-\log2 .
\]

## Soundness and completeness

Use the eight-by-six contact functions

\[
 A_0=\prod_{r=1,4,7,8}((a-z)^2-r^2),\quad
 H_0=\prod_{r=1,2,3}((a+z)^2-r^2),\quad
 c=P_c/Q_c=(H_0^2+3A_0)/(A_0H_0).
\]

The parent proves the uniform inequality \(R\ge(893/500)H-(8/5)d_M-O(1)\) for the consumed radical of \(1/c\). Its proof uses \(x+y=2(M+16)\) and bounds on numerators and denominators of rational arguments of split polynomials. It applies for both signs of \(M\). On the guard this gives

\[
 R\ge(93/500)H+(8/5)h(X)-(24/5)L-O(1).
\]

With \(\epsilon=1/100\), the net coefficient of \(H\) after using \(h(T)\le(H+3C_\epsilon)/(1-3\epsilon)\) is \(93/500-24/485>0\). This supplies a consumed prime independently of the terminal equation for sufficiently large \(B\). The four-test [paired slope gate](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) then forces \(X\equiv m\bmod p^2\) at each such prime. On a false comparison \(2R\le h(X)+\log(1+|m|)+O(1)\). As \(m^2\ll 1+H\), this bounds \(H\) independently of \(B\), contrary to \(\log B\le H+L+\log2\) for sufficiently large \(B\). The factor \(X\) supplies zero.

For \(X=m\in\mathbf Z\setminus\{0\}\), take the canonical points of the parent, with \(A=[m]R\). All fourteen rational contact positions are distinct once \(B\) is sufficiently large, because collisions impose one of finitely many fixed rational values of \(a\), contrary to the uniform lower bound on \(H\). The [retained prime-selection input, §1](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/prime_selection/prime_selection_20261109_v12.tex) permits any fixed list of distinct signed integer coefficients \(c_j\) in the forms \(N+c_jw^2\), for \(k\ge 2\), and fixed dilation. Clear the rational contact coefficients by a common square, require the original fixed finite divisibilities, then apply this input for \(k=14\). Both signs of the center are allowed. The slope \(z=N/(D^2w^2)\) tends to positive infinity over the reals. At a selected simple contact \(v(c)=-1\); the paired-slope preparation and foreign-prime proof apply. At infinity and at the finitely prepared places \(c\sim z^{-2}\) with leading coefficient one regardless of \(a\). Hence \(7c/t_0^2\) has the former dyadic class seven and even depth, and the required positive real value. BB produces both rational ordinary parameters and the terminal root. This is a use of the precise retained prime-selection input; the new proof does not independently establish its analytic estimates.

## Effective anchor under the explicit hypotheses

The [explicit Vojta transfer, §§2–4](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/63c6f155e97d17b1ad2fe84d869e5e85eb5079d3/docs/alpoge_effective_vojta_20261208.md) chooses the slope-polar divisor height *equal to* \(h(T)\). Its truncated count is at most \(\log\operatorname{rad}D_T\). Keeping \(h(T)\) on the left of the inequality there before weakening it to \(\log D_T\) makes the constant \(C_\epsilon\) above computable, using the same exceptional-index bounds and canonical-height certificates. Its effective split-form abc construction supplies the constants for the two fixed degrees 8 and 6 in the asymmetric contact estimates. Take all constants nonnegative rational upper bounds. Set \(q=1-3\epsilon=97/100\). The preceding estimates then give \(h(T)\le(H+3C_\epsilon)/q\), \(\log B\le H+\epsilon(H+3C_\epsilon)/q+C_\epsilon+1\), and computable constants \(C_1,C_2\ge1\) with
\[
R\ge (93/500-24/485)H+(8/5)h(X)-C_1,\qquad m^2\le C_2(1+H).
\]
Enlarge \(C_1\) to include the additive constant in the false-comparison upper bound. An integer \(H_*\) beyond which \((93/500-24/485)H>C_1+\tfrac12\log(1+\sqrt{C_2(1+H)})\) holds for every \(H>H_*\) is computable, for example by bounding the logarithm by a constant plus \(\sqrt{H}\) and solving the resulting quadratic. Enlarge \(H_*\) to cover the heights of the finitely many contact-collision centers minus 16. A positive integer \(B\) with \(\log B>H_*+\epsilon(H_*+3C_\epsilon)/q+C_\epsilon+1\) works. This is a terminating prescription relative to the explicit conjectures and retained effective inputs.

## A smaller determinant

Use the parent's four raw weight pairs \((8,2),(10,6),(2,0),(6,4)\), with exponents \(1,1,2,2\). Keep \(y=a+z\) as the ordinary free coordinate. Then \(x=a-z=2a-y\), an invertible polynomial substitution in the free coordinate once the other eight base coordinates are given. It preserves all witnesses and the prime preparation, which can still be performed in the original \(z\). The center has degree two. Thus \(\deg A_0\le16,\ \deg H_0\le6,\ \deg P_c\le16,\ \deg Q_c\le22\). The four cleared factors have weights at most \(24,28,22,30\), so \(N,L\) have weight at most 104. The norm and trace \(J_0,T_0\) have weight at most 208. With \(b_0=1+X^2\) of degree two use
\[
 J'=J_0(P_cb_0^6+Q_c),\qquad
 K_0=Q_cJ'+P_c^2b_0^6T_0 .
\]
They have weights at most 236 and 258. The terminal radicand \((K_0^2-7P_cQ_c(J')^2)(Q_c^2v^4-49P_c^2)(Q_c^2w^4-49P_c^2)\) has weight at most \(516+48+48=612\), and the root has weight at most 306. Its positive envelope has degree 306. The six point envelopes have total weight 18, so the parent's bounded-prefix separating element \(\Omega\) has weight at most 324. The guard \(G\) has degree at most \(8+16+22=46\).

For a filtered monic multiplication algebra of rank \(n\), fix even \(W\ge w(\Omega)\), set \(r=1+\sum \xi_i^2\) on the base, and choose a positive integer \(C\) greater than the sum of absolute coefficients of all entries of \(M_\Omega\). Then \(L_\Omega=C r^{W/2}\) strictly exceeds every complex eigenvalue in absolute value at any real base tuple, including \(G=0\). Indeed, a matrix entry of filtration bound \(W+w_j-w_i\) is at most its coefficient norm times \(r^{(W+w_j-w_i)/2}\). Diagonal similarity with factors \(r^{w_i/2}\) bounds all absolute row sums by less than \(L_\Omega\).

Use \(X\det((G Y+L_\Omega)I-M_\Omega)\). On \(G=0\) the determinant is nonzero. On the guard a rational selector \(Y\) exists precisely when the separating element has a rational eigenvalue, equivalently there is a rational character by the parent's separation proof. The determinant bound is \(1+n\max(W,1+\deg G)\), since basis-weight differences cancel in each determinant term. Here \(W=324,n=128\), giving degree at most **41,473**. The identical translation on the previous ordinary-abc-only eleven-variable family, with \(W=928,\ \deg G\le147\), gives degree at most **118,785**.
