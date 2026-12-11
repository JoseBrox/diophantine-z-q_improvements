# Fixed local exclusions without a new contact coordinate

This is a receiver transfer, not a smaller variable count. Under ordinary rational \(abc\), degree-at-most-two [Vojta on the fixed contact surface](https://arxiv.org/abs/math/9806171) with empty boundary, and the retained rank-one carrier and compatible prime-packet inputs, it gives an alternative eleven-variable definition of the literal integers in the rationals, in unrestricted degree. It replaces an arbitrary polynomial exceptional-set test by finitely many local exclusions inside the same square-denominator equation. No dimension-three or higher use of Vojta is made. In unrestricted degree one may instead guard the complement of the projected exceptional set by a polynomial: take \(u_0\) larger than the real vertical fibre values and use \(\kappa,F>0\), and on each canonical remaining fibre the prime packet can escape the finitely many zeros of the guard. The local variant below is useful when the form of that guard matters.

The retained arithmetic is the point encoding and index/trace input of the [paired receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md) and [positive trace bound](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md). For completeness the compatible supplier is used in the following explicit form: on the distinct eight fixed integral shifts at each canonical input, the same-leading prime forms of the [split chart](README.md) can be supplied with the paired opposite-slot reference congruences, with \(p_i\equiv1\bmod8\), arbitrary fixed exclusions and denominator preparation, and a reference in the retained safe real and local neighbourhoods. As in the pinned paired receiver, the finitely many preparation conditions must be compatible before applying the supplier. A Gaussian prime congruence by itself does not prove that simultaneous reference assertion. The elementary squareclass calculation imposes no further condition on the selected primes.

## Choice of fixed local conditions

Let \(E\) be the projected exceptional set from [the surface height theorem](README.md), for example with height coefficient \(2-\varepsilon=1\). Choose its local exclusions before choosing the source. Components of degree at least two over \(U\), vertical components and finite bad fibres are avoided by the Hilbert–Chebotarev argument in that theorem. The remaining components are fixed rational graphs \(t=f(U)\) defined over \(\mathbb Q\). Restrict to the physical chart \(t,z,y,U\ne0\) with all divisions allowed and no contact zero. On such a graph write
\[
             L=-(z^2-a^2)(y^2-b^2).
\]
If \(L\) is identically zero the graph is inadmissible. If \(L\) is a square in \(\mathbb Q(U)\), it gives a section of the elliptic surface
\[
        h^2=(z^2-a^2)(z^2-c^2), \qquad c=U^2/b.
\]
No such section lies in the physical chart over \(\mathbb Q\). Here is a verification. With origin \(z=a\), the substitution \(x_E=2a(a^2-c^2)/(z-a)\), \(y_E=2a(a^2-c^2)h/(z-a)^2\) gives the Weierstrass roots \(-(a^2-c^2),-2a(a+c),-2a(a-c)\). Their pairwise differences, up to sign, are \((a+c)^2,(a-c)^2,4ac\). The fibres at \(c=\pm a\) and \(U=0\) are split multiplicative of type \(I_4\) over the algebraic closure, and at \(U=\infty\) the same follows by scaling \(x_E,y_E\) by \(U^{-4},U^{-6}\). There are six \(I_4\)'s and no other singular fibres, so the fundamental line bundle has degree two and the elliptic surface is K3. [Shioda–Tate and the section height formula](https://doi.org/10.1007/978-981-32-9301-4_5) give geometric generic rank zero: the six fibre root lattices have total rank eighteen. A nontrivial torsion section cannot meet identity components at all six fibres, by the height formula. As each component group has exponent four, the geometric torsion is killed by four and contains at most sixteen points. The four branch points together with the points over \(z=0,\infty\) and \(z^2=\pm ac\) already give sixteen distinct points over \(\overline{\mathbb Q}(U)\): their quartic ordinates are squares there by substitution. The branch points and \(0,\infty\) are outside the physical chart, while \(z^2=\pm(a/b)U^2\) has no rational solution at nonzero rational \(U\).

For each remaining nonsquare \(L\) on a graph, use Hilbert irreducibility on \(h^2=L\) to choose a rational fibre value with nontrivial quadratic class and \(z,y,L\ne0,\infty\). If the squareclass is constant nonsquare, any ordinary fibre value works. Choose a distinct fresh odd prime \(q\) inert in that quadratic field, so on this graph at the chosen residue of \(U\) the variables \(z,y\) are units and \(L\) is a nonsquare unit. Avoid \(2,3,5,7\) and all relevant fixed bad reduction or denominator primes. Combine all the residues, including the other exceptional-curve residues, by CRT into one positive rational \(u_0\) that is a unit at the chosen primes. The fibre values can be taken nonzero in advance. Let \(Q_0\) be the product of the nonsquare-graph primes only (the empty product is one), and choose \(K_0\in\{1,3,5,15\}\) with \(K_0\equiv Q_0\bmod8\).

## A source that takes the local values

Write \(A\) for the encoded point with free index \(m\), and \(T_A=20+\operatorname{Tr}(S_A^2)\). The retained positive trace estimate is \(m^2\ll 1+h(T_A)\). Choose an even integer \(d\ge4\) divisible by \(q-1\) at every prime selected above and choose a positive integer \(B\) not congruent to \(0,-1,-2\) at any of them. Set
\[
     F=B+X^d+T_A^d,\qquad U=u_0+\kappa/F,
\]
with a fixed positive integer \(\kappa\) divisible by all of those primes. At each of them \(v_q(F)\le0\) for every \(X,T_A\in\mathbb Q\). For integral values this is the choice of \(B\), since a \(d\)-th power has residue zero or one. If there are poles, a unique deepest pole cannot cancel; a tie has leading residue \(1+1\ne0\) after scaling. Thus \(U\equiv u_0\) at all selected primes. The [binary height estimate from ordinary \(abc\)](../shared_integer_tuple_20261211/README.md#a-common-positive-height-source) gives \(h(X),h(T_A)\ll 1+h(F)\ll 1+h(U)\). Here translation by the fixed positive \(B\) and the fixed Möbius map change height by only a constant (the positivity also prevents \(F=0\)). Therefore \(h(X)+\log(1+|m|)\ll 1+h(U)\).

## The local exclusion in the pole equation

Use \(u=F^2 L\), \(V=u/(uy^2-1)^2\), and \(c_0=1/V\). With \(W\) the pinned paired product at \(c_0\) for any fixed jet order \(N\), replace its normalizer by
\[
 Z=c_0\,\frac{\operatorname{Tr}(W)}{1+\operatorname{Nm}(W)},\qquad
 \tau=1+\frac{Z}{1+Q_0L^3Z^2},\qquad
 e=\frac{7K_0c_0}{Q_0\tau^2}.
\]
Impose the ordinary nonvanishing guards for the divisions and the single [Bhargava–Burungale square-denominator equation](https://arxiv.org/html/2611.16130v2#S2) at \(e\).

On a forbidden nonsquare graph at its designated prime \(q\), \(v_q(L)=0\), \(L\) is a nonsquare in residue, and \(z,y\) are units. If \(v_q(F)=0\), then \(uy^2\) is a nonsquare unit and \(uy^2-1\) is a unit as well, so \(v_q(c_0)=0\). If \(v_q(F)<0\), then \(v_q(c_0)=v_q(u)=2v_q(F)<0\). In both cases \(v_q(c_0)\) is even and nonpositive. Since \(v_q(Q_0L^3)=1\), the fraction \(Z/(1+Q_0L^3Z^2)\) is integral for every \(Z\), including zero. If \(v_q(Z)<0\) the denominator has valuation \(1+2v_q(Z)<0\), giving valuation \(-1-v_q(Z)\ge0\). Hence \(\tau\) is integral and \(e\) has negative odd valuation, which the pole equation forbids. All projected exceptional components have now been removed.

At an ordinary retained prime with odd \(v_p(u)\), the [sign lemma](README.md#effective-contact-sign-and-squareclass-packet) gives \(v_p(c_0)=-\mu<0\) odd. Away from the fixed support, \(v_p(Q_0 L^3)\) is also odd. Thus \(v_p(1+Q_0L^3Z^2)=\min(0,v_p(Q_0L^3)+2v_p(Z))\le0\) when \(Z\ne0\), with no cancellation. The new fraction has valuation at least \(v_p(Z)\). If the pole equation holds, \(v_p(\tau)<-\mu/2\), hence \(v_p(Z)<-\mu/2\). The passing-slot and jet computations in the pinned receiver give \(v_p(X-m)\ge4N+4\). The surface height lower bound and finite fixed exclusions give prime mass \(R\ge h(U)-O(1)\). For \(X\ne m\),
\[
                 (4N+4)R\le h(X)+\log(1+|m|)+O(1).
\]
Taking \(N\) fixed and sufficiently large leaves only bounded-height false inputs, by the source height bound. Northcott over \(\mathbb Q\) makes that set finite; exclude all rationals of the resulting bounded height range and reinsert its integer members by finite input-only polynomial branches. This step is qualitative, and does not assert an effective coefficient list.

## Ordered completeness and compilation

For a genuine nonzero integer input take \(A=[X]R_{\rm gen}\), where \(R_{\rm gen}\) is the retained generator, fixing \(F,U\) before the contact and reference choices. The fixed local exclusions keep \(U\) outside degenerate fibres. Apply the retained prepared eight-form packet. At a selected prime \(v_p(L)=1\), \(v_p(c_0)=v_p(Z)=-1\) since the passing slot gives a unit trace quotient. The new denominator is a unit, so \(v_p(\tau)=-1\) and \(v_p(e)=1\).

At the finitely prepared places take the contact towards its pole \(t=\infty\) with reference values in the safe neighbourhoods, so \(W\to1\). One has \(L\sim b^2z^2\). If \(F^2b^2U^4\ne1\), then \(c_0\) is asymptotic to a nonzero constant times \(1/L\); if \(F^2b^2U^4=1\), then the identity
\[
 uy^2-1=-F^2(U^4+a^2b^2)y^2+F^2a^2y^4
\]
gives \(c_0\) asymptotic to a nonzero constant times \(1/L^3\). The coefficient is nonzero for positive \(a,b\) and the real rational \(U\). At each prepared finite place the valuation of \(Q_0L^3Z^2\) tends respectively to minus or plus infinity, so there is no denominator tie and \(\tau\to1\). Over the reals the denominator is at least one eventually since \(L>0\). Thus \(e\) is positive and small, deep at \(2\), and has nonnegative depth at every prepared prime. Outside the fixed and selected primes all depths are even because the exact squareclass of \(c_0\) is the product of the selected primes. Consequently \(e\) has square denominator, \(v_2(e)\ge3\), and squarefree class \(7\bmod8\), since \(K_0/Q_0\) is a dyadic square and \(p_i\equiv1\bmod8\). The sufficiency in Bhargava–Burungale Lemma 2.2 allows the additional positive odd valuations at primes of \(Q_0\); it does not prescribe the support of the squarefree class. It supplies the two ordinary BB parameters and one finite root, last.

The count is one input, six slope components for the three carrier points, one contact parameter, two ordinary BB parameters, and one finite-algebra selector, for eleven total rational variables. The expressions for \(F,U,z,y,L,V,Z,\tau\) are rational functions, not additional ordinary coordinates. Guards, the finitely many excluded input branches, and the zero input are handled by the same unrestricted-degree finite-algebra compiler and finite disjunction. This transfer neither lowers the existing singleton count nor supplies a quartic register ledger.
