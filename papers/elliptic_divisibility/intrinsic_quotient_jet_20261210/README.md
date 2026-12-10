# Intrinsic arbitrary-precision quotient test and exact semilocal projection

## Result and scope

Continue the [nonreal-kernel detector](../nonreal_kernel_20261210/README.md), at base
e6d8de86fd557e86c02dcbb87ab0ec8c590ce510. Retain the certified Mordell–Weil input
\(E(\mathbb Q)=\mathbb ZG\), where \(E:y^2=x^3-4\), \(G=(2,2)\) (432b1), weak rational
abc with exponent \(16/15\), and the class-seven pole theorem of
[Bhargava–Burungale, v2, Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2).
We add a rational input \(X\) to the intrinsic divisibility relation. For any fixed
positive integer \(N\) the resulting relation on \(X,H,U\) has all of the following properties.

* It uses one shared two-parameter BB pole, no independent contact parameter, and
  six total ordinary coordinates after finite-algebra encoding, including \(X\).
* Above a fixed sufficiently large reference index \(h\), a witness forces
  \(U=[m]H\) for an integer \(m\), and congruences \(X\equiv m\) to precision
  at least \(N\) at every consumed prime.
* For every true pair \(U=[m]H\), \(X=m\), all the required rational lifts exist,
  with no prime supplier. In fact the precise congruence conditions below are
  necessary and sufficient on a prepared branch.
* **This is not a definition of the integers.** At a fixed large reference its
  input projection is exactly a semilocal ring. With the reference allowed to
  vary, the projection is all of \(\mathbb Q\). Thus arbitrary fixed local
  precision and uniform global pole realization are not sufficient for the
  missing input bridge.

The last assertions concern actual rational witnesses, not only local
solubility or approximate pole candidates.

## 1. Carrier and formal jet

