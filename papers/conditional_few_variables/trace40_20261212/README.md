# Forty rational variables in a quartic by a chord through the step

**12 December 2026.** Under the same assumptions as the
[41-coordinate affine construction](../balanced_quartic41_20261212/affine.md),
conditional on Alpöge's, an integer quartic in **40 rational variables,
including the input**, defines precisely the integers by projection to its
first coordinate. Rational-point truncated Vojta through dimension two
suffices. The construction retains the same explicit-input qualification,
including the terminating prescription and the absence of a numerically
certified specialization. For the ordered packet it uses
[Sun v5 Proposition 10.2](https://arxiv.org/html/2610.20691v5#S10)
with the fixed Frobenius refinement detailed below.

The new reference chart makes both reference abscissae affine. One
weighted difference of their traces forces equal formal depths. A second
linear trace determines the assignment of the moving points. The
directions of the two elliptic logarithms need not be known in advance.

## 1. Polynomial

Use the notation and constants of the [affine proof](../balanced_quartic41_20261212/affine.md)
and [its parent](../balanced_quartic41_20261212/two.md). Write
\[
 K=\mathbf Q(\rho),\quad \rho^2=2,\quad
 \theta=a_0=1+\rho,\quad b=4-2\rho,\quad
 D=a_0(a_0-b^2)=11-6\rho .
\]
The step on \(E:y^2=x^3-Dx\) is \(R=(a_0,a_0b)\).
Use two rational coordinates in the basis \(1,\rho\) for each field
variable. All other coordinates are rational.

|Coordinates|Number|Rational equations|
|---|---:|---:|
|\(X,X_2\)|2|1|
|\(x_0,x_1,W\) over \(K\)|6|4|
|\(s,t,h,w,a,z\) over \(K\)|12|8|
|\(D_F,A_c,T_c,Q_c,u\)|5|4|
|\(R_*,P,V_g,Y,Q,Z_g,G,T_p\)|8|8|
|\(P',Q',p',q',K',U',V'\)|7|5|
|Total|40|30|

Set \(X_2=X^2\). The six field equations, with \(p_s=h+s+t\), are
\[
\begin{split}
 x_0+x_1&=W^2-a_0,\qquad x_0x_1=a_0(W+b)^2,\\
 a&=hp_s,\qquad D(h+p_s)w=(s-t)h-t^2,\\
 z&=w(s-t-Dw),\qquad az=X_2^2 .
\end{split}
\]
The affine source and contact equations are unchanged. Use the affine
substitutions
\[
 F=B+1/q+cX_2+\operatorname{Tr}(\lambda(a-Dz)),\qquad
 N=\alpha(D_F-2)+2\beta F,\qquad L_i=T_c-iN-i^2D_F\quad(i=2,3,4)
\]
and impose
\[
 D_F=1+F^2,\quad D_F T_c=A_c(A_c-N),\quad
 D_F Q_c=L_2 L_3,\quad D_F u=5qQ_cL_4 .
\]
Use four more affine substitutions
\[
 D_0=\operatorname{Tr}(\theta^2 x_0),\quad D_1=\operatorname{Tr}x_1,\quad
 C_0+\rho C_1=s+h-W,\quad J=\operatorname{Tr}(h-\theta p_s).
\]
The eight gate equations are
\[
\begin{split}
 R_*D_0&=1+u(D_0-D_1),\qquad uP=R_*^2,\\
 V_g&=P+C_0^2,\qquad uY=V_g^2,\\
 Q&=J^2,\qquad Z_g=uQ+C_1^2,\\
 G&=Y+Z_g^2+2u^2,\qquad (T_p-u)G=u^2 .
\end{split}                                                     \tag{1}
\]
Finally retain the seven-coordinate factored pole block of the parent
\[
 (p')^2=7uP',\quad(q')^2=7uQ',\quad U'V'=T_p^2-7uD_F,
\quad(D_F+P')U'=(D_F+Q')K',\quad(D_F-P')V'=(D_F-Q')K'.
\]
The polynomial is the sum of squares of these thirty quadratic rows,
each cleared by its least positive common denominator. It has degree
four and content one because \(X^4\) has coefficient one.

## 2. The reference chord

For any solution consider the line \(l(x)=Wx-a_0(W+b)\) and the
identity
\[
 x^3-Dx-l(x)^2=(x-a_0)(x-x_0)(x-x_1).                             \tag{2}
\]
It follows from the two reference quadrics. The three intersections
are \(-R,H,-(H-R)\), where
\[
 H=(x_0,l(x_0)),\qquad H-R=(x_1,-l(x_1)).
\]
This includes repeated intersections by the chord and tangent law.
Both points are finite. There is no division by \(W+b\), by either
abscissa or by their difference, even when a point is two-torsion.
Conversely for any \(H\ne O,R\) the chord through \(H,-R\), with
tangency when \(H=-R\), is nonvertical and gives (2) and the
two reference equations.

At a good prime the references cannot both be formal in one slot
since their difference \(R\) is nonformal there. If either is formal
at depth \(d\ge1\), its abscissa has valuation \(-2d\), the other
is integral, and \(v(W)=-d\). Formula (2) for the ordinates gives
\[
 v(W-S_H)\ge d\text{ when }H\text{ is formal},\qquad
 v(W+S_{H-R})\ge d\text{ when }H-R\text{ is formal},
 \qquad S_A=y(A)/x(A).                                            \tag{3}
\]

## 3. Gate and exceptional set

If \(u=0\), the second equation of (1) gives \(R_*=0\), contradicting
the first. Thus \(uG\ne0\). At a good simple prime with
\(v(u)=1,\ v(D_F)=0\), the factored pole implies \(v(T_p)\le0\).
Thus \(v(G)\ge2\). The valuation of \(Y\), if finite, is odd,
while \(Z_g^2\) has even valuation. After subtracting \(2u^2\) this
gives \(v(Y)\ge2,\ v(Z_g)\ge1\), hence \(v(V_g)\ge2\).
The two summands in each of \(V_g,Z_g\) have opposite valuation
parities when nonzero. Consequently
\[
 v(R_*)\ge2,\quad v(C_0),v(C_1)\ge1,\quad v(J)\ge0 .               \tag{4}
\]

At the fixed inert prime \(q\equiv5\bmod8\), if \(\mu=v_q(u)\)
is negative odd then \(v_q(Y)\) is odd when finite. Since \(-2\)
is nonsquare, \(Z_g^2+2u^2\) has even valuation at most \(2\mu\).
Thus \(v_q(G)\le2\mu\), so \(v_q(T_p)=\mu\) by the last equation.
The source is unchanged, so on any putative nonbranch exceptional
point of the contact surface the parent gives
\(\mu=1+v_q(D_F)<0\) odd. The resulting
\(v_q(7uD_F/T_p^2)=-1\) is impossible by the pole block.
The branch exclusions and simple-prime mass
\(.99h(F)-O(1)\) are exactly those of the affine proof. None of these
arguments requires \(D_0\ne0\).

## 4. Local comparison, including the zero-denominator case

Assume \(X\ne0\). The unchanged moving secant gives \(U,V\) and
\(A_*=U-V=[m]R+\tau\), with \(m\) integral and \(2\tau=O\).
Restrict to the same retained primes as in §3 of the affine proof.
In particular \(n=v_p(X)\ge0\), and the signed depth of \(A_*\) has
absolute value at most \(n\) in both slots. Take the two embeddings
of \(K\) into an unramified extension of \(\mathbf Q_p\). All the
following calculations also apply before the prime is known to split.

If neither reference is formal in either slot, both \(D_0,D_1\) are
integral, contradicting (1) and (4). Otherwise let \(d\ge1\) be
the greatest formal depth. Then \(v(D_0)\ge-2d\), and (1), (4) give
\[
 v(D_0-D_1)\ge1-2d .                                               \tag{5}
\]
This includes \(D_0=0\). In the difference of traces an abscissa at
the greatest depth contributes a term of valuation \(-2d\) with
unit coefficient. It cannot be the unique such term. There are just
two slots and at most one formal reference in each. Thus in both
slots a reference is formal, at this same depth \(d\).

In slot \(i\) put \(b_i=0\) for \(H\) formal and \(b_i=1\) for
\(H-R\) formal. Let \(e_i\) be the nonzero reduction of \(p^dW_i\).
By the first reference row the leading residue of the formal
abscissa at depth \(-2d\) is \(e_i^2\). So (5) gives
\[
 t_1 e_1^2+t_2 e_2^2=0,\qquad
 t_i=\begin{cases}\theta_i^2& b_i=0,\\-1& b_i=1.\end{cases}
\]
The four signed-depth cases of
[the affine proof §3](../balanced_quartic41_20261212/affine.md)
now apply to \(s+h\) in each slot by (3), (4). They use only the pole
depth of the compared reference expression and the signed-depth
bound on the difference. Exactly one of \(U,V\) is formal of depth
\(n+d\). For \(U\) formal, \(h\) has positive valuation and
\(p_s=s+h+t=W+O(1)\) locally. For \(V\) formal, \(p_s\) has
positive valuation and \(h=s+h-s=W+O(1)\). Here \(O(1)\) denotes
an integral error, since the nonselected scaled slope is integral.
Thus the last bound of (4) gives
\[
 j_1e_1+j_2e_2=0,\qquad
 j_i=\begin{cases}-\theta_i& U\text{ formal},\\1& V\text{ formal}.\end{cases}
\]
It follows that \(t_1/j_1^2+t_2/j_2^2=0\). In the cases
\((H,U),(H,V),(H-R,U),(H-R,V)\) the quotients respectively are
\[
                   1,\quad \theta_i^2,\quad -1/\theta_i^2,\quad -1 .
\]
Since \(\theta_1\theta_2=-1\), \(\theta_1^2+\theta_2^2=6\)
and the norms of \(\theta^2+1,\theta^2-1\) are \(8,-4\), outside
2 and 3 only the first and fourth or the second and third cases can
pair. Thus the references are opposite and the moving points are
opposite, including when a trace abscissa might have canceled. The
prime splits, since the two inert embeddings would give the same
formal reference. In fact \(v(D_0)=-2d\) follows here.

By (3) the comparisons now give the aligned or reversed congruences
of the parent. The identical formal logarithm argument, with no
division by a label or by the input at the prime, yields
\[
                           X\equiv m\pmod{p^{n+2}} .
\]
All remaining removed-prime estimates, the heights and the terminating
choice of constants in §§2–4 of the affine proof apply without
change. In particular every nonzero rational solution has \(X=m\)
integral. Zero is itself integral.

## 5. The ordered primes and index

Use the refinement of Sun v5 Proposition 10.2 by the Astra 6.3
terminal agent, which gives odd order of the actual generator in
both slots. Here are details, with a second explicit Frobenius example.

Take the Galois field \(F_0\) generated over \(K\) by the coordinates
of all preimages of \(R\) under \([64]\) and of the conjugate point on
the conjugate curve, together with the Gaussian ray field of modulus
\(16\cdot7\). It is Galois over \(\mathbf Q\), unramified outside 2
and 7 since the curves have good reduction elsewhere and the two
preimage schemes are finite étale over those rings of good reduction.
For a prime split in \(K\), the condition that Frobenius have a fixed
point in each of these two sets is conjugacy-invariant, even under
exchange of the sets. It says that \(R\) is divisible by 64 at both
residue-field slots.

A compatible class is given by the prime
\[
     176081=(-55)^2+416^2,\qquad \pi=-55+416i .
\]
Its Gaussian ray is 9 modulo 16 and \(1+3i\) modulo 7. The square
roots of two are 9633 and 166448. The two order norms are 175972
and 176192, of valuations 2 and 6 at 2. Direct multiplication by
the product of their odd parts kills \(R\) at both roots, as checked
below. Hence the order of the reduction is odd and \(R\) is divisible
by 64. Every prime in the same class in \(F_0\) has this property.
The odd parts of the two order norms therefore annihilate the
respective reductions separately.

Include the required odd order-avoidance support other than 7,
and the small odd primes other than 7 up to Sun's fixed cutoff,
in a squarefree product \(M\). Enlarge to the pure Gaussian ray field
\(K_0\) of modulus \(16\cdot7\cdot M\). Over the earlier ray field
its Galois group is the product of the Gaussian unit residue groups
at the primes dividing \(M\), since the global units are already
distinguished modulo 16. Inertia above each such prime generates
its full factor. Thus \(F_0\cap K_0\) is the original ray field.
In \(F_0 K_0\) choose a lift of the above Frobenius element,
oriented to the stated ray, with Gaussian residue \(i\) at each new
prime. Both order norms are 2 at those primes and are units at 7.
Use the conjugacy class of this lift at every position. Choose a
unit modulo an abelian conductor multiple inducing the restriction of
this class by cyclotomic surjectivity. In the notation of Proposition
10.2, take that common residue for the first parameter and 0 for
the second. The conditional density is positive at every position.
Dilation of the shifts by a common square ensures any additional
fixed divisibility of the second parameter. Thus that proposition
gives the ordered six primes of the parent with the required odd
annihilators. Keep them larger than all prescribed exclusions and
with the largest less than twice the smallest. By Hasse each odd
part is strictly below the smallest prime since both order norms
are divisible by four.

At one selected prime, let \(c_i\) be these odd annihilators and put
\[
 \alpha_i=-c_i/\log_E([c_i]R),\qquad
 \epsilon_i=-v_p(\alpha_i)\ge1,\qquad d=\max_i\epsilon_i .
\]
The logarithms are nonzero by nontorsion. Choose an ordering \(o,r\)
of the slots satisfying
\[
         v_p(\theta_o\alpha_o+\alpha_r)=-d .
\]
Unequal depths allow either ordering. At equal depths failure in
both orders would imply \(\theta_o\theta_r=1\) in the residue field,
whereas their product is \(-1\). Set
\[
     k_0=\frac{\theta_o\alpha_o}{\theta_o\alpha_o+\alpha_r},\quad
     k\equiv k_0\pmod{p^{2d+1}},\quad
     k\equiv0\pmod{c_o},\quad k\equiv1\pmod{c_r}.
\]
The valuations of \(k_0,k_0-1\) are \(d-\epsilon_o,d-\epsilon_r\).
The CRT across all primes is compatible with every preliminary
regular-patch modulus because the annihilators are odd, pairwise
coprime and avoid that modulus and all selected primes.
For \(H=[k]R\) the formal depths at \(o,r\) are both \(d\).
The leading expressions for \(W_o,W_r\) by (3) and the formal
logarithm are \(\alpha_o/k,-\alpha_r/(k-1)\) up to integral errors.
Their prescribed relation gives
\[
                        v_p(W_r-\theta_oW_o)\ge0 .                \tag{6}
\]
Indeed the numerator after combination has valuation at least
\(-d+2d+1=d+1\) and \(v_p(k(k-1))\le d-1\).

## 6. Integer witnesses and normalization

For \(X=n\ne0\) fix the canonical difference \([n]R\), hence \(a,z,F\),
before the six shifted primes. For zero use \(a=1,z=w=0\) before the
packet. The source bounds, distinct shifts, order of choices, real
and finite preparation of \(u>0\), and fixed squareclass of \(7uD_F\)
are those of §5 of the affine proof and §6 of its parent. At nonzero
input use \(U=[n]H,\ V=[n] (H-R)\) and their unchanged secant lift.
Exclude the support of \(n,[n]R\) from the packet as there. Then (3)
and the same formal estimates give \(v(C_i)\ge1\). The leading
relations \((p_s)_o=W_o+O(1), h_r=W_r+O(1)\), with the other two
terms integral, give \(v(J)\ge0\) by (6).

At zero choose \(p_s\in K^\times\) by weak approximation and set
\[
 h=1/p_s,\quad s=p_s+1,\quad t=-h-1 .
\]
The secant rows hold identically with the stipulated zero values.
Approximate \((p_s)_o\) by \(W_o-1\) and \(h_r\) by \(W_r-1\),
with errors of valuation at least \(d\), using inversion in the
second slot. Both large entries have valuation \(-d\). This gives
the same bounds for \(C_i,J\) by (6). Keep \(p_s\) near 1 at the
prepared places and both real embeddings.

In both branches \(v_p(D_0)=-2d\) at each chosen prime, so \(D_0\ne0\).
By (6) and the reference equations
\(v_p(D_0-D_1)\ge-d\ge1-2d\). The first equation in (1)
therefore gives \(v_p(R_*)\ge2\). The remaining rows give
\(v_p(G)\ge2\) and \(v_p(T_p)=2-v_p(G)\le0\). Thus
\(7uD_F/T_p^2\) has positive odd valuation at every selected prime.

For the bounded patches one may initially use \(k=2\). All
reference and moving coordinates are finite there for \(n\ne0\),
since \(x([2n]R)\ne x([n]R)\). Moreover \(D_0\ne0\) since both
abscissae of \([2]R\) are positive. Choose a preliminary even modulus
preserving this regularity at every prepared finite place, and the
nonvanishing of \(J^4+2\), nonzero at the initial rational value.
Use the zero choice \(p_s=1\) for this last initial test at zero.
On every resulting real component \(D_0\) stays bounded away from
zero, since even multiples have abscissae at least \(3-\rho\) at
each embedding when finite. The parent's compact real patches avoid
the other finitely many poles, with the same argument for the chord.
Uniformly on these patches, \(R_*=O(u),P,V_g,Y=O(u)\) as \(|u|\)
grows, and
\[
             G/u^2=J^4+2+O(1/u),\qquad T_p/u\longrightarrow1 .
\]
The nonzero lower bound in each prepared absolute value follows by
the choice of the patches. Over the reals \(G>0\) since \(u>0\).

Consequently \(e=7uD_F/T_p^2\) lies in \((0,1)\) and is as deep
as required at every prepared place. Its squareclass is
\(35q\prod_i p_i\), with the six selected primes all 1 modulo 8.
The reduced denominator is square and the positive squarefree
representative is 7 modulo 8. Bhargava–Burungale v2 Lemma 2.2
and the factored pole proof give the seven rational pole witnesses
as in the parent, including at the zero input.

## 7. Attribution and reproduction

The construction uses the paired carrier of Gabe Conant's notes
with Astra 6.2, the audited affine parent, and the Astra 6.3
terminal agent's paired odd-order refinement of Sun. The Astra 6.3
carrier agent developed the chord chart, weighted gate and comparison
above.

Run `python -B check40.py` from this directory with Python 3.12 and
SymPy 1.14. The compiler uses the affine verifier's exact field and
polynomial arithmetic. The [receipt](trace40_receipt.jsonl) records
the three illustrative expansions, each with 916 terms and content
one. The digest hashes the lines of concatenated decimal exponents,
a space, the coefficient and a newline, in increasing lexicographic
exponent order with the coordinate order in the checker. The checker
reproduces the Frobenius example, the chord identity, all sixteen flag
assignments and 38,016 local index profiles. It also checks 39,366 gate,
208,080 signed-depth, 9,000 inert and 15,000 denominator cases, with
75 modular polynomial evaluations. Separate soluble fixtures change
the coefficient called q to 15 and adjust B to force a square scale.
They check all thirty rows in twelve zero and twelve nonzero lifts.
Those fixtures do not establish the arithmetic prime packet or the
nonsquare pole criterion, and none of these numerical choices is
asserted to define the integers.

The [separate replay](independent40.py) reconstructs the rows and compares every illustrative expansion against its digest with another 75 modular evaluations. The [independent audit](../../../docs/audits/conditional_fibers_20261212/README.md) also checks the two finite-field examples and both choices of CRT congruences.
