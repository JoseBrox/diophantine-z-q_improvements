# Scalar tag amplification for the mixed comparison base

Starting from Carbon's mixed architecture and its [84-coordinate
repair](../mixed_base84_20261207/README.md), let \(D=F+1/F>0\).
For a nonnegative integer \(l\), store \(D^{2},D^{4},\ldots,D^{2^l}\)
(\(l\) squares), and one product \(L=c_sD^{2^l}\).
For \(l=0\) the last row is \(L=c_s(F+J)\).
Use \(a_2=L^2,\ a_4=a_2^2\) in the two existing scalar square rows.
Then the scalar factor is
\[
 1+c_s^2/x_j^2+c_s^9 D^{8\cdot 2^l}(C^{-2}x_j/x_c)^2 .
\]
This adds \(l+1\) registers to 84 and retains every other row.
The nonconstant terms have classes 2 and odd modulo four at odd
scalar depth; the D multiplier is an even power. At a consumed
scalar prime with \(\mu=v_p(F)\) odd,
\(v_p(D)=-|\mu|\), and the native pole and scalar masking give
\(v_p(c_s)=-e\le-\delta<0\), with e,delta odd. The successful-slot
bound yields
\[
 v(1/x_j)>e-\delta/4,\quad
 v(x_j/x_c)>2v(C)+4\cdot2^l|\mu|+(9e-\delta/2)/2.
\]
Both points are formal and their entry-depth cancellation gives
\[
 v_p(c)-v_p(j)\ge v_p(C)+2^{l+1}|\mu|+3.
\]
Thus \(193^{N+k_l}M^{k_l}\mid r\), where \(k_l=3+2^{l+1}\) and
\(r=|c|/\gcd(|c|,|j|)\). The scalar mask can be made arbitrarily small
at ordinary selected primes, while at scalar places the original
ordered preparation can increase the cyclic depths. The real and
fixed boxes remain available since the new D factor is fixed before
ordinary primes. All inherited arithmetic inputs remain as stated.

On false comparisons the same upper bound is
\(\log B\ll 1+M\log(2M)\), independent of N, so a growth lower
bound \(K r^\eta\) suffices for \(\eta>1/k_l\).
For example l=4 uses 89 coordinates, k=35, leaving 18 for growth.
At l=22 all 107 coordinates are used and k=8388611; this is only
a comparison base, **not** a defining polynomial. Amplification
alone never forces the missing growth condition.

Run node computation/mixed_amplified_base_20261207/build.mjs.
The exact builder reproduces the ten tested censuses and the 89
fixture, all independently re-expanded during review. See the
[new 107-coordinate circuit](../mixed_growth107_20261207/README.md)
for a more useful absolute-source anchor and explicit growth tests.
