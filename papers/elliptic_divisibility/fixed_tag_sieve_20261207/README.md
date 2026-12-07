# Fixed-precision many-contact sieve and sharper twist summation

Date: 2026-12-07. Research extension of the pinned 14-coordinate [odd-mass receiver](../scalar_odd_mass_20261207/README.md), commit b1b71f2cfef2c67f61f8548cb56bc70c7305dd57. All of its arithmetic inputs and the finite-algebra rational-root selector are retained; there is no new conjectural premise. This is a quantitative refinement, not a proof of global integer exactness.

## Theorem

Fix an integer tag k >= 3, a positive integer m, and epsilon > 0. Put
\[
 C_k=\frac{7k}{5k-7},\qquad \lambda_{k,m}=\frac{932 C_k}{m(k-1)}.
\]
There is a fixed polynomial in 14 total rational variables accepting all integers and with
\[
 \#\{x\notin\mathbb Z:H(x)\le H,\ x\text{ accepted}\}
       =O_{k,m,\epsilon}(H^{\lambda_{k,m}+\epsilon}).
\]
Here H(a/b)=max(|a|,b) in reduced form. The polynomial may be chosen independently of epsilon; only the counting constant depends on epsilon. In particular at the fixed lowest tag k=3 the exponent can be made arbitrarily small by choosing the number of linear contacts, without increasing the tag or variable count. For k=3, lambda=1223.25/m.

With the two extra rational quaternion coordinates of the parent construction, the odd-exponent denominator domain can also be made exact for any fixed positive lower fraction of odd-depth denominator mass at this same fixed k, by increasing m. This costs 16 total variables, including the input. Neither assertion eliminates arbitrary even-depth moving denominators.

## 1. Substitution and realization

Replace the five linear forms in the odd-mass receiver by 4m+1:
\[
 \ell_{\sigma,i}=1+K_0(i+\sigma x),\quad 1\le i\le4m+1,
 \qquad q_m=q\tau\prod_i\ell_{\sigma,i},
 \qquad \rho_m=(7/9)^2\,102^2\,67^3\frac{7q_m}{(1+7q_m)^2}.
\]
All symbols q,tau,K_0, the zero-product branch, marker menus and the sign menu are as in sections 1 and 4 of the parent. The sign is a branch, not a coordinate. Guard all the same nonzero quantities using the same selector.

This is a fixed rational substitution in the scalar and both scales. For integer x choose sigma with sigma*x >= 0. Each new factor is at least one, is congruent to one modulo the same fixed powers of the primes of P, and the product has those same congruences, regardless of m. Hence q_m >= q > 1, 0 < rho_m <= rho < 1/167, with the old local depths and marker residues unchanged. At other primes the normalization s/(1+s)^2 again gives only even negative depths. Its positive squareclass satisfies exactly the parent mixed-pole conditions. The number of primes in its support is not bounded uniformly in x in either construction, nor is such a bound used: after x is fixed the canonical preliminary preparation handles a finite set. The integer realization in section 4 of the parent applies with that support. All ordinary ten-contact lists and all point and pole variables are unchanged. The new scalar has height O_m(1+h(tau)), the only height property needed below. No numerical degree bound or effective choice of the height cutoff is asserted.

## 2. Simultaneous charge and unchanged leading exponent

For x=a/b reduced, define A=b^932*tau and D_i=sigma*K_0*a+(1+K_0*i)*b. Enlarge the fixed exceptional set S as in section 3 of the parent, now for all 4m+1 forms in both signs. The constants whose prime factors are excluded are nonzero: beta is >=2477 and tau>=1 at every real root of a linear form; the roots of the linear forms are distinct. These exclusions are fixed once m is fixed. Let O_S(d) be the product of p^v_p(d) over p outside S with odd v_p(d).

The supports of A,b,D_1,...,D_(4m+1) outside S are pairwise disjoint within each sign branch. On them q_m has respectively depths v_p(A), -(933+4m)*v_p(b), and v_p(D_i). In particular the denominator exponent 933+4m is odd. The parent scalar extraction (which uses positive odd depth of rho_m, not its real sign) gives
\[
 \left[O_S(A) O_S(b)^{933+4m}\prod_i O_S(|D_i|)\right]^{k-1}\mid r.
\]
The false-comparison height estimate still has the form
\[
 B^2\ll_{k,m}1+h(\tau)+(2B^{1+1/k}e^{h(\tau)})^{7/6}.
\]
Since 2-7(1+1/k)/6=(5k-7)/(6k)>0, either the additive term controls B^2, or taking logarithms of the last term gives
\[
 \log B\le C_k h(\tau)+O_{k,m}(1).
\]
The leading coefficient does not grow with m; increasing the scalar height constant affects only the additive term in this argument. Using r<=B and h(tau)<=932 log H(x)+O(1) proves
\[
 \log O_S(A)+(933+4m)\log O_S(b)
     +\sum_{i=1}^{4m+1}\log O_S(|D_i|)
 \le \frac{932 C_k}{k-1}\log H(x)+O_{k,m}(1). \tag{1}
\]
Every accepted noninteger is a false comparison by integrality reflection. All nonnegative terms can be retained in (1).

