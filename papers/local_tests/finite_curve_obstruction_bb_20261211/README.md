# No finite family of curves supplies all prepared square-denominator witnesses

Let \(W\) be the affine witness variety
\[
 y^2=(1-b)(s^4-b^2)(t^4-b^2)
\]
over \(\mathbb Q\), and write \(\pi:W\to\mathbb A^1\) for the \(b\)-projection. Consider the prepared scalars
\[
 \mathcal B=\{b\in\mathbb Q:0<b<1,\quad
   \operatorname{den}(b)\text{ is a square},\quad
   v_2(b)\ge3,\quad\operatorname{sqf}(b)\equiv7\bmod8\}.
\]
Here \(\operatorname{den}\) is the positive reduced denominator and \(\operatorname{sqf}\) is the positive squarefree integer in the squareclass of \(b\). Bhargava and Burungale's Lemma 2.2 asserts that \(\mathcal B\subseteq\pi(W(\mathbb Q))\).

**Proposition.** Fix any odd prime \(\ell\), any integer \(j\ge2\), and any finite collection of algebraic curves \(C_i\subseteq W\) defined over \(\mathbb Q\). There exist a rational \(A\in(0,1)\) of \(\ell\)-power denominator and an integer \(H>0\) such that, for every sufficiently large integer \(k\),
\[
 b_k=A+\ell^{-2Hk}
 \ \in\ \mathcal B\setminus\bigcup_i\pi(C_i(\mathbb Q)),
 \qquad v_2(b_k)=2j,\qquad
 \operatorname{den}(b_k)=\ell^{2Hk}.
\]
In particular, no finite collection of algebraic curves, of arbitrary genera, can supply witnesses for all prepared scalars, even when the allowed denominator is restricted to square powers of one specified odd prime.

**Proof.** Decompose the curves into irreducible components over \(\mathbb Q\). A component with constant \(b\) contributes at most one value. A component that is not geometrically integral contributes only finitely many rational points: in characteristic zero such points lie at intersections of distinct conjugate geometric components. Discard these finite contributions, and also the images of the finitely many singular points of the remaining components. Every other rational point lifts to the normalization of the projective closure of its component. We therefore have a finite collection of smooth projective geometrically integral curves \(\widetilde C_i\) with finite nonconstant maps \(\pi_i:\widetilde C_i\to\mathbb P^1\) extending \(b\).

Let \(P\) be any geometric point over \(b=\infty\), and put \(e=-\operatorname{ord}_P(b)>0\). Suppose \(e\) is odd. Then \(\operatorname{ord}_P(1-b)=-e\); moreover \(4\operatorname{ord}_P(s)\) and \(-2e\) cannot be equal. Thus \(s^4-b^2\) has finite even order, and the same holds for \(t^4-b^2\). If a coordinate is identically zero its corresponding factor is simply \(-b^2\), also of even order. The right side consequently has finite odd order, impossible for \(y^2\), including if \(y\) vanishes identically. Hence every ramification index above infinity is even and \(\deg\pi_i\ge2\).

Let \(M=2^{2j+3}\) and \(H=\varphi(M)\). Choose \(d=\ell^{Hh}\) for some sufficiently large positive integer \(h\) and \(0<m<d\), with
\[
 m\equiv 7\cdot2^{2j}-1\pmod M,\qquad A=m/d.
\]
There are infinitely many candidates, since for arbitrarily large \(d\) there are arbitrarily many distinct such \(m\). Choose \(A\) outside the branch values of all the \(\pi_i\). For \(k>h\),
\[
 b_k=\frac{m\ell^{2Hk-Hh}+1}{\ell^{2Hk}}.
\]
Its numerator is \(1\bmod\ell\), so the fraction is reduced. As \(\ell^H\equiv1\bmod M\), the numerator is congruent to \(7\cdot 2^{2j}\bmod M\). In particular \(v_2(b_k)=2j\), and the odd part of the numerator is \(7\bmod8\). Removing square factors from that odd part preserves its residue modulo 8, since odd squares are \(1\bmod8\); the denominator and the power of 2 are already squares. Finally \(0<b_k<1\) for large \(k\), since \(0<A<1\). This verifies preparation.

For each \(i\), the open curve
\[
 V_i=\widetilde C_i\setminus\pi_i^{-1}(\{A,\infty\})
\]
has at least three geometric points at infinity: there are \(\deg\pi_i\ge2\) distinct points over \(A\) and at least one over \(\infty\). The map \(f_i=\pi_i-A:V_i\to\mathbb G_m\) is finite. Choose a finite set \(S\) of primes containing \(\ell\) and large enough that \(f_i\) has a finite model over \(\mathbb Z[S^{-1}]\). This is possible by spreading out a finite algebra over \(\mathbb Q[u,u^{-1}]\). Every rational point above \(f_i=\ell^{-2Hk}\) is \(S\)-integral in that model. Indeed, evaluation on its coordinate ring gives values integral over \(\mathbb Z[S^{-1}]\) by finiteness, and a rational number integral over that ring belongs to it. Siegel's theorem on \(S\)-integral points now gives only finitely many such rational points. Since the \(b_k\) are distinct, finitely many \(k\) are excluded by all the curves and discarded points together. \(\square\)

The argument excludes a finite list of one-dimensional algebraic families on this particular witness variety. It does not exclude higher-dimensional witness families, a different square-denominator test, or a family covering a specified arithmetically thin subset of \(\mathcal B\).

## References

- M. Bhargava and A. A. Burungale, [*A Diophantine definition of \(\mathbb Z\) in \(\mathbb Q\)*, arXiv:2611.16130v2](https://arxiv.org/html/2611.16130v2#S2), Definition 2.1 and Lemma 2.2. The parity argument at infinity is their valuation argument applied to the function field of a curve.
- J.-P. Serre, [*Topics in Galois Theory*](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=41), §3.4, Proposition 3.4.3. The Siegel argument above is the thin-set intersection argument for a translated group of \(S\)-units; the construction of \(b_k\) places a ray of such units inside the specified preparation conditions.
