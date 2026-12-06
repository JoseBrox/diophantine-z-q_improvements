# Three-label quartic on the original elliptic carrier

The [coefficient table](system.json) has 137 total rational variables, including its input, and 116 quadratic rows over integers in the constant parameter $C=193^N$. Squaring and adding the rows gives a quartic. For every sufficiently large fixed even $N$ its rational-zero projection is the integers, using the same modular and prime-supply inputs as the [two-slope predecessor](../joint_contact_pole_20261206/README.md). The threshold is ineffective. The [expanded polynomial](expanded-fixture.txt) at $N=20$ is a coefficient fixture. It has 2,051 monomials and 695 coefficient bits. Its arithmetic projection is asserted only in the sufficiently-large regime.

## Physical coordinates and the scalar comparison

Use $E:y^2=x^3-Dx$ over $K=\mathbb Q(\sqrt2)$, with $D=11-6\sqrt2$, $R_0=(1+\sqrt2,2\sqrt2)$, and $P=2R_0$. Each point is $mR_0+T$ with $T\in E[2]$; write $\nu=m/2$. Rows use the common reference $H$, $f=1/x(H)$, $S=y(H)/x(H)$, $T_H=y(H-P)/x(H-P)$, and $B_0=\overline{1/x(H-P)}$. The [source reference and finite-difference chart](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex) supplies the same two square definitions and six reference rows. In progenitor variable names $x_{50}+2\sqrt2 x_{51}=f^2$, $x_{19}+2\sqrt2 x_{20}=\overline{B_0}^2$.

There are three copies of the finite-difference chart:
$$
 d=(h+s+t)F=hG,\quad D(F+G)=(s-t)h-t^2,\quad 1=d(s-t)-DFG.
$$
They give $U=(1/F,s/F), V=(1/G,t/G)$, $Q=U-V$, and $x(Q)=h(h+s+t)$. The identities $Fs^2+DF^2=Gt^2+DG^2=1$ give $FG\ne0$. The tangent with $F=G$ has $t=-s\ne0$ and the same abscissa by duplication. The $d=0$ branch gives the finite difference $(0,0)$. Write $n=4\nu(Q_n), m=2\nu(Q_m), z=2\nu(Q_z)$ and $t=m+z$. All three labels are integers and $n$ is even.

Use $Y=2401+105\cdot2^{20}X^2$, $r=Y(Y-1)(32Y+343)$, $e=45441143/13824$, $g=1+2X(X-1)$, and $R=(7\cdot193 C^2)r/(r-e)$ from the [three-label arithmetic](../../papers/contact_heights/three_label_pell_20261206/README.md). In the present chart
$$
 \gamma=1+193\cdot3rg/32,\qquad k=2^{20}3^3\cdot7 C,\qquad C=193^N,\quad 2\mid N .
$$
The coefficient 193 is one modulo four, so $\gamma$ is still a positive multiple of four on every integer input, and is now one modulo 193 there. It preserves integrality reflection at every prime other than 193. If $v_{193}(X)=-d<0$, then $v_{193}(Y)=-2d$, $v_{193}(r)=-6d$ and $v_{193}(g)=-2d$, whence $v_{193}(\gamma)=1-8d<0$. The specialized height still gives $h(\gamma)\ll 1+M\log(2M)$ for $X\ne0$, uniformly in $N$, where $M$ is the exterior scalar radical excluding 193. The quadratic input pin is $(\gamma-1)(R-7\cdot193 C^2)=193\cdot3eRg/32$. The two depressed cubic rows use the coefficient of $X^2$ divided by 49 relative to the [159-variable source](../seventh_power_scalar_20261206/README.md). All rational inputs have $R>7\cdot193 C^2$.

In the scalar field put
$$
 Z=x(H)/x(Q_z),\qquad T=k\, x(Q_z)/x(Q_m),\qquad
 W_s=1+R^{-2}f^2+R^{-3}Z^2+R^{-1}T^2 .
$$
The stored field coordinates $Z,RT$ are pinned directly by $x(Q_z)Z=x(H)$ and $x(Q_m)(RT)=Rk x(Q_z)$. Since $x(H)=S^2+Df\ne0$, these equations force both abscissae nonzero. Using the scaled third test removes the field register formerly storing $Z/R$. The scalar chart stores
$$
 J=R^3W_s=R^3+Rf^2+Z^2+(RT)^2,\qquad
 d_s=\operatorname{Nm}(J)+R^2\operatorname{Tr}(J),\qquad
 u_s d_s=d_s-R^2\operatorname{Tr}(J),\qquad 9C^2Rb_s=7u_s^2 .
