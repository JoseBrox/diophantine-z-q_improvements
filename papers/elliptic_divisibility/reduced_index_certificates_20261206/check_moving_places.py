"""Check the explicit simple-root certificate and several exact Hensel lifts."""
from math import isqrt, prod


def polynomial(x):
    return 1 + prod(x-i for i in range(466))**2


p = 661
assert all(p % d for d in range(2, isqrt(p)+1)) and p % 8 == 5
root = 491
g = prod(root-i for i in range(466)) % p
log_derivative = sum(pow(root-i, -1, p) for i in range(466)) % p
derivative = 2*g*g*log_derivative % p
assert (g, (1+g*g) % p, derivative, pow(2, (p-1)//2, p)) == (106, 0, 419, p-1)
for k in range(1, 6):
    modulus = p**k
    value = polynomial(root)
    assert value % modulus == 0
    next_digit = -(value//modulus) * pow(derivative, -1, p) % p
    failed = root + ((next_digit+1) % p)*modulus
    assert polynomial(failed) % modulus == 0
    assert polynomial(failed) % (p*modulus) != 0
    root += next_digit*modulus
print("PASS: simple root at 661, inertness of 2, and five lifted or excluded residues")
