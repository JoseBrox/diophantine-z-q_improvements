# The 25-coordinate sextic. Local proof and integer witnesses

**12 December 2026.** This uses the [companion plane chart](plane.md) and its
single-residue estimate under Alpöge's. Write \(\rho^2=2\), \(K=\mathbf
Q(\rho)\), and let \(T_0=(0,0)\). Use the isogenous carrier \(E_1\) and
its saturated generator \(R_1\) of
[the smooth shifted trace proof](../smooth_trace38_20261212/README.md),
\[
 d_0=3-\rho,\quad D=-4d_0^2,\quad
 a_0=24-16\rho,\quad b_0=-2+7\rho/2,\quad
 \delta=a_0-b_0^2,\quad R_1=(a_0,a_0b_0).
\]
Thus \(D=a_0\delta\), \(E_1:y^2=x^3-Dx\), and
\(E_1(K)=\mathbf Z R_1\oplus\{O,T_0\}\). The plane source, contact
parameters and fixed exclusions are those of the companion proof.
All fixed exclusions from the following local argument, including any
choice of integral bases, are made before taking the final prime exponent.

## 1. Rows

Use the following rational coordinates, counting two for each field
entry.

|Block|Coordinates|Number|
|---|---|---:|
|Input|\(X\)|1|
|Reference and secant over \(K\)|\(B_r,V_r,\ell,p_s,r,g\)|12|
|Plane|\(z_c,t_c,a\)|3|
|Gate|\(R_*,B_0',B_1',L\)|4|
|Pole|\(U_p,V_p,W_p,p',q'\)|5|

