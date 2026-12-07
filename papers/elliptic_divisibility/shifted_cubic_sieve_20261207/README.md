# Quadratic input preprocessing and cubic twist sieve

Date: 2026-12-07. Research continuation of [fixed-tag sieve](../fixed_tag_sieve_20261207/README.md) at commit 898ca78c8f98a62579efdd83c2eb3ba218c5fd5e. All arithmetic and encoder inputs of the pinned parent are retained. The result below is a quantitative refinement, not global exactness.

## Theorem

For fixed integers \(k\ge3\), \(m\ge1\), set \(C_k=7k/(5k-7)\) and \(\lambda=2C_k/(m(k-1))\).
There is a polynomial in **14 total rational variables**, including the input, accepting all integers and accepting at most
\[
 O_{k,m,\varepsilon}(H^{\lambda+\varepsilon})
\]
nonintegers of naive height at most \(H\), for each \(\varepsilon>0\). The polynomial is independent of \(\varepsilon\). At \(k=3\), the exponent before \(\varepsilon\) is \(21/(8m)\), replacing \(1223.25/m\) in the preceding construction. The number of linear contacts falls from \(4m+1\) to \(3m\) or \(3m+1\).

Two additional ordinary quaternion coordinates give a **16-variable restricted exactness** theorem for arbitrary prescribed positive lower fractions of odd-depth denominator mass. No new abc, OM or WM assumption is introduced. Neither result controls arbitrary even-depth moving denominators. The improvement trades an enormous finite branch menu for the reduced input height; no overall polynomial-degree reduction is asserted.

## 1. Finite shifts instead of a high-degree product

Take the conservative fixed modulus \(M=466!\). For each \(a=0,\ldots,M-1\), let
\[
 X=x-a,\qquad \tau=1+X^2,\qquad \beta=1632\tau+845.
\]
Use the union over these shifts, with no quantified choice of \(a\). An integer input has a branch with \(X\in M\mathbb Z\), exactly the divisibility used in the original preparation. In that branch the old root label \(n=\tau\), all finite preparation requirements obtained from \(X\in466!\mathbb Z\), and the old scalar residue computations are unchanged. If \(X=0\) is exceptional for a source guard, use the fixed input factor \(\prod_{a=0}^{M-1}(x-a)\); these are all integers. We do not minimize the modulus.

For every rational input and every branch, \(\tau\in\mathbb Z\) implies \(X\in\mathbb Z\), hence \(x\in\mathbb Z\). Indeed, write \(X=A/b\) in lowest terms with \(b>0\). Then
\[
 U=A^2+b^2>0,\quad (U,b)=1,\quad \tau=U/b^2,\qquad
 h(\tau)=\log\tau+2\log b\le 2\log H(x)+O_M(1).
\]
Here \(H(x)=\max(|\operatorname{num}(x)|,\operatorname{den}(x))\); shifting by an integer leaves \(b\) unchanged. The last bound is uniform over the finite menu. The parent had coefficient 932 instead of 2. Soundness never uses \(X\equiv0\bmod M\) on arbitrary accepted rational data.

## 2. Scalar substitution and witness order

Let \(l\) be the smallest odd integer at least \(3m\). With the fixed parameters of the [odd-mass receiver](../scalar_odd_mass_20261207/README.md), put
\[
\begin{split}
 T&=(1224(67^2+1))^2,\qquad P=2\cdot3\cdot7\cdot17\cdot67\cdot113\cdot233,\quad K_0=P^8,\\
 q&=T\frac{\beta(\beta-1)}{(\beta-2401)(32\beta+343)},\\
 \ell_i&=1+K_0(i+\sigma X),\quad 1\le i\le l,\qquad \sigma\in\{-1,1\},\\
 q'&=q\tau\prod_i\ell_i,\qquad
 \rho'=(7/9)^2\,102^2\,67^3\frac{7q'}{(1+7q')^2}.
\end{split}
\]
The two signs are separate branches. Keep exactly the parent's nonzero guards, finite root equations, selector, point variables, clipping, scales and ordinary contact lists. In particular use \(\rho'\) in both physical mixed poles and the second scale. Each new denominator is guarded, and \(\ell_i\ne0\).

For each integer \(x\), choose the shift with \(X\in M\mathbb Z\) and a sign with \(\sigma X\ge0\). Then \(q'\ge q>1\) and \(0<\rho'\le\rho<1/167\), where \(\rho\) is the original normalization at \(q\). At the primes of \(P\), the new multiplier is \(1\bmod p^2\) (and \(1\bmod8\) at 2). The explicit margins and marker calculations of the parent therefore apply for every \(l\). In particular \(\rho'\) has the same depths at 2,3,7,67,113,233, and the original marker residues. All its negative depths are even, since \(s/(1+s)^2\) has valuation \(|v_p(s)|\) if \(v_p(s)\ne0\), and otherwise even valuation; the extra prefactor has odd valuation only at 67, where the depth is 3. Thus the original squarefree-part conditions on \(\rho'/7\) hold.

