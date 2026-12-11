# A binary norm guard: 46 variables in Vojta dimension two

**Conditional theorem.** Under the hypotheses of the [weighted-trace construction](weighted_trace_47.md), the same contact surface yields a defining quartic for \(\mathbb Z\) with **46 total rational variables and 35 quadratic residuals**. A binary norm replaces the three-witness fixed-prime test. The two additional prime forms used in completeness have the same leading coefficient as the contact forms.

## 1. Guard construction

Fix the contact surface, Vojta error and exceptional image exactly as in the 47-variable proof, and discard exceptional components contained in the fiber \(U=0\). The intersection with this fiber is finite. Choose a sufficiently large good prime \(q\equiv1\bmod8\) which splits in the carrier field \(K=\mathbb Q(\sqrt2)\), and let \(B_q\subseteq\mathbb F_q\) list the affine \(k\)-residues of that intersection in the integral model. Its size is bounded independently of all sufficiently large \(q\). Choose \(k_0\in\mathbb F_q\) outside \(B_q\) and outside the five root values at \(U=0\).

Write \(\chi_q\) for the quadratic character on \(\mathbb F_q^\times\). Choose residues \(s_1,s_2\bmod q\) satisfying
\[
 \chi_q(b-s_1)=\chi_q(b-s_2)=+1\quad (b\in B_q),\qquad
 \chi_q(k_0-s_1)=+1,\quad \chi_q(k_0-s_2)=-1.
 \tag{1}
\]
To see existence, for finitely many distinct \(b\)'s prescribe the signs \(\varepsilon_b\), expand \(\prod_b(1+\varepsilon_b\chi_q(b-s))/2\), and use the [Weil character-sum bound](https://doi.org/10.1073/pnas.34.5.204) for each nonempty product of distinct linear factors. The main term is \(q/2^{\# b}\) and the error is \(O_{\# b}(\sqrt q)\); excluding zeros costs only \(O(\# b)\). The bound is uniform in the locations of the residues, so \(q\) can be chosen before the residue list is calculated.

Choose a distinct sufficiently large good prime \(q'\equiv1\bmod8\), also split in \(K\). Prescribe any distinct residues for \(s_1,s_2\bmod q'\), and lift both shifts to distinct integers greater than 30 by CRT. Put \(D_F=qq'\), so \(F=\mathbb Q(\sqrt{D_F})\) has ramified primes exactly \(q,q'\). Choose a positive prime \(\alpha\notin\{q,q'\}\) with \(\chi_q(\alpha)=\chi_{q'}(\alpha)=-1\), by CRT and Dirichlet. By quadratic reciprocity \(\alpha\) splits in \(F\).

Use the same \(U=q/M,\ L=M^2,\ k=K_1/L\) as in the weighted-trace construction; here \(K_1\) denotes its stored contact numerator. Replace the three-witness fixed-place row by the one quadratic equation
\[
 A_1^2-D_F A_2^2=\alpha(K_1-s_1 L)(K_1-s_2 L).
 \tag{2}
\]
At either ramified odd prime a unit is a norm if and only if its residue is a square: necessity follows by reducing the norm of a local unit, and sufficiency because that unit is already a square in the base field. The same test applies to a scalar of even valuation after dividing by a square power of the uniformizer of the base field.

If a nonzero-input tuple satisfies (2) and \(k\) has a \(q\)-pole, the target after removing the square \(L^2 k^2\) is a unit with residue \(\alpha\), a nonnorm by (1). If \(k\) is integral and reduces to a residue in \(B_q\), both \(k-s_i\) are units and their product has square residue, again giving a nonnorm after removing the square \(L^2\). Thus (2) excludes the infinity point and all forbidden affine residues on \(U=0\). An exact zero of the right side is harmless: the shift residues do not belong to \(B_q\). The existing weighted source implies \(U\equiv0\bmod q\), so this is sufficient to avoid the entire exceptional image. No restriction to a particular allowed \(k\)-residue is needed for soundness.

## 2. Source and soundness

