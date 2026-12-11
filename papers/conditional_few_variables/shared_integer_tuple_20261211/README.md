# One contact packet for several integer inputs

**Theorem.** Under ordinary rational \(abc\) and the retained elliptic, compatible prime-packet and global pole hypotheses of the [six-by-six construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/six_test_sum_20261125/symmetric_six_degree.md), for each fixed \(n\ge1\) a single integer polynomial in at most \(5n+6\) total rational variables defines the literal subset \(\mathbb Z^n\subset\mathbb Q^n\) by projection to its first \(n\) coordinates. The degree is unrestricted. In particular two inputs use 16 total variables, rather than 22 for two separate copies of the eleven-variable definition. The singleton count is unchanged.

This is a transfer of the pinned arithmetic, not a proof of the prime-packet premise. It assumes its genuine compatible reference preparation on the specified rank-one carrier; a Gaussian ray condition by itself does not establish that preparation. No surface or bounded-degree source Vojta inequality is added.

## A common positive height source

For rational \(u=A/C,\ v=B/C\) with \(C>0\) and \(\gcd(A,B,C)=1\), put \(H_0=\log\max(|A|,|B|,C)\). For even \(d\ge4\), ordinary \(abc\) gives
\[
 h(u^d+v^d)\ge(d-3-\eta)H_0-O_{d,\eta}(1)
 \quad\text{for every }\eta>0.                              \tag{1}
\]
If one input is zero the assertion is immediate. Otherwise write \(A=g a,\ B=g b\) with \(g>0,\ (a,b)=1\), and set \(N=a^d+b^d>0\). Ordinary \(abc\) on the coprime summands gives \(\log N-\log\operatorname{rad}N\le (2+\eta)\log\max(|a|,|b|)+O_{d,\eta}(1)\), since \(\log N\) differs from \(d\log\max(|a|,|b|)\) by at most \(\log2\). The cancelled numerator/denominator gcd of \(g^dN/C^d\) has logarithm at most \(\log\operatorname{rad}C+\log N-\log\operatorname{rad}N\): the first layer of each common prime is paid by \(\operatorname{rad}C\), and subsequent layers by the excess of \(N\), since \((g,C)=1\). Before cancellation the maximum of numerator and denominator is at least \(\exp(dH_0)\), and \(\log\operatorname{rad}C\le H_0\). This proves (1); the binary height mechanism already appears in the [pinned asymmetric source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md).

