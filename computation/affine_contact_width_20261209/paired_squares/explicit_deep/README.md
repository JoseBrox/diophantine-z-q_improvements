# An explicit family of deeply prepared everywhere-locally-soluble fibers

For every positive integer $j$ the formulas below give $b_j\in7\mathbf Q^{\times2}$ with $0<b_j<1/4$ and square reduced denominator. The two equations

$$
Y^2=1+b_j(s^2-1),\qquad Z^2=1+b_j(s^2-4)
$$

have solutions over every completion of $\mathbf Q$ and no rational solution. The numbers $b_j$ decrease to zero. At each prime $p\le37$ their valuations increase by exactly four at every step. This construction is unconditional. Its conclusion concerns the scalar preparations of the paired-square test. It does not assert that any $b_j$ is a scalar produced by a chosen canonical integer witness.

## Formulas

Use the prime $\ell=3{,}818{,}929$ and $\rho=609{,}954$. Modulo $\ell$, $\rho^2=7$ and $\rho$ is a nonsquare. Every prime at most 37 is a nonzero square modulo $\ell$, and $\ell\equiv1\bmod8$. Write $P=\prod_{p\le37}p=7{,}420{,}738{,}134{,}810$. The small norm identity

$$
1{,}419{,}427^2-\ell\cdot2{,}881^2=-4P
$$

gives $\alpha=(1{,}419{,}427+2{,}881\sqrt\ell)/2$ and $\theta=\alpha^2$, with $\operatorname{Nm}\theta=P^2$. Define integer sequences by

$$
2\theta^j=m_j+z_j\sqrt\ell,\qquad L_j=2P^j .
$$

Thus $m_j^2-\ell z_j^2=L_j^2$. For the fixed integer data use

$$
n=35{,}737,\qquad k=3{,}132,\qquad
d=7k^2,\quad a=n^2-d,\quad h=4n^2-d,\quad C=4anh .
$$

Then put

$$
J_j=d^2kL_j^2,\qquad N_j=d^2nL_j^2+C m_j^2,\qquad b_j=7(J_j/N_j)^2.
$$

In particular the first scalar, in factored squareclass form with reduced $J_1/N_1$, is

$$
b_1=7\left(
\frac{15638522382360889879731464290759844597222400}
{1189476080264345047531522213663213701574266220873}
\right)^2 .
$$

The [standard-library checker](check.py) certifies the factorization and primality data by trial division and Euler's criterion. It checks both coordinates of the quadratic-field identity below, the reduced first scalar, and the valuation formulas for the first twenty indices using exact integers.

## All-index preparation

At each $p\mid P$, the quadratic field splits: for odd $p$ this follows by reciprocity from $\ell\equiv1\bmod4$, and at two from $\ell\equiv1\bmod8$. The two integral local values of $\alpha$ differ by the unit $2881\sqrt\ell$ and their product is $-P$. Exactly one is a unit. Consequently their even powers have unit sum $m_j$ for every $j$.

For each $p\mid P$, the fixed integer inequality
$v_p(d^2 n L_1^2)>v_p(C)$ holds. The first term of $N_j$ has valuation at least as large as at $j=1$, while its second term has valuation $v_p(C)$. It follows that $v_p(N_j)=v_p(C)$ for every $j$. Since $P$ is squarefree, this gives

$$
v_p(b_j)=v_p(b_1)+4(j-1).
$$

| $p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $v_p(b_1)$ | 20 | 34 | 4 | 9 | 4 | 2 | 4 | 4 | 4 | 14 | 4 | 4 |

Every negative valuation of $b_j$ is even, since its only odd squareclass prime is seven and its valuation there is positive. Its dyadic unit squareclass is seven. Over the reals $u=\theta/P>1$ and $m_j/L_j=(u^j+u^{-j})/2$. This increases strictly to infinity, and $N_j/J_j=n/k+[C/(d^2k)](m_j/L_j)^2$. Thus $b_j$ decreases to zero. In fact $n/k>2\sqrt7$ already gives $b_j<1/4$.

## Controlling all prime divisors of the first discriminant

Suppress the index $j$ and write $A=N^2-7J^2$. The following properties hold:

1. $\ell\nmid J$ and $N\equiv 2\rho J\bmod\ell$. This uses $m^2\equiv L^2\bmod\ell$ and the directly verified congruence $nd^2+C\equiv 2\rho k d^2\bmod\ell$. In particular $A\equiv21J^2\ne0\bmod\ell$.
2. Every prime divisor of $2\cdot3\cdot7\cdot J\cdot A$ is a nonzero square modulo $\ell$.

To prove the second assertion, all divisors of $2\cdot3\cdot7\cdot J$ are among the primes at most 37. The constant $a=1{,}208{,}467{,}201$ is a prime which is a square modulo $\ell$. Moreover

$$
H=h^2-4dn^2=2^4\cdot2819\cdot13219\cdot42013121621 ,
$$

and all its prime divisors are squares modulo $\ell$ as well. If a prime $p\mid A$ were a nonsquare modulo $\ell$, it would be odd, outside all these lists, and distinct from $\ell$. Then $J$ is a unit modulo $p$ and $e=-N/J$ satisfies $e^2=7$ in $\mathbf F_p$.

