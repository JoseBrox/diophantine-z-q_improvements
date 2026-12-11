# False witnesses for fixed norm tests on split contacts

A finite set of fixed quadratic norm tests cannot replace the square-denominator terminal on the following split-contact chart. The obstruction produces rational false witnesses on the actual chart, not merely a local problem.

Freeze the noncontact data at an admissible tuple with a noninteger input. Assume the contact parameter \(t\) has distinct rational roots \(\theta_1,\ldots,\theta_{2r}\) and the score entering the proposed terminal has squareclass
\[
                        [e(t)]=[d_0\prod_i(t-\theta_i)]
\]
for a fixed nonzero rational \(d_0\). Assume that the remaining nonvanishing guards on this line are not identically zero and that the required real and fixed-place preparations hold for \(t\) sufficiently large positive over the reals and with sufficiently deep poles at a fixed finite set of primes. This is the preparation on the [split-contact chart](../conditional_few_variables/split_genus_three_contact_20261211/README.md) with its square normalizer: the frozen point tests stay bounded and the reciprocal contact is small. Were the prescribed real or fixed-place neighborhood different, the assertion would require verifying the same access condition there.

Let \(K_j/\mathbb Q\) be any fixed list of quadratic extensions and let \(\mu_j\in\mathbb Q^\times\). Suppose the proposed replacement consists of the conditions
\[
                         e(t)/\mu_j\in N_{K_j/\mathbb Q}(K_j^\times).
\]
Assume that \(d_0/\mu_j\) is a norm for every \(j\). This last assumption is necessary if the intended norm witnesses are to come from a packet in which every added prime is split in each \(K_j\).

Choose \(D>0\) clearing the differences of the roots, so \(\gamma_i=D(\theta_1-\theta_i)\) are integers. Let \(M\) contain all the fixed prime preparation, discriminant and denominator supports, to sufficiently deep powers. Choose it so any prime \(p\equiv1\bmod M\) splits in all \(K_j\) and is a local square at their finite ramified places. The subset of primes \(1\bmod M\), beyond any fixed exclusions, has positive relative density in the primes. By the [relative-density Green–Tao theorem](https://arxiv.org/abs/math/0404188), it contains arbitrarily long arithmetic progressions.

In such a progression take a segment with
\[
                  p_i=N+\gamma_i w,\qquad
                  t=\theta_1+\frac{N}{Dw},
\]
where \(w\) is its positive common difference. The segment may be taken so far along a long progression that \(N/w\) is arbitrarily large. Also \(M\mid w\), since consecutive terms of the progression are \(1\bmod M\), and \(N\) is a unit at the prepared primes. Thus \(t\) has deep poles there, is large positive at the real place, and avoids the finitely many remaining failures of the algebraic guards. One has \(t-\theta_i=p_i/(Dw)\), and the even number of factors makes the common denominator power a square. The selected primes are distinct; if one divided \(w\) and hence \(N\), then every selected term would equal that prime, impossible.

Every selected \(p_i\) is a norm from every \(K_j\): it splits at \(p_i\), is a unit norm at other unramified places, is locally square at the finite ramified places by construction, and has the required positive sign at infinity. The quadratic local-to-global norm theorem then applies. Therefore \(e(t)/\mu_j\) is a norm for all \(j\), with actual rational witnesses to the conic equations. The noninteger input is accepted.

The argument also applies to a finite disjunction containing such a branch. It does not cover contact-dependent norm fields, terminal restrictions beyond fixed norm classes and finite preparation, or a terminal whose admissible base class already depends on the input. No group-order preparation for the false tuple is needed: the substituted norm equations do not test it.
