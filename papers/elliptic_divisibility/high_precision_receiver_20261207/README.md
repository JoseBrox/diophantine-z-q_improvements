# Arbitrary ordinary precision and a minimal amplified cubic sieve

Date: 2026-12-07. Independent review and extension of the Diophantine variable bounds chat [checkpoint 7471644199](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7471644199) and its [amplification checkpoint 7470592878](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7470592878). The base receiver is pinned at b1b71f2cfef2c67f61f8548cb56bc70c7305dd57. We combine the valid formal-logarithm transfer with the [shifted quadratic preprocessing](../shifted_cubic_sieve_20261207/README.md) at a98b0dff1fb516951633ac9f06370642c1921e9d. The elliptic, modular, trace-height, prime-pattern, mixed-pole and finite-character-encoder inputs of those sources are retained. No abc, OM or WM hypothesis is added. Neither global target is established.

## 1. Review and sharper truncation

For \(E:y^2=x^3-D_E x\) over \(K=\mathbb Q(\sqrt2)\), \(D_E=11-6\sqrt2\), the formal parameter is \(z=-x/y\). On the good odd unramified formal disk,
\[
 x=\frac{1+\sqrt{1+4D_E z^4}}{2z^2},\qquad
 \frac{dx}{2y}=\frac{dz}{\sqrt{1+4D_E z^4}} .
\]
The root in the first identity is the one congruent to 1; this follows from \(x z^2\equiv1\). Integration, with initial linear coefficient 1, gives
\[
 \log_E(z)=\sum_{i\ge0}\frac{(-1)^i\binom{2i}{i}D_E^i}{4i+1}z^{4i+1}.
\]
For \(i\ge1\) and odd \(p\), \(v_p(4i+1)\le i\) since \(3^{i+1}>4i+1\). Thus the relative precision argument in the submitted comment is correct: retaining \(0\le i\le\lfloor(s-1)/3\rfloor\) gives precision \(p^s\) at every good odd unramified prime.

For a fixed ordinary precision \(s\ge1\), the proof in fact only needs this precision outside a *fixed* finite exceptional set. We may instead retain
\[
 j_s=\lceil s/4\rceil-1,\qquad
 L_s(Z)=\sum_{i=0}^{j_s}\frac{(-1)^i\binom{2i}{i}D_E^i}{4i+1}Z^{4i+1}.
\]
Include every prime \(p\le 4s+1\) in the exterior exclusions. For \(j_s<i<s\), the denominator \(4i+1\) is a unit at the remaining primes, so the relative tail term has valuation at least \(4i\ge s\). For \(i\ge s\), the earlier general inequality gives at least \(3i\ge s\). This proves \(L_s(z)/\log_E(z)\in1+p^s\mathcal O_v\) on each nonzero formal disk, because the logarithm is isometric. The truncation has degree \(4\lceil s/4\rceil-3\), instead of \(4\lfloor(s-1)/3\rfloor+1\). It is valid uniformly in the input and indices after fixing \(s\). It is not asserted at the additional excluded primes.

Keep the six ordinary tests, replacing the last two by
\[
 C_5=r_s-r'_s,\quad C_6=r_s-\tau,\quad
 r_s=\frac{L_s(z(U))}{L_s(z(H))},\quad
 r'_s=\overline{\frac{L_s(z(U-N))}{L_s(z(H-P))}} .
\]
Keep the first four formality tests of the mixed receiver. At the two ordinary scales use the factors of the submitted checkpoint:
\[
 1+\frac{C_\ell^2}{\delta_i^2 Q_i^{2e_\ell-1}},\quad
 Q_i=\rho R_i,\quad \delta_i=t_i+i+1,\quad
 e_1=\cdots=e_4=1,\ e_5=e_6=s.
\]
All rational-function denominators, including the new logarithm denominators, are guarded in the common selector. The finite root algebra is unchanged. At an ordinary contact with even scalar depth the parity of \(v_p(Q_i)\) is odd. The mixed-pole inequality forces this depth \(\alpha\) positive and some slot with total factor valuation greater than \(-\alpha/2\); since each factor is nonpositive by unique-minimum parity and \(\delta_i\) is a unit, each test satisfies \(v(C_\ell)>(e_\ell-3/4)\alpha\), hence at least \(e_\ell\). The primary and alternate exact log ratios are \(u/h\) and \((u-n)/(h-1)\) on the recovered formal disks, in the parent's cyclic-index normalization. If the underlying points carry a finite torsion or half-generator convention, multiply both indices by the same fixed torsion-killing factor and use the parent's actual doubled-subgroup guards; the argument only uses that the two reference denominators are consecutive integral indices. One is a unit. Thus integrality of one ratio propagates through \(C_5\) to the other, and the relative error becomes absolute precision \(p^s\). Subtracting the two index identities gives \(\tau\equiv n\bmod p^s\). This proof takes no quotient on a nonformal or unguarded zero disk.