$$
Both real conjugates of $J$ are positive. Thus $d_s>0$ and
$$b_s=\frac{7}{9 C^2 R(1+R^{-1}\Theta)^2},\qquad \Theta=\operatorname{Tr}(1/W_s),$$
lies strictly between zero and one. The three native equations and the two stored squares are those of the [one-pole receiver](../joint_contact_pole_20261206/README.md).

For $p\mid M$ and at 193 let $\mu=v_p(R)>0$ be odd. Every finite nonzero elliptic abscissa has even valuation, by the integral curve equation at a good unramified prime. The multiplier $k$ has even valuation at all these places, including 193 because $N$ is even. Hence the three nonconstant terms in $W_s$ have distinct nonzero valuation classes modulo four. For either odd sign of $v_p(R)$ this comparison makes $v(W_s)\le0$ and every unit reduces to one. In particular each reciprocal slot is integral.

For $p\mid M$ the multiplier $C$ in the pole is a unit. If both slots had $v(W_s)\le-\mu$ then $v_p(\Theta)\ge\mu$ and $v_p(b_s)$ would be negative odd, forbidden by the native equations. In a successful slot
$$
 v(f)>\mu/2,\qquad v(Z)>\mu,\qquad v(T)>0.
$$
The first two inequalities put $H,Q_z$ in the formal group, with $v_p(z)-v_p(\nu(H))=v(Z)/2>0$, so $p\mid z$. The last puts $Q_m$ deeper than $Q_z$ because $k$ is a unit. The formal logarithm gives $v_p(m/z)>0$ and $t/z\equiv1\pmod p$. Finite torsion translates disappear on taking the formal logarithm after a common integer multiple.

At 193 write $\mu=2N+1$. The numerator of the pole before the squared denominator has valuation $1-2\mu$. Its permitted odd valuation is positive. Hence $v_{193}(1+R^{-1}\Theta)\le-\mu$ and $v_{193}(\Theta)\le0$. Thus at least one slot of $W_s$ is a unit. All three nonconstant terms have strictly positive valuation there:
$$
 v(f)>\mu,\qquad v(Z)>3\mu/2,\qquad v(x(Q_z)/x(Q_m))>\mu/2-N=1/2 .
$$
The finite exceptional reference abscissae in the [seventh-power recovery](../seventh_power_scalar_20261206/README.md) are 193-units at both embeddings. This excludes those strata prior to using the reference index. The formal group now yields $P_N\mid z$ for $P_N=193^{\lfloor3\mu/4\rfloor+1}$ and $t/z\equiv1\pmod {193}$. The finite point $Q_z$ in the formal group is nontorsion, so $z\ne0$ and $|z|\ge P_N$.

## Ordinary comparison with two slopes

Write $s_i=y(U_i)/x(U_i), v_i=y(V_i)/x(V_i)$, $A_i=1/x(U_i), B_i=\overline{1/x(V_i)}$. The cleared quantities are $E_i=S\bar v_i-\bar T_H s_i$ and $N=\gamma s_n-4S$. Three field registers encode the remaining comparison via
$$
 s_m L=(s_m+2S)s_z+2S s_m,\qquad s_n G=4S^2,\qquad
 H_*=L^2-s_z^2+4S^2-4GL.
$$
Whenever the succeeded reciprocal tests make the $s_i$ nonzero,
$$
 H_*=s_z^2\,\Delta(4S/s_n,2S/s_m+2S/s_z,2S/s_z),\qquad
 \Delta(a,b,d)=(b+1)^2-2ad(b+1)+d^2-1 .
$$
The rational common receiver stores two slopes $t_0,t_1$ with
$$
 t_1-t_0=16+\tfrac14\operatorname{Tr}\bigl(x(Q_n)+x(Q_m)+x(Q_z)\bigr).
$$
The positive-trace height theorem of the predecessor applies to these three points: equivalently append a fixed fourth nontorsion point to its four-point bound, changing the shift and the maximum by fixed constants. Thus $B^2\ll 1+h(t_0)+h(t_1)$, where $B=\max(1,|n|,|t|,|z|)$. The size of $t=m+z$ is at most twice the maximum of the two directly represented indices. Finite torsion labels can be absorbed in the trace as fixed constants or removed, with finitely many sublists. The source handles torsion translates of the three moving points.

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
1&E_m^4&A_m^2&-H_*^4&0\\
2&E_z^4&B_z^2&-A_z^2&0\\
3&A_n^2&B_0^2&B_m^2&0 .
\end{array}
$$
Each has constant one. When $v(c)=-\mu<0$ is odd, the first three columns have distinct nonzero classes modulo four. The last has class four modulo eight since $v(f)$ is even. Thus each factor has nonpositive valuation and every unit factor reduces to one. The [joint receiver](../joint_contact_pole_20261206/README.md) forces one slot where their product has valuation $>-\mu/2$. Each nonconstant term in each factor has valuation $>-\mu/2$. All reciprocal abscissae consequently have positive even valuation and each of $E_i,N,H_*$ has positive valuation. These conclusions hold also when a cleared numerator vanishes identically. Divisions by $s_i,\bar v_i$ are made only at the successful slot, where both have negative valuation.

