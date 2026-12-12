"""Finite consistency checks for the specified 20-coordinate construction.

All arithmetic is exact. The large graph checks are deterministic fixtures,
not a replacement for the arbitrary-size contraction in graph.md.
"""
from itertools import product,combinations
from math import prod
from random import Random
import runpy
from pathlib import Path

def parity(x): return x.bit_count() & 1
def bit(x,i): return (x>>i)&1
def rank(rows):
    pivots={}
    for x in rows:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()]=x
    return len(pivots)
def mon(res,edges):
    n=len(res)
    for i,(r,a) in enumerate(zip(res,edges)):
        assert bit(a,i)==0
        row=a^(parity(a)<<i)
        y=int(r in (3,7))
        z=int(r in (3,5))
        yield row ^ (y<<(n+i))
        yield (row<<n) ^ (y<<(n+i)) ^ (z<<i)

def genus(res,edges,S):
    assert prod(res[i] for i in S)%4==1
    rows=[]
    for i in S:
        a=sum(bit(edges[i],j)<<k for k,j in enumerate(S))
        a ^= parity(a)<<S.index(i)
        a &= (1<<(len(S)-1))-1
        a |= int(res[i] in (3,5))<<(len(S)-1)
        rows.append(a)
    return int(rank(rows)==len(S))
def partitions(S):
    if not S:
        yield []
        return
    for part in partitions(S[1:]):
        yield [[S[0]]]+part
        for i in range(len(part)):
            yield part[:i]+[[S[0]]+part[i]]+part[i+1:]
res0=[7,3,3,3]
edges0=[12,9,10,0]
labels=[(0,1),(1,0),(1,1),(0,0)]
def vec(group):
    return sum((labels[j][0]<<i)+(labels[j][1]<<(len(group)+i)) for i,j in enumerate(group))
rows=list(mon(res0,edges0))
assert vec(range(4))==0x56
assert rank(rows)==7 and all(parity(row&0x56)==0 for row in rows)
partitions0=[]
products=[]
for part in partitions([0,1,2,3]):
    rs=sorted(prod(res0[i] for i in T)%8 for T in part)
    if rs!=[1]*(len(rs)-1)+[5]: continue
    partitions0.append(part)
    products.append(prod(genus(res0,edges0,T) for T in part))
assert products==[1,1,0,1] and sum(products)%2
print('Collapsed Monsky rank and vector:',rank(rows),hex(vec(range(4))))
print('TYZ partitions and products:',list(zip(partitions0,products)))

random=Random(56719)
def randombit():return random.randrange(2)
def large_case(s):
    # Arbitrary scalar residues multiplying to 3 mod8, with first =3.
    rs=[3]+[random.choice([1,3,5,7]) for _ in range(max(0,s-2))]
    if s>=2: rs.append(3*prod(rs)%8)
    assert prod(rs)%8==3
    res=[7,3,3]+[1]*21+rs
    original=[[j]+list(range(3+7*j,10+7*j)) for j in range(3)]+[list(range(24,len(res)))]
    group=[0]*len(res)
    for i,ls in enumerate(original):
        for v in ls: group[v]=i
    edges=[0]*len(res)
    def link(p,q,b):
        assert p!=q
        r=b^((res[p]%4==3)&(res[q]%4==3))
        edges[p] |= b<<q
        edges[q] |= r<<p
    for O in original:
        for i,j in combinations(O,2): link(i,j,randombit())
    # Every old scalar row has common cross bit equal to its star degree.
    for p in original[3]:
        for O in original[:3]:
            link(p,O[0],(s-1)%2 if p==24 else 1)
    # Choose cross matrices with the required centre and leaf sums.
    for i,j in combinations(range(3),2):
        A,B=original[i],original[j]
        for p,q in product(A[:-1],B[:-1]):link(p,q,randombit())
        def required(p,i,j):
            K=original[j]
            target=bit(edges0[i],j) if p==i else sum(bit(edges[p],q) for q in original[3])%2
            return target^parity(edges[p]&sum(1<<q for q in K))
        for p in A[:-1]: link(p,B[-1],required(p,i,j))
        for q in B[:-1]:link(q,A[-1],required(q,j,i))
        link(A[-1],B[-1],required(A[-1],i,j))
        assert not required(B[-1],j,i)
    # Add all subdivisions and bare vertices explicitly.
    for i,O in enumerate(original):
        for leaf in O[1:]+([None]*5 if i!=3 else []):
            v=len(res)
            res.append(1)
            group.append(i)
            edges.append(0)
            link(v,O[0],1)
            if leaf is not None:link(v,leaf,1)
    for i,j in combinations(range(len(res)),2):
        assert bit(edges[i],j)^bit(edges[j],i)==int(res[i]%4==res[j]%4==3)
    v=vec(group)
    rows=list(mon(res,edges))
    assert rank(rows)==2*len(res)-1
    assert all(not parity(row&v) for row in rows)
    # Every unbroken block individually has the reduced determinant.
    for part,expected in zip(partitions0,products):
        result=1
        for block in part:
            S=[i for i,j in enumerate(group) if j in block]
            g=genus(res,edges,S)
            assert g==genus(res0,edges0,block)
            result*=g
        assert result==expected
    return len(res)
