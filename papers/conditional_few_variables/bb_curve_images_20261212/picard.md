# The Brauer kernels of the BB surfaces and their actual eight-line specializations

This strengthens the [curve-image obstruction](README.md). **No local soundness hypothesis on the proposed receiver is needed.** Over the full eight-line source field, every curve admitting a dominant rational map from the BB surface or the aligned surface is rational. The individual plus-class variants with class \(2R\) or \(2\) have just one possible additional conic class. That class too is soluble on a Zariski-dense set of false rational inputs with the actual point and contact guards.

Thus a rational image of relative dimension at most one over the unchanged source cannot by itself define the integers. This applies even to formulas using all the point data, or formulas whose denominators omit a fixed proper algebraic set. It does not exclude other curves found independently of these rational images, imposing a new equation on the BB surface first, adding an independent algebraic extension of its function field, or changing the source. It gives no new defining-polynomial count.

## 1. The four universal kernels

Let \(k=\mathbf Q(b)\) with \(b\) transcendental. Consider
\[
\begin{array}{ll}
 X:& Z^2=(1-b)(s^4-b^2)(w^4-b^2),\\
 Y:& C^2=(s^2+b)(w^2+b),\quad B^2=(1-b)(s^2-b)(w^2-b),\\
 Y_\beta:& a^2=(s^2+b)/\beta,\quad d^2=(w^2+b)/\beta,\quad
 B^2=(1-b)(s^2-b)(w^2-b),\qquad \beta=2b\ \text{or}\ 2.
\end{array}                                                       \tag{1}
\]
These are the surfaces in the [preceding proof](README.md) after scaling \(s,w\) by \(T\) and the root variables accordingly, for \(b=R/T^2\). The two possibilities for the unscaled individual plus class were \(2R\) and \(2\), respectively. For any one of these surfaces \(V\) let
\[
 \mathcal K(V/k)=\ker(\operatorname{Br} k\longrightarrow\operatorname{Br} k(V)).
\]
Then
\[
 \mathcal K(X/k)=\mathcal K(Y/k)=0,\qquad
 \mathcal K(Y_{2b}/k)=\mathcal K(Y_2/k)=\langle(2,b)\rangle,           \tag{2}
\]
where \((2,b)\) is the quaternion class split precisely when \(b\) is a norm from adjoining \(\sqrt2\).

We give the residue argument, including its cohomological details. By Tsen's theorem \(\operatorname{Br}\overline{\mathbf Q}(b)=0\). Write \(\Gamma=\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)\). The relative Brauer group description and the unique factorization of rational functions give
\[
 \operatorname{Br}k=H^2(\Gamma,\overline{\mathbf Q}(b)^*),\qquad
 \overline{\mathbf Q}(b)^*=\overline{\mathbf Q}^{*}\ \oplus       \bigoplus_{r\in\overline{\mathbf Q}}\mathbf Z\cdot(b-r).
\]
In this multiplicative-group decomposition the finite-point generators are monic. For each orbit the component in degree two is
\(H^2(\Gamma_r,\mathbf Z)=H^1(\Gamma_r,\mathbf Q/\mathbf Z)\) by Shapiro and the rational coefficient sequence, where \(\Gamma_r\) fixes \(r\). Continuous cochains here commute with the direct sum since the group is compact and coefficients discrete. This is the finite-point form of the Faddeev decomposition.

For a class in the kernel its image in
\(H^2(\Gamma,\overline{\mathbf Q}(b)(V)^*)\) vanishes by the injection of this relative Brauer group into \(\operatorname{Br}k(V)\). Any valuation above \(b-r\) of ramification index one, fixed by a subgroup \(J\) of \(\Gamma_r\), forces the corresponding character to restrict trivially to \(J\). Indeed restrict the cohomology class to \(J\), then apply that valuation to the coefficient module. Only the exponent of \(b-r\) survives, and it has coefficient one. We use the following charts over algebraically closed constants.

