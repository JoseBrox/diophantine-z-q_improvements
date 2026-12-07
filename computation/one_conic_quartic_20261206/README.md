# One native pole for the input and both ordinary comparisons

For all sufficiently large even integers \(N\), the rational zero projection of this 130-variable quartic onto its first coordinate is \(\mathbb Z\). It is the sum of squares of 111 explicit quadratic rows with \(C=193^N\). The threshold is ineffective. At \(N=20\), the expansion has 2,063 monomials, a largest coefficient of 610 bits and 45,582 bytes. That member is a coefficient fixture. [System](system.json) · [census](census.json) · [expansion](expanded-fixture.txt)

The [three-label construction](../three_label_abscissa_20261206/README.md) supplies the elliptic curves, point charts, integral indices, formal logarithm estimates and ordinary field factors. We use its same physical quantities with a new input, six contact positions and a single projective pole for the product of the ordinary and scalar tests. All comparisons below use the two embeddings of the same real quadratic field \(K=\mathbb Q(\sqrt2)\), or the unramified local extension when the prime is inert.

## Input and reflection

Put
\[
 Y=2401+105\cdot3^2 7^4 2^{20}X^2,\quad
 r=Y(Y-1)(32Y+343),\quad g=1+2X(X-1),\quad
 F=42\cdot337\cdot193\,r,\quad J=1/F,\quad D=F+J,
\]
\[
 \gamma=1+\frac{579}{32\cdot3^2 7^6}rg .
\]
Here \(Y\ge2401\), \(r,F,g>0\) at every rational input. The rows store \(X^2,Y^2,F,J\). Since \(r=32Y^3+311Y^2-343Y\), its row is quadratic. The field row
\[
 (N_{\rm in}-s_n+4S_H)J
   =\frac{3g s_n}{32\cdot3^2 7^6\cdot42\cdot337}
\]
pins \(N_{\rm in}=\gamma s_n-4S_H\). Here \(S_H=y(H)/x(H)\) is the reference slope.

For integral \(X\), \(v_2(r)=5\), \(r/32\equiv1\pmod4\) and \(g\equiv1\pmod4\). At 3 the valuations of \(Y-1,32Y+343\) are 1 and 2, and at 7 the valuations of \(Y,32Y+343\) are 4 and 3. Thus \(\gamma\) is a positive multiple of four, \(7\mid\gamma-1\) and \(193\mid\gamma-1\). To see that \(\gamma\in\mathbb Z\) reflects \(X\in\mathbb Z\), take \(v_p(X)=-e<0\).

* For odd \(p\ne3,7\), the coefficient of \(X^2\) in \(Y\) has valuation at most one, so all three factors of \(r\) have valuation \(v_p(Y)<0\). Also \(v_p(g)=-2e\), and even the extra unit of valuation at 193 cannot offset this pole.
* At 3 with \(e=1\), both \(Y-1,32Y+343\) have valuation one. Indeed \((Y-1)/3\equiv 2+2(3X)^2\equiv1\pmod3\) and \(32\cdot2401+343\) has valuation two. Hence \(v_3(\gamma-1)=-1\). For \(e\ge2\), \(Y\) is polar.
* At 7 with \(e=1\), \(v_7(Y)=3\) and \((32Y+343)/343\equiv 1+4(7X)^2\not\equiv0\pmod7\), giving \(v_7(\gamma-1)=-2\). For \(e=2\) the first and third factors of \(r\) each have valuation one. For \(e\ge3\), \(Y\) is polar.
* At 2 put \(b=20-2e\). For \(b>0\), \(Y\) is odd and \(v_2(Y-1)=\min(5,b)\). For \(b=0\), \(Y\equiv2\pmod8\). For \(b<0\), \(v_2(r)=2b+\min(b+5,0)\), since \(b\) is even. In every case \(v_2(r/32)\le0\) and \(v_2(g)=1-2e<0\).

For integer inputs \(F\) is a square locally at 2,3,5,7. In that order the depths are \(6,4,2\text{ or }4,8\), with units respectively \(1\bmod8,1\bmod3,4\bmod5,4\bmod7\). At 2,3,7 the necessary leading digits of all factors are fixed by the coefficient of \(X^2\). At 5, if \(5\nmid X\), both \(Y-1,32Y+343\) have depth one with normalized units proportional by 32 modulo 5. If \(5\mid X\), their normalized units at depth two are \(96,3087\bmod5\).

