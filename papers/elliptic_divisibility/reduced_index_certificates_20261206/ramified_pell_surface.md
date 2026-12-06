# A three-index Pell surface that certifies growth

The [mixed receiver](../shared_scalar_reference_20261206/README.md) already
carries integer indices \(n,c,j\). At the level of these integers a single
equation suffices to obtain the requested growth in
\(r=|c|/\gcd(|c|,|j|)\). Its realization on the mixed elliptic point
charts remains open.

Fix \(k\ge1\), an integer \(n\) with \(|n|\ge2\), and put
\[
 a=n^2-1,\qquad K=a^k,\qquad D=aK^2.
\]
For nonzero signed integer \(c,j\) consider the equation
\[
 (Kj-c)^2=K^2c^2(2c+Dc^2). \tag{1}
\]
It has the following two properties.

1. Every solution has \(r=K\) and
   \(\log\max(1,|c|,|j|)\gg_k r\), uniformly in \(n\) as \(r\) grows.
2. For each \(n\) and positive integer \(M\), infinitely many positive
   solutions have \(c,j\in M\mathbf Z\).

**Soundness.** The rational number \(w=j/c-1/K\) has integral square
\(2c+Dc^2\), so it is an integer. Since \(j/c=(Kw+1)/K\), the reduced
denominator is \(K\). Put \(x=1+Dc\), \(y=Kw\). Equation (1) gives
\(x^2-a y^2=1\). The possibility \(w=0\) would force \(c=-2/D\),
which is not an integer since \(D\ge27\).

Set \(m=|n|\). The least positive norm-one unit greater than one in
\(\mathbf Z[\sqrt{m^2-1}]\) is \(m+\sqrt{m^2-1}\). Indeed its positive
second coordinate is at least one, which forces its first coordinate
to be at least \(m\). Dividing by suitable powers of this least unit
shows that, after sign and conjugation,
\[
 |x|+|y|\sqrt a=(m+\sqrt a)^e,\qquad e\in\mathbf Z_{\ge1}.
\]
For \(p\mid a\), the second coordinate has binomial expansion
\[
 |y|=\sum_{\ell\ge0,\ 2\ell+1\le e}
  {e\choose 2\ell+1}m^{e-2\ell-1}a^\ell .
\]
The term with \(\ell=0\) has valuation \(v_p(e)\). A later term has
valuation at least \(v_p(e)+\ell v_p(a)-v_p(2\ell+1)\).
For \(p\ge5\) one has \(p^\ell>2\ell+1\) for every \(\ell\ge1\).
For \(p=2\) the factor \(2\ell+1\) is odd. For \(p=3\) and
\(v_3(a)\ge2\), \(3^{2\ell}>2\ell+1\). In each of those cases
\(v_p(y)=v_p(e)\). Thus \(K\mid e\) if \(v_3(a)\ne1\), and
\(K/3^k\mid e\) otherwise. In all cases \(e\ge K/3^k\).
Finally \(\log |x|\ge e\log(m+\sqrt a)-\log 2\) and
\(|x|\le (1+D)\max(1,|c|)\). Since
\(\log(1+D)=O_k(1+\log m)\), the asserted lower bound follows
uniformly for sufficiently large \(K\).

**Cofinal integer solutions.** In the finite ring
\((\mathbf Z/DKM\mathbf Z)[s]/(s^2-a)\), the unit \(m+s\) has
finite order. Its sufficiently large positive powers along the order
progression therefore give \(x\equiv1,\ y\equiv0\bmod DKM\).
Take \(c=(x-1)/D,\ w=y/K,\ j=(c/K)(Kw+1)\). Then \(c,j\) are positive
multiples of \(M\), they satisfy (1), and \(x\) grows strictly along
the progression. This proof allows any required common divisibility
of the two indices. It does not prescribe arbitrary elliptic real arcs
for the two resulting Pell recurrences.

For example \(n=2,k=1\) gives \(a=3,K=3,D=27\). The eighteenth power
of \(2+\sqrt3\) has \(x=9863382151\), \(y=5694626340\).
It yields \(c=365310450\), \(w=1898208780\), and
\(j=(365310450/3)(1+3\cdot1898208780)\), of ratio denominator 3.

**Arithmetic interface.** One may replace \(m=|n|\) throughout by any
integer-valued expression in the already present label with \(m\ge2\).
For example \(m=1+b(n^2-1)\), for positive integer \(b\), makes
\(m^2-1\) divisible by \(b\) at a fixed anchor. The constants in the
growth proof are uniform in \(m\). On the canonical cubic Sun–Li labels
\(n=g(X^2)\), the factors of \(n^2-1\) contain the three scalar contacts
at their full exterior depths, by the polynomial factorizations in the
[pinned cubic source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md).
Thus the identity \(r=(m^2-1)^k\) is compatible with their scalar
divisibility when \(m=|n|\), with the finite coefficient exceptions
treated separately.

Equation (1) is a polynomial in *integer indices*. The existing
14-coordinate receiver reads the label \(n\) on its ordinary comparison
branch. Its other two points carry \(c,j\) on a different rational
elliptic curve. A simultaneous ordinary comparison channel for those
indices within two additional rational coordinates, real and fixed-place
preparation, and compatibility with the full mixed source are open.
No rational polynomial of smaller variable count is obtained here.
