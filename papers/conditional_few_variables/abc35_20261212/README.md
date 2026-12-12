# A 35-variable sextic under ordinary rational abc

**Theorem.** Under ordinary rational abc and the retained arithmetic
inputs of the [37-variable sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/59edc07239d0aa0e7f0267c2995eec3b719f3f44/computation/affine_contact_width_20261209/sextics/README.md),
for every sufficiently large fixed positive \(B\equiv1\bmod8\) the
integer polynomial below of exact degree six in **35 rational variables
including the literal input** defines \(\mathbb Z\) in \(\mathbb Q\).
The threshold is ineffective. This transfer needs no Vojta estimate or
increase in the strength of the prime-pattern input.

The first saving takes advantage of the sign of a sum of two
cubes. A shifted trace coordinate keeps a ninth-power height positive
at both signs of the input. The mixed-power estimate below covers
all denominators and both signs. The second saving uses an index
refinement specific to this contact and detector.

The obstacle to using the [absorbed normalizer](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2923a0a517c136693e2587dccc8260a67904a702/papers/conditional_few_variables/integral_centre_33_20261210/README.md)
with the ordinary-abc contact is that positive odd valuations of the
comparison scalar \(c\) can occur at additional primes. The original
normalizer handled them independently of the point tests. Here a
refinement of the reference index keeps the alternate tests integral
at these primes. Only primes dividing \(2n\) have to be avoided in the
odd primary order moduli, and these are known before choosing the
prime pattern. The refinement exploits the particular valuation
classes of the two-linear sextic detector.

## Polynomial

Start with the exact [37-coordinate table](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/59edc07239d0aa0e7f0267c2995eec3b719f3f44/computation/affine_contact_width_20261209/sextics/system-37.json)
of Git blob 77c6665dd5563cb9a3cd52ccc3a5d2b293f5d40e.
Use the following changes in the old numbering.

* Delete the power rows for \(X_2,X_4\). Replace coordinate 21 by
  \(X_3\) with row \(X^3-X_3\), and remove coordinate 22.
  In the two joint scale rows substitute \(X_4=XX_3\); it occurred
  only in \(A X_4\).
* Replace coordinate 8, the old \(h_0\), by \(Y_*\).
  With \(p_{\rm sec}=h+s+t\), use the two rows
  \[
       Y_* -2\operatorname{Re}(hp_{\rm sec})-7X^2+X_3,\qquad
       M-B-8(X_3^3+Y_*^3)
  \]
  in place of the old half-trace and height rows.
* Delete coordinate 25, the old normalizer \(t_0\), and its row
  \(\texttt{gate.squareReciprocal}\). Replace the product row as below.

Renumber consecutively, preserving order. In the new numbering
\(24,\ldots,28\) are \(U_p,V_p,W_p,p_p,q_p\) and \(29,30,31\)
are \(D_s,u,M\). With \(L=u+D_s\), an affine
expression, the three pole residuals are
\[
 u\big(V_p W_p-(L+1)^2\big)+7L^2,\qquad
 U_p^2-V_p^2-7u p_p^2,\qquad
 U_p^2-W_p^2-7u q_p^2.                                    \tag{1}
\]
Take the sum of squares of all 25 residuals. There are eight
quadratics and seventeen cubics. Only the row for \(X_3\) contains
\(X^3\), so the coefficient on \(X^6\) is one. The polynomial is
primitive and of exact degree six at every specialization.
The constant coefficient is \(B^2+31747108\). The only other
parameter-dependent coefficients are \(16B\) twice and
\(12127296-2B\). The latter does not vanish for odd \(B\).
The checker bounds every remaining coefficient by \(12127296\) in
absolute value. Thus for every permitted anchor there are exactly
4,176 monomials and the constant coefficient attains the maximum
absolute value.

## Every rational witness

