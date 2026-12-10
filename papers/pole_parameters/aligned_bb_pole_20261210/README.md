# Simultaneous alignment of the two BB Kummer classes

## Result and scope

The published Bhargava--Burungale (BB) square-denominator converse
(arXiv:2611.16130v2, Lemma 2.2 and proof of Theorem 2.3) implies a
stronger simultaneous rational realization than just the existence of
the original product square. For every scalar \(b\) satisfying their
preparation
\[
0<b<1,\quad b\text{ has a square denominator},\quad
v_2(b)\geq3,\quad\operatorname{sqf}(b)\equiv7\pmod8,
\]
there exist rational \(s,t\) with
\[
(s^2+b)(t^2+b)\in\mathbf Q^{\times2},\qquad
(1-b)(s^2-b)(t^2-b)\in\mathbf Q^{\times2}.                 \tag{1}
\]
Both products are nonzero. This is a new consequence of the proof of
the BB theorem, not an additional rational-point assumption.

It gives another complete seven-witness quadratic pole with a *linear
ratio* in place of the old projective bilinear-coefficient ratio. It
does not by itself give six witnesses, a one-parameter pole, or a new
literal-definition count.

## 1. Read the second Kummer vector in the BB construction

Use the notation of BB, Section 2. Put \(j=\operatorname{sqf}(b)\)
and \(k=\operatorname{sqf}(1-b)\). The preparation implies the mutual
square and coprimality hypotheses of their Theorem 2.3. If \(k=1\),
one may directly take \(s=t=0\) in (1). For \(k>1\), use the exact
subdivided-star construction in that proof for \(D=n,nk\).

Their normalized Kummer map is \((x,x-D)\) modulo squares. Write
\(\alpha,\beta\) for the two binary vectors of the normalized class;
the equations (2.2) of BB are
\[
 A\alpha=D_y\beta,\qquad A\beta=D_y\beta+D_z\alpha.
\]
Here \(A_{pq}=[q/p]\) off the diagonal, row sums are zero,
\(y_p=[-1/p]\), and \(z_p=[2/p]\). In the nonzero solution established
in their proof, the labels on the original vertices of the first
star \(J=\operatorname{supp}(j)\) are \((1,1)\); on the second
star they are \((0,0)\), and \(\alpha_\ell=0\) on every inserted
vertex. We compute the remaining \(\beta_\ell\).

Let \(p_*\) be the chosen centre of the first star. At any original
leaf \(p\ne p_*\) in that star, the second binary equation reads
\[
 (1+\beta_\ell)+[p_0/p]+\sum_{q\mid k}[q/p]=y_p+z_p.
\]
The sum is absent for \(D=n\) and vanishes for \(D=nk\), by the
mutual square hypothesis. Contributions within \(J\) vanish because
their labels agree. All other inserted symbols are zero. The
prescription \([p_0/p]=1+y_p\) thus gives \(\beta_\ell=z_p\).
For a leaf in the second star the same calculation, using
\([j/q]=0\), gives \(\beta_\ell=0\); when that leaf is absent the
inserted vertex has the centre's label \((0,0)\), as in BB.

Consequently the second normalized Kummer class is the same in
both rank-one twists:
\[
 \eta=j\prod_{\substack{p\in J\setminus\{p_*\}\\(2/p)=-1}}\ell_p .
\]
The centre equations are already supplied by the two reduced
equations in the BB proof, so these leaf computations determine
the full vector; no new descent or genus-point theorem is being
assumed. Since BB establish positive rank and the one-dimensional
normalized solution space, the nonzero class is represented by a
nontorsion rational point in each twist. Normalize by two-torsion
as in their Lemma 2.4. In particular we may take
\(x_D>D\), with
\[
[x_D]=[j]=[b],\qquad[x_D-D]=[\eta].
\]
The notation \([a]\) means the class of a nonzero rational modulo
rational squares. With \(x_D=b r_D^2\), their witness is
\(s_D=y_D/(r_D(x_D-D))\). In addition to their fourth-power identity,
we obtain
\[
 s_D^2+b=\frac{2b x_D}{x_D-D},\qquad
 [s_D^2+b]=[2\eta].
\]
For \(s=s_n,\ t=s_{nk}\) the plus product is therefore a square.
Dividing the original BB product square by this nonzero square
gives the minus product square in (1). This proves the claimed
strengthening. The case \(k=1\) above suffices for (1).

