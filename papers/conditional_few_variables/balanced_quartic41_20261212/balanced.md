# A balanced reference and three affine comparisons

This supplies the receiver arithmetic for the linear secant and the isogenous source. Use the paired-point and ordered prime-packet inputs of the compact quartic audit at repository head `100ebd6c133b375406cf87cf65b729d2703e33cf`. The construction of the paired elliptic points originated in Gabe Conant's supplied notes with Astra 6.2. The two Astra 6.3 research agents working on the [secant](secant.md) and receiver developed the linear chart and the balanced comparison. This note gives a simultaneous equal-depth CRT, the affine comparison reduction and the separate zero branch. See the [main proof](README.md) for the polynomial gate and inert place.

Write $K=\mathbf Q(\rho)$, $\rho^2=2$, $a_0=1+\rho$, $b=4-2\rho$, $\delta=a_0-b^2$, $D=a_0\delta=11-6\rho$. Let $R=(a_0,a_0b)$ be the step on $y^2=x^3-Dx$ and $T_0=(0,0)$. For a point $Y$ away from $O,T_0$, use $S_Y=y(Y)/x(Y)$ and $f(Y)=1/x(Y)$. The reference coordinates of $H,H-R$ satisfy
\[
 S=S_H,\quad T=S_{H-R},\quad B=A+S+T,\quad
 E=-A-T-b,\quad V_0=S+A+b,\quad
 AB=a_0,\quad EV_0=\delta .
\]
In particular $f(H)=AE/D$ and $f(H-R)=BE/D$. The two useful slope identities are
\[
        S=B+b+E,\qquad T=-A-b-E.
\]
Write $W_0=A+B+b$. Thus $W_0-S=A-E$ and $W_0+T=B-E$.

Use the linear secant coordinates $s,t,h,w,a,z$ and put $p_s=h+s+t$, $r=-h-t-Dw$. For nonzero input $X$ these recover the points $U,V$ and $A_*=U-V$ with
\[
 s=XS_U,\quad t=XS_V,\quad r=XS_{A_*},\quad
 a=p_sh=X^2x(A_*),\quad hw=X^2 f(U),\quad p_sw=X^2 f(V).
\]
Here $a\ne0$. Let $m$ denote the signed free label of $A_*$. The only two additional raw scalar registers are
\[
     uM=\operatorname{Nm}(E),\qquad
     R_* = M+\operatorname{Nm}(A)+2\operatorname{Nm}(B).
\]
These are rational quadrics. Since $EV_0=\delta\ne0$, they force $u\ne0$ on every solution, including zero input. Define three affine rational expressions $C_0,C_1,J$ by
\[
     C=C_0+\rho C_1=s+h-W_0,\qquad J=\operatorname{Tr}(p_s-B).
\]
Equivalently $C=p_s+h+r+Dw-W_0=p_s-t-W_0$.

## 1. Simple-prime implication

At a good comparison prime outside fixed support assume $v_p(u)=1$, $X$ a unit, and $A_*$ reducing to neither $O$ nor $T_0$ in either slot. Suppose
\[
          v_p(R_*)\ge0,\quad v_p(J)\ge0,\quad
          v_p(C_0),v_p(C_1)\ge1.                              \tag{1}
\]
Then
\[
                        X\equiv m\pmod{p^2}.                   \tag{2}
\]
In particular this criterion also covers $m=0$. No nonvanishing assumption on $r$ or its trace is required.

Indeed $\operatorname{Nm}(A)\operatorname{Nm}(B)=\operatorname{Nm}(a_0)=-1$. The valuations of $\operatorname{Nm}(A)$ and $\operatorname{Nm}(E)$ have the same parity since $AE=D f(H)$ has even valuation in each slot by the curve equation. Thus the valuation of $M$ has parity opposite to that of both other summands. A negative minimum in $R_*$ is unique. Integrality forces $\operatorname{Nm}(A)$ to be a unit and $\operatorname{Nm}(E)$ to have positive valuation. Consequently both $\operatorname{Nm}(f(H))$ and $\operatorname{Nm}(f(H-R))$ have the same positive valuation. Positive reciprocal valuation means formal reduction. The two references cannot be formal in the same slot, since the step is nonformal there. Thus the prime is split. Orient its slots so that $H$ is formal in slot 1 and $H-R$ in slot 2. In the opposite slots they reduce to $R,-R$ respectively and have unit abscissae. The equal norm valuations show that their positive formal depths coincide, say $d$. It follows that
\[
       (v_1(A),v_2(A))=(d,-d),\qquad
       (v_1(B),v_2(B))=(-d,d),\qquad
       (v_1(E),v_2(E))=(d,d).
\]
In particular $v_i(W_0)=-d$ for each slot, $v_1(W_0-S)\ge d$ and $v_2(W_0+T)\ge d$.

