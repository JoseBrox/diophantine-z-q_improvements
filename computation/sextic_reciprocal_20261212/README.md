# A 93-variable sextic from the 129-variable one-conic family

Fix a sufficiently large positive even integer \(N\), and set \(C=193^N\). The sum of the squares of the 86 rows in the [coefficient table](system.json) has integer coefficients, total degree six, and 93 rational variables including the input. Its rational-zero projection is \(\mathbb Z\). The threshold remains ineffective. The member at \(N=20\) is a coefficient fixture only.

The arithmetic inputs are exactly those of the [129-variable source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206/README.md) and its predecessors. The argument below proves the comparison with that family, including the affine boundary. No strengthening of its modular estimates, elliptic arithmetic, prime-pattern theorem or native-pole input is used.

For fixed coefficients see the [98-coordinate construction](specified.md) and its [expanded polynomial](expanded-specified.txt). Both versions remove two coordinates of a squared reciprocal and introduce one scalar correction. An odd valuation prevents the corrected factor from having a large positive valuation, even when two summands in the original test cancel. The linear changes and the first reference certificate are shared with the [94-variable construction](../sextic_family94_20261212/README.md).

## Scalar substitutions and the contact equations

Follow the source notation \(F,J=1/F,A,t_0,t_1,w,d_0,d_1,H_o,\ell,u,c_o,c_s\), where \(u\) is the inverse raw weight. In the coefficient table the ordinary weight is \(c=x_{155}=c_o\), with \(y=x_{156}=1/c\). Keep \(x_{37}=X^2\). Substitute the definition of \(Y^2\) into \(F\), which is now cubic. For rational inputs \(F>0\) and its 193-valuation is odd by the source. Store \(A'=A+1/F\) under the label \(A\). Replace the defining equation by its product with \(F\), giving
\[
  2F A'-F\sum_i \operatorname{Re}(h_i(h_i+s_i+t_i'))-2=0.
\]
Here \(\operatorname{Re}(a+b\sqrt2)=a\) and the primed \(t_i'\) are the second slopes of the secant charts. The aggregate equation is \(6(A'+F)^2+F(t_1-t_0+17)=0\). Multiply both input-error rows by \(F\), substitute \(J=1/F\) throughout, and replace the stored square of \(w\) by \(w^2\).

Let \(a=25/16,\ b_0=9/16\). Keep \((w-b_0)H_o=Fw(w-1)\) and replace the second common-weight equation by
\[
 u\left[H_o(w-b_0)+F((1-2a)w+a^2)\right]=H_o.
\]
Using the first equation gives \(Fu(w-a)^2=H_o\), exactly the original equation after multiplication by \(F\). The first equation excludes \(w=b_0\). If \(u=0\) then \(H_o=0\), contradicting \(uc_o=(1-H_o)^2\). If \(w=a\), then \(H_o=0\) contradicts the first equation. If \(w=0\) or \(1\), then \(H_o=0\) forces \(u=0\). Thus every denominator is secured. The equation \(F(1-\ell)=(d_0+d_1)^2\) and 193-valuation parity imply \(\ell\ne0\). Hence \(u c_s=\ell^2\) forces \(c_s\ne0\), so multiply the two product rows by \(c_s\) and delete its inverse.

