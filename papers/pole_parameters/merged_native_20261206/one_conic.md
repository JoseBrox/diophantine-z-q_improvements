# One rational conic for the scalar and two ordinary prime lists

The [three-label abscissa source](../../../computation/three_label_abscissa_20261206/README.md) admits a single native pole with two different local tests. Pair both ordinary squareclasses with the scalar squareclass. A change of the difference between the slopes guarantees that at each scalar prime at least one of the paired classes has odd valuation. This works for arbitrary rational solutions, including intersections of the original contact sets. The local theorem below describes the selector and its rational conic. The global transfer is conditional on retaining the point, height, prime-supply and preparation interfaces of the cited chart. A physical table below 130 variables remains open.

## Input, points and conic

Use $B_X=1+X^2$ in place of $X$ everywhere in the original scalar and input polynomial, and put
$$
 Y=2401+105\cdot2^{20}B_X^2,\quad r=Y(Y-1)(32Y+343),\quad
 F=346\cdot193\,r,\quad D=F+1/F,\quad
 \gamma=1+(579/32)r(1+2B_X(B_X-1)).
$$
The old [integrality-reflection calculation](../../../computation/three_label_abscissa_20261206/README.md) gives $\gamma\in\mathbb Z\Longrightarrow B_X\in\mathbb Z\Longrightarrow X\in\mathbb Z$. Integer inputs give $4\mid\gamma$. Always $F>0$. At 193, $v(F)$ is odd. For $193$-integral $X$ this follows by the [193-residue check](../../../computation/seventh_power_scalar_20261206/README.md) at the old scalar parameter $B_X/7$. If $v_{193}(X)=-l<0$, then $v_{193}(r)=-12l$. In particular $F$ is never a rational square.

Use the predecessor's seven points, differences $Q_n,Q_m,Q_z$, integral labels $n,m,z$, and $t=m+z$. Write $B=\max(1,|n|,|t|,|z|)$ and
$$
 A=\tfrac14\operatorname{Tr}(x(Q_n)+x(Q_m)+x(Q_z)),\qquad
 t_1-t_0=16+D+A^2 .
$$
Take the same six factors in each slope $t_j$, with product $G_j=\prod_{b\in\{-77,23,21,-75,51,77\}}(32t_j-b)$. Impose
$$
 (w-j)d_j^2=FG_j\quad(j=0,1),\qquad
 c=\frac{(w-25/16)^2(w-9/16)}{w(w-1)}\ne0 .
$$
This uses the original [two-list conic and simple poles](../../../computation/joint_contact_pole_20261206/README.md). Its cleared equation excludes $w=0,1$; guard nonzero $c$. At an exterior prime where $v(F)$ is odd, $v(D)=-|v(F)|$ is negative and odd. Since $A^2$ has even valuation or is zero, $t_1-t_0$ has negative valuation. At least one slope therefore has a denominator. Its six-factor product is nonzero of even valuation. The corresponding $FG_j$ has odd valuation, so $v(w-j)$ is odd and $v(c)<0$ is odd. This argument also covers the other slope being an exact contact. The same conclusion holds at 193, whose residues separate the branch values of $c$. At an ordinary contact with $v(F)$ even, the nonzero contact product of odd valuation produces the same implication. If a slope is an exact contact, omit just its height radical and use its bounded height.

For scalar extraction let $M$ be the five-contact radical of $Y$ outside the previous fixed primes and $173,193,311,359$. Outside these primes a denominator of $Y$ has even valuation, $Y-2401$ has even valuation, and distinct numerator factors cannot have simultaneous positive valuation. Thus an odd $v(F)$ is precisely a positive odd contact of $r$, and $\gamma\equiv1\bmod p$ there. The [split height estimate](../../contact_heights/split_contact_specialization_20261206/README.md), including at $M=1$, gives $h(F)+h(\gamma)\ll M(1+\log M)$: charge back the finitely many excluded primes and apply the rational polynomial height bounds to $Y,B_X$. Enlarge the fixed ordinary exceptional set to contain the scalar exceptions. All implicit constants in this note are independent of $N,X$.

## Local selector theorem

Put $u=d_0+d_1$ and set
$$
 L_o=\frac{1-cF}{1+cF},\qquad L_s=\frac{F-u^2}{F+u^2}.
