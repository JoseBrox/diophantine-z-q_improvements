"""Check homogeneous identities for the sharp height-10 obstruction using sparse integer polynomials."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path


SOURCE = {
    35: '805b6972d5f94ebd1c7b9f5fb43a1c5c14fe253538c6769d6432f0b1b25a2c28',
    37: '40376eb65e12192b4d5e38dfecd01f8cfc3aa1c32e1d5f71b7709976a358e0a1',
}


def add(*ps):
    c = defaultdict(int)
    for p in ps:
        for m, k in p.items():
            c[m] += k
    return {m: k for m, k in c.items() if k}


def scale(p, n):
    return {m: n*k for m, k in p.items() if n*k}


def mul(*ps):
    h = {(): 1}
    for p in ps:
        d = defaultdict(int)
        for m, k in h.items():
            for w, v in p.items():
                d[tuple(sorted(m+w))] += k*v
        h = {m: k for m, k in d.items() if k}
    return h


def var(i):
    return {(i,): 1}


def pair(i):
    return (var(i), var(i+1))


def fadd(*xs):
    return tuple(add(*(x[i] for x in xs)) for i in [0, 1])


def fscale(x, n):
    return tuple(scale(p, n) for p in x)


def fmul(x, y):
    a, b = x
    c, d = y
    return (add(mul(a,c), scale(mul(b,d),2)), add(mul(a,d),mul(b,c)))


def sub_poly(f, replacements):
    return add(*(scale(mul(*(replacements.get(i,var(i)) for i in m)),k) for m,k in f.items()))


def check(path):
    data = path.read_bytes()
    obj = json.loads(data)
    width = obj['variables']
    assert hashlib.sha256(data).hexdigest() == SOURCE[width]
    h = (width-35)//2
    top = {}
    for row in obj['residuals']:
        terms = [t for t in row['terms'] if len(t['monomial']) == 3]
        if terms:
            assert all(t['parameterPower'] == 0 for t in terms)
            top[row['name']] = {tuple(t['monomial']):int(t['coefficient']) for t in terms}
    assert len(top) == 17
    A, S, T = pair(6), pair(2), pair(4)
    s, t, Y, G, slope, P = [pair(i+h) for i in (8,10,12,14,16,18)]
    C = fadd(s,fscale(S,-1))
    B = fadd(A,S,T)
    p = fadd(s,t,slope)
    q = 2*h
    u, M, z = [var(i+q) for i in (30,31,32)]
    index = dict(t0=23+q, D=29+q, g=27+q, H=34+q, r=35+q)
    for sign, name in ((-1,'Left'),(1,'Right')):
        arg = add(M,scale(z,sign))
        assert top['contact.cubic'+name] == scale(mul(arg,arg,arg),-1)
    for name, coeff, factors in [('gate.squareReciprocal',1,('t0','D','D')),
                                 ('commonScale.first',-7,('u','g','g')),
                                 ('contact.ratio',1,('H','H','r'))]:
        book = {'u':30+q, **index}
        assert top[name] == scale(mul(*(var(book[x]) for x in factors)),coeff)
    if h:
        f = add(var(8),scale(var(21),3))
        x4 = var(22)
        assert top['height.M'] == add(scale(mul(f,f,f),-64),scale(mul(x4,x4,x4),-8))
    else:
        f = var(20)
        assert top['height.linearTrace'] == scale(mul(f,f,f),-8)
    one_plus_rho = ({():1}, {():1})
    right = fmul(fmul(fmul(one_plus_rho,slope),(u,{})),G)
    prod = fadd(fmul(fmul(B,p),Y),fscale(right,-1))
    detector_P = fscale(fmul(fmul(C,C),P),-98)
    for i in (0,1):
        assert top[f'joint.clearedProduct.{i}'] == prod[i]
        d = top[f'detector.twoLinear.{i}']
        assert {k:v for k,v in d.items() if 18+h in k or 19+h in k} == detector_P[i]
    # Ten independent plane parameters are M,z,X, t0,u,r and the two field pairs Y,P.
    ten = {i: {} for i in range(1,width+1)}
    height_var = 21 if h else 20
    for j in (31+q,32+q,height_var,23+q,30+q,35+q,12+h,13+h,18+h,19+h):
        ten[j] = var(j)
    for i in (0,1):
        ten[2+i] = P[i]
        ten[4+i] = add(Y[i],scale(P[i],-1))
        ten[16+h+i] = Y[i]
    ten[29+q] = var(23+q)
    ten[27+q] = var(30+q)
    ten[34+q] = var(35+q)
    scalar_rows = ('gate.squareReciprocal','commonScale.first','contact.ratio',
                   'height.M' if h else 'height.linearTrace')
    for row,j in zip(scalar_rows,(23+q,30+q,35+q,height_var)):
        val = sub_poly(top[row],ten)
        assert len(val)==1 and (j,j,j) in val
    def vanish_substituted(dic, indices):
        return {key:sub_poly(p,{j:{} for j in indices}) for key,p in dic.items()}
    six_gone = vanish_substituted(ten,(31+q,32+q,height_var,23+q,30+q,35+q))
    eight_gone = vanish_substituted(six_gone,(12+h,13+h))
    for i in (0,1):
        rr=top[f'joint.clearedProduct.{i}']
        assert sub_poly(rr,six_gone) == fmul(fmul(Y,Y),Y)[i]
        rr=top[f'detector.twoLinear.{i}']
        assert sub_poly(rr,eight_gone) == fscale(fmul(fmul(P,P),P),-98)[i]
    kill = {j:{} for j in (31+q,32+q,30+q,23+q,35+q,12+h,13+h)}
    if h:
        kill[22] = scale(add(var(8),scale(var(21),3)),-2)
    else:
        kill[20] = {}
    assert len(kill) == 8
    survivors = {name:sub_poly(f,kill) for name,f in top.items()}
    assert {name for name,f in survivors.items() if f} == {'detector.twoLinear.0','detector.twoLinear.1'}
    print(f'{width} variables: 17 leading cubics; six disjoint scalar equations, two carrier equations, both detector P-coefficients, the ten-plane and sharp upper specialization verified.')


if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('systems', type=Path, nargs='+')
    for path in args.parse_args().systems:
        check(path)