First take every input \(X_i\ne0\). With the old point \(A_i\) representing index \(m_i\), use \(T_i=20+\operatorname{Tr}(S_{A_i}^2)\), so \(m_i^2\ll 1+h(T_i)\) by the [pinned finite-point trace bound](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md). Evaluate a fixed binary tree on the \(2n\) rational leaves \(X_i,T_i\), with operation \(u^4+v^4\); call the result \(\Psi\). Choose \(\eta>0\) so \((1-\eta)^{-l}\le2\) for the largest depth \(l\) of the tree. Repeated application of (1) gives
\[
 h(X_i),h(T_i)\le2h(\Psi)+O_n(1).
\]
Choose a sufficiently large fixed positive \(B\equiv0\bmod128\), and put \(M=B+256\Psi^{16}\), \(a=M+16\), \(H_0'=h(M)\). Then
\[
 H_0'\ge\log B,\quad h(\Psi)\le H_0'/16+O(1),\quad
 d_M:=\log\operatorname{rad}\operatorname{den}M\le h(\Psi)+O(1).
\]
Here the positive integer shift preserves the reduced denominator and cannot decrease height, and the factor \(256\) costs only a fixed height. Also \(a\) is a dyadic square: if \(\Psi\) is integral at 2 then \(a/16\equiv1\bmod8\); otherwise the square \(256\Psi^{16}\) dominates \(B+16\) by at least 12 valuation steps. These assertions are uniform in \(B\). Thus every input and trace height is at most \(H_0'/8+O_n(1)\).

## One contact and one normalizer

Keep exactly the six-by-six contact, with \(x=a-z,\ y=a+z\), \(G(t)=(t^2-1)(t^2-4)(t^2-9)\), \(L=G(x),\ N=G(y)\), and
\[
 c=3(N/L-1+3/N).
\]
Impose the ordinary nonvanishing guards for this rational expression. By the two inequalities of §2 of the pinned construction, with \(\epsilon=1/1000\) and \(\delta=3\epsilon/(2(1-\epsilon))\), the logarithmic radical \(R_c\) of its negative odd valuations outside the fixed comparison exceptions satisfies
\[
 (1+\delta)R_c\ge (3/2-12\delta)H_0'-(3/2+\delta)d_M-O(1).
\]
Only the contact and the height of \(M\) enter these inequalities; they are independent of the receiver. The bounds above give \(R_c>1.3H_0'-O(1)\).

Use a single reference point \(H_{\rm ref}\) and its companion \(H_{\rm ref}-R\), where \(R\) is the fixed generator in the pinned construction. For each input use its own \(A_i,U_i\). If \(F_Q=1/x(Q)\) and \(S_Q=y(Q)/x(Q)\) are its two rational functions on the carrier over \(\mathbb Q(\sqrt2)\), the six factor arguments for input \(i\) are
\[
 F_{H_{\rm ref}},\quad F_{U_i},\quad
 \overline{F_{H_{\rm ref}-R}},\quad\overline{F_{U_i-A_i}},\quad
 (X_iS_{U_i}-S_{H_{\rm ref}})^2,\quad
 (X_i\overline{S_{U_i-A_i}}-\overline{S_{H_{\rm ref}-R}})^2.
\]
Let \(W\) be the product of \(1+c A\) over all these arguments \(A\), \(\tau=1+c\operatorname{Tr}(W)/(1+\operatorname{Nm}(W))\), and \(e=7c/\tau^2\). Guard the divisions and use just **one** [BB square-denominator equation](https://arxiv.org/html/2611.16130v2#S2) at \(e\).

At a consumed prime write \(v_p(c)=-\mu\) with \(\mu>0\) odd. In both unramified geometric slots (with equal valuations for conjugates at an inert prime) each nonzero \(A\) has even valuation. Each factor has nonpositive valuation and is residue one if it is a unit. Thus \(1+\operatorname{Nm}(W)\) is nonzero and of valuation \(v(W_1)+v(W_2)\) if either slot has a pole, and a unit otherwise. If both slots had valuation \(\le-\mu/2\), the trace estimate would give \(v_p(\tau)\ge-\mu/2\), hence \(e\) would have negative odd valuation, contrary to BB. In fact, \(\tau\) is nonzero by the guard and integer valuations make the inequality strict when needed. In a passing slot \(v(W)>-\mu/2\), each factor individually has valuation \(>-\mu/2\), so every \(A\) has \(v(A)>\mu/2\). The four reciprocal tests give formal depths in the appropriate slots. As in §1 of the pinned construction, the squared cleared errors, after division by the corresponding formal slopes, give two slope ratios congruent to \(X_i\bmod p^2\). For the formal parameter \(z_E=-x/y\), \(S=-1/z_E\); at depth \(d\) at a good prime \(p\ge7\), the formal logarithm divided by \(z_E\) is \(1\bmod p^{4d}\) by the invariant differential \(1+O(z_E^4)\) and the coefficient denominator bound \(v_p(j)\) at degree \(j\). On the formal kernel \(h\log_E(U_i)=j_i\log_E(H_{\rm ref})\), after removing the two-torsion by doubling; the opposite pair has the corresponding identity with labels \(h-1,j_i-m_i\). These identities, without dividing by the integer indices, give
\[
 hX_i\equiv j_i,\qquad (h-1)X_i\equiv j_i-m_i\pmod{p^2},
\]
where \(h,j_i\) are the indices of \(H_{\rm ref},U_i\). In particular \(X_i\equiv m_i\bmod p^2\) at every consumed prime; the integrality of \(X_i\) there follows from the same argument. The local curve and ramification exclusions are exactly those of the pinned six-factor predicate. If any \(X_i\ne m_i\), the nonzero reduced numerator of \(X_i-m_i\) gives
\[
 2R_c\le h(X_i)+\log(1+|m_i|)+O(1).
\]
This contradicts the preceding lower bound for sufficiently large fixed \(B\), since \(m_i^2\ll1+H_0'\). The threshold can be chosen independently of all inputs.

## Simultaneous ordered lifts

For fixed nonzero integer inputs take \(A_i=[X_i]R\). This fixes the anchor and contact positions before the prime selection. Apply the pinned compatible twelve-position supplier, retaining its original Gaussian orientations and reference congruences, and avoiding the finitely many primes dividing the nonzero multipliers \(X_i\) in addition to the old finite exclusions. Use \(H_{\rm ref}=[h]R\), \(U_i=[X_i h]R\). The passing formal pairs are the same for every \(i\) because \(U_i=[X_i]H_{\rm ref}\) and \(U_i-A_i=[X_i](H_{\rm ref}-R)\). No extra selected-prime order constraints on \(h\) are imposed. In the passing slot all factors are residue one at each selected prime. The other slot is either of residue one or has a pole; in either case \(\operatorname{Tr}(W)/(1+\operatorname{Nm}(W))\equiv1\pmod p\) there. Hence the selected primes yield the same positive depths of \(e\) as in the pinned singleton proof.

Here is the simultaneous fixed-place preparation. Choose one integer \(h_*\) in the old compatible bounded two-primary class, avoiding all fixed exact poles at the finitely many prepared places for all of the point functions. For fixed nonzero \(X_i\), the numerator and difference points are nonconstant elliptic maps of the reference; the forbidden values on each factor are finite. Shrink the fixed-place disks around this same orbit value and impose one congruence \(h\equiv h_*\) modulo the least common multiple of their local subgroup periods. This automatically gives mutually compatible conditions. Its odd prime factors go into the old supplier's avoidance modulus, with 7 handled by the existing ray avoidance rather than by adding it to that modulus. The refinement preserves the old bounded two-primary class. For archimedean bounds, the closure of the real reference orbit in the product of its two real elliptic groups has finitely many connected components, each a translate of a connected torus; both coordinate projections of that torus are full circles since the corresponding points have infinite order. On each component choose a bounded open piece away from the finite coordinate poles of all tests. Every final finite-index progression of \(h\) is dense in at least one such component. This gives bounds independent of the later selected-prime congruences. The reference can therefore be refined with all tests bounded at the prepared places, while the supplier makes \(z\) sufficiently large there and on the positive real side.

The pinned contact proof uses the square-denominator parameter \(z\), dyadic square of arbitrarily negative even depth, and \(c\sim36a/z\) at the prepared places. The new \(a\) is a dyadic square, so the real and dyadic preparation of \(e\) is unchanged. At all nonselected unprepared places, the unit/contact and common-pole valuations are exactly those of the pinned contact. A positive odd \(v_p(c)\) makes the trace quotient integral (use the same norm valuation and residue-one argument), hence \(\tau\) is a unit. Even \(v_p(c)\) causes no negative odd depth away from 7, already prepared. The enlarged product introduces no negative odd valuation of \(e\), so the original square-denominator completeness hypotheses hold, and BB supplies both ordinary pole witnesses and its terminal square root. This argument uses the pinned supplier and recurrence, not a stronger statement that arbitrary new two-primary or 7-adic order constraints can be added.

## Arbitrarily high precision without more variables

The pinned [singleton precision construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md) already achieves arbitrary fixed precision without adding a coordinate. For the shared product, the following direct logarithm-truncation version makes the dependence on all inputs explicit. For each fixed positive integer \(P\), the same point roles and ordinary variables can enforce \(X_i\equiv m_i\bmod p^P\) at every consumed prime. Keep the four reciprocal factors per input and the same contact. Write \(z_E=-x/y\) on the elliptic curve and \(\Lambda_J\) for the degree-\(J\) truncation of its formal logarithm, with \(J\ge P\). Use errors
\[
 E_{i,1}=X_i-\frac{\Lambda_J(z_E(U_i))}{\Lambda_J(z_E(H_{\rm ref}))},
 \qquad
 E_{i,2}=X_i-\overline{\frac{\Lambda_J(z_E(U_i-A_i))}{\Lambda_J(z_E(H_{\rm ref}-R))}},
\]
and replace the two squared-error factors by \(1+c^{2P-1}E_{i,j}^2\). Guard the new denominators and exclude the finitely many primes \(\le J+1\), in addition to the old fixed exceptions.

When \(v(c)=-\mu\) is odd, the exponent \(2P-1\) preserves the nonpositive-valuation and residue-one properties, so the very same slot inequality holds. In the passing slot the reciprocal tests still give formality; each new error has valuation \(>(P-3/4)\mu\), hence at least \(P\). The truncated logarithm at any such formal point agrees with the true logarithm relatively to precision \(p^J\): the coefficient of degree \(l\) has valuation at least \(-v_p(l)\) by integration of the invariant differential, and \(l-(J+1)\ge v_p(l)\) for \(l\ge J+1,\ p>J+1\). Thus the first ratio equals \(j_i/h\) times a unit \(1\bmod p^J\) (the second analogously). Multiplying by the integral label \(h\) gives an absolute error of depth at least \(J\) from \(j_i\), even if \(j_i/h\) is nonintegral. The opposite slot works with \(h-1\) and \(j_i-m_i\). Nonidentity formal points have nonzero logarithms in this range; torsion is removed by doubling. Consequently \(hX_i\equiv j_i\) and \((h-1)X_i\equiv j_i-m_i\bmod p^P\), and subtraction proves the claim without discarding denominator primes of \(X_i\).

On canonical lifts the two true ratios equal \(X_i\), so the truncation gives error depth at least \(J\) at the selected primes. The passing factors are again residue one because selected \(c\) has depth \(-1\). The other fixed-place and real preparation is unchanged: include the finitely many poles from the logarithm rational functions in the one \(h_*\) choice and in the bounded open real disks, and choose \(c\) small there. At foreign positive odd \(c\) the odd term and norm argument is unaffected. Both the single BB equation and the finite-algebra compiler therefore survive the replacement. Only degrees and the fixed prime exclusions increase; no quartic encoding of these higher powers is claimed.

## Count and polynomial

There are \(n\) inputs and \(2(1+2n)\) rational components of the field slopes, one common contact parameter \(z\), and two ordinary BB parameters. Each point slope has the finite chart \(Df^2+S_Q^2 f=1,\ (x,y)=(1/f,S_Q/f)\) on the pinned curve; over the two embeddings the corresponding root algebra has four geometric points. The resulting finite algebra of all point choices and the terminal square root is encoded in one more rational variable, as in [Sun, §10](https://arxiv.org/html/2610.20691v2#S10) or the [finite-algebra recipe](../../elliptic_divisibility/literal_comparison_20261211/README.md#six-variables-for-the-certificate). In detail, finite pivot branches restrict to chart equations and discard zero-denominator factors; separate radicand zero as a singleton and otherwise adjoin the separable square root. A finite list of linear forms separates the geometric tuples (use powers of one integer as coefficients and bound the number of pairwise collision roots); the characteristic polynomial with nonzero discriminant then has a rational root exactly for a rational tuple. The reciprocal polynomial and a constant shift absorb inequations, and sums of squares and products combine finite branches. This uses no additional inverse or selector variables. The total is
\[
 n+2(1+2n)+1+2+1=5n+6.
\]
For inputs that may vanish, take the finite disjunction over subsets of nonzero entries. Within each branch impose zero on its complement, guard the other entries, and use the same construction at that arity. The empty branch is the conjunction that all inputs are zero. Choose \(B\) beyond the maximum of the finitely many sufficient thresholds and pad each branch with the same shared coordinate allocation. Sums of squares for conjunctions and products for disjunctions give a single polynomial; clear numerical denominators. In particular, do not multiply by \(\prod X_i\), which would wrongly accept every tuple with one zero. No numerical degree or effective \(B\) is asserted.
