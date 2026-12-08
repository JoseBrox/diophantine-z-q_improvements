from fractions import Fraction as Q
from math import prod, isqrt
from sympy import factorint

ps = (2,3,5,7,11,13,17,19,23,29,31)
def val(n,p):
    n=Q(n)
    assert n
    def w(k):
        k=abs(k); a=0
        while k%p==0:
            k//=p; a+=1
        return a
    return w(n.numerator)-w(n.denominator)

def P(x):
    return x*(x*x-1)*(x*x-4)

cnt=[0,0,0]
for K in (1,3,5,7,1055,3*5*7*11):
    r0=next(r for r in (1,3,5,7) if K*r%8==7)
    for e in (0,1):
        for x in range(-500,501):
            R=4*K*(2**e*abs(P(x))+r0)
            assert R>0 and val(R,2)==2 and R//4%8==7
            cnt[0]+=1
        for p in ps:
            for l in range(1,13):
                for a in range(-10,11):
                    if not a or a%p==0: continue
                    x=Q(a,p**l)
                    for sign in (-1,1):
                        R=4*K*(2**e*sign*P(x)+r0)
                        expected=(2+e if p==2 else val(K,p))-5*l
                        v=val(R,p)
                        assert v==expected<0
                        assert v%2==(l-(e if p==2 else val(K,p)))%2
                        cnt[1]+=1
        for x in range(-20,21):
            R=4*K*(2**e*abs(P(x))+r0)
            L=4*prod(p**(v//2+1) for p,v in factorint(R).items() if p!=2 and v%2)
            d=4*L+1; res=L//2
            m=isqrt(R*d*d); m-=(m-res)%L
            M=Q(m,d); b=(R-M*M)**2/R
            assert 0<b<1 and val(b,2)==4
            unit=b/16
            assert unit.numerator*pow(unit.denominator,-1,8)%8==7
            assert isqrt(b.denominator)**2==b.denominator
            cnt[2]+=1
print(cnt)
assert cnt==[12012,57024,492]