Write \(H=[h]G,\ U=[j]G\), both nonidentity, with affine coordinates
\((a,\eta),(b,\theta)\). Put \(P=\phi(H), Q=\phi(U)\), using the degree-three
isogeny to \(E':y^2=x^3+108\):
\[
 \phi(x,y)=(x-16/x^2,\ y(1+32/x^3)).
\]
Let \(z_R=-x(R)/y(R)\) for \(R=P,Q\).
Here \(a,b>1\), and both coordinates of \(P,Q\) are nonzero: a zero
abscissa would give \(y^2=108\); a zero ordinate would give \(x^3=-108\).
In particular all the displayed rational functions have nonzero denominators
on rational nonidentity source points.

For the parameter \(z=-x/y\) let \(\ell_N(z)\) be the truncation through
degree \(N\) of the normalized formal logarithm of \(E'\).
Its coefficients are fixed rational numbers, computable from
\(w=-1/y=z^3+108w^3\) and
\[
  \omega=(zw'/w-1)\,dz/2.
\]
At good odd \(p>N+1\), for a formal point \(R\) of depth \(d\ge1\),
\[
 v_p(\ell_N(z_R))=d,\qquad
 v_p(\log_{E'}R-\ell_N(z_R))\ge (N+1)d.
\]
Indeed the invariant differential has integral coefficients, so the coefficient
of \(z^n\) in the logarithm has valuation at least \(-v_p(n)\).
For \(n=N+1\) this gives the bound directly. If \(n>N+1\) and \(p^k\mid n\)
with \(k\ge1\), then \(n\ge p^k\ge N+1+k\). This proves the claimed tail
bound termwise. The leading coefficient is one. The formal logarithm is
additive on the good formal subgroup and is injective there.

Use two tests, defined without inverting a truncation:
\[
 F=1/x(Q),\qquad B_X=(\ell_N(z_Q)-X\ell_N(z_P))/z_P^N.
\]

## 2. Fixed coefficient menu and the shared pole

Let \(S_0\) contain all primes at most \(\max(7,N+1)\); take \(S_0\) to
be exactly this set. Fix a prime \(q_0\equiv3\bmod4\) outside \(S_0\).
Use the finite menu
\[
 \lambda={2^8 r\over q_0^{2L}}
       \prod_{p\in S_0\setminus\{2,3,7\}}p^{\epsilon_p},
 \quad r\in\{1,2,3,6,7,14,21,42\},\quad\epsilon_p\in\{0,1\}.
\]
Fix a positive integer \(L\) large enough that every \(\lambda<1\).
Set \(S=S_0\cup\{q_0\}\). For each \(H\) choose a prepared menu member:
for the extra primes in \(S_0\) choose \(\epsilon_p\) so that
\(v_p(c)\) is even for \(c=\lambda/a\). Choose \(r\) so that
\(c\in 7\mathbb Q_2^{\times2}\); these eight values represent all eight
classes in \(\mathbb Q_2^\times/\mathbb Q_2^{\times2}\).
The choices of \(\epsilon_p\) are independent of \(r\).
At \(p=3,7,q_0\), \(v_p(a)>0\) would give \(\eta^2\equiv-4\bmod p\),
impossible. Negative valuations of \(a\) are even, by the integral
Weierstrass equation. Thus \(v_p(c)\) at 3 and 7 is nonnegative, and
at \(q_0\) is even. At 2 we have \(v_2(a)\le1\): if \(4\mid a\) in
\(\mathbb Z_2\), then \(\eta^2/4\equiv7\bmod8\). Consequently
\(v_2(c)\ge7\), and it is even on the prepared branch.

Now set
\[
 W=(1+2cF^2)(1+2cB_X^2),\qquad t=1+c/W,\qquad e=c/t^2.
\]
The only pole equation is
\[
 Z_{\rm BB}^2=(1-e)(v^4-e^2)(w_0^4-e^2).
\]
Here \(v,w_0\) are ordinary rational pole parameters. All denominators
are nonzero for every rational source tuple, since \(c>0\), \(W\ge1\),
\(t>1\). In particular \(0<e<1\).

By the BB lemma, a rational pole witness forces all negative valuations
of \(e\) to be even. Conversely, square denominator, \(0<e<1\),
\(v_2(e)\ge3\) and \(e\in7\mathbb Q_2^{\times2}\) suffice for a rational
pole witness. We use exactly that global converse, not a local-global
assertion about an arbitrary genus-one curve.

## 3. Exact local inequalities

For odd \(p\) with \(v_p(c)=-d<0\), \(d\) odd, each factor
\(1+2cA^2\) has valuation \(\min(0,-d+2v_p(A))\). There is no
cancellation (also when \(A=0\)). Both valuations are nonpositive.
The requirement \(v_p(e)\ge0\), necessary at this odd depth, is
equivalent to
\[
 v_p(t)<-d/2\quad\Longleftrightarrow\quad v_p(W)>-d/2.
\]
The second equivalence follows from \(t=1+c/W\) and the strictly
negative threshold. Hence each of \(F,B_X\) must have valuation
strictly greater than \(d/4\).

For \(p\notin S\), the consumed primes are exactly
\[
 \mathcal T(H)=\{p\notin S:v_p(a)>0\ {\rm odd}\}.
\]
If \(d=v_p(a)>0\), \(\phi(H)\) is formal of depth \(d\): the term
\(-16/a^2\) dominates its abscissa. The bound on \(F\) forces
\(\phi(U)\) to be formal at every consumed prime.

Use the prior intrinsic abc argument, recalled here to make the
cutoff uniform for the enlarged \(S\). Write \(a=A/B^2\), \(\eta=C/B^3\)
in lowest terms. Then \(A>B^2,\ C^2+4B^6=A^3\). With
\(\kappa=16/15\), division of this triple by its common gcd (at most 4)
gives
\[
 \log\operatorname{rad}(A)\ge(3/\kappa-2)\log A-O(1),
 \qquad
 \sum_{v_p(A)=1,\ p\notin S}\log p
 \ge(6/\kappa-5)\log A-O(1).
\]
The second bound uses \(\prod_{v_p(A)=1}p\ge\operatorname{rad}(A)^2/A\).
For \(q=\widehat h_E(G)>0\), the last bound is
\((5/4)qh^2-O(1)\). If \(g=\gcd(|h|,|j|)\), both formal images force
all those primes to divide the denominator square root of
\(x(\phi([g]G))\). Its logarithm is at most \(3qg^2+O(1)\), by the
degree-three canonical height formula. If \(h\nmid j\), then
\(g\le |h|/2\), leaving the strict margin \(qh^2/2\).
A fixed sufficiently large cutoff \(h_0\) therefore guarantees \(h\mid j\)
on **every** menu branch. Explicit weak abc and fixed-curve effective
height bounds give a computable cutoff; no numerical cutoff is claimed.

Once \(j=mh\), \(m\) a nonzero integer, the formal depth of \(Q\)
at a consumed prime is at least \(d\), so \(v_p(F)\ge2d\) and the
first factor of \(W\) is a unit. The passing condition is now exactly
\(v_p(B_X)>d/4\). Put
\[
 k_N(d)=(N-1)d+\lfloor d/4\rfloor+1.
\]
Since \(\log Q=m\log P\), the formal jet estimates yield
\[
 v_p(\ell_N(z_Q)-m\ell_N(z_P))\ge(N+1)d,\qquad
 v_p(\ell_N(z_P))=d.
\]
Therefore \(v_p(B_X)>d/4\) is **equivalent** to
\(v_p(X-m)\ge k_N(d)\). In fact \(k_N(d)\le Nd\), so the jet error
cannot cancel a lower-valuation term coming from \(X-m\).
At \(d=1\) the precision is \(N\); for every positive odd \(d\) it
is at least \(N\).

For a prepared \(\lambda\), these tests exhaust the possible negative
odd valuations of \(e\). At an odd prime with \(v_p(c)\) even, the
valuation of \(e\) is even, independently of \(W\).
At an odd prime with \(v_p(c)>0\) odd, the same no-cancellation rule
gives \(v_p(W)\le0\), hence \(v_p(t)=0\) and \(v_p(e)>0\).
At 2, \(v_2(2c)\) is odd on the prepared branch, so both factors
have nonpositive valuation. Since \(v_2(c)\ge7\), \(t\) is a unit.
Thus \(e\in7\mathbb Q_2^{\times2}\) and \(v_2(e)\ge3\).
The fixed bad primes were handled by the menu.

It follows that for each fixed \(|h|>h_0\) and a prepared coefficient
the precise relation is
\[
 \exists v,w_0,Z_{\rm BB}\in\mathbb Q:
 Z_{\rm BB}^2=(1-e)(v^4-e^2)(w_0^4-e^2)
 \quad\Longleftrightarrow\quad
 \begin{cases}
 j=mh,\ m\in\mathbb Z\setminus\{0\},\\
 X-m\in p^{k_N(v_p(a))}\mathbb Z_p\quad(p\in\mathcal T(H)).
 \end{cases}
\]
In particular every true integer quotient admits a global rational
lift for every reference in the cutoff range.

## 4. Exact obstruction to the input bridge

Fix \(H\) above the cutoff and a prepared menu member. On existentially
quantifying \(U\) and the pole variables the resulting \(X\)-set is precisely
\[
 R_H=\bigcap_{p\in\mathcal T(H)}(\mathbb Q\cap\mathbb Z_p).
\]
Necessity follows from the congruence to an integer. Sufficiency follows
by the Chinese remainder theorem: for \(X\in R_H\), pick a nonzero
integer \(m\) congruent to \(X\) modulo the finitely many prescribed
prime powers, take \(U=[m]H\), and apply the exact global lifting
theorem. The entire progression of nonzero integers \(m\) in this
residue class works. Thus there are arbitrarily large hidden quotients
even for a fixed rational input and a fixed reference.
The assertion about \(R_H\) is also exact for the union of all menu
branches, because all branches force the same congruences outside \(S\)
and a prepared branch always exists.

In fact the union of these \(R_H\), for \(|h|>h_0\), is \(\mathbb Q\).
For arbitrary rational \(X\), consider the finite set of primes outside
\(S\) dividing its denominator. Multiply \(G\) by a common multiple of
its reduction orders at those good primes, then take an arbitrarily
large further nonzero multiple \(H\). At each prescribed prime
\(H\) is formal, so \(v_p(a)<0\) is even and that prime is not
consumed. Thus \(X\in R_H\). This supplies rational global witnesses
for every rational input, including nonintegers.
Merely raising \(N\) or allowing a finite menu of fixed precisions
does not change this conclusion.

More generally, freeze all carrier points in any proposed receiver
with a BB scalar \(e=c/t(X)^2\), where \(c\in\mathbb Q^\times\) is
independent of \(X\) and \(t\) is rational in \(X\). If a rational
\(X_0\) has a prepared lift with all rational functions defined, then
the same is true in a sufficiently small neighborhood of \(X_0\)
in the real topology and at the finitely many primes where
\(v_p(c)\) is odd, together with 2. At these places use continuity
and nonzero \(t(X_0)\) to preserve valuation, sign and preparation.
At all other places even parity holds automatically. Extra finitely
many open conditions may also be retained. Such a neighborhood
contains nonintegers by weak approximation (or choose rational
perturbations with large new-prime denominators).
BB supplies an actual rational pole lift throughout it.
This statement does not cover extra algebraic equations restricting
\(X\) or scalars with genuinely input-dependent squareclass.

## 5. Polynomial compiler and degree

This is a partial relation, not a literal record. For the sign-forgotten abscissa projection the ordinary coordinates
are \(X,a,b,v,w_0,Y\), where the last coordinate is the finite-character
selector. The two ordinates and the BB square root are finite roots,
not ordinary coordinates. Work over \(\mathbb Q[X,a,b,v,w_0]\) with
the monic quadratic relations
\(\eta^2=a^3-4,\theta^2=b^3-4\).
Use weight 2 for both ordinates and weight 1 for ordinary base coordinates.

Write
\[
 P_a=-a(a^3-16),\quad D_a=\eta(a^3+32),
 \qquad z_P=P_a/D_a
\]
and similarly \(P_b,D_b\) for \(Q\).
Let \(L_a=D_a^N\ell_N(P_a/D_a)\), \(L_b\) similarly. Clear the
two tests as \(F=P_F/Q_F,\ B_X=P_B/Q_B\), with
\[
 P_F=b^2,\ Q_F=b^3-16,\quad
 P_B=L_bD_a^N-XL_aD_b^N,\quad Q_B=D_b^NP_a^N.
\]
Their respective numerator/denominator weights are at most
\((2,3),(10N+1,9N)\).
Set
\[
 N_W=(aQ_F^2+2\lambda P_F^2)(aQ_B^2+2\lambda P_B^2),
 \qquad L_W=a^2Q_F^2Q_B^2,\quad T=aN_W+\lambda L_W .
\]
Then \(e=A_e/B_e\), with \(A_e=\lambda aN_W^2,\ B_e=T^2\).
The weights of \(N_W,L_W,T,A_e,B_e\) are bounded by
\(20N+9,18N+8,20N+10,40N+19,40N+20\).
Adjoin the third monic quadratic
\[
 Z^2=R,\qquad R=B_e(B_e-A_e)(B_e^2v^4-A_e^2)(B_e^2w_0^4-A_e^2).
\]
This is precisely the BB equation with \(Z=B_e^3 Z_{\rm BB}\).
The weight of \(R\) is at most \(240N+128\); give \(Z\) weight
\(M=120N+64\). All three monic quadratics give a rank-eight finite
algebra with the usual monomial basis.

For each menu member use the scalar guard
\[
 g_0=(a^3-4)(b^3-4)
 \prod_{k=1}^{h_0}(a-x([k]G))\,\operatorname{Nm}_4(R),
\]
where the norm is in the rank-four ordinate algebra.
Its degree is at most \(6+h_0+8M\).
Every rational source pair has all denominators nonzero, even for
the other choices of signs of the ordinates. On a prepared branch
\(c\in7\mathbb Q_2^{\times2}\), \(e=c/t^2\) is nonsquare and
\(0<e<1\) for **all** signs. Hence \(R\ne0\) at all four ordinate
characters for every rational \(v,w_0\), and the guard does not lose
any prepared lift. The two ordinate radicands do not vanish on
rational source pairs.

Use \(\Omega_l=\eta+l\theta+l^2 Z\) for \(1\le l\le57\).
For each guarded specialization, at most two values of \(l\) fail
to separate each pair of the eight distinct geometric characters;
there is a separating member. Let \(\Delta_l\) be the determinant
of the power basis \(1,\Omega_l,\ldots,\Omega_l^7\) in the monomial
basis and \(C_l=g_0\Delta_l\); let \(M_l\) be multiplication by
\(\Omega_l\). The factor
\[
  \det(C_l(YI-M_l)-I)
\]
has a rational root in \(Y\) exactly on the corresponding guarded
specializations with a rational character. If \(C_l=0\) it is
one; otherwise a rational eigenvalue of the primitive element
forces a rational character. Conversely set \(Y\) equal to the
character value plus \(1/C_l\). Multiply over the finite menu and
the 57 choices and clear fixed rational denominators. This is one
polynomial in the six coordinates. Soundness of each factor uses
only its guard and the actual rational point equations; completeness
uses the prepared menu member. No extra sign or inverse coordinates
are omitted.

For \(J=8\cdot 2^{|S_0\setminus\{2,3,7\}|}\) menu members, an upper
bound for total degree is
\[
 456J\big(h_0+6+37(120N+64)\big).
\]
Indeed \(\deg\Delta_l\le28M\); the degree of \(C_l\) is at most
\(h_0+6+36M\). Weighted basis differences telescope in each term
of the characteristic determinant. The displayed coarse bound
counts every branch and the guard; it is not an optimized expansion.

## 6. Signed slope compiler

To retain the exact signed relation on \(H,U\), not just an
existential choice of signs for their abscissae, use the
[localized trace selector](../../pole_parameters/localized_trace_selector_20261210/README.md).
Replace the two ordinary abscissae by slopes \(u_H,u_U=y/x\),
and adjoin the monic cubics \(a^3-u_H^2a^2-4=0\),
\(b^3-u_U^2b^2-4=0\); substitute \(\eta=u_Ha,\theta=u_Ub\).
Each slope determines at most one rational point, including its sign.
The previous polynomial clearing identities continue to hold.
Weight the two abscissae by 2 and the ordinates by 3.
Doubling the preceding weight bounds is sufficient, giving
terminal root weight \(M'=240N+128\) and a free algebra of rank 18
(two monic cubics and the terminal quadratic).
Use the guard \(\prod_{k=1}^{h_0}(a-x([k]G))\) as an algebra element,
of weight at most \(2h_0\). No whole-character norm of the radicand
is needed. At a rational character every denominator is nonzero
by the actual point equations and the positive real gate.
The localized trace selector recognizes precisely a rational
character on this guard even if the other roots are complex
or the terminal root is repeated.
The six ordinary coordinates are now \(X,u_H,u_U,v,w_0,Y\).
A degree bound is the selector formula of that note with
\(D=18,\ s=3,\ G_0=2h_0,\ W_g=M',\ W_b=M'+8\), multiplied by
the finite coefficient menu size \(J\).
This is a full polynomial prescription for the signed partial
relation. It still has the exact semilocal and all-rational
projections of §4.

## 7. Next step

A full bridge within the remaining three ordinary coordinates
must break the exact semilocal projection above, e.g. by a genuinely
input-dependent squareclass and a new soundness mechanism bounding
the hidden quotient, or by a different algebraic coupling. A bound
only on finitely many local errors, even with arbitrarily high fixed
precision and complete global realization, is insufficient.
No literal 9-variable or 19-variable quartic construction follows.
