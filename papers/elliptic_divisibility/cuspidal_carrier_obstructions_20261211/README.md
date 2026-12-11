# Two obstructions to a moving cuspidal carrier

Consider \(E_u:y^2=x^3+u(x-1)\) with marked point \(P=(1,1)\), for \(u\ne0,-27/4\). At the additive fibre \(u=0\) the smooth group is additive, with coordinate \(x/y\) sending \(P\) to \(1\). This suggests replacing a reference pair by direct additive comparison. The following unconditional results distinguish two independent difficulties: certification of rank one and saturation of the marked point. Neither result is a lower bound for all Diophantine definitions.

## Rank three is dense in finite local open conditions

The discriminant is \(-16u^2(4u+27)\). The geometric singular fibres are II at \(0\), \(I_1\) at \(-27/4\), and III* at infinity; in the last chart the minimal coefficients at \(t=1/u\) are \(a_4=t^3,\ a_6=-t^5\). The surface is rational, with Picard number ten, and Shioda–Tate gives geometric generic rank \(10-2-7=1\).

Nevertheless, every nonempty open condition on \(u\) at finitely many places contains rational \(u\) for which \(E_u(\mathbb Q)\) has rank at least three. In fact fix such local targets \(u_v\) and choose two rational squares \(s_i=a_i^2\ne0,1\) sufficiently close to \(1\) simultaneously there, with the numbers \(s_i^3/(s_i-1)\) distinct. Adjoin
\[
           v_i^2=s_i^3+(s_i-1)u,\qquad i=1,2.
\]
Eliminating \(u\) gives a smooth conic with the rational point over \(u=0\) given by \(v_i=a_i^3\). On its function field let \(Q_i=(s_i,v_i)\). The independent sign changes on \(v_1,v_2\) show that \(P,Q_1,Q_2\) are independent whenever all three are non-torsion. They are non-torsion: they specialize at the indicated cuspidal fibre to the nonzero elements \(1,1/a_1,1/a_2\) of the smooth additive group in characteristic zero. The specialization map on the smooth group sends torsion to torsion.

The local targets \(u_v\) lift to the conic since both radicands can be made arbitrarily close to \(1\) at each place. The rational conic has weak approximation and thus has infinitely many rational parameters near these lifts. They have unbounded height on its projective line parametrization. The [specialization theorem](https://doi.org/10.1515/crll.1983.342.197) preserves independence for parameters of sufficiently large height. This proves the claimed density. It rules out a rank-one certificate that uses solely a finite conjunction of open local conditions on \(u\); it does not rule out more restrictive global parameter sets.

## An exact false half-index at any fixed precision

Take \(z=w^2-1\) and put
\[
 u=\frac{(z-3)(z+1)^3}{4}=\frac{(w^2-4)w^6}{4},\qquad
 Q=\left(\frac{z^2-1}{2},\frac{(z+1)^2(z-2)}2\right).
\]
The curve equation and the duplication identities give \(Q\in E_u(\mathbb Q)\) and \([2]Q=P\) wherever the displayed points and slope are defined. In particular the duplication slope is \(z\), and its resulting coordinates are \(1,1\). At an odd prime with odd valuation of \(u\), \(w\) is a unit with \(w\equiv\pm2\), and \(a=v_p(u)=v_p(z-3)>0\). The other zero contributes even depth from \(w^6\), and a pole of \(w\) gives the even valuation \(8v_p(w)\). At the odd contact branch \(Q\) reduces to the smooth point \((4,8)\), at additive coordinate \(1/2\).

Let \(t_Q=-x(Q)/y(Q)\). Use \(\Lambda_J(t,u)\) for the degree-\(J\) truncation in \(t\) of the elliptic formal logarithm for \(E_u\), with linear term \(t\). For any fixed \(r\ge1\) one can choose \(J\) so at each odd contact outside \(2,3,5,7\),
\[
         v_p\!\left(\frac{\Lambda_J(t_Q,u)}{\Lambda_J(-1,u)}
                         -\frac12\right)\ge r a.                 \tag{1}
\]
To see this on the unit disk, for the equation \(y^2=x^3+A x+B\) the coefficients of the invariant differential in \(t\) are integral polynomials in \(A,B\). The coefficient of \(t^{j-1}\) has weighted degree \(j-1\) for weights \(4,6\); its logarithm coefficient divides this by \(j\). On \(A=u,B=-u\) each monomial therefore has valuation at least \(\lceil(j-1)/6\rceil a-v_p(j)\). All nonconstant coefficients have strictly positive valuation at \(p\ge11\): for a monomial of ordinary degree \(m>0\), \(j\le6m+1<p^m\). The logarithm converges at integral \(t\), and its tail beyond a sufficiently large \(J\) has depth at least \(ra\), uniformly in \(p\ge11\) and \(a\ge1\).

The logarithm identity can here be specialized at integral \(t_Q\) despite its unit reduction. Work first with \(z=3+Z\) in the \(Z\)-adic ring over \(\mathbb Q\). The coefficients \(A,B\) vanish at \(Z=0\), so the logarithm and the universal formal-group identities converge after substitution of the unit parameter: the coefficient of degree \(j\) in \(t\) has ordinary \((A,B)\)-degree tending to infinity. The smooth cusp ordinates of \(Q\) and \(P\) are nonzero, and the doubling denominator is a unit. Thus the duplication formula and the formal logarithm identity give \(2\log(t_Q)=\log(-1)\) on that branch. Equivalently these are convergent \(p\)-adic identities at the indicated contacts (the coefficient bounds control the denominators of the logarithm, and the group formula is regular on this branch). As \(\Lambda_J(-1,u)\) is a unit there, the two tails give (1).

This local failure can be realized in the global square-denominator equation. Set
\[
 c=1/u,\quad D=\Lambda_J(t_Q,u)/\Lambda_J(-1,u)-\tfrac12,\quad
 W=1+c^{2r-1}D^2,\quad \tau=1+c/W,\quad e=7c/\tau^2 .
\]
At every retained odd contact, (1) makes \(W\) a unit, \(\tau\) has valuation \(-a\), and \(e\) has positive valuation. At primes of even \(v_p(c)\) its parity is even apart from the fixed factor \(7\). Impose \(w\) large positive over the reals and with sufficiently large poles at \(2,3,5,7\) by weak approximation. Then \(0<e<1\). At each prepared place \(D\) stays bounded as \(w\to\infty\) in that completion: \(u\sim w^8/4,\ t_Q\sim-w^{-2}\), and any monomial \(A^iB^jt_Q^{4i+6j+1}\) decays like \(w^{-4j-2}\), while \(\Lambda_J(-1,u)\) is a polynomial in \(u\) with constant term \(-1\). Thus \(W,\tau\) tend to \(1\) and \(e\) has nonnegative depth at the prepared primes, deep at \(2\). At \(2\), \(c\) is a square because \(u=w^8(1-4/w^2)/4\) and \(w\) has a deep pole. The squarefree class of \(e\) is therefore \(7\bmod8\). The [Bhargava–Burungale criterion, Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2) supplies the rational terminal witnesses.

Hence the input \(1/2\) passes this moving-cusp gate at every prescribed finite comparison precision, with global terminal witnesses and without a prime supplier. This is a saturation failure of this particular gate, not a counterexample to a receiver that independently imposes the marked cyclic subgroup.

References: [Shioda’s section height and fibre formula](https://doi.org/10.1007/978-981-32-9301-4_5), and Silverman, [The Arithmetic of Elliptic Curves](https://link.springer.com/book/10.1007/978-0-387-09494-6), Chapters IV and VII, for the formal logarithm and reduction.
