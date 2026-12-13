# A four-variable comparison accepting almost all rational inputs

**13 December 2026. Negative result for 34 variables.** Even strict improvement in *both* linear errors relative to a polar trace can be misleading. A single pair of poles suffices in the family below. Its projection contains a cofinite subset of \(\mathbf Q\), using the ordered prime and terminal theorems already used for [Center 35](../../../../../papers/conditional_few_variables/center35_20261212/README.md). No Vojta estimate is involved. The comparison in Center 35 has two separate trace denominators and lies outside this family.

## The family

Use the [centered carrier](../../../../../papers/conditional_few_variables/center35_20261212/carrier.md) (1), the three contact variables \(A,P_c,B\) in (4), and the last five rows of Center 35 with their seven witnesses. Take \(\ell,\chi\) nonzero and \((\alpha_1,\alpha_2,\alpha_3)=(1,3,7)\). Write \(W=2X+1\), \(u=s+t,\ v=s-t\) and
\[
 J=\operatorname{Tr}(\theta(u-f)),\qquad K_c=\operatorname{Tr}(\theta(v-g)).
\]
Write \(\mathcal C\) for the rational coordinates of \(W,a,D,E_c,\lambda\). Take
\[
 M=\operatorname{Tr}(e_u u+e_f f+e_v v+e_g g)+M_0(\mathcal C,A,B),
 \qquad e_u+e_f\ne0
\]
with coefficients in \(\mathbf Q(\rho)\) inside the trace and rational affine \(M_0\). Try four variables \(P,R_g,G,Y\) and four quadratic rows
\[
 AP=J^2,\quad BR_g=K_c^2,\quad BY=AG,\quad
 JG=(\eta J+\delta P)M+
       F(\mathcal C,A,B,J,K_c,P,R_g).                              \tag{1}
\]
Here \((\eta,\delta)\ne(0,0)\), and \(F\) is any rational polynomial of total degree at most two subject to the condition below. Set
\[
 \mathscr H=A^2-GY=A^2-AB(G/B)^2
\]
in the terminal product \(U'V'=\mathscr H\). The count including the input is \(20+3+4+7=34\), with 24 quadratic residuals. Their sum of squares after denominator clearing has degree four.

Use the center \(C=R_{\rm ell}\) of label one and no torsion shifts. In particular
\[
 b=2\rho/\theta,\quad \lambda=W/b,\quad
 D=\theta\lambda^2,\quad E_c=d\lambda^2,\quad a=W^2 .
\]
Denote these values of \(\mathcal C\) by \(\mathcal C_1(W)\). The required hypothesis is the Laurent polynomial test
\[
 \mathcal D(W,A,B,k)
   :=F(\mathcal C_1(W),A,B,0,k,0,k^2/B)\not\equiv0.                \tag{2}
\]
Variables in this test are independent. In particular all \(F=P^2+R_g^2+cAB\) qualify. Terms in the affine marker and the quadratic correction can be changed freely within the hypotheses.

**Theorem.** For every fixed choice satisfying these conditions, all but finitely many rational \(X\) have a rational solution with \(ABJ\mathscr H\ne0\). Thus even removing the evident zero branches cannot make (1) an integer definition.

## Why the special case looked useful

