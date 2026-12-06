# Three-label quartic on the original elliptic carrier

The [coefficient table](system.json) has 141 total rational variables, including its input, and 120 quadratic rows over integers in the constant parameter $C=193^N$. Squaring and adding the rows gives a quartic. For every sufficiently large fixed $N$ its rational-zero projection is the integers, using the same modular and prime-supply inputs as the [two-slope predecessor](../joint_contact_pole_20261206/README.md). The threshold is ineffective. The [expanded polynomial](expanded-fixture.txt) at $N=21$ is a coefficient fixture. It has 2,049 monomials and 1,450 coefficient bits. Its arithmetic projection is asserted only in the sufficiently-large regime.

## Physical coordinates and the scalar comparison

Use $E:y^2=x^3-Dx$ over $K=\mathbb Q(\sqrt2)$, with $D=11-6\sqrt2$, $R_0=(1+\sqrt2,2\sqrt2)$, and $P=2R_0$. Each point is $mR_0+T$ with $T\in E[2]$; write $\nu=m/2$. Rows use the common reference $H$, $f=1/x(H)$, $S=y(H)/x(H)$, $T_H=y(H-P)/x(H-P)$, and $B_0=\overline{1/x(H-P)}$. The [source reference and finite-difference chart](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex) supplies the same two square definitions and six reference rows. In progenitor variable names $x_{50}+2\sqrt2 x_{51}=f^2$, $x_{19}+2\sqrt2 x_{20}=\overline{B_0}^2$.

There are three copies of the finite-difference chart:
$$
 d=(h+s+t)F=hG,\quad D(F+G)=(s-t)h-t^2,\quad 1=d(s-t)-DFG.
$$
They give $U=(1/F,s/F), V=(1/G,t/G)$, $Q=U-V$, and $x(Q)=h(h+s+t)$. The identities $Fs^2+DF^2=Gt^2+DG^2=1$ give $FG\ne0$. The tangent with $F=G$ has $t=-s\ne0$ and the same abscissa by duplication. The $d=0$ branch gives the finite difference $(0,0)$. Write $n=4\nu(Q_n), t=2\nu(Q_t), z=2\nu(Q_z)$. All three labels are integers and $n$ is even.

Use $Y,r,e,R,\gamma,k_N$ of the [three-label arithmetic](../../papers/contact_heights/three_label_pell_20261206/README.md). The two predecessor rows for the depressed cubic use the coefficient of $X^2$ divided by 49. The extra quadratic pins $(\gamma-1)(R-7\cdot193 C^2)=3eR(1+2X(X-1))/32$. All rational inputs have $R>7\cdot193 C^2$. In the scalar field put
$$
 Z=x(H)/x(Q_z),\quad V=k_N(x(Q_z)/x(Q_t)-1),\quad
 W_s=1+R^{-2}f^2+R^{-5}Z^2+R^{-3}V^4 .
$$
The two quotients are pinned by multiplication. Since $x(H)=S^2+Df\ne0$, the first forces $x(Q_z)\ne0$, then the second gives $x(Q_t)\ne0$. The scalar chart stores
$$
 J=R^3W_s=R^3+Rf^2+(Z/R)^2+V^4,\quad
 d_s=\operatorname{Nm}(J)+R^2\operatorname{Tr}(J),\quad
 u_s d_s=d_s-R^2\operatorname{Tr}(J),\quad 9Rb_s=7u_s^2 .
$$
Both real conjugates of $J$ are positive. Thus $d_s>0$ and $b_s=7/[9R(1+R^{-1}\operatorname{Tr}(1/W_s))^2]$ lies strictly between zero and one. The three native equations and the two stored squares are those of the [one-pole receiver](../joint_contact_pole_20261206/README.md).

At any consumed good odd prime, including the 193 anchor, write $\mu=v_p(R)>0$ odd. Every finite nonzero elliptic abscissa has even valuation, by the integral curve equation with $D$ a unit. Hence the three nonconstant terms in $W_s$ have distinct nonzero valuation classes modulo four. The same fact holds on changing the sign of $\mu$. In particular the inverse is integral in both slots for either odd sign. If $v(W_s)\le-\mu$ in both slots then $v(\operatorname{Tr}(1/W_s))\ge\mu$, so $v(b_s)\le-\mu$ is negative odd, forbidden by the native equations. At a successful slot each term of $W_s$ has valuation $>-\mu$, yielding
$$
 v(f)>\mu/2,\qquad v(Z)>2\mu,\qquad v(V)>\mu/2.
$$
At 193 the finite exceptional reference classes have 193-unit abscissae at both embeddings, as in the [seventh-power source](../seventh_power_scalar_20261206/README.md). The strict first inequality rules them out. For every scalar contact the formal logarithm now gives $v_p(z)-v_p(\nu(H))=v(Z)/2>\mu$; the finite torsion part is killed in taking logarithms. In particular $p^2\mid z$ at every scalar radical prime, $z\ne0$, and $193^{2N+2}\mid z$. For $p\mid M$ the third test gives $x(Q_z)/x(Q_t)\equiv1\pmod p$, hence $(t/z)^2\equiv1\pmod p$ with $t/z$ integral.

