"""Generate and check the linear-in-anchor coefficient prescriptions."""
import argparse
from collections import Counter
import hashlib
from itertools import combinations_with_replacement
import json
from pathlib import Path
from math import comb


INPUTS = {
    47: '1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586',
    49: '47f73f208e3821d09dc563dc5b9a68ccc3650bab8e9446921090123aa0135fc4',
}


def shifts(n):
    if n == 47:
        ones = [8,9,10,11,16,17,18,19,39,46]
        twos = [12,13,26,40,41,42,43,44,45,47]
    else:
        ones = [8,28,41,48]
        twos = [42,43,44,45,46,47,49]
    return {**dict.fromkeys(ones,1), **dict.fromkeys(twos,2)}


def unpack(obj):
    return {r['name']: [(t['parameterPower'],tuple(t['monomial']),int(t['coefficient']))
                         for t in r['terms']] for r in obj['residuals']}


def rechart(source):
    n=source['variables']
    delta=n-47
    rows=unpack(source)
    for side,root,i,r,k,j in [('left',-4,40,42,44,46),('right',4,41,43,45,47)]:
        i,r,k,j=(t+delta for t in (i,r,k,j))
        rows['contact.'+side+'Square']=[(0,(r,),1),(0,(i,i),-1),(0,(i,),-2*root)]
        rows['contact.'+side+'Fourth']=[(0,(k,),1),(0,(r,),33),(0,(r,r),-1)]
        # k = (r+16)^2 - 65(r+16) + 784 = r^2 - 33r.
        value=[(0,(k,k),-1),(0,(k,),720)]
        if side=='left':
            rows['contact.leftScaledValue']=value+[(0,(39+delta,j),1)]
        else:
            rows['contact.rightValue']=value+[(0,(k,j),1),(0,(r,j),65),(0,(j,),256)]
    height='height.linearTrace' if n==47 else 'height.M'
    i=40+delta
    rest=[(p,m,2*c) for p,m,c in rows[height] if m!=(i,) and p==0]
    rows[height]=[(1,(),-2),(0,(i,),1),(0,(i+1,),1)]+rest
    weights=shifts(n)
    out={}
    for name,row in rows.items():
        terms=[(4*p+sum(weights.get(i,0) for i in m),m,c) for p,m,c in row]
        smallest=min(p for p,m,c in terms)
        out[name]=[(p-smallest,m,c) for p,m,c in terms]
    return out


def expand(rows,ordered):
    sums=Counter()
    for terms in rows.values():
        if ordered:
            for p,m,c in terms:
                for q,k,d in terms:
                    sums[tuple(sorted(m+k)),p+q]+=c*d
        else:
            for i,j in combinations_with_replacement(range(len(terms)),2):
                p,m,c=terms[i]
                q,k,d=terms[j]
                sums[tuple(sorted(m+k)),p+q]+=(1 if i==j else 2)*c*d
    return {key:c for key,c in sums.items() if c}


def specialize(poly,parameter):
    result=Counter()
    for (m,p),c in poly.items():
        result[m]+=c*parameter**p
    return {m:c for m,c in result.items() if c}


def run(path,outdir):
    raw=path.read_bytes()
    source=json.loads(raw)
    n=source['variables']
    assert hashlib.sha256(raw).hexdigest()==INPUTS[n]
    rows=rechart(source)
    poly=expand(rows,True)
    assert poly==expand(rows,False)
    old=expand(unpack(source),False)
    assert {(p,c) for (m,p),c in poly.items() if m==(1,1,1,1)}=={(0,1)}
    by_monomial=Counter()
    for (m,p),c in poly.items():
        by_monomial[m]+=abs(c)
    assert max(map(len,by_monomial))==4
    assert {i for m in by_monomial for i in m}==set(range(1,n+1))
    assert max(p for m,p in poly)==4 and max(by_monomial.values())==518401
    # Certify dominance on the entire real ray T >= start by shifting T = start + t.
    start=3 if n==47 else 5
    candidate=(0,0,8,0,19208) if n==47 else (0,0,0,0,4225)
    witness=(5,7,13,13) if n==47 else (45,45,49,49)
    assert tuple(poly.get((witness,p),0) for p in range(5))==candidate
    for m in by_monomial:
        for sign in (-1,1):
            difference=[candidate[p]-sign*poly.get((m,p),0) for p in range(5)]
            for power in range(5):
                shifted=sum(comb(k,power)*start**(k-power)*difference[k] for k in range(power,5))
                assert shifted>=0
    cases={}
    for t in [3,17,257,65537]:
        coeff=specialize(poly,t)
        prev=specialize(old,t**4-16)
        cases[str(t)]={'monomials':len(coeff),'max_abs':max(map(abs,coeff.values())),
                       'new_bits':max(map(abs,coeff.values())).bit_length(),
                       'old_bits':max(map(abs,prev.values())).bit_length()}
    leading=max(abs(c) for (m,p),c in poly.items() if p==4)
    receipt={'variables':n,'degree':4,'rows':len(rows),'max_coefficient_l1':518401,
             'max_abs_leading_T4_coefficient':leading,'exact_height_from_T':start,
             'height_polynomial_low_to_high':candidate,'cases':cases}
    print(json.dumps(receipt,indent=2))
    if outdir:
        obj={'variables':n,'input':1,'parameter':'T','parent_B':'T^4-16','residuals':[
            {'name':k,'terms':[{'coefficient':str(c),'monomial':list(m),'parameterPower':p}
                               for p,m,c in v]} for k,v in rows.items()]}
        (outdir/f'system-{n}.json').write_text(json.dumps(obj,indent=2)+'\n')
        (outdir/f'receipt-{n}.json').write_text(json.dumps(receipt,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pinned_systems',nargs='+',type=Path)
    parser.add_argument('--write',type=Path)
    args=parser.parse_args()
    for path in args.pinned_systems:
        run(path,args.write)
