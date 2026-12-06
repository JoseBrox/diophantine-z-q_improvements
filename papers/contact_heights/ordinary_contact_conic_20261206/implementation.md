# A four-list, twenty-contact comparison subsystem

Four projectively transformed copies of the five modular sections share one conic and one normalized contact weight. The conic alone uses two rational witnesses in unrestricted degree. Its quadratic circuit takes seven rational coordinates in addition to the slope. Materializing the contact weight takes one more coordinate. Retaining an externally prescribed slope as well as its reciprocal midpoint chart takes a ninth coordinate. These counts concern one comparison slope.

## Fixed matrices and conic

Write \(D=13213266721\), \(L=576y-115537\), \(L_0=-101509\). Take \(z(t)=(L_0t+1,t)\) and define binary forms

\[
 G(U,V)=210(DV^2-U^2)/192^2,\qquad
 F(U,V)=V\prod_{c\in C}(U-cV),
\]

where \(C=(-115537,-114961,1267439,-121711)\), in the order of the sections \(0,1,2401,-343/32\). At these four sections and infinity, the squareclasses of \(G\) are respectively \(-105,-70,-42,-30,-210\). The [common conic proof](common_conic.md) gives the square factors. For \(j=0,1,2,3\) let

\[
 a_j=1+Dj^2,\quad b_j=2j,\qquad
 M_j=\begin{pmatrix}a_j&Db_j\\b_j&a_j\end{pmatrix},\qquad
 G_t=G(z(t)),\quad B(t)=\prod_{j=0}^{3}F(M_jz(t)).
\]

The determinants \((1-Dj^2)^2\) are nonzero squares, and \(G(M_j z)=\det(M_j)G(z)\). The twenty factors of \(B(t)\) are nonconstant linears with distinct rational roots. Their total diameter is less than \(1/10000\). The exact checker obtains each root by solving its linear equation and evaluates its labelled squareclass there. The four modular coordinates \(y_j=(115537+(M_jz)_1/(M_jz)_2)/576\) are fractional-linear in \(t\). Thus each has height \(h(t)+O(1)\), and the disjoint labelled radicals give the fourth-root aggregate bound from the common conic.

Impose \(X^2-G_tY^2=B(t)\). At either root of \(G_t\) write \(\theta=\pm\sqrt D\), \(t_0=1/(\theta-L_0)\), so \(z(t_0)=t_0(\theta,1)\). The eigenvalue of \(M_j\) there is \((1+j\theta)^2\). Consequently

\[
 B(t_0)=\left[t_0^{10} F(\theta,1)^2\prod_{j=0}^3(1+j\theta)^5\right]^2\ne0.
\]

This identity holds in the residue field of the irreducible quadratic \(G_t\). The four-list construction needs no extra contact position. At infinity \(G_t/t^2\to210(D-L_0^2)/192^2=(210\cdot3722/192)^2\).

## Soundness and canonical witnesses

Fix a finite set \(\Gamma\) containing the modular exceptions and 2, all bad coefficient, matrix, leading-coefficient and distinct-position primes, and all primes needed for the quadratic-root square identity and its nonvanishing after reduction. These are finite sets from the displayed rational and quadratic-field constants. At a good prime with \(t\) integral, any vanishing linear contact singles out one root of \(B\). The other factors are units and \(G_t\) has the designated squareclass. If the contact order is odd, solubility of the conic forces that class to be a square modulo the prime, by the odd-prime Hilbert symbol formula. A reduced denominator prime of \(t\) meets no labelled section since the twenty positions are finite with good reduction. This argument applies to arbitrary rational zeros outside the finite degenerate slope values, whose heights are bounded.

For canonical witnesses take \(t=\lambda+s\) with fixed rational shift \(s\). On several slopes require the shifted lists to be pairwise distinct and add their fixed differences to the finite preparation. Choose \(D_0>0\) clearing all positions and shifts after multiplication by \(D_0^2\). The [simultaneous supplier](../../elliptic_divisibility/norm31_carrier_20261206/prime_supplier.md) gives \(\lambda=u/(D_0w)^2\) with arbitrarily deep prescribed divisibility of \(w\). At every chosen position \(t_i\), the numerator \((D_0w)^2(t-t_i)\) is its selected prime, distinct from the fixed exceptional primes. If a prime divides \(w\) it cannot divide \(u\) since otherwise it divides every selected prime. Include the primes of \(D_0\) in the fixed preparation.

