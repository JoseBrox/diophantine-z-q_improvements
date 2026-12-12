# A fixed-carrier criterion for curves in the quartic contact construction

Let \(\Gamma/\mathbf Q\) be a smooth projective curve and \(F:\Gamma\to\mathbf P^1\) nonconstant of degree \(d\). Fix \(B,C_0,T>0\) rational. Let \(b_B,b_\infty\) be the geometric cardinalities of \(F^{-1}(B)\) and \(F^{-1}(\infty)\). Write
\[
 \kappa=\frac{2g(\Gamma)-2+b_B+b_\infty}{d}.
\]
Suppose the degree-at-most-two truncated log Vojta inequality holds on \(\Gamma\) with reduced boundary \(F^{-1}\{B,\infty\}\). For a fresh prime \(\ell\), consider the contact equation
\[
 F=B+C_0\ell(X^4+TX^2),\qquad X\in\mathbf Q^\times.
\]
Assume the fixed-carrier comparison uses a set of odd contact primes, with the following two properties of the [reciprocal height argument](fixed_slope_uniform_height.md). Outside a fixed finite set, an odd contact prime ramifies in the quadratic field of the lift to \(\Gamma\), and every discarded odd contact prime belongs to the boundary: it divides \(F-B\) or the denominator of \(F\). Conversely, the quadratic discriminant is supported on the odd contact primes up to a fixed finite set. Finally assume that for a false input the retained mass \(R\) satisfies \(R\le\tfrac12 h(X)+O(1)\). All these fixed sets and error constants, as well as \(\Gamma,F,B,C_0,T\), are independent of \(\ell\).

Then \(\kappa>21/16\) excludes false inputs for all sufficiently large fresh primes \(\ell\). The statement is for a fixed carrier and curve; it does not assert such a ratio for every exceptional curve or give a new quartic count.

## Truncation charge

Write \(N_F\) for the rational truncated count of \(B\) and infinity, namely the sum of \(\log p\) over primes dividing \(F-B\) or the denominator of \(F\), outside fixed primes. Use absolute heights and normalized counting and discriminant functions on the lift. The log canonical divisor on \(\Gamma\) has height \(\kappa h(F)+o(h(F))\), since a height of degree zero on a projective curve is \(O(\sqrt{h(F)}+1)\). At a discarded odd prime, quadratic ramification makes the normalized truncated count at most \(\tfrac12\log p\). Thus twice the normalized boundary count plus the discarded odd indicator still costs at most twice the rational boundary count, prime by prime. At other primes the normalized truncation is at most the rational truncation. Combining this with the discriminant bound in Vojta gives, for any fixed \(\epsilon>0\),
\[
 R\ \ge\ (2\kappa-\epsilon)h(F)-2N_F-O(1).
\]
The bound holds off finitely many points of \(\Gamma\), determined independently of \(\ell\).

## Uniform rational estimates

Write \(X=a/b\) in lowest terms with \(b>0\), \(a\ne0\), and \(T=l/k\) with \(k,l\) positive integers. Since
\[
 F-B=\frac{C_0\ell a^2(ka^2+lb^2)}{kb^4},
\]
one has
\[
 N_F\le\mathbf1_{\ell\nmid b}\log\ell+\log|a|+2h(X)+\log b+O(1).
\]
In this bound the squared numerator contributes only its radical, and \(\ell\mid b\) is already counted with the denominator. The reduced denominator of \(F\) has logarithm at least \(4\log b-\mathbf1_{\ell\mid b}\log\ell-O(1)\): the quartic term dominates at all denominator primes outside the fixed coefficient set and \(\ell\), and at \(\ell\mid b\) the denominator depth is \(4v_\ell(b)-1\). At each fixed prime the same dominance holds once \(v_p(b)\) exceeds a fixed bound; any remaining loss is bounded independently of \(\ell\), which is a unit there.

For \(|a|\ge b\), positivity gives
\[
 h(F)\ge4\log|a|+\mathbf1_{\ell\nmid b}\log\ell-O(1).
\]
Thus \(N_F\le h(F)+O(1)\) and \(h(F)\ge4h(X)-O(1)\).

For \(1\le |a|\le b\), \(b>1\), put \(t=\log|a|/\log b\) and \(\lambda=\log\ell/\log b\). From \(F\ge B+C_0T\ell X^2\) and the denominator estimate,
\[
 h(F)\ge \bigl(4-\mathbf1_{\ell\mid b}\lambda+
               \max(0,\lambda+2t-2)\bigr)\log b-O(1).
\]
When \(\ell\nmid b\), the ratio of the displayed upper bound for \(N_F\) to this denominator bound, without additive constants, is at most
\[
 \frac{\lambda+t+3}{4+\max(0,\lambda+2t-2)}\le\frac54.
\]
The maximum in \(\lambda\) occurs at \(2-2t\). Here \(h(F)\ge4h(X)-O(1)\). When \(\ell\mid b\), one has \(\lambda\le1\); the ratio is at most
\[
 \frac{t+3}{\max(3,2+2t)}\le\frac76
\]
by splitting at \(t=1/2\), and \(h(F)\ge3h(X)-O(1)\).

To contradict the receiver upper bound it therefore suffices that
\[
 \kappa>\max\left(1+\tfrac1{16},\ \tfrac54+\tfrac1{16},\
                                \tfrac76+\tfrac1{12}\right)=\tfrac{21}{16}.
\]
Indeed the strict margin permits a fixed small \(\epsilon\), bounding \(h(F)\) uniformly in \(\ell\) for a false input. But \(F\ge C_0\ell X^4\) gives \(\log\ell\le h(F)+4h(X)+O(1)\), and \(h(F)\ge3h(X)-O(1)\) in every case. This excludes all sufficiently large \(\ell\).

Each Vojta-exception point has fixed \(F\). The same observation handles a contact component on which \(F\) is constant. A nonrational \(F\) cannot be attained by the displayed rational contact equation. If the value is \(B\), positivity forces \(X=0\). For every other fixed rational value, take \(\ell\) outside its coefficient support; then \((F-B)/(C_0\ell)\) has valuation \(-1\), while \(X^4+T X^2\) is either integral or has negative valuation divisible by 4. Thus these fixed values cannot yield additional false inputs.

By Riemann–Hurwitz, \(d\kappa\) is the ramification degree away from \(B,\infty\); it need not grow proportionally to \(d\). For example, on a rational curve when \(B\) is unramified, the condition reads \(b_\infty>5d/16+2\). Concentrated poles are not covered by the criterion.