Consider one of the slots. Write $\beta_Y=\tfrac12 v(f(Y))$ for each of $Y=U,V$. A positive value means depth $\beta_Y$ at $O$, and a negative value means depth $-\beta_Y$ at $T_0$, by translation by $T_0$. A zero value means a unit abscissa and an integral slope. As $A_*$ avoids $O,T_0$, at most one of $\beta_U,\beta_V$ is nonzero. Since $a$ is a unit the secant identities give
\[
    v(h)=\beta_U-\beta_V,\qquad v(p_s)=\beta_V-\beta_U,\qquad
    v(w)=\beta_U+\beta_V .
\]
The following alternatives account for all pole and cancellation cases.

* If $\beta_U=\beta_V=0$, then $s+h$ is integral.
* If $\beta_U<0$, then $p_s$ has positive valuation, $t$ is integral and $s+h=p_s-t$ is integral. If $\beta_V<0$, then $h$ has positive valuation, $s$ is integral and $s+h$ is integral.
* If $\beta_U>0$, then $h$ has positive valuation $\beta_U$, so $s+h$ has valuation $-\beta_U$ and agrees with $s$ to depth $\beta_U$.
* If $\beta_V>0$, then $p_s$ has positive valuation $\beta_V$, so $s+h=p_s-t$ has valuation $-\beta_V$ and agrees with $-t$ to depth $\beta_V$.

By (1), $C$ has positive valuation in both slots. Since $W_0$ has pole depth $d$, each slot must therefore have either $U$ or $V$ formal of depth exactly $d$. If $U$ were formal in both, then in slot 1 the identity
\[
               p_s-B=C+t+A+b
\]
would make $p_s-B$ integral, whereas in slot 2 it would have a pole of depth $d$ since $p_s$ is polar and $B$ has positive valuation. This contradicts integrality of $J$. If $V$ were formal in both, $p_s$ would have positive valuation in both, so $p_s-B$ would have a pole only in slot 1, again impossible. This leaves precisely two possibilities.

If $U$ is formal in slot 1 and $V$ in slot 2, the positive-depth agreements above give $v_1(s-S)>0$ and $v_2(t-T)>0$. If $V$ is formal in slot 1 and $U$ in slot 2, they give $v_1(t+S)>0$ and $v_2(s+T)>0$. In the second case both comparisons use input multiplier $-X$.

To check the integer labels, write $k,j_U,j_V$ for the free labels of $H,U,V$. On a formal pair $Y,Z$ of common depth $d$, if $v(\xi S_Y-S_Z)>0$ for a unit $\xi$, then $S_Z/S_Y\equiv\xi\bmod p^{d+1}$. The formal parameter is $-1/S$ and the formal logarithm agrees with it to relative precision at least four at the good primes $p>5$. Hence $\log_E(Y)/\log_E(Z)\equiv\xi\bmod p^2$. If the labels are $j,k'$ then $k'\log_E(Y)=j\log_E(Z)$ by doubling to kill all torsion. This proves $j\equiv k'\xi\bmod p^2$ without dividing by the label. The formal references are nonidentity and nontorsion here. In the first assignment $j_U\equiv kX$, $j_V\equiv(k-1)X$. In the second $j_V\equiv-kX$, $j_U\equiv-(k-1)X$. Both give $m=j_U-j_V\equiv X$ modulo $p^2$.

## 2. Matched depths in the ordered packet

On a canonical integer input $X=n\ne0$, select the source difference $[n]R$ before the packet, and the smooth contact parameters and eight primes as in the main proof. In particular $p_i=N_0-D_0^2r_i w_0^2$ for the eight fixed shifts at this input, with $N_0/w_0^2$ arbitrarily large. Demand that the largest selected prime be less than twice the smallest. This is possible since the ratios tend to one. Demand also that the selected primes exceed the fixed congruence modulus for the prescribed regular patches and every fixed exclusion, with the smallest prime at least 23. Include the support of $R,[n]R$ and $n$ in the exclusions. By Hasse each annihilator $c_{i,j}=\#E_j(\mathbf F_{p_i})/4$ of the step in the two slots is strictly less than the smallest selected prime. These annihilators are legitimate by the halving and ray verification in the carrier audit.