Write \(a_s=r^2+Xg\). Use the three field equations of
[the 27-coordinate proof](../sextic27_20261212/README.md), with these
carrier constants,
\[
 a_0 V_r+B_r^2 V_r=B_r V_r(V_r-2b_0)-\delta B_r,\qquad
 p_s\ell^2=(p_s^2+a_s)(\ell+r)+p_s a_s,\qquad
 ga_s=DX^3 .
\]
The two plane rows are \(GF=N\) and \(a(Q_c-P_c)=P_c\), with
\[
 b=1+a,\qquad F=B_0+p^k+\Lambda\operatorname{Tr}(r^2/(4d_0)).
\]
Here \(B_0\) is the source constant. In particular it differs from
the gate coordinate \(B_0'\). The six plane lines come in three parallel
pairs and \(Q_c-P_c\) has affine degree at most two.

Use the affine expressions
\[
\begin{aligned}
 W&=V_r-b_0,\quad Y=\operatorname{Tr}V_r,\quad
 Z=\operatorname{Tr}(V_r+B_r)-1,\\
 J&=\operatorname{Tr}(\rho(W-4B_r+p_s)),\\
 C_0&=\operatorname{Tr}((1+\rho)(\ell-W)),\\
 C_1&=\operatorname{Tr}(\rho(\ell-W)+(2-\rho)(p_s-B_r)),\qquad
 \xi=(2-\rho)(b_0-r).
\end{aligned}
\]
The gate and pole rows are
\[
\begin{aligned}
 a R_* Y&=a+bZ^2,&
 ab B_0'&=bR_*^2+a C_0^2,\\
 b B_1'&=b\operatorname{Nm}(C_1-\xi)+a(J^2+R_*^2),&
 ab L&=b(B_0')^2+a(B_1')^2,\\
 b V_pW_p&=ba^2-c_p a L^2,&
 b(U_p^2-V_p^2)&=c_p a(p')^2,\qquad
 b(U_p^2-W_p^2)=c_p a(q')^2 ,
\end{aligned}
\]
where \(c_p=7/Q_{\rm line}\) is fixed. Clear the fifteen rational
rows individually and sum their squares. Every row has degree at most
three. The monomial \((p_s)_0^4\ell_0^2\) has coefficient one by the
same scalar-component argument as in the 27-coordinate proof. Indeed
its only source is the square of the integral coefficient on
\((p_s)_0^2\ell_0\) in the scalar component of the second field row.
This proves content one and exact degree six. Each coordinate occurs
effectively by inspection of the rows and noncancellation of a leading
sum of squares over the reals.

## 2. Chart recovery and the excluded zeros

For \(X\ne0\) the last field equation makes \(a_s\ne0\) and
\(a_s(a_s-r^2)=DX^4\). Thus
\[
 A_*=(a_s/X^2,a_s r/X^3)=[m]R_1+\tau,\qquad 2\tau=O,\qquad
 A_*\ne O,T_0.
\]
We have \(m\ne0\) and \(r=XS(A_*)\) with \(S=x^{-1}y\). This
derivation precedes any division by \(p_s\). The dual isogeny
\(\psi:E_1\to E\) has abscissa \(S(A_*)^2/4\), so the source is
precisely the trace source of the companion argument. If \(p_s\ne0\),
the secant inversion of the 27-coordinate proof with these constants
gives \(U,V\) on \(E_1\) with \(A_*=U-V\),
\(s=XS(U),t=XS(V)\), and
\[
 h=a_s/p_s,\quad s=\ell-h,\quad t=p_s-\ell,\quad
 w=(\ell-h-p_s-r)/D,\quad w(\ell+r)=Xg/D.
\]
The inversion uses only the Weierstrass identity for the same \(D\),
and includes tangencies.

When \(V_r\ne0\), the reference row gives \(B_r\ne0\) and
\[
 A_r=a_0/B_r,\qquad E_r=\delta/V_r,\qquad
 A_r+B_r+2b_0+E_r=V_r .
\]
The reference chord as in the 26-coordinate proof has slope \(W\).
Its intersections with \(E_1\) are \(-R_1,H,-(H-R_1)\), with
\[
 x(H)=B_r V_r,\qquad x(H-R_1)=a_0V_r/B_r,\qquad
 W=S(H)+A_r=B_r-S(H-R_1).
\]
For \(V_r\ne0\) these two abscissae are finite and nonzero.
Hence none of \(H=O,R_1,T_0,R_1+T_0\) is possible exactly, including
the case \(H=R_1+T_0\) where \(B_r\) would have a pole.
For \(V_r=0\) the equation forces \(B_r=0\), which we keep as a
separate affine pair until the gate excludes it at a simple prime.

We claim \(Z\ne0\) for every rational reference pair, including
\(B_r=V_r=0\). Use the inert prime 11 on \(E_1\). Reduction gives
\([5]R_1=T_0\) and \(R_1\) has order ten. Thus every label including
its torsion reduces to some \([j]R_1\) modulo ten. The finite reductions
of \(\operatorname{Tr}(V_r+B_r)\) are
\[
\begin{array}{c|rrrrrrr}
 j&2&3&4&5&7&8&9\\ \hline
 \operatorname{Tr}(V_r+B_r)&5&2&0&0&3&0&8
\end{array}
\]
as checked by the companion computation. At \(-R_1\) the chord is
the tangent. At \(T_0\), both \(V_r,B_r\) reduce to zero. For instance
if \(v(V_r)>0\), the reference equation forces \(v(B_r)=v(V_r)\)
or \(-v(V_r)\). In the latter case \(H-R_1\) reduces to \(T_0\),
and in the former \(H\) does. In the excluded affine pair
\(V_r=B_r=0\) the trace is exactly zero.

At the other three reductions \(j=0,1,6\), one of \(H,H-R_1,
H-R_1+T_0\) is formal. The sum \(V_r+B_r\) there is respectively
\(2S(H),-S(H-R_1),-S(H-R_1+T_0)\) up to an integral error.
This follows from the reference identities and the translation
\(S(P+T_0)=-S(P)\). For the nonzero formal point \(P\) in question,
write \(m'\) for its free label. Then
\[
 20\log(P)=2m'\log([10]R_1).
\]
The leading direction of its formal parameter \(-1/S(P)\) is
therefore that of the formal parameter at \([10]R_1\), up to a
nonzero rational residue scalar. At \([10]R_1\) the parameter
divided by 11 is \(8+3\rho\bmod11\), and
\(\operatorname{Tr}(1/(8+3\rho))=8\bmod11\). The trace is consequently
polar at these remaining reductions. In all cases it differs from one.

If \(a=0\), the first gate equation now fails since \(b=1\).
If \(b=0\), then \(a=-1\), \(R_*Y=1\), and the third gate equation
forces \(J^2+R_*^2=0\), also impossible. Thus \(ab\ne0\).

## 3. Fixed lines and both types of simple prime

At a place where \(\nu=v(c_p a/b)\) is odd, the pole equations imply
\[
                       \nu+2v(L)>2v(a).
\]
Otherwise \(V_pW_p=a^2-(c_p a/b)L^2\) has odd valuation, whereas
the two difference-of-squares equations force
\(v(U_p)=v(V_p)=v(W_p)\) by parity. This reasoning permits \(L=0\).

At each of the 42 fixed line primes in the companion proof,
\(a,b\) are units on the putative line and \(-a/b\) is nonsquare.
Thus \(a+bZ^2\) is nonzero with valuation \(\min(0,2v(Z))\).
If \(Y\) is integral this forces \(v(R_*)\le0\), since \(Y=0\)
is then impossible. If \(Y\) is polar, inertness implies \(V_r\)
is polar at the unique slot. There \(B_r=V_r+O(1)\) or \(B_r\)
is integral by the reference relation. Hence \(v(Z)=v(Y)\) even
if the trace has partially canceled. Again \(v(R_*)\le0\).
The second and fourth gate equations, using the same nonsquare
condition, give \(v(L)\le 2v(B_0')\le4v(R_*)\le0\), contrary to
the pole bound because \(\nu=-1\). No condition on the shifted norm
is required here.

Now take a good simple prime outside all fixed exclusions of the
companion proof and the support of \(c_p\). We have
\((v(a),v(b))=(1,0)\) or \((0,1)\). The pole bound yields \(v(L)\ge1\)
in either case. By opposite parity of the summands in the fourth
and second gate equations, in that order,
\[
 v(B_0'),v(B_1')\ge1,\qquad v(R_*),v(C_0)\ge1.
\]
Suppose \(v(X)=n\ge0\), with the signed depth of \(A_*\) bounded
in absolute value by \(n\) in both slots, as ensured by the plane
proof after its stated removals. Then \(r,a_s,Xg/D\) are integral
in both slots. If \(C_1\) has a pole then its shifted norm has
the even valuation \(2v(C_1)\). After subtracting \(a R_*^2\)
in the third gate equation the remaining left side has valuation
at least \(1+v(b)\). The other two terms cannot cancel at a
negative pole by parity, and a unit \(J\) in the second case is
also impossible. Therefore
\[
                 v(C_1)\ge0,\qquad v(J)\ge v(b).
\]
Finally the first gate equation gives
\[
 v(Y)\le-1,\qquad 2v(Z)\ge v(Y)+1+v(a)-v(b).
\]
The numerator terms have opposite valuation parities. In particular
\(Y\ne0\) and the reference chart has \(V_r\ne0\).

## 4. Leading residues and labels

Work at the two embeddings into an unramified local extension, in
the order \(\rho,-\rho\). Let \(d\) be the largest pole depth of
\(V_r,B_r,\ell,p_s\) across the two slots. Then \(d\ge1\) and
\(v(Z)\ge1-d\). Multiply these four field entries by the prime
to the power \(d\) and reduce. At either slot the two leading
pairs \((V_r,B_r)\) and \((\ell,p_s)\) must each be scalar multiples
of one of
\[
                         (1,1),\quad (1,0),\quad (0,1).
\]
Indeed the homogeneous cubic parts give respectively
\(V_rB_r(B_r-V_r)=0\) and \(p_s\ell(\ell-p_s)=0\). A zero pair
can be assigned any direction for this test.

For completeness the entire finite linear test is as follows.
Write \((v_i,h_i)\) and \((l_i,t_i)\) for these unit directions in
slot \(i\), with scalar multiples \(x_i,y_i\). Put \(\rho_i=\rho,-\rho\)
respectively. The leading residues of \(Z,J,C_0,C_1\) vanish. The
two columns for \(x_i,y_i\) in these four equations are
\[
\begin{pmatrix}
v_i+h_i\\
\rho_i(v_i-4h_i)\\
-(1+\rho_i)v_i\\
-\rho_i v_i-(2-\rho_i)h_i
\end{pmatrix},
\qquad
\begin{pmatrix}
0\\
\rho_i t_i\\
(1+\rho_i)l_i\\
\rho_i l_i+(2-\rho_i)t_i
\end{pmatrix}.
\]
Computing the 81 determinants leaves exactly three singular patterns,
all of rank three. Number the directions \(0,1,2\) in displayed order.
In the order of the two reference directions followed by the two
moving directions they are
\[
 (0,1,0,1),\qquad (1,0,1,0),\qquad (2,2,2,2).
\]
The last kernel has both reference entries nonzero. This would give
two polar \(B_r\)'s with \(V_r\) of smaller pole depth in each slot.
The reference equation then forces \(V_r\) small in both slots,
contradicting \(v(Y)<0\). In each of the other kernels all four
scalars are nonzero and \(x_i=y_i\) for each \(i\). These rational
field calculations remain valid on removing the finitely many
prime divisors of the nonzero determinants and needed minors.
In particular \(p_s=0\) is impossible at even one retained prime,
without having divided by it. The plane proof supplies such a
prime independently of this inversion. The different reference
statuses imply splitting.

Label the formal slots \(o,j\) so \(H\) is formal at \(o\) and
\(H-R_1\) at \(j\), of depth \(d\) in each case by the abscissae.
The moving secant now applies. The signed-depth calculation of the
smooth shifted trace proof shows that \(U\) is formal at \(o\)
and \(V\) at \(j\), each of depth \(n+d\). To recall the argument,
at most one of \(U,V\) can be deeper than \(n\) near \(O,T_0\) in
a given slot, because the depth-\((n+1)\) formal group plus
\(\{O,T_0\}\) is a subgroup. If neither is deeper, \(\ell\) is
integral using the two scaled slopes and \(hp_s=a_s\). A deeper
point near \(T_0\) would also make \(\ell\) integral by the signed
depth formulas for \(h,p_s\). For a deeper formal point the same
formulas show that \(h\) is small for formal \(U\) and \(p_s\) small
for formal \(V\). The direction test distinguishes these cases.

The equalities \(x_i=y_i\) give
\[
 v_o(XS(U)-S(H))\ge1-d,\qquad
 v_j(XS(V)-S(H-R_1))\ge1-d.
\]
For either formal pair, dividing by the slope of depth \(n+d\)
gives the slope ratio congruent to \(X\) to order \(n+1\). The
formal parameter and formal logarithm agree to relative order at
least \(4d\) on this curve. Doubling kills torsion and gives the
logarithm identity after multiplying by the integer labels. Thus
the moving labels are congruent to \(X\) times the corresponding
reference labels modulo the prime to order \(n+1\). Their
difference gives \(m\equiv X\) to that order. Only one residue
is used in the companion plane and height argument, which now proves
\(X=m\) at every nonzero solution. Zero is itself integral.

## 5. Integer witnesses

For nonzero \(X=n\in\mathbf Z\) fix \(A_*=[n]R_1\) and the resulting
source before the packet. Use the usual canonical secant with
\(U=[n]H,\ V=[n] (H-R_1)\), \(H=[k_H]R_1\) to be selected. Its
coordinates in this chart are \(r=n S(A_*)\),
\(a_s=n^2 x(A_*)\), \(g=(a_s-r^2)/n\) and \(\ell=s+h\).
For \(n=0\) put \(r=1,g=0,a_s=1\) and
\(\ell=p_s+1+1/p_s\), where \(p_s\in K^\times\) will be chosen
by weak approximation. These choices satisfy both moving cubic
equations and give \(F=B_0+p^k+\Lambda\operatorname{Tr}(1/(4d_0))\)
at zero, with the same positive lower bound.

For the fixed value \(F\), put \(N=F/(1-\gamma F)\) in the
companion plane chart and take \(z_c\) free with \(t_c=N+\lambda z_c\).
Avoid the finitely many crossing and denominator values by the
large lower bound for \(F\). All six shifted roots are distinct.
The two cubic products have the same nonzero leading coefficient
and their difference has exact degree two by the condition on
\(\lambda\). Write each line as
\((1-\lambda\alpha_i)(z_c-\theta_{ij})\). Apply the ordered
six-prime packet of the [26-coordinate proof](../sextic26_20261212/packet.md)
with these shifts, clearing denominators by a common square, and
including all fixed and input-specific supports in the preparation.
In particular the square denominator for \(z_c\) gives the common
denominator for its six shifts with positive distinct prime
numerators \(p_{ij}\equiv1\bmod8\). The parameter becomes large
positively at infinity and has arbitrarily deep poles at the
prepared finite places. At the six selected primes the two valuation
patterns are exactly those of §3. Globally
\[
             a/b=\prod_i p_{i1}/\prod_i p_{i2}.
\]
The annihilators in the packet also annihilate the reductions of
\(R_1=\phi(R)\) by isogeny.

At a selected prime \(p'\!{}_{\rm sel}\), denoted simply by \(l\)
in the following local formulas, use the odd annihilators \(c_i\)
and \(\alpha'_i=-c_i/\log([c_i]R_1)\). Put
\(d=\max_i(-v_l(\alpha'_i))\), \(b_i'=l^d\alpha'_i\).
Choose the order \(o,j\) of the two slots such that
\(2b_o'-b_j'\) is a unit. One choice works since the two orders
have coefficient determinant three. Write \(W_i\) for the actual
chord slopes in this paragraph. Then
\[
 W_o=\alpha'_o/k_H+O(l^d),\qquad
 W_j=-\alpha'_j/(k_H-1)+O(l^d).
\]
We prescribe \(2W_o+W_j\equiv s_*\bmod l\), with
\[
 s_*=\begin{cases}
 1-(b_0)_j,& v_l(a)=1,\\
 4(b_0)_o-r_o,& v_l(b)=1 .
 \end{cases}
\]
Indeed choose \(k_H\) modulo \(l^{2d+1}\) as a Hensel lift solving
\[
  2b_o'(k_H-1)-b_j'k_H-l^d s_*k_H(k_H-1)=0 .
\]
Its derivative is a unit modulo \(l\). Evaluation at 0 and 1
gives \(v(k_H)=d+v(\alpha'_o)\),
\(v(k_H-1)=d+v(\alpha'_j)\). Impose also \(k_H\equiv0\bmod c_o\)
and \(k_H\equiv1\bmod c_j\) across all selected primes. The packet
ensures all the simultaneous CRT and regular-patch requirements
as in the 26-coordinate proof. Dividing the congruence by
\(l^d k_H(k_H-1)\) loses at most \(2d-1\) units of precision,
since at least one of the two consecutive labels is a unit.

For nonzero \(n\), the canonical comparison gives
\(v_i(\ell-W)\ge d\) in both slots. Also
\[
 (B_r)_o=W_o-(b_0)_o+O(l^d),\qquad (B_r)_j=O(l^d),\qquad
 (p_s)_o=W_o-r_o+O(l^d),\qquad (p_s)_j=O(l^d).
\]
The first two facts follow from the reference row, and the latter
two use \(p_s+h=\ell-r-Dw\) and the secant depths. At zero
approximate \((p_s)_o\) by \(W_o-1\) and \(1/(p_s)_j\) by
\(W_j-1\), to order at least \(d\). Keep \(p_s\) near one at
the prepared and real places. The same formulas then hold.

Consequently \(C_0\) has positive valuation. The shifted norm has
valuation at least one because \(C_1\equiv \xi_o\bmod l\) and
the other factor is integral. Further,
\[
 Z=2W_o+W_j+(b_0)_j-1+O(l^d),\qquad
 J=\rho_o(-2W_o-W_j+4(b_0)_o-r_o)+O(l^d).
\]
Thus \(v_l(Z)\ge v_l(a)\), \(v_l(J)\ge v_l(b)\) and \(v_l(Y)=-d\)
because \(W_j\equiv-2W_o\) modulo integral elements.
The first gate row gives \(v_l(R_*)=d\). All other gate rows now
give \(v_l(B_0'),v_l(B_1'),v_l(L)\ge1\).

For the uniform preparation take the initial label \(k_H=2\).
At that label \(V_r=B_r=87/41-129\rho/164\) and \(Y=174/41\).
All reference and canonical moving quantities and \(1/Y\) are
regular there, since \(x([2n]R_1)\ne x([n]R_1)\) for nonzero
\(n\). Fix the finite patches before taking the packet. For the
real patches one may include in the preliminary modulus the index
of the identity component in the closure of the cyclic group
generated by \(R_1\) in the product of the two compact real groups.
It is finite since this closure is a compact Lie group. Every
resulting progression, constrained to \(2\) modulo that index,
is dense on the component of \([2]R_1\), since multiplication
by a nonzero integer on the connected compact torus is surjective.
Hence one fixed compact regular neighborhood of that point suffices
for all refined progressions. Only existence of witnesses uses
this index.

At every prepared place \(a,b\) grow together, with \(a/b\to1\).
On the fixed patches \(R_*=O(1)\), \(B_0'=O(1/a)\),
\(B_1'=O(1)\), \(L=O(1/a)\). At the real place \(a,b\) have
the same sign. The first equation makes \(R_*\ne0\) and the
second makes \(B_0'\ne0\). The fourth therefore gives \(L\ne0\).
The physical scalar is
\[
                         e=c_p L^2/(ab).
\]
It is positive and tends to zero at infinity and at all prepared
finite places. Each selected prime gives positive odd valuation.
Other nonprepared primes have even valuations by the squareclass
of \(a/b\). The squarefree representative is 7 modulo eight
because the 42 primes in \(Q_{\rm line}\) are each 5 modulo eight
and the selected primes are each 1 modulo eight. With sufficiently
deep preparations the reduced denominator is square, \(v_2(e)\ge3\)
and \(0<e<1\). Bhargava–Burungale v2 Lemma 2.2 now gives the five
common-scale pole witnesses of the 27-coordinate proof, using
scale \(a\) and coefficient \(c_p a/b\). This also covers zero.

## 6. Reproducible checks

Run `python -B check25.py` in this directory with SymPy. The companion
`plane25_receipt.jsonl` records the reductions at eleven, all 81 leading
direction matrices, 91,584 Hensel tests and finite checks of the local
inequalities. The script constructs all fifteen polynomial rows and
checks the common-scale pole lift symbolically. It expands three
illustrative parameter choices in 25 coordinates. Each squared sum has
degree six, content one and 2,394 terms, verified against an independent
monomial convolution and modular samples. The script also verifies eight
exact rational solutions per instance after adjusting the source constant
and the pole coefficient to give a soluble negative squareclass.
Neither these adjusted lifts nor the illustrative parameters certify
defining constants. The general construction and its quantitative
hypotheses are in the proofs above and the companion plane argument.