For \(X\ne0\) the retained three field rows of the joint chart force
\(u\ne0\). In the 37-parent notation \(A B_r=a\ne0\) and
\[
 B_r p_{\rm sec}Y=a h uG,\qquad
 \delta(B_rY+a uG)=(s-t)h-t^2,\qquad
 A X_4+\delta a uYG=p_{\rm sec}Y(s-t).
\]
Here \(p_{\rm sec}=h+s+t\), \(X_4=XX_3=X^4\).
If \(u=0\) the first row gives \(p_{\rm sec}Y=0\), and the last
gives \(A X_4=0\), impossible. Thus the original chart recovers
\(d=p_{\rm sec}Y/A,\ Z=B_r uG\) and \(c=1/u\). In the other
direction recover \(G=Z/(B_r u)\). The eliminated comparison
coordinate is \(Q=2C^2-P\). These identities recover the genuine
point chart, including its original tangency and two-torsion cases.

Use the [ordinary six-contact proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/abc_six_contact_sextics_20261208/README.md),
Sections 1–2, with a different height. In particular with scaled trace
\(T_{\rm sc}=2\operatorname{Re}(hp_{\rm sec})=X^2\operatorname{Tr}x(U-V)\)
and \(X\ne0\),
\[
 X_3+Y_*=X^2(\operatorname{Tr}x(U-V)+7)>0 .
\]
Indeed the two real abscissae are each at least the respective
negative root \(-(3\mp\sqrt2)\), so their trace is at least \(-6\).
Hence
\[
 s_*:=X^9+Y_*^3=(X_3+Y_*)(X_3^2-X_3Y_*+Y_*^2)>0,\qquad
 M=B+8s_*\ge B,\qquad a_*=M+16 .
\]
Write \(x=a_*-z,y=a_*+z,\ G_6(w)=(w^3-7w)^2-36\),
\(A_c=G_6(x),H_c=G_6(y)\). The contact rows state
\(F H_c=A_c,\ A_c=3u(H_c-A_c+3F)\). If \(H_c=0\) then
\(A_c=0\), impossible since all roots are in \([-3,3]\)
and \(x+y>32\). If \(A_c=0\) then \(F=0\) and \(u\ne0\)
gives the same contradiction. Thus exactly
\[
          c=3(H_c/A_c-1+3/H_c).
\]
The transfer preserves the physical [two-linear detector](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/5d0c1cdd0dd066c5d9106d617cee59565241e32a/computation/abc_sextic47_20261208/README.md)
\[
 W=1+c^2 C^4-c^4\bar I^4+cJ+c^3\bar K,\qquad W_s=uW,
 \quad D_s=uD_g,\qquad D_g\operatorname{Tr}W=\operatorname{Nm}(W-1).
\]
Here the two reference points are \(H,H-R\), the numerator points
are \(U,V\), \(S_Q=y(Q)/x(Q),f_Q=1/x(Q)\), and
\[
 C=XS_U-S_H,\quad I=XS_V-S_{H-R},\quad
 J=X^2 f_H f_U,\quad K=X^2 f_{H-R}f_V .
\]
The trace cannot vanish because the norm row would give \(W=1\).

At a consumed good prime let \(\mu=v_p(u)>0\) be odd. If
\(v_p(L)\le\mu/2\), the first row of (1) gives
\(V_pW_p=(L+1)^2-7L^2/u\) of negative odd valuation
\(2v_p(L)-\mu\). Indeed the first summand has strictly larger
valuation, even if it is zero. The other two rows imply that
\(U_p\) is nonzero and \(v(U_p)=v(V_p)=v(W_p)\) by parity.
This contradicts the odd product valuation. Consequently
\(v_p(L)>\mu/2\), including the possibility \(L=0\). Since
\[
        L/u=(\operatorname{Nm}W+1)/\operatorname{Tr}W,
\]
some slot has \(v(W)>-\mu/2\). Otherwise the numerator has
valuation the sum of the two negative slot valuations and the
denominator at least their minimum. This also covers inert primes.