The complete ordered realization is the parent's: after fixing the input and scalar, prepare the two rational carrier points at its finite support and the old fixed places, including the real recurrence. Fix them and the aggregate before the ordinary primes. The ordinary prime supplier avoids their scalar-test supports and the scalar support (with the original special rule at 7); the 7-integral rechart and all local marker and mixed-pole conditions are unchanged. The new scalar is positive on the chosen integer branch, but no positivity assumption is used in arbitrary-witness soundness. The two mixed poles retain their original simultaneous realization theorem, not a new local-to-global assertion. The finite-algebra rank bound is unchanged, 2048 per branch.

For any fixed branch \(h(\rho')\ll_l1+h(\tau)\), since every rational function above is fixed in \(X\) and \(h(\tau)=2h(X)+O(1)\). The false-comparison inequalities in the parent therefore give, with \(B=\max(1,|n|,|c|,|j|)\) and \(r=|c|/\gcd(|c|,|j|)\),
\[
 B^2\ll_{k,l}1+h(\tau)+(2B^{1+1/k}\exp h(\tau))^{7/6},\qquad
 \log B\le C_k h(\tau)+O_{k,l}(1).
\]
The second follows by separating the additive term and otherwise absorbing \(B^{7(1+1/k)/6}\), whose exponent is less than 2. As before, for an odd valuation \(\mu=v_p(\rho')\) outside the fixed exclusions, an accepted witness has \(\mu>0\) and \(v_p(r)>(k-3/4)\mu\). This is precisely the parent's local extraction, which does not require the scalar to be positive over the reals. Every accepted noninteger has \(n\ne\tau\), so the bounds apply to it.

## 3. Charge at numerator and denominator primes

Put \(D_i=\sigma K_0 A+(1+K_0i)b\); it is nonzero by the guards. Choose a fixed exceptional set \(S\) as in the parent, including the primes of the nonzero rational evaluations of \(\tau,\beta,\beta-1,\beta-2401,32\beta+343\) at all roots of the \(\ell_i\), the contact differences, and the constants at \(\beta=845\). All evaluations are nonzero: \(\tau\ge1,\beta\ge2477\) on the real axis. The supports of \(U,b,D_1,\ldots,D_l\) outside \(S\) are pairwise disjoint within each branch. At these primes the \(q'\)-depths are respectively \(v_p(U),-(2+l)v_p(b),v_p(D_i)\): the ratio defining \(q\) is a unit at a pole of \(X\) outside the fixed set, and is a unit at the other two types of contact by the exclusions. Since \(2+l\) is odd, the scalar extraction gives
\[
 \left[O_S(U) O_S(b)^{2+l}\prod_{i=1}^{l} O_S(|D_i|)\right]^{k-1}\mid r, \tag{1}
\]
where \(O_S(z)=\prod_{p\notin S,\;v_p(z)\text{ odd}}p^{v_p(z)}\) retains full odd depths. In particular
\[
 (2+l)\log O_S(b)+\sum_i\log O_S(|D_i|)
 \le \frac{2C_k}{k-1}\log H(x)+O_{k,l,M}(1). \tag{2}
\]
We have dropped the nonnegative \(U\) term.

## 4. Cubic twists and shared denominator accounting

Split the first \(3m\) contacts into \(m\) consecutive triples. For a triple starting at \(i\), let \(d_i\) be the signed squarefree part of \(\ell_i\ell_{i+1}\ell_{i+2}\). Unlike the four-factor version, its odd-degree denominator contributes to the twist class:
\[
 [d_i]=[bD_iD_{i+1}D_{i+2}]\quad\text{in }\mathbb Q^\times/\mathbb Q^{\times2}.
\]
Thus
\[
 \log |d_i|\le \log\prod_{p\in S}p+\log O_S(b)+
             \sum_{j=i}^{i+2}\log O_S(|D_j|).
\]
Sum over triples. The repeated charge \(m\log O_S(b)\) is paid by the coefficient \(2+l\ge m\) in (2), and the contacts themselves are disjoint. At least one triple then satisfies \(|d_i|\ll_{k,m,M} H(x)^\lambda\).

For a fixed triple set \(u=\sigma X+i+1+1/K_0\); direct multiplication gives
\[
 \ell_i\ell_{i+1}\ell_{i+2}=K_0^3(u^3-u).
\]
Since \(K_0\) is a square, the twist class is that of \(u^3-u\). The guards exclude \(u=-1,0,1\). There is a point over \(\mathbb Q(\sqrt d)\) on the fixed elliptic curve \(E:v^2=u^3-u\), and equivalently a rational point on \(E_d:y^2=x(x-d)(x+d)\), with \(x=du\). The input-to-abscissa map is injective for a fixed shift, sign and triple, and \(h(u)\le\log H(x)+O_{m,M}(1)\).

The full rational 2-descent embeds \(E_d(\mathbb Q)/2E_d(\mathbb Q)\) in two squareclass groups supported on \(-1,2\), and the primes of \(d\): at an odd prime outside \(2d\), either all three root differences are units except one, or the abscissa has negative even depth, and in either case the three valuations are even. For the torsion points use the usual limiting Kummer values, also supported on \(2d\) and \(-1\). Hence the rank is at most \(2\omega(|d|)+4\). On the one fixed curve \(E\), Northcott's theorem and canonical-height comparison give a uniform positive lower bound for nontorsion points of degree at most two and a uniform bound for their torsion. For a fixed twist the corresponding lattice has mutual separation bounded below in the canonical-height norm and radius \(O(\sqrt{\log H})\). Packing gives at most \(C(1+C'\sqrt{\log H})^{2\omega(|d|)+4}\) inputs.

As in the previous proof, put \(W=C''\log H\). For any fixed \(s>1\),
\[
 \sum_{\substack{1\le d\le D\\ d\text{ squarefree}}}W^{\omega(d)}
 \le D^s\prod_p(1+W p^{-s}),\qquad
 \log\prod_p(1+Wp^{-s})=O_s(W^{1/s}\log(2W))=o(\log H).
\]
The estimate follows by splitting at \(W^{1/s}\) and bounding the tail by the sum over all integers. Both signs of \(d\) are allowed. The extra fixed power of \(\log H\) from packing is negligible; set \(D\ll H^\lambda\) and choose \(s>1\) with \((s-1)\lambda<\varepsilon/2\). The finite union over shift, sign and triple proves the theorem.

For example, at \(k=3,m=3\), nine linear contacts suffice for the bound \(O_\varepsilon(H^{7/8+\varepsilon})\); at \(m=27\), 81 contacts give exponent \(7/72+\varepsilon\).

## 5. Sixteen coordinates on a restricted domain

Retain the two-coordinate definite quaternion extension of the parent, choosing ramification to include \(S\) and infinity. Its fixed-place CM-logarithm argument uses the false-comparison height bound above; with a fixed sufficiently large exponent and a finite deletion of noninteger inputs it yields
\[
 h_S(\tau)=\log\tau+2\sum_{p\in S}v_p(b)\log p<\epsilon_0h(\tau).
\]
This is the same proof with the new exact denominator identity for \(\tau\). The quaternion's ramified places are included before the carrier preparation; its two rational coordinates and one further finite root use the original common selector. Enlarge the finite deletion to absorb the additive constant in the bound from (1), so that
\[
 \log O_S(b)\le\frac{C_k+1}{(k-1)(2+l)}h(\tau).
\]
For \(0<\theta\le1\), consider the domain \(\log O_S(b)\ge\theta\log b_{S^c}\). An accepted noninteger on that domain would imply
\[
 1<\epsilon_0+\frac{2(C_k+1)}{\theta(k-1)(2+l)}.
\]
Choose \(\epsilon_0<1/2\) and \(m\) sufficiently large for the right side to be at most one. For \(\theta=1\) the concrete choice \(k=3,m=1,l=3,\epsilon_0=1/4\) already gives \(1<39/40\), a contradiction. This covers all denominators with odd exponents outside \(S\), arbitrary exponents at the fixed primes of \(S\), and arbitrary numerator. It does not cover every denominator with even exponents outside \(S\).

## 6. Polynomial recipe, limits and reproduction

For each fixed shift and sign and old marker branch, apply the exact guarded finite-algebra compiler to the literal substitutions above, replacing \(G(x)\) throughout by \(x-a\). Use one common coordinate list. Take the product of the resulting branch polynomials, with the explicit exceptional-integer factors. For the 16-coordinate restricted theorem insert the quaternion roots and guards for all branches before compiling; a single finite deletion may be chosen by taking the maximum over the finite menu. This gives one integer-coefficient polynomial of the stated width. Neither the shift, sign, group selected in the counting argument, nor the exceptional set is a quantified coordinate. No quartic claim is made for this product.

This is an enormous finite degree tradeoff, and the 16-coordinate finite cutoff is ineffective. The counting estimate does not give a finite false-positive set, and a sequence of polynomials with exponents tending to zero is not one definition. The remaining even-denominator obstruction is as in the preceding note. Arithmetic premises of the pinned parent still require their own audit.

Run the exact standard-library checker in this directory for the fixed-shift valuation margins, denominator depths, cubic transformation and exponent arithmetic. It checks finite identities and examples, not the inherited analytic arithmetic or the complete existential encoder.

The exact checker passed locally: 396 marker checks, 918 polar examples, 1836 cubic identities, and 100 nonzero resultant evaluations, in addition to the shift and fixed-place margins. See also the [input-only finite-cover obstruction](finite_cover_obstruction.md).
