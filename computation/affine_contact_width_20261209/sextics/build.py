"""Generate lower-width sextics from the pinned 40- and 42-coordinate systems."""
import argparse, hashlib, json
from collections import defaultdict, Counter
from itertools import product, combinations_with_replacement
from math import gcd
from pathlib import Path
from functools import reduce

# Polynomial keys give sorted old variable indices. Index zero denotes B.
def collect(it):
    h = defaultdict(int)
    for m,c in it:
        h[m] += c
    return {m:c for m,c in h.items() if c}
def add(*a): return collect(item for poly in a for item in poly.items())
def mul(a,b): return collect((tuple(sorted(m+n)),c*d) for m,c in a.items() for n,d in b.items())
def neg(a): return {m:-c for m,c in a.items()}
def var(i): return {(i,):1}
def sub(a,b): return add(a,neg(b))
def readrows(obj):
    return {r['name']:collect((tuple(sorted((0,)*t['parameterPower']+tuple(t['monomial']))), int(t['coefficient'])) for t in r['terms']) for r in obj['residuals']}
def writerows(R):
    return [{'name': name, 'terms':[{'coefficient':str(c),'monomial':[i for i in m if i],'parameterPower':m.count(0)} for m,c in sorted(f.items())]} for name,f in R.items()]
def fadd(a,b): return tuple(add(c,d) for c,d in zip(a,b))
def fsub(a,b): return tuple(sub(c,d) for c,d in zip(a,b))
def fmul(a,b):
    f,g=a
    h,k=b
    return add(mul(f,h),mul(g,k),mul(g,k)),add(mul(f,k),mul(g,h))
def fvar(i):return var(i),var(i+1)
def substitute(P,F):
    return collect((n,c*v) for m,c in P.items()
                   for n,v in reduce(mul,(F.get(i,var(i)) for i in m),{():1}).items())
def eliminate(obj,do_d=True,do_q=True):
    N=obj['variables']; sh=int(N==42); R=readrows(obj); gone=[]
    if do_q:
        Q=22+sh
        expr={}
        for j in [0,1]:
            f=R.pop(f'comparison.sum.{j}')
            assert f.pop((Q+j,))==1 and all(Q+j not in m for m in f)
            expr[Q+j]=neg(f)
        gone.extend([Q,Q+1])
        R={k:substitute(f,expr) for k,f in R.items()}
    if do_d:
        def take(n):return tuple(R.pop('joint.'+n+'.'+str(j)) for j in [0,1])
        first=take('firstProduct'); second=take('secondProduct'); scale=take('scale')
        A=fvar(6);Br=fadd(fadd(fvar(2),fvar(4)),A);st=fsub(fvar(8+sh),fvar(10+sh))
        for name,f in [('clearProduct',fsub(fmul(A,second),fmul(Br,first))),
                       ('clearScale',fadd(fmul(A,scale),fmul(st,first)))]:
            for j in [0,1]:
                R['joint.'+name+'.'+str(j)]=f[j]
        gone.extend([18+sh,19+sh])
    for f in R.values():
        assert all(not(set(m)&set(gone)) for m in f)
        assert all(len([i for i in m if i])<=3 for m in f)
    return R,gone

