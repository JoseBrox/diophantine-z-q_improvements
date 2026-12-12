"""Finite-field check for 39 ruling signs with a single plus at 3571.

Place this file beside rulings35.py. The main counting proof does not
require enumeration of these signs. Use Python 3.12 and SymPy.
"""
from pathlib import Path
from runpy import run_path
from itertools import combinations

src = Path(__file__).with_name('rulings35.py')
plan = run_path(str(src))
PERIOD, ORDERS = plan['PERIOD'], plan['ORDERS']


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
    # One bit per odd residue in the common period, 1 for +1.
    N=PERIOD//2
    assert N%len(values)==0
    bits=int(''.join('1' if c==1 else '0' for c in values[::-1]),2)
    length=len(values)
    while length<N:
        bits |= bits<<length
        length *= 2
    return bits & ((1<<N)-1), leg(7), depth


def check():
    N=PERIOD//2
    all_bits=(1<<N)-1
    states={(i,s,t):all_bits for i in (1,2,3) for s in (-1,1) for t in (0,1)}
    for j,(q,e) in enumerate(ORDERS):
        a,b=list(combinations((1,2,3),2))[j//13]
        bits,seven,h=signs(q,e)
        for i,s,t in states:
            if i==a or i==b:
                # Legendre of -(1+r_j)/(q(1-r_j)) is +1 at a,
                # -1 at b. The character of ell is positive only at 3571.
                target=(1 if i==a else -1)*s*seven**t*(1 if q==3571 else -1)
                states[i,s,t] &= bits if target==1 else all_bits^bits
        count=sum(bits.bit_count() for bits in states.values())
        print(q,e,h,a,b,count,flush=True)
    assert ORDERS[25][0]==3571
    print('remaining states',count)
    assert count==0


if __name__=='__main__':
    check()