Write $M=hm$, $V=-2knm$. Direct expansion, using $m^2-\ell z^2=L^2$, gives the integer identity

$$
N+J\sqrt7=(n+k\sqrt7)\big((M+V\sqrt7)^2-d^2\ell z^2\big).
$$

Indeed the imaginary coefficient is $k[(h^2+4dn^2-4n^2h)m^2-d^2\ell z^2]=kd^2L^2$. For the real coefficient, the excess over $nd^2L^2$ is $4anhm^2$. Modulo $p$, send $\sqrt7$ to $e$. The left side vanishes and $n+ke$ is a unit, since its conjugate product is $a$. Quadratic reciprocity gives $(\ell/p)=-1$. Thus $(M+Ve)^2=d^2\ell z^2$ forces $z=0$ and $M+Ve=0$ modulo $p$. As $L$ is a unit, $m$ is a unit. Therefore $h-2kne=0$, so $p\mid h^2-28k^2n^2=H$, a contradiction.

## Global obstruction

The general [all-finite-place construction and its tangent-product criterion](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/main/computation/affine_contact_width_20261209/paired_squares/all_depths.md) use the same prime support. The argument here is included to track the common factors of the explicit $J,N$.

A rational affine solution gives primitive projective integer coordinates $(x,y,z,t)$ on

$$
y^2=7x^2+A t^2,\qquad z^2=7x^2+(N^2-28J^2)t^2
$$

by starting with $(x,y,z,t)=(Js,NY,NZ,1)$. A rational point at $t=0$ would require seven to be a rational square. At any primitive solution, the primitive triples $(x,y,t)$ and $(y,z,t)$ over $\mathbf Z_p$ are available respectively for $p\nmid 2\cdot7\cdot A$ and $p\nmid2\cdot3\cdot7\cdot J$: in the first case $p\mid x,y,t$ implies $p\mid z$, and in the second $p\mid y,z,t$ implies $p\mid x$.

On the smooth conic $y^2=7x^2+A t^2$ at a prime $p\nmid 2\cdot7\cdot A$, the integral tangent form

$$
D_1=Ny-7Jx-A t
$$

at the integral point $(J,N,1)$ has even valuation when nonzero on the primitive solution. Indeed the hyperplane section of the smooth conic model over $\mathbf Z_p$ is twice that point's section. Its generic divisor is the double tangent point, and it has no vertical component because its nonzero reduction is a line and the smooth special conic is geometrically integral. Evaluation on the primitive triple gives twice the intersection multiplicity. Likewise $D_2=y+z$ is tangent at $(1,-1,0)$ on the smooth conic $y^2-z^2=21J^2 t^2$ for $p\nmid2\cdot3\cdot7\cdot J$, so its valuation is even there. The same even-valuation reasoning holds for all choices of signs of the projective coordinates.

Reduce the primitive point modulo $\ell$. Flip signs so that $z=\rho x$ since $N^2-28J^2=0\bmod\ell$. Arrange that $u=y+z$ is nonzero: if $t\ne0$ this follows from $u(y-z)=21J^2t^2$, and if $t=0$ then $y,z$ are nonzero and their signs may be matched. The signs of $x,z$ can be flipped together. Finally choose the sign of $t$ so that $u-3\rho Jt\ne0$. At this reduction,

$$
D_1D_2=\frac{J\rho}{2}(u-3\rho Jt)^2 .
$$

This follows from $2y-z=(u+3(y-z))/2$ and $(y-z)u=3(\rho Jt)^2$. The right side is a nonsquare because all prime divisors of the positive integer $2J$ are squares modulo $\ell$ whereas $\rho$ is a nonsquare. Both integral factors are consequently nonzero units at $\ell$. Away from $2\cdot3\cdot7\cdot J\cdot A$, their valuations are even. As every prime dividing this integer is a square modulo $\ell$, and $-1$ is also a square, the integer $D_1D_2$ must be a square modulo $\ell$. This contradiction excludes a rational point.

## Points over every completion

At the real place and primes at most 37 take $s=0$, using positivity, the odd-prime congruences to one, and dyadic depth at least three. At $p>37$ write $b=7(J'/N')^2$ with $J',N'$ coprime. If $p\mid J'$ the same unit argument works. Otherwise consider the two equations with scaled ordinates $N'Y,N'Z$. If $p\nmid N'$ and $b\equiv1$ or $1/4\bmod p$, then $b$ is a square in $\mathbf Q_p$ and a sufficiently large negative valuation of $s$ gives both roots. In all other cases, including $p\mid N'$, the two branch quadratics $N'^2+7J'^2(s^2-1)$ and $N'^2+7J'^2(s^2-4)$ have four distinct simple zeros over $\overline{\mathbf F}_p$. The smooth projective biquadratic cover has genus one by Riemann–Hurwitz. Hasse's bound $p+1-2\sqrt p>20$ provides a point away from the four branch positions and infinity, which together have at most 20 geometric preimages. At this point both ordinates are nonzero, and the two corresponding Jacobian columns give a nonsingular lift. This proves local solubility for every $j$.