If every prime dividing \(j\) satisfies \((2/p)=1\), then
\(\eta=j\). For \(k>1\) the construction then gives the more
special individual identities
\[
 s^2+b=2b a^2,\qquad t^2+b=2b d^2
\]
for rational \(a,d\). For \(k=1\), apply the same construction
with an auxiliary prime \(k'\equiv1\bmod8\) congruent to \(1\)
modulo all primes dividing \(j\); reciprocity and Dirichlet ensure
the mutual conditions. Use the resulting point on \(E_n\) for
both parameters. As \(1-b\) is a square the required minus
product remains a square. Thus these individual identities hold
also in that case.

## 2. Seven witnesses, five quadrics, and exact local soundness

Let \(R\ne0,T\in\mathbf Q\) be the pole inputs. Write
\(D=T^2-R\). Consider the five equations in the seven rational
witnesses \(P,Q,p,q,A,U,V\):
\[
 p^2=RP,\quad q^2=RQ,\quad A^2=(P+1)(Q+1),\quad
 UV=T^2-R,\quad (P-1)U=(Q-1)V.                           \tag{2}
\]
All equations are quadratic including the inputs \(R,T\).
There is no unstated inverse or nonzero guard.

At any odd prime of odd valuation of \(R\), each of \(P,Q\) is
zero or has odd valuation. Thus \(P\pm1,Q\pm1\) are nonzero,
and the valuations of each plus and minus pair agree. The plus
equation forces \(v((P-1)(Q-1))\) even. The last two equations give
\[
 D(P-1)(Q-1)=((P-1)U)^2.
\]
If \(D\ne0\), its valuation is even. In particular if \(v(R)\) is
negative odd and \(2v(T)>v(R)\), allowing \(T=0\), then
\(D\ne0\) has valuation \(v(R)\), a contradiction. Equality
\(2v(T)=v(R)\) is impossible. This proves the old pole exclusion
at every consumed good prime, with all zero witness cases covered.

Conversely, for \(T\ne0\) and prepared \(b=R/T^2\), use (1) and set
\[
 P=s^2/b,\ Q=t^2/b,\ p=Ts,\ q=Tt.
\]
The plus equation admits its rational root \(A\). Since \(b\)
has nonsquare class \(j\), neither \(P-1\) nor \(Q-1\) vanishes,
and \(D\ne0\). By (1), \(D(P-1)(Q-1)\) is a nonzero rational
square. Therefore \(D(Q-1)/(P-1)\) is a nonzero square. Choose
\(U\) with that square and put \(V=D/U\); both final equations
hold. This proves rational realization, without selecting a
particular rational point of a genus-one slice.

The physical substitution \(R=7c,T=t_0\) transfers to the
44-variable direct-product quartic, with the old seven pole
coordinates replaced by these seven, using the old contact,
point and normalizer equations. This is a width-neutral
alternative, not a smaller quartic. It allows dropping the old
coefficient product \(P_0Z_0\) from its ratio equation, but the
aligned plus-root \(A\) occupies the saved coordinate. A proof
that this extra root can be identified with another existing
coordinate is still required.

## 3. Why the extra square does not yet invoke Vojta to save width

For fixed generic \(b\ne0,1\), over algebraically closed constants
the simultaneous square equations in (1) give a biquadratic
cover of \(\mathbf P^1_s\times\mathbf P^1_t\). It is dominated
by the product of two curves, one in each parameter, obtained
by adjoining both \(\sqrt{s^2+b}\) and \(\sqrt{s^2-b}\) (and the
analogous roots for \(t\)). Each curve has degree four over its
line, with four disjoint simple branch points, each with inertia
order two and two points above it. Riemann--Hurwitz gives
\(2g-2=4(-2)+4\cdot2=0\). Their smooth proper product has
Kodaira dimension zero. Hence the new simultaneous-square
surface is not of general type: a generically finite dominant
map from the product to a smooth proper model would pull back
pluricanonical forms, incompatible with bigness of the target
canonical divisor. Resolving the rational map does not change
the product's Kodaira dimension. The same argument applies to
further individual square constraints with the same four
branch points. This is precisely why one cannot just append
this finite lift and apply the empty-boundary general-type
height argument to eliminate a free pole parameter.

The stronger identity is a useful exact source of rational
witnesses, but a truly one-dimensional receiver must impose
an additional *dimension-reducing* relation and prove that
it is realized on the actual inputs.

## Reference and verification status

M. Bhargava and A. Burungale, *A Diophantine definition of Z in Q*,
[arXiv:2611.16130v2](https://arxiv.org/html/2611.16130v2),
Section 2, especially the normalized Kummer map and the
leaf reduction (2.2)--(2.3). The leaf computation, the
simultaneous square assertion, and the alternative chart above
are deductions from their construction. The original paper's
theorem is retained with the project's usual source-audit
qualifications. No independent proof of the BB theorem or
the conjectural inputs is claimed.
