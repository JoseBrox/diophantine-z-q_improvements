# A 48-variable ordinary-abc quartic via order avoidance at the extra numerator primes

**Theorem.** Assume ordinary rational abc and the retained elliptic,
formal-comparison, trace-height, prime-pattern and prepared BB inputs
specified below. For every sufficiently large integer \(B>0\) with
\(B\equiv1\pmod8\), the integer polynomial below in **48 total rational
variables including the input** defines \(\mathbb Z\) in \(\mathbb Q\).
It is a sum of 38 quadratic squares, of exact degree four and content
one. The choice of \(B\) is ineffective. The proof does not use a Vojta
inequality. It uses the quantitative prime-pattern estimates, with the
precise scope stated in Section 3, in addition to the existence of the
old patterns.

Use the following pinned proofs.

* The [49-coordinate projective quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md)
  and its [50-coordinate parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md)
  give the group, genuine two-point charts, formal comparison,
  trace-index bound and BB projective lifting used here.
* The [denominator-sensitive contact proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/6864691d536057574be873667936610da6a4ea99/computation/denominator_radical52_20261125/README.md)
  supplies the harmonic scalar and ordinary-abc inequalities.
* The [odd/even receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/8eddab9fb1d239e6829fe1cda99f1d06bd55d1c5/papers/conditional_few_variables/odd_even_receiver43_20261211/README.md)
  supplies the new local and quadratic equations. We use its Sections
  1–4 for the chart, 3-adic guard, comparison and projective scale.
  Its direct-product contact geometry and global integral witnesses are
  replaced here. In particular its assertion that all unprepared extra
  primes have even contact depth would be false as a justification for
  the present harmonic contact.
