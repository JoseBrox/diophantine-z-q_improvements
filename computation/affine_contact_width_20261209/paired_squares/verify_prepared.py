"""All integer data in the strongly prepared paired-square obstruction."""
from fractions import Fraction
from math import gcd, isqrt, prod

small = [3,5,7,11,13,17,19,23,29,31,37]
K = 14_841_476_269_620
N = 89_048_865_688_163
ell = 300_301
root = 134_475
A = N*N-7*K*K
factors = {2:3, 3:2, 17:1, 127:1, 1091:1, 11383:1, 35573:1, 93017611189:1}


def trial_prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def square_mod_ell(x):
    return pow(x%ell,(ell-1)//2,ell) == 1


def check():
    assert small==[p for p in range(3,38) if trial_prime(p)]
    assert K == 4*prod(small) and gcd(N,7*K)==1
    assert A == 6387814555316638507013703769
    assert prod(p**e for p,e in factors.items()) == A-1
    assert all(trial_prime(p) for p in [ell,*factors])
    # Lucas' criterion. Modulo each prime dividing A, 67 has order A-1.
    assert pow(67,A-1,A)==1
    assert all(gcd(pow(67,(A-1)//p,A)-1,A)==1 for p in factors)
    assert ell%8==5 and pow(2,(ell-1)//2,ell)==ell-1
    assert all(square_mod_ell(t) for t in [-1, *small, K, A, root, (N*pow(2,-1,ell))%ell])
    assert root**2%ell==7 and (N-2*K*root)%ell==0
    assert gcd(ell,2*3*7*K*A)==1
    b=Fraction(7*K*K,N*N)
    assert 0 < 4*b < 1 and b.denominator==N**2 and b.numerator%16==0
    assert (b.numerator//16*pow(b.denominator,-1,8))%8==7
    assert all(b.numerator%p==0 for p in small)
    # Check the factorization constants on the two branches at ell.
    assert (42*K)**2%ell == (63*N*N)%ell
    assert (14*K)**2%ell == (7*N*N)%ell
    print('K =',K,'N =',N,'prime A =',A,'prime ell =',ell)
    print('Strongly prepared scalar b =',b)
    print('Lucas certificate, square classes, both conic branches and all preparation conditions passed.')


if __name__=='__main__':
    check()
