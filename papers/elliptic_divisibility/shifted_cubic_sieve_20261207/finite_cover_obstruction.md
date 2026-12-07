# Input-only finite-cover obstruction

Date: 2026-12-07. Complement to the [local even-depth obstruction](../fixed_tag_sieve_20261207/even_depth_obstruction.md). This is a global limitation of a particular type of independent repair, not a lower bound for existential definitions.

## Proposition

Let \(C\subseteq\mathbb A^{1+s}_{\mathbb Q}\) be a constructible set (or a finite union of such sets), with projection to the input line \(x\). Assume each dominating irreducible component of its Zariski closure is generically finite over the input line. Suppose
\[
 R=\{x\in\mathbb Q:\ \exists y\in\mathbb Q^s,\ (x,y)\in C\}
\]
contains every sufficiently large integer in one fixed nonconstant integer arithmetic progression. Then \(R\) contains all but finitely many rational numbers.

Here constructible means defined using finitely many polynomial equations and nonzero guards over \(\mathbb Q\). The extra variables are finite algebraic choices over the input alone, not finite algebraic choices over the other witnesses of a receiver.

**Proof.** Discard non-dominating components, which have finite image. For each dominating component over \(\mathbb Q\), use the normalization of its function field over \(\mathbb Q(x)\). Outside finitely many input values, the component is a curve and its rational points lift to its normalization (remove its singular points and the exceptional finite loci). The constructible set in each component is dense and therefore contains a nonempty open subset of it. If the function-field degree of every remaining component is at least two, the images of their rational points form a thin subset of \(\mathbb Q\), of type II together with finitely many exceptional values. This holds also for components not geometrically integral: one can discard their finite intersections with conjugate components, or use the same generically finite cover over \(\mathbb Q\).

Hilbert irreducibility in its integral form says that the complement of any such thin subset contains arbitrarily large integers. Applying it after the invertible rational affine change \(x=a+bt\), where \(b\ne0\) is the common difference of the progression, also gives arbitrarily large integers of that progression outside the original thin set. To see the asserted one-sided version, the quantitative integral thin-set theorem bounds the number of thin-set integers of absolute value at most \(N\) by \(o(N)\). This contradicts containment of the progression's tail.

Consequently at least one dominating component has function-field degree one. It is birational over \(\mathbb Q\) to the input line; the rational inverse provides rational witnesses for every rational \(x\) outside finitely many points. Removing the complement of the allowed open and its finite image leaves a cofinite subset of \(\mathbb Q\) in \(R\). \(\square\)

Reference: J.-P. Serre, *Topics in Galois Theory*, §3.4, integral points in thin sets (the quantitative estimate is stronger than the \(o(N)\) needed here), [available text](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf).

## Consequences for the fourteen-variable sieve

Suppose an existing receiver accepts all integers and infinitely many nonintegers. Conjoining an independent input-only test satisfying the proposition cannot eliminate all of those nonintegers if it retains every integer: its rejection set is finite. A finite conjunction of such tests also has cofinite acceptance.

This does not show that the present receiver has infinitely many false positives. Its proven upper bounds do not establish that fact. It says that a finite independent algebraic menu cannot be the mechanism for removing an infinite residual set. A positive-dimensional family of auxiliary witnesses, a finite algebraic system *coupled* to existing elliptic points or poles, or a proof that the residual set is finite falls outside this obstruction. The common rational-character selector used in the existing construction is coupled to the ordinary witnesses and is not excluded by the proposition.

The 16-variable target therefore still calls for a coupled arithmetic certificate or a stronger global finiteness argument, not simply more input-only radical expressions or guards.
