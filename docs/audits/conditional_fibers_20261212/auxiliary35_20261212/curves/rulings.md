# Excluding the six ruling lines

**12 December 2026.** The affine source is \(F=W^2/(\ell t(C))\).
Write \(z=(F-1)/(2x), w=(-F-1)/(2x)\) with \(x=A/\ell\ne0\).
We exclude all six lines
\[
                        z=-\alpha_i,\qquad w=-\alpha_i .
\]
They can have just four marks on the normalization, so the five-mark argument alone would leave a gap.

## A finite set of primes

Use the 39 primes q in [the order table](rulings35.txt). They are all \(3\bmod 8\), distinct from 3 and 7. The order of \(R_{\rm ell}\) modulo q divides
\[
                              M_0=1\,261\,260 .
\]
The [exact check](rulings35.py) uses the addition law over \(\mathbf F_{q^2}\) with \(\rho^2=2\). For each tabulated order it checks annihilation and nonannihilation after dividing by each prime factor.

Assign the first thirteen primes to \(\{1,2\}\), the next thirteen to \(\{1,3\}\), and the rest to \(\{2,3\}\). For a prime assigned to \(\{i,j\}\) with \(i<j\) and remaining index k, impose the open conditions
\[
       \alpha_i\equiv1,\qquad
       \alpha_j\equiv-1+q,\qquad
       \alpha_k\equiv2\pmod{q^2}.
\]
These simultaneous conditions leave the three shifts Zariski dense by weak approximation. They are imposed when the shifts are specialized in [Geometry](geometry.md). Give \(\ell\) and \(\chi\) order one at all 39 primes. Use all of them as additional primes of [Locks](../../../../../papers/conditional_few_variables/center35_20261212/locks.md), including in \(\Theta_0\) and in the conditions on the positive coefficient c appearing in \(10c a^2\). Thus any solution has \(v_q(AB)\) even. The norm \(t(C)\) has even valuation because q is inert.

## The leading unit of the source

For a nonzero rational y denote the Legendre symbol of the unit part \(yq^{-v_q y}\) by \(\epsilon_q(y)\). For either \(\tau\in\{O,T_0\}\), and odd n, the value
\[
               \epsilon_q(t([n]R_{\rm ell}+\tau))
\]
depends only on \(\tau\) and the class of n modulo \(M_0\). In fact \(C=[n]R_{\rm ell}+\tau\) has abscissa in class \(\theta\) or \(-\theta\), nonsquare at q since \(\operatorname{Nm}\theta=-1\). It cannot reduce to the identity, where a punctured formal disk has square abscissa. Nor can it reduce to \(T_0\), since translation by \(T_0\) multiplies the class by \(-1\), square in \(\mathbf F_{q^2}\). Thus its abscissa is a unit. The factor \(f_c\) in the two [formulas for \(t(C)\)](../../../../../papers/conditional_few_variables/center35_20261212/carrier.md) is a unit whose square is determined modulo q by this abscissa and the choice of \(\tau\). Its sign does not change its norm.

When \(S(C)\) is a unit the assertion follows already. Otherwise C reduces to a fixed \(T_\pm=(\pm d,0)\). For \(C'=C-T_\pm\) the function \(S(C'+T_\pm)\) has a simple zero at the identity with unit first coefficient. Indeed the ordinate at \(T_\pm\) is a uniformizer, and the abscissa is a unit. In the formal group,
\[
                     2\log_E C'=\log_E([2n]R_{\rm ell}).
\]
Write \(e_q\) for the tabulated order. The right side is \((2n/e_q)\log_E([e_q]R_{\rm ell})\). Here \(e_q\mid 2n\) and the fixed logarithm is nonzero. The formal parameter and logarithm have the same leading residue. Thus changing n in its class changes the leading residue of \(S(C)\) only by a rational residue factor. Its norm changes by a square. This proves the assertion even for arbitrarily deep reductions to either \(T_\pm\). For computation one can evaluate the exact rational norms at one positive odd representative of each class.

## What reduction on a ruling line requires

