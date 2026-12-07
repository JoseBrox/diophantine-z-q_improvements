# Arbitrarily deep even denominators defeat input-only finite scalar branches

Date: 2026-12-07. This extends the local parity observation behind [one-input conics](../reduced_index_certificates_20261206/one_input_conics.md) to finite algebraic choices of scalar parameters. It is an obstruction to a specified class of repairs, not a lower bound for existential definitions of Z.

## Proposition

Let there be a fixed finite collection of polynomials
\[
 P_i(X,Y)=\sum_{j=0}^{d_i}f_{ij}(X)Y^j\in\mathbb Q[X,Y],
 \qquad d_i\ge1,\quad P_i\ne0.
\]
Let D=max_i d_i and L=lcm(1,...,D). Outside a fixed finite set S of rational primes, if v_p(x)=-2Le with e a positive integer, then every nonzero root y in Q_p of any P_i(x,Y) has even valuation. More precisely v_p(y) is in 2e*Z.

This includes any fixed rational functions of x, and any scalar quantity algebraic over Q(x) on finitely many generically finite algebraic charts. Each such quantity satisfies a nonzero polynomial relation of this type after clearing denominators; finitely many exceptional input values can be removed. Include the polynomial of every scalar quantity actually subjected to a parity test, not just of the initial chart coordinates. Zero roots do not provide finite odd depths.

Proof. Exclude the primes at which a nonzero coefficient polynomial f_ij has nonunit leading coefficient or a nonintegral coefficient. Then at a pole of x, v_p(f_ij(x))=deg(f_ij)*v_p(x), because the leading monomial has strictly smallest valuation. In the equation P_i(x,y)=0, at least two of the nonzero terms must attain the minimum valuation; otherwise their sum is nonzero. For two such indices a!=b this gives
\[
 (a-b)v_p(y)=2Le(\deg f_{ia}-\deg f_{ib}).
\]
Since |a-b| divides L, the result follows. If there is only one nonzero term there is no nonzero root. The proof does not presuppose local solubility, nor does it assume any chosen branch is globally rational.

In particular, at odd primes p outside S, every quaternion symbol (A(x),B(x)) whose two nonzero coefficients are such finite algebraic scalar choices is split on every existing Q_p branch of the indicated depth. Indeed both valuations are even, and after division by squares both coefficients are units, whose odd-prime Hilbert symbol is one. A finite list of such symbols cannot charge this moving prime by ramification. The proposition applies to arbitrarily high degrees, but not to a degree bound that varies with the input.

## Fixed-place height tests do not address this gap

Fix a rational integer x_0 and any fixed finite set S (enlarged as above). Let K be a fixed positive integer and take p outside S and the divisors of K. The inputs
\[
 x=x_0+(K/p^e)^{2L}
\]
have reduced denominator exactly p^(2Le), since the numerator is a unit at p. They converge to x_0 over the reals as p grows or as e grows at a fixed p>K. They are integral at every prime in S. By making K divisible enough at S they can also be confined to any prescribed product of fixed finite-place neighborhoods of x_0. All the above finite scalar parity tests are blind to the denominator prime, irrespective of how large e is. In the receiver tau=1+G(x)^2 one has h_S(tau)=log(tau)=O(1) along such a sequence, whereas h(tau)=932*log den(x)+O(1) tends to infinity. Thus no positive lower bound for the ratio of these fixed-place heights to total height follows from input-only finite algebraic scalar branching.

The same applies to adding a fixed number of input-only rational transformations and radicals in the common finite-algebra selector: after finite algebraic elimination, enlarge D and S once, then use a denominator exponent divisible by 2L. This is stronger than merely noting that a square denominator has even depth; taking finitely many square roots only changes the required multiple of the depth.

## Scope and next target

These inputs are not asserted to satisfy the mixed receiver, the other ordinary tests, or any of the moving numerator charges. Local parity blindness at the denominator alone does not produce actual false positives. A family with positive-dimensional witness choices coupled to cyclic points is not covered: its scalar quantities need not be algebraic over Q(x). Nor does the proof preclude a genuinely global obstruction on the residual inputs, or an all-depth extraction not based on odd valuations.

For the 16-coordinate target, prioritize a coupled certificate on the existing rational carrier pair or such a global argument. In particular, replacing the scalar by finitely many fixed radicals of the input is not an all-depth denominator detector. This conclusion needs only the ultrametric minimum principle and the odd-prime Hilbert-symbol formula; it does not depend on the receiver's deeper arithmetic inputs.
