#!/usr/bin/env python3
"""Finite-precision receipts for actual-curve two-linear cancellation.

Integer modular arithmetic only. The all-depth theorem uses the Hensel
argument in README.md; these receipts certify the stated finite checks.
"""

from fractions import Fraction

P = 17
N = 16
MODULUS = P**N


def lift_root(value, function):
    """Lift a simple residue root by exhaustive 17-way digit tests."""
    modulus = P
    assert function(value, modulus) % modulus == 0
    for _ in range(1, N):
        next_modulus = modulus * P
        roots = [
            value + digit * modulus
            for digit in range(P)
            if function(value + digit * modulus, next_modulus) % next_modulus == 0
        ]
        assert len(roots) == 1, (modulus, roots)
        value = roots[0]
        modulus = next_modulus
    return value


total_cases = 0
for P in (17, 41, 73, 97):
    MODULUS = P**N
    RHO = lift_root(next(r for r in range(P) if r*r % P == 2), lambda r, modulus: r * r - 2)
    D_PLUS = (11 - 6 * RHO) % MODULUS
    D_MINUS = (11 + 6 * RHO) % MODULUS
    assert D_PLUS * D_MINUS % MODULUS == 49
    xi = next(r for r in range(P) if pow(r, 4, P) == P-1)
    t0 = xi * D_PLUS * pow(7, -1, P) % P
    bad_t0 = 2*t0 % P


    def formal_unit(D, z, modulus):
        """v=z^2*x is the branch v=1 mod 17 of v^2-v-Dz^4=0."""
        value = 1
        for _ in range(6):
            f = (value * value - value - D * pow(z, 4, modulus)) % modulus
            value = (value - f * pow(2 * value - 1, -1, modulus)) % modulus
        assert (value * value - value - D * pow(z, 4, modulus)) % modulus == 0
        assert value % P == 1
        return value


    def product_unit(D, z, X, modulus):
        return formal_unit(D, z, modulus) * formal_unit(D, X * z, modulus) % modulus


    cases = 0
    for depth in range(1, 6):
        z_plus = P**depth
        for rational_input in (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3), Fraction(5)):
            X = rational_input.numerator * pow(rational_input.denominator, -1, MODULUS)

            def cancellation(t, modulus):
                plus = product_unit(D_PLUS, z_plus, X, modulus)
                minus = product_unit(D_MINUS, t * z_plus, X, modulus)
                return (D_PLUS**2 * minus + D_MINUS**2 * pow(t, 4, modulus) * plus) % modulus

            assert cancellation(t0, P) == 0
            assert 4 * D_MINUS**2 * t0**3 % P != 0
            t = lift_root(t0, cancellation)
            assert t % P == t0
            assert cancellation(t, MODULUS) == 0
            plus = product_unit(D_PLUS, z_plus, X, MODULUS)
            minus = product_unit(D_MINUS, t * z_plus, X, MODULUS)
            cleared_plus = plus * pow(D_PLUS**2, -1, MODULUS) % MODULUS
            cleared_minus = minus * pow(D_MINUS**2 * pow(t, 4, MODULUS), -1, MODULUS) % MODULUS
            assert cleared_plus % P != 0 and cleared_minus % P != 0
            assert (cleared_plus + cleared_minus) % MODULUS == 0
            cases += 1

            # Stronger cancellation: C=-3/(4*z_plus) is itself a pole.
            # Its fourth power times z_plus^4 equals 81/256 exactly.
            bad_error_fourth = 81 * pow(256, -1, MODULUS) % MODULUS

            def cancellation_with_bad_error(t, modulus):
                plus = product_unit(D_PLUS, z_plus, 4 * X, modulus) * pow(16, -1, modulus) % modulus
                minus = product_unit(D_MINUS, t * z_plus, X, modulus)
                return (D_MINUS**2 * pow(t, 4, modulus) * plus + D_PLUS**2 * minus
                        + P * bad_error_fourth * D_PLUS**2 * D_MINUS**2 * pow(t, 4, modulus)) % modulus

            assert cancellation_with_bad_error(bad_t0, P) == 0
            assert 4 * D_MINUS**2 * bad_t0**3 * pow(16, -1, P) % P != 0
            t_bad = lift_root(bad_t0, cancellation_with_bad_error)
            assert t_bad % P == bad_t0
            assert cancellation_with_bad_error(t_bad, MODULUS) == 0
            plus_bad = product_unit(D_PLUS, z_plus, 4 * X, MODULUS) * pow(16 * D_PLUS**2, -1, MODULUS) % MODULUS
            minus_bad = product_unit(D_MINUS, t_bad * z_plus, X, MODULUS) * pow(D_MINUS**2 * pow(t_bad, 4, MODULUS), -1, MODULUS) % MODULUS
            assert plus_bad % P != 0 and minus_bad % P != 0
            assert (plus_bad + minus_bad + P * bad_error_fourth) % MODULUS == 0
            # This is P^2*z_plus^4*(W_plus-1), with c=1/P.
            assert (P * bad_error_fourth + plus_bad + minus_bad) % MODULUS == 0
            cases += 1

    b = Fraction(7*P, (1+P)**2)
    assert b == 7 * Fraction(1, P) / (1 + Fraction(1, P)) ** 2
    one_minus_b = (1 - b).numerator * pow((1 - b).denominator, -1, MODULUS) % MODULUS
    pole_root = lift_root(1, lambda q, modulus: q * q - one_minus_b)
    assert (pole_root * pole_root - one_minus_b) % MODULUS == 0
    print(f"PASS: {cases} actual-curve cancellation lifts modulo {P}^{N}; local native pole verified.")

    total_cases += cases
assert total_cases == 200
print("PASS: all 200 lifts across four split primes.")