Impose the odd, distinct weighted trace valuations from §1 of the 47-variable proof at the two places over \(q'\) as well as over \(q\), using weak approximation in \(K\). Keep both real weights in \((0,1)\). Choose \(B\) by CRT to avoid the same finite even-polynomial images modulo \(q,q'\), and retain \(B\equiv1\bmod8\). The formal-group argument of that proof applies independently at the two primes: \(M\ne0\) on the nonzero-input chart and \(v_q(M),v_{q'}(M)\le0\). The canonical zero chart is handled by excluding its fixed denominators before choosing the primes. Thus \(U=q/M\) is integral at both primes and reduces to 0 at \(q\).

All weights and congruence classes are chosen before the final large \(B\). The weighted polar and trace-index estimates hold for the resulting fixed \(\lambda\), so the upper bound \(.706h(U)+O(\log(h(U)+2))\) for false inputs and the lower bound \(>(.8)h(U)-O(1)\) off the exceptional image remain unchanged. As shown above, (2) puts every nonzero-input tuple in that open set.

## 3. Integer completeness of the binary norm

Fix a canonical integer input and its resulting \(M,U\). For sufficiently large \(B\) the real \(U\) lies in \((0,1/2)\) for these charts, so the five contact roots are distinct from the fixed integers \(s_1,s_2>30\). At \(q'\) choose \(k_0'\bmod q'\) with
\[
 \chi_{q'}(k_0'-s_1)=+1,\qquad
 \chi_{q'}(k_0'-s_2)=-1
\]
avoiding all five \(q'\)-integral contact root residues. The same character-sum argument for two distinct shifts allows avoidance of at most five additional residues, uniformly in the input, for sufficiently large \(q'\).

Choose a denominator dilation \(D\) coprime to \(q,q'\) clearing the seven root and shift denominators; both primes are available because the five roots are integral there. Deepen it at 2, 7 and all other required old places except \(q,q'\). In the prime pattern \(k=N/(Dw)^2\) use the five contact forms and two more forms
\[
 p_{s_i}=N-D^2s_i w^2\quad(i=1,2)
\]
for a total of seven. Require \(k\equiv k_0\bmod q\) and \(k\equiv k_0'\bmod q'\) by fixing an admissible pair at each prime, for example \(w=1\) and \(N=D^2k_0\) or \(D^2k_0'\) there. All seven forms have unit values at those pairs. The fixed-residue argument of the [48-variable proof, §4](automatic_residue_48.md#4-one-fixed-admissible-residue-in-the-compatible-prime-packet) applies to these two primes simultaneously: their positive local factors are a finite product and the same unrestricted tail bound applies. Alternatively, use [Sun, arXiv:2610.20691v5, Proposition 10.2](https://arxiv.org/html/2610.20691v5#S10) with the compatible ray lifts at both primes. At each \(q,q'\), every indicated nonzero norm residue has a Gaussian lift avoiding both zero adjacent norms, since at most four members of the norm fiber are forbidden. This preserves order avoidance at these primes if required by the carrier. The fixed old rays and deep-preparation congruences at other primes are unchanged. No mixed-leading-coefficient prime theorem is used.

The seven primes are distinct. If a selected prime divided \(w\), it would divide the shared numerator and hence all seven positions, impossible. Select outside the support of \(D,M,\alpha\) and the finite old exceptions. The two auxiliary primes satisfy \((\chi_q,\chi_{q'})=(+1,+1)\) and \((-1,-1)\), respectively, since \(D^2w^2\) is a square unit at both places. Both split in \(F\), by reciprocity. Therefore
\[
 \alpha(K_1-s_1L)(K_1-s_2L)
   =\alpha\left(\frac{L}{(Dw)^2}\right)^2p_{s_1}p_{s_2}
\]
is a local norm everywhere: after removal of the square factor, its unit residues at \(q,q'\) are squares by the signs above and the choice of \(\alpha\); away from them it is supported only at split primes, and the real place is split. Hasse–Minkowski, applied to the homogenized binary norm equation, supplies rational \(A_1,A_2\); a nonzero rational solution at homogenizing coordinate zero is impossible because \(D_F\) is nonsquare.

The two auxiliary primes are not contact primes. They can be included in the simultaneous order-avoidance pattern without imposing additional receiver tests at them. The contact scalar \(u=M^{10}g\) still has exact valuation one at precisely the five selected contact primes and even valuations elsewhere, including \(q,q'\). The old receiver preparation therefore works with the same BB witnesses; no depth requirement is needed at the two new odd residue primes for the square-denominator parity. At 2, 7, all other prepared places and over the reals the original small-\(1/u\) preparation is unchanged.

There are now two guard coordinates in place of three, with the same one quadratic residual. As in the preceding construction the source and contact coordinates are \(X_4,M,L,K_1,Q,P\), in addition to the 38 retained ones. The total is 46 coordinates and 35 integral quadrics after clearing fixed coefficients. The coefficient of literal \(X^4\) remains one. Run `node check46.mjs` to replay the coordinate count, exact contact identities, and two expansions of the squared sum at illustrative coefficient tuples.
