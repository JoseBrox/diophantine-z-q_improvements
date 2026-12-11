# A paired elliptic comparison modulo \(p^4\)

This modification of the [43-coordinate odd/even receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b2fc7bc14ee11b021c730bd59d11a18100664532/papers/conditional_few_variables/odd_even_receiver43_20261211/README.md) strengthens its unit-input comparison from \(X\equiv m\bmod p^2\) to \(X\equiv m\bmod p^4\). It uses two more rational registers at quadratic residual degree and retains the original ordered prime and BB witness preparations. It is a receiver lemma, not by itself a smaller defining polynomial.

Use the same genuine point chart, and its notation \(C,I,J,K'\) for the two slope errors and two reciprocal products. Let \(u\) be the original contact scalar and \(c=1/u\). Exclude 5 in addition to the fixed bad primes. Store \(a=u^2,\ b=ua\), and use the same four field registers \(P,Q,L,W_2\) in the new rows
\[
 bP=C^2,\qquad bQ=\bar I^{\,2},\qquad L=P^2+J,\qquad
 uW_2=b+uL+Q^2+3\overline{K'} .
\]
If \(u=0\) on a nonzero-input tuple, the last row gives \(Q^2=-3\overline{K'}\), impossible by the original prime-3 guard. For \(u\ne0\), \(W_2=u^2W\) with
\[
 W=1+c^8C^4+c^9\bar I^{\,4}+c^2J+3c^3\overline{K'}.
\]
Use the existing scalar norm slot for \(D_2\) and the existing pole scale for \(T_p\), with
\[
 D_2\operatorname{Tr}(W_2)=\operatorname{Nm}(W_2-a),
 \qquad (T_p-u)(D_2+b)=b .
\]
The trace does not vanish: the norm row would force \(W_2=a\), which has nonzero trace. Thus \(D_2=u^2D_g\), where \(D_g=\operatorname{Nm}(W-1)/\operatorname{Tr}(W)\), and \(T_p=u t_0\) with \(t_0=1+1/(D_g+u)\). Keep the seven projective pole rows unchanged, with inputs \(7u,T_p\). Every new row is quadratic in the stored coordinates.

## Local comparison

At a good consumed odd prime let \(v_p(u)=\mu>0\) be odd and let \(X\) be a unit. The original pole parity argument gives \(v_p(T_p)<\mu/2\), including exclusion of \(T_p=0\). The normalizer then gives \(v_p(D_g+u)>\mu/2\), hence \(v_p(D_g)>\mu/2\). If both split slots had \(v_p(W-1)\le0\), the numerator of \(D_g\) would have valuation the sum of those two valuations, while the trace denominator has valuation at least their minimum. This would give \(v_p(D_g)\le0\). The same argument with the repeated valuation works at an inert good prime. Thus there is a slot with \(v_p(W-1)>0\).

In that slot the four valuations in \(W-1\) are
\[
 -8\mu+4v_p(C),\quad -9\mu+4v_p(\bar I),\quad
 -2\mu+v_p(J),\quad -3\mu+v_p(\overline{K'}).
\]
The first and third are even and the others odd, by the original reciprocal-product lemma. A tie can occur only within a pair; it would require the corresponding reciprocal-product valuation to be \(2\bmod4\). The original elliptic inequality, for example \(4v_p(C)\le-|v_p(J)|-2\) in that case, contradicts the tie equation \(4v_p(C)=v_p(J)+6\mu\). Zero terms are ignored. Hence the four summands have positive valuation. Both slope errors have valuation at least three, and both point pairs have the same positive formal depth within the pair by the original lemma. For inert primes the opposite-slot reference formality would put \(H\) and \(H-R_0\) in the same formal group, contradicting the original good-prime exclusion for \(R_0\).

For split primes write \(t=-x/y\) for the formal parameter and \(S=y/x=-1/t\). At depth \(e\ge1\), dividing a slope error of valuation at least three by a reference slope gains \(e\) digits. For \(y^2=x^3-Dx\) the formal logarithm satisfies \(\log_E(t)/t\equiv1\bmod p^{4e}\) for odd good \(p\ne5\). Indeed \(w=-1/y=t^3-Dtw^2\), so \(w/t^3\) and the coefficient of the invariant differential in \(dt\) are integral power series in \(t^4\). Integration introduces denominators \(4j+1\); \(4je-v_p(4j+1)\ge4e\) for \(j\ge1,\ e\ge1,\ p\ne 2,5\). The ratio comparison therefore has relative precision \(p^4\) for formal logarithms as well.

The ratio of logarithms of two formal carrier points is the ratio of their free integer labels: multiply by a fixed integer that kills reduction and torsion to see the equality in the local field. Write the four free labels of \(H,H-R_0,U,V\) as \(h,h-1,m_U,m_V\). In the two opposite split slots multiply the resulting ratio congruences by \(h,h-1\), respectively. This gives \(Xh\equiv m_U\) and \(X(h-1)\equiv m_V\bmod p^4\), without division by an integer in the congruence. Subtraction gives \(X\equiv m_U-m_V=m\bmod p^4\).

## Ordered completeness and size

At a selected prime of depth \(\mu=1\), the retained passing slope errors have valuation at least three and passing reciprocal products at least four. All four new weighted terms are therefore positive there, with no deeper index refinement. In the other slot the reciprocal products are units and the negative minimum is unique. The norm quotient gives \(v_p(D_g)>0\). Thus \(v_p(D_g+u)>0\) and \(v_p(t_0)<0\). The denominator \(D_g+u\) is nonzero for the canonical witnesses when the real contact is large: the point tests stay bounded, \(u\) tends to positive infinity and \(D_g\) tends to zero. The actual scalar \(7u/T_p^2=7c/t_0^2\) has positive odd valuation at the selected primes. At fixed prepared places and over the reals \(u\) is large and \(D_g\) tends to zero, so \(t_0\) tends to one and all original BB conditions persist. Other primes of even contact depth keep even parity. At zero input \(W=1,D_g=0\), recovering the old zero-input normalizer.

The two added coordinates \(a,b\) are the only new registers. At unrestricted degree their defining identities can instead be substituted directly, with no added coordinates relative to this same receiver. This is not a transfer to the separate optimized eleven-coordinate scalarization.
