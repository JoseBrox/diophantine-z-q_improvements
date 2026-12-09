"""Rigorous central-value interval for E: y²=x(x+9863)(x+7511) and local checks."""
from fractions import Fraction as F
from math import factorial, isqrt

A, B = 9863, 7511
N = 3*7**2*29*37*1409
M = 30_000
SCALE = 10**23


def prime_table():
    smallest = [0]*(M+1)
    primes = []
    for p in range(2, M+1):
        if smallest[p]:
            continue
        primes.append(p)
        for n in range(p, M+1, p):
            if not smallest[n]:
                smallest[n]=p
    return smallest, primes


def compute_ap(p):
    if p == 2:
        a2 = (-2*A+B-1)//4
        a4 = A*(A-B)//16
        count = 1 + sum((y*y+x*y-x**3-a2*x*x-a4*x)%2 == 0 for x in range(2) for y in range(2))
        return 3-count
    char = [-1]*p
    char[0] = 0
    for s in range(1, (p+1)//2):
        char[s*s%p] = 1
    return -sum(char[x*(x+A)*(x+B)%p] for x in range(p))


def exp_decay_bracket():
    # Machin's identity, with rational alternating-series enclosures for arctan.
    def atan_bounds(d, n=21):
        upper = sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(n))
        return upper-F(1,(2*n+1)*d**(2*n+1)), upper
    a, b = atan_bounds(5), atan_bounds(239)
    pi_low, pi_high = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    rt = isqrt(N*SCALE*SCALE)
    c_low = 2*pi_low / F(rt+1,SCALE)
    c_high = 2*pi_high / F(rt,SCALE)
    assert 0 < c_low < c_high < 1
    def series(x, n):
        return sum((-x)**j/factorial(j) for j in range(n+1))
    q_low = series(c_high,9)*SCALE
    q_high = series(c_low,8)*SCALE
    return q_low.numerator//q_low.denominator, -(-q_high.numerator//q_high.denominator)


def central_interval():
    smallest, primes = prime_table()
    coeff = [0]*(M+1)
    for p in primes:
        coeff[p] = compute_ap(p)
    assert {p:coeff[p] for p in (2,3,5,7,11,29,37,1409)} == {2:-1,3:1,5:2,7:0,11:0,29:-1,37:1,1409:-1}
    # The actual signs at multiplicative primes: local root number -a_p.
    sign_mult = 1
    for p in (3,29,37,1409):
        sign_mult *= -coeff[p]
    assert sign_mult == 1
    base_low, base_high = exp_decay_bracket()
    power_low=power_high=SCALE
    total_low=total_high=0
    coeff[1]=1
    for n in range(1,M+1):
        p=smallest[n]
        if n>1 and p!=n:
            j=n//p
            coeff[n]=coeff[p]*coeff[j] - (p*coeff[j//p] if j%p==0 and N%p!=0 else 0)
        power_low = power_low*base_low//SCALE
        power_high = -(-power_high*base_high//SCALE)
        left, right = 2*coeff[n]*power_low, 2*coeff[n]*power_high
        if left>right:
            left,right=right,left
        total_low += left//n
        total_high += -(-right//n)
    # |a_n| <= d(n)sqrt(n) <= 2n. This uses the Euler product and Hasse.
    tail = F(4*power_high*base_high,SCALE*(SCALE-base_high))
    low = F(total_low,SCALE)-tail
    high = F(total_high,SCALE)+tail
    assert F(213,100)<low<high<F(220,100)
    return low, high


def small_places():
    b=F(112,1521)
    assert 0 < b < F(1,4) and b.numerator%16==0
    successful={}
    for p in [5,11,13,17,19,23,29,31,37]:
        # The integral equations are 39²Y²=39²+112(s²−1) and similarly for Z.
        squares={i*i%p:i for i in range(p)}
        for s in range(p):
            first=(39**2+112*(s*s-1))%p
            second=(39**2+112*(s*s-4))%p
            if first not in squares or second not in squares:
                continue
            y,z=squares[first],squares[second]
            # Nonzero rank-two minor of the affine two-equation Jacobian.
            if any(k%p for k in (4*y*z,448*s*y,448*s*z)):
                successful[p]=s,y,z
                break
        assert p in successful
    return successful


if __name__ == '__main__':
    print('Nonsingular residue witnesses',small_places())
    low, high = central_interval()
    print('Exact rational interval lies inside 2.13 < L(E,1) < 2.20')
    print('Computed endpoints',float(low),float(high),'(display rounding only)')
