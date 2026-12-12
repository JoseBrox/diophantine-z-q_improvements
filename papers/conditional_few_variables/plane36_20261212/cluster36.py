"""Exact incidences and small-prime residues for the plane of 12 December 2026."""
from fractions import Fraction as F
from itertools import combinations as pairs,product
from check36 import mul as scalar, xR, yR, d0, r as rho, mu, nu, alpha, weight

def val(x,q):
    if not x:return 10000
    x=F(x)
    a,b=x.numerator,x.denominator
    e=0
    while a%q==0:a//=q; e+=1
    while b%q==0:b//=q; e-=1
    return e

def check(q,ae,de,record=False):
    a=[F(0)]+[1+F(q)**(2*i) for i in ae]
    s,t,r,w=[F(q)**(2*i) for i in de]
    d=[F(0),s,t,s+r,t+w]
    E=list(pairs(range(5),2))
    def P(i,j):
        z=(d[j]-d[i])/(a[i]-a[j])
        return (z,d[i]+a[i]*z)
    pts={ij:P(*ij) for ij in E}
    def dir(i,j):
        (z,y),(v,u)=(pts[k] for k in (i,j))
        return (u-y)/(v-z)
    diag=((1,3),(2,4))
    try:
        g=-1/dir(*diag)
    except ZeroDivisionError:return False
    if val(g,q)<10:return False
    det,mix,dirv=[],[],[]
    for i,j in E:
        det.append(val(a[i]-a[j],q))
        z,y=P(i,j)
        for k in range(5):
            if k not in [i,j]:mix.append(val(y-z*a[k]-d[k],q))
    for i,j in pairs(E,2):
        if len(set(i+j))!=4 or (i,j)==diag:continue
        try:b=dir(i,j)
        except ZeroDivisionError:return False
        for ai in a:dirv.append(val(b-ai,q))
        if val(g*b,q)<3:return False
    weights=[*det,*mix,*dirv]
    if min(weights)<-100 or max(weights)>100 or any(v%2 for v in weights):return False
    if record:
        print(q,ae,de,'v beta',val(g,q),'pairs',sorted(set(det)),'triangles',sorted(set(mix)),'diagonals',sorted(set(dirv)))
    return a,d,pts,g

def exact(q,m):
    """m is the perturbation depth, odd and large."""
    ae,de=(2,6,3,4),(1,5,22,27)
    a,d,pts,g=check(q,ae,de,True)
    H=F(q)**m
    E=list(pts)
    Lc=-q-H*(pts[1,3][0]+g*pts[1,3][1])
    curves={}
    for i,j in pairs(E,2):
        if len(set(i+j))!=4:continue
        if (i,j)==((1,3),(2,4)):continue
        (z,y),(v,u)=(pts[k] for k in (i,j))
        b=(u-y)/(v-z)
        curves['D',i,j]=(b,H*(y-z*b)-b*q)
    for i in E:
        z,y=pts[i]
        for k in range(5):
            if k in i:continue
            b=a[k]
            curves['G',i,k]=(b,H*(y-z*b)-b*q)
            c=d[k]*H-a[k]*q
            curves['N',i,k]=((H*y-c)/(q+H*z),c)
    assert len(curves)==74
    minv={}
    def polyv(a,b,n):
        # A(f)=a f+b. If leading orders tie, need to certify the tied F is not exactly the pole.
        x=val(a,q)+n
        y=val(b,q)
        if x==y:
            rat=-b/a/(F(q)**n)
            r=rat.numerator*pow(rat.denominator,-1,q)%q
            assert pow(r,(q-1)//2,q)==1,(n,a,b,rat,r)
        return min(x,y)
    stats=[]
    for key,(a0,b0) in curves.items():
        typ=key[0]+('*' if key[0]!='D' and key[-1]==0 else '')
        for n in [-m-100,-33,-3,-1,1,3,11,m+20]:
            vv=[polyv(a0-a[i],b0-d[i]*H+a[i]*q,n) for i in range(5)]
            assert all(v%2 for v in vv),(key,n,vv)
            l=polyv(1+g*a0,Lc+g*b0,n)
            assert l==min(n,1),(key,n,l)
            # Ignore the nonzero constants used in splitting the two products.
            b=l-1
            base=sum(vv[1:])-2*l-vv[0]-b
            assert base%2
            s= -1 if typ.endswith('*') else 1
            minv[typ]=min(minv.get(typ,999999),s*(base+400))
            assert base+400>300 if s==1 else base+400<-300,(key,n,vv,base)
            stats.append(vv[0]-b)
    print(q,'curves',len(curves),'min relative gaps',minv,'M/B min',min(stats))



def rem(x,q):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,q)%q


