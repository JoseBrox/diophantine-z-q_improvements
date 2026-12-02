# Quadratic shared Boolean compiler for signed elliptic models

**Theorem.** Under the retained rank-one, compatible prime-pattern/recurrence, H4.1 modular-height, aggregate-height and BB-native-pole inputs of the earlier constructions, there are ambient quartic models of width **148 / 165** (general / computably specified parameters). There is also a genuinely noninjective quotient interpretation at these same widths. Ordinary abc and the additional odd-mass conjecture are not needed. This improves the generic 323/351 identity-model transfers, not the widths of polynomials defining the subset of actual integer rationals.

We retain the [signed odd-coset model](README.md) with the [norm descent chart](mixed_poles.md), and use a low-degree test of just the multiplication/addition residual, with no external rational index value, scalar-height certificate or Lucas growth block. The joint local detector below replaces separate products with a sum of integral residue-Boolean fractions.

## 1. Four finite-pair charts

Use \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a=3-\rho\), \(D=a^2\), \(R=(1+\rho,2\rho)\), \(P=2R\), as in the direct-index manuscript. The model code is the signed ordinate \(y(A)\) of \(A=[2n+1]R\), represented by its two rational components. Each field symbol below is two ordinary rational coordinates unless explicitly described as an expression. A field equation means its two rational component equations.

For each of three label pairs and one reference pair use the exact finite-pair chart from [v65, Proposition 2.1](../../papers/quartic_existence/quartic_abc68_20261117_v65.tex) and [v131 §1](../../undecidability/shared_comparison_v131/README.md):
\[
 d=(\eta+s+t)F=\eta G,\quad D(F+G)=(s-t)\eta-t^2,\quad
 1=d(s-t)-DFG.
\]
It gives two finite points \(U=(1/F,s/F), V=(1/G,t/G)\), and difference \(A=U-V\) with
\[
 X=\eta(\eta+s+t),\qquad Y=-(\eta+t)X-Dd.
\]
Both \(F,G\) are nonzero by the unit row and the first two equations. Use the reference pair for \((H,H-P)\) with \(X=x(P)\), \(Y=y(P)\) fixed. Eliminate the reference field \(\eta\) by the **affine** substitution
\[
 \eta=-t-\frac{y(P)+Dd}{x(P)} .
\]
This eliminates its ordinate row and two ordinary coordinates without increasing any degree. Denote the reference slopes by \(S,T\).