Divide the first 4m indices into m disjoint consecutive groups of four. For each accepted noninteger at least one group has sum of its four logarithms at most the right hand side of (1) divided by m. Write d_g for the signed squarefree part of the corresponding product of four linear forms. The denominator is b^4 and the possible missing primes in S cost at most their fixed product. Thus for this group
\[
 |d_g|\ll_{k,m} H(x)^{\lambda_{k,m}}. \tag{2}
\]
The remaining linear form is not needed for this counting step; it is needed to keep the denominator exponent odd.

## 3. Uniform twist counting

For a group starting at index i, put w=-sigma*x-i-1/K_0. Its product is K_0^4 w(w-1)(w-2)(w-3), so by the parent transformation u=-6/w this gives a rational abscissa on a quadratic twist of the fixed curve
\[
 E: v^2=(u+6)(u+3)(u+2).
\]
The guards exclude the zero factors. For a fixed sign and group distinct inputs give distinct abscissae. The height bound is h(u)<=log H+O_m(1). On E, over the fields Q(sqrt(d)), Northcott and canonical-height comparison give a uniform positive nontorsion height gap and a uniform bound on the number of degree-at-most-two torsion points. The rank bound r_d<=2*omega(d)+6 is the full rational two-descent bound proved in [the earlier count](../reduced_index_certificates_20261206/false_input_count.md): away from 2,3,d the three distinct root differences have even valuation, so the two Kummer squareclasses are supported on -1,2,3 and the primes of d. Packing on the Mordell-Weil lattice for each twist gives, uniformly in d, at most
\[
 C(1+C'\sqrt{\log H})^{2\omega(d)+6}
\]
such inputs. This is the same per-twist estimate as before.

The sharper step is to sum with a weight, not to multiply the number of twists by the worst-case rank. Put L=log H, assume H>=3, and bound the preceding quantity by C_1 L^3 (C_2 L)^omega(d). For W=C_2 L and any fixed s>1,
\[
 \sum_{\substack{1\le d\le D\\d\ {\rm squarefree}}} W^{\omega(d)}
 \le D^s \prod_p (1+W p^{-s}).
\]
The product converges absolutely for fixed H. Splitting at W^(1/s), the logarithm of the product is at most
\[
 O_s(W^{1/s}\log(2W))+
 W\sum_{n>W^{1/s}}n^{-s}=O_s(W^{1/s}\log(2W))=o_s(L).
\]
This needs no prime number theorem. The same bound handles signed d by doubling. Consequently for any fixed lambda>=0 and D=O(H^lambda) the total number is O_{lambda,epsilon}(H^(lambda+epsilon)) for every epsilon>0: choose s>1 with lambda*(s-1)<epsilon/2 and absorb the Euler product and L^3 into H^(epsilon/2). At lambda=0 the same argument works with any s>1. Applying (2) and taking the union over 2m possible sign/group pairs proves the theorem. Unlike the prior bound O(H^(6 eta)), this gives limsup of the logarithmic counting exponent at most eta for a twist cutoff O(H^eta).

## 4. Fixed-tag 16-coordinate restricted exactness

Use the parent's two-coordinate definite quaternion extension with ramification including S and infinity. Its fixed-place CM-logarithm argument yields, for any epsilon_0>0 after a fixed finite deletion of nonintegers,
\[
 h_S(\tau)<\epsilon_0 h(\tau).
\]
This uses the unchanged leading height bound C_k, not a growing anchor. From the full charge, after a further finite deletion, we may arrange
\[
 \log O_S(b)\le
   \frac{C_k+1}{(k-1)(933+4m)}h(\tau).
\]
These finite deletions are polynomial nonvanishing guards in the existing selector and omit no integer. On the domain log O_S(b)>=theta*log b_(S^c) for fixed 0<theta<=1, acceptance of a noninteger would give
\[
 1<\epsilon_0+
   \frac{932(C_k+1)}{\theta(k-1)(933+4m)}.
\]
Choose epsilon_0<1/2 and m large enough that the last term is less than 1/2. This is impossible. The exceptional set S depends on m, and can include any preassigned finite set. No uniform assertion for all S at one fixed polynomial is made. As in the parent, any extra quaternion roots use the common selector. Integer witness preparation is ordered before the ordinary primes and remains unchanged except for this enlarged finite set.

## 5. Remaining obstruction

This improves the fixed-tag flexibility and the counting exponent, not the global record. The set of false inputs can still be infinite even for a very small fixed positive exponent. Increasing m changes the polynomial. Neither this bound nor choosing a sequence of different polynomials supplies a finite deletion of all false inputs. A genuine all-depth mechanism or another unconditional global argument is needed. The companion [parity obstruction](even_depth_obstruction.md) explains why simply adjoining further input-only finite scalar branches does not charge arbitrary even denominator depths.

Review status: the transfer has been derived from the pinned parent estimates, not an independent verification of every inherited arithmetic premise or the whole 14-variable encoder. No unconditional defining record is promoted.

## Reproduction

Run `python3 -B papers/elliptic_divisibility/fixed_tag_sieve_20261207/check.py` from the repository root. The standard-library Fraction checker was executed locally on 7 December: PASS, 54 polar-depth cases (including even depths), 63 fixed-place congruences, and 24 twist transformations. These finite exact tests do not establish the analytic premises or replace the proofs above.