At every good prime with either odd sign of $v(c)$, distinct residue classes again make the minimum unique, including the constant. Consequently each factor has valuation at most zero. If its valuation is zero, it reduces to one. At a consumed prime their product cannot vanish in either slot. Thus the rational norm-and-trace equations recover the physical receiver whenever it is used. A putative boundary with product zero can occur only when both slopes have empty exterior radicals or are fixed contact values; then both heights are bounded, contradicting the scalar anchor and the aggregate height bound for sufficiently large $N$.

Use $k_n=4,k_m=k_z=2$. The same order-four formal logarithm and unit transfer between $\nu(H)$ and $\nu(H)-1$ as in the predecessor yield
$$
 k_i S/s_i\equiv k_i\nu(Q_i)\pmod {p^3}.
$$
Indeed the difference of the primary and alternate ratios is $k_i E_i/(s_i\bar v_i)$ of valuation at least three. The local comparison yields integral ratios before relative formal precision is read as absolute precision. In particular the input numerator gives $\gamma\equiv n\pmod{p^2}$; $H_*/s_z^2$ gives $\Delta(n,t,z)\equiv0\pmod{p^3}$. These are simultaneous congruences for each good prime of either of the two ordinary radicals $M_j$, with no disjointness requirement. A slope equal to a contact has bounded height and can be omitted. For a nonconstant slope the same two-list height estimate gives $h(t_j)\ll1+M_j^{7/6}$. If $\Delta\ne0$, then $M_j^2\le |\Delta|\ll B^3$ gives $B^2\ll1+B^{7/4}$, contradicting the uniform 193 anchor for sufficiently large $N$. If $I=|\operatorname{num}(\gamma-n)|\ne0$ then $M_j\mid I\le(1+B)e^{h(\gamma)}$, so $\log B\ll1+h(\gamma)$. The [Pell descent](../../papers/contact_heights/three_label_pell_20261206/README.md) now uses the anchor as well as the exterior radical. Put $y=t+1-nz$ and $a=|n|$. Since $\Delta=0$ and $|z|>1$, the even integer $n$ has $a\ge2$. For every $p\mid193M$ one has $p\mid z$, $t/z\equiv1$, and $y\equiv1\pmod p$. It follows that $(y-1)/z=(n^2-1)z/(y+1)\equiv0\pmod p$, so $n\equiv1\pmod p$. Thus $a\ge M-1$.

Write $|z|=U_j(a)$, the second coefficient of $(a+\sqrt{a^2-1})^j$, with $j\ge1$. At the odd primes $p\ge5$ dividing $193M$, the binomial expansion gives $v_p(U_j(a))=v_p(j)$, since $p\mid a^2-1$ and $p\nmid a$. In detail the first term is $j a^{j-1}$, and each term with coefficient $\binom j{2l+1}$ for $l\ge1$ has strictly larger valuation by $l>v_p(2l+1)$. Consequently $P_N M\mid j$, with 193 excluded from $M$. For $j\ge2$, $U_j(a)\ge(a+\sqrt{a^2-1})^{j-1}$ by the geometric series. Hence
$$
 \log B\gg j\log a\gg P_N M\log(2M).
$$
Together with $h(\gamma)\ll 1+M\log(2M)$, this contradicts the upper bound from $I\ne0$ uniformly for sufficiently large even $N$. Therefore $\gamma=n$ and the input reflection gives $X\in\mathbb Z$. The case $X=0$ is already integral.

## Order of integer witnesses