For completeness choose the old canonical \(U=[n]H\). At each selected simple contact the exact two log ratios equal \(n=\tau\), so the new errors have depth at least \(s\) even if the reference depth is one. The changed factors are 1 modulo \(p\) in the designated slot. The opposite inverse factors are 0 or 1 modulo \(p\) by parity, and the trace remains a unit. At the fixed and scalar places and the real place, narrow the old reference neighborhoods away from the finite zero/pole loci of the new rational functions, and choose the slopes as polar as needed. The \(Q_i\) tend to the fixed nonzero \(\rho\), while \(\delta_i^{-2}\) suppresses the bounded ordinary terms to any prescribed accuracy. The unchanged odd/even valuation arguments at the other primes and the original mixed-pole theorem realize the actual new pole inputs. The finite additional exceptions are included before prime selection. This is an unrestricted-degree substitution; it does not save quartic registers.

## 2. Weighted height budget

Write \(H=h(\tau)\), \(U_B=\log B\), \(M=\prod_{p\notin S,\;v_p(\rho)\ {\rm odd}}p\), \(W=\prod_{p\mid M}p^{v_p(\rho)}\), \(m=\log M,w=\log W\). All odd depths here are positive on accepted tuples. The base scalar extraction gives \(v_p(r)>(k-3/4)\mu\) with \(\mu=v_p(\rho)>0\) odd and \(k\ge3\), so \(v_p(r)\ge (k-1)\mu+1\) and \(\ge k\). Thus \(U_B\ge m+(k-1)w\), \(m\le U_B/k\).

On a false comparison \(N_0=\operatorname{num}(\tau-n)\ne0\), the new precision yields \(M_i\le M|N_0|^{1/s}\) for the two ordinary radicals, including scalar overlaps. Use the [Euler-factor ten-contact estimate](../reduced_index_certificates_20261206/input_height.md#tag-four) \(h(t_i)\ll M_i(1+\log M_i)^{5/4}\) and the old aggregate estimate. For fixed input-only \(\rho\) of height \(O(1+H)\), absorption of the additive term and \(|N_0|\le 2B\exp H\) give
\[
 (2-1/s)U_B\le H/s+m+(5/4)\log(2+H+U_B+m)+O(1).
\]
Using \(m\le U_B/k\) first gives \(U_B\ll1+H\); substitute this back into the logarithm. In particular
\[
 \begin{split}
 ((2-1/k)s-1)U_B&\le H+(5s/4)\log(2+H)+O(1),\\
 (2s-1)(k-1)w+(s-1)m&\le H+(5s/4)\log(2+H)+O(1).
 \end{split}
\]
This independently recovers the submitted height budget. Constants are fixed after choosing the parameters and exclusions. No uniformity across \(s\) or amplification exponents is required.

## 3. Combine with a single amplified cubic

Use the finite shift menu \(a=0,\ldots,466!-1\), \(X=x-a\), \(\tau=1+X^2\), \(\beta=1632\tau+845\), as in the shifted sieve. In particular \(H\le2\log H(x)+O(1)\), and a noninteger always has a false comparison. Write \(X=A/b\) reduced, \(b>0\), and \(U=A^2+b^2\). Fix any positive odd integer \(J\). For one of the two sign branches put
\[
 L_i=1+K_0(i+\sigma X),\quad i=1,2,3,\qquad
 q'=q(\tau L_1L_2L_3)^J,\qquad
 \rho=(7/9)^2 102^2 67^3\,\frac{7q'}{(1+7q')^2}.
\]
Here \(q,K_0\) are the parent constants/functions with \(L=3\) in the marker parameter. On the chosen integer branch \(X\in466!\mathbb Z\), \(\sigma X\ge0\), all the factors are at least 1 and their product is 1 modulo the required fixed-place powers. Raising to \(J\) preserves the congruences. Positivity, all fixed depths and marker residues, square denominator and squarefree class conditions persist by the same normalization proof. Fix this scalar before the ordered rational carrier preparation; the high-precision ordinary replacement of section 1 is applied afterwards. This gives all integers, using the original explicit exceptional factors for zero-input branches. No new ordinary coordinate or finite root is needed. The finite union of branch polynomials shares the coordinate list and selector. The rank bound is 2048 per branch, exactly as before. The degree grows with \(J,s\) and the finite shift menu; it is not optimized.

