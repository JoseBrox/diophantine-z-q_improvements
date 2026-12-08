from fractions import Fraction as F

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def inv(a):
    n=a[0]**2-2*a[1]**2
    return (a[0]/n,-a[1]/n)
def div(a,b):return mul(a,inv(b))
def scale(a,n):return tuple(x*n for x in a)
D=(F(11),F(-6));R=((F(1),F(1)),(F(0),F(2)))
def plus(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and y==neg(v):return None
    if x==u:
        assert y==v
        l=div(sub(scale(mul(x,x),3),D),scale(y,2))
    else:l=div(sub(v,y),sub(u,x))
    w=sub(sub(mul(l,l),x),u)
    return w,sub(mul(l,sub(x,w)),y)
def vp(n):
    if n==0:return float('inf')
    a,b=abs(n.numerator),n.denominator
    return (a&-a).bit_length()-(b&-b).bit_length()
def square2(n):
    if n==0:return False
    v=vp(n);u=n/F(2)**v
    return v%2==0 and u.numerator*pow(u.denominator,-1,8)%8==1

e=F(1,1000);d=3*e/(2*(1-e));g=F(1001,2997)
margin=F(3,2)-12*d-(F(3,2)+d)/6-((F(5,6))*(F(3,2)+d)+1+d)*g
assert margin==F(1435058,2994003)>0
P,Q=67,72
weights=[max(Q+m*b,P+m*a) for (a,b),m in zip([(8,2),(10,6),(2,0),(6,4)],[1,1,2,2])]
N=sum(weights);J=2*N+max(P+12,Q);K=max(Q+J,2*P+12+2*N);rad=2*K+2*(2*Q+4);env=2*((rad+3)//4)
assert (weights,N,J,K,rad,env)==([75,78,72,80],305,689,761,1818,910)
assert 1+128*(1+8+P+Q+18+env)==137729
A=None
for m in range(1,33):
    A=plus(A,R);s=div(A[1],A[0]);T=2*s[1]
    assert vp(T)==(2 if m%2 else -vp(F(m)))
    for B in (8,16,24,80,800):
        assert square2(F(B+16+m**6)+T**6)
print('margin',margin,'degree',137729,'32 actual slope valuations; 160 dyadic-square fixtures passed')
