from fractions import Fraction as F
from math import gcd,lcm

# All arithmetic here is exact. This checker tests the rational height
# cancellation inequalities and the degree/margin ledger, not Vojta.
def height(x):
    return max(abs(x.numerator),x.denominator)
def rad(n):
    n=abs(n); p=2; r=1
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0:n//=p
        p+=1
    return r*n
d=F(1,666)
assert F(347,200)-F(13,4)*F(5,14)==F(201,350)
assert F(3,4)-F(25,2)*d-(F(5,4)+d)*F(5,16)==F(7249,21312)>0
assert 1+128*(1+101+652)==96513
xs={F(a,b) for a in range(-13,14) for b in range(1,12) if a}
ts={F(a,b) for a in range(-13,14) for b in range(1,12)}
n=0
for x in xs:
    A,D=abs(x.numerator),x.denominator
    for t in ts:
        a,b=t.numerator,t.denominator
        for q in (1,4,49):
            N=a*a+q*b*b
            g1=gcd(D**4,N);g2=gcd(A**4,b*b)
            assert gcd(N,b)==1 and gcd(g1,g2)==1
            s=x**4*(t*t+q)
            assert s.numerator==A**4*N//(g1*g2)
            assert s.denominator==D**4*b*b//(g1*g2)
            excess=N//rad(N)
            assert g1<=D*excess
            H=height(s)
            assert H*excess>=D**3
            assert H*D*excess>=A**4
            assert H*D*excess>=N
            n+=1
        L=lcm(D**4,b*b)
        s=x**4+t*t
        g=L//s.denominator
        assert g<=(b//rad(b))**4
        assert height(s)*g>=max(height(x)**4,height(t)**2)
        n+=1
print('PASS: exact margins, degree ledger and',n,'rational cancellation fixtures')
