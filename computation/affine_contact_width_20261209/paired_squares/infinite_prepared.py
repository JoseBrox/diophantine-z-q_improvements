"""Exact certificate for constants in the infinite paired-square obstruction."""
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


small = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
K = 4 * prod(small)
ell, a, rho = 300301, 58379, 134475
b = 2 * prod(p for p in small if p != 7)
J = K * a*a
D = (7*a*a - ell*b*b)**2 - 7*(K//2)**2
step = 2*K*a*abs(D)
assert K == 14841476269620 and gcd(K, a) == 1
assert prime(ell) and prime(a) and all(map(prime, small))
assert ell % 8 == 5 and pow(2, (ell-1)//2, ell) == ell-1
assert all(pow(p, (ell-1)//2, ell) == 1 for p in small + [a, rho])
assert rho*rho % ell == 7
assert ((K//2)**2 + 7*a**4 - 2*J*rho) % ell == 0
assert D and ell*b*b > 7*a*a and gcd(b, 7*a) == 1
assert set(small) == {p for p in range(3, 38, 2) if prime(p)}


def make(n):
    m = K//2 + ell*b*n
    N = m*m + 7*a**4 - ell*a*a*(b*b+7*n*n)
    A = N*N - 7*J*J
    assert 2*m*a*a - 2*ell*a*a*b*n == J
    assert A == (m*m + 7*a**4-ell*a*a*(b*b+7*n*n))**2 - 7*(2*m*a*a-2*ell*a*a*b*n)**2
    assert gcd(N,2*J) == 1 and N % ell == (2*J*rho) % ell
    assert (A-21*J*J) % ell == 0
    return N, A


for j in (1, 2, 7):
    N, A = make(j*step)
    assert 28*J*J < N*N and A > 0
print('ell, a, root of 7:', ell, a, rho)
print('K, J, b, D:', K, J, b, D)
print('step:', step)
print('All constant and norm identity checks passed.')
