#!/usr/bin/env python3
"""Local behavior of the four-variable P M test. Checked examples for the cofinite projection lemma."""
from itertools import product
import json
from pathlib import Path
import sys

repo = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(repo / "papers/conditional_few_variables/center35_20261212"))
from odd_gate_padic import Padic, Slot, Original, roots, root_of_two, P as p

rho=root_of_two(9633)
ell,chi=227,15*227
als=(1,3,7)
slots=(Slot(rho,43993),Slot(-rho,2753))
original=(Original(rho),Original(-rho))

def orders_at_seven():
    """Compute on the smooth reduction. Curve convention y^2 = x^3 + a x."""
    def orbit(pt, a):
        x, y = pt
        values = [pt]
        while True:
            u, v = values[-1]
            assert (v*v-u**3-a*u) % 7 == 0
            assert v or (3*u*u+a) % 7
            if u == x and (y+v) % 7 == 0:
                return values + [None]
            if x == u:
                slope = (3*x*x+a)*pow(2*y, -1, 7) % 7
            else:
                slope = (v-y)*pow(u-x, -1, 7) % 7
            h = (slope*slope-x-u) % 7
            values.append((h, (slope*(x-h)-y) % 7))
            assert len(values) <= 8

    out = []
    for r in (3, 4):
        d = 3-r
        R = (1+r, 2*r % 7)
        x1 = (24-16*r) % 7
        R1 = (x1, -2*x1 % 7)
        E, E1 = orbit(R, -d*d), orbit(R1, 4*d*d)
        assert len(E) == len(E1) == (7 if r == 3 else 4)
        if r == 4:
            assert E1[1] == (0, 0)
        out.append(dict(root=r, E=E, E1=E1))
    return out


def pressure():
    checked = 0
    values = range(-80, 81)
    for e, j, k in product((-1, 1), values, (*values, float("inf"))):
        orders = (4*j, 4*k-2*e, e)
        low = min(orders)
        assert orders.count(low) == 1
        assert low <= j+e//2
        m = low-2*j
        assert m <= min(0, j, k)
        assert (m == min(0, j, k)) == (e == 1 and j == 0 and k >= 1)
        checked += 1
    return checked


def case(which,shift,sign,contact):
    c=slots[which].annihilator
    h=(3*c-1)//2
    c2=slots[1-which].annihilator
    def trace(seed,ind):
        return sum(s.theta*s.theta*roots(s,seed)[ind]/(2*s.rho) for s in slots)
    seed=((5*c)-1)//2
    wh=(trace(h,1)/trace(seed,1)).integer_residue(1)
    assert wh not in [0,1,p-1]
    k=5+2*c2*((3*wh-5)*pow(2*c2,-1,p)%p)
    i=(k*c-1)//2
    j=i-1
    exp=1 if contact!=2 else -1
    gain=1 if exp==1 else 0
    approx=(trace(h,0)/trace(i,0)).integer_residue(gain+2)
    num=(3*(approx+shift*p**(gain+1)))%p**(gain+2)
    if num%3==0: num+=p**(gain+2)
    W=Padic(num)/3
    assert num%3 and W.integer_residue(1)==wh
    co=[]
    for slot,orig in zip(slots,original):
        theta,d,rho=slot.theta,slot.d0,slot.rho
        b=2*rho/theta
        lam=W/b
        D=lam**2*theta
        ec=d*lam**2
        f,g,Z=[lam*t for t in roots(slot,h)]
        u=W*lam*roots(slot,i)[0]
        v=W*lam*roots(slot,j)[0]
        P,Q=orig.multiple(2*i+1),orig.multiple(2*j+1)
        slope=W*lam*(P[1]+Q[1])/(P[0]-Q[0])
        L=(slope-D-W**2/2)/2
        s,t=(u+v)/2,(u-v)/2
        rows=[D*(D-W**2)-ec**2,ec-d*lam**2,
              f*g+lam**2+4*(theta+d*d/theta)*lam*Z,
              (f+g)**2-16*b*b*Z*(lam+4*theta*Z),
              theta*s*s-L*(L+W**2),theta*t*t-L*(L+2*D)-W**2*D]
        assert min(e.v for e in rows)>=32
        assert min(v.v,g.v)>=0
        assert f.v==u.v==(-1 if slot is slots[which] else 0)
        co.append((D,theta*(u-f),theta*(v-g),rho*theta*(u+f)))
    Q0=W**2/8
    assert (Q0**2+co[0][0]*co[1][0]).v>=32
    J,K,M=[co[0][k]+co[1][k] for k in (1,2,3)]
    assert J.v==gain and K.v>=1 and M.v==-1
    A0=(-ell+sign*Q0)/(2*als[contact])
    assert A0.v==0 and (W-1).v==0 and (W+1).v==0
    def terms(t):
        A=A0+p*t
        Pc=(ell**2-Q0**2)/(4*A)
        n=[a*A+Pc/a+ell for a in als]
        B=chi*als[2]*n[0]*n[1]/(als[0]*als[1]*n[2])
        P=J**2/A
        R=K**2/B
        assert n[contact].v==1 and B.v==exp and sum(v.v for v in n)==1
        F=P**2+R**2+A*B+P*M
        return (p*t*F if exp==-1 else F/p),B,F
    if exp==-1:
        c0=terms(1)[1]*p*A0
        c1=J**2/A0*p*M
    else:
        c0=J**2/A0*M/p
        c1=terms(1)[1]/p*A0
    assert c0.v==c1.v==0
    for test in (1,2,3,4):
        assert (terms(test)[0]-c0-c1*test).v>=1
    start=(-c0/c1).integer_residue(1)
    t=start
    for depth in range(1,33):
        z=terms(t)[0]
        assert z.v>=depth
        t+=( -z/c1 ).integer_residue(depth+1)
    q,B,F=terms(t)
    assert F.v>=32
    return dict(slot=which,numerator_W=num,contact=contact,shift=shift,sign=sign,h=h,i=i,center=i-j,
                slope_orders=[J.v,K.v,M.v],starting_residue=start,
                derivative=c1.integer_residue(1),guard_precision=F.v)

if __name__=="__main__":
    cases=[case(*args) for args in product((0,1),(1,3),(-1,1),range(3))]
    print(json.dumps(dict(reduction=orders_at_seven(), order_tests=pressure(),
                          prime=p, denominator_W=3, cases=cases), indent=2))