At every fixed finite prime \(t\) is as close to infinity as needed, so \(G_t/t^2\) is a square by the preceding nonzero square limit. The same holds for all sufficiently large positive real \(t\). At a good nonintegral place that square limit holds modulo the odd prime. At a good integral place meeting a root of \(G_t\), the quadratic-field identity above makes \(B(t)\) a nonzero square in the residue field, hence a local square. At a selected prime the twist class is square by construction. Everywhere else the two coefficients are units at an odd prime and their Hilbert symbol is trivial. Hasse–Minkowski gives a rational point of the homogeneous conic. If \(G_t\) is nonsquare every nonzero rational point is affine after scaling. For nonzero square \(G_t\) one can solve the split norm equation directly. All witnesses can therefore be chosen after the simultaneous primes.

## Midpoint contact weight

Denote the twenty positions by \(t_i\), let \(m=\sum t_i/20\), and write \(b=\operatorname{lc}(B)\). Direct rational calculation gives \(m\notin\{t_i\}\). The normalized weight is

\[
 R(t)=\frac{B(t)}{b(t-m)^{20}}=\prod_i\frac{t-t_i}{t-m}.
\]

Outside the fixed midpoint-difference primes, each labelled contact is a simple zero of the weight as a function of slope, with the same valuation on specialization. The only pole occurs at the midpoint with order twenty. On canonical preparations the complete numerator is the product of the twenty selected prime values divided by \((D_0w)^{40}\). Away from selected primes its valuation is even, and the midpoint divisor has even order. For real \(t>\max_i t_i\) the factors are positive and have arithmetic mean one, hence \(0<R(t)<1\). Put \(w_0=1/(t-m)\) and \(c=\sum_i(t_i-m)^2/2>0\). The exact polynomial \(R=\prod_i(1+(m-t_i)w_0)\) has first three coefficients \(1,0,-c\). For any fixed shifts \(s,s'\), this gives

\[
 1/R(\lambda+s)-1\sim c\lambda^{-2},\qquad
 \frac{1/R(\lambda+s)-1}{1/R(\lambda+s')-1}\longrightarrow1
\]

at every fixed completion and at real infinity as \(\lambda\) tends to infinity there. This supplies the common leading term, parity and contact factorization used in the [canonical two-slope weight preparation](../../../computation/projective_contacts_20261126/README.md). Any new shared comparison gate must still prove its synchronized comparison and extraction for arbitrary zeros on the replacement carrier, as well as its global arithmetic realization.

## Quadratic circuit

For a degree-twenty polynomial \(P(T)\) of leading coefficient \(l\ne0\), compare coefficients downward to obtain the unique monic degree-ten \(Q\) with \(P=lQ^2+H\), \(\deg H\le9\). Every exponent from zero to ten is a sum of two elements of \(\{0,1,2,4,5\}\). Thus \(Q\) and \(H\) are quadratic expressions in \(1,T,T^2,T^4,T^5\). Store the three displayed nontrivial powers and \(Q\), using the four quadratic equations for \(T^2,T^4=(T^2)^2,T^5=T\cdot T^4\), and \(Q\). For a quadratic \(g=g_0+g_1T+g_2T^2\), storing \(W=TV\) makes \(gV^2=g_0V^2+g_1VW+g_2W^2\).

For the original slope \(T=t\), use \(P=B\), \(g=G_t\). The seven coordinates are the four polynomial registers and \(U,V,W\). The six rows are those four defining rows, \(W=TV\), and the norm equation \(U^2-g_0V^2-g_1VW-g_2W^2=lQ^2+H\). The stored powers and square-root polynomial are pinned for every rational \(T\), so the converse requires no division. The uncentred fixture's cleared row coefficients have at most 12104 bits.

To realize the normalized weight, use \(T=w_0\), \(P(T)=R(m+1/T)\), \(g(T)=T^2G_{m+1/T}\). The second is quadratic. The first has degree exactly twenty since \(m\) is not a root. Multiplying the original conic by \(T^{20}\) scales its two witnesses by \(T^{10}\) and \(T^9\); the new right side is \(bP(T)\). Materialize \(R=lQ^2+H\) by one additional coordinate and quadratic row, and use \(bR\) in the conic. If the original \(t\) is retained, add the inverse row \((t-m)T=1\) and one coordinate. The finite midpoint slope is excluded on this chart. If a downstream gate asks for \(1/(1/R-1)\), its additional equation is \((1-R)Z=R\) on the corresponding chart. The gate's own registers and comparisons are outside this census. The [standard-library checker](check_implementation.py) verifies every section, discriminant square identity, midpoint expansion and polynomial decomposition over exact rationals.
