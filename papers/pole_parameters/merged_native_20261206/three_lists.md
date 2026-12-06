# A single pole for scalar and ordinary comparisons

The [three-list receiver](../../../computation/joint_contact_pole_20261206/three_lists.md) admits a scalar squareclass as its third list. The two ordinary lists then use their original contact polynomials. The scalar primes may be $3\pmod4$, and their allowed depths include a fixed large depth at 193. The construction below proves an arithmetic common-pole interface. The separate [one-conic construction](one_conic.md) addresses the coordinate cost.

## Choosing the scalar class

Precompose the [three-label source](../../../computation/three_label_abscissa_20261206/README.md) with $B=1+X^2$, so $B\in\mathbb Z$ if and only if $X\in\mathbb Z$. Put
$$
 Y=2401+105\cdot2^{20}B^2,\quad r=Y(Y-1)(32Y+343),\quad
 \gamma=1+579r(1+2B(B-1))/32,\quad F=346\cdot193\,r .
$$
Here $346=2\cdot173$. All rational inputs give $F>0$. The denominator primes of the earlier parameter $R$ can have $\gamma-1$ a unit on integer inputs, so the class is built from $r$ itself. At each ordinary exterior scalar prime $p\mid M$ the valuation of $F$ is odd, after excluding 173 together with the parent's fixed primes. Removing one prime changes the scalar height coefficient by a fixed factor. The anchor has odd valuation at 193 for every rational input. Indeed $r\ne0\bmod193$ for 193-integral $B$, by the parent residue check, and $v_{193}(r)=6v_{193}(B)$ whenever $B$ is nonintegral there.

On integer inputs $F$ is locally square at $2,3,5,7$. At 2, $v_2(r)=5$, with $r/32\equiv5\bmod8$; $173\equiv5\bmod8$. At 3, $B$ is a unit, $(Y-1)/3\equiv1$ and $(32Y+343)/3\equiv1\pmod3$, giving even valuation and square unit for $193r$. At 5, $v_5(Y-1)=1$ if $5\nmid B$, and is 2 otherwise. Since $32Y+343=375+32(Y-1)$, its leading term is $32(Y-1)$ in both cases. Thus $193r$ has square leading unit, using $193\cdot32\equiv1\bmod 5$. At 7, $B=1+X^2$ is a unit, $v_7(Y)=1$, and the leading class of $193r$ up to a square is $-193\cdot32\equiv5\pmod7$. This is a nonsquare, and $346\equiv3\pmod7$ is a nonsquare. The multiplier is one modulo 3 and 5. The valuation at 7 is exactly 2. In particular its contribution to every reciprocal quadratic symbol at an ordinary supplier prime is even.

For comparison, the tower alone also accepts $303R/7$ on canonical inputs. It has square class locally at $2,3,5,7$. At 2 this follows from $R$ square and $303/7\equiv1\bmod8$. At 3 the unit of $(R/7)/3^5$ is 2, and the unit of $303/3$ is 2. At 5 the unit class of $R/7$ is that of $193\cdot32/(-e)\equiv2$, cancelled by $303\equiv3\pmod5$. At 7 the leading unit class of $R/7$ is $193\cdot32\equiv2$, and $303\equiv2$. The choice $F$ above avoids the extra scalar ratio conditions that this alternative would impose at the odd denominator primes of $R/7$.

## Local and global preparation

The [local residue checker](check_input.py) enumerates the full residue classes needed for the square tests at 2, 3, 5 and 7, and checks the anchor condition on all integral classes at 193. Run `python3 -B papers/pole_parameters/merged_native_20261206/check_input.py` from the repository root.

Use the tower notation $a=25/16$, $d(z)=(z-a)^3/[z(z-1)]$. The inner conic supplies $G_0=z d_0^2$, $G_1=(z-1)d_1^2$ from the two ordinary lists. Set $q=d(z)$, choose $qZ=v^2$ and $F(Z-1)=w^2$, then
$$
 S=1+(Z-1)/(1+q)^2,\qquad c=d(Z)S^2 .