* If \(r\ne0,1\), every surface has geometrically integral reduction by the simple factors in (1). The Gauss valuation on \(s,w\) has an unramified extension fixed by \(\Gamma_r\), as the indicated independent residue squareclasses give full residue degree.
* At \(b=1\) put \(e=b-1\), \(s=1+eu\), and divide \(Z\) or \(B\) by \(e\). At \(e=0\) the new square is \((2-4u)(w^4-1)\) for \(X\) and \((1-2u)(w^2-1)\) for the other three. For \(Y\) the plus equation becomes \(C^2=2(w^2+1)\). In the individual variants take the component \(a=1\), with \(d^2=(w^2+1)/2\). Each stated component is geometrically integral, defined over \(\mathbf Q\), of multiplicity one. The remaining radicands are independent by their simple factors. This kills the character at one.
* At \(b=0\) for \(X,Y\) all roots have nonzero rational choices over \(\mathbf Q(s,w)\), of multiplicity one. For \(Y_{2b}\) put \(s=bu,w=bv\) and divide \(B\) by \(b\). The reduced plus squares are \(1/2,1/2\), and the minus square is 1. For \(Y_2\) keep \(s,w\). The reduced plus squares are \(s^2/2,w^2/2\), and the minus square is \(s^2w^2\). Thus a reduced component is fixed over \(\mathbf Q(\sqrt2)\) in each individual case. The only possible remaining character is the character of that quadratic extension.

All components used for valuations are smooth at their generic points, as the square roots there are nonzero and the residue characteristic is zero. The quaternion \((2,b)\) has exactly this last character by the cyclic-algebra description, with cocycle taking value \(b\) when both elements act nontrivially on \(\sqrt2\) and 1 otherwise. It is split on the individual surfaces. Indeed \(b=s^2/(2a^2-1)\) for \(\beta=2b\), and \(b=2a^2-s^2\) for \(\beta=2\). Both are norms since \(-1\) is the norm of \(1+\sqrt2\).

It remains to exclude a nonzero constant class. Each total space over the \(b\)-line has a smooth rational point in the chart at \(b=1\). Take \(u=0,w=1\) and the divided root zero, with \(C=2\) or \(a=d=1\) where applicable. The derivative in \(w\) of the divided square's radicand is nonzero and the other roots are units. A constant central simple algebra split at the generic point has a rational map from this total space to its Severi–Brauer variety. The smooth rational point and properness yield a rational point of that variety by Lang–Nishimura, as in §2 of the preceding proof. Thus the constant class vanishes, proving (2).

## 2. Stability under base extension

Let \(M/\mathbf Q\) be a regular finitely generated field, \(b\in M\), and assume
\[
 [b],\ [1-b]\quad\text{are independent in }
 (M\overline{\mathbf Q})^*/(M\overline{\mathbf Q})^{*2}.             \tag{3}
\]
In particular \(b\) is transcendental. Under the inclusion \(k\subset M\), the kernel over \(M\) is exactly the image of (2).

Here are the details ensuring that a new kernel class cannot appear. Over \(k(\sqrt b,\sqrt{1-b})\), put \(s=\sqrt b\,s_0,w=\sqrt b\,w_0\). Divide \(Z\) by \(b^2\sqrt{1-b}\), \(C\) by \(b\), \(B\) by \(b\sqrt{1-b}\). Keep the individual plus roots for \(2b\), or divide both by \(\sqrt b\) for 2. Each resulting model is constant over \(\mathbf Q\). This change and its two Galois signs extend to smooth proper models as follows.

