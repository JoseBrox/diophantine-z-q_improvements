# A 94-variable sextic from the 129-variable one-conic family

Fix a sufficiently large positive even integer \(N\), and set \(C=193^N\). The sum of the squares of the 87 rows in the [coefficient table](system.json) has integer coefficients, total degree six, and 94 rational variables including the input. Its rational-zero projection is \(\mathbb Z\). The threshold remains ineffective. The member at \(N=20\) is a coefficient fixture only.

The arithmetic inputs are exactly those of the [129-variable source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206/README.md) and its predecessors. The argument below proves the comparison with that family, including the affine boundary. No strengthening of its modular estimates, elliptic arithmetic, prime-pattern theorem or native-pole input is used.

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

Use the linear expression \(s\) from the reciprocal row below, put \(D_p=7u/9\), and use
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
There is no division by \(s_n\) in this row. In arbitrary solutions the ordinary field factors have the same polynomial form with the stored \(H_*\) entry, for which the valuation-class comparison permits any value including zero. That comparison first uses only the even valuations of finite nonzero elliptic abscissae and the distinct weight classes. It makes each inverse factor integral at the odd weight places, with each unit reducing to one. In particular at 193 the common field product cannot vanish and its norm is nonzero. The trace equation and pole inequality thus imply the source successful-slot bounds at all consumed primes. At any consumed ordinary prime the successful slot forces strictly positive valuation of all reciprocal abscissae. There \(s_n,s_t,s_z\) have negative valuation, and the displayed equation and retained \(L\) equation give the full ordinary identity, including \(G_*=4S^2/s_n\). If there is no such prime, both ordinary radicals are one. The two slope heights are then bounded and the source 193 lower bound on \(|z|\) contradicts the aggregate height inequality for sufficiently large \(N\). This handles the possible zero slope without an implicit inverse guard.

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
In the intermediate coordinates \(a_n=c\,nF,\ b_n=nG,\ a_z=y\,zF,\ b_z=zG\). The two entries \(nG,zF\) occur outside these secants only as \(R_2=\overline{nG}+zF\). Keep this single field entry and impose
\[
 yR_2=y\overline{B_n}-\overline{nF}+B_z-zG .
\]
Replace \(nG=B_n-c\,nF\) and \(y\,zF=B_z-zG\) in the two secants. Write \(q_i=h_i+s_i+t_i'\). The difference equation \(a_iq_i=b_i h_i\) is cubic for each. The two unit equations become
\[
 y-nF\,q_n(s_n-t_n')+D\,nF(B_n-c\,nF)=0,\qquad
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

The nine field cubics used in place of these graph equations form the kernel on degree at most three of substitution \((S,T,F_2,B_2)\mapsto(S,T,f^2,b^2)\) followed by reduction modulo the monic leading term \(S^2T^2\) of \(Q\). The [standalone reference check](reference.py) verifies each relation exactly in \(K\). For an explicit certificate of the converse, the space of degree at most six has 210 monomials. The substitution matrix on this space has rank at least 56. The products of the nine cubics by monomials of degree at most three span a space of dimension at least 154. The checker certifies both lower bounds modulo \(1000000007\), sending \(\sqrt2\) to \(2^{(1000000007+1)/4}\) and checking every denominator. Nonzero minors there imply nonzero minors over \(K\). The products lie in the kernel and \(56+154=210\), so they span it. In particular \(Q,F_2-f^2,B_2-b^2\) belong to their span. This is an equality of zero loci over the entire affine chart.

Use \(X_H\) directly in the \(Z\) quotient. In the scalar short row the term becomes \(c_sF_2\). In the ordinary rows set \(M_1=H1P=yH^2+E_2^2,\ M_2=H2M=yR_2^2-\mathrm{inputerror}^2\) in the intermediate scaling. The two modified rows are
\[
 yVG1-y^3-M_1^2+2M_1E_2^2-y\overline{zG}^2-c\overline{B_2}^2=0,
\]
\[
 yVG2-y^3-M_2^2-2M_2\mathrm{inputerror}^2-y(tF)^2-cF_2^2=0.
\]
These follow by multiplying the previous two equations by \(y\) and reducing \(yH^2=M_1-E_2^2,\ yR_2^2=M_2+\mathrm{inputerror}^2\). The operation is invertible since \(cy=1\).

## Reciprocal trace without a separate scalar coordinate

The ordinary product \(O\) is stored as \(W=x_{150}+\sqrt2 x_{151}=y^2O\). In place of the old scalar short entry and \(\Psi\), keep the full scalar factor \(S_*\) and the inverse product \(I\) in \(K\). Use
\[
 S_*=1+c_s\big((c_sT_{\rm quot})^2+Z^2\big)+c_s^2 F_2,\qquad
 I S_* W=y^2 .
\]
Here \(c_sT_{\rm quot}\) and \(Z\) are the existing field coordinates Tscaled and Zratio. Both equations are cubic. Since \(y\ne0\), these equations enforce nonzero product and \(I=1/(OS_*)\). Set \(s=u+2\operatorname{Re}(I)\) directly in the five-coordinate native pole. This is the same physical receiver. For canonical witnesses the product is nonzero already by the 193 comparison, so the new inverse always exists.

## Projection and count

The source proof now applies at every scalar and ordinary prime, including overlaps. The physical common product is unchanged, and the strict pole inequality holds on every affine fiber. At 193 the reference is an actual point of the displayed curve. The nonzero \(x(H)\) secures the source quotient guards. The same scalar comparison yields \(0\ne z,\ 193^{N+1}M\mid z\) and \(t/z\equiv1\) at the scalar primes. The ordinary comparison gives \(M_j^4\mid\Delta\) and \(M_j^2\mid\operatorname{num}(\gamma-n)\). Exact contacts have \(M_j=1\). With the same shift and radicals, the source height and Pell contradictions force \(\gamma=n\) for every sufficiently large fixed even \(N\), hence rational input integrality. Conversely each integer has the source canonical lifts. All substitutions above apply to them, and the prepared native witness supplies the five final entries.

The reductions from 129 use four coordinates for the direct substitutions of \(Y^2,w^2,\mathrm{Nm}(\Psi),y^2\), two for the contact partials, one each for \(J,c_s^{-1}\), two for the native pole, six for secant \(d\)'s, four for \(p_T,p_Z\), six for the three product sum substitutions, two for the intermediate product, two for \(gS\), two net for \(R_2\), two net for the projected reference, and one for the trace. The total is \(129-35=94\). There are 87 rational rows. Clearing fixed denominators row by row and summing their squares gives a single integer polynomial. Input substitution alone gives a row with a nonzero cubic term in \(x_{37}\), independent of \(C\). The sum of squares of the leading cubic forms cannot vanish identically over the reals, so degree six holds for every specialization.

## Coefficients and review

The term lists use one-based coordinate indices. Read a term of parameter power \(k\), signed coefficient \(a\), and index list \(I\) as \(a C^k \prod_{i\in I}x_i\), with repetitions and empty products allowed. The projected reference uses [nine fixed changes of basis](basis.json), each a rational nonsingular two by two matrix acting on the two primitive component equations of one cubic. The lead obtained the matrices by finding short integral combinations within each pair. The checker verifies invertibility and integrality directly. This reduces the largest coefficient of a reference row from 335 bits to at most 71 bits. Parameter powers still dominate the expanded fixture. No numerical threshold is inferred from its coefficients.

The lead developed the Laurent rescaling, checked the local pole and contact arguments and reviewed the projected reference proof. The Astra 6.3 carrier agent developed the common reciprocal, shared secant, four-entry reference and remaining substitutions. A separate verifier checked the transformations and the degree-six kernel ranks at two further split primes, 1009 and 12289. The [independent expansion](replay.py) compares both sextic tables against every coefficient of their expanded texts and makes 35 modular checks on each. These are checks of the reductions. The elliptic group and formal comparisons, modular estimates, trace height theorem, ordered prime supply and final arithmetic realization are inherited as in the pinned source. No new abc, OM or WM assumption is made.

## Reproduction

Run the following inside this folder.

~~~sh
python3 -B reference.py
python3 -B build.py
python3 -B replay.py
~~~

The [generator](build.py) checks the SHA-256 of the [pinned 129-variable table](parent-system.json), builds the cubic equations, verifies the reference rank certificate and compares all three emitted artifacts byte for byte. It accepts the optional flag --refresh to regenerate them. The [fixture census](census.json) at \(N=20\) records 5,059 monomials, maximum coefficient size 646 bits and 226,145 bytes in the [decimal expansion](expanded-fixture.txt). The arithmetic assertion concerns sufficiently large fixed even \(N\).
