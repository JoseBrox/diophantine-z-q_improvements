"""Reproduce the specified sextic from the 138 stored parent quadrics."""
import json
from pathlib import Path
import sys
from math import gcd
from functools import reduce
from hashlib import sha256
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'sextic_family94_20261212'))
data = (HERE / 'system138.json').read_bytes()
assert sha256(data).hexdigest() == 'd15f0fd58a8e4af8776bdf6ab0e2565030743a917f496b606eec754cb1ec01e0'
src = json.loads(data)
names = src['coordinates']
X = [None] + list(sp.symbols(' '.join(names)))
globals().update({str(t): t for t in X[1:]})
c, y = x155, x156
base = {}
for i, row in enumerate(src['residuals']):
    assert all(t['parameterPower'] == 0 for t in row['terms'])
    base[i] = sum(sp.Integer(t['coefficient'])*sp.prod(X[k] for k in t['monomial'])
                  for t in row['terms'])

def pair(name):
    return sp.symbols(name+'a '+name+'b')

def mul(v, w):
    a,b = v
    d,e = w
    return (a*d+2*b*e, a*e+b*d)

def add(*terms):
    return tuple(map(sum, zip(*terms)))

def sc(a, v):
    return tuple(a*b for b in v)

def bar(v):
    return v[0], -v[1]

def put(rows, i, v):
    rows[i], rows[i+1] = map(sp.expand, v)

def graph(rows, j, x):
    f = rows.pop(j)
    a = f.coeff(x)
    b = f.subs(x, 0)
    assert a != 0 and not a.free_symbols and sp.expand(a*x+b-f)==0
    return {x:-b/a}