For each \(j=0,1\) store \(h'_j=625F t_j^2\) and impose
\[
 (w-j)d_j^2=(h'_j-625F)(h'_j-576F)(h'_j-1521F).
\]
The source equations imply these on every fiber. For \(d_j\ne0\) the deleted partial is \((h'_j-576F)(h'_j-1521F)/d_j\). For \(d_j=0,\ h'_j\ne625F\) it can be set to zero. The only extra possibility has \(d_j=0,\ t_j=\pm1\), an exact contact.

Here is why these extra points preserve the source argument. Assign the corresponding radical \(M_j=1\) and use the bounded height of that slope, just as for each other exact contact. At 193 and the consumed odd primes the positions are integral and distinct. If \(v_p(F)\) is odd and \(t_1-t_0\) is integral then \(t_1-t_0\equiv-17\bmod p\) by the aggregate equation. The source exclusion of the divisors of \(425+b-b'\) ensures both slopes cannot be integral contacts modulo \(p\). If either slope has a denominator, the six-factor product of that slope is nonzero of even valuation. In either case at least one product is nonzero of even valuation, forcing \(v_p(w-j)\) odd for that list and hence \(v_p(u)>0\) odd. At even \(v_p(F)\) a consumed ordinary prime comes from a nonzero product of odd valuation and gives the same conclusion. For odd \(v_p(F)\) at an ordinary contact, the active list has a nonzero product of odd valuation, and the other list has a nonzero product of even valuation. The source overlap argument therefore applies without change. No further use of either partial is made. All canonical lifts avoid exact contacts.

## Five coordinates for the native pole

For the physical receiver \(s\) from the reciprocal row below, let \(D_p=7u/9\) and impose
\[
 VW=s^2-D_p,\qquad U^2-V^2=D_p p'^2,\qquad U^2-W^2=D_p q'^2.
\]
At a prime with \(v(D_p)\) odd, if \(2v(s)>v(D_p)\) then \(VW\ne0\) has odd valuation. In each difference of squares, unequal valuations would give a finite even valuation, impossible. Therefore \(v(U)=v(V)=v(W)\), a contradiction. Equality \(2v(s)=v(D_p)\) is also impossible. This proves the required strict inequality at every prime, including 2, even if \(s=0\) or a square root vanishes.

For a prepared witness, the [native-pole source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/pole_parameters/projective_native_20261206/README.md) supplies \(e,\alpha,\beta,p,q\) with
\[
 e^2+b p^2=1,\quad \alpha\beta=e(1-b),\quad
 \alpha^2-\beta^2=b q^2,\qquad b=D_p/s^2.
\]
Here \(s\ne0\) and \(b\in7\mathbb Q_2^{\times 2}\) ensure \(e\ne0\). Set
\[
 U=s\alpha/e,\quad V=s\alpha,\quad W=s\beta/e,\quad
 p'=\alpha p/e,\quad q'=q/e.
\]
This gives all three equations, including when a root is zero. Only the local inequality is needed on arbitrary rational solutions.

## Ordinary products and secants

Work in \(K=\mathbb Q(\sqrt2)\). Write \(D=11-6\sqrt2\), and retain the secant labels \(i=n,t,z\) of the source. The label \(t\) refers to the difference point with index \(m\). All pair multiplications mean multiplication in \(K\), and a bar denotes its nontrivial automorphism.

Use the source graph rows to substitute the square \(x_{157}=y^2\), the ordinary norm, both field abscissae \(p_T,p_Z\), and the two components of each \(H0P,H1M,H2P\) using the respective sum rows. Substitute \(d_i=yG_i h_i\) for \(i=n,t\) in source coordinates and \(d_z=G_z h_z\), keeping the remaining difference rows. Delete the intermediate field product by substituting \(mmVG0VG1=c^2 VG0 VG1\) in source coordinates. Each uses only the guard \(cy=1\).

Write \(S\) for the reference slope and \(L\) for the remaining ordinary comparison. Delete \(G_*=gS\) by substituting its defining product \(s_nG_*=4S^2\) after multiplication by \(s_n\). In physical coordinates this gives
\[
 s_n(H_*-L^2+s_z^2-4S^2)+16S^2L=0.
\]
There is no division by \(s_n\) in this row. The valuation argument below allows any stored \(H_*\) entry, including zero, before a successful slot is obtained. At any consumed ordinary prime the successful slot forces strictly positive valuation of all reciprocal abscissae. There \(s_n,s_t,s_z\) have negative valuation, and the displayed equation and retained \(L\) equation give the full ordinary identity, including \(G_*=4S^2/s_n\). If there is no such prime, both ordinary radicals are one. The two slope heights are then bounded and the source 193 lower bound on \(|z|\) contradicts the aggregate height inequality for sufficiently large \(N\). This handles the possible zero slope without an implicit inverse guard.

For clarity, the following diagonal change describes the intermediate table before the last reference projection. For each of
\[
 x_{19},x_{20},x_{50},x_{51}, E_0,E_1,E_2,H,\mathrm{exsq0},
 \mathrm{inputerror}, nG,tF,tG,zF,zG
\]
set the old coordinate equal to \(y\) times the new one. Set the old \(VG0\) equal to \(y^2\) times the new one, leaving the other coordinates unchanged. Both components use the same weight. In each resulting row multiply by an integral power of \(y\) and replace \(y^{-1}\) by \(c\). Each monomial of other degree \(d\) and net exponent \(j\) in \(y\) then costs \(d+|j|\) degrees. The generator chooses the power closest to zero in the intersection of the intervals imposing \(d+|j|\le3\). The row \(cy=1\) itself stays in the system. The change is reversible on the entire guarded locus.

The physical secant reciprocals \(a_i,b_i\) have sum
\[
 B_i=\big[h_i(s_i-t_i')-(t_i')^2\big]/D .
\]
For the first secant rescale \(nF\) once more so that \(a_n=y\,nF\). Keep \(b_n=nG,\ a_z=y\,zF,\ b_z=zG\). The two entries \(nG,zF\) occur outside these secants only as \(R_2=\overline{nG}+zF\). Keep this single field entry and impose
\[
 yR_2=y\overline{B_n}-y^2\overline{nF}+B_z-zG .
\]
Replace \(nG=B_n-y\,nF\) and \(y\,zF=B_z-zG\) in the two secants. Write \(q_i=h_i+s_i+t_i'\). The difference equation \(a_iq_i=b_i h_i\) is cubic for each. The two unit equations become
\[
 c-nF\,q_n(s_n-t_n')+D\,nF(B_n-y\,nF)=0,\qquad
 1-zG\,h_z(s_z-t_z')+D\,zG(B_z-zG)=0 .
\]
These are cubic and retain the original equations even where \(h_i\) or \(q_i\) vanishes.

## A four-entry translated reference

Write \(P=2(1+\sqrt2,2\sqrt2)=(u_0,r u_0)\) on \(E:Y^2=X^3-DX\). Both \(u_0,r\) are nonzero and \(r^2=u_0-D/u_0\). The reference chart keeps the slopes \(S,T\) of \(H,H-P\) and the two unscaled squares \(F_2=1/x(H)^2,\ B_2=1/x(H-P)^2\). Define
\[
 Q=(2u_0+ST)^2-r^2((S+T)^2+4u_0),\qquad
 X_H=\frac{-S^2T+rS^2+(r^2-2u_0)S+r^2 T}{2r},
\]
\[
 f=\frac{X_H-S^2}{D},\qquad b=f(-T,-S).
\]
The graph \(Q=0,\ F_2=f^2,\ B_2=b^2\) gives the desired chart. Indeed let
\[
 m=(2u_0+ST-rS+rT)/(2r),\qquad x=(m-T)(m-r),\quad z=(m+S)(m-r).
\]
Then \((m+S)(m-T)=u_0,\ x+z+u_0=m^2,\ xzu_0=u_0^2(m-r)^2\). In particular \(m=r\) would give \(u_0=r^2\), impossible. Both abscissae are nonzero. The line \(Y=m(X-u_0)+r u_0\) intersects \(E\) at \((x,-Sx),(z,Tz),P\), counting multiplicity. Indeed the monic intersection cubic has the displayed root sum and product and the nonzero root \(u_0\), which uniquely determine the last coefficient. Thus \(H=(x,Sx)\) and \(H-P=(z,Tz)\). Expanding \(x\) using \((m+S)(m-T)=u_0\) gives \(x=X_H\) and \(z=X_H(-T,-S)\). The curve equation gives the asserted reciprocals. Conversely the line through \(-H,H-P,P\) on the source chart is finite, including tangent cases. Its product and slope relations give the same identities, hence \(Q=0\). In particular every canonical reference in the source lies in this chart. No exceptional strata of the older reference equations are needed.

The nine field cubics used in place of these graph equations form the kernel on degree at most three of substitution \((S,T,F_2,B_2)\mapsto(S,T,f^2,b^2)\) followed by reduction modulo the monic leading term \(S^2T^2\) of \(Q\). The [standalone reference check](../sextic_family94_20261212/reference.py) verifies each relation exactly in \(K\). For an explicit certificate of the converse, the space of degree at most six has 210 monomials. The substitution matrix on this space has rank at least 56. The products of the nine cubics by monomials of degree at most three span a space of dimension at least 154. The checker certifies both lower bounds modulo \(1000000007\), sending \(\sqrt2\) to \(2^{(1000000007+1)/4}\) and checking every denominator. Nonzero minors there imply nonzero minors over \(K\). The products lie in the kernel and \(56+154=210\), so they span it. In particular \(Q,F_2-f^2,B_2-b^2\) belong to their span. This is an equality of zero loci over the entire affine chart.

Use \(X_H\) directly in the \(Z\) quotient. In the scalar short row the term becomes \(c_sF_2\). In the ordinary rows set \(M_1=H1P=yH^2+E_2^2,\ M_2=H2M=yR_2^2-\mathrm{inputerror}^2\) in the intermediate scaling. The two modified rows are
\[
 yVG1-y^3-M_1^2+2M_1E_2^2-y\overline{zG}^2-c\overline{B_2}^2=0,
\]
\[
 yVG2-y^3-M_2^2-2M_2\mathrm{inputerror}^2-y(tF)^2-cF_2^2=0.
\]
These follow by multiplying the previous two equations by \(y\) and reducing \(yH^2=M_1-E_2^2,\ yR_2^2=M_2+\mathrm{inputerror}^2\). The operation is invertible since \(cy=1\).

## The modified first factor and the reciprocal trace

Let \(E_i^{\rm ph}\) denote a physical cleared comparison, before scaling by \(c\), and use \(a_i,b_i\) for the two physical reciprocal abscissae of the secant \(i\). Write \(V_1,V_2\) for the source physical second and third ordinary factors, so that \(VG1=y^2 V_1,\ VG2=y^2 V_2\). Replace the first by
\[
 V_0=1+c^5(E_0^{\rm ph})^4-c^7(E_1^{\rm ph})^4+
                   c^2\overline{b_t}^{\,2}+c^4a_n^2,\qquad
 \widetilde V_0=V_0+\frac{u}{V_0}.
\]
Thus \(VG0=V_0\). The term \(c^4a_n^2\), after multiplication by \(y^2\), equals \(nF^2\) in the final secant scaling, so the two entries of exsq0 disappear. The last summand of \(V_0\) can now have the same valuation as 1. The second expression controls exactly this possibility.

Write \(V_0=\alpha+\beta\sqrt2\), \(k=2\alpha\), and introduce one rational coordinate \(q_*\) with
\[
 k q_*=u-\operatorname{Nm}(V_0).
\]
Since \(v_{193}(u)\) is odd, \(\alpha=0\) would force \(u=-2\beta^2\), impossible also when \(\beta=0\). Hence \(V_0\ne0\) and \(V_0^2+u=k(V_0+q_*)\) by the field quadratic identity. With \(W=x_{150}+\sqrt2 x_{151}\), impose
\[
 y^2 W=(V_0+q_*)VG1\,VG2,\qquad
 S_*=1+c_s\big((c_sT_{\rm quot})^2+Z^2\big)+c_s^2 F_2,\qquad
 I S_* W=y^2 V_0.
\]
Here \(c_sT_{\rm quot}\) and \(Z\) are the existing field coordinates Tscaled and Zratio. These are cubic equations. They force every factor of the new product \(P_*=\widetilde V_0 V_1 V_2 S_*\) to be nonzero and \(I=k/P_*\). The physical trace receiver is
\[
 s=u+\operatorname{Tr}(1/P_*),\qquad s'=ks=k u+2\operatorname{Re}(I).
\]
To use this quadratic expression with no new coordinate, the five stored native entries are \(U'=kU-s',\ V'=kV-s',\ W'=kW_{\rm pole}-s',\ p''=kp',\ q''=kq'\). The resulting equations are
\[
 V'W'+s'(V'+W')+D_p k^2=0,\qquad
 (U'-V')(U'+V'+2s')=D_p(p'')^2,\qquad
 (U'-W')(U'+W'+2s')=D_p(q'')^2 .
\]
They have degree at most three and are reversible since \(k\ne0\).

### Arbitrary rational points

Let \(v(u)=\delta>0\) be odd at a consumed prime, including the scalar anchor. In either slot,
\[
 v(\widetilde V_0)=\min\{v(V_0),\,\delta-v(V_0)\}\le\delta/2.
\]
The two arguments are unequal because the field is unramified there. The other three factors have nonpositive valuation. Indeed \(v(c),v(c_s)\) are odd, and their nonconstant terms occupy the same separated valuation classes as in the source. This step uses no identity for \(H_*\). The native inequality \(2v(s)<\delta\) implies a slot with \(v(P_*)>-\delta/2\). In this slot \(v(\widetilde V_0)>-\delta/2\), hence \(v(V_0)>-\delta/2\). Each of \(V_1,V_2,S_*\) has valuation strictly greater than \(-\delta\).

For an ordinary prime let \(v(c)=-e\) with \(e\ge\delta\). In \(V_0\) the terms after 1 have valuation classes \(-e,-3e,-2e,0\bmod4\). The only possible minimum tie occurs at valuation zero. Thus every term has valuation greater than \(-\delta/2\), also when the sum has positive valuation. This gives
\[
 v(E_0^{\rm ph})>9e/8,\quad v(E_1^{\rm ph})>13e/8,\quad
 v(\overline{b_t})>3e/4,\quad v(a_n)>7e/4.
\]
For \(V_1,V_2\) all terms have valuation greater than \(-e\), by their original valuation classes. The entries of weight \(c^5,c^7\) give \(v(H_*)>e,\ v(E_2^{\rm ph}),v(N_{\rm in})>3e/2\). The reciprocal-square and reciprocal-fourth terms give valuations \(>e/2\) and \(>3e/4\) for their respective abscissa reciprocals. The remaining term gives \(v(\overline{b_n}+c a_z)>0\). Its two summands have opposite valuation parity when nonzero, forcing \(v(\overline{b_n})>0,\ v(a_z)>e\). Hence all reciprocal tests succeed and the five cleared comparisons have valuation at least two. This is precisely enough for the source reconstruction modulo the fourth power for \(\Delta\) and modulo the square for the input discrepancy.

At a scalar prime write \(v(c_s)=-e_s\), \(e_s\ge\delta\). The three nonconstant terms of \(S_*\) have valuation greater than \(-\delta\). Thus
\[
 v(f)>e_s-\delta/2>0,\qquad
 v(Z)>(e_s-\delta)/2\ge0,\qquad
 v(T_{\rm quot})>(3e_s-\delta)/2\ge e_s .
\]
These strict bounds suffice for the same index comparison. In particular \(Z=C^{-2}x(H)/x(Q_z)\) has positive valuation, giving the factor \(193^{N+1}\) in \(z\). The formal \(Q_z\) is nontorsion at 193. This reasoning applies at overlaps as well.

### Canonical integer choices and all other places

The source fixes the ordinary primes and the reference neighborhoods before choosing the common conic. At a selected ordinary prime prescribe the leading unit of \(c\) in advance by the source local conic target. In detail, the signs of the local roots with \(d_0+d_1=\sqrt F\) may be fixed first, with both roots units and the active \(w-j\) of depth one. The neighborhoods keep the leading unit fixed since \(v(H_o)>0\) there. This uses only the fixed input, slopes and list values. The prime supplier may avoid the fixed numerator and denominator of \(x(P)\), where \(P\) is the translating reference point.

In the intended slot write \(d\ge1\) for the synchronized reference depth. At \(v(c)=-1\) all the original error terms and the \(c^2\) term of \(V_0\) have positive valuation. The new \(c^4a_n^2\) term has valuation \(4d-4\). If \(d>1\) the factor is a unit. When \(d=1\), use the available reference CRT to make the factor a unit as follows. In \(H=[h]P\) the reference and the opposite translate impose divisibilities of \(h,h-1\) by the two reduction orders. These orders and every selected reduction order are prime to the selected prime, by the source interval and full two-torsion argument. Both base formal depths are one in this case. Keeping \(h\) and \(h-1\) units preserves depth one. At the primary slot \(U_n=[n/4]H\) with \(n/4\) a unit, so the leading coefficient of \(a_n\) is a fixed nonzero constant times \(h^2\) by the formal parameter expansion. Consequently the residue of \(V_0\) is \(1+\lambda h^4\) for a fixed nonzero \(\lambda\). Excluding at most four further residues is possible since the selected primes are large. These choices are simultaneous by CRT and preserve all previous disks. They retain the source equal-depth bounds.

The good slot now has \(v(\widetilde V_0)=0\), since \(v(u)=1\). The other factors are units there. In the opposite slot \(H\) reduces to \(P\), so \(f\) is a unit. Its \(c^4 f^4\) term forces \(v(V_2)\le-4\). In this slot \(v(\widetilde V_0)\le1/2\) and the other factors have nonpositive valuation. Thus the opposite inverse product reduces to zero and the trace is a unit. At prepared scalar primes the source makes \(c\) arbitrarily small and \(v(u)>0\). Then \(V_0\to1\), \(\widetilde V_0\equiv1\), and all other factors reduce to one in both slots. The trace reduces to two at these odd primes.

At the real place and \(2,3,5,7\) the raw weight \(1/u\) is a sufficiently small nonzero square, positive at infinity. The two effective weights tend to zero in the source boxes. Thus \(V_0\to1\), \(\widetilde V_0/u\to1\), and \(V_1,V_2,S_*\to1\). Consequently \(s/u\to1\). The pole argument is \(7/(9u(s/u)^2)\), which lies in \((0,1)\) at the real place, has dyadic class seven and arbitrarily high positive dyadic depth, and can be made of positive depth at 7. These open boxes also ensure \(k\ne0\) and the required nonzero factors.

No other negative odd valuation of the raw weight is possible by the source conic argument. At a positive odd valuation of \(1/u\), one has \(v(u)<0\) odd and \(v(\widetilde V_0)\le v(u)/2<0\), while the other factors still have nonpositive valuation. Hence \(s/u\) is a unit. At even valuations away from 7 the pole valuation is even. This proves the square reduced denominator and the remaining conditions for the prepared native lift.

## Projection and count

The source proof now applies at every scalar and ordinary prime, including overlaps. The strict pole inequality holds on every affine fiber of the modified product. At 193 the reference is an actual point of the displayed curve. The nonzero \(x(H)\) secures the source quotient guards. The same scalar comparison yields \(0\ne z,\ 193^{N+1}M\mid z\) and \(t/z\equiv1\) at the scalar primes. The ordinary comparison gives \(M_j^4\mid\Delta\) and \(M_j^2\mid\operatorname{num}(\gamma-n)\). Exact contacts have \(M_j=1\). With the same shift and radicals, the source height and Pell contradictions force \(\gamma=n\) for every sufficiently large fixed even \(N\), hence rational input integrality. Conversely each integer has the source canonical lifts. All substitutions above apply to them, and the prepared native witness supplies the five final entries.

The reductions from 129 use four coordinates for the direct substitutions of \(Y^2,w^2,\mathrm{Nm}(\Psi),y^2\), two for the contact partials, one each for \(J,c_s^{-1}\), two for the native pole, six for secant \(d\)'s, four for \(p_T,p_Z\), six for the three product sum substitutions, two for the intermediate product, two for \(gS\), two net for \(R_2\), two net for the projected reference, one for the trace and one net for the modified first factor. The total is \(129-36=93\). There are 86 rational rows. Clearing fixed denominators row by row and summing their squares gives a single integer polynomial. Input substitution alone gives a row with a nonzero cubic term in \(x_{37}\), independent of \(C\). The sum of squares of the leading cubic forms cannot vanish identically over the reals, so degree six holds for every specialization.

## Coefficients and review

The term lists use one-based coordinate indices. Read a term of parameter power \(k\), signed coefficient \(a\), and index list \(I\) as \(a C^k \prod_{i\in I}x_i\), with repetitions and empty products allowed. The projected reference uses [nine fixed changes of basis](../sextic_family94_20261212/basis.json), each a rational nonsingular two by two matrix acting on the two primitive component equations of one cubic. The lead obtained the matrices by finding short integral combinations within each pair. The checker verifies invertibility and integrality directly. This reduces the largest coefficient of a reference row from 335 bits to at most 71 bits. Parameter powers still dominate the expanded fixture. No numerical threshold is inferred from its coefficients.

The lead developed the Laurent rescaling, checked the local pole and contact arguments and reviewed the projected reference proof. The Astra 6.3 carrier agent developed the common reciprocal, modified first factor, shared secant, four-entry reference and remaining substitutions. A separate verifier checked the transformations and the degree-six kernel ranks at two further split primes, 1009 and 12289. The [independent expansion](replay.py) compares both sextic tables against every coefficient of their expanded texts and makes 35 modular checks on each. These are checks of the reductions. The elliptic group and formal comparisons, modular estimates, trace height theorem, ordered prime supply and final arithmetic realization are inherited as in the pinned source. No new abc, OM or WM assumption is made.

## Reproduction

Run the following inside this folder.

~~~sh
python3 -B ../sextic_family94_20261212/reference.py
python3 -B build93.py
python3 -B build98.py
python3 -B replay.py
python3 -B check.py
~~~

The [generator](build93.py) checks the SHA-256 of the [pinned 129-variable table](../sextic_family94_20261212/parent-system.json), builds the cubic equations, verifies the reference rank certificate and compares all three emitted artifacts byte for byte. It accepts the optional flag --refresh to regenerate them. The [fixture census](census.json) at \(N=20\) records 5,123 monomials, maximum coefficient size 646 bits and 228,159 bytes in the [decimal expansion](expanded-fixture.txt). The arithmetic assertion concerns sufficiently large fixed even \(N\).