This is stronger than the two-linear proof's threshold
\(-3\mu/4\). For unit \(X\) the error terms have distinct even
valuation classes modulo four, while both reciprocal terms have
odd valuation. A reciprocal tie forces one reciprocal product to
have depth \(2\bmod4\); the paired slope-error term strictly
dominates by the retained unit-input elliptic lemma. The original
all-depth formal-log comparison yields \(X-m\in p^2\mathbb Z_p\)
for the integer free label \(m\) of \(U-V\). No division
by \(L\) or any pole coordinate occurs in soundness.

## Signed ninth-power height and strict margin

Write \(H_M=h(M)\). Positivity gives \(h(s_*)\le H_M+\log8\):
adding a positive integer \(B\) to \(8s_*\) preserves the reduced
denominator and increases the numerator. The key bound is
\[
 h(X)\le \gamma H_M+O(1),\qquad \gamma=\frac{1001}{3995}.
\]
We give the signed mixed-power proof explicitly. If \(Y_*=0\)
it follows immediately. Otherwise let
\(X=A_1/D,\ Y_*=B_1/E,\ s_*=C_1/F_1\) be reduced, with positive
denominators. Set
\[
 \ell=\operatorname{lcm}(D^3,E),\qquad
 M_1=\ell/D^3,\quad N_1=\ell/E.
\]
Then
\[
    A_1^9 M_1^3+B_1^3 N_1^3=C_1\ell^3/F_1 .
\]
The gcd of the two left terms is a cube \(g=G_1^3>0\).
At every prime of \(\ell\) at least one of the left terms is
a unit, by the maximal denominator depth. Thus \(g\) is coprime
to \(\ell\), \(g\mid C_1\), and \(G_1\mid B_1\).
Divide by \(g\), reorder the three absolute values as a
positive coprime abc triple, and let \(T\) be the maximum of
the three absolute values *before* division. The divided
triple radical is bounded by
\[
 |A_1|\, (|B_1|/G_1)\,(C_1/g)\,\operatorname{rad}(\ell).
\]
Put \(H_*=(T/M_1^3)^{1/9}\) and
\(R_*=\max(1,(F_1/C_1)^{1/9})\). The three terms give
\[
 |A_1|\le H_*,\qquad |B_1|\le H_*^3 M_1/N_1,\qquad
 D\le H_* R_*.
\]
Since \(\operatorname{rad}(\ell)\le D\operatorname{rad}(M_1)\),
abc at \(\kappa=1001/1000\) gives
\[
 H_*^{9-5\kappa}\le
 K_\kappa C_1^\kappa R_*^\kappa
 G_1^{3-4\kappa}M_1^{\kappa-3}
 \operatorname{rad}(M_1)^\kappa N_1^{-\kappa}
 \le K_\kappa C_1^\kappa R_*^\kappa .
\]
Here \(3-4\kappa<0,\ 2\kappa-3<0\).
Writing \(e=9-5\kappa>0\) gives
\[
 e\,h(X)\le \log K_\kappa+\kappa\log C_1+
      (\kappa+e)(\log F_1-\log C_1)_+/9
      \le \log K_\kappa+\kappa h(s_*),
\]
since \((\kappa+e)/9\le\kappa\). This proves the claimed bound.
Also \(3h(Y_*)\le h(s_*)+9h(X)+\log2\), and
\(\operatorname{Tr}x(U-V)=(Y_*+X_3)/X^2-7\).
The original trace-index theorem therefore gives \(m^2=O(1+H_M)\).