def residue(P,q):
    return tuple(rem(v,q) for v in P.parts())


def elliptic():
    # Order of [2]R and traces at odd multiples in the inert residue fields.
    for q,order in ((3,2),(19,10)):
        def add(P,Q):
            return ((P[0]+Q[0])%q,(P[1]+Q[1])%q)
        def neg(P):
            return (-P[0]%q,-P[1]%q)
        def sub(P,Q):
            return add(P,neg(Q))
        def mul(P,Q):
            a,b=P
            u,v=Q
            return ((a*u+2*b*v)%q,(a*v+b*u)%q)
        def inv(P):
            a,b=P
            e=pow((a*a-2*b*b)%q,-1,q)
            return (a*e%q,-b*e%q)
        def square(P):
            return mul(P,P)
        D=square(residue(d0,q))
        def plus(P,Q):
            if P is None:return Q
            if Q is None:return P
            x,y=P
            z,w=Q
            if x==z and y==neg(w):return None
            if x==z:
                h=mul(sub(mul((3,0),square(x)),D),inv(add(y,y)))
            else:
                h=mul(sub(y,w),inv(sub(x,z)))
            u=sub(square(h),add(x,z))
            v=sub(mul(h,sub(x,u)),y)
            assert square(v)==mul(u,sub(square(u),D))
            return u,v
        R=(residue(xR,q),residue(yR,q))
        step=plus(R,R)
        H=step
        odds=[]
        for i in range(1,order):
            assert H is not None
            if i%2:
                odds.append(2*mul(H[0],inv(residue(d0,q)))[0]%q)
            H=plus(H,step)
        assert H is None
        print('prime',q,'order of [2]R',order,'odd traces',odds)
        if q==19:
            assert set(odds)=={6,17} and all(pow(t,9,q)==1 for t in odds)
    x4=scalar(4,(xR,yR),d0*d0)[0]
    trace=(x4/d0).trace()
    assert min(val(x4.a,3),val(x4.b,3))==val(trace,3)==-2 and rem(9*trace,3)==2
    print('3-adic order and leading trace of [4]R',val(trace,3),rem(9*trace,3))


def flags():
    def bar(x):
        return x.__class__(x.a,-x.b)
    def table(t):
        return (mu,t*t,-1/(t*t),-mu)
    ratios=table(nu/mu)
    for i,j in product(range(4),repeat=2):
        test=ratios[i]+bar(ratios[j])
        assert (test.a==0 and test.b==0)==((i,j) in ((0,3),(3,0)))
    for direction,left,right in product((mu,rho),(mu,nu),(mu,nu)):
        x=left*direction/alpha+bar(right*direction/alpha)
        assert x.a or x.b
    for sgn in (-1,1):
        for a,b,w,v in ((nu,bar(mu),weight,bar(weight)),(bar(nu),mu,bar(weight),weight)):
            z=w+sgn*v*a/b
            assert z.a or z.b
    print('leading flag pairs 16, projection tests 8, reference tests 4')


def pressure():
    count=0
    for b,D,r,v in product(range(-4,5),range(-9,10,2),range(-16,17),range(-16,17)):
        if 2*min(2*b,r+v)<D+2*min(2*v,2*r-D):
            assert 4*(r-b)>D and 4*(v-b)>-D
        count+=1
    print('finite determinant-pressure profiles',count)


if __name__=='__main__':
    elliptic()
    for p in (3,19):
        exact(p,1501)
    flags()
    pressure()