$$
Clear the two equations with their denominators. The first excludes $1+cF=0$ and the second denominator is positive. At any odd $v(F)$, the valuations of $F$ and $u^2$ differ, so $v(L_s)=0$. At even $v(F)$ and odd $v(c)$, one likewise has $v(L_o)=0$ outside 2. These identities include $u=0$.

Write $O$ for the product of the predecessor's three ordinary field factors, with the same elliptic error and reciprocal entries, at weight $c$. Define
$$
 Z=x(H)/x(Q_z),\qquad T=173^2\,x(Q_z)/x(Q_m),\qquad
 V=193^{-2N}D^4 Z,\qquad f=1/x(H),
$$
$$
 S=1+c^2 f^2+cV^2+c^3T^2,\qquad
 \Psi=1+c[L_o(O-1)]^2+c^2[L_s(S-1)]^4 .
$$
Impose the predecessor's nonzero abscissa guards for these quotients. The real and conjugate coordinates use the same real quadratic elliptic carrier. The ordinary native pole alone receives
$$
       s=1+c\,\operatorname{Tr}(1/\Psi),\qquad b=7c/(9s^2).
$$
The [projective pole chart](../projective_native_20261206/README.md) gives $2v(s)<v(c)$ for exterior odd $v(c)$, using its cleared norm-and-trace row. At a consumed prime with $v(c)=-\delta<0$ odd, the last two nonconstant terms of $\Psi$ have respectively odd valuation and valuation $2\bmod4$ in every unramified slot. Thus they cannot tie each other or the constant, $\Psi$ is nonzero, and all reciprocal slots are integral. The trace row gives one slot with $v(\Psi)>-\delta/2$. There
$$
 v(L_o(O-1))>\delta/4,\qquad v(L_s(S-1))>3\delta/8 .
$$
Where $v(F)$ is even this forces $v(O-1)>0$. The old three factors each have nonpositive valuation and unit factors reduce to one. All three must therefore be units in this slot. The [ordinary point comparison](../../../computation/three_label_abscissa_20261206/README.md) gives both $p^4\mid\Delta$ and $p^2\mid I$, where
$$
 \Delta=(t+1)^2-2nz(t+1)+z^2-1,\qquad I=|\operatorname{num}(\gamma-n)|.
$$
Where $v(F)$ is odd, including 193, $v(L_s)=0$, so $v(S-1)>0$. The three nonconstant terms of $S$ have distinct nonzero valuations modulo four. The valuations of $f,T,V$ are even at 193 and at scalar contacts because abscissa valuations are even and the rational factors in $T,V$ are squares. Hence all three terms have positive valuation. We obtain $v(f)>\delta,\ v(V)>\delta/2,\ v(T)>3\delta/2$. The first two put $H,Q_z$ in the formal group. The [reference exclusions and relative formal logarithm](../../../computation/three_label_abscissa_20261206/README.md) yield $v_p(z)-v_p(\nu(H))=v(Z)/2$. At 193 the exceptional reference abscissae are units, hence excluded; a finite nonzero formal point is nontorsion here. At $p\mid M$, $v(Z)>4|v(F)|$, which is even on its left. Thus $p^3\mid z$. At 193 we similarly have $v_{193}(z)\ge N+3$. At these primes $173$ is a unit and $v(T)>0$ implies $Q_m$ is deeper than $Q_z$ and $t/z\equiv1\bmod p$. With $P_N=193^{N+3}$ this gives
$$
              0\ne z,\qquad P_N M^3\mid z,t,\Delta .
$$
In particular division by $\Psi$ is justified for every solution at 193 and its global quadratic-field norm is nonzero.

## Conditional height transfer

Suppose the predecessor’s point chart and formal ratio recovery, its constant-weight trace bound, and the six-contact modular bound hold for the displayed inputs, with uniform constants independent of $N$. Then all sufficiently large fixed $N$ force integer inputs. Indeed the trace bound gives $B^2\ll1+h(A)$. The shift now gives $2h(A)\le h(t_0)+h(t_1)+2h(F)+O(1)$. From $B\ge P_NM^3$, the contribution $1+h(F)$ is $o(B^2)$ uniformly as $N\to\infty$. The same six-position modular bound gives $h(t_i)\ll M_i^{7/3}$, also for an exact contact with $M_i=1$. At any lost ordinary prime dividing $M$, the scalar comparison has already given $p^3\mid\Delta$. Therefore, if $\Delta\ne0$, then $M_i^4\mid M\Delta$. From $|\Delta|\le10 B^3$ one deduces $B^2\ll B^{7/4}M^{7/12}$ and $B\ll M^{7/3}$. This contradicts $B\ge P_N M^3$ for all sufficiently large fixed $N$.