Outside 2 and the denominator primes of \(X\), every negative
valuation of \(M\) has depth divisible by three from \(Y_*^3\).
Thus the logarithmic denominator radical satisfies
\(d_M\le H_M/3+2h(X)/3+O(1)\). The six-contact radical estimate,
uniform for all rational slopes and positive \(M\), gives
\[
 (1+\delta_*)R_u\ge
 (3/2-12\delta_*)H_M-(3/2+\delta_*)d_M-O(1),
 \qquad \delta_*=1/666 .
\]
Here \(R_u\) counts the good positive odd valuations of \(u\)
once per prime, weighted by \(\log p\).
Consequently \(R_u\ge(388813/532933)H_M-O(1)\), independently
of the pole equations. For \(X\ne0,m\), all nonunit-input
primes cost at most \(2h(X)\). At the others the established
congruence costs at most \((h(X)+\log(1+|m|))/2\).
Hence
\[
 \left(\frac{388813}{532933}-\frac52\frac{1001}{3995}\right)H_M
 =\frac{109959}{1065866}H_M
 \le \tfrac12\log(1+|m|)+O(1).
\]
Since \(m^2=O(1+H_M)\), this bounds \(H_M\) independently of
\(B\), contradicting \(H_M\ge\log B\) for sufficiently large
\(B\). Only the input zero remains, already integral.

## Ordered integer lifts and all denominator primes