At 193 the new quadratic specialization is the old parameter substitution \(X_{\rm old}=21X\) in \(Y=2401+5145\cdot2^{20}X_{\rm old}^2\). The [193-residue audit](../seventh_power_scalar_20261206/README.md) shows \(v_{193}(r)=0\) for 193-integral inputs. At polar inputs \(v_{193}(r)=-6e\). Thus \(v_{193}(F)\) is always odd. For \(X\ne0\), the [split modular height bound](../../papers/contact_heights/split_contact_specialization_20261206/README.md) gives
\[
 h(F)+h(\gamma)\ll M(1+\log M).
\]
Here \(M\) is the squarefree product of scalar contact primes outside a fixed set containing the old exceptions and \(2,3,5,7,193,311,337,359\). Away from this set the denominator depths of \(Y\) and the contact depth with 2401 are even. Thus the scalar primes in \(M\) are precisely the positive odd depths of \(r\) and \(F\), and \(\gamma\equiv1\pmod p\) there. Fixed enlargements of the radical cost a constant. Rational polynomial height bounds transfer the estimate to \(F,\gamma\), since \(2h(X)\le h(Y)+O(1)\). The input \(X=0\) is already integral and is included in the forward construction below.

## The two slope lists and the common conic

Use the same seven points, the differences \(Q_n,Q_m,Q_z\), even integer \(n\) and indices \(m,z\) as in the predecessor. Put \(t=m+z\), \(B=\max(1,|n|,|t|,|z|)\). Set
\[
 A=\tfrac14\operatorname{Tr}(x(Q_n)+x(Q_m)+x(Q_z)),\qquad t_1-t_0=16+D+A^2 .
\]
The source's trace height bound gives \(B^2\ll1+h(A)\). Consequently
\[
 B^2\ll 1+h(t_0)+h(t_1)+h(F).
\]
For each slope \(v=t_j\), set \(G_j=((25v)^2-625)((25v)^2-576)((25v)^2-1521)\). Under \(v=(u-49)/(u+49)\), the five modular contacts \(\infty,0,1,2401,-343/32\) map respectively to \(1,-1,-24/25,24/25,-39/25\). The extra position is \(39/25\). The point \(v=\infty\) maps to \(-49\), away from all five. Outside the fixed primes of bad reduction and contact collisions, the five-contact radical therefore divides the product \(M_j\) of primes of odd contact with the six marked positions. For an exact marked position take \(M_j=1\) and use its bounded height. In all cases the [single-copy estimate](../projective_contacts_20261126/README.md) gives \(h(t_j)\ll1+M_j^{7/3}\). We exclude all fixed scalar primes from \(M_j\) at the cost of a constant independent of \(N\).

The three registers per list are \(h_j,d_j,v_j\), with
\[
 Jh_j=(25t_j)^2,\qquad
 d_jv_j=(h_j-576F)(h_j-1521F),\qquad
 (w-j)d_j=(h_j-625F)v_j .
\]
Thus \((w-j)d_j^2=F^3G_j\), including \(d_j=0\). At a noncontact the equations are equivalent on setting \(v_j=(h_j-576F)(h_j-1521F)/d_j\). Write \(a=25/16, b_0=9/16\). The raw inverse weight \(u\), separator \(H_o\), and effective ordinary/scalar weights \(c_o,c_s\) satisfy
\[
 (w-b_0)H_o=F w(w-1),\quad u(w-a)^2=JH_o,\quad
 u c_o=(1-H_o)^2,\quad u c_s=\ell^2,\quad
 (F+(d_0+d_1)^2)\ell=F-(d_0+d_1)^2.
\]
The quadratic rows guard both \(c_o,c_s\) by inverses. The first two equations imply \(w\ne b_0,a\); if \(u=0\) they give \(w\in\{0,1\}\), \(H_o=0\), contradicting \(uc_o=1\). Likewise \(w=0,1\) is impossible. Hence
\[
 c=1/u=\frac{(w-a)^2(w-b_0)}{w(w-1)},\qquad
 H_o=F\frac{w(w-1)}{w-b_0},\qquad
 c_o=c(1-H_o)^2,\quad c_s=c\ell^2 .
\]
The denominator of \(\ell\) is positive. Its numerator cannot vanish rationally since \(v_{193}(F)\) is odd.

Suppose \(p\mid M_0M_1\) or \(p\mid193M\). Then \(v_p(c)=-\delta<0\) is odd. Indeed at even \(v_p(F)\) an ordinary odd contact forces some \(v_p(w-j)\) odd. At odd \(v_p(F)\), \(D\) has negative odd valuation, different from \(v_p(A^2)\), so at least one slope has a denominator. Its \(G_j\) has even valuation and is nonzero, forcing \(v_p(w-j)\) odd. Either \(w\) is in the corresponding zero or one disk or it has a pole of odd order. The formula for \(c\) gives the assertion in both cases.

