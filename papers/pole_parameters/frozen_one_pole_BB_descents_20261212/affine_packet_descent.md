# The selected-prime block of the affine packet in the one-pole descent

Use the [six-affine construction](../../conditional_few_variables/elliptic_trace_torus_20261211/six_affine_eleven.md), with the fixed exponent of \(7\) in its coefficient \(b\) chosen even and sufficiently large. This does not change the local Hensel preparation. Write \(J\) for the set consisting of \(7\) and the six selected primes, and \(j=\prod_{q\in J}q\). In the one-pole tests the complementary squarefree part is \(k=\operatorname{sqf}(1\pm e)\), so the congruent-number parameter has squarefree part \(jk\).

## The actual packet has a fixed selected-prime block

For a fixed integer input the six positive prime values are \(Y\) and \(q_\theta=N-D^2\theta Y\), with \(\theta=0,\pm a,\pm c_0\). Enlarge the fixed support to contain the prime divisors away from \(2,7\) of each nonzero integral offset \(D^2(\theta-\theta')\). The existing fixed-place congruence choice already permits every selected prime to be \(1\) modulo each such prime. All selected primes are \(1\bmod8\) and \(3\bmod7\) by their prescribed Gaussian ray. Thus the sign and factor \(2\) of any offset are squares at each selected prime, and the factor \(7\) is a square because its exponent in the offset is even: differences involving \(c_0\) have \(7\)-adic depth \(-v_7(b)\), and the other differences have depth zero. Every nonzero offset is therefore a square modulo each selected prime.

For distinct \(\theta,\theta'\), reducing \(q_{\theta'}-q_\theta\) at \(q_\theta\) and using reciprocity gives
\[
 \left(\frac{q_{\theta'}}{q_\theta}\right)
   =\left(\frac{Y}{q_\theta}\right)
   =\left(\frac{q_\theta}{Y}\right)
   =\left(\frac{N}{Y}\right).
\]
The same sign describes pairs involving \(Y\). Each edge from \(7\) is a nonresidue since every \(q\ne7\) in \(J\) is \(3\bmod7\) and \(1\bmod4\). Consequently the graph with nonresidue edges on \(J\) is either the star centered at \(7\) or the complete graph on seven vertices. Its Laplacian \(A_J\) over \(\mathbf F_2\) has kernel the constants in either case: the star leaf equations identify all entries, and the complete-graph matrix is \(I+\mathbf1\mathbf1^\top\) in odd dimension.

In the normalized full \(2\)-Selmer triple \((d_1,d_2,d_3)\) of the [one-pole descent](README.md), use bit vectors \(a\) for \(d_3\) and \(b\) for \(d_1\). A point with the target \(x\)-squareclass \(j\) can be normalized by torsion with \(a=\mathbf1_J\) or \(a=\mathbf1_K\), where \(K\) is the prime support of \(k\). The Monsky system, in order \((a+b,b)\), gives \(A b=(A+D_2)a\) and \(D_{-1}b=Aa\), in the notation of [Zhang, (2.4)–(2.5)](https://zhangshenxing.github.io/publications/Zhang2025.pdf). The primes of \(J\) are disjoint from \(K\); at each of them \(1\pm e\) is a local square because \(v_q(e)>0\). Thus the off-diagonal \(J,K\) block has zero row sums on \(J\), the \(J,J\) block is \(A_J\), and \((Aa)_J=(D_2a)_J=0\). The equation at \(7\) also fixes \(b_7=0\). Hence for **each** choice of \(b_K\), there is at most one possible \(b_J\). The unknown interaction with \(K\) remains, but there is no further uncontrolled selected-prime block.

If \(k=p\) is prime, it is \(1\bmod8\), all the cross symbols are trivial by reciprocity, and the preceding system leaves only \((1,j,j),(1,p,p)\) and their products with \(\Lambda'=(p,p,1)\). This applies without deciding rank.

## Arithmetic conditions alone still do not guarantee a one-pole witness

The following example has the exact selected-prime squareclass shape, Gaussian rays, and pairwise separated odd point orders used in the affine comparison. It is not asserted to be an actual scalar of that construction: the six primes listed here do not even form the two common-center progressions required by its affine forms.

Take the six primes and their Gaussian generators \(\pi=a+bi\), and the two reduction orders of the pinned \(R\), as follows. In each row the first order is at the smaller positive root of \(2\) modulo the prime.
\[
\begin{array}{r|r|r|r|r}
 q&a&b&\operatorname{ord}_1(R)&\operatorname{ord}_2(R)\\\hline
 144497&281&-256&173&7253\\
 1600721&-55&-1264&25013&400153\\
 1876241&-1175&-704&468473&29353\\
 4839761&2185&-256&75553&1211033\\
 7793873&2633&-928&121697&389957\\
 11888369&-1063&-3280&2971561&185789
\end{array}
\]
The two rays are \(\pi\equiv9\bmod16\) and \(\pi\equiv1+3i\bmod7\). The twelve orders are odd and pairwise coprime, avoid \(3,5,7,11,193,431\), and avoid all six selected primes. The mutual selected-prime Legendre symbols are \(+1\). These checks concern the point-order and ray conditions, not equality of the full Frobenius conjugacy classes in a chosen auxiliary field.

Set
\[
\begin{split}
 j&=1362262030542930176889714284196388745383,\\
 B&=8748948855073592000015829,\qquad V=36908834044750691295,\\
 e&=16j/B^2 .
\end{split}
\]
Here \(j=7\prod q\), \(2B+j-V^2=16\), and \(k_\pm=B^2\pm16j\) are the primes
\[
 p_-=76544106046897323824869827175082491228394030631113,\quad
 p_+=76544106090489708802243592835553348322678470483369 .
\]
Thus \(e\) is prepared, with valuation one at each prime of \(J\), and both complementary classes are prime. The [exact certificate](six_prime_check.py) checks primality by trial division and Pocklington certificates and verifies all reduction and symbol calculations below.

For either complement \(p\), write \(U^2-jV_0^2=p\), using \((U,V_0)=(B,4)\) for \(p_-\) and \((B+j,V)\) for \(p_+\). Use the tangents in the [Cassels certificate](cassels_counterexample.md), now with \(7\) replaced by \(j\) and \(T=1\) in the norm identity. At \(\Lambda_j=(1,j,j)\), take \(t=0,u_3=1,u_2=-1,u_1\equiv-U/V_0\bmod p\) as in that proof. The pairing with \(\Lambda'\) is \((U/p)=-1\). At \(\Lambda_p=(1,p,p)\) the second tangent is \(-jV_0t+Uu_3-u_1\). Use \(t=1,u_1=0,u_3=z,u_2=w\), with \(z^2=j,w^2=2j\) at \(p\). The local pairing is the Legendre symbol of \((w-z)(Uz-jV_0)\), and the certificate gives \(-1\) for both primes. At \(2\), the reals and the primes of \(J\), \(p\) is a local square. Away from \(2jp\) the unimodular tangent argument in the linked certificate gives even tangent orders and trivial symbols. Thus both \(\Lambda_j\) and \(\Lambda_p\) pair nontrivially with \(\Lambda'\); multiplying either by \(\Lambda'\) does not change the result. No normalized full Selmer candidate with the desired \(x\)-class comes from a rational point. Both frozen pole choices fail.

The block lemma is valid for actual packets, but the numerical example only shows that the squareclass shape and point-order tests themselves do not establish the needed global point. It gives no claim about rational solvability for the scalars actually produced by the affine construction.