Take \(X=n\ne0\) integral. Keep the 37-parent's canonical choice
\(H=[h_*]R,\ U=[n]H,\ V=[n](H-R)\), with \(h_*\) still free.
The difference \([n]R\) fixes \(T_{\rm sc}\) and \(M\) before
choosing the twelve prime positions of Section 5 of the mixed-power
parent. Include every prime dividing \(2n\) in the fixed set,
together with all the usual coefficient, support, point and
preparation exceptions, including 7. Require the selected primary
order moduli to avoid every odd prime dividing \(n\), as permitted
by [Sun, Theorem 7.1](https://arxiv.org/abs/2610.20691v5) and
the parent's compatible order conditions. These moduli \(d_i^+/4\)
are odd. As in that proof the indices are zero modulo \(d_i^+/4\)
and one modulo the alternate moduli \(d_i^-/4\).

For precision take the finite-place preparation congruence
\(h_*\equiv1\bmod N_{\rm loc}\), excluding all odd prime factors
of \(N_{\rm loc}\) from the primary moduli before selection.
Compact-group returns put \(H,U\) near \(R,[n]R\), and the two
alternate tests stay bounded near the identity since
\(n S_{[n]Q}-S_Q\) and \(n^2 f_Q f_{[n]Q}\) extend to zero there
by \(\zeta([n]Q)=n\zeta+O(\zeta^5)\) in \(\zeta=-x/y\).
One can include the real orbit closure's finite component-group
order in \(N_{\rm loc}\). Every refinement within this class has
the same real closure, since multiplication by any nonzero integer
is onto on the connected component. Thus the original bounded
real neighborhoods avoiding finitely many forbidden point values
remain available after every subsequent refinement.

The selected simple positions give \(v_p(c)=-1\). At unselected
good primes with integral slope both \(G_6\) values are units by
the full factorization, giving integral \(c\). At a nonintegral
slope outside the exceptions,
\[
                     c\sim36a_*/z
\]
gives positive even valuation by the square slope denominator.
Indeed \(G_6\) is monic even of degree six and \(H_c-A_c\)
has leading term \(12a_*z^5\). The same expansion at deep
prescribed poles gives \(c\to0\) at all fixed places. At 2,
\(a_*\equiv1\bmod8\) since the parent dyadic lemma puts \(T_{\rm sc}\), and hence
\(Y_*\), in \(\mathbb Z_2\) on integer inputs. The slope is
a dyadic square, so the positive depth can be taken at least four
with \(c\) a dyadic square. For large real positive slope,
\(c>0\) tends to zero.

**New refinement.** Now take the finite set of remaining primes
with \(j=v_p(c)>0\) odd. For each prime \(q\mid 2n\), require
\(h_*\equiv1\bmod q^{e_q}\), with \(e_q\) at least the maximum
of the \(q\)-adic valuations of the orders of the finite reduction
groups at all these primes and slots, including the inert case.
Use zero for an empty maximum. The required exponents may depend
on the selected contact. Their prime bases were fixed in advance,
so the primary moduli remain coprime to this refinement. Every
other congruence is in the class one. Choose a remaining index
in the real neighborhoods, omitting the finitely many forbidden
indices.

At each such foreign prime the reduction order of \(H-R\) is
now coprime to \(2n\). Thus it and \(V=[n](H-R)\) both reduce
to the identity or both have unit abscissae, since neither can
reduce to the zero-abscissa two-torsion point. In the formal case
the unit multiplication formula gives integral slope error.
Consequently \(I,K\) are integral in every slot. The two alternate
terms of \(W\) have positive valuations there. The primary terms
have valuations \(2j+4v(C)\) and \(j+v(J)\). The former, when
finite, is \(2\bmod4\), the latter odd by even abscissa valuations.
Thus any negative minimum is unique and an integral slot is
1 modulo the prime. The displayed norm ratio \(L/u\) has valuation
at most zero. With two integral slots it is a unit, with one pole
the numerator and denominator have its valuation, and with two
poles the quotient has valuation at most the larger pole valuation.
Hence \(v_p(L)\le-j<0\).

At each selected prime the formal comparison errors have depth
at least three and the two passing reciprocal products depth at
least four. Thus \(W\equiv1\) in the passing slot. Both products
are units in the other slot by avoidance for \(R,[n]R\);
the two-linear noncancellation proof gives a pole there.
It follows that \(v_p(D_g)>0\), allowing \(D_g=0\), and
\(v_p(L)=1\). At the fixed places and over the reals the bounded
tests give \(W\to1,D_g\to0\). In particular the real trace,
\(L\), and \(L+1\) are nonzero. Put
\[
              t_*=1+1/L,\qquad b_{\rm pole}=7c/t_*^2 .
\]
The scalar \(t_*\) has valuation \(-1\) at selected primes and
zero at foreign odd and fixed finite primes. Therefore the
reduced denominator of \(b_{\rm pole}\) is square. Its other
properties are \(0<b_{\rm pole}<1\), dyadic class seven and
depth at least four, and positive seven-adic valuation.
At every remaining prime its valuation is even.

Apply the original [BB theorem](https://arxiv.org/abs/2611.16130v2)
to this actual scalar and use the [five-witness common-scale
lift](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/computation/common_scale_sextics_20261209/README.md).
It gives \(V'W'=t_*^2-7c,\ U'^2-V'^2=7c\,p'^2,\ U'^2-W'^2=7c\,q'^2\).
Set \((U_p,V_p,W_p,p_p,q_p)=L(U',V',W',p'/u,q'/u)\).
Since \(Lt_*=L+1\) these satisfy exactly (1). No old
square-reciprocal equation is required of \(t_*\).

For \(n=0\) take the mixed-power parent's \(H=[2]R,s=S,t=T\),
\(Y=Z=d=0,\ h=t^2/(s-t)\) with \(S-T\ne0\). The fixed
\(Y_*=T_{\rm sc}=-37888/7199\) is dyadically integral, and \(M\)
is positive for sufficiently large \(B\). Use the same slope
preparation without index congruences. Then \(G=0\) in the
joint chart, all four tests vanish, \(D_g=0,L=u\).
The same valuations at selected, foreign and fixed places
follow immediately and the actual BB lift applies.

The underlying paired carrier charts are inherited from Gabe
Conant's supplied notes with Astra 6.2 and earlier project work.
This transfer uses the signed ninth-power anchor and combines
the ordinary-abc family with the absorbed normalizer via the
additional index congruences.

## Replay

Run `python3 check35.py` from this directory. The default input is the pinned system-37.json.
The additional option `--output FILE` emits the new parametric row
table. Two exact expansions, symmetric monomial pairs and ordered
exponent-vector pairs, agree on 4178 parameter-separated terms
and 4176 coordinate profiles. Each fixture at \(B=1,9,65,257\)
has 4176 terms, full support and maximum absolute coefficient of
25 bits. These fixtures do not certify a sufficient anchor.
The checker also verifies the scale identities, the exact margin
and 1296050 foreign valuation profiles. The all-depth arguments
and arithmetic inputs remain as given in the proof.
