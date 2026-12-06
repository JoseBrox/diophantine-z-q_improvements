# One conic for five ordinary contact primes

For the five labelled points of the discriminant-210 Shimura quotient, one rational conic enforces splitting at every good prime of odd contact. It uses two rational witnesses. A sixth residue lies at infinity in the preparation coordinate, so the simultaneous supplier needs only the five original prime values per list. Three translated copies give a height estimate of exponent one third in a single radical, so first-order discrepancy divisibility suffices in the numerical height argument below.

A [common conic](common_conic.md) enforces the conditions across arbitrarily many disjoint copies with the same two rational witnesses. For four copies it controls twenty labelled positions at once. The [complete point-based construction](complete_source.md) combines this estimate with a first-order gate, scalar and elliptic trace. The construction below gives the simpler single-list derivation and the height calculation.

## The conic and its residues

Use the normalized modular coordinate $y$ and set
$$
 A=(y-2401)/5145,\qquad
 B=-\tfrac{210}{32}y(y-1)(32y+343)(y+2744).
$$
Away from its six special points impose
$$
                    U^2-A V^2=B,\qquad U,V\in\mathbb Q .
$$
The following table gives the squareclass in the residue field of each section. At a simple zero of $B$ it is $A$, at the simple zero of $A$ it is $B$, and at infinity it is the leading coefficient of $B$. Here $A$ has a simple pole at infinity and $B$ a pole of order four.

| $y$ | Reason | Squareclass |
|---:|---|---:|
| $0$ | $A=-105/225$ | $-105$ |
| $1$ | $A=-70(4/49)^2$ | $-70$ |
| $-343/32$ | $A=-30/64$ | $-30$ |
| $2401$ | $B=-42(18907875)^2$ | $-42$ |
| $\infty$ | leading coefficient $-210$ | $-210$ |
| $-2744$ | $A=-1$ | $-1$ |