For each label pair retain \(X_i\), the two free components \(Y_i\), and two rational norm roots \(b_i,b'_i\), imposing
\[
 X_i=\eta_i(\eta_i+s_i+t_i),\quad
 Y_i=-(\eta_i+t_i)X_i-Dd_i,\quad
 \operatorname{Nm}(X_i)=-b_i^2,\quad \operatorname{Nm}(X_i-a)=-(b'_i)^2 .
\]
The norm-Kummer computation in the preceding note proves that \(A_i\in R+2E(K)\), and the code determines \(A_i\) uniquely. In particular its integer difference label \(m_i=2\nu(A_i)\) is odd and nonzero. All equations are quadratic.

The four point charts use \(3(12)+10=46\) coordinates, and the three label blocks add \(3(2+2+2)=18\), including six free coordinates. Thus the subtotal is 64.

## 2. Two or three projective contacts and a common inverse

Use the ten reflected contacts of [the 26 November projective-contact construction](../../computation/projective_contacts_20261126/README.md), at \(\pm77/32,\pm23/32,\pm21/32,\pm75/32,\pm51/32\). Put
\[
 {\cal P}(r)=r^5+A_4r^4+A_3r^3+A_2r^2+A_1r+A_0
 =\prod_{\ell\in\{77,23,21,75,51\}}(r-\ell^2).
\]
Its coefficients are \((-15125,77366218,-151547683050,98933750608581,-20236648618580625)\). Take the same positive translated aggregate as before,
\[
 U_*+\rho V_*=\sum_i(X_i+a)+20.
\]
For a new rational \(\lambda\) and a fixed positive integer \(C\) take the affine contact arguments
\[
 t_0=\lambda,\quad t_1=\lambda+U_*+C,\quad
 t_2=\lambda+U_*+C+10+V_*^2 .
\]
For the specified route only, store \(V_*^2\) by one quadratic row. These three contact lists are disjoint on the canonical points: the two gaps exceed the diameter \(77/16<5\). For each used argument store five rational coordinates \(r,s,q,w,e\) with quadratic rows
\[
 r=(32t_j)^2,\quad s=r^2,\quad qw=1,\quad
 e=(r+A_4-w)s+A_3r,\quad se+A_2s+A_1r+A_0=0.
\]
The last two rows give \({\cal P}(r)=w r^4\). Since \(A_0\ne0\), \(r\ne0\), and the unit row gives \(w\ne0\), so the exact rational weight is \(q=r^4/{\cal P}(r)\) with nonzero numerator and denominator. Thus this is a guarded contact chart with *no* unconstrained zero-denominator branch. At odd good primes outside the fixed contact exclusions the primes with negative odd valuation of \(q\) are precisely the odd-positive contact primes. At fixed-place infinity \(q\sim(32t_j)^{-2}\); away from the contact primes in canonical prime-pattern witnesses the weight has even valuation. The source projective-contact bound, with a fixed enlargement of its exceptional set, gives
\[
 h(t_j)\le H M_j^{7/6},
\]
where \(M_j\) is the corresponding consumed radical. Indeed use its coarse effective \(2^{304}M(22+\log M/2)^2\) bound and the absorption in v131 §2. For the effective route \(H\) is a computable integer; the same bound can be used in the ineffective trace route.

Write \(c=\sum_j q_j\) as an affine expression and store the three scalars \(u,u_2,u_3\) with \(uc=1,\ u_2=u^2,\ u_3=u u_2\). The arithmetic chart below is shared by every contact.

## 3. Boolean local tests of precision two

For each of the four pairs store field fractions \(J_F,J_G\) satisfying
\[
 J_F(u+F)=F,\qquad J_G(u+\overline G)=\overline G.
\]
These are eight fields (16 coordinates). At a prime where \(v_p(u)=\mu>0\) is odd, both \(F,G\) have even valuation at every unramified good slot: for any finite nonzero abscissa on \(y^2=x(x^2-D)\), the valuation is even, by the cases \(v(x)<0\), \(v(x)>0\) and \(v(x)=0\), away from \(D\) and 2. Thus the displayed denominators cannot vanish there and the fractions are integral with residues 0 or 1, equal to 0 exactly when the corresponding reciprocal abscissa has valuation \(>\mu\).

For each label store four more fields \(L_i,E_i,B_i,J_i\):
\[
 L_i s_i=2S,\quad E_i=L_i\overline{t_i}-2\overline T,\quad
 B_i=E_i^2,\quad J_i(u+B_i)=B_i.
\]
Here \(t_i\) denotes the **pair slope**, not a contact argument. At odd positive \(v_p(u)=\mu\) each \(J_i\) is integral Boolean by the even valuation of the square \(B_i\). It has residue zero iff \(v(E_i)>\mu/2\).

Store three fields \(Z,B_Z,J_Z\) with
\[
 Z=\Psi(L_1,L_2,L_3),\quad B_Z=Z^2,\quad J_Z(u_3+B_Z)=B_Z.
\]
The polynomial \(\Psi\) is either \(L_1+L_2-L_3-1\) or \((L_1-1)(L_2-1)-2(L_3-1)\), so the rows remain quadratic. The last fraction is integral Boolean with residue zero iff \(v(Z)>3\mu/2\), in particular \(v(Z)\ge2\).

Let \(W\) be the affine sum of all 12 field fractions (8 reciprocal, 3 comparison, 1 target). Store two rational scalars \(e_g,e_{g,2}\) with
\[
 u e_g=\operatorname{Nm}(W),\qquad e_{g,2}=e_g^2 .
\]
This is the key shared norm gate: it requires no field product tree or trace inverse. At primes \(p>12\), a zero residue of \(W\) in a slot forces every fraction in that slot to have residue zero. This uses the exact residue set \(\{0,1\}\), not a claim that arbitrary field squares cannot cancel modulo \(p\).

## 4. One native pole per contact and soundness of the entire circuit

For each contact weight \(q_j\) introduce four scalar registers \(g_j,\tau_j,\tau_{j,2},d_j\):
\[
 q_j g_j=q_j(1+e_{g,2})+(c-q_j)^2,\quad
 (1+q_j)\tau_j=g_j,\quad \tau_{j,2}=\tau_j^2,\quad d_j=7q_j\tau_{j,2}.
\]
Adjoin the seven-coordinate BB-native quadratic system, with auxiliary rational coordinates \(e,p_0,q_0,v,w,p_2,q_2\):
\[
 p_2=p_0^2,\ q_2=q_0^2,\quad
 e^2+d_jp_2=1,\quad vw=e(1-d_j),\quad v^2-w^2=d_jq_2.
\]
By [v104, obstruction and prepared existence](../../undecidability/quadratic_reduction_v104/bb_native_combined.tex), this excludes every negative odd valuation of nonzero \(d_j\). Conversely it is solvable for \(0<d_j<1\) with square reduced denominator and dyadic class seven and depth at least four, invoking Bhargava–Burungale v2, Theorem 2.3. We only need the row \((1+q_j)\tau_j=g_j\) locally at consumed primes; no unguarded rational division by \(1+q_j\) is used for soundness.

Fix any rational solution and a consumed prime of contact \(j\), with \(v_p(q_j)=-\mu<0\) odd. Exclude 7, all bad/contact primes and \(p\le12\). If \(g_j=0\) use \(v(g_j)=+\infty\); otherwise the pole obstruction gives \(v_p(g_j)>-\mu/2\), since \(v_p(d_j)=\mu+2v_p(g_j)\) is odd. In
\[
 g_j=1+e_g^2+(c-q_j)^2/q_j
\]
the latter two summands have even and odd valuation, respectively; any negative minimum is unique. Hence \(v(e_g)>-\mu/4\), \(v(c-q_j)>-3\mu/4\), and \(v(c)=-\mu,\ v(u)=\mu\). This is valid even in zero strata of the new detector.

All the Boolean fractions are now integral in both slots. If \(W\) had valuation zero in both, its norm would be a unit and \(v_p(e_g)=-\mu\), contradicting the preceding bound. Thus some slot has positive valuation of \(W\) (at an inert prime use the one unramified slot twice). In that slot every Boolean fraction has residue zero. In particular the reference and the three private pairs are formal in their intended slots, and all their slopes are nonzero. The ratio \(L_i=2S/s_i\) agrees with \(2z(U_i)/z(H)\) for \(z=-x/y\); the alternate comparison agrees with \(2\overline{z(V_i)/z(H-P)}\) modulo \(p^2\), because \(v(E_i)\ge1\) and \(v(t_i)\le-1\) in the appropriate slot. The relative formal-log estimate of v131 gives accuracy modulo \(p^4\) for the untruncated relative ratios. Multiplying by the half-indices \(h,h-1\) before subtracting yields
\[
 h L_i\equiv2\nu(U_i),\quad (h-1)L_i\equiv2\nu(V_i)\pmod{p^2},
 \qquad L_i\equiv m_i\pmod{p^2}.
\]
This establishes integrality of the local label ratios; it is not assumed in extracting the comparison. The target fraction now gives \(p^2\mid\Psi(m)\). This argument applies separately to every consumed prime of every contact and does not assume disjoint contact supports for arbitrary witnesses.

## 5. Height cutoff without a Pell or Lucas block

Write \(B=\max(1,|m_1|,|m_2|,|m_3|)\), \(L=\max h(t_j)\). If the desired operation fails, \(0<|\Psi(m)|\le10B^2\), and the preceding proof gives \(M_j^2\le10B^2\). Therefore \(L\le10H B^{7/6}\).

As in the direct-index manuscript, both real embeddings of the aggregate are at least 20. Use v131's trace bound for two contacts and v62's effective unweighted torsion-sum bound for three. Subtraction gives \(h(U_*+C)\le2L+\log2\), and \(U_*\ge20\) implies \(\log C\le h(U_*+C)\) and \(h(U_*)\le2h(U_*+C)+\log2\). In the three-contact case \(2h(V_*)=h(V_*^2)\le2L+\log 20+\log2\), using the difference between the last two contacts and the fixed translation by 10. Consequently \(B^2\le K_1(1+L)\) with a constant independent of \(C\), computable in the specified route. For example enlarge the input height constant by a factor 20.

Combining, \(B^{5/6}\le K_1(1+10H)=J\); in particular \(B\le J^2\) and \(L\le10H J^3\). Take the fixed positive integer
\[
 C=2^{\,4(10H J^3+2)}
\]
after rounding constants upward to integers. Then \(\log C>2(10HJ^3)+1\), contradicting \(\log C\le2L+\log2\). Thus every rational solution is a true arithmetic triple. The specified parameter is an exact finite integer recipe under its retained effective inputs; there is no claimed practical size bound.

## 6. Canonical completeness, including foreign primes

Fix any true integer triple, its label points and hence its aggregate and all translated contact positions. Prepare a preliminary reference and a finite-place/real neighborhood avoiding all finitely many zeros and poles of the point functions and slopes. As in v131 §5, take \(H=[h]P\), \(U_i=[hm_i]R\), \(V_i=[(h-1)m_i]R\), with the simultaneous prime-pattern/half-generator annihilation and compatible recurrence. The selected primes avoid the nonzero \(m_i\), all fixed exceptions and the (fixed for this triple) position differences and midpoint differences. The reference formal depths at the two intended slots are synchronized to a positive depth \(b\); the private points have that depth at the intended slots. No variable for a prime or an index is added. The finitely many fixed-place neighborhoods survive the CRT refinements.

At an assigned prime of list \(j\), \(v(q_j)=-1\), all other \(q_k\) are integral, and \(v(c)=-1,\ v(u)=1\). The reciprocal abscissas in the successful slot have valuation at least \(2b\). The cleared errors \(E_i\) have valuation at least \(3b\) from the order-four relative-log estimate and synchronization. The target residual has valuation at least \(4b\) because the integer triple is true and \(L_i\equiv m_i\) to that precision. Every fraction in that slot is thus zero modulo \(p\), whereas all fractions in the other slot are integral (the denominators there cannot cancel by parity). Hence \(v(\operatorname{Nm}W)\ge1\), and \(e_g\) is integral. The formula for \(g_j\) is integral there, so \(d_j\) has nonnegative valuation (indeed positive odd if nonzero). No congruence claim about \(g_j\) being a unit is needed.

At unassigned nonprepared primes, the exact linear-prime-factorization from the source makes \(v(q_j)\) even: the ten factors have the prescribed prime numerators and the common slope denominator contributes an even power, and the fourth power \(r^4\) has even valuation. For any actual \(d_j\), its square multiplier preserves evenness outside 7, including new point denominators.

At fixed places and at real infinity take the slope sufficiently large as in v131. Then \(q_j\sim(32\lambda)^{-2}\), \(c\sim c_0(32\lambda)^{-2}\) where \(c_0\) is the number of contacts, \(u\) tends to infinity, and all raw point/ratio functions remain bounded in the chosen neighborhoods. The Boolean fractions tend to zero, \(W\to0\), \(e_g=c\operatorname{Nm}(W)\to0\), and \((c-q_j)^2/q_j\to0\). Thus \(g_j,\tau_j\to1\), and
\[
 d_j\sim 7(32\lambda)^{-2}.
\]
In particular each actual \(d_j\) is nonzero, in \((0,1)\) really, has positive dyadic depth at least four and class seven, and nonnegative valuation at every fixed preparation prime by sufficiently deep slope denominators. The selected and foreign-prime checks prove square reduced denominator. The BB-native prepared existence theorem supplies all terminal pole witnesses independently. All quadratic rows can be filled from these actual values. This proves completeness for every represented integer triple, including zero and negative values. In particular the fixed-place limits here differ from the product detector limit in the unrestricted construction; the required pole preparations have been checked for the new physical arguments.

## 7. Exact variable ledger, polynomial and a genuine quotient

| Block | General | Specified |
|---|---:|---:|
| Four pair charts, reference ordinate elimination | 46 | 46 |
| Three label blocks (6 free ordinate components) | 18 | 18 |
| Eight reciprocal fraction fields | 16 | 16 |
| Three four-field comparison blocks | 24 | 24 |
| Three target-residual fields | 6 | 6 |
| Shared slope, 3 inverse powers, 2 norm-gate scalars | 6 | 6 |
| One extra square for last contact | 0 | 1 |
| Contact evaluation + gauge + native pole (5+4+7 each) | 32 | 48 |
| **Total** | **148** | **165** |

Every displayed row is at most quadratic over the rational coefficients with fixed \(C\). Expand field operations using \(\rho^2=2\), clear the fixed rational coefficient denominators in each row, and sum all squares. This is a complete integer-coefficient quartic recipe. The multiplication graph uses the whole ledger (131/146 rational rows); the addition graph can retain it as written. The code dimension is 2, hence maximum auxiliary widths 142/159. Domain width 8 and ambient equality width at most 10 are given by the norm-domain chart; on \(D^2\) equality needs no witnesses. A quartic has no parameter-dependent degree change here since the square of a nonzero quadratic row contributes positively to the top homogeneous sum of squares.

For a **genuine quotient interpretation**, promote \(b_i\) (the root of \(-\operatorname{Nm}X_i\)) in each label block to a free code coordinate. The new domain has dimension 3; every integer has exactly two representatives since \(b_i\ne0\). The equivalence relation is equality of the two ordinate components, with \(b_i^2=(b_i^{\rm other})^2\) and a single domain check. Both representatives are then valid. This is a quartic ambient equality graph of width at most 11 (six free plus five auxiliary). Each operation's variable ledger is unchanged, as the promoted variables were already counted; the auxiliary widths become 139/156. Constants may be named by choosing one of the two rational signs, or by their two-element classes. This quotient construction is not claimed to improve upon the model width, but shows that the same width is achievable for a genuinely many-to-one presentation.

See [the exact compiler](verify_quartic.py) for the row and support check. The underlying arithmetic hypotheses are precisely those linked in the previous direct-index proof, except that the projective ten-contact H4.1 bound replaces the translated-contact bound and the BB-native theorem replaces normalized product poles. The main external citations are M. Bhargava and A. Burungale, arXiv:2611.16130v2, Theorem 2.3, the compatible Sun prime-pattern input pinned in v131, and the existing modular/elliptic height results cited above. This argument neither asserts an improvement to ordinary-abc identity-model records nor solves the exact external rational index bridge required for defining the actual subset \(\mathbb Z\subset\mathbb Q\).
