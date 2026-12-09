"""Independent row evaluations for the quartic and sextic fiber transformations.

Run with four authenticated parent systems followed by this package's directory.
"""
from fractions import Fraction as F
import hashlib
import json
from math import prod
from pathlib import Path
from random import Random
import sys


def load(path):
    return json.loads(Path(path).read_bytes())


def rows(system, x, parameter):
    return {
        r['name']: sum(int(t['coefficient'])*parameter**t['parameterPower']*
                       prod(x[i] for i in t['monomial']) for t in r['terms'])
        for r in system['residuals']
    }


def plus(a,b): return (a[0]+b[0], a[1]+b[1])
def minus(a,b): return (a[0]-b[0], a[1]-b[1])
def times(a,b): return (a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def scalar(k,a): return (k*a[0],k*a[1])
def over(a,b):
    v=F(1,b[0]**2-2*b[1]**2)
    return scalar(v,times(a,(b[0],-b[1])))


def audit_sextic(parent, new, rng):
    n=parent['variables']
    sh=int(n==42)
    shift=2*sh
    u_idx=35+shift
    pair=lambda xs,i:tuple(xs[i:i+2])
    def lookup(R, label):
        return tuple(R[label+'.'+str(i)] for i in [0,1])
    for iteration in range(10):
        old=[F(rng.randint(1,9)) for _ in range(n+1)]
        chosen=old.copy()
        B=rng.randint(1,150)
        u=chosen[u_idx]
        A=pair(old,6)
        S=pair(old,2)
        a=(1,1)
        Br=over(a,A)
        T=minus(minus(Br,A),S)
        chosen[4:6]=old[4:6]=T
        s,t=pair(old,8+sh),pair(old,10+sh)
        Y,G=pair(old,12+sh),pair(old,14+sh)
        h=pair(old,16+sh)
        p=plus(plus(s,t),h)
        old[14+sh:16+sh]=scalar(u,times(Br,G))
        d=over(times(p,Y),A)
        old[18+sh:20+sh]=d
        C=minus(s,S)
        qpos=22+sh
        old[qpos:qpos+2]=minus(scalar(2,times(C,C)),pair(old,qpos-2))
        old[u_idx-1]=1/u
        for i in [31+shift,32+shift]:
            old[i]=u*chosen[i]
        removed={18+sh,19+sh,qpos,qpos+1,u_idx-1}
        b=[None]+[chosen[i] for i in range(1,n+1) if i not in removed]
        R,N=rows(parent,old,B),rows(new,b,B)
        assert lookup(R,'reference.product')==(0,0)
        assert lookup(R,'comparison.sum')==lookup(R,'joint.firstProduct')==(0,0)
        assert R['shared.unit']==0
        # The old secant is expressed in a fixed multiple of its physical field basis.
        assert lookup(R,'joint.secant')==times((23,17),lookup(N,'joint.clearedSecant'))
        assert lookup(N,'joint.clearedScale')==times(A,lookup(R,'joint.scale'))
        assert lookup(N,'joint.clearedProduct')==times(A,lookup(R,'joint.secondProduct'))
        # For unchanged rows, compute the exact u factor from old monomial grades,
        # independently of the compiler; edited coordinates have the same grades
        # as in their reconstructed expressions and Q has grade zero.
        weights={u_idx:1,u_idx-1:-1,14+sh:1,15+sh:1,31+shift:1,32+shift:1}
        specs={r['name']:r for r in parent['residuals']}
        for k,v in N.items():
            if k.startswith('joint.cleared'): continue
            grade=min(sum(weights.get(i,0) for i in t['monomial']) for t in specs[k]['terms'])
            assert v*u**grade==R[k], (k,v,R[k],u,grade)
    return 10


def audit_quartic(parent,new,rng):
    n=parent['variables']
    di=n-47
    if n==47:
        ones=(8,9,10,11,16,17,18,19,39,46)
        twos=(12,13,26,40,41,42,43,44,45,47)
    else:
        ones=(8,28,41,48)
        twos=(42,43,44,45,46,47,49)
    W={**dict.fromkeys(ones,1),**dict.fromkeys(twos,2)}
    height='height.linearTrace' if n==47 else 'height.M'
    for T in (3,17,257):
        for _ in range(3):
            y=[0]+[F(rng.randint(-6,6),rng.randint(1,4)) for i in range(n)]
            z=[a*T**W.get(i,0) for i,a in enumerate(y)]
            old=z.copy()
            i=40+di
            x,y_actual=z[i]-4,z[i+1]+4
            old[i],old[i+1]=(x+y_actual)/2-16,(y_actual-x)/2
            for slot in [0,1]:
                r,k=i+2+slot,i+4+slot
                old[r]=z[r]+16
                old[k]=z[k]+65*z[r]+256
            O=rows(parent,old,T**4-16)
            original_r=O.copy()
            O[height]*=2
            for side,value in [('left','leftScaledValue'),('right','rightValue')]:
                O['contact.'+value]+=4225*O['contact.'+side+'Fourth']
            # For each published normalized row, reconstruct the exponent omitted
            # from that row by comparing monomial degrees before and after scaling.
            N=rows(new,y,T)
            for row in new['residuals']:
                k=row['name']
                t=row['terms'][0]
                b=4 if k==height and not t['monomial'] else 0
                grade=b+sum(W.get(i,0) for i in t['monomial'])-t['parameterPower']
                assert N[k]*T**grade==O[k], (k,grade,O[k],original_r[k])
    return 9


def main():
    q47,q49,q40,q42,root=map(Path,sys.argv[1:])
    rng=Random(20261209)
    for path,sha in [(q49,'47f73f208e3821d09dc563dc5b9a68ccc3650bab8e9446921090123aa0135fc4'),
                     (q40,'ad82af8bdcd8e6d6c96c9b7e34becfcfb1b22976e43436d34afc04147204d482'),
                     (q42,'85291998d6d7241d317f88cd55781c428177fc9e290bcff2b0029fde90dd9c67'),
                     (q47,'1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586')]:
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    for path,width in [(q47,47),(q49,49)]:
        count=audit_quartic(load(path),load(root/f'quartics/system-{width}.json'),rng)
        print(f'{width}-variable quartic:',count,'exact row pullback fixtures')
    for path,width in [(q40,35),(q42,37)]:
        count=audit_sextic(load(path),load(root/f'sextics/system-{width}.json'),rng)
        print(f'{width}-variable sextic:',count,'exact row pullback fixtures')


if __name__=='__main__':
    main()