For each selected prime let $\epsilon_j\ge1$ be the depth of $[c_{i,j}]R$ in the formal group of its slot. It is finite since $R$ is nontorsion. The original CRT chooses $k$ divisible by $c_{i,1}$ and $k-1$ divisible by $c_{i,2}$. The formal parameter has the same valuation as the formal logarithm, so the two desired depths at $H=[k]R,H-R$ are
\[
  \epsilon_1+v_{p_i}(k),\qquad \epsilon_2+v_{p_i}(k-1).
\]
If $\epsilon_1<\epsilon_2$ prescribe $k\equiv p_i^{\epsilon_2-\epsilon_1}\pmod{p_i^{\epsilon_2-\epsilon_1+1}}$. If $\epsilon_1>\epsilon_2$ prescribe $k\equiv1+p_i^{\epsilon_1-\epsilon_2}\pmod{p_i^{\epsilon_1-\epsilon_2+1}}$. If equal take $k\equiv 2\pmod{p_i}$. These additional prime powers are pairwise coprime and prime to the entire old modulus. Both depths now equal $d_i=\max(\epsilon_1,\epsilon_2)$. The real regular-patch argument applies on every resulting finite-index progression. No uniform upper bound for the depth of an annihilator is required.

For $H=[k]R$, $U=[n]H$, $V=[n](H-R)$, in the chosen slots $U,V$ are formal at the same depths $d$ as the corresponding references. In the opposite slots they reduce to $[n]R,-[n]R$ with unit abscissae. The formal comparison gives $v_1(s-S),v_2(t-T)\ge3d$. In slot 1 both $h$ and $W_0-S$ have valuation at least $d$; in slot 2 the same holds for $p_s$ and $W_0+T$. It follows that $v_i(C)\ge d$ in both slots, hence $v_p(C_0),v_p(C_1)\ge d$ by the good split basis. In slot 1 $p_s-B=C+t+A+b$ is integral. In slot 2 both $p_s$ and $B$ have positive valuation. Thus $J$ is integral, $v_p(M)=2d-1$, and $R_*$ is integral. At the prepared places and over the reals the point coordinates are bounded on the regular patches, $1/u\to0$, and $M$ tends to zero, so all four test quantities stay bounded there.

## 3. Zero input with nonzero contact

At $X=0$, fix $r=1$, $a=1$, $z=w=0$ before choosing the source and packet. Both isogenous source formulas still satisfy the required real lower bound, and the summand involving the weight has positive depth at both fixed inert primes. The real lower bound puts the source in the required open. Use the same packet and balanced CRT for $H$ with just the reference-point exclusions. There is no need to identify a genuine difference point at zero.

For any $p_s\in K^\times$ put $h=1/p_s$, $s=p_s+1$, $t=-h-1$. Then $p_s=h+s+t$, $r=-h-t-Dw=1$, and $(s-t)h-t^2=hp_s-1=0$. Thus all four secant rows hold identically with $X_2=0$. Choose $p_s$ by weak approximation in $K$ so that at every selected first slot
\[
          v_1(p_s-(W_0-1))\ge d,
\]
and at every selected second slot
\[
          v_2(1/p_s-(W_0-1))\ge d.
\]
These are nonempty open conditions since $W_0-1$ has pole depth $d$ in each slot and inversion is a homeomorphism on the nonzero local elements. In the first slot $h$ has depth $d$, and in the second $p_s$ has depth $d$. Therefore $v_i(C)\ge d$ in both, and $p_s-B$ is integral in both since at the first slot $W_0-1-B=A+b-1$ is integral. All four conditions in (1) hold.

Simultaneously keep $p_s$ in fixed neighborhoods of $1$ at every prepared place and both real embeddings, with $p_s,1/p_s$ uniformly bounded there. Those neighborhoods and the reference patches can be fixed before the packet, so the boundedness used in the normalizer preparation is uniform. At all other places the contact squareclass, as in the parent, is independent of every new witness after division by the square of the final normalizing scalar. This supplies the same ordered preparation for the zero branch.