def eliminate_unit(obj):
    N=obj['variables']; sh=int(N==42)
    R,gone=eliminate(obj,False,True)
    unit=35+2*sh; inverse=unit-1
    zidx=14+sh; didx=18+sh
    A=fvar(6); a=({():1},{():1}); delta=({():-23},{():17})
    Br=fadd(fadd(fvar(2),fvar(4)),A)
    s=fvar(8+sh); t=fvar(10+sh); Y=fvar(12+sh); G=fvar(zidx); h=fvar(16+sh)
    u=var(unit); p=fadd(fadd(s,t),h)
    upair=(u,{}); x4=(var(26) if sh else mul(var(24),var(24)),{})
    for k in ['firstProduct','secondProduct','secant','scale']:
        for j in [0,1]: R.pop('joint.'+k+'.'+str(j))
    # In every surviving row replace old Z=B_r u G and old p_pole,q_pole by u times the new witnesses.
    oldZ=fmul(fmul(Br,upair),G)
    K={zidx+j:oldZ[j] for j in [0,1]}
    for i in [31+2*sh,32+2*sh]:K[i]=mul(u,var(i))
    R={name:substitute(f,K) for name,f in R.items()}
    R.pop('shared.unit')
    # Existing c=u^(-1) now disappears. Remove the least u-power per row.
    def normalize(f):
        terms=[(tuple(i for i in m if i not in (unit,inverse)),m.count(unit)-m.count(inverse),c) for m,c in f.items()]
        minimum=min(e for m,e,c in terms)
        return collect((tuple(sorted(m+(unit,)*(e-minimum))),c) for m,e,c in terms)
    R={name:normalize(f) for name,f in R.items()}
    # A,B_r are reciprocal up to a, which removes an apparent fourth degree.
    sec=fsub(fmul(delta,fadd(fmul(Br,Y),fmul(fmul(a,upair),G))),fsub(fmul(fsub(s,t),h),fmul(t,t)))
    prod=fsub(fmul(Br,fmul(p,Y)),fmul(a,fmul(upair,fmul(h,G))))
    sc=fsub(fadd(fmul(A,x4),fmul(fmul(delta,a),fmul(upair,fmul(Y,G)))),fmul(fmul(p,Y),fsub(s,t)))
    for name,pair in [('clearedProduct',prod),('clearedSecant',sec),('clearedScale',sc)]:
        for j in [0,1]:R['joint.'+name+'.'+str(j)]=pair[j]
    gone+= [didx,didx+1,inverse]
    assert R['commonScale.product'].get(())==7
    assert all(unit in m for m in R['commonScale.product'] if m)
    assert all(not set(m)&set(gone) and len([i for i in m if i])<=3 for f in R.values() for m in f)
    return R,gone


SOURCES = {40:'ad82af8bdcd8e6d6c96c9b7e34becfcfb1b22976e43436d34afc04147204d482',42:'85291998d6d7241d317f88cd55781c428177fc9e290bcff2b0029fde90dd9c67'}

def renumber(R,N,gone):
    live=[i for i in range(1,N+1) if i not in gone]
    lookup={i:j for j,i in enumerate(live,1)}; lookup[0]=0
    return {name:{tuple(lookup[i] for i in m):c for m,c in f.items()} for name,f in R.items()}

def specialize(f,B):
    return collect((tuple(i for i in m if i), c*B**m.count(0)) for m,c in f.items())

def replay(R,width):
    expanded=add(*(mul(f,f) for f in R.values()))
    other=defaultdict(int)
    for f in R.values():
        it=list(f.items())
        for i,j in combinations_with_replacement(range(len(it)),2):
            m,a=it[i]; n,b=it[j]
            other[tuple(sorted(m+n))]+=a*b*(1 if i==j else 2)
    assert expanded=={m:c for m,c in other.items() if c}
    cases={}
    for B in [1,9,65,257]:
        F=specialize(expanded,B)
        assert {i for m in F for i in m} == set(range(1,width+1))
        assert F[(1,1,1,1)]==1
        assert max(map(len,F))==6 and gcd(*F.values())==1
        cases[B]={'monomials':len(F),'max_bits':max(abs(c).bit_length() for c in F.values())}
    return {'total_variables':width,'degree':6,'rows':len(R),'row_degrees':dict(Counter(max(len([i for i in m if i]) for m in f) for f in R.values())),'fixture_results':cases}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pinned', type=Path, nargs='+')
    parser.add_argument('--write',type=Path)
    args=parser.parse_args()
    for path in args.pinned:
        data=path.read_bytes(); obj=json.loads(data); N=obj['variables']
        assert hashlib.sha256(data).hexdigest()==SOURCES[N]
        R,gone=eliminate_unit(obj)
        R=renumber(R,N,gone); width=N-len(gone); receipt=replay(R,width)
        print(json.dumps(receipt,indent=2))
        if args.write:
            out={'variables':width,'input':1,'parameter':'B','residuals':writerows(R)}
            (args.write/f'system-{width}.json').write_text(json.dumps(out,indent=2)+'\n')
            (args.write/f'receipt-{width}.json').write_text(json.dumps(receipt,indent=2)+'\n')

if __name__=='__main__':
    main()
