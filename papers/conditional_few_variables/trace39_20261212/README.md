# A quartic in 39 rational variables from a shifted trace

**12 December 2026.** Under the same assumptions as the
[40-coordinate chord construction](../trace40_20261212/README.md),
conditional on Alpöge's, an integer quartic in **39 rational coordinates
including the input** defines the integers by projection to its first
coordinate. Rational-point truncated Vojta through dimension two suffices.
The explicit assumptions still give a terminating coefficient prescription.
No numerical specialization is asserted to define the integers.

The key change is to put the orientation test directly into the numerator
of the first gate row. Its shift depends on the slope of the difference
point. This permits a prescribed finite term in the relation between the
two polar chord slopes. The remaining test can then use a linear trace as
its multiplier. This trace has only half the pole depth of an abscissa.
That difference preserves the comparison modulo the square of the prime.

## 1. Equations

Retain the [chord proof](../trace40_20261212/README.md), its
[affine source](../balanced_quartic41_20261212/affine.md), and all their
arithmetic inputs. In particular use the same odd-order refinement of
[Sun v5 Proposition 10.2](https://arxiv.org/html/2610.20691v5#S10)
and [Bhargava–Burungale v2 Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2).
Write \(K=\mathbf Q(\rho)\), \(\rho^2=2\), with nontrivial automorphism
\(a\mapsto\bar a\), and use
\[
  \theta=1+\rho,\quad b=4-2\rho,\quad D=(3-\rho)^2.
\]
Use the chord coordinates \(x_0,x_1,W\), moving coordinates
\(s,t,h,w,a,z\), input \(X\) and its square \(X_2\), and the unchanged
five contact and seven pole coordinates. Impose all their equations in
§1 of the chord proof. In particular \(q\equiv5\bmod8\) is the same
fixed inert prime. Take the affine expressions
\[
\begin{gathered}
 p_s=h+s+t,\qquad \ell=s+h,\qquad r=-h-t-Dw,\\
 D_0=\operatorname{Tr}(\theta^2 x_0),\qquad D_1=\operatorname{Tr}(x_1),\\
 C_0+\rho C_1=\ell-W,\qquad J=\operatorname{Tr}(h-\theta p_s),
 \qquad \gamma=\rho/4+\theta r-\bar r .
\end{gathered}
\]
The following quadratic expression uses no extra coordinate.
\[
                 \mathcal N=\operatorname{Nm}(J-\gamma)+q\operatorname{Nm}(w).
\]
Delete \(Q\) from the chord gate and use just the seven rational
coordinates \(R_*,P,V_g,Y,Z_g,G,T_p\). Replace the entire gate by
\[
\begin{aligned}
 R_*D_0&=\mathcal N+u(D_0-D_1), & uP&=R_*^2,\\
 V_g&=P+C_0^2, & uY&=V_g^2,\\
 uZ_g&=C_1^2+u+R_*\operatorname{Tr}W,\\
 G&=Y+Z_g^2+2u^2, & (T_p-u)G&=u^2 .
\end{aligned}                                                       \tag{1}
\]
The total number of coordinates is \(2+6+12+5+7+7=39\). There are
\(1+4+8+4+7+5=29\) rational rows, all quadratic. Clear each by the
least positive common denominator of its rational coefficients and
sum the squares. The sole occurrence of \(X\) is in \(X_2-X^2\), so
the coefficient on \(X^4\) is one. This proves content one and exact
degree four.

## 2. The gate and all nonzero inputs

Suppose \(X\ne0\). The moving equations give \(w\ne0\) because
\(az=X_2^2=X^4\) and \(z=w(s-t-Dw)\). At the inert prime \(q\)
the norm of every nonzero element of \(K\) has even valuation.
Consequently \(\mathcal N\ne0\). If \(u=0\) then \(R_*=0\), contradicting
the first row of (1). Thus \(uG\ne0\). This argument does not assume
that \(D_0\) or either reference abscissa is nonzero.

At the inert exceptional place with \(\mu=v_q(u)\) negative odd,
\(Y\) has odd valuation if nonzero. Since \(-2\) is nonsquare,
\(Z_g^2+2u^2\) has even valuation at most \(2\mu\). Hence
\(v_q(G)\le2\mu\) and \(v_q(T_p)=\mu\). This is precisely the inert
exclusion of the chord proof. In particular the contact estimate and
the removal of the exceptional locus used there remain valid.

At a good simple prime use the local valuation \(v\) with \(v(p)=1\)
and \(v(0)=+\infty\). We have \(v(u)=1\) and \(v(D_F)=0\), so the
pole block gives \(v(T_p)\le0\) and (1) gives \(v(G)\ge2\).
The valuations of \(Y\) and \(Z_g^2\) differ in parity when finite.
Subtracting \(2u^2\) shows that \(v(Y)\ge2\) and \(v(Z_g)\ge1\).
Thus \(v(V_g)\ge2\), and the odd valuation of \(P\) when nonzero gives
\[
               v(R_*)\ge2,\qquad v(C_0)\ge1,\qquad v(Z_g)\ge1 .      \tag{2}
\]
Neither \(Z_g\) nor \(P\) is assumed nonzero.

Use the same retained primes as in the
[affine comparison, §3](../balanced_quartic41_20261212/affine.md).
Thus \(n=v(X)\ge0\), and the signed depth \(\sigma\) of
\(A_*=U-V\) satisfies \(|\sigma|\le n\) in each of the two embeddings
of \(K\) into an unramified local extension. In particular \(a,z,r\)
are integral in both embeddings. Indeed \(v(a)=2(n-\sigma)\),
\(v(z)=2(n+\sigma)\) and \(r^2=a-Dz\). The shift \(\gamma\) is integral.

If both reference points were nonformal in both embeddings, \(W\)
would be integral by the chord identity. Then \(v(uZ_g)\ge2\) and
\(v(R_*\operatorname{Tr}W)\ge2\) would force \(v(C_1^2)=1\), impossible.
Let \(d\ge1\) be the largest reference formal depth. As in §2 of the
chord proof, at most one reference is formal in a given embedding and
where it is formal to depth \(i\), \(W\) has pole depth \(i\).
In particular \(v(\operatorname{Tr}W)\ge-d\). The \(Z_g\) equation yields
\[
           2v(C_1)\ge \min(1,2-d),\qquad v(C_1)\ge 2-d .             \tag{3}
\]
The second inequality follows by rounding for \(d=1\) and directly
for \(d\ge2\). Thus in either embedding
\[
                         v(\ell-W)\ge 2-d .                          \tag{4}
\]

In a slot of maximal reference depth the same is true of the pole
depth of \(\ell\). The identity \(w(\ell+r)=z\) gives \(v(w)\ge d\)
there. The two identities
\[
                      h+p_s=\ell-r-Dw,\qquad hp_s=a
\]
show that one of \(h,p_s\) has pole depth \(d\) and the other is
integral. In the other slot \(\ell\) has pole depth at most \(d\).
If \(w\) there has a pole of depth \(k>d\), then exactly one of
\(h,p_s\) has pole depth \(k\) there. Hence \(v(J)=-k\), since all
other contributions have smaller pole depth and \(\theta\) is a unit.
The term \(\operatorname{Nm}(J-\gamma)\) then has valuation \(-2k\),
strictly less than each of \(d-k,\ 1-2d,\ 2-2d\). These three numbers
bound below the valuations of \(q\operatorname{Nm}(w),\
u(D_0-D_1),\ R_*D_0\), respectively. This is impossible by (1).
It follows that \(\operatorname{Nm}(w)\) is integral.

If \(v(J)<0\) then \(v(\operatorname{Nm}(J-\gamma))=2v(J)\).
The first equation of (1) gives \(2v(J)\ge1-2d\) in this case.
Consequently
\[
       v(J)\ge1-d,\qquad v(\mathcal N)\ge2-2d,\qquad
       v(D_0-D_1)\ge1-2d .                                          \tag{5}
\]
For \(v(J)\ge0\) the same statements follow immediately by integrality
of the two norm terms. These deductions allow \(D_0=0\).

## 3. Comparison precision

The last inequality of (5) forces both slots to have a formal reference
of depth \(d\). A unique maximal abscissa would give valuation \(-2d\)
in the weighted difference. By (4), \(\ell\) has pole depth \(d\) in
both slots. The four signed-depth cases of the affine proof apply at
each slot. In detail the bound on \(A_*\) allows at most one of \(U,V\)
near \(O\) or \(T_0\) to depth greater than \(n\). If there is no such
point, or the deep point is near \(T_0\), the moving identities make
\(\ell\) integral. Thus there is exactly one formal moving point of
depth \(n+d\). For \(U\) formal, \(h\) has valuation at least \(d\)
and \(p_s\) agrees with \(W\) in leading residue. For \(V\) formal
the same holds with \(p_s,h\) exchanged. For example the valuation
bound on \(h\) when \(U\) is formal is
\(n+(n+d)-2\beta_V\ge d\), where \(\beta_V\le n\) is the signed
depth in the affine proof. The corresponding bound on \(p_s\) is
symmetric.

With \(e_i\) the nonzero reduction of \(p^dW_i\), the last and first
inequalities of (5) give
\[
 t_1 e_1^2+t_2 e_2^2=0,\qquad j_1e_1+j_2e_2=0 ,
\]
where \(t_i=\theta_i^2\) for \(H\) formal and \(-1\) for \(H-R\)
formal, while \(j_i=-\theta_i\) for \(U\) formal and \(1\) for \(V\)
formal. This uses only leading residues. As in the chord proof the
four possible values of \(t_i/j_i^2\) are
\(1,\theta_i^2,-1/\theta_i^2,-1\). Away from 2 and 3 the only
opposite pairs are the first with the fourth and the second with the
third, by \(\theta_1\theta_2=-1,\ \theta_1^2+\theta_2^2=6\) and the
norms of \(\theta^2\pm1\). Hence the prime splits and both assignments
are opposite.

In a slot with \(H\) formal, \(v(W-S_H)\ge d\), and in a slot with
\(H-R\) formal, \(v(W+S_{H-R})\ge d\) by the reference line.
Also \(\ell=s+h=p_s-t\). Thus each formal moving point \(Y_0\) and
its formal reference \(Z_0\) satisfy
\[
                   v(\xi S_{Y_0}-S_{Z_0})\ge2-d
\]
with \(\xi=X\) in the aligned assignment and \(\xi=-X\) in the
reversed one. Since \(v(S_{Y_0})=-n-d\), division gives
\[
                   v(S_{Z_0}/S_{Y_0}-\xi)\ge n+2 .
\]
This is the required precision even if \(C_1\) itself has a pole.
The formal logarithm agrees with the parameter \(-1/S\) through
relative order at least four, introducing error of valuation at
least \(n+4d\). If the two integer labels are \(j,k'\), doubling
to kill torsion gives \(k'\log_E(Y_0)=j\log_E(Z_0)\), and hence
\(j\equiv k'\xi\bmod p^{n+2}\). Subtracting the two comparisons,
in either order, yields
\[
                          X\equiv m\bmod p^{n+2}.
\]
The [height bounds and coefficient choice, §4](../balanced_quartic41_20261212/affine.md)
therefore apply unchanged. There are no additional input primes to
discard. Every nonzero solution has \(X=m\in\mathbf Z\). The zero
input is integral without the use of (1).

## 4. Integer lifts

Keep the chord proof's ordered six-prime construction, Frobenius
class, reference regular patches and separation of the selected
primes from every fixed and input-specific support. The following
refines its local prescription for \(k\). At a selected prime \(p\),
use its odd annihilators \(c_i\) and write
\[
 \alpha_i=-c_i/\log_E([c_i]R),\quad
 \epsilon_i=-v(\alpha_i),\quad d=\max_i\epsilon_i,\quad
 a_i'=p^d\alpha_i.
\]
Use the same ordering \(o,r_0\) for which
\(\theta_o a_o'+a_{r_0}'\) is a unit. Such an ordering exists
because \(\theta_1\theta_2=-1\), and both odd orders are available.
Put \(\tau_o=\rho_o/4\). Prescribe \(k\) modulo \(p^{2d+1}\) to
solve
\[
       a_{r_0}' k+\theta_o a_o'(k-1)+p^d\tau_o k(k-1)=0 .          \tag{6}
\]
The reduction is linear with nonzero derivative. Hensel lifting gives
a unique root to the specified precision. By evaluating the polynomial
at 0 and 1, and using the unit derivative, the resulting valuations
of \(k,k-1\) are \(d-\epsilon_o,d-\epsilon_{r_0}\), respectively.
The prescriptions \(k\equiv0\bmod c_o\) and \(k\equiv1\bmod c_{r_0}\)
and the preliminary local conditions are compatible at all selected
primes by the same CRT as in the chord proof.

For \(H=[k]R\), both chosen depths are \(d\). The formal logarithm
and reference line give
\(W_o=\alpha_o/k+O(p^d)\) and
\(W_{r_0}=-\alpha_{r_0}/(k-1)+O(p^d)\), where the errors have
valuation at least \(d\). Dividing (6) by \(p^d k(k-1)\) loses at
most \(2d-1\) units of precision, since one of \(k,k-1\) is a unit
and both \(\epsilon_i\) are positive. Therefore
\[
             \Delta:=W_{r_0}-\theta_o W_o\equiv\tau_o\bmod p .     \tag{7}
\]

For \(X=n\ne0\) use the canonical \(U=[n]H,\ V=[n] (H-R)\).
For \(n=0\) use the same \(a=1,z=w=0,r=1\) and weak approximation
for \(p_s\) as in the chord proof. In both cases the contact
parameters were fixed before this choice of \(H\), and at each
selected prime
\[
        v(C_i)\ge d,\qquad v_i(w)\ge d,\qquad
        v_o(h)\ge d,\qquad v_{r_0}(p_s)\ge d .
\]
These are the canonical slope estimates and the indicated
approximation at zero. From \(h+p_s=\ell-r-Dw\),
\[
 J=\Delta+\theta_o r_o-r_{r_0}+O(p^d).
\]
In view of (7), \(J-\gamma\) has positive valuation in slot \(o\)
and is integral in the other slot. Hence \(v(\mathcal N)\ge1\).

Write \(O(1)\) for an integral local error. At the selected prime
\[
  D_0=\theta_o^2W_o^2+O(1),\qquad
  D_1=W_{r_0}^2+O(1),\qquad
  D_0-D_1=-2\theta_o W_o\Delta+O(1).
\]
In particular \(D_0\ne0\), \(v(D_0)=-2d\), and \(v(R_*)\ge d+1\)
from its defining equation. The prescribed finite term (7) now gives
\[
  \frac{(D_0-D_1)\operatorname{Tr}W}{D_0}
       \equiv -2\,\frac{1+\theta_o}{\theta_o}\,\tau_o
       =-1 \pmod p ,
\]
since \(1+1/\theta_o=\rho_o\). Also
\(v(\mathcal N\operatorname{Tr}W/D_0)\ge1+d\). It follows that
\(v(u+R_*\operatorname{Tr}W)\ge2\), so the equation for \(Z_g\)
gives \(v(Z_g)\ge1\). The other rows give \(v(P)\ge3\),
\(v(V_g)\ge2\), \(v(Y)\ge3\) and \(v(G)\ge2\). This yields
\(v(T_p)=2-v(G)\le0\) at each selected prime.

On the regular patches of the chord proof, \(1/D_0\) and all the
field entries remain bounded in each prepared absolute value.
Thus \(R_*=O(u)\), \(P,V_g,Y=O(u)\), \(Z_g=O(1)\) and \(G/u^2\to2\)
as \(|u|\) tends to infinity. In particular \(G\ne0\) for sufficiently
deep preparations, and \(T_p/u\to1\). The same holds at the real
place, where \(u>0\). All squareclass, denominator and smallness
conditions on \(7uD_F/T_p^2\) in the chord proof follow without
change. The seven rational pole witnesses exist by the same
Bhargava–Burungale lift. This proves completeness also for \(n=0\).

## 5. Verification and attribution

This continues the paired carrier of Gabe Conant's supplied notes with
Astra 6.2, the balanced and affine constructions, and the Astra 6.3
agents' odd-order packet and chord proof. The research lead proposed
the denominator adjustment in the new gate. The Astra 6.3 receiver
agent developed the slope multiplier, shifted norm, inert zero exclusion
and local precision argument.

From the repository root run

* `python -B papers/conditional_few_variables/trace39_20261212/check39.py`

The checker expands all 29 residuals using two methods for the sum of
squares. The three illustrative fixtures each have 1,322 terms and
give the [recorded digests](trace39_receipt.jsonl). It tests 75
modular evaluations, all 16 assignment patterns, 38,016 shifted CRT
profiles including the \(Z_g\) congruence, 116,000 reference bounds,
14,641 parity comparisons for the zero guard, and the chord,
Frobenius, height and signed-depth tests inherited from the parent.
For the 24 soluble examples the coefficient called \(q\) is replaced
by 15 and the additive constant is adjusted to give square scale.
These exact rational examples test the equations, including zero.
The number-theoretic hypotheses on a defining member remain separate.

The [independent reconstruction](independent39.py) accepts
`--receipt papers/conditional_few_variables/trace39_20261212/trace39_receipt.jsonl`
when run from the repository root. The [local replay](padic39.py)
uses genuine elliptic multiples at 176081. It verifies all 29 residuals
in the [16 recorded cases](padic39.json). See the
[proof review and scope of the tests](../../../docs/audits/conditional_fibers_20261212/trace39.md).
