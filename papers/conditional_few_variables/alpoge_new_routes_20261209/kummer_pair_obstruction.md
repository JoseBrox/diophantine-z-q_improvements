# Why the five-coordinate Kummer pair does not replace the elliptic carrier

## Result and scope

Put $K=\mathbf Q(\rho)$, $\rho^2=2$, $d=3-\rho$, and

\[
 E:\quad Y^2=f(x)=x^3-d^2x.
\]

The natural quadratic Kummer block

\[
 r_e^2=(x-e)(y-e),\qquad e\in\{0,d,-d\},                 \tag{1}
\]

uses five coordinates **over $K$**: $x,y,r_0,r_d,r_{-d}$.
It does not replace a pair of rational points on the fixed elliptic curve.
There are off-diagonal solutions of (1) with square nonzero abscissas,
with the displayed branch and secant denominators nonzero, for which neither
abscissa lifts to $E(K)$. The explicit family below proves this by an
elementary norm obstruction. In the other direction, the untwisted block
(1) excludes the original canonical witnesses for every odd integer
input.

This is a counterexample to this particular proposed carrier replacement.
It is **not** a false input for the complete detector, a lower bound for
quartic definitions, or a new variable-count record. Five $K$-coordinates
are ten ordinary rational coordinates before any further sharing. The
square-abscissa roots used below are rational functions of the exhibited
family; requiring square abscissas in a general circuit still requires
their roots or another justified encoding. No automatic one-coordinate
saving over $\mathbf Q$ is asserted.

## 1. What the block actually represents

On the open set $f(x)f(y)\ne0$, multiplication of (1) gives

\[
 (r_0r_dr_{-d})^2=f(x)f(y).
\]

Thus $f(y)/f(x)$ is a square in $K$, but neither factor is forced to
be a square. More explicitly, on the varying quadratic twist

\[
 E^{(a)}:\quad aY^2=f(X),\qquad a=f(x),
\]

the two points

\[
 (x,1),\qquad
 \left(y,\frac{r_0r_dr_{-d}}{f(x)}\right)
\]

are $K$-rational. Descent to the original $E$ additionally requires
the squareclass of $f(x)$ to be trivial. Keeping a separate point on
$E(K)$ supplies no such equation for this pair.

An actual translation compatibility can detect the missing squareclass:
if $R=(a,b)\in E(K)$, $b\ne0$, $x\ne a$, and
$P=(x,\sqrt{f(x)})$, then

\[
 x(P-R)=\frac{f(x)+b^2+2b\sqrt{f(x)}}{(x-a)^2}-x-a.
\]

Hence $x(P-R)\in K$ if and only if $f(x)\in K^{\times2}$.
This observation identifies a possible additional compatibility; it does
not implement that compatibility quadratically with no new registers.

## 2. An off-diagonal family with both abscissas square

Treat $x,d$ first as indeterminates. Define

\[
\begin{aligned}
 \psi&=3x^4-6d^2x^2-d^4,\\
 T_0&=x^4+6d^2x^2-3d^4,\\
 T_d&=x^4-4dx^3-6d^2x^2-4d^3x+d^4,\\
 T_{-d}&=x^4+4dx^3-6d^2x^2+4d^3x+d^4.
\end{aligned}
\]

The exact polynomial identities

\[
 xT_0^2-e\psi^2=(x-e)T_e^2,
 \qquad e\in\{0,d,-d\},                                    \tag{2}
\]

give solutions of (1) by setting

\[
 y=x(T_0/\psi)^2,\qquad
 r_e=(x-e)T_e/\psi.                                         \tag{3}
\]

These are the abscissas of a point and its triple on a common twist;
the identities (2), rather than that interpretation, suffice to check
the construction.

Now take $x=n^2$, where $n\ge3$ is an integer, and specialize
$d=3-\rho$. Both abscissas in (3) are squares whenever the displayed
denominators are nonzero: $x=n^2$ and
$y=(nT_0/\psi)^2$. However

\[
 N_{K/\mathbf Q}(f(n^2))
   =n^4\bigl((n^4-11)^2-72\bigr).                           \tag{4}
\]

The factor in parentheses is strictly between consecutive integer
squares, since

\[
\begin{aligned}
 \bigl((n^4-11)^2-72\bigr)-(n^4-12)^2
     &=2n^4-95>0,\\
 (n^4-11)^2-\bigl((n^4-11)^2-72\bigr)&=72>0.
\end{aligned}
\]

It is positive and is not a rational square. Since $n^4$ is a square,
(4) is not a rational square either. The norm of a square in $K$
would be a rational square, so $f(n^2)\notin K^{\times2}$.
The same is true of $f(y)$, by Section 1.

