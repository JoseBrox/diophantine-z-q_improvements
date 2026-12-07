"""Exact fixtures for the ramified norm and quaternion-trace comparisons."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "shared_scalar_reference_20261206" / "check.py"


def valuation(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def primes_to(n):
    return [p for p in range(2, n+1) if all(p % t for t in range(2, isqrt(p)+1))]


def main():
    source = run_path(str(SOURCE))
    roots = source["cyclic_roots"](40)
    carrier = (Fraction(2), Fraction(2))
    S = None
    primes = primes_to(353)
    inert = [p for p in primes if p % 8 in (5, 7)]
    for i in range(1, 41):
        S = source["add"](S, carrier)
        x, y = S
        G = (x*x + 2)/(2*y)
        assert abs(G) == roots[i]
        assert all(G.numerator % p for p in inert)
    pairs = 0
    for c in range(1, 41):
        for j in range(1, 41):
            ratio = roots[j]/roots[c]
            for p in inert:
                av = valuation(roots[c].denominator, p)
                aj = valuation(roots[j].denominator, p)
                assert (valuation(ratio.numerator, p)-valuation(ratio.denominator, p)) % 2 == (av-aj) % 2
                if av % 2 and aj >= 2*av:
                    assert (j//gcd(c,j)) % p**av == 0
            pairs += 1
    # A rational fixed-source trace witness on the first doubled point.
    z = Fraction(2, 3) + roots[1]
    u = w = Fraction(5, 6)
    assert z*z-4 == -2*u*u + 2*roots[1]*w*w
    # Dyadic factor in the exact one-input partial test. Odd denominators
    # suffice to sample arbitrary integral 2-adic residue classes here.
    for a in range(-16, 17):
        for b in (1, 3, 5, 7):
            x = Fraction(a, b)
            t = Fraction(2, 3) + 256*x
            unit = (t*t-4)/Fraction(-32, 9)
            assert unit.denominator % 2 and unit.numerator % 8 == unit.denominator % 8
    witnesses = [(2, 7), (3, 13), (5, 61), (7, 2351), (11, 1231)]
    for ell, p in witnesses:
        assert p in primes_to(p) and p % 8 in (5, 7)
        assert valuation(roots[ell].denominator, p) % 2
        assert all(roots[j].denominator % p for j in range(1, ell))
        for m in range(1, 40//ell + 1):
            assert valuation(roots[m*ell].denominator, p) == valuation(roots[ell].denominator, p) + valuation(m, p)
            if m % p:
                for j in range(1, 41):
                    if valuation(roots[j].denominator, p) % 2:
                        assert j % ell == 0
    print(f"Checked {pairs} pairs at {len(inert)} inert primes and {len(witnesses)} primitive index certificates.")


if __name__ == "__main__":
    main()