For \(X\) use the product of the smooth completions of \(u^2=s_0^4-1\) and its \(w_0\)-copy, divided by simultaneous root negation. For \(Y\) use two copies of the curve \(u^2=s_0^2+1, v^2=s_0^2-1\) and quotient by the two simultaneous sign changes, one for each pair of corresponding roots. For either individual case replace the plus equation by \(2u^2=s_0^2+1\) and quotient only by simultaneous minus-root negation. These quotients have the stated function fields by their root degrees. The factor curves have genus one. A single-root negation has four fixed points on a factor and the double negation on the two-root curve has none, including at infinity, where both scaled roots are nonzero. The nontrivial stabilizers on the product thus have order two, acting by negation on both tangent directions. The quotient singularities are ordinary double points and blowing them up once gives smooth proper models. The coordinate sign changes coming from the two Galois signs lift on the products and preserve the quotients and their singular loci. Consequently these constant resolved models with the indicated descent data give smooth projective models over \(k\) by finite Galois descent.

As in §2 of the preceding proof, regular one-forms on each resolved model vanish by pullback to the product. Thus over algebraically closed constants its Picard variety is zero, by Hodge symmetry in characteristic zero and smoothness of the Picard scheme. Extension between algebraically closed fields does not change this Picard group. Indeed the Picard scheme is then discrete, so its points over a larger algebraically closed field are already defined over the smaller one. The Galois action on this group is the action over the algebraic constants together with the two coordinate signs just described. Over \(k\) and over \(M\) the joint image on constants and signs is the whole
\(\Gamma\times (\mathbf Z/2)^2\), by regularity and (3). Therefore the geometric Picard groups and their invariant subgroups are identified by base change.

For a smooth proper geometrically integral model \(W\) over a field \(F\) of characteristic zero, the exact sequence used here is
\[
 \operatorname{Pic}(W_{\bar F})^{G_F}\longrightarrow
 \operatorname{Br} F\longrightarrow \operatorname{Br}F(W).
\]
Indeed apply Galois cohomology to the divisor sequence using that the divisor group is a permutation module with vanishing first cohomology, then to the sequence of nonzero rational functions modulo constants, and use the relative Brauer group injection. The first map is functorial under field extension, equivalently it is the obstruction to descent of an invariant line bundle. The identification of invariant groups just proved shows that the new kernel consists of restrictions of old kernel classes. This proves stability.

## 3. Checking independence on the actual detector

Use the [original](../eight_lines_20261212/README.md) or [scaled](../eight_lines_20261212/scaled.md) formulas over \(M=\mathbf Q(\mathcal B)\), with \(\mathcal B\) as in §1 of the preceding proof. Write \(F\) for the source shift, \(q\) for the fixed inert prime, \(a_0\) for the constant called \(a\) in the source, and
\[
 d_i=(i a_0+i^2)F+iq,\quad Q(z)=\prod_{i=1}^8(z-d_i),\quad
 c=5/(qQ(z)),\quad b=7cF^{2l}/T(c)^2
\]
with \(l=4,2\), respectively. Temporarily view \(c\) as an independent variable over the algebraic closure of the function field of \((X,A,H,U)\). The normalizer \(T(c)\) is finite nonzero at zero and bounded at infinity. For the original formula its values at both ends are 1, using that \(W\) has degree four with nonzero leading term and \(\operatorname{Nm}W\) has degree eight. For the scaled formula \(B_*=(1-W)/c\) has degree three with nonzero leading term, its norm degree six, and \(T(c)\) tends to zero at infinity. At zero its value is
\[
 q(1-\operatorname{Tr}B_0)/(qF^4+\operatorname{Nm}B_0),\qquad
 B_0=-E_1^2-\overline{E_2}^2 .
\]
The two real slot values of \(B_0\) are nonpositive on the rational chart, so this is generically defined and nonzero.

It follows that \(b\) and \(1-b\) have odd poles at \(c=\infty\), and \(1-b\) is a unit at zero. By degree zero of a principal divisor on the line, \(1-b\) has odd order somewhere at finite nonzero \(c_0\). At such a point it must vanish, since every finite nonzero pole of \(b\) is even. So \(b\) is a unit there.