$$
Use the guarded domains of the [specified three-list proof](../../../computation/three_list_specified_20261206/README.md). The same Hasse and approximation theorem applies. The inner quartic over its rational conic is irreducible because the two nonempty disjoint ordinary lists give independent squareclasses. The outer norm field is $\mathbb Q(\sqrt{-F})$. The Gaussian ray is enlarged by all primes in the support of $F$ and all fixed places, after choosing the integer input and the shifted ordinary lists. The scalar has even valuation at 7, so reciprocity gives $(F\mid p)=+1$ at each ordinary selected $p$. These primes are $1\pmod 8$ and $1$ at the other odd base primes. In particular $-F$ is locally square there. At every scalar support prime the two ordinary list weights are local squares by the same ray, or by the original large-slope boxes. The old seven-adic separation handles the cross symbols between the two ordinary lists.

At a scalar support prime $p$, both inner weights are locally square. Take $z$ close to $a$ with $z-a$ a sufficiently small nonzero square. Then $q$ is a local square and can have arbitrarily large valuation independent of the outer depth. This first-stage box satisfies the norm condition since a square is a norm. On the outer conic take $Z-1$ of any prescribed positive odd depth $h$ in the squareclass of $F$. Its other radicand $qZ$ is square because $Z\equiv1\bmod p$. Here $p$ is odd, and $p\notin\{3,5\}$, so $d(Z)$ has valuation $-h$, $S$ is a unit, and $v_p(c)=-h$. There is no condition on $(-1\mid p)$. Take $h=1$ away from the anchor and $h=2N+1$ at 193. The ordinary selected primes still have $v_p(c)=-1$ by the ordinary boxes.

At $2,3,5,7$ and at infinity the old small-square boxes are available because $F$ is a local square. At any other fixed odd place of even $F$-valuation one may use $q$ small square and $Z-1$ of sufficiently large positive **even** valuation in the class of $F$. This gives $v_p(c)$ even. At the other unselected places the original proof eliminates accidental negative odd valuations of $c$ by second-stage boxes at the divisors of $q$ and $1+q$. Its use of $-F$ being locally square when $v_p(q)>0$ is odd follows there from the soluble outer conic and the odd-prime Hilbert symbol. Thus the irreducible-quartic Châtelet theorem followed by weak approximation on the second conic produces all prescribed boxes in order. [Full Châtelet argument and references](../../../computation/joint_contact_pole_20261206/three_lists.md)

## One field product and one native chart

Let $O$ be the existing product of the three ordinary field factors, evaluated at $c$. For the scalar comparisons write $f=1/x(H)$, $Z_r=x(H)/x(Q_z)$, and $T=k x(Q_z)/x(Q_m)$. Put $C=193^N$, $\mu_0=2N+1$, and take
$$
 k=2^{26}3^4 7^2 173^2\cdot193^{2\lfloor7\mu_0/8\rfloor}.
$$
The even exponent is the largest even integer at most $7\mu_0/4$. The extra fixed $173^2$ prepares a possible odd depth at 173 independently of $\gamma-1$. With an additional rational $u$, use
$$
 L_o=q/(1+q),\qquad L_s=(F+u^2)/F,\qquad
 V=1+c^2f^2+cZ_r^2+c^3T^2 ,
$$
$$
 H_*=1+c[L_o(O-1)]^2+c^2[L_s(V-1)]^4,\qquad
 s=1+c\operatorname{Tr}(1/H_*),\qquad b=7c/(9C^2s^2).
$$
Here field conjugation and trace are in $\mathbb Q(\sqrt2)$. The projective native test uses $(c,7/(9C^2),s)$. In a quadratic chart the trace equation is cleared using the field norm, as in the other common receivers. At any active prime $H_*$ has terms of three distinct valuation classes (zero, odd, two modulo four); hence its valuation is nonpositive in each slot, and every unit reduces to one. The same holds at every odd $c$-valuation, of either sign. The scalar factor $V-1$ has three terms with distinct classes modulo four whenever the scalar tests are used, since the nonzero abscissa valuations and the valuation of $k$ are even.