The polynomial denominator and guard expressions in (3) are not
identically zero, as the next fixture shows. Consequently all but
finitely many integers $n\ge3$ give off-diagonal nonbranch solutions
of (1) having these nontrivial squareclasses. The norm obstruction
itself holds for **every** integer $n\ge3$.

## 3. Exact nondegenerate fixture

At $n=3$, $x=9$, one has

\[
\begin{aligned}
 \psi&=14144+3048\rho,& T_0&=11328-2520\rho,\\
 T_d&=-8960+6744\rho,& T_{-d}&=11776-1176\rho.
\end{aligned}
\]

All four values are nonzero. Also

\[
 T_0-\psi=-2816-5568\rho\ne0,\qquad
 T_0+\psi=25472+528\rho\ne0,
\]

so $x\ne y$. Since $x\ne0,\pm d$, equations (2) show that
$y\ne0,\pm d$ and every $r_e\ne0$. Thus the complete guard
list for this test,

\[
 \psi\,xy(x-y)\prod_{e=0,d,-d}(x-e)(y-e)r_e\ne0,             \tag{5}
\]

is satisfied. The square roots of $x,y$ are the nonzero elements
$3,3T_0/\psi\in K$. In both real embeddings $f(x)>0$, and
$f(y)>0$ follows from their square ratio; this is not merely a
failure caused by a negative real ordinate square. The checker also
verifies $x,y\ne1+\rho$, the fixed reference abscissa, so the
elementary fixed-reference secant denominators are nonzero.

Nevertheless $f(9)=630+54\rho$ has norm

\[
 391068=81\cdot4828,
 \qquad69^2<4828<70^2,
\]

and neither point lifts to $E(K)$. The asserted guards are exactly
those in (5), together with the stated square roots and reference
abscissa exclusions. We do not assert a lift to every row or guard of
the original elliptic receiver: that is precisely the missing descent.

## 4. The original odd-input witnesses do not lift either

For this paragraph the source is the **full-point** carrier in
[`linear_reciprocal50_20261127`, Sections 1 and 5, at commit
`4c0436948d502f0290e9f2ed1018366a61a9d905`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md).
Section 1 sets $a=1+\rho$, $b=4-2\rho$ and
$R_0=(a,ab)$; its reference is $H,H-R_0$. Section 5 uses the
canonical pair written below. This is the point block inherited by
the projective pole and the square-ratio candidates. It is not the
older square-abscissa convention with step $P=2R_0$; the odd-input
argument does not apply to a doubled step.

Thus the fixed translating point in the specified full-point carrier is

\[
 R_0=(1+\rho,2\rho)\in E(K).
\]

It lies on $E$, since $f(1+\rho)=8$. The standard two-descent
character is

\[
 \kappa(P)=[x(P)]\in K^\times/K^{\times2}
\]

away from the identity and the two-torsion point with abscissa zero;
it extends to a group homomorphism by
$\kappa(O)=1$, $\kappa((0,0))=[-d^2]$.
For the nonexceptional chords needed here this is elementary: a line
$Y=\lambda X+\nu$ intersects $E$ at three abscissas whose product
is $\nu^2$. Tangents count roots with multiplicity; a vertical
chord gives an evident square product. This proves the character
identity, with the usual exceptional values obtained by specialization.

For the canonical pair

\[
 U=[n]H,\qquad V=[n](H-R_0),\qquad U-V=[n]R_0,
\]

the nonzero point charts therefore give

\[
 [x(U)x(V)]=\kappa(U-V)=[1+\rho]^n.                         \tag{6}
\]

But $N(1+\rho)=-1$, so $1+\rho$ is not a square in $K$.
For every odd $n$, (6) makes the first row
$r_0^2=x(U)x(V)$ impossible. The source chooses nonidentity
canonical points and its nontorsion reference; these are the only
point-chart conditions used in this argument.

A fixed squareclass menu could modify (1), and another reference
generator could change (6). Neither modification is a complete new
circuit here. Its literal count, fixed-curve descent, height argument
and integer lifts would each require a new proof. In particular these
failures rule out claiming a saving from (1) alone; they do not rule
out using existing detector coordinates in a future, explicitly
proved descent compatibility.

## 5. Reproduction

Run

```sh
python papers/conditional_few_variables/alpoge_new_routes_20261209/check_kummer_pair.py
```

The checker uses only Python's standard library. It verifies (2) in
the exact polynomial ring (\mathbf Q[x,d]), the norm formula as a
polynomial identity, the consecutive-square gaps, and every listed
fixture and guard using exact arithmetic in (\mathbf Q(\sqrt2)).
The all-$n$ non-square argument and the two-descent argument are the
proofs above, not conclusions inferred from finitely many tests.