At every scalar prime, \(v_p(\ell)=0\) because \(F,(d_0+d_1)^2\) have unequal valuations. Thus \(v_p(c_s)=-\delta\). At every ordinary prime, \(v_p(c_o)\le-\delta\). When \(v_p(F)\) is even, \(w(w-1)/(w-b_0)\) has odd valuation in each of the three disks, hence \(H_o\) cannot be congruent to one. When \(v_p(F)\) is odd at an ordinary prime it is positive: rational inputs can create only even polar depths there. One slope has a denominator and the other an odd contact, so the two nonzero conic right sides have different valuation parity. Therefore \(w\) is finite and tends to an endpoint 0 or 1 at positive depth. This gives \(v_p(H_o)>0\). This also proves ordinary comparison at all overlaps. Exact marked positions require only the height of the other slope.

## Common field product and recovery

Let \(O\) be the predecessor's three ordinary field factors multiplied together, evaluated at \(c_o\). In each factor
\[
 1+c_o U^4-c_o^3 V_o^4+c_o^2 B_o^2+c_o^4 G_o^4
\]
the four entries are exactly the [ordinary table](../three_label_abscissa_20261206/README.md#ordinary-comparison-with-two-slopes), including its reciprocal parity comparison in \(B_n+c_oA_z\). For the scalar field factor put
\[
 f=1/x(H),\qquad V=C^{-2}x(H)/x(Q_z),\qquad T=337^2 x(Q_z)/x(Q_m),\qquad
 S=1+c_s^2 f^2+c_sV^2+c_s^3T^2 .
\]
The quotient rows pin these values since \(x(H)=S_H^2+D_E f\ne0\) on the reference chart, which then forces both other abscissae nonzero. Here \(D_E\) is the elliptic curve coefficient. The code stores \(c_sT\), \((S-1)/c_s\), and the field pair \(\Psi=OS/c_o^2\). The last norm row is
\[
 (s-u)\operatorname{Nm}(\Psi)=2c_o^{-2}\Psi_{\rm realpart},
\]
so \(s=u+\Theta\) with \(\Theta=\operatorname{Tr}(1/(OS))\) wherever the product is nonzero. The [projective native equations](../../papers/pole_parameters/projective_native_20261206/README.md) receive \((u,7/9,s)\). At a prime where \(v_p((7/9)u)\) is odd these equations force \(2v_p(s)<v_p((7/9)u)\), even on projective boundary fibers.

When \(v_p(c)\) is odd, so are both effective depths. All finite nonzero tested elliptic abscissae have even valuation at these unramified good primes. Thus all four factors have nonpositive valuation at each slot, and each unit factor reduces to one. For \(O\) this follows term by term from the distinct valuation classes in the predecessor. For \(S\), the three nonconstant terms have distinct nonzero classes modulo four, since \(V,T,f\) have even valuations. In particular \(OS\ne0\) already at 193 for every rational solution. At every consumed prime \(v_p(u)=\delta>0\); the native inequality gives \(v_p(\Theta)<\delta/2\). Some slot has \(v(OS)>-\delta/2\), so every term of every factor has valuation greater than \(-\delta/2\) there.

At an ordinary prime write \(v_p(c_o)=-\delta_o\), where \(\delta_o\ge\delta\). This slot satisfies the full predecessor threshold \(>-\delta_o/2\). Its ratio reconstruction therefore proves
\[
 p^4\mid \Delta=(t+1)^2-2nz(t+1)+z^2-1,\qquad
 p^2\mid\operatorname{num}(\gamma-n).
\]
At a scalar prime, including 193, \(v_p(c_s)=-\delta\) gives
\[
 v(f)>3\delta/4,\quad v(V)>\delta/4,\quad v(T)>5\delta/4 .
\]
Both \(H,Q_z\) belong to the formal group and \(Q_m\) is deeper than \(Q_z\). At 193 the positive reference depth excludes the exceptional reference strata by the [reference-unit calculation](../seventh_power_scalar_20261206/README.md), and excludes torsion for the nonzero finite formal point \(Q_z\). The formal logarithm gives \(v_p(z)-v_p(\nu(H))=v(x(H)/x(Q_z))/2\), with \(\nu(H)\) the integral reference index in the source normalization. Since 337 is excluded from \(M\), the same comparison gives \(v_p(m/z)>0\), hence \(t/z\equiv1\pmod p\). At 193 the \(C^{-2}\) factor adds \(N\) to the minimum index depth. Thus
\[
 0\ne z,\qquad P_N M\mid z,\qquad P_N=193^{N+1}.
\]

If \(\Delta\ne0\), then \(M_j^4\mid\Delta\) and \(|\Delta|\le10B^3\). The trace and modular height bounds give \(B^2\ll1+B^{7/4}+M(1+\log M)\). Since \(B\ge P_NM\), this is impossible for sufficiently large fixed \(N\). If \(I=|\operatorname{num}(\gamma-n)|\ne0\), then \(M_j^2\mid I\le (1+B)e^{h(\gamma)}\). Absorb \(h(F)\ll M(1+\log M)\) into the trace bound using \(B\ge P_N M\). It follows that \(\log B\ll1+h(\gamma)\). On the other hand the [Pell descent](../../papers/contact_heights/three_label_pell_20261206/README.md) applies to \(\Delta=0\), even \(n\) and \(|z|>1\). We have \(|n|\ge2\), \(n\equiv1\bmod 193M\) and \(|z|=U_k(|n|)\) with \(P_NM\mid k\). In particular \(\log B\gg P_NM\log(2M)\), contradicting the bound involving \(h(\gamma)\) for large \(N\), also when \(M=1\). Thus \(\gamma=n\) and integrality reflection completes soundness.

## Integer witnesses and the new local boxes

For integral \(X\), set \(n=\gamma\). Choose the preliminary reference in the source index progression, deep in both slots at the odd-depth primes of the fixed integer \(F\) and at the old core places. Next take a sufficiently divisible Pell power. It makes \(Q_z,Q_m\) arbitrarily deep there, while \(m/z\to n-1\) and \(x(Q_z)/x(Q_m)\to(n-1)^2\). Their indices are respectively \(z/2,m/2\) on this canonical chart and \(Q_n=[n/4]P\). The scalar abscissa quotient \(V\) can be prepared arbitrarily deep even after division by \(C^2\). At any odd-depth \(p\mid F\) put \(\mu=v_p(F)>0\). These primes are greater than 7. Away from 193 and 337 one has \(v_p(n-1)\ge\mu\). At 337 the multiplier in \(T\) gives \(v_p(337^2(n-1)^2)\ge2+2v_p(r)=2\mu\). At 193, \(\mu=1\) and \(193\mid n-1\). Consequently the limit of \(T\) has depth at least \(2\mu\) in every case. This prepares \(S\equiv1\pmod p\) in both slots whenever \(v_p(c_s)=-\mu\).

At 7, \(7\mid n-1\), so \(Q_m\) is strictly deeper than \(Q_z\) in both slots and its two abscissae have square leading units. Their sum cannot cancel at equal depth since \(-1\) is nonsquare modulo 7. The point \(Q_n\) is fixed. Thus \(v_7(A)\) tends to minus infinity, and \(v_7(t_1-t_0)<0\) eventually. Over the reals the shift is at least 18, exceeding all differences of the six positions. The two lists of shifted rational positions are therefore distinct and fixed before choosing ordinary primes.

Apply the [fixed-base Gaussian supplier and reference CRT](../joint_contact_pole_20261206/README.md#rational-witnesses-for-every-integer) to these twelve affine forms after clearing by a common square. Its fixed base can contain the numerators and denominators of all pairwise differences, the support of \(F\), the short list of bad primes of the source and every specified cutoff. The selected primes are 1 modulo 8 and 1 at all other odd base primes except 7. The six factors of \(G_j\) have the selected prime numerators up to common square scaling, so its squareclass is their product. At each selected prime \(p\), reciprocity gives \(F\) square since \(v_7(F)=8\). For the opposite list the same reciprocity reduces its product symbol to the contribution at 7. Each of its six cross differences has the same 7-adic valuation, since the shift has negative valuation and every position is 7-integral. Their product has even 7-adic valuation. Thus the opposite \(G_j\) is a square unit at \(p\). The supplier allows both slopes to be large at the fixed places and over the reals, so each \(G_j/(25t_j)^6\) is arbitrarily close to one there. Complete the source reference CRT last, retaining the previously fixed scalar neighborhoods. At each selected prime it supplies the predecessor's synchronized equal reference depth \(d\ge1\). The labels are units there; the resulting reciprocal depths are at least \(2d\), the ordinary cleared errors have depths at least \(2d\), and the input numerator has depth at least \(3d\). At effective ordinary depth \(-1\) these give \(O\equiv1\) in the designated slot, as in the source table.

The conic is birational to \(F^3G_0 u_0^2-F^3G_1u_1^2=1\). Its Hilbert obstruction vanishes at primes of odd \(v_p(F)\), since both \(G_j\) are local squares and \((F,-F)=1\). At the selected primes use squareness of \(F,-1\) and the opposite list; at 2 and at infinity use the local squares. At every remaining odd prime the two arguments have even valuation. Hasse–Minkowski and weak approximation on the split conic give a rational point simultaneously satisfying the following open conditions.

* At odd-depth \(p\mid F\), choose \(w\) near a solution of \(H_o=1\). On setting \(z'=Fw\) the equation becomes \(z'(z'-F)=z'-b_0F\). Modulo \(p\) the root 1 is simple, so it lifts with \(z'\equiv1\). Both \(w,w-1\) have squareclass \(F\). Thus both required \(d_j\) exist and \(v_p(c)=-\mu\). We can make \(1-H_o\) arbitrarily small and nonzero while \(\ell\) is a unit independently of these roots. Hence the unused ordinary weight \(c_o\) can be arbitrarily small, meaning arbitrarily large positive valuation. The ordinary point entries were already fixed, so all ordinary factors reduce to one in both slots. The scalar weight has depth \(-\mu\) and the earlier preparation gives \(S\equiv1\) there as well.
* At a selected prime of list \(j\), put \(k=1-j\) and \(G'_i=F^3G_i\). Then \(v_p(G'_j)=1\), while \(G'_k,F,-1\) are unit squares. Choose \(u_*^2=F\) and a residue \(d_k\) solving \((j-k)d_k^2=G'_k\), choosing its sign so \(d_k\ne u_*\). The equation \((j-k+G'_j/(u_*-d_k)^2)d_k^2=G'_k\) lifts because its derivative is \(2(j-k)d_k\not\equiv0\pmod p\). Perturb \(u_*\) in this disk, set \(d_j=u_*-d_k\) and \(w=j+G'_j/d_j^2\). This makes \(\ell\) arbitrarily small and nonzero, and \(c_s\) arbitrarily small. Here \(v_p(c)=v_p(c_o)=-1\) since \(H_o\) has positive valuation. Thus \(S\equiv1\) in both slots, \(O\equiv1\) in the good slot, and the opposite reciprocal is zero or one modulo \(p\).
* At \(2,3,5,7\) and at infinity choose \(w\) near \(a\). Both \(a\) and \(a-1\) are squares and \(c/(w-a)^2\) tends to \((16/15)^2\). All roots exist. At the limiting point choose their signs so \(F+(d_0+d_1)^2\ne0\); this can be done because the difference of the two possible squared sums is \(4d_0d_1\ne0\). All points are fixed, both masks stay bounded and both effective weights tend to zero. Thus \(OS\to1\) and \(\Theta\to2\). Choose \(c\) a sufficiently small positive square at infinity and a square of sufficiently large depth at the finite places. Avoid the finitely many poles and zeros of the two masks in the real neighborhood. The function \(H_o\) is nonconstant; \(\ell=0\) cannot occur at a rational point by 193-adic parity.
* At other fixed odd primes with even \(v_p(F)\), take \(w\) with sufficiently negative even valuation and squareclass \(F\). Then both conic roots exist since both \(G_j\) are squares, and \(v_p(c)\) is even. No smallness of either test is needed there.

Finally \(b=7u/(9s^2)=7c/[9(1+c\Theta)^2]\) is in \((0,1)\), of dyadic class seven and sufficient positive dyadic depth. At every prepared odd negative depth of \(c\) the reciprocal trace is a unit, so \(v_p(b)=-v_p(c)>0\) away from the fixed small places. Any other negative odd depth at a rational prime greater than 7 would require an odd valuation of \(w\) or \(w-1\); the two conic equations then put it in the support of the squareclass of \(F\) or a selected list. At positive odd depth both effective weights have odd valuation and the residue argument makes the reciprocal trace integral, so \(1+c\Theta\) is a unit. At even depths away from 7, the valuation of \(b\) is even. The prepared 7-adic box gives positive valuation there. Consequently the reduced denominator of \(b\) is a square and the [native realization and dense-open lift](../../papers/pole_parameters/projective_native_20261206/README.md) supply rational witnesses. The input \(X=0\), arbitrarily large integral inputs and both signs of \(X\) all follow this same construction.

## Reproduction

Run `python3 -B computation/one_conic_quartic_20261206/build.py` and `python3 -B computation/one_conic_quartic_20261206/check.py` from the repository root. All unchanged point and ordinary rows use the predecessor's nonzero-weight diagonal scaling with \(c_o\) substituted for its ordinary weight. The two raw field quotients and the aggregate use variables with scaling exponent zero. The coefficient table retains one scalar trace, one quadratic-field norm and one seven-coordinate projective native surface.