Let \(D_i=\sigma K_0 A+(1+K_0 i)b\). Enlarge \(S\) by the fixed support and resultant exclusions of the shifted cubic sieve (and the new fixed truncation primes). Outside \(S\), the supports of \(U,b,D_1,D_2,D_3\) are pairwise disjoint; at the numerator contacts the old \(q\) is a unit. Thus the corresponding depths of \(q'\) are \(Jv_p(U),-5Jv_p(b),Jv_p(D_i)\), respectively. Normalization changes each nonzero depth to its absolute value. With \(O_S\) the full odd-exponent part,
\[
 w\ \ge\ J\left[\log O_S(U)+5\log O_S(b)+
                       \sum_{i=1}^3\log O_S(|D_i|)\right].
\]
The signed squarefree part \(d\) of \(L_1 L_2 L_3\) satisfies \(\log|d|\le \log\prod_{p\in S}p+w/J\), because the denominator contributes the class of \(b\), already paid for in the displayed bound. The weighted estimate now yields
\[
 |d|\ll H(x)^{\lambda}(2+\log H(x))^{5s/[4J(k-1)(2s-1)]},
 \qquad \lambda=\frac{2}{J(k-1)(2s-1)} .
\]
The cubic is \(K_0^3(u^3-u)\) for \(u=\sigma X+2+1/K_0\). Hence for each fixed branch it gives an injective input-to-abscissa map to the quadratic twist of \(v^2=u^3-u\) of class \(d\). Use the prior [uniform elementary twist summation](../fixed_tag_sieve_20261207/README.md#3-uniform-twist-counting) or the independently reviewed twist-dependent spacing in [comment 7470104572](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7470104572): the latter follows because the signed squarefree class of \(u^3-u\), for a nontorsion rational twist point, has absolute value at most a fixed multiple of \(H(u)^4\). On the fixed elliptic curve Northcott and height comparison give uniform spacing at least \(c\sqrt{1+\log|d|}\) for all nonzero nontorsion differences. The full rational two-descent rank bound is \(2\omega(|d|)+4\). Either argument gives the same resulting counting exponent (arbitrarily small extra \(\varepsilon\) absorbs all logarithmic terms):
\[
 \#\{x\notin\mathbb Z:H(x)\le T,\ x\text{ accepted}\}
       =O_\varepsilon(T^{\lambda+\varepsilon}).
\]
This improves the previous 14-coordinate fixed-tag bound using only three linear contacts, not an increasing menu of high-genus curves. At \(k=3,s=51,J=1\), the exponent is \(1/101+\varepsilon\); at \(J=101\) it is \(1/10201+\varepsilon\). The polynomials are fixed before the height cutoff varies and may be chosen independently of \(\varepsilon\). These are partial approximations, not exact definitions.

## 4. Consequences for two-coordinate completion

Any added certificate supplying \(U_B\ge\theta H-O(1)\) for a fixed \(\theta>0\) independent of \(s\), with integer completeness compatible with section 1, suffices: choose \(s\) so \(((2-1/k)s-1)^{-1}<\theta\). The inequality bounds \(H\) on false solutions, and a fixed finite nonvanishing guard deletes the remaining bounded-height nonintegers. This confirms and strengthens the stated research target, rather than proving the missing certificate.

In particular the fixed definite quaternion test of the parent gives \(h_S(\tau)\ll (K+1)U_B/D+O(1)\) on all accepted main-branch witnesses, with \(D\) its fixed exponent, and the fixed CM real logarithm constant \(K\). Combining it with the amplified full odd denominator charge and the new height inequality excludes every noninteger with any preassigned positive lower fraction of odd-depth denominator mass outside \(S\), by choosing \(s,J,D\) before a finite deletion. Two extra rational coordinates suffice, with the old common selector; this is still restricted 16-variable exactness. Even-depth moving denominator mass is not captured.

## 5. Verification scope

The mathematical review verifies the local differential, the uniform tail estimate with fixed exceptions, the native-pole inequality, witness ordering and the height-exponent arithmetic. Inherited arithmetic premises are not independently reproved. A standalone exact checker in this package audits the differential/formal series coefficients, finite truncation tests and amplified scalar exponents. The other chat's actual-curve tests are attributable to that chat; they were not simply declared independently executed here. The full repository CI and the global arithmetic review are outstanding. No provisional count is promoted to the published records.