## Ordinary comparison with two slopes

Write $s_i=y(U_i)/x(U_i), v_i=y(V_i)/x(V_i)$, $A_i=1/x(U_i), B_i=\overline{1/x(V_i)}$. The cleared quantities are $E_i=S\bar v_i-\bar T_H s_i$ and $N=\gamma s_n-4S$. Three field registers encode the remaining comparison via
$$
 s_t L=(s_t+2S)s_z,\qquad s_n G=4S^2,\qquad
 H_*=L^2-s_z^2+4S^2-4GL.
$$
Whenever the succeeded reciprocal tests make the $s_i$ nonzero,
$$
 H_*=s_z^2\,\Delta(4S/s_n,2S/s_t,2S/s_z),\qquad
 \Delta(a,b,d)=(b+1)^2-2ad(b+1)+d^2-1 .
$$
The rational common receiver stores two slopes $t_0,t_1$ with
$$
 t_1-t_0=16+\tfrac14\operatorname{Tr}\bigl(x(Q_n)+x(Q_t)+x(Q_z)\bigr).
$$
The positive-trace height theorem of the predecessor applies to these three points: equivalently append a fixed fourth nontorsion point to its four-point bound, changing the shift and the maximum by fixed constants. Thus $B^2\ll 1+h(t_0)+h(t_1)$, where $B=\max(1,|n|,|t|,|z|)$. Finite torsion labels can be absorbed in the trace as fixed constants or removed, with finitely many sublists. The source handles torsion translates of the three moving points.

For each of the two contact lists let $h=(32t_j)^2$, $A=(h-77^2)(h-23^2)$, $B'=(h-21^2)(h-75^2)$ and $L'=h-51^2$. The prior 143-coordinate implementation pinned the cube of $h$ and the square of the conic root $d$. Here the retained $h^2$ coordinate makes $A,B'$ affine. The two new quadrics
$$
 d v=L' B',\qquad (z_c-j)d=A v
$$
imply $(z_c-j)d^2=A B'L'$ by multiplication, including $d=0$. A zero $d$ can occur only on one of the fixed contact positions. Every canonical witness avoids all fixed positions and has $d\ne0$, so it lifts with $v=L'B'/d$. This saves one rational coordinate and one row in each list. The ordinary gauge depends on the same conic coordinate $z_c$ as in the predecessor.

At ordinary weight $c$ the four factors, listed by their nonconstant coefficients in ascending powers of $c$, are
$$
\begin{array}{c|rrrr}
&c&c^2&c^3&c^4\\ \hline
0&N^4&B_n^2&-E_n^4&f^4\\
1&E_t^4&A_t^2&-H_*^4&0\\
2&E_z^4&B_z^2&-A_z^2&0\\
3&A_n^2&B_0^2&B_t^2&0 .
\end{array}
$$
Each has constant one. When $v(c)=-\mu<0$ is odd, the first three columns have distinct nonzero classes modulo four. The last has class four modulo eight since $v(f)$ is even. Thus each factor has nonpositive valuation and every unit factor reduces to one. The [joint receiver](../joint_contact_pole_20261206/README.md) forces one slot where their product has valuation $>-\mu/2$. Each nonconstant term in each factor has valuation $>-\mu/2$. All reciprocal abscissae consequently have positive even valuation and each of $E_i,N,H_*$ has positive valuation. These conclusions hold also when a cleared numerator vanishes identically. Divisions by $s_i,\bar v_i$ are made only at the successful slot, where both have negative valuation.

At every good prime with either odd sign of $v(c)$, distinct residue classes again make the minimum unique, including the constant. Consequently each factor has valuation at most zero. If its valuation is zero, it reduces to one. At a consumed prime their product cannot vanish in either slot. Thus the rational norm-and-trace equations recover the physical receiver whenever it is used. A putative boundary with product zero can occur only when both slopes have empty exterior radicals or are fixed contact values; then both heights are bounded, contradicting the scalar anchor and the aggregate height bound for sufficiently large $N$.

Use $k_n=4,k_t=k_z=2$. The same order-four formal logarithm and unit transfer between $\nu(H)$ and $\nu(H)-1$ as in the predecessor yield
$$
 k_i S/s_i\equiv k_i\nu(Q_i)\pmod {p^3}.