For any consumed ordinary prime, $v(q)<0$ is odd and $L_o$ is a unit. For any consumed scalar prime, including 193, $v(F)$ is odd, so $v(L_s)\le0$ by comparing $F$ and $u^2$. In each case $v(c)=-\mu<0$ is odd by the tower. At an ordinary prime different from 193 the native inequalities give a slot with $v(H_*)>-\mu/2$. Hence $v(O-1)>\mu/4$ there. All factors of $O$ have nonpositive valuation, so all are units and the old ordinary comparison holds. At a scalar prime outside 193 the same slot threshold gives $v(V-1)>3\mu/8$. It forces $v(f)>0$, $v(Z_r)>0$, and $v(x(Q_z)/x(Q_m))>0$ at the exterior scalar contact primes. The earlier definition then gives $p\mid z_{\rm Pell}$ and $t/z_{\rm Pell}\equiv1\bmod p$. If both types occur at $p$, these two deductions use the same successful slot.

At 193 the native denominator $C^2$ forces $v(\operatorname{Tr}(1/H_*))<(\mu-2N)/2$. The trace is integral, so $\mu\ge\mu_0$. At some slot, $v(H_*)>-(\mu-2N)/2$, giving
$$
 v(V-1)>(3\mu+2N)/8,\qquad
 v(Z_r)>(11\mu+2N)/16,\qquad v(T)>(27\mu+2N)/16.
$$
In particular $v(T)>7\mu_0/4-1/16$, so $v(x(Q_z)/x(Q_m))>0$ for the stated even exponent of 193 in $k$. The reference exclusions have 193-unit finite abscissae, and $v(f)>0$ rules them out. The original formal-depth argument gives a 193-power divisor of the Pell label increasing unboundedly with $N$. This proof uses no trace division on an undetected boundary because the anchor makes $H_*\ne0$ on every solution. The ordinary height argument can omit 193 and 173 as fixed primes.

For canonical ordinary primes first fix the points, the prime lists and their equal-depth formal parameters. At the good slot $O-1$ then has positive valuation whatever the synchronized depth; $L_o$ is a unit since $v(q)=-1$. Once these choices are fixed take $u$ arbitrarily close to a square root of $-F$ at each of these primes. This damps all of $V-1$ to any requested depth, even if the reference and moving points have exceptionally large local denominators. At canonical scalar primes make $u$ sufficiently deep so $L_s$ approaches one. Here $v(c)=-1$ away from 193. At odd scalar-support primes other than 173 and 193 the integer $r$ is divisible by $p$, so $v(\gamma-1)\ge1$. At 173 the fixed coefficient in $k$ suffices. Thus the Pell limit $x(Q_z)/x(Q_m)\to(\gamma-1)^2$ makes $c^3T^2$ have positive valuation. At 193 the same limit gives $v(T)\ge2\lfloor7\mu_0/8\rfloor+2>7\mu_0/4$, hence $v(c^3T^2)>\mu_0/2$. The original scalar order of choices makes $f$ and $Z_r$ as deep as required before the ordinary primes are chosen. The inner $q$ can be taken small enough, after all point data have been fixed, that $L_o(O-1)$ is arbitrarily deep at the scalar places. To see uniformity when the outer $c$ is still to be chosen, the fixed polynomial $O(c)-1$ has a lower valuation bound over all $v(c)=-h$ for the given $h$. The two terms of $H_*-1$ therefore have positive valuation at each designated good slot. The other slot has inverse reducing to zero or one, and the trace is a unit. This gives $v_p(b)=1$ at ordinary selected and scalar-support primes, including 193 by its depth $\mu_0$.

Weak approximation on the extra free rational $u$ also makes it bounded at the fixed places and at infinity. For $c$ an arbitrarily small local square at $2,3,7$ and a small positive real number, one obtains $H_*\to1$, so $b$ is dyadically $7$ times a square of depth at least four and lies between zero and one over the reals. At other odd positive depths of $c$ the integrality of both reciprocals makes $1+c\operatorname{Tr}(1/H_*)$ a unit. All other depths outside the fixed coefficient primes are even. This gives a prepared point for the single [projective native chart](../projective_native_20261206/README.md). It preserves scalar and ordinary precision and supplies ordered witnesses for each integer on this specialized input. No new coefficient table or numerical variable record follows here.

The tower itself adds nine rational coordinates to the two-list chart (the two inner coordinates were resident, and the scalar cover needs its own square root). This already matches the nine rational coordinates freed by the second trace and native system before adding the masks and the combined field polynomial. These counts explain why the three-list arithmetic theorem alone gives no improvement to the 130-variable family.