* Use [Sun, arXiv:2610.20691v5](https://arxiv.org/abs/2610.20691v5),
  Sections 7–9, specifically the weighted upper estimate of Proposition
  7.3, the elementary lattice-sieve part of Section 7.2, and the
  finite-cutoff lower estimate of Proposition 9.2 with the order of
  limits of Section 9.1. As elsewhere the analytic lower estimates are
  retained inputs. The additional collision estimate is proved below.
  Use also the [halving lemma](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/051b191c60c9d8ef25e550dfa71f5014c26de73b/papers/trace_heights/weighted_trace_20261114_v27.tex)
  and the [reference preparation](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/051b191c60c9d8ef25e550dfa71f5014c26de73b/papers/quartic_existence/quartic_abc68_20261117_v65.tex).
  The final actual-scalar pole theorem is the class-seven
  [Bhargava–Burungale v2, Lemma 2.2](https://arxiv.org/abs/2611.16130v2).

## 1. Polynomial and physical chart

Field coordinates denote two rational components in the basis
\(1,\rho\) with \(\rho^2=2\). Write
\[
 a=1+\rho,\quad b=4-2\rho,\quad \delta=a-b^2,\quad
 D=a\delta=11-6\rho,\quad
 E:y^2=x^3-Dx,\quad R=(a,ab).
\]
The literal input is \(X\). The coordinate order is
\[
 X,\ S,T,A,\ H_0,\ s,t,Y,Z,h,d,\ L,P,Q,\ X_2,X_4,\ W_s,\ T_p,
 \ P_0,Q_0,p_0,q_0,L_0,U_0,V_0,\ D_s,u,\ M,z,r_x,r_y,s_x,s_y,F,H_y .
\]
Only \(S,T,A,s,t,Y,Z,h,d,L,P,Q,W_s\) are field coordinates.
This order deletes coordinate 40 (the inverse \(c\)) from the
49-parent. Put \(B_r=A+S+T,E_r=-A-T-b,V_r=S+A+b,p=h+s+t\).
The rows of the point chart are
\[
\begin{aligned}
 AB_r&=a, & E_r V_r&=\delta, & H_0&=\operatorname{Re}(hp),\\
 Ad&=pY, & B_rd&=hZ, & \delta(B_rY+AZ)&=(s-t)h-t^2,\\
 X_4&=d(s-t)-\delta YZ, & X_2&=X^2, & X_4&=X_2^2.
\end{aligned}
\]
Here \(\operatorname{Re}\) takes the rational component. Nonzero
\(X\) gives precisely the genuine guarded chart of the 50-parent,
including tangencies and all finite two-torsion differences. The
reference points are \(H,H-R\) and the numerator points \(U,V\);
the four are finite with nonzero abscissa and \(U\ne V\).
Write \(S_J=y(J)/x(J), f_J=1/x(J)\) for a point. Then
\[
 S=S_H,\ T=S_{H-R},\ s=XS_U,\ t=XS_V,\quad
 J=E_rY/D=X^2 f_H f_U,\qquad K=E_rZ/D=X^2 f_{H-R}f_V .
\]
The last two quantities are expressions. The actual scaled trace is
\(2H_0=X^2\operatorname{Tr}x(U-V)\).

Set \(C=s-S,I=t-T\) and impose
\[
 uP=C^2,\qquad uQ=\bar I^2,\qquad
 L=J+P^2,\qquad uW_s=u^2+uL+3\bar K+Q^2.                   \tag{1}
\]
Use
\[
 D_s\operatorname{Tr} W_s=\operatorname{Nm}(W_s-u),\qquad
 (T_p-u)(u+D_s)=u .                                         \tag{2}
\]
The projective rows are
\[
 p_0^2=7uP_0,\quad q_0^2=7uQ_0,\quad L_0=1-P_0Q_0,\quad
 U_0V_0=T_p^2-7u,\quad
 (L_0+P_0-Q_0)U_0=(L_0-P_0+Q_0)V_0.                         \tag{3}
\]

The height and contact rows are the old harmonic ones. Write
\(x=M+16-z, y=M+16+z\),
\(G(w)=\prod_{r\in\{1,4,7,8\}}(w^2-r^2)\) and
\(g(r,s)=s^2-130rs+5073s-55120r+50176\). Require
\[
\begin{aligned}
 M&=B+8(X_4^2+4H_0^2),\\
 r_x&=x^2,\quad r_y=y^2,\quad s_x=r_x^2,\quad s_y=r_y^2,\\
 uF&=g(r_x,s_x),\qquad H_y s_y=g(r_y,s_y),\qquad
 FH_y=H_y^2+3uF .                                         \tag{4}
\end{aligned}
\]
Split each field row in the two components. For the coefficient recipe
multiply the secant row by \(23+17\rho\), the row defining \(L\) by
\(D\), and the row defining \(W_s\) by \(49\), before splitting.
All are invertible fixed operations and clear the denominators.
Take the sum of the 38 rational residual squares after these integral
clearings. The rows use exactly
\(1+18+1+8+2+1+7+2+8=48\) coordinates.
Only the input-square equation involves \(X\), giving coefficient
one on \(X^4\).

## 2. Soundness at all valuation depths

For \(X\ne0\), the abscissae are nonzero and of even valuation above
3 by the good Weierstrass equation. Thus \(u=0\) is impossible by
\(Q^2=-3\bar K\) from (1), since \(3\) is unramified and \(\bar K\)
has even finite valuation. Now \(y\ne0\) by \(g(0,0)\ne0\).
Vanishing of \(F\) or \(H_y\) would imply both vanish and
\(G(x)=G(y)=0\), impossible since \(x+y=2(M+16)>32\).
Consequently (4) gives
\[
 H_y=G(y)/y^4,\qquad c=1/u=H_y/G(x)+3/H_y.
\]
Conversely every contact in this domain with \(c\ne0\) lifts by
\(F=cG(x)\). There is no hidden inverse variable.

For \(W=W_s/u\), equations (1)–(2) give
\[
 W=1+c^3 C^4+c^4\bar I^4+cJ+3c^2\bar K,\quad
 D_g=D_s/u=\operatorname{Nm}(W-1)/\operatorname{Tr}W,\quad
 t_0=T_p/u=1+c/(1+D_g).
\]
The norm row forbids zero trace as in the 43-parent. The gate forbids
\(1+D_g=0\). At each good prime with positive odd \(\mu=v_p(u)\),
(3) implies \(v_p(T_p)<\mu/2\), including exclusion of a zero \(T_p\).
Indeed \(P_0,Q_0\) are zero or of odd valuation, and the two factored
coefficients of the final row are nonzero with equal valuation.
If \(v_p(T_p)>\mu/2\), the product \(U_0V_0\) has an odd valuation
and its two factors must have equal valuation, a contradiction.
The gate then puts \(v_p(D_g)>-\mu/2\), hence some field slot has
\(v(W)>-\mu/2\) by the norm and trace inequality, also at inert primes.

For unit input at this prime, the paired noncancellation proof of the
43-parent applies unchanged. A tie within the odd or even pair requires
the corresponding reciprocal-product depth to be \(2\bmod4\), and
then four times the paired slope-error depth is at most minus the
absolute reciprocal-product depth minus two, contradicting the tie.
Thus \(H,U\) in the successful slot and \(H-R,V\) in its conjugate are
formal at matching positive depths and both errors have positive depth.
The formal-log comparison gives \(X-m\in p^2\mathbb Z_p\), where
\(m\) is the integer free label of \(U-V\). The comparison multiplies
by the two reference labels before subtraction and does not invert either
of them. Formality of the two opposite references precludes the inert
case. The inherited group statement accounts for two-torsion by doubling.

All good-prime exclusions are fixed independently of the input and
anchor. The denominator-sensitive proof and the 50-parent now yield,
for \(\mathcal H=h(M), U_X=h(X)\), the same estimates
\[
 R_u\ge\tfrac{347}{200}\mathcal H-\tfrac34 U_X-O(1),\qquad
 U_X\le\tfrac{501}{997}\mathcal H+O(1),\qquad
 m^2=O(\mathcal H+1).
\]
Here \(R_u\) counts good positive odd depths of \(u\) once per prime
in logarithmic weight. For \(X\ne m\), nonunits cost at most
\(2U_X\), and the remaining primes cost at most
\((U_X+\log(1+|m|))/2\). The same strict margin
\(20309/199400\) bounds \(\mathcal H\) independently of \(B\),
contradicting \(M\ge B\) for sufficiently large fixed \(B\).
This proves soundness for every rational witness. Input zero needs
no soundness restriction.

## 3. Additional avoidance in the ordered prime pattern

Fix distinct integer coefficients \(c_i\) for \(k\ge2\) forms
\(p_i=N+c_i w^2\), the old fixed Gaussian and avoidance data, and a
fixed homogeneous integral binary form \(\Phi\) of degree \(d\ge1\)
with \(\Phi(1,0)\ne0\). We may demand that **no odd prime dividing
\(\Phi(N,w^2)\) divide any of the selected reduction-group orders**
in addition to the old conditions. Fixed denominator dilations of
\(w\) are absorbed into the coefficients and form before counting.

Here is a proof under the exact quantitative inputs stated above.
Write \(R_*\) for a large real scale, \(R_*^2/2<N\le R_*^2\),
\(1\le w\le T_* = \lfloor\tau R_*\rfloor\), with \(\tau\)
sufficiently small. All prime positions have size comparable to
\(R_*^2\). Use Sun v5 Sections 7–9 with weights \(\prod_i\log p_i\).
For any sufficiently large fixed cutoff \(L_*\), the finite ray
conditions exclude divisibility of either selected order by every
odd prime up to \(L_*\), while Proposition 9.2 gives leading weight
at least a fixed positive multiple of
\(R_*^2T_* /(\log L_*)^{4k}\). The base data include 7 and all fixed
odd avoidance primes. Proposition 7.3 removes weight at most
\(O(\tau R_*^3/(L_*\log L_*))+O_\tau(R_*^{3-1/400})\) for
the old self- and cross-order collisions. We bound the additional
removals with constants independent of \(L_*,\tau\) in the leading term.

Fix a position \(i\), represent its prime by \(a_1^2+b_1^2\)
with the prescribed Gaussian orientation, and fix one sign. Its
reduction order is \(G_\pm=(a_1\pm1)^2+b_1^2\). In upper bounds
drop the ray restrictions. The original pattern is recovered from
\((a_1,b_1,w)\) since \(N=a_1^2+b_1^2-c_iw^2\). The prime forms
are \(a_1^2+b_1^2+(c_j-c_i)w^2\), including one norm. A new
collision prime \(\ell>L_*\) must satisfy
\[
 G_\pm\equiv0,\qquad
 \Phi(a_1^2+b_1^2-c_iw^2,w^2)\equiv0\pmod\ell .             \tag{5}
\]
We can impose \(a_1^2+b_1^2\not\equiv0\pmod\ell\), since otherwise
\(\ell=p_i\) whereas \(p_i\nmid G_\pm\) by Hasse and full
two-torsion. Enlarge the fixed lower cutoff beyond the prime factors
of \(\Phi(1,0)\). For each of at most \(2\ell\) pairs
\((a_1,b_1)\) solving the first condition, the second is a nonzero
polynomial in \(w\) of degree at most \(2d\), by its constant term.
There are at most \(4d\ell\) admissible residue triples.

For \(L_*<\ell\le R_*^{1/100}\), this is exactly the ordinary
three-coordinate lattice sieve of Sun v5 Section 7.2 (the self-gcd
paragraph after (7.11)), with arbitrary prescribed collision residues
of size \(O_d(\ell)\). For precision, at each other sieving prime
\(r\) outside a fixed bad set the density of the union of the zero
loci of the prime forms is
\[
 g(r)=(k+\chi(r))/r+O_k(r^{-2}),\qquad \chi(r)=(-1/r).
\]
This follows by counting solutions of each norm equation for
\(w\ne0\), where their right sides are distinct, and for \(w=0\).
For squarefree sieve modulus \(m\) coprime to \(\ell\), the CRT gives
the main term with factor \(g(m)\) and total unsieved leading count
\(O_d(\tau R_*^3/\ell^2)\). Counting each residue class in a
rectangular box of sides \(O(R_*),O(R_*),O(\tau R_*)\) gives an
error at most \(O(R_*^2\ell m+R_*(\ell m)^2+(\ell m)^3)\)
after summing over classes. The Selberg weights in (7.9), using
\(g\) here, have denominator \(\gg(\log Z_*)^k\) uniformly in the
omitted prime by the same Euler-product proof as Lemma 7.2.
With \(Z_*=R_*^{1/100}\), every prime pattern survives the sieve,
\(m=[m_1,m_2]\le Z_*^2\) and the weights are
\(O_\epsilon(m_i^\epsilon)\). Summing the errors over
\(m_1,m_2< Z_*\) and \(\ell\le R_*^{1/100}\) costs
\(O(R_*^{27/10})\), even with the prime logarithm weights.
Thus the total weighted removal in this range is
\[
 O_d(\tau R_*^3/(L_*\log L_*))+O_d(R_*^{27/10}).
\]
All implied constants may depend on the fixed pattern data.

For \(\ell>R_*^{1/100}\), fix an actual norm prime
\(a_1^2+b_1^2\) in range. The positive integer \(G_\pm=O(R_*^2)\)
has only boundedly many such prime divisors. At each of them there
are at most \(2d(T_*/\ell+1)\) possible \(w\) by the same nonzero
constant term. Summing over the \(O(R_*^2)\) lattice pairs and
including the weights costs
\(O_d((\tau R_*^{3-1/100}+R_*^2)(\log R_*)^k)\).
These bounds hold for each of the finitely many positions and signs.

Choose \(L_*\) sufficiently large first, so that both leading tail
bounds together cost less than half the finite-cutoff main lower
bound, possible since \((\log L_*)^{4k-1}/L_*\to0\). Then take
\(R_*\to\infty\) with \(\tau\to0\) sufficiently slowly, as in
Sun Section 9.1, so that all remaining errors are smaller than the
remaining margin. In particular no asymptotic uniform in growing
ray fields is invoked. This proves the asserted additional avoidance
with arbitrarily large prime values and \(N/w^2\to\infty\).

## 4. Ordered integer realization

Let \(n\ne0\) be an integer. The eventual family is
\[
 X=n,\quad H=[h_*]R,\quad U=[n]H,\quad V=[n](H-R).
\]
In particular \(U-V=[n]R\) is fixed. Fix
\(2H_0=n^2\operatorname{Tr}x([n]R)\), then \(M\) by (4), and put
\(a_*=M+16\). The sixteen positions \(\theta_i\) are the distinct
roots in \(z\) of \(G(a_*-z)G(a_*+z)\). Include also the dummy
position zero. All these choices precede the prime selection.

**Fixed places.** Take a finite set \(S_n\) including the fixed
exceptions and \(2,3,7\), all divisors of \(n\), and all support primes
of the nonzero coordinates of \(R,[n]R\) at both embeddings.
Include coefficient denominators, the support of \(a_*\), the
nonzero positions, differences of positions, and nonzero evaluations
of \(x,y\) at all positions. Include any fixed bad primes of the
Laurent expansion
\[
 c=4z^{-4}(1+O(z^{-1}))
\]
outside which the relative series is integral. This expansion follows
directly from the leading terms \(G(x)\sim z^8,H_y\sim z^4\).

Fix a modulus \(N_{\rm loc}\) such that \(h_*\equiv1\bmod N_{\rm loc}\)
keeps the raw tests \(C,I,J,K\) bounded at every fixed place.
Indeed by compactness one can keep \(H\) close to \(R\) at the finite
places, so \(U\) stays near \([n]R\). Although \(H-R\) tends to
the identity, the functions
\(nS_{[n]Q}-S_Q\) and \(n^2f_Qf_{[n]Q}\) extend to zero there:
in the parameter \(\zeta=-x/y\) the expansion
\(\zeta([n]Q)=n\zeta+O(\zeta^5)\) holds over each characteristic-zero
local field. For the real places take the compact closure of the
cyclic subgroup generated by the two real images of \(R\). Enlarge
\(N_{\rm loc}\) by its component-group order. Every further
nonempty progression within the given class has closure the same
translate of the connected component, since multiplication by a
nonzero integer is surjective there. Both projections on the
connected component are nonconstant by nontorsion, so one can fix
a relatively open neighborhood there, with compact closure away
from the finitely many forbidden point values in each projection.
The tests are then bounded over the reals as well. Finitely many
forbidden global indices may always be omitted.

Choose a dilation \(D_0\) divisible by \(N_{\rm loc}\), clearing
the position denominators, with sufficiently large valuations
at the primes in \(S_n\). For \(z=N/(D_0w)^2\) take the prime
positions
\[
 p_i=N-D_0^2\theta_i w^2.
\]
Use Section 3 with all odd support primes of \(2nN_{\rm loc}\)
in the base avoidance, and the degree-sixteen binary form given
by clearing fixed rational denominators in
\[
 (D_0^2 v)^{16}\bigl(G(a_*+\xi)^2+
         3(a_*+\xi)^8G(a_*-\xi)\bigr),\qquad \xi=N/(D_0^2v).
\]
Here the variables of the form are \(N,v\), with \(v=w^2\)
at evaluation. The leading coefficient before clearing is 4.
Choose all positions large, outside the fixed support and
\(D_0\), with \(z\) sufficiently large and positive. The dummy
prime \(N\) exceeds \(w\) and is prime to \(D_0\).
No prime position divides \(w\), by their sizes.
Thus at the fixed finite places \(z\) has sufficiently deep poles.
Uniformly in the allowed point neighborhoods we have \(c\to0\),
\(W\to1,D_g\to0,t_0\to1\), also over the reals with \(c>0\).
In particular all real denominators are nonzero, including the
trace and \(1+D_g\). The depth at 2 makes \(c\) a square in
\(\mathbb Q_2\) of valuation at least four.

**Foreign primes.** At each nondummy position prime the corresponding
factor has valuation one and every other contact factor is a unit.
The harmonic formula gives \(v_p(c)=-1\). Elsewhere outside
\(S_n\), a nonintegral slope gives \(v_p(c)=-4v_p(z)>0\) even,
which also handles any new primes introduced by \(N_{\rm loc}\).
For an integral slope outside the position primes the two \(G\)
values are units by the complete prime factorization. A nonunit
\(y\) then gives \(v_p(c)=-4v_p(y)\), even. For unit \(y\),
\(c\) is integral and its numerator is exactly
\(G(y)^2+3y^8G(x)\) up to a local unit. The dummy prime needs
no separate contact condition and has both \(G\) values units.

Let \(\mathcal F\) consist of all primes outside \(S_n\) with
\(j_p=v_p(c)>0\) odd. They divide \(\Phi(N,w^2)\), since they have
\(p\nmid D_0w\). They are prime to \(2nN_{\rm loc}\) and to every
selected reduction order by Section 3.

**Index.** For each nondummy prime the retained Gaussian ray gives
the two orders \(d_i^\pm=(a_i\pm1)^2+b_i^2\) in the two slots,
where \(p_i=a_i^2+b_i^2\). Orient the primary slot by the plus sign.
Use
\[
 h_*\equiv0\pmod{d_i^+/4},\qquad
 h_*\equiv1\pmod{d_i^-/4},\qquad
 h_*\equiv1\pmod{N_{\rm loc}} .
\]
The ray has \(v_2(d_i^+)=2,v_2(d_i^-)=6\). The plus moduli
are odd, and the odd order factors satisfy the self- and
cross-avoidance. By the halving lemma the two indicated congruences
make \(H\) formal in the primary slot and \(H-R\) formal in
the other slot.

For each foreign \(p\) let \(g_{p,\lambda}\) denote the order
of the reduction group over the residue field in slot \(\lambda\),
including the inert case. Add
\[
 h_*\equiv0\pmod{p^{\,j_p+1+\max_\lambda v_p(g_{p,\lambda})}} .
\]
For every prime \(q\mid 2n\) also require \(h_*\equiv1\bmod q^{e_q}\)
where \(e_q\) is at least the maximum of \(v_q(g_{p,\lambda})\)
over all foreign slots (use zero for an empty set).
These simultaneous refinements are compatible by the proved
avoidance properties and \(p\nmid 2nN_{\rm loc}\).
They leave a progression, so make the prescribed real choice
and avoid the finitely many forbidden indices. All four points
are now genuine finite nontorsion points and the retained chart
fills all point coordinates with the already fixed trace.

**Foreign valuation check.** Fix \(p\in\mathcal F,\ j=j_p\).
At either slot the reduction order of \(H-R\) is prime to \(2n\).
Consequently \(H-R,V\) either both reduce to the identity or both
have unit abscissae, since neither reduces to \((0,0)\).
In the formal case the unit multiplication expansion makes the
slope error integral. Hence \(I,K\) are integral at every slot.
There is a second consequence of the index choice. For
\(Q=H\) or \(U\), whenever \([2]Q\) is formal, its depth is at
least \(j+1\). Indeed \(Q=[k h_*]R\) with \(k=1,n\), and the
reduction order of \(R\) still divides \(2k h_*/p^{j+1}\) if
it divides \(2k h_*\), by the exponent chosen above.
Multiplication by \(p^{j+1}\) on the formal group proves the
claim. In particular any approach of \(U\) to \((0,0)\) has
depth \(>j\), using the translation by this two-torsion point
and the unit multiplier 2.

The two alternate nonconstant terms of \(W\) thus have positive
valuation. The primary ones have valuations
\[
                   3j+4v(C),\qquad j+v(J).
\]
They are odd when finite. If \(H\) is formal of depth \(d>0\),
then \(U\) is formal of depth \(d\) and \(v(J)=4d\). If \(H\)
reduces to \((0,0)\) at depth \(d\), then \(U\) is there or
formal at the same depth, according as \(n\) is odd or even,
and \(v(J)=-4d\) or \(0\). In all these cases the valuations
are distinct modulo four. For a unit abscissa of \(H\) we have
\(v(J)\ge0\) unless \(U\) reduces to \((0,0)\). In that last
case at depth \(d>j\) we have \(v(J)=-2d\) and \(v(C)=-d\),
so \(3j-4d<j-2d<0\). Thus every negative minimum is unique and
every integral slot of \(W\) is 1 modulo \(p\).

It follows that \(1+D_g=(\operatorname{Nm}W+1)/\operatorname{Tr}W\)
has valuation at most zero. With two integral slots the quotient
is a unit, with one pole the numerator and denominator have its
valuation, and with two poles the valuation is at most the larger
pole valuation. Hence \(t_0\) is a unit at every foreign prime.

**Selected primes and actual pole.** At a nondummy selected prime,
the passing errors have depth at least three by formal multiplication
and both reciprocal products depth at least four. Thus \(W\) is
1 modulo the prime in the passing slot. In the other slot the two
reciprocal products are units because the opposite points reduce to
the signed fixed points \(R,[n]R\). The negative minimum is unique
by Section 2, so the other slot is a pole. It follows that
\(v_p(D_g)>0\), allowing \(D_g=0\), and \(v_p(t_0)=-1\).

Consequently
\[
                 b_{\rm pole}=7u/T_p^2=7c/t_0^2
\]
is positive and less than one, of dyadic class seven and depth at
least four, and has square reduced denominator. Indeed the fixed
finite places give positive valuations, the selected primes
valuation one and the foreign primes positive valuation. Every
remaining prime has even valuation. Invoke the retained BB theorem
on this actual scalar and use the explicit 49-parent projective
lift at \(7c,t_0\). Multiply \(p_0,q_0,U_0,V_0\) by \(u\),
leaving the other three coordinates unchanged. This gives (3)
without any extra assumption on a prescribed pole fibre.

For \(n=0\) take the old chart \(H=[2]R,s=S,t=T,Y=Z=d=0\)
and \(h=t^2/(s-t)\), where the parent computes
\(\operatorname{Nm}(S-T)=7199/328\). The half-trace is still
set by its displayed row. Every raw test vanishes, \(W=1,D_g=0\),
and \(t_0=1+c\). Use the same contact preparation for this
fixed \(M\), omitting all index choices and divisors-of-\(n\)
conditions. The selected and foreign valuations of \(t_0\)
are again \(-1\) and 0 respectively. The same pole lift finishes
this remaining case.

## 5. Coefficient replay and scope

Run `python3 check48.py` in the same folder (tested with SymPy
1.14.0). The optional `--output quadrics.json` emits the integral
parametric row list. Supplying the 49-parent quadrics file with
`--parent PATH` also verifies the 26 unchanged rational rows up to
nonzero rational multiples after reindexing. The two polynomial
expansions by symmetry of monomial pairs and direct symbolic squaring
agree on 1015 parameter-separated terms and 1011 coordinate profiles.
Each of the fixtures \(B=1,9,65\) has 1011 terms, maximum absolute
coefficient 5531402752 and support all 48 variables. The script also
checks 96700 foreign depth profiles and 102 small-prime examples of
the new collision bound. The fixtures serve only for exact algebra
and the finite checks do not establish the arithmetic inputs.

The underlying paired point and comparison charts derive from Gabe
Conant's supplied notes with Astra 6.2 and earlier project work.
The additional finite-weight sieve, the foreign index refinement
and the resulting ordinary-abc count are the contributions here.

## 6. A smaller coefficient prescription

We can keep the linear coefficient growth of the [earlier diagonal normalization](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/296b353f36e0026aa437f4e8230d0e1946491b55/computation/affine_contact_width_20261209/quartics/linear_height/README.md) after removing the inverse. The new [integral system](system-48.json) has exact primitive maximum coefficient **\(9B+149\)**. This holds for every odd \(S_*\ge3\), with \(T_*=9S_*, B=T_*^4-16\). The definition requires a sufficiently large \(S_*\).

Use new variables \(v_i\) with the old indexing of §1. Make these substitutions, leaving all unlisted coordinates unchanged:
\[
 H_0=T_*v_8,\quad X_4=T_*v_{28},\quad u=S_*v_{40},\quad
 x'=2T_*^2v_{41},\quad y'=\tfrac23 T_*^2v_{42},\qquad
 M=(x'+y')/2-16,\quad z=(y'-x'+8)/2.
\]
Write \(r=2T_*^2v_{43}, r'=\tfrac4{27}T_*^2v_{44},
 k=2T_*^2v_{45}, k'=4T_*^2v_{46}\). Substitute
\[
  (r_x,r_y,s_x,s_y)=(r+16,r'+16,k+65r+256,k'+65r'+256),
 \quad F=18T_*v_{47},\qquad H_y=3T_*^2v_{48}.
\]
This triangular coordinate change has a rational inverse at every stated parameter, including all zero-input tuples. To each value residual (scaled value minus \(g\)) add 4225 times the corresponding fourth-power residual \(s_i-r_i^2\). Indeed
\[
 g(r+16,k+65r+256)-4225(k+65r+256-(r+16)^2)=k(k-720).
\]
Remove each row's common power of \(S_*\) and divide by its positive rational content in the joint variables. These operations are reversible for the common zero set. Square and add the resulting rows.

The script `balance.py` regenerates every row by the substitutions, verifies the two expansions and checks the published system. There are 1002 coefficient polynomials, with 1003 terms when separating powers of the parameter. The coefficient on the fourth power of the literal input is one. The constant term is \(P=9T_*^4+5\), and for each coefficient \(g_*(S_*)\) the polynomials \(P\pm g_*\) have nonnegative coefficients after \(S_*=s+3\). This proves the claimed exact maximum on the entire indicated ray. Run `python -B balance.py --write` to regenerate the system, or omit the option to verify the existing file.

## Lead review on 12 December

I checked the analytic interfaces in [Sun v5](https://arxiv.org/html/2610.20691v5#S7), including the density of the norm fibre, the order of the cutoffs, and the independence of the leading constants from the growing cutoff. In the fixed ray conditions the prime 7 uses the special class \(1+3i\) modulo 7. Other requested odd primes use the class \(i\) away from 7. The two order residues at 7 are 6 and 2, both nonzero. The extra polynomial obstruction restricts at most \(4d\ell\) classes of three coordinates modulo \(\ell\). The error bound with the three sieve summation indices costs at most \(R_*^{2.06+o(1)}\) before rounding to the stated exponent. The index congruences at foreign primes, including nonprimitive reductions of \(R\), use the full residue group orders. They come after selecting the packet. This is stronger than invoking Theorem 7.1 as a bare existence statement.

The [separate expansion](independent.py) builds the original field equations in another polynomial ring. It verifies the 38-row count, the literal input, degree, content and expansion. The three fixtures agree with §5. Run `python -B independent.py` with Python 3.12 and SymPy 1.14. These checks complement the all-depth proofs above. The group input can be supplied by the [elementary carrier argument](../../../docs/audits/compact_quartics_20261212/saturation.md). The analytic prime estimates, trace-height theorem and BB realization remain external inputs.