def transform():
    T = base.copy()
    # First replace both five-equation pole blocks by cubic equations.
    for j,k,name in [(21,9, 'ordinary'),(101,9*193**17,'scalar')]:
        u,v,w,p,q = sp.symbols(' '.join(name+'Pole_'+s for s in 'UVWpq'))
        d, s = (7*c, ordinaryS) if j==21 else (7*x86, ScS)
        assert T[j+3] == sp.expand(k*(u*v-s**2)+d)
        for i in range(j,j+5):
            del T[i]
        T[j] = k*(v*w-s**2)+d
        T[j+1] = k*(u**2-v**2)-d*p**2
        T[j+2] = k*(u**2-w**2)-d*q**2
    # The sextic list identities also cover an exact marked position.
    for j in [14,17,112]:
        i = [14,17,112].index(j)
        d,v = sp.symbols(f'contact{i}_root contact{i}_partial')
        assert T[j].coeff(v)==d
        T[j+1] = sp.expand(d*T[j+1]-T[j+1].coeff(v)*T.pop(j))
        assert not T[j+1].has(v)
    # Two cover resultants retaining the physical linear correction.
    T[107] = sp.expand((16*cover-25)*T[107]-outer_cover*T.pop(106))
    T[110] = sp.expand((16*outer_cover-25)*T[110]-c*T.pop(109))
    assert not T[107].has(inner_inv_weight) and not T[110].has(outer_linear_inv)
    # Remove gS by multiplying the H relation by the n-slope.
    put(T,71,add(mul(pair('ns'),(T[71],T[72])),
                 sc(-4,mul(pair('Lt'),(T.pop(69),T.pop(70))))))
    # Store only the reciprocal, which cannot vanish by rows 3 and 4.
    assert T.pop(26) == 193**2*x86*rinv-1
    inv = 193**2*rinv
    T[4] = sp.expand(inv*T[4].subs(x86,1/inv))
    # In the scalar receiver omit the constant 1 in the physical factor.
    # ScW now stores the two components of 1/Wprime, in the unscaled basis.
    prime=sp.Integer(193)
    wt=add(sc(prime**(-35)*rinv,(x50,2*x51)),
           sc(prime**(-20),mul(pair('Zratio'),pair('Zratio'))),
           sc(prime**(-6),mul(pair('Zerror'),pair('Zerror'))))
    for j,e in enumerate(wt,97):
        old = T[j].xreplace({x86:0,ScWa:0,ScWb:0,x50:x50/prime**15,x51:x51/prime**15})
        assert sp.expand(old + prime**20*e)==0
    put(T,97,add(mul(pair('ScW'),wt),(-1,0)))
    del T[99], T[100]
    for j in [101,102,103]:
        new = {x86:1/inv, ScS:(1+2*ScWa)/inv}
        for q in (scalarPole_U, scalarPole_V, sp.Symbol("scalarPole_W")):
            new[q]=q/inv
        T[j] = sp.expand(inv**2*T[j].xreplace(new))
    # The three d registers and the intermediate product are Laurent graphs.
    defs = {}
    for j,k in [(0,x37),(12,x157),(19,ordinaryNorm),(45,zda),(46,zdb),
                (51,pTa),(52,pTb),(53,pZa),(54,pZb),(73,H0Pa),(74,H0Pb),
                (81,H1Ma),(82,H1Mb),(87,H2Pa),(88,H2Pb)]:
        defs.update(graph(T,j,k))
    for j,m,k in [(29,c,'nd'),(37,c,'td'),(93,x157,'mmVG0VG1')]:
        if j==29:
            for a,x in enumerate(pair(k)):
                T[j+a],T[j+a-2] = T[j+a-2],T[j+a]
        for a,x in enumerate(pair(k)):
            f = T.pop(j+a)
            assert f.coeff(x)==m
            defs[x] = -f.subs(x,0)*(y if m==c else c**2)
    T = {j:sp.expand(f.xreplace(defs)) for j,f in T.items()}
    # A single pair substitutes for nG and zF in the third comparison.
    def chart(i):
        h,s,t = (pair(i+k) for k in 'hst')
        return sc(sp.Rational(1,49),mul((11,6),add(mul(h,add(s,sc(-1,t))),sc(-1,mul(t,t)))))
    ng = add(sc(y,chart('n')),sc(-1,pair('nF')))
    zf = add(chart('z'),sc(-c,pair('zG')))
    replace = dict(zip(pair('nG')+pair('zF'),ng+zf))
    for j in [31,32,47,48]:
        assert sp.expand(T.pop(j).xreplace(replace).subs(c,1/y))==0
    for j in [27,28,33,34,43,44,49,50]:
        T[j] = sp.expand(T[j].xreplace(replace))
    J = pair('joint')
    put(T,31,add(J,sc(-1,bar(ng)),sc(-1,zf)))
    for j in [75,76,79,80,83,84,85,86,89,90,91,92]:
        if T[j].has(*replace):
            new = T[j].xreplace(dict(zip(pair('nG')+pair('zF'),bar(J)+(0,0))))
            assert sp.expand((new.xreplace(dict(zip(J,add(bar(pair('nG')),pair('zF'))))))-T[j])==0
            T[j] = new
    assert not any(f.has(*defs,*replace,gSa,gSb,x86) for f in T.values())
    # Replace the translated chart by its cubic equations. In the 138
    # table the first reference square is divided by 193**15.
    import reference
    for j in [1,2,5,6,7,8,9,10]:
        del T[j]
    for j,e in enumerate(reference.reference_rows().values(),200):
        T[j]=e
    for j,xh in enumerate(reference.abscissa(),55):
        T[j]=sp.expand(T[j].subs(dict.fromkeys(pair("Zratio"),0))*(-1)+T[j]-xh)
    for j in [91,92]:
        T[j]=sp.expand(T[j].xreplace({x50:x50/193**15,x51:x51/193**15}))
    # Reduce VG1 and VG2 using the newly eliminated H-sum equations.
    for j,k,h in [(85,83,'H1P'),(91,89,'H2M')]:
        put(T,j,add((T[j],T[j+1]),sc(-c if j==85 else c,mul(pair(h),(T[k],T[k+1])))))
    return T

def canonical(f):
    terms = sp.Add.make_args(sp.expand(f))
    den = sp.ilcm(*(v.as_coeff_Mul()[0].q for v in terms)) if len(terms)>1 else terms[0].as_coeff_Mul()[0].q
    g = reduce(gcd, (int(den*v.as_coeff_Mul()[0]) for v in terms))
    return sp.expand(den*f/g)