The poles of \(c(z)\) are simple. Every finite nonzero fibre of \(c(z)\) has at least one point of odd multiplicity. Indeed with \(x=z/F\) and \(M_0=a_0+q/F\) the monic polynomial is
\[
 G_{M_0}(x)=\prod_{i=1}^8(x-iM_0-i^2).
\]
If \(G_{M_0}(x)-k_0\) were a square, its monic quartic root would be uniquely fixed by the coefficients in degrees 7 through 4, independently of \(k_0\). The coefficient of degree 3 would have to match as well. This is impossible for the transcendental \(M_0\), as witnessed at \(M_0=0\): the candidate root is
\(x^4-102x^3+3009x^2-27676x+19584\), and the degree-three coefficient of the difference from its square is \(-3172608\). The root coefficients from the recursion are polynomials in \(M_0\), so the specialization is valid. Pulling back the odd orders over infinity and \(c_0\) now gives the two independent parity vectors \((1,1),(0,1)\). This proves (3), without choosing any particular integer witness.

## 4. Consequences for one free parameter

Use the same notion of a guarded rational image as in the preceding proof, now with no assumption (2) of that proof. Assume the image over \(M\) has dimension at most one. A zero-dimensional image gives a rational section. Otherwise the one-form calculation in §2 gives a smooth genus-zero model \(C\) of its closure. Its conic class is in the corresponding kernel by the rational map. A nonempty open of the conic maps to the guarded receiver, and after shrinking the base this remains a nonempty open in each fibre, as in the preceding proof.

For \(X,Y\) the conic splits by (2)–(3), giving a rational section on a nonempty open of the full base. There are Zariski-dense rational base tuples with nonintegral \(X\), since the three independent copies of \(S\) each have a dense rational cyclic subgroup. In particular a noninteger belongs to the proposed projection. This conclusion needs no Sun or BB existence theorem when a map of generic surfaces is given. If the formulas are initially asserted only on all ordered integer witnesses, §4 of the preceding proof supplies their density on the generic surfaces, so polynomial identities there hold generically too.

In an individual case the only additional possibility for \(C\) is the class \((2,b)=(2,R)\). Then \(C\) is isomorphic over \(M\) to the norm conic for \(R\). Indeed isomorphic degree-two central simple algebras correspond to isomorphic conics, and their Brauer class fixes the algebra at that degree. The isomorphism spreads to a nonempty base open. We give in §5 a Zariski-dense set of rational base tuples with \(X\notin\mathbf Z\) and \(R\) a norm. This too gives a rational point in the guarded receiver. No occurrence of these individual classes on the original integer packet is assumed.

## 5. A dense set of noninteger norm values for the individual cases