With $\Delta=0$, the [Pell descent](../../../computation/three_label_abscissa_20261206/README.md) gives $n\equiv1\bmod 193M$ and $|z|=U_j(|n|)$ with $P_NM^3\mid j$. Thus $p\mid I$ even at a lost ordinary prime since $\gamma\equiv1\bmod M$. If $I\ne0$, then $M_i^2\mid MI$ and $I\le (1+B)e^{h(\gamma)}$. The height inequality first absorbs $h(F)$ as above and gives $\log B\ll1+h(\gamma)+\log M$. On the other hand the positive coefficients of the Pell powers give $\log B\ge(P_N M^3/8)(1+\log M)$ as in the [quantitative Pell bound](../../../computation/three_label_specified_20261206/endpoint.md). These inequalities are incompatible for large fixed $N$. Therefore $\gamma=n$ and $X$ is integral.

## Local boxes and conditional rational realization

For integer $X$, $F$ is a square in the four completions at $2,3,5,7$. At 2, $v_2(r)=5$ and $r/2^5\equiv5\bmod8$; the unit of $346=2\cdot173$ is 5 modulo 8. At 3, $B_X$ is a unit, $v_3(Y-1)=v_3(32Y+343)=1$, and both normalized units are $1\bmod3$. At 5 these two valuations are both one when $5\nmid B_X$ and both two otherwise. Their normalized unit product is $2$ times a square modulo 5 in each case; $193\equiv3\bmod5$, $346\equiv1\bmod5$. At 7, $B_X$ is a unit since $-1$ is nonsquare. Then $v_7(Y)=v_7(32Y+343)=1$ and the unit of $r$ is $-32$ times a square. Here $346\equiv3\bmod7$ and $193\equiv4\bmod7$. All four squareclasses follow.

For the conditional reverse implication retain the predecessor’s finite-index Pell/elliptic preparation, its simultaneous prime supplier allowing finite base enlargement and its final reference CRT. Under these hypotheses fix $n=\gamma$ and prepare $H$ at all odd-valuation primes of the fixed positive integer $F$, as well as the original core places. Then choose the Pell power so that $Q_z,Q_m$ are sufficiently deep at these places, with $m/z\to n-1$, while $H$ is in its prescribed disks. This can satisfy every lower bound on the depths of $f,V$. At 7 the moving $Q_m$ dominates $Q_z$ in each slot since $7\mid n-1$, and the fixed $Q_n$ is bounded. Its two abscissas have square leading units and cannot cancel in the trace because $-1$ is nonsquare. Hence $v_7(A)$ tends to minus infinity along the chosen preparation. The real shift is greater than the list diameter because $F>0$, and $v_7(16+D+A^2)<0$ eventually. Both shifts and all three points are fixed before the [Gaussian prime supply and reference CRT](../../../computation/joint_contact_pole_20261206/README.md). Include the support of $F$ in the finite base. Its valuation at 7 is even. Reciprocity and the source's Gaussian ray conditions make $F$ a local square at each selected prime: the selected rational primes are $1\bmod8$ and $1$ at the other odd base primes except 7. The six cross-differences give the opposite list a local square exactly as in the two-list proof. The selected prime lists are disjoint from the support of $F$; their squareclasses represent $G_j$. Use the source's large-slope boxes at the support of $F$ and the fixed places to make both $G_j$ local squares there. Complete the CRT for $H$ in the source order.

The conic requires $(FG_0,-FG_1)=1$. At odd-valuation primes of $F$ it reduces to $(F,-F)=1$ because both $G_j$ are local squares. At selected primes use the local squareness of $F$ and the opposite list with $-1$ square. At the dyadic and fixed small places all three arguments are squares as needed; at other odd primes with even valuations the Hilbert symbol is trivial. The real weights are positive. The conic has a rational point by Hasse–Minkowski and weak approximation meets the following simultaneous boxes, with $w,d_0,d_1$ varying.