print('Explicit lifted graph sizes:',[large_case(s) for s in (1,2,3,5,8,12,25,40)])
# Norm fibers at the odd small primes and angular lifts at 2.
for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
    allowed={(a*a+b*b)%p for a,b in product(range(p),repeat=2)
             if all(((a+e)**2+b*b)%p for e in (-1,0,1))}
    assert allowed==({1,4} if p==5 else set(range(1,p)))
def v2(x):
    assert x>0
    return (x&-x).bit_length()-1
norms={}
for a in (1,5,9,13):
    val=(v2((a+1)**2+16),v2((a-1)**2+16))
    assert max(val)<=5
    norms[(a*a+16)%32]=val
assert set(norms)=={1,9,17,25}
print('Dyadic lifts:',norms)
roots=(0,32,76832,-343)
assert [v2(abs(5-r)) for r in roots]==[0,0,0,2]
for p in (3,5,7):
    assert set(range(p))-{r%p for r in roots}
# Sample all valuations to depth 12 including t_i ties. None of the
# parity conclusions depend on truncating the rational parameters.
for f in range(-11,12,2):
    for a,b,t in product(range(-31,11),range(-31,11),range(-22,12)):
        u=2*min(-5*abs(f),2*a)
        v=2*u+2*min(-5*abs(f),2*b)
        assert v<u<0
        vals=[t]+[min(t+f,x) for x in (u,v) if t+f!=x]
        assert any(x<0 and x%2==0 for x in vals)
for d in range(1,202,2):
    for k in (1,32,64):
        for v in range(-7,1):
            e=k-1
            cj=max(4*e,-2*d)
            corr=(1-8*k)*d+2*(v+cj)
            assert 2*max(0,-corr)>d
        assert (1-8*k)*d+2*(2002*d-2*d)>0
assert (1-8*64)*1000+2*(10**6-260-2001)>=3
for dv,dr in ((-420,230),(-420,220),(-7,4),(-7,3)):
    assert dv+500-2>=8
    assert dv+501+2*(dr+2)<=1000
    assert any((e+dr)%4 for e in (1,2,3))
# Core clip in unramified slots and the dyadic integer ring.
for base in (1-420+500,-7+500):
    assert base%2
for a,b,r in product(range(1,8,2),range(8),range(1,8,2)):
    x,y=r*(a*a+2*b*b),2*r*a*b
    assert (x%2,y%2)==(1,0)
    assert ((1+x*x+2*y*y)%4,(2*x*y)%4)==(2,0)
# Pell congruences, scalar cancellation and normalized leading powers.
for p in (5,7,11,13):
    n=1+p
    y,z=1,0
    for j in range(1,81):
        y,z=n*y+(n*n-1)*z,y+n*z
        m=y-1+(n-1)*z
        assert (m+z)*(m+z+2)-2*n*z*(m+z+1)+z*z==0
        def vp(s):
            k=0
            while s%p==0: k+=1;s//=p
            return k
        assert vp(z)==vp(j)
        if vp(z)>=2: assert vp(m)==vp(z)+1
for f in range(1,16,2):
    for u,v in ((-10*f,-30*f),(-12*f,-40*f)):
        t0,t1,t2=-2*f,u,v
        d=3*f+7*(t0+t1+t2)
        r2=-4*f+v-u-8*t0-6*t1-8*t2
        assert d+r2==f
assert -21+8+6+8==1
print('Local, scalar and Pell checks passed.')
here=Path(__file__).resolve().parent
for item in (here.parents[2]/'docs/audits/compact_quartics_20261212/saturation_check.py',here/'degree.py'):
    runpy.run_path(str(item),run_name='__main__')