It suffices to make \(7\cdot5/(qQ(z))\) a norm from \(K=\mathbf Q(\sqrt2)\). We use [Green–Tao, *Linear equations in primes*, Corollary 1.9](https://arxiv.org/pdf/math/0606088), with the two inputs provided by [Green–Tao](https://arxiv.org/pdf/0807.1736) and [Green–Tao–Ziegler, Theorem 1.3](https://arxiv.org/pdf/1009.3998). This qualitative finite-complexity prime theorem is only needed in this section.

Choose \(A\) from the dense progression of nonzero multiples of \(G\) formal at 5 and \(q\), which are primes of good reduction. The reciprocal slope used to form the source shift is
\(r=(s_A-\lambda)^{-1}\), with \(\lambda\) integral. Thus \(\tau=(r-\bar r)/\sqrt2\) vanishes modulo both primes and
\(F=B+qX^2+q\tau\). Choose \(X\in\mathbf Q\) integral at \(q\), so \(F\equiv1\pmod q\). All \(d_i\) are distinct modulo \(q\) by the choice of \(a_0\). We will arrange an index \(i_0\) and \(e\ge0\) with every \(5^e d_i\) integral at 5 and with \(5^e d_{i_0}\) distinct modulo 5 from all the others.

If \(v_5(a_0)<0\), choose \(v_5(X)=-1\) and \(e=-v_5(a_0 F)\). Then \(5^e d_i\) reduces to \(i\) times a fixed unit, and \(i_0=4\) works. Otherwise take \(e=0\) and \(X\) integral at 5. The possible residues of \(f=F/q\) at 5 are \(B/q+\{0,1,-1\}\). If zero occurs choose it, and again \(i_0=4\) works. Otherwise these residues are \(\{1,2,3\}\) or \(\{2,3,4\}\). For every \(a_0\pmod5\) one can choose \(f\) with \(a_0+1/f\) equal to 0 or 2. For the first case \(i_0=5\), for the second \(i_0=4\). Indeed the quadratic \(i^2+(a_0+1/f)i\) has just the chosen residue above its critical value, and that residue occurs only once among 1 through 8. All these conditions on \(X\) allow infinitely many noninteger choices by CRT, for instance with an extra fixed prime denominator coprime to \(5q\). We obtain a dense set of pairs \((X,A)\).

Fix such a pair and write \(z=u/v\) with integers \(u,v\) and \(v>0\). Put \(g_{i_0}=5q\), all other \(g_i=1\). At 5 take \(v\equiv5^e\pmod{5^{e+2}}\), \(u\equiv5^e d_{i_0}+5\pmod{25}\). At \(q\) use \(v\equiv1\pmod{q^2}\), \(u\equiv d_{i_0}+q\pmod{q^2}\). Thus the forms \((u-d_i v)/g_i\) are all units there. At 2 and all remaining denominator primes of the \(d_i\), take \(u\) sufficiently close to 1 and \(v\) sufficiently close to zero to make the forms units and give residue 1 modulo 8 at 2, using \(5q\equiv1\pmod8\).

By CRT take the resulting progression \((u,v)=(u_0,v_0)+C(n,m)\) with positive integer \(C\) divisible only by the indicated primes and with their exponents sufficiently large to clear all denominators and preserve every unit condition. Then the eight forms
\[
                   (u_0+Cn-d_i(v_0+Cm))/g_i
\]
are integer affine-linear forms in two variables. Their linear parts are pairwise nonproportional because the \(d_i\) are distinct. At every prime outside \(C\) choose residues giving \(u\equiv1,v\equiv0\), so there is no local obstruction. A positive open cone with \(m>0\) and \(n/m\) between fixed large bounds makes all linear parts positive. The stated prime theorem gives infinitely many pairs in this cone with all eight values prime. The cone can be chosen with its closure away from every zero direction and from \(m=0\), so all values and \(v\) tend to infinity along an unbounded sequence. These give infinitely many distinct \(z\), since at fixed \(z\) two of the unweighted forms are in a fixed ratio different from 1, impossible for arbitrarily large primes.

Writing their primes as \(p_i\), one obtains
\[
 Q(z)=5q\prod p_i/v^8,\qquad
 R=7F^{2l}v^8/(q^2\prod p_i).
\]
Every \(p_i\equiv1\pmod8\) splits in \(K\), and 7 is the norm of \(3+\sqrt2\). Split primes are norms since \(\mathbf Z[\sqrt2]\) is principal and has a unit of norm \(-1\). Thus \(R\) is a norm. Since \(H,U\) may be chosen independently from dense cyclic subgroups, these nonintegral inputs give dense base tuples, as required. This argument uses a different prime progression from the integer packet. It makes no claim that the individual plus equations themselves are simultaneously soluble at the resulting tuples.

## References and checks

We use standard facts on Galois cohomology and Severi–Brauer varieties (Gille–Szamuely, *Central Simple Algebras and Galois Cohomology*), the Picard scheme in characteristic zero, and Tsen's theorem. For the explicit residue and invariant-group arguments the required case is developed above. The exact finite tests in `check_picard.py` cover the charts at 0 and 1, the quartic coefficient obstruction, the choices modulo 5 and an actual prime-form example. They are separate from the field, cohomology and prime-pattern proofs. This extension was derived by Astra 6.3 Persistent with the lead's suggestion of the direct squareclass-independence calculation.
