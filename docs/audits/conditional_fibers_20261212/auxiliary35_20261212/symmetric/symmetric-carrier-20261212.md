# The symmetric moving chord and the direct trace

12 December 2026. An alternative chart at 36 coordinates conditional on
the same hypotheses as Plane 36. This is a carrier and gate for
further compression. It exposes **both** moving abscissae in the
original twenty carrier coordinates. The changes from Plane 36 in the
height proof are given explicitly below. In this note "Plane 36"
means `papers/conditional_few_variables/plane36_20261212/` and
"Smooth 38" its sibling `smooth_trace38_20261212/`. The two-sided
gate below adapts the carrier agent's AP=1 construction to the
five-line plane, with a second moving abscissa, a different source,
a variable matrix diagonal, a different fifth selected prime and a
large-prime correction.

## 1. Literal rows

Use the field, isogeny and group calculation of Smooth 38 §1, namely
\[
 K=\mathbf Q(\rho),\quad \rho^2=2,\quad d_0=3-\rho,
 \quad D=-4d_0^2,\quad E_1:y^2=x^3-Dx,
\]
\[
 R_1=(a_0,a_0 b_0),\quad a_0=24-16\rho,\quad
 b_0=-2+7\rho/2,\qquad E_1(K)=\mathbf Z R_1\oplus\{O,T_0\},
 \quad T_0=(0,0).
\]
The coordinates are the input X, the rational \(X_2\), and the nine
field coordinates \(x_0,x_1,W,a,b,r_s,\ell,h,q\), each given by two
rational entries. Impose
\[
\begin{split}
 X_2&=X^2,\quad x_0+x_1=W^2-a_0,\quad x_0x_1=a_0(W+b_0)^2,\\
 b&=a r_s,\quad a^2-b r_s=D X_2^2,\\
 h+q&=\ell^2-a,\quad hq=a(h+q+a)+2b\ell+b r_s.
\end{split}                                                     \tag{1}
\]
Use the affine source
\[
                     F=57w\Lambda\operatorname{Tr}(a/d_0).
\]
Use the three contact coordinates \(M,T_c,A\) and the two rows
\[
 L T_c=\ell_1\ell_2,\qquad M A=\kappa_A\Lambda^{-1001}T_c(T_c+J_c).
\]
These are the Plane 36 forms with scale included on the right, with
\(N=F,G=1\). Thus
\[
 A=\kappa_A\Lambda^{-1001}\frac{\prod_{i=1}^4\ell_i}{L^2M}.
\]
In this note B is the **old auxiliary line S** of Plane 36. Namely
\[
                        B=\kappa_L L+\lambda_M M .
\]
Take a rational \(0<c<1/100\) with \(v_2(c),v_7(c)\ge12\).
The second determinant parameter is now \(cB\).
The six rational gate variables are \(P,U,R,V,G_g,Y\).
Use the affine abbreviations
\[
\begin{split}
 T&=A+P,\qquad J=\operatorname{Tr}(\eta(\ell-W)),\qquad
 K_c=\operatorname{Tr}(\kappa_1(\ell-W)),\\
 \Delta&=\operatorname{Tr}(\nu^2x_0-\mu^2x_1),\qquad
 E=T+\operatorname{Tr}(\gamma(\nu^2x_0-\mu^2x_1)),\\
 \alpha&=1/d_0,\qquad \beta=7/d_0,\\
 C&=\operatorname{Tr}\big(\alpha(h-x_0)+\beta(q-x_1)
                +\xi\nu^2x_0-\bar\xi\mu^2x_1\big).
\end{split}
\]
Impose
\[
\begin{split}
 AP&=c^2B^2,\qquad UE=(J+T)^2+T\Delta,\\
 R&=C^2+TU-\Lambda^{-2003}B^2,\qquad
 V=K_c^2+(1+U)\Delta+2J+T,\\
 BG_g+AY&=R^2,\qquad PG_g+BY=V^2 .
\end{split}                                                     \tag{2}
\]
The seven rational terminal variables and five equations are those
of Plane 36, with \(A,B,cB\) in place of its \(a,B,S\) respectively.
In full, with \(\mathscr H=(1-c)^2B^2-2RV+G_gY\),
\[
 (p')^2=AP',\quad(q')^2=AQ',\quad U'V'=\mathscr H,\qquad
 (B+P')U'=(B+Q')K',\quad (B-P')V'=(B-Q')K'.
\]
The total count is \(20+3+6+7=36\), with \(13+2+6+5=26\) rational
quadratic residuals. Clear each residual by its least denominator and
sum the squares. Only the first row contains X, and the coefficient of
\(X^4\) is one.

## 2. Carrier and trace geometry

The reference chord gives the two points \(H,H-R_1\) and their
abscissae as usual. If \(X\ne0\), (1) forces \(a\ne0\) and
\(A_*=(a/X^2,b/X^3)=[m]R_1+\tau\), with \(m\ne0\) an integer and
\(\tau=O\) or \(T_0\). Indeed
\[
 b^2=a(a^2-DX^4),\qquad hq=a(\ell+r_s)^2,
\]
\[
 z^3-DX^4 z-(\ell z-a\ell-b)^2=(z-h)(z-q)(z-a).
\]
Thus with \((X^2x,X^3y)=(z,\ell z-a\ell-b)\) the three points in
order are \(U_m,-V_m,-A_*\) on \(E_1\), and \(U_m-V_m=A_*\).
The cubic identity permits repeated roots, and one of h,q may vanish.
The converse uses the chord through the three points, with the
corresponding tangent when needed. Write
\[
 \mathcal A_1=\operatorname{Res}_{K/\mathbf Q} E_1,\qquad
 T_*=t_*(A_*)=\operatorname{Tr}(x(A_*)/d_0),\qquad
 F=57w\Lambda T_*X^2.
\]
The two real abscissae are positive since \(y^2=x(x^2+4d_0^2)\)
and neither abscissa is zero. Every nonzero abscissa on \(E_1(K)\)
is a square in K. Indeed the standard descent with kernel point
\(T_0\) sends this point to the class of \(-D\), which is square,
and \(a_0=(4-2\rho)^2\). Equivalently use the product of the
abscissae on a nonvertical chord and the translation formula
\(x(P+T_0)=4d_0^2/x(P)\).

The surface \(\mathcal A_1\) is isogenous over the rationals to the
simple surface of Smooth 38 and hence is simple over the rationals.
For each fixed torsion translate any infinite subsequence of these
points is Zariski dense by Mordell–Lang and simplicity, just as
for \([2m]R_{\rm ell}\) there. The image of any geometric quotient of
positive dimension is nontorsion in its free part, by density.
With \(D_i^0\) the two geometric identity fibers and
\(\mathcal P=2D_1^0+2D_2^0\), the trace still has
\[
                   \operatorname{div} t_*=Z_1+Z_2-\mathcal P.
\]
For the conjugates \(d_1,d_2\) of \(d_0\) the graphs are
\[
 x_2=-(d_2/d_1)x_1,\qquad y_2=\pm(\sqrt{-7}/d_1)^3 y_1 .
\]
The equations give opposite isomorphisms also for these isogenous
curves. They meet transversely at the four geometric two-torsion
points and carry the same exchange character \(-14\). Their
intersection number is four and each self-intersection is zero.
In particular at good primes with \((-14/p)=-1\) the trace order
is even. This includes all the derangement primes used for even
polynomials in the first-curve sieve.

Let \(S_h=h_{\mathcal P}(A_*)\) and use the simultaneous-pole
radical \(R_{\rm sim}\), trace excess \(E^+\) and reduced boundary
\(Z=Z_1+Z_2\) of Smooth 38 §4, on this surface. Exactly the same
two Vojta calls give, for arbitrarily small positive error,
\[
\begin{split}
 R_{\rm sim}+E^++\log^+(1/T_*)&\le\epsilon S_h+O_\epsilon(1),\\
 h(T_*)&=S_h+O(\epsilon S_h)+O_\epsilon(1),\qquad
 S_h\asymp m^2+O(1),\\
 h_Z(A_*)-N^{(1)}(Z,A_*)&\le\epsilon S_h+O_\epsilon(1).
\end{split}                                                       \tag{3}
\]
Indeed the discrepancy of the blowup of the common identity gives
the pole bound. Reduced-boundary Vojta on the surface, blowing up
the four crossings log crepantly if necessary, bounds the full
trace-zero height minus its truncated count. The archimedean
proximity to zero of the rational trace is bounded by the local
Z height plus a constant because the polar height is bounded
below. It is included in that excess. The upper height of the
trace follows from the pole class. For the lower height, a good
Z hit gives a positive valuation outside simultaneous poles.
The orbit estimate follows from the quadratic canonical height,
unchanged under torsion translation up to bounded height errors.
The use of (3) includes the usual omission of any fixed set of
places in the truncated count.

### Source budget in the five-line argument

Use the notation of Plane 36 mass §§1–3. The only necessary
changes to the elementary budget are the following.

* At infinity the loss in comparing \(2\log^+|X|\) to
  \(\log^+|F|\) is at most \(\log^+(1/T_*)\).
* At \(\Lambda\), a positive \(v_\Lambda T_*\) is even and thus
  at least two. In this case the possible missing one unit of
  \(\log\Lambda\) in the denominator of F is paid by \(E^+\).
  Otherwise the earlier payment holds. Thus for the lost
  denominator radical \(L_X\) of mass §1,
  \[
   2h(X)\le h(F)+L_X+
    {\bf1}_{v_\Lambda X<0}\log\Lambda+
    O(\epsilon S_h)+O_\epsilon(1),\qquad
   L_X+{\bf1}_{v_\Lambda X<0}\log\Lambda\le h(F)+E^++O(1).
  \]
  The remaining deductions including \(S_h\le5h(F)+O(1)\) and
  \(h(X)\le h(F)+O(\epsilon S_h)+O_\epsilon(1)\) are unchanged.
* In the near-equality range \(S_h\le\delta\log D\) the additional
  archimedean bound in (3) gives \(T_*\ge D^{-\delta/10}\) for
  large D on choosing the error sufficiently small. Hence for
  \(X=b'/(\Lambda q')\) the bounds
  \(|b'|\le D^{1/2+3\delta}\) and, when some \(N_j=0\),
  \(|b'|\le D^{6\delta}\) of mass §3 still hold.
  Indeed \(q'\le D^{2\delta},\ |F|\le D^\delta\) give
  \(|b'|^2\ll D^{1+5\delta+\delta/10}\), and (7) of that section
  gives \(|b'|\ll D^{4\delta+\delta/10}\) in the second case.

All proper projections, finite covers, comparison centers on the
graph \(F=57w\Lambda m^2 T_*\), and counts by labels in Plane 36
apply separately for the two fixed torsion translates. In particular
the nonzero difference of the two elliptic numerical classes used on
the moving threefolds persists under finite étale pullback. Every
parity and odd-component argument uses the same reduced trace zero
locus with even polar divisor. The above changes also permit the
trace in the smooth contact argument whenever the replacement gate
uses only the ordinary moving consequences below. Positivity gives
\(F\ge B_0+w\) for the translated smooth source, and the minor
archimedean error is absorbed by (3).

## 3. Ordinary simple contacts

Retain the exclusions of the five-line proof, including simultaneous
poles and input denominators. When \(v_p X=n\ge0\) and F is
integral, a is integral in both slots. A unique pole of the unscaled
abscissa would give the trace order exactly. Therefore b and
\(br_s\) are also integral by (1). We do **not** need integrality
of \(r_s\). At a pole \(v_p\ell=-j_0<0\), in a single slot
\[
             v_p(h+q)=-2j_0,\qquad v_p(hq)\ge-2j_0.
\]
Thus just one of h,q is polar, agreeing with \(\ell^2\) to integral
error, and the other is integral. If \(\ell\) is integral then both
are integral. In the polar case
\[
 \ell=X(y/x)(U_m)+O(p^{j_0})\quad\hbox{or}\quad
 \ell=-X(y/x)(V_m)+O(p^{j_0}),
\]
respectively, by dividing the line ordinate by its abscissa.
The associated point is formal at depth \(n+j_0\).

Use the determinant argument of Plane 36 §2 with \(S=cB\).
At a prime with \(c\) a unit, \(B\ne0\), put
\(b_B=v_p B,e_A=v_p A-b_B\). For odd \(e_A\),
\[
                r:=v_p R>b_B+e_A/4,\qquad
                v:=v_p V>b_B-e_A/4 .                           \tag{4}
\]
The proof there allows \(1\pm c\) nonunits, which will be useful
at 3. At a positive or negative ordinary simple contact,
\(b_B=0,e_A=\pm1\), so \(r,v\ge0\). The extra term in R is integral
and \(v_pT=-1\).

Let d be the largest reference depth. Write \(j,k,u,c_0,\delta,e\)
for the orders of \(J,K_c,U,C,\Delta,E\). Then
\(\delta\ge-2d\), \(e=-1\) when \(d=0\), and for \(d>0\),
\(e\ge-2d\) with equality if \(\delta>-2d\). For the last
assertion the two extremal leading residues in \(\Delta\) cancel,
so their nonrational weighting by \(\gamma\) prevents cancellation.
From R either \(c_0\ge0,u\ge1\), or
\(c_0<0,u=2c_0+1<0\).

If \(d=0\) in the first case, \(v_p(UE)\ge0\) forces \(J+T\) to
be integral and \(\delta\ge1\) by parity. The odd term \(-T\)
then survives against \(K_c^2\) in V, impossible. In the second
case \(v_p(UE)=2c_0\le-2\), hence \(v_p(J+T)=c_0, j\ge c_0\).
All terms of V except \(K_c^2\) have order above \(2c_0\), giving
\(k>c_0\). Necessarily \(j=c_0\). This follows from the T shift if
\(c_0\le-2\), while if \(c_0=-1\) integral J would give integral
moving slopes by independence of the two projections, and integral C.
The two polar moving slopes now have leading vector on the kernel of
\(\operatorname{Tr}\kappa_1\), with both entries nonzero. For either
choice of h,q in each slot the weighted sum of their leading squares
on this vector is nonzero outside fixed support. Indeed \(\alpha,\beta\)
are totally positive and the coefficient vector is defined in the
two real slots of K. Consequently \(c_0=2c_0\), impossible.

If \(d>0,\delta=-2d\), the terms of UE have opposite parities,
with \(u+e\le-1-2d\), so u is negative and odd. Further
\(j\ge\min(-1,\lceil(u-2d)/2\rceil)\). In V the term
\(U\Delta\) of odd order \(u-2d\) is strictly below every term
other than \(K_c^2\), impossible. Thus \(\delta\ge1-2d\),
\(e=-2d\). If u were negative, \(u-2d\) would be odd and below
the lower bound for \(T\Delta\), impossible in UE. We have
\(u\ge1,c_0\ge0,j\ge-d\). Now V gives \(k\ge1-d\), and
\[
                       J^2=U(E+T\Delta)-TV+T K_c^2
\]
gives \(j\ge1-d\). Therefore both slopes agree with W to order
\(1-d\), and the two reference depths are d.

The four possible leading ratios of a slot's C contribution to its
\(\Delta\) contribution, in order
\((H,U_m),(H,V_m),(H-R_1,U_m),(H-R_1,V_m)\), are
\[
             \xi,\qquad\xi-(\alpha-\beta)/\nu^2,
             \qquad \bar\xi-(\alpha-\beta)/\mu^2,
             \qquad \bar\xi .
\]
Choose \(\mu,\nu,\xi\) generically so equality across slots occurs
only between first and last. Since \(c_0\ge0\), these are exactly
the required assignments. With labels for the two reference points
\(b_0',b_0'-1\) and the moving pair \(i,i-m\), division by the
unscaled moving slopes followed by the formal-logarithm comparison
of Plane 36 §3 gives
\[
 X b_0'\equiv i,\qquad X(b_0'-1)\equiv i-m\pmod {p^{n+1}}.
\]
This uses only multiplication by integer labels after clearing
torsion. Thus \(X\equiv m\pmod p\), also for a negative simple
contact on M. The height proof needs only this comparison there.

## 4. Inert-prime exclusion with both abscissae

The following argument is useful when the direct trace has **positive**
order. Then X can have a pole much deeper than half the pole order
of F. Write \(p=3\) or take a good prime \(p\equiv3\pmod8\)
with \((p/7)=1\). In the second case \((7/p)=(-14/p)=-1\).
For every \(P\in E_1(K)\) with nonzero abscissa,
\[
                    v_p t_*(P)=v_p x(P)\in2\mathbf Z.            \tag{5}
\]
For the large primes a leading zero of the weighted trace would make
the leading abscissa a rational multiple of \(\rho d_0\) of
nonsquare norm, contrary to its being square. For 3 one has, in the
basis \(1,\rho\),
\[
 \bar R_1=((0,2),(2,2)),\quad [2]\bar R_1=T_0,\qquad
 (y/x)(\bar R_1)=(1,2),\quad
 3(y/x)([4]R_1)\equiv(2,2)\pmod3.
\]
The last congruence follows by applying the tangent or addition
formula to the given point. The depth of \([4]R_1\) is one.
On the formal subgroup every leading slope is a rational residue
multiple of \((2,2)\) by the formal logarithm. The inverse parameter
\(-y/x\) has the inverse leading term of the logarithm, and clearing
torsion and a common reduction order makes each logarithm a rational
multiple of the fixed one. At depth one this is valid at 3 since
\(j-v_3(j)>1\) for \(j\ge2\) in the integrated invariant
differential. For points reducing to \(\pm R_1\), and for all formal
points after scaling by the square of a uniformizer power, the
weighted trace has leading unit 2 modulo 3 by direct substitution.
Under translation by \(T_0\),
\[
       t_*(P+T_0)=\frac{4}{\operatorname{Nm}(x(P)/d_0)}t_*(P).
\]
The quotient has rational squareclass 7, a 3-adic square. This
proves (5) at 3 and the nonsquare leading unit in every case.

At all these primes let \(l=v_p\ell\). A useful strengthened
noncancellation is
\[
 v_p\operatorname{Tr}(\alpha h+\beta q)
       =\min(v_p h,v_p q)\quad
             \text{if }\min(v_p h,v_p q)<v_p a .                  \tag{6}
\]
With unequal orders this is (5), even when one abscissa is zero.
In a tie the two unscaled abscissae have equal orders below
\(v_p x(A_*)\). Neither both points formal nor both near \(T_0\)
are possible, since their difference would be formal to at least
the same depth, with abscissa order at most the common order.
Therefore both have nonzero regular reduction and \(A_*\) reduces
to \(T_0\). The two reduced abscissae are interchanged by translation
by \(T_0\), and by (5) both weighted traces are units. Their ratio
has class 7. After the additional factor 7 the ratio is square, so
the sum cannot vanish since \(-1\) is nonsquare.

### A criterion independent of the order of X

Suppose \(B\ne0\), \(e_A\) is odd, c a unit, and put
\[
        t=v_p T=b_B-|e_A|<\min(0,v_p a),\qquad D_r=-2d .
\]
Then \(r,v>t\). Choose \(\mu,\nu\) so that \(\delta=D_r\)
at positive reference depth. This uses a common nonzero residue
direction for all formal slopes by the argument for 3 above, valid
at any good odd inert prime. Take all trace coefficients integral
units. We have \(\delta\ge D_r\),
\(e\ge\min(t,D_r)\), with equality if \(D_r>t\).
The following alternatives each give impossibility:
\[
\begin{array}{ll}
  t\text{ odd},& v_p(\Lambda^{-2003} B^2)>2t,\\
  t\text{ arbitrary},&v_p(\Lambda^{-2003} B^2)=2t-1 .
\end{array}                                                       \tag{7}
\]
Indeed if \(l\le t\) and \(l<-d\), the sum \(h+q\) has
order \(2l\). At least one moving abscissa has order \(\le2l\),
so (6) gives \(c_0\le2l\), since the reference orders are at
least \(D_r>2l\). If either projection order j,k is at most t
and below \(-d\), we necessarily have \(l\le\min(j,k)\) for
that smaller projection.

First take \(D_r\ge t\). If \(\min(j,k)<t\), then
\(l<t\), \(c_0\le2l\). The C square is below both t and the
last term of R. Hence \(u=2c_0-t\le4l-t\).
If \(D_r>t\), the UE row gives \(u\ge2l-t\), impossible.
If \(D_r=t\), the term \(U\Delta\) in V has order at most
\(4l<2l\), alone lowest. Thus \(j,k\ge t\). When
\(D_r>t\), \(u\ge t\). When \(D_r=t\), necessarily
\(u\ge t\) too, since otherwise \(U\Delta\) would have
order below \(2t\) uniquely in V. In the second alternative of
(7) the correction of order \(2t-1\) cannot cancel against the
square and \(TU\) of order at least \(2t\). In the first
alternative \(D_r>t\) by parity. If \(j=t\), then
\(l\le t<-d\), so \(c_0\le2l<t\) is impossible. If
\(j>t\), then \(u=t\), so R forces \(c_0=t\). But the
reference part of C has order above t, and the moving part must
then have even order by (6) since \(v_p a>t\). This is impossible.

Now take \(D_r<t\). If \(2\min(j,k)\le t+D_r\), then
\(l\le\min(j,k)<t\) and \(l<-d\). Again \(c_0\le2l\)
forces \(u=2c_0-t\le4l-t\). The term \(U\Delta\) has order at
most \(4l-t+D_r<2l\), below every other term of V. In the
remaining case both projection orders are above \((t+D_r)/2\).
Then UE has order \(t+D_r\), so \(u\le t\) by the lower
bound for e. This forces \(U\Delta\) to be uniquely lowest in V.
This proves (7), with no division by a vanishing E.

### At the variable prime

Take \(\Lambda\equiv3\pmod8,\ \Lambda\equiv1\pmod7\) and
\(w\Lambda\equiv1\pmod3\). The order of F is odd by (5), so
\(h(F)\ge\log\Lambda\). This excludes all fixed coincident
values at sufficiently large \(\Lambda\). In particular L or M
zero in the contact equations forces two contact lines to meet.
A zero A forces B zero and hence a primary intersection. Thus
\(L,M,A\ne0\).

At a reduction on \(N\cup G\) off the five contacts, L and B,
write \(b'=-v_\Lambda G_{\rm prim}\le0\) in a primitive frame,
allowing \(N\cap G\). Then
\[
 b_B=b',\qquad e_A=-1001,\qquad
 t=b'-1001 < v_\Lambda F-1=v_\Lambda a ,
\]
where (5) gives the last identity. The correction has order
\(2b'-2003=2t-1\), so the second alternative of (7) applies.
The finite five-way selection of \(\mu,\nu\) in Plane 36 §4
ensures the required nonvanishing of both leading square traces
at this prime. It uses only finitely many alternatives fixed
before \(\Lambda\) is chosen. This proves the full mixed-mark
exclusion for the variable prime.

### The 74 lines and the line B itself

At 3 take the clustered line coefficients of Plane 36 §5, now
only at this one prime. Use \(v_3\kappa_L=-1, v_3\lambda_M=21\)
and prescribe the order of the scalar in A in terms of **unscaled**
primary equations to be \(-400\), replacing 400 in that section.
Take c a unit. Put
\[
 \nu\equiv1+\rho,\quad \mu\equiv1-\rho,\quad
 \gamma\equiv\eta\equiv\kappa_1\equiv1\pmod3 .
\]
The two formal square traces with \(w_3=(2,2)\) have leading units
\(\operatorname{Tr}(\nu^2 w_3^2)=1\) and
\(\operatorname{Tr}(-\mu^2 w_3^2)=1\) modulo 3.
They give \(\delta=D_r\) at positive depth, also for the
\(\gamma\)-weighted trace. At depth zero the only available
regular reference reductions have one abscissa 0 and the other
\(a_0\), giving \(\Delta\equiv1\pmod3\).

Write \(f=v_3F,\ w_c=\min(f,1)\). By (5) and the leading
unit computation, f is odd and \(F/3\) nonsquare. Thus on each
of the 74 lines the existing incidence computations give
\(b_B=w_c-1\) and all the individual primary and M orders are odd.
In particular \(e_A\) is odd, regardless of its sign. Hence
\[
        t=b_B-|e_A|<0,\quad t<v_3a=f-1,\quad
        v_3(\Lambda^{-2003}B^2)=2b_B>2t .
\]
The first alternative in (7) excludes all these lines.

For the line B itself, the clustered form is
\(L=F-3+gM+3^{1501}\gamma_L\), with \(v_3g=38\) and the
constant error of order at least 1400. Sufficiently close rational
approximations maintain all the following equalities. On \(B=0\),
\[
 v_3 M=w_c-22,\qquad v_3 L=w_c,\qquad
 v_3 A_i=w_c-22\ (1\le i\le4),\qquad
 v_3 A=w_c-466 .
\]
Indeed \(g+\lambda_M/\kappa_L\) has order 22, and the primary
intercepts in the shifted frame have high order. These give the
last equation by the unscaled normalization of A. Since \(P=0\)
and the matrix forces \(V=0\), take \(T=A\) with
\(t=w_c-466\) odd and \(t<\min(0,v_3a)\).
Now \(e=\min(t,D_r)\) since both reference trace orders are exact.

Here the selected small prime permits a direct deep slope check.
If \(l\le t\) and \(l<-d\), then \(j=k=l\). Indeed
\(2l<v_3a\). If \(l<v_3 X\), the product identity in (1)
and \(b^2=a(a^2-DX^4)\) show that the moving product has
order strictly greater than \(4l\). One abscissa is then of
order \(2l\) agreeing with \(\ell^2\) in leading term,
the other of strictly higher order. The scaled moving slope
agrees to leading order with \(\ell\), since
\(v_3(a\ell+b)>3l\). The associated point is formal, so
\(\ell\) has leading direction \((2,2)\).
If \(l\ge v_3X\), then \(A_*\) reduces to \(T_0\).
Both normalized moving abscissae are integral, since
\(U_m,V_m\) cannot both be formal, and a single formal point
would give smaller order in their sum. Neither can reduce to
\(T_0\), since the other would be formal. Thus both reduce to
\(\pm R_1\), and the reduced slope of the chord through the
origin of the affine chart \(T_0\) and one of these two points
is \(\pm(1,2)\). This gives \(l=v_3X\) and that direction.
Both directions have nonzero trace against both chosen projections.
This proves the assertion.

If \(D_r>t\) and \(j\le t\), the deep slope check gives
\(j=k=l\). Now \(u\ge2j-t\) and \(u+D_r>2j\), so
\(K_c^2\) is uniquely lowest in V. If \(j>t\), then
\(U/T\equiv1\) and for \(d>0\) the term \(U\Delta\) has
odd order \(t+D_r\) below all terms except the square.
For \(d=0\) the coefficient of T in the leading terms outside
the square is \(1+\Delta\equiv2\), giving the same contradiction.
If \(D_r<t\), use
\[
 V=K_c^2+(\Delta/E)(J+T)^2+
         T\Delta^2/E+\Delta+2J+T .
\]
Here \(\Delta/E\equiv1\), so the first two terms have joint
order \(2\min(k,v_3(J+T))\) by anisotropy. The third term has
odd order \(t+D_r\). The smaller of those two orders lies strictly
below the other terms, using \(j\ge\min(t,v_3(J+T))\).
This contradicts \(V=0\) in every case and excludes B.

### Fixed graphs

Choose two fresh sufficiently large inert primes p as in (5) for
the finite graph list in Plane 36. At either such prime let
\(n=v_pw\) be positive even and large. If \(A_*\) reduces
to either \(O\) or \(T_0\), then
\[
      v_p T_*=\pm 2(c_p+v_pm)
\]
for a fixed positive integer \(c_p\). In fact double \(A_*\)
to remove torsion. The reduction order of \([2]R_1\) is prime
to p, by the Frobenius calculation in the Plane 36 graph note,
and \(c_p\) is the depth of its corresponding first formal
multiple. Translation by \(T_0\) reverses the signed depth,
and multiplication by 2 preserves formal depth. Otherwise
\(v_pT_*=0\). Consequently the graph argument has order
\[
             z=v_p(57w\Lambda m^2 T_*)\ge n-2c_p>2,
             \qquad z\equiv0\pmod2 .
\]
With the graph fixed and evaluated at this argument, write
\(b'=-v_pG_{\rm prim}\le\min(0,v_pF)\). The orders in the
primitive frame of all the fixed homogeneous forms are as at
zero on the graph times z, by good reduction. In particular
\(b_B\) is even. Let \(h_0\) be the order at zero of the
**unscaled** quotient \(A/B\) on this graph. Choose the sign of
the order \(\pm K_0\) of the scalar of A, for \(K_0>n+2\)
odd, to agree with the sign of \(h_0\). Either sign works
for zero, so two primes suffice for the whole list. Then
\[
          |e_A|=K_0+|h_0|z,\qquad t=b_B-|e_A|\le b'-K_0.
\]
For the last inequality, either \(b_B=b'\), or the graph value
at zero lies on B and on N or G. This is off L, M and the four
primary lines by genericity. Thus the unscaled A has order
\(b'\), giving \(|h_0|z=b_B-b'\). This covers also graphs
through the pencil origin, since that point is off B. Hence
\(t<\min(0,v_pF-n)=\min(0,v_p a)\) with t odd.
The order \(2b_B\) of the correction exceeds \(2t\), so (7)
excludes the graph. The assumed nonvanishings of the leading
reference square traces can be imposed at both primes by weak
approximation, preserving all other finite conditions.

This completes the local input to the five-line geometry and
the forward implication of Plane 36. Use that proof with B in the
place of the old auxiliary line S. Its line containing the four
paired crossings is still L. All its genericity conditions are
independent of the name of the auxiliary line. Its small-prime
requirements can be imposed solely at 3, with the indicated
replacement of the scalar of A. Keep the same order of the
coefficient choices, first generic incidence data and the height
calls, then fixed graph primes and the remaining coefficients,
then \(\Lambda\) and the five-way selection.

## 5. True lifts, including zero

Let \(X=n\) be an integer. When \(n\ne0\) take \(A_*=[n]R_1\)
from the outset, fixing \(a,b,r_s\) and F. Use a reference
label z and an independent integer shift e for the actual points
\[
 H=[z]R_1,\qquad U_m=[nz+e]R_1,\qquad
 V_m=[n(z-1)+e]R_1 .
\]
They have the prescribed difference for every choice. For the zero
input use
\[
        a=b=r_s=1,\qquad
        \ell=1+s+1/s,\qquad h=(\ell+1)/s,\qquad q=(\ell+1)s
\]
with \(s\in K^\times\). Both moving equations follow directly
from the sum and product. The zero-input F is again fixed before
assigning labels, and is a positive constant times \(w\Lambda\).
In both branches all fixed-value exclusions hold for sufficiently
large \(\Lambda\).

Write \(z_c=1/M\). At the prescribed F the square parameter is
\[
        AB=\chi(F)\frac{\prod_{i=1}^4(z_c-r_i)(z_c-r_B)}
                                  {z_c^2(z_c-r_L)^2},
\]
with distinct nonzero shifts and nonzero rational leading
coefficient. Here the numerator has five factors. Set
\(z_c=7v_0/\chi(F)\), with the corresponding rescaling of every
shift, and use the five-shift odd-annihilator packet of Plane 36
and sextic26. The squared denominator does not affect squareclass.
Exclude the usual support including n when nonzero, the moving
difference and finite coefficient data. Include \(\Lambda\) in
the packet's fixed odd avoidance support. Its added Gaussian ray
residue i at \(\Lambda\) gives every selected prime
\(p\equiv1\pmod\Lambda\). Since \(p\equiv1\pmod8\), quadratic
reciprocity makes \(\Lambda^{-2003}\) a local square at p.
This uses the fixed avoidance support after the defining prime
has been chosen. As in Plane 36, the primes are distinct, are
1 modulo 8 and 3 modulo 7, and
\[
                     AB\in 7\prod_{i=1}^5p_i\,\mathbf Q^{\times2}.
\]
At the four positive primes \(v_p A=1,v_p B=0,v_pT=-1\).
At the fifth prime \(v_p A=0,v_p B=1,v_pP=2,v_pT=0\).
At infinity and 2,7 the parameter \(v_0\) can tend to infinity,
so M tends to zero and \(A\) tends to infinity while B has
a fixed finite nonzero limit.

### Local interpolation at selected primes

In this paragraph use p for a selected prime and put
\(a_T=-v_pT\in\{0,1\}\).
Let \(c_i'\) be the odd annihilators in the two ordered slots and
put
\[
 a_i'=-c_i'/\log([c_i']R_1),\qquad
 \epsilon_i=-v_p(a_i')\ge1,\quad d=\max_i\epsilon_i,\qquad
 b_i'=p^d a_i' .
\]
Order slots \(o,i\) with \(\epsilon_i=d\). At equal depths
choose the ordering so
\[
       b_o'/b_i'\not\equiv
       \pm\mu_i/\nu_o,\quad
       \pm(\mu_i/\nu_o)^3\alpha_o/\beta_i\pmod p.                 \tag{8}
\]
This is possible when the four-element forbidden sets for the two
orders are disjoint after reciprocal identification. Require all
the corresponding possible products of one unsigned element of
each ordering to differ from both 1 and \(-1\) in characteristic
zero. These are finitely many proper exclusions, for example by
varying the size of \(\nu\) against \(\mu\). Include their bad
support in the packet. At unequal depths no such requirement is
necessary.

Prescribe \(z\equiv0\pmod{c_o'},\ z\equiv1\pmod{c_i'}\), and e
zero modulo both annihilators. Put \(w'=d-\epsilon_o\), and write
\(z=p^{w'}z_0\) with \(z_0,z-1\) units. Then
\[
               W_o=a_o'/z+O(p^d),\qquad
               W_i=-a_i'/(z-1)+O(p^d).
\]
For a free integral D' solve
\[
                         \Delta=-T+D'.                            \tag{9}
\]
After multiplication by \(p^{2d}\) the reduction is
\((\nu_o b_o'/z)^2-(\mu_i b_i'/(z-1))^2=0\), after cancelling
common powers first. The two signs give simple roots on the indicated
unit disks. For unequal depths the second term is constant on
reduction, and for equal depths both linear factors after denominator
clearing have nonzero slope by (8). This is the ordinary analytic
formal-group Hensel argument of Plane 36 §6. The unit \(z_0\) is
independent of D' modulo \(p^{2d}\) for a fixed sign, and
\(v_pE=-2d\) by the distinct conjugates of \(\gamma\).

For \(n\ne0\), take
\[
                       e=p^{3d-a_T-\epsilon_o} y
\]
with y integral, still zero modulo the two annihilators as prescribed.
This gives \(v(\ell-W)\ge d-a_T\) in both slots. Write
\(e_s=p^dW_s\bmod p\), \(s=o,i\). From the leading term of the
formal inverse logarithm in the moving points, the relative change
of the formal label is \(p^{2d-a_T} y/(nz_0)\) at o, and at i is
\(p^{2d-a_T+w'} y/(n(z-1))\). Consequently the affine reduction
in y of \(p^{a_T}C\) has slope
\[
       -\frac2n\left(
         \frac{\alpha_o e_o^2}{z_0}+
         {\bf1}_{w'=0}\frac{\beta_i e_i^2}{z-1}\right).             \tag{10}
\]
In this calculation \(h_o,q_i\) are the scaled formal abscissae.
The other abscissae are fixed regular translates and have no
residue variation. More explicitly the normalized inverse squares
of the logarithms contribute exactly the two displayed first
variations. The integral errors in the squared-slope approximations
have constant reduction for \(a_T=0\), because the regular
companions have fixed reductions and the formal abscissa in the
inverse-logarithm parameter differs from its principal term by
positive order. For \(a_T=1\) these errors vanish on reduction.
For the reference part in C use \(\bar\xi_i=\xi_o\), so the
possible polar term is \(\xi_o\Delta\). Thus \(p^{a_T}C\)
is integral analytic on the normalized disks. If \(w'=0\),
\(e_i/e_o=\pm\nu_o/\mu_i\) and
\(e_i/e_o=-b_i'z/(b_o'(z-1))\). Vanishing in (10) would give
the second forbidden ratio of (8). For \(w'>0\) the first
summand alone is nonzero.

For \(n=0\) prescribe
\(\ell_o=W_o+p^{d-a_T}y,\ \ell_i=W_i\).
The small and large roots respectively of \(s+1/s=\ell-1\)
give the required h,q assignments. The small root is obtained
on the unit disk after factoring out the pole depth, and the
large root by inversion. Again \(v(\ell-W)\ge d-a_T\) and
the residue derivative of \(p^{a_T}C\) is
\(2\alpha_o e_o\), a unit. The nonformal companion in each
slot has fixed reduction.

At a positive contact prescribe \(C\equiv C_*\pmod p\), with
\(C_*^2\equiv\Lambda^{-2003} B^2\), using the unit derivative
to lift \(pC\) modulo \(p^2\). The residue of y depends on
\(p\Delta\bmod p\), independent of D'. Thus \(J\bmod p\)
is independent of D'. Indeed for \(d>1\) it vanishes, and at
\(d=1\) the scaled slope shift modulo p uses only \(z_0,y\)
modulo p and the fixed leading slopes. Choose
\(D'\equiv-2J\pmod p\) and repeat the lifts. Then
\[
                   U=(J^2+T(D'+2J))/E
\]
has order at least \(2d\), so \(R\equiv0\pmod p\) and V
is integral.

At the B contact prescribe \(D'\equiv0\pmod p\). Solve
\(C\equiv0\pmod p\) using (10) or its zero-input substitute.
Both J and \(K_c\) have order at least d. Prescribe
\(D'\equiv-2J\pmod {p^2}\) and repeat the lifts. The value
of y modulo p and the leading shifts of order d are unchanged.
In particular at \(d=1\), \(J/p\bmod p\) depends only on
these residues and the fixed regular translates. This follows
by expanding the formal slope to order d: the possible cross
term from a regular companion divided by the pole of W has
fixed leading coefficient determined by the reduction of the
companion and \(p^d W\). Then \(v_p U\ge2d\), and
\(r,v\ge2\).

At positive contacts the matrix gives
\(v_pG_g\ge1,v_pY\ge0\), and at the B contact
\(v_pG_g\ge2,v_pY\ge3\) by inversion with determinant
\((1-c^2)B^2\). Therefore
\(\mathscr H/((1-c)B)^2\equiv1\pmod p\) at every selected
prime, including the B prime. Use open approximations to all
these conditions. The ordered CRT on both z and e is valid by
the pairwise coprimality and avoidance conditions in the packet.
At zero input one instead applies weak approximation to s.

### The prepared places

At each of the real, 2-adic and 7-adic places take H close to the
identity in both slots, with slopes of inverse scale g. For 2,7
use a fixed integer multiple of \(R_1\) in a sufficiently small
formal subgroup, and let its multiplier g tend to zero in the
corresponding local ring. Then \(W\sim w_p/g\) and
\(\Delta\sim D_p/g^2\), where
\(D_p=\operatorname{Tr}(\nu^2 w_p^2)\ne0\) is a fixed open
nonvanishing condition. At infinity take both real slopes large
in fixed nonzero directions, giving \(D_\infty>0\). The real
density along progressions used in Plane 36 §6 applies to both
independent labels. For nonzero n work locally near \(e=0\),
so \(\ell-W\) stays bounded by the formal expansion and the
bounded translate. At zero take the small root in both slots so
\(\ell=W\). In both branches \(J,K_c\) stay bounded and
\(C=O(g^{-2})\).

Take g of size comparable to \(|A|^{-1/4}\), with constants
depending on the input. Then
\[
 E\sim A,\quad U\sim A,\quad R\sim A^2,\quad
 V\sim A\Delta,\quad
 t_0=AV^2/(BR^2)\sim\Delta^2/(AB).
\]
At infinity choose g to make \(t_0\to c\). At 2,7 choose
the integer order of g so
\(4<v_p(t_0)<2v_p(c)-4\), possible since the predicted order
\(2v_p(D_p)-4v_p(g)-v_p(AB)\) varies in steps of four.
Only powers of 2 and 7 are added to the fixed preliminary moduli
after the packet. Approximate the local data to sufficient
precision by the label progressions and real density, or by weak
approximation at zero. The actual nonzero lifts may avoid the
finite exceptional coincidences of the chords. By the determinant
identity, up to a nonzero square, \(\mathscr H\) is
\[
    1-\frac{t_0+2c+c^2/t_0}{(1+c)^2}
       \left(1-\frac{(1-c)^2B^2}{RV}\right)^{-2}.
\]
It is positive and a local square at 2,7. The terminal application
of Bhargava–Burungale Theorem 2.3 is now exactly that of Plane 36
§6, since the nonzero squareclass of \(AB\) is \(7\prod p_i\),
and all the required square and coprimality conditions on
\(\mathscr H\) follow in the same way. This lifts every integer.

## 6. Coefficient choices and scope

The restrictions on \(\eta,\kappa_1\) at ordinary primes are their
global independence and nonzero values in K. Take \(\gamma\)
nonrational, \(\mu,\nu\) nonzero with the four flag tests and
the finite-product exclusions of (8), and \(\xi\) with the flag
tests. These are open nonvanishings, with the mixed exclusions
from (8) proper by independent variation of \(\nu\).
At all ordinary primes omit the finitely many bad reductions
of those conditions. Impose the stated 3-adic neighborhoods and
the two graph-prime choices along with the prepared nonvanishings
by weak approximation. For the variable prime choose one of the
five common scalings of \((\mu,\nu)\) as in Plane 36 §4,
preserving every other open condition. All parameters of the
plane including the pencil choice of B can be made in the same
order as the incidence choices in that work. The scaling by
\(\Lambda\) in the correction and in A adds no new prime
support outside \(\Lambda\). The qualitative or specified
coefficient procedure uses the same fixed-field Vojta inputs as
that work, replacing its two carrier points by the two translates
specified above. No numerical defining specialization is claimed.

This chart uses the same 36 rational variables in total as Plane 36. A later construction with 35 uses a different carrier. The useful extra features are the literal pair h,q, the deep
inert trace test (6), and the fact that the source needs no
reciprocal abscissa.