For integral $X$, take $n=\gamma$ divisible by four. Choose a preliminary reference $H_0=[h_0]P$ deep in both slots at the positive scalar places and at 2, 3, 7, with the original carrier's fixed core divisibilities. The Pell exponent can simultaneously make $z,t$ divisible by any prescribed integer and make $t/z\to n$ in the selected completions. Use $Q_n=[n/4]P,\ Q_m=[(t-z)/2]P,\ Q_z=[z/2]P$, including an extra factor of two in each requested entry modulus. Both moving points become arbitrarily deep and $x(Q_z)/x(Q_m)\to(n-1)^2$. The code retains letter t in variable names for the point now representing $m=t-z$. The reference remains fixed during this choice. For an odd prime other than 193 with $\mu=v_p(R)>0$, one has $v_p(k(n-1)^2)>\mu/2$. Indeed at $p\ne3,7$ the input is integral and $\mu\le v_p(r)$, while $v_p(n-1)\ge v_p(r)$. At 7 one has $\mu=1+v_7(r)$ and $v_7(k)=1$. At 3 the denominator of $e$ gives $\mu=v_3(r)+3$; the extra factor 3 in $n-1$ and $v_3(k)=3$ suffice. At 193 one has $v_{193}(k(n-1)^2)\ge N+2>\mu/2$. The reference disk and Pell exponent can make the other two tests arbitrarily deep relative to $\mu$. Thus $W_s$ reduces to one in both slots and $\Theta$ is a unit there. At positive depth the resulting valuation of $b_s$ is $\mu+v_p(7/9)$ away from 193, and exactly one at 193. At 2 the input has $v_2(R)=14$ and $R$ is a square. The factor $k$ has depth 20, so $R^{-1}T^2$ is divisible by $2^{26}$ in the prepared disks, and the reference and Pell power can ensure $W_s\equiv1\bmod16$. This gives $v_2(\Theta)=1$ and $v_2(b_s)=12$ with odd unit seven, unchanged by the odd square $C^2$. At all other even depths the valuation of the scalar pole is even. At negative odd scalar depth its two reciprocal slots are integral and $1+R^{-1}\Theta$ is a unit: here $p$ lies outside $2,3,7,193$, and the abscissa valuation test applies with the opposite odd sign. The denominator is therefore square. The real bound is automatic. These are the native integer-realization conditions of the scalar preparation.

At 7, $n\equiv1\bmod7$. As $m/z\to n-1$, its eventual 7-adic valuation is $v_7(n-1)>0$. In each of the two deep formal slots $Q_m$ is strictly deeper than $Q_z$. Its abscissa is the unique leading term from these two points at that slot, and its leading unit is a square by the formal expansion. If the depths of $Q_m$ at the two slots coincide, their leading terms do not cancel because $-1$ is a nonsquare modulo 7. The contribution of $Q_n$ is fixed. Thus the shift has negative 7-adic valuation on the chosen cofinal sequence. Over the reals every elliptic abscissa exceeds or equals $-3-\sqrt2$, so the shift exceeds the diameter $77/16$ of the ten contact positions. The original norm-seven Gaussian prime supplier now handles the two disjoint ordinary lists just as in the joint receiver. Apply the source CRT to $H$ last, preserving the scalar disks, and put $U_i=[k_i^{-1}\text{label}_i]H$, $V_i=[k_i^{-1}\text{label}_i](H-P)$. These coefficients are integers on the chosen progression. The prescribed reference residue classes give the formal reciprocal and error depths in the designated ordinary slot; the exact Pell identity gives $v(H_*)\ge2$ there. The good-slot factor product consequently reduces to one at $v(c)=-1$. The opposite inverse product reduces to zero or one, so the reciprocal trace is a unit there. At positive odd $v(c)$ both inverse products are integral and $1+c\operatorname{Tr}(1/W)$ is a unit. These statements include a factor with all nonconstant terms of positive valuation. The canonical common conic and its remaining finite and real boxes are those of the [joint receiver](../joint_contact_pole_20261206/README.md). Choosing $H$ outside a finite set avoids the finite chart exclusions and zero slopes for the canonical assignments. This order keeps every ordinary shift fixed before its primes are selected.

## Coefficient reproduction

Run `python3 -B computation/three_label_abscissa_20261206/build.py` and `python3 -B computation/three_label_abscissa_20261206/check.py`. The symbolic [physical system](physical.py) uses the two ordinary field coordinates in the basis $(1,\sqrt2)$. [Integer weights](weights.json) describe a diagonal rescaling by the common nonzero $c$. Every physical variable equals $c^w$ times its stored coordinate. Each physical row is divided by its recorded power of $c$, and the two additional named lifts are pinned by quadrics. Hyperbolic pairs store $A^2+cB^2$ and $A^2-cB^2$. The partial pair in factor 2 stores $E_z^2+cA_z$. These operations are invertible throughout the guarded chart. Coefficients are cleared independently per row. The [census](census.json) includes the byte length and SHA-256 of the expanded text.