Take \(\eta=0,\delta=1,\ F=P^2+R_g^2+AB,\ M=\operatorname{Tr}(\rho\theta(u+f))\). At an odd prime write \(\nu(A)=0,\ \nu(B)=e=\pm1\), \(j=\nu(J),\, k=\nu(K_c),\,m=\nu(M)\), allowing infinite orders. The terminal rows force \(\nu(\mathscr H)\) even or infinite by [Center 35 §2](../../../../../papers/conditional_few_variables/center35_20261212/README.md#2-the-trace-tests-and-the-norm). Hence \(\nu(G)>e/2\). If \(J=0\) then \(R_g^2=-AB\), impossible. The minimum
\[
 d_0=\min(4j,4k-2e,e)
\]
is unique by residues modulo four. It is at most \(j+\lfloor e/2\rfloor\) by using \(4j\) for \(j<0\), \(e\) for \(j>0\) and the minimum of the two for \(j=0\). Consequently cancellation against \(PM\) is necessary, giving
\[
              m=d_0-2j\le\min(0,j,k).                             \tag{3}
\]
Indeed \(m\le\min(2j,e-2j)\) gives the first two bounds, strict except when \(e=1,j=0,k\ge1\), where \(m=0\), and adding \(m\le 2j\) to \(m\le4k-2e-2j\) gives \(m\le2k-e\). For \(e=-1,k=-1\) the potential equality \(m=-1\) would require both inequalities just added to be equalities, hence \(2j=-1\).

The regular endpoint \(e=1,j=m=0,k\ge1\) survives this estimate. Even on the strict locus \(u,f\) can be the only poles, in the same slot. The next argument lets this happen at all five selected primes simultaneously.

## The varying contact

Fix \(W\in\mathbf Q^\times\), with \(W\ne1\). Use \(q_0=W^2/8\), since \(\operatorname{Nm}(b)=8\) and \(-\operatorname{Nm}(D)=q_0^2\). Exclude the finitely many \(W\) for which the marks
\[
 r_{i,\pm}=(-\ell\pm q_0)/(2\alpha_i)
\]
are zero or collide. Also exclude the finitely many \(W\) making (2) identically zero in the remaining arguments. We will make a few further finite exclusions independent of the selected primes.

Use the [ordered packet calculation](../../../../../papers/conditional_few_variables/center35_20261212/selected.md) with **a denominator pivot** \(r_*=r_{3,+}\). Explicitly take
\[
 a_*=\frac{7}{\chi\prod_{r\ne r_*}(r_*-r)},\quad
 p_r=N_0+\frac{a_*}{r_*-r}w_0^2,\quad
 A=r_*+a_*w_0^2/N_0,\qquad
 B=B_W(A)=\frac{\chi\prod_{i=1,2;\,\pm}(A-r_{i,\pm})}
                   {A\prod_\pm(A-r_{3,\pm})}.
\]
The product in the class of \(AB\) is unchanged by permuting the pivot. As in the cited proof, dilate the shifts by a common square to clear denominators and use the [two-slot packet](../../../../../papers/conditional_few_variables/sextic26_20261212/packet.md) from Sun v5 Proposition 10.2. The five \(p_r\) are distinct, \(1\bmod8\), \(3\bmod7\), with the ten odd annihilators pairwise coprime, prime to 2 and 7 and below every \(p_r\). Impose arbitrarily high fixed divisibility of \(w_0\) by 2 and 7 and take \(N_0/w_0^2\) arbitrarily large positive. Then \(A\to r_*\ne0\) and \(B\to\infty\) in the projective line at \(2,7,\infty\). We have
\[
       [AB]=[j_0],\qquad j_0=7\prod_{r\ne r_*}p_r\equiv7\bmod8.   \tag{4}
\]
In particular \(-AB\) is a square at 2. At the selected primes \(A\) is a unit and \(\nu B=1\) at four positions and \(-1\) at one. Exclude all fixed bad primes, including primes dividing any of the marked differences and those where either reduction of \(R_{\rm ell}\) has order at most 20. The latter exclusion is finite by nontorsion.

The following elementary observation will be used before fixing the packet. For this \(W\), any nonzero Laurent polynomial in \(A,B\) of degree at most two in \(A\) remains nonzero upon setting \(B=B_W(A)\). Indeed after clearing powers of \(B\), the kernel of substitution in the polynomial ring is generated by the primitive relation obtained by clearing the displayed denominator of \(B_W(A)\). This relation has degree four in \(A\) by distinctness of the six nonzero marks. The argument works over every completion. It applies to each coefficient of (2) in \(k\). Hence for all \(A\) sufficiently close to, but distinct from, \(r_*\), (2) on this contact is a nonzero polynomial in \(k\) of degree at most four.

## A local deformation at one pair of poles

For integer labels use \(H=[h]R_1,\ U=[i]R_1,\ V_{\rm mov}=[i-1]R_1\) and
\[
 f=\lambda F_0(H),\quad u=W\lambda F_0(U),\quad
 g=\lambda F_-(H),\quad v=W\lambda F_-(U).
\]
The [signed-root identities](../../../../../papers/conditional_few_variables/center35_20261212/odd_roots.md) and the inverse carrier give all the carrier coordinates, including at a tangent. Here and below \(R_1=\phi R_{\rm ell}\).

Work first over a completion at which the two slots are defined. Suppose that in the closure of the available labels, \(H,U\) vary independently in analytic arcs with a simple pole of \(f,u\), respectively, in the same slot \(o\). In the other slot \(f,u\) must be regular and \(g,v\) must be regular in both. Let \(k_*\) denote the limiting value of \(K_c\) at the pair of poles. Suppose
\[
                      \mathcal D(W,A,B,k_*)\ne0.                 \tag{5}
\]
Keep the chosen \(A,B\) fixed. Use local coordinates \(x=1/(\theta_o f_o), y=1/(\theta_o u_o)\). The traces have the form
\[
 J=1/y-1/x+j_0'(x,y),\qquad
 M=\frac{e_{u,o}}{\theta_o y}+\frac{e_{f,o}}{\theta_o x}+m_0'(x,y)
\]
with regular analytic remainders. Impose \(J=t\) by solving
\[
 x-y+xy(j_0'(x,y)-t)=0
\]
for \(y=y(x,t)\) near the origin by the analytic implicit function theorem. Thus \(y/x\) extends with value 1 at \(x=0\) for all small \(t\), and \(xM\) extends with value \((e_{u,o}+e_{f,o})/\theta_o\ne0\).

Now set \(P=t^2/A,\ R_g=K_c^2/B\). After the substitution for \(y\) the equation
\[
  (\eta t+\delta t^2/A)(xM)+xF(\mathcal C_1(W),A,B,t,K_c,P,R_g)=0
\]
has \(x\)-derivative (5) at \(x=t=0\). Solve for \(x=x(t)\). For sufficiently small nonzero \(t\), the first term at \(x=0\) is nonzero, so \(x(t),y(x(t),t)\) are both nonzero. We obtain a regular local target with \(J\ne0,\ G=Y=0,\ \mathscr H=A^2\). Nearby rational labels need only give nonzero local squares of \(\mathscr H\), an open condition. In particular no equality of real or local indices with global integer indices is required. At a selected prime \(t\to0\) gives \(m\to-\infty,\ j\to+\infty\), while \(k\) is bounded below. Thus in the special case all five selected places can be made strict in (3) and both unpaired signals regular. These extra local conditions also persist under sufficiently accurate approximation.

## Placing the arcs

At a selected \(p\) fix one slot \(o\), and let \(c_o,c_r\) be the odd annihilators in the pole slot and the other slot. Impose
\[
    2h+1\equiv 2i+1\equiv0\bmod c_o,\qquad
    h\equiv0,\quad i\equiv l\bmod c_r,\qquad 1\le l\le5.
\]
Within these progressions the two labels still vary independently over \(\mathbf Z_p\). More precisely the multiples on each slot interpolate analytically on the indicated residue class using the formal logarithm of \([c_s]R_1\), \(s=o,r\). The derivative in the label is nonzero by nontorsion. At \(h=i=-1/2\) in \(\mathbf Z_p\), both observed points \([2h+1]R_{\rm ell},[2i+1]R_{\rm ell}\) reach the identity in the pole slot by the same formal interpolation. The identity \(\theta F_0(H)^2=x(\psi H+R_{\rm ell})\) and its moving version give the two simple poles. The other observations there tend to \([-2]R_{\rm ell}\), so both are regular. In slot \(r\) all four observations are regular by the reduction order bound. The five limits of \(K_c\) are distinct. Only the contribution of \(v_r\) changes, and the five squares of \(F_-(U_r)\) reduce to the abscissae of \([2l-1]R_{\rm ell}\) divided by \(\theta_r\). These are distinct because the order exceeds 20. The polynomial in (5) has degree at most four, so one choice works. This argument has no restriction on the initial formal depths. Each selected pair of arcs gives open congruences modulo powers of \(p\) in the two progressions.

At 7, let the first slot have \(\rho\equiv3\) and the second \(\rho\equiv-3\). The reductions of \(R_{\rm ell},R_1\) have orders \(7,7\) in the smooth part of the first slot and \(4,4\) in the second. These small calculations are in the [check](check.py). Take both labels in a common class \(r\bmod4\) and tending to \(-1/2\) in \(\mathbf Z_7\). On the resulting class modulo 28 both labels interpolate analytically using \([28]R_1\), as in the [prepared-place calculation](../../../../../papers/conditional_few_variables/center35_20261212/prepared.md). The first slot gives the same two simple poles by interpolation of \([7]R_{\rm ell}\) in the formal group. This argument takes place on the characteristic-zero curve, so bad reduction in this slot does not change the order of the poles. In the second slot both observed reductions are nonidentity for either sign of the odd label.

There are four choices of \(r\), and the corresponding limits of \(K_c\) are
\[
     k_*=c_r' W(W-1),\qquad
     c_r'=\sum_{s=1,2}\theta_s F_-(H_{*,s})/b_s,
\]
where \(H_*\) is the common limit of \(H,U\). The four constants are distinct. Indeed the first slot limit is independent of \(r\). In the second, the limit of \([2h+1]R_{\rm ell}\) is one of the opposite order-four points \(T,-T\) according to the parity of \(r\). Its fourth multiple tends to zero by formal interpolation and the reductions have order four. The squares of \(F_-\) for the two parities are proportional to \(x(T-2R_{\rm ell})\) and \(x(-T-2R_{\rm ell})\), distinct and nonzero by nontorsion and \(2T\ne O\). Changing \(r\) by two translates \(H_*\) in that slot by the kernel point \(T_1=(0,0)\), since the difference is killed by \(\psi\) and reduces to the nonzero double of \(R_1\). This changes the sign of \(F_-\).

At least three constants are nonzero. At most two distinct nonzero constants \(c\) can make \(\mathcal D(W,A,B,cW(W-1))\) identically zero. Otherwise the three distinct monic factors \(k-cW(W-1)\) divide (2) over the Laurent coefficient ring in \(A,B\). Their product has degree six in \(W\) whereas (2) has degree at most four in \(W\). Fix a class giving a nonzero polynomial after substitution. Excluding finitely many \(W\), it stays nonzero as a Laurent polynomial in \(A,B\), and the degree-four graph argument gives (5) for every \(A\) sufficiently close to the pivot.

At infinity take the first slot with positive \(\theta\). Choose a real point above \(-R_{\rm ell}\) under \(\psi\) in that slot. It exists since \(E_1(\mathbf R)\) is connected and its isogeny maps onto the identity component of \(E(\mathbf R)\), which contains \(-R_{\rm ell}\) by its positive abscissa. Use this same point as the first component of both limits, and vary their common second component on a regular arc. The first slot has simple poles and \(F_-\) is regular there. The second component supplies infinitely many constants \(c\) as above since \(F_-\) is nonconstant. The same polynomial argument gives (5) outside finitely many \(W\) for sufficiently close \(A\). The independent real boxes can be met in any two integer progressions by [two-circle density](../../../../../papers/conditional_few_variables/center35_20261212/selected.md). The arcs just used hold the second component fixed only when producing the target. Openness then permits both components to move.

At 2 fix an integer \(h=i\) in the prescribed class modulo four with \(\operatorname{Tr}(\theta F_0([h]R_1)/b)\ne0\). Such an integer exists by the same real density and the nonconstant first component. Then \(J\ne0\). With these labels fixed \(G\) is a rational function of \(A\). If it stays bounded at the pivot, \(\mathscr H/A^2\to1\). If it has a pole, then \(G^2/B\) has a pole because \(B\) has a simple pole, and
\[
             \mathscr H/\big(-AB(G/B)^2\big)\longrightarrow1.
\]
Both cases give nonzero local squares by (4). The choice persists on sufficiently small 2-adic neighborhoods since \([2]R_1\) is formal at 2. These progressions agree with the 7-adic classes modulo four.

## Conclusion and checks

Choose \(W\) outside the finite exclusions and only then choose the packet meeting all proximity requirements. For the resulting \(A,B\) choose the open targets at the finite places. Their congruences are compatible by the annihilator conditions. Meet the real boxes last. Thus *integer* labels give a rational \(\mathscr H\) which is positive and a nonzero square at 2 and every prime dividing \(j_0\). Its positive squarefree representative \(k_0\) is \(1\bmod8\), coprime to \(j_0\) and a square modulo each prime of \(j_0\). At each prime of \(k_0\), the norm \(A^2-AB(G/B)^2\) of odd valuation forces \(j_0\) to be a square modulo that prime. This is precisely the reciprocal condition in [Center 35 §4](../../../../../papers/conditional_few_variables/center35_20261212/README.md#4-every-integer-is-represented). Use \(p'=q'=0\) when \(k_0=1\) and otherwise the two points of Bhargava–Burungale v2 Theorem 2.3 as there. This solves the seven terminal coordinates. The argument proves the theorem without prescribing a bound on either label.

The [replay](check.py) also tests the special case (3) by a different local construction at \(p=176081\), with \(\ell=227,\chi=15\ell\). Hold actual integer labels fixed, take nonintegral \(W\) of denominator three with \(W\not\equiv\pm1\bmod p\), and vary \(A=r+pz\) at each of the six marks. For \(z\) a unit we have \(B=p^e z^e b(z)\) with \(b(z)\) a unit constant modulo \(p\). The orders in the examples are \(j=(1+e)/2,\ k\ge1,\ m=-1\). Multiplying \(P^2+R_g^2+AB+PM\) by \(1/p\) for \(e=1\) or \(pz\) for \(e=-1\) gives a function integral on this chart with reduction \(c_0+c_1z\) and both coefficients nonzero. Only the terms \(AB,PM\) contribute. The unit root is simple and lifts exactly by Hensel. The check tests both slots and two choices of \(W\) per mark per slot, with at least 32 digits of residual precision. These are local examples. The global argument above keeps \(W,A,B\) fixed during the label approximations.

Run from the parent directory using Python 3.12 and SymPy 1.14.

```sh
python -B four_gate/check.py | diff -u four_gate/receipt.json -
```

This is a lead proof. Independent review is pending. Other comparison maps, in particular ones that detect a second pole independently, remain open.