$$
Indeed the difference of the primary and alternate ratios is $k_i E_i/(s_i\bar v_i)$ of valuation at least three. The local comparison yields integral ratios before relative formal precision is read as absolute precision. In particular the input numerator gives $\gamma\equiv n\pmod{p^2}$; $H_*/s_z^2$ gives $\Delta(n,t,z)\equiv0\pmod{p^3}$. These are simultaneous congruences for each good prime of either of the two ordinary radicals $M_j$, with no disjointness requirement. A slope equal to a contact has bounded height and can be omitted. For a nonconstant slope the same two-list height estimate gives $h(t_j)\ll1+M_j^{7/6}$. If $\Delta\ne0$, then $M_j^2\le |\Delta|\ll B^3$ gives $B^2\ll1+B^{7/4}$, contradicting the uniform 193 anchor for sufficiently large $N$. If $I=|\operatorname{num}(\gamma-n)|\ne0$ then $M_j\mid I\le(1+B)e^{h(\gamma)}$, so $\log B\ll1+h(\gamma)$. The [Pell descent](../../papers/contact_heights/three_label_pell_20261206/README.md) shows that $\Delta=0$ and the scalar congruences force $\log B\gg j$, $h(\gamma)\ll1+\sqrt{j}\log(2j)$, uniformly in $N$. Hence $I=0$ once the anchor is sufficiently large. Thus $\gamma$ is integral and the input reflection in that note gives $X\in\mathbb Z$.

## Order of integer witnesses

For integral $X$, take $n=\gamma$ divisible by four. Choose a preliminary reference $H_0=[h_0]P$ deep in both slots at the positive scalar places and at 2, 3, 7, with the original carrier's fixed core divisibilities. The Pell exponent can simultaneously make $z,t$ divisible by any prescribed integer and make $t/z\to n$ in the selected completions. Use $Q_n=[n/4]P,\ Q_t=[t/2]P,\ Q_z=[z/2]P$, including an extra factor of two in each requested entry modulus. Both moving points become arbitrarily deep and $x(Q_z)/x(Q_t)\to n^2$. The reference remains fixed during this choice. The input arithmetic gives $v(k_N(n^2-1))\ge\mu$ at every odd positive scalar depth $\mu$. The reference disk and Pell exponent can make the other two tests arbitrarily deep relative to $\mu$. Thus $W_s\equiv1$ in both slots there, the trace tends to two, and $v(b_s)=\mu+v(7/9)$ when $\mu>0$ is odd. At 3 and 7 choose the same sufficiently deep disks as in the arithmetic preparation; at 2, $v_2(R)=14$, $R$ is a square, and $W_s\equiv1\bmod16$ in the local algebra, giving $v_2(\operatorname{Tr}(1/W_s))=1$ and $v_2(b_s)=12$ with odd unit seven. At even scalar depths the valuation of the scalar pole has the parity of $v(7/9)$. For odd negative scalar depths away from 7, reciprocal integrality gives $1+R^{-1}\operatorname{Tr}(1/W_s)$ a unit. Hence the reduced denominator is square. The real bound is automatic for both embeddings. These are the native integer-realization conditions of the scalar preparation.

At 7, $n\equiv1\bmod7$. Inside sufficiently deep formal disks, the two moving abscissae have equal valuation in each slot and their quotient is $1\bmod7$. Their sum has leading coefficient twice a nonzero square at that slot. If the two slot depths coincide, the two leading terms do not cancel because $-1$ is a nonsquare mod 7. The contribution of $Q_n$ is fixed. Thus the shift has negative 7-adic valuation on the chosen cofinal sequence. Over the reals every elliptic abscissa exceeds or equals $-3-\sqrt2$, so the shift exceeds the diameter $77/16$ of the ten contact positions. The original norm-seven Gaussian prime supplier now handles the two disjoint ordinary lists just as in the joint receiver. Apply the source CRT to $H$ last, preserving the scalar disks, and put $U_i=[k_i^{-1}\text{label}_i]H$, $V_i=[k_i^{-1}\text{label}_i](H-P)$. These coefficients are integers on the chosen progression. The prescribed reference residue classes give the formal reciprocal and error depths in the designated ordinary slot; the exact Pell identity gives $v(H_*)\ge2$ there. The good-slot factor product consequently reduces to one at $v(c)=-1$. The opposite inverse product reduces to zero or one, so the reciprocal trace is a unit there. At positive odd $v(c)$ both inverse products are integral and $1+c\operatorname{Tr}(1/W)$ is a unit. These statements include a factor with all nonconstant terms of positive valuation. The canonical common conic and its remaining finite and real boxes are those of the [joint receiver](../joint_contact_pole_20261206/README.md). Choosing $H$ outside a finite set avoids the finite chart exclusions and zero slopes for the canonical assignments. This order keeps every ordinary shift fixed before its primes are selected.

## Coefficient reproduction

Run `python3 -B computation/three_label_abscissa_20261206/build.py` and `python3 -B computation/three_label_abscissa_20261206/check.py`. The symbolic [physical system](physical.py) uses the two ordinary field coordinates in the basis $(1,\sqrt2)$. [Integer weights](weights.json) describe a diagonal rescaling by the common nonzero $c$. Every physical variable equals $c^w$ times its stored coordinate. Each physical row is divided by its recorded power of $c$, and the two additional named lifts are pinned by quadrics. Hyperbolic pairs store $A^2+cB^2$ and $A^2-cB^2$. The partial pair in factor 2 stores $E_z^2+cA_z$. These operations are invertible throughout the guarded chart. Coefficients are cleared independently per row. The [census](census.json) includes the byte length and SHA-256 of the expanded text.