* At each odd-valuation $p\mid F$, set $\mu=v_p(F)>0$. These primes exceed 7. There is a local $w$ arbitrarily close to a root of $Fc(w)=1$ with $v(w)=-\mu$. Indeed setting $s=Fw$ gives the equation $(s-aF)^2(s-m_0 F)=s(s-F)$, with $a=25/16,\ m_0=9/16$. Its root $s=1\bmod p$ is simple, since the reduction is $s^2(s-1)$. Thus $w$ and $w-1$ have squareclass $F$ and both conic roots exist. Varying $w$ makes $L_o$ arbitrarily small; $L_s$ is always a unit. Here $v(c)=-\mu$. At $p\ne173,193$, $v_p(n-1)\ge v_p(r)=\mu$. At 173, the multiplier in $T$ gives $v_p(T)\ge2+2v_p(r)=2\mu$, and at 193 one has $\mu=1,\ v_p(n-1)\ge1$. The limiting elliptic ratio gives $v(T)\ge2\mu$ at both slots. Prepare $f,V$ so that each nonconstant term of $S$ has valuation at least $\mu$. Then $c^2[L_s(S-1)]^4$ is in $p$. The other term can be made arbitrarily small by $L_o$; all point coordinates and the dominant depth of $c$ are fixed there. Both $\Psi$ slots reduce to one.
* At a selected $p$ of list $j$, $v_p(FG_j)=1$, and $H_k=FG_k$ for $k=1-j$ is a unit square. Take $u=d_j+d_k$ close to a square root of $F$. Indeed let $u_*$ be either such root. Modulo $p$ choose $d_k$ with $(j-k)d_k^2=H_k$, choosing its sign so $d_k\ne u_*\bmod p$. Then $d_j=u_*-d_k$ is a unit, $w=j+FG_j/d_j^2$, and the equation $(j-k+FG_j/(u_*-d_k)^2)d_k^2=H_k$ lifts by Hensel: its derivative reduces to $2(j-k)d_k\ne0$. Perturb $u_*$ in this disk. This yields $v(c)=-1$, $v(L_o)=0$ and arbitrarily deep $L_s$. The good ordinary slot has $O\equiv1\bmod p$. Both variable contributions to $\Psi$ at that slot have positive valuation. The opposite reciprocal is zero or one modulo $p$ by the two valuation classes in $\Psi$.
* At $2,3,5,7$ and at the real place one may take $w$ near $a=25/16$, where $a$ and $a-1$ are squares and $c/(w-a)^2$ tends to $(16/15)^2$. Thus $c$ can be an arbitrarily small square, positive over the reals. The pole satisfaction follows with $\Psi\to1$ and both masks bounded. For $L_s$, $F+u^2$ can be kept nonzero at the limiting conic point by choosing signs: at least one squared value $(d_0\pm d_1)^2$ differs from $-F$ since $d_0d_1\ne0$. At other fixed odd primes with even $v(F)$ no delicate bound is required for the square denominator away from 7. A local point with even negative $v(w)$, $[w]=[F]$, exists there when both $G_j$ are locally square.
* At every other prime an odd negative $v(c)$ would force odd valuation of $w$ or $w-1$ at a separated branch. The conic therefore places it in a selected list or in the support of the squareclass of $F$. A positive odd $v(c)$ gives integral reciprocal $\Psi$ at both slots directly from its two valuation classes. At negative odd $v(c)$ in the prepared boxes, the trace is a unit (one plus zero or one modulo an odd prime), so $v(b)=-v(c)>0$ outside $2,3,7$. At even $v(c)$ the valuation of $b$ is even outside these fixed primes. The real and small-place boxes ensure $0<b<1$, dyadic class 7 and adequate depth, including positive $v_7(b)$ when it is odd.

Under the stated preparation hypotheses, weak approximation and the [native realization theorem](../projective_native_20261206/README.md) supply one pole for every integer input. All inessential zero-denominator exclusions can be made in the strict real box. The case $F+u^2$ also has global positivity.

## Quadratic bookkeeping

With $F,c,d_0,d_1$ already present, the two masks take four ordinary coordinates in a direct quadratic circuit: store $cF,(d_0+d_1)^2,L_o,L_s$. The two mask rows then have degree two. $D$ takes one coordinate with $F(D-F)=1$. The shift uses one rational coordinate for $A$, and $D^4$ uses two more for its squares. Each product or square of field expressions in the wrapper requires up to two rational output coordinates. The separate predecessor scalar native surface, trace receiver and norm account for nine deleted coordinates. These are component counts. After the input, point, field product and diagonal rescaling rows have been compiled, a complete physical census is still needed to decide whether this saves any coordinates relative to 130. The two selector identities and the conic lifting argument require no further hypotheses beyond those displayed. The physical variable target and the full source integration remain open.