For the two lines of index i put \(F'=\pm F\), choosing the sign so
\(x=(1-F')/(2\alpha_i)\). The product of all six primary forms, modulo a rational square, is
\[
 (1-F')^3\prod_{j\ne i}
       (1+r_j)\big(1+r_j+(1-r_j)F'\big),
                   \qquad r_j=\alpha_j/\alpha_i .
\]
Indeed the two factors for index i multiply to \(4(1-F')\), and each remaining pair contains the factor \((1+r_j)(1-F')\). Take a prime q assigned to a pair containing i, and write j for its partner. Then \(v_q(1+r_j)=1,\ v_q(1-r_j)=0\), while both signs for the third index are units. Write \(z_q=v_q(F')\), necessarily odd. Unless \(z_q=1\) with leading cancellation, the valuation of the displayed product is
\[
       3\min(0,z_q)+1+\min(1,z_q)+\min(0,z_q),
\]
which is even. But this product must have odd order because \(v_q(\chi)=1\) and \(v_q(AB)\) is even. Thus
\[
 z_q=1,\qquad \frac{F'}q\equiv-\frac{1+r_j}{q(1-r_j)}\pmod q .
\]
In particular, for a given sign of \(F'\), \(\tau\) and residue of n, this fixes one of the two values of \(\epsilon_q(\ell)\). We used that \(\epsilon_q(F')=\epsilon_q(\pm1)\epsilon_q(\ell)\epsilon_q(t(C))\). Both orders of the pair are covered.

## Choosing the signs

Each index is in exactly 26 pairs counted with their assigned primes. A putative state, specified by the index, sign, \(\tau\) and odd residue class, therefore rules out at most \(2^{13}\) of the \(2^{39}\) sign vectors. There are \(6M_0=7\,567\,560\) states. Since
\[
                  6M_0\cdot 2^{13}<2^{39},
\]
there is a sign vector missed by every state. Choose the lexicographically first such vector, ordering \(-1\) before \(1\), in the order of the table. With \(k_*\) fixed and of order one at the indicated primes, realize this vector for \(\ell=k_*\Lambda\) by choosing the unit residues of \(\Lambda\) at these primes. The specific compatibility choices are given below. No condition depending on an input or a witness survives the coefficient choice.

For an actual solution on any of the six lines, all 26 necessary congruences for its state would then hold. This contradicts the choice of signs. No hypothesis about the distribution of elliptic orders outside the displayed finite table has been used here.

## Two explicit sign checks

The [calculation of the signs](center35-signs-20261212.md) resolves the one remaining finite choice in the 39-prime argument. It uses the two center classes \(O,T_0\) and the label modulo \(M_0\). The [replay](check-center35-signs-20261212.py) leaves no state even before the last four primes.

There is also a smaller certificate with **eleven inert primes**. Use
the same residue prescription on the assigned pair of indices and the
same orders of \(\ell,\chi\), but use only the table in the
[short check](center35-shortsigns-20261212.py). The common period of
the orders is 1260. There are \(6\cdot1260=7560\) possible states
after counting only odd residues. For a state affected by a prime q,
the necessary sign of the leading unit of \(F'\) is positive for
the smaller index of the assigned pair and negative for the larger.
Indeed the two target residues are \(-1/2\) and \(1/2\), respectively.
The fixed shift congruences give these values also when q is 11.
The [successive counts](center35-shortsigns-20261212.log) end at zero.
This version needs explicit signs on \(\ell\), since a cardinality
bound alone no longer suffices.

Both variants require **their own coefficient choices**. For the chosen
set of primes let \(k_*\) be their product, include them in
\(\Theta_0\), and take \(\chi=15\Theta_0\), \(\ell=k_*\Lambda\).
Choose \(c\equiv1\bmod12\) positive, a unit at every earlier prime in
the progression, with \((-10c/q)=-1\) at each added q. Then
\(\Lambda\equiv1\bmod c\) leaves the unit conditions on \(\ell\)
free at the earlier primes. Take, for instance,
\[
                 \gamma=7^{10}/(1+120 k_*7^{10}) .
\]
This choice is a unit at every added q as required by the local
argument, has order 10 at 7 and lies strictly between 0 and
\(1/100\). The denominator with \(k_*=1\) would be divisible by 11.
These two certificates use modified shifts. Neither is needed for
the [published fixed-curve argument](../../../../../papers/conditional_few_variables/center35_20261212/split.md).