Let $\Gamma$ contain the modular exceptional set, 2, the coefficient denominators and the primes at which these sections collide or their displayed square factors cease to be units. For $p\notin\Gamma$ the odd-prime Hilbert symbol of $(A,B)$ at an intersection of depth $e$ is the Legendre symbol of the indicated residue raised to $e$. This follows from the unit formula for the Hilbert symbol. At infinity replace $B$ by $B/y^4$, a unit congruent to $-210$. Elsewhere both valuations are zero. Any rational solution of the conic gives trivial Hilbert symbols everywhere. Thus each odd contact at a labelled section $b_m$ forces $(-m/p)=1$, including when $y$ has negative valuation. This implication holds for every rational witness. [Hilbert symbol and Hasse–Minkowski theorem](https://www-users.cse.umn.edu/~garrett/students/reu/hasse_minkowski.pdf)

Let $M$ be the odd-contact radical of the original five sections outside $\Gamma$. In the non-CM branch of the [split-contact proof](../split_contact_specialization_20261206/README.md), the only use of its special quadratic input is the implication $(-m/p)=1$ at each variable prime. The same proof now twists away one inertia eigencharacter at every prime of $M$. At the finitely many extra primes of $\Gamma$ retain the original conductor exponent. The primitive level is $O_\Gamma(M)$, the quadratic twists at conductor-one primes give the same multiplicity, and the enlarged isogeny field still has degree polynomial in $2M$. The modular Jacobian bound gives $h(y)\ll_\Gamma M\log(2M)$. The original linear CM bound gives this estimate in the CM case as well. This retains the normalized geometric and modular hypotheses of the cited proof.

## Rational witnesses for the prepared prime patterns

Write $b_*=-2744$, $c=1/B'(b_*)>0$, and choose the slope coordinate by $y=b_*+c/t$. Here the derivative is of the polynomial $B$ in the first section. The five labelled positions in $t$ are 0 and $c/(b-b_*)$ for the four finite original branch values $b$. They are distinct and lie in $[0,1)$. The sixth section $b_*$ is at infinity. In this chart
$$
 A=-1+c/(5145t),\qquad B=P_3(t)/t^4,
$$
where $P_3(t)$ is a monic cubic, since $cB'(b_*)=1$. In particular $tB$ tends to one as $1/t$ tends to zero at any fixed place.

Take finitely many arguments $t=\lambda+s$ such that their designated positions in the common slope are distinct. After the rational shifts are fixed, choose an integer $D>0$ with $D^2(s-\gamma)$ integral at every position. With $\lambda=u/(Dw)^2$, the five numbers $(Dw)^2(t-\gamma)$ in each list have the form $u+c_\gamma w^2$. The [transported Gaussian prime supplier](../../elliptic_divisibility/norm31_carrier_20261206/prime_supplier.md) supplies distinct prime values splitting all five prescribed quadratic fields, with $w$ arbitrarily divisible at the fixed places, $u$ a unit there, and $\lambda$ large and positive. The argument retains that theorem's analytic inputs and order of choices.

At each designated prime its own section has depth one and its residue is a square, so the local Hilbert symbol is trivial. At any exterior prime away from the five designated primes, finite integral $t$ gives no contact. If $v_p(t)<0$, this valuation is even because the denominator of the slope is a square and the fixed denominators have been excepted. The sixth section then has even depth and trivial symbol. At a fixed odd prime, take $w$ sufficiently divisible. Then $A$ is in the squareclass of $-1$ and $v_p(B)=-v_p(t)$ is even. A quadratic algebra with parameter $-1$ at an odd prime is split or unramified, and its norm group contains every element of even valuation. At 2, every selected prime is 1 modulo 8, so the fixed deep preparation implies $u\equiv1\pmod8$. The rational numbers $t$ and $\lambda$ have the same dyadic squareclass, which is trivial, and $tB$ is arbitrarily close to one. Hence $B$ is a dyadic square. At the real place $B>0$ for large positive $t$. Thus the conic is everywhere locally soluble. Hasse–Minkowski applied to $U^2-AV^2-BW^2=0$ now gives rational affine witnesses. If $A$ is nonsquare in $\mathbb Q$ then $W=0$ is impossible for a nonzero isotropic vector. If $A$ is a rational square the norm equation splits and affine witnesses exist directly. All these witnesses can be chosen after the prime supplier runs. [Hasse–Minkowski theorem](https://www-users.cse.umn.edu/~garrett/students/reu/hasse_minkowski.pdf)

## Consequence for the required comparison precision

Take $k$ translates, for example $y_j=b_*+c/(t-j)$ for $0\le j<k$, each with its two conic witnesses. Omit the fixed primes in the pairwise differences of all translated positions. At each remaining prime the labelled radicals $M_j$ are disjoint because the reductions of their positions are distinct, and denominator primes of $t$ can meet only the unlabelled sixth section. Put $M=\prod_j M_j$. Each inverse fractional-linear map has fixed coefficients, so $h(t)\le h(y_j)+O_k(1)$. Choosing a factor with $M_j\le M^{1/k}$ gives
$$
                  h(t)\ll_k M^{1/k}\log(2M).
$$
At a finite exceptional input $t$ where a displayed map or conic degenerates its height is bounded in terms of $k$. These values can instead be excluded on a guarded chart. For fixed rational shifts in several lists the preceding completeness proof applies whenever their combined positions are distinct. Any prime dividing a difference that depends on a later witness may enter its preparation for completeness. The uniform soundness estimate uses only the differences between positions within one translated group, which are fixed independently of such shifts.

In particular take $k=3$. If an ordinary comparison supplies just $M\mid a\Delta$ for a nonzero integer discrepancy with $|a\Delta|\le14B_0^5$, then $h(t)\ll B_0^{5/3}\log(2B_0)=o(B_0^2)$. This applies to each slope in a fixed-size aggregate. It contradicts a lower bound $B_0^2\ll \sum h(t)+o(B_0^2)$ for sufficiently large $B_0$. If the ordinary input error $J=|\operatorname{num}(\beta-n)|$ is nonzero with $M\mid J$ and $J\ll B_0\exp(h(\beta))$, use $M^{1/3}\log(2M)\ll M^{1/2}$ to obtain $\log B_0\le h(\beta)/3+O(1)$ from the same aggregate. Thus the existing Lucas lower bound still excludes a nonzero input error when $h(\beta)=o(|a|\log |a|)$.

This reduces the precision required of a new ordinary comparison to the first power of each prime. A quartic construction must still compile the conics and their contact gates, prove first-order extraction with the new elliptic reference at all rational zeros, and count the complete system. No improved quartic variable count follows from this subsystem alone.

## Cost of the conic in ordinary quadratic equations

On the nonzero chart write $s=t-j$, $h=c/5145$ and
$$
 P_3(s)=-\tfrac{210c}{32}(b_*s+c)((b_*-1)s+c)((32b_*+343)s+32c).
$$
Set $U'=s^2U$, $V'=sV$, and introduce $W=sV'$. The conic is equivalent in both directions to
$$
       W=sV',\qquad U'^2+W^2-hWV'=P_3(s).
$$
With a shared coordinate $S=t^2$, every cubic in $s=t-j$ is quadratic in $S,t$ using $t^3=St$. Thus each conic costs three rational coordinates and two quadratic rows once the square is stored. The residuals can be cleared of fixed integer denominators. In general $k$ disjoint lists with precision $q$ and $M^q\mid a\Delta$ suffice for the nonzero-discrepancy height argument whenever $kq>5/2$. In particular two lists allow precision two, while three allow precision one. [Exact residue and chart checks](check.py)