def compile_rows():
    wt = {}
    for l in ['E0','E1','E2','H','exsq0','inputerror','tF','tG','zG','joint']:
        wt.update({k:1 for k in pair(l)})
    wt.update({k:2 for k in pair('VG0')})
    rows = {}
    power = {}
    for j,f in sorted(transform().items()):
        if j==11:
            assert f==c*y-1
            rows[j] = f
            continue
        low,high,values = -200,200,[]
        simple = sp.expand(f.subs(c,1/y))
        for t in sp.Add.make_args(simple):
            a = t.as_powers_dict()
            e = int(a.get(y,0)-a.get(c,0)+sum(wt.get(k,0)*v for k,v in a.items()))
            d = sum(int(v) for k,v in a.items() if k.is_Symbol and k not in (c,y))
            low,high = max(low,d-3-e),min(high,3-d-e)
            values.append((e,d,t.xreplace({y:1,c:1})))
        if low>high:
            raise ValueError((j,low,high,values[:15]))
        r = max(low,min(0,high))
        power[j] = r
        row = canonical(sum(u*(y**(e+r) if e+r>=0 else c**(-e-r)) for e,_,u in values))
        scaled = sp.expand(f.xreplace({k:y**w*k for k,w in wt.items()})*y**r).subs(c,1/y)
        ratio = sp.cancel(row.subs(c,1/y)/scaled)
        assert ratio.is_Rational and ratio != 0
        assert sp.expand(row.subs(c,1/y) - ratio*scaled)==0
        rows[j] = row
    # Final rational changes to reduce the coefficient sizes.
    balance = {rinv:193*rinv, x50:193**7*x50, x51:193**7*x51,
               ScWa:193**4*ScWa, ScWb:193**4*ScWb}
    rows = {j:canonical(sp.expand(f.xreplace(balance))) for j,f in rows.items()}
    return rows,power

def export():
    from collections import Counter
    from math import prod
    import reference
    from random import Random
    reference.certify()
    rows,powers = compile_rows()
    used = set.union(*(f.free_symbols for f in rows.values()))
    ordered = [v for v in X[1:] if v in used]+sorted(used-set(X[1:]),key=str)
    assert ordered[0]==x1 and len(ordered)==len(used)==99 and len(rows)==89
    lookup = {name:i for i,name in enumerate(ordered,1)}
    records, poly, counts = [], Counter(), Counter()
    for j,f in rows.items():
        terms = {}
        for e in sp.Add.make_args(f):
            a, mon = e.as_coeff_Mul()
            assert a and a.is_Integer
            m = tuple(sorted(lookup[v] for v,k in mon.as_powers_dict().items() if v!=1 for _ in range(k)))
            assert len(m)<=3 and m not in terms and a*prod(ordered[i-1] for i in m)==e
            terms[m]=int(a)
        counts[max(map(len,terms))]+=1
        assert gcd(*terms.values())==1
        for m,a in terms.items():
            for n,b in terms.items():
                poly[tuple(sorted(m+n))]+=a*b
        records.append(dict(row=j, shift=powers.get(j,0), terms=sorted(terms.items())))
    poly={m:b for m,b in sorted(poly.items()) if b}
    assert max(map(len,poly))==6 and set.union(*(set(m) for m in poly))==set(lookup.values())
    assert gcd(*poly.values())==1
    text=''.join(f'{a:+d}'+''.join('*x'+str(i) for i in m) for m,a in poly.items()).lstrip('+')+'\n'
    rng=Random(138099)
    for p in (2,3,7,193,311,359,1009):
        for _ in range(5):
            values=[None]+[rng.randrange(p) for _ in ordered]
            def evaluate(terms):
                return sum(a*prod(values[k] for k in m) for m,a in terms)%p
            assert evaluate(poly.items())==sum(evaluate(r['terms'])**2 for r in records)%p
    output=dict(variables=99,input=1,coordinates=list(map(str,ordered)),residuals=records)
    receipt=dict(variables=99,rows=89,degrees=dict(sorted(counts.items())),monomials=len(poly),
                 degree=6,content=1,max_bits=max(abs(a).bit_length() for a in poly.values()),
                 bytes=len(text),sha256=sha256(text.encode('ascii')).hexdigest())
    return {'system.json':json.dumps(output,separators=(',',':'))+'\n',
            'expanded-specified.txt':text,'census.json':json.dumps(receipt,indent=2)+'\n'}

if __name__=='__main__':
    artifacts = export()
    for name,payload in artifacts.items():
        if '--refresh' in sys.argv:
            (HERE / name).write_bytes(payload.encode('ascii'))
        assert (HERE / name).read_bytes() == payload.encode('ascii')
    print(artifacts['census.json'])
