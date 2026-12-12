"""Direct 11-prime ruling exclusion with 7560 states.

Run Python 3.12. Uses integer arithmetic only.
"""
PERIOD = 1260
# q, order of R, pair of indices, Legendre sign of the unit part of ell
TABLE = (
    (11,10,(1,3),1),      (19,20,(1,2),1),
    (43,42,(1,3),-1),     (59,60,(2,3),1),
    (83,84,(1,2),-1),     (139,140,(1,2),-1),
    (211,210,(1,3),1),    (251,252,(2,3),1),
    (419,420,(2,3),-1),   (1259,1260,(2,3),-1),
    (3571,210,(1,3),1),
)


def curve(q):
    def sub(a,b):
        return (a[0]-b[0])%q, (a[1]-b[1])%q
    def mul(a,b):
        return (a[0]*b[0]+2*a[1]*b[1])%q, (a[1]*b[0]+a[0]*b[1])%q
    def scale(u,a):
        return u*a[0]%q, u*a[1]%q
    def nm(a):
        return (a[0]*a[0]-2*a[1]*a[1])%q
    def div(a,b):
        return mul(a,scale(pow(nm(b),-1,q),(b[0],-b[1])))
    def power(a,e):
        b = 1,0
        while e:
            if e&1:
                b = mul(b,a)
            a = mul(a,a)
            e //= 2
        return b
    d=(3,q-1)
    D=mul(d,d)
    R=((1,1),(0,2))
    def plus(P,Q):
        if P is None or Q is None:
            return P or Q
        a,b = P
        u,v = Q
        if a==u:
            if b==scale(-1,v):
                return None
            assert b==v
            L=div(sub(scale(3,mul(a,a)),D),scale(2,b))
        else:
            L=div(sub(b,v),sub(a,u))
        w=sub(sub(mul(L,L),a),u)
        return w,sub(mul(L,sub(a,w)),b)
    def times(n):
        X,Y=None,R
        while n:
            if n&1:
                X=plus(X,Y)
            n //= 2
            if n:
                Y=plus(Y,Y)
        return X
    return R, d, mul, div, nm, power, plus, times, sub


def formal_lead(q,e):
    # At (e-1)R the chord through R has polar slope; its reciprocal
    # has the same leading coefficient as -x/y at [e]R.
    for depth in (3,6,12):
        R,d,mul,div,nm,power,plus,times,sub = curve(q**depth)
        P=times(e-1)
        z=div(sub(P[0],R[0]),sub(P[1],R[1]))
        if z!=(0,0):
            r=0
            while z[0]%q==z[1]%q==0:
                z=(z[0]//q,z[1]//q)
                r+=1
            assert 0<r<depth
            return r,(z[0]%q,z[1]%q)
    raise AssertionError('increase formal precision')


def signs(q,e):
    R,d,mul,div,nm,power,plus,times,sub = curve(q)
    def leg(a):
        r=pow(a,(q-1)//2,q)
        assert r in (1,q-1)
        return 1 if r==1 else -1
    P,step=R,plus(R,R)
    values=[]
    depth=0
    for m in range(1,e,2):
        x,y=P
        assert nm(x) and m<e
        # This is the character of Nm(f_c), since f_c^2=x/theta.
        c=power(div(x,R[0]),(q*q-1)//4)
        assert c in ((1,0),(q-1,0))
        c=1 if c[0]==1 else -1
        if y!=(0,0):
            s=div(y,x)
        else:
            assert 2*m==e and x[0] and x[1]
            depth,z=formal_lead(q,e)
            # d z has the leading direction of S(C) at +/-d.
            s=mul(d,z)
        values.append(c*leg(nm(s)))
        P=plus(P,step)
    assert P==R and values==values[::-1]
    return values,leg(7),depth


def check():
    active = {(i,s,t,m) for i in (1,2,3) for s in (-1,1) for t in (0,1)
              for m in range(1,PERIOD,2)}
    assert len(active)==7560
    for q,e,(a,b),c in TABLE:
        assert q%8==3 and q>7 and all(q%p for p in range(2,q) if p*p<=q)
        assert e%2==0 and PERIOD%e==0 and c in (-1,1)
        R,d,mul,div,nm,power,plus,times,sub = curve(q)
        assert times(e) is None and all(times(e//r) is not None
                                        for r in range(2,e+1) if e%r==0)
        values,seven,h=signs(q,e)
        # Legendre of -(1+r_j)/(q(1-r_j)) is +1 at a,
        # -1 at b. The character of ell is c.
        active = {(i,s,t,m) for i,s,t,m in active if i not in (a,b) or
                  s*c*seven**t*values[(m%e)//2]==(1 if i==a else -1)}
        print(q,e,h,a,b,c,len(active))
    assert not active


if __name__=='__main__':
    check()
