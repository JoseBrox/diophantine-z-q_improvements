#!/usr/bin/env python3
"""Replay the unscaled carrier and even terminal at an actual packet prime."""

from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent/"_support"))
import padic38 as arithmetic
from padic38 import Padic, crt, ec_add, power, root_of_two


PRIME = 5527441
arithmetic.P = PRIME
power.cache_clear()
THETA = Padic(-1)
RHO = Padic(root_of_two(1851312).unit,cap=77)
GAMMA = Padic(7**10)/(1+120*7**10)


class Slot:
    def __init__(self,rho,order):
        self.rho, self.order = rho, order
        self.delta, self.b = 3*(7-4*rho)**2, 12-7*rho
        self.step = (THETA,THETA*self.b)
        self.iso_step = (self.delta-1,-(1+self.delta)*self.b)
        x,y = self.multiple(order)
        self.depth = -x.v//2
        assert self.depth > 0 and y.v == -3*self.depth

    @lru_cache(maxsize=None)
    def multiple(self,n,iso=False):
        assert n
        step, d = (self.iso_step,-4*self.delta) if iso else (self.step,self.delta)
        point = None
        for bit in bin(abs(n))[2:]:
            point = ec_add(point,point,d,doubling=True)
            if bit == "1":
                point = ec_add(point,step,d)
        x,y = point
        assert (y*y-x**3+d*x).v >= 15
        return x, (y if n>0 else -y)

    def roots(self,n):
        x,y = self.multiple(n,True)
        s, q = y/x, x-4*self.delta/x
        z = 1/(s*s-4*THETA)
        return (q-2*self.b*s)*z,-(q+2*self.b*s)*z,z


SLOTS = (Slot(RHO,86333),Slot(-RHO,1382393))


def verify_case(W,first,b):
    p = PRIME
    c0,c1 = SLOTS[first].order,SLOTS[1-first].order
    d0,d1 = SLOTS[first].depth+(b==1),SLOTS[1-first].depth+(b==-1)
    h,_ = crt((((c0-1)//2,c0),((c1+1)//2,c1),((p-b)*pow(2,-1,p*p)%(p*p),p*p)))
    modulus = c0*c1*p**(2*max(d0,d1)+1)
    i = ((W*(2*h+1)-1)*pow(2,-1,modulus))%modulus+modulus
    j = i-W
    assert (2*i+1-W*(2*h+1))%modulus == (2*j+1-W*(2*h-1))%modulus == 0

    residuals, observations = [], []
    for slot in SLOTS:
        x,y = slot.multiple(W)
        sc = y/x
        r,e,w = W*sc,2*slot.delta*W/sc,W*(x+slot.delta/x)/(2*sc)
        assert all(value.v >= 0 for value in (r,e,w))
        assert (r*(w+r/2)-W*W*x).v >= 15
        f,g,Z = slot.roots(h)
        u,v = W*slot.roots(i)[0],W*slot.roots(j)[0]
        pu,pv = slot.multiple(2*i+1),slot.multiple(2*j+1)
        s,t = (u+v)/2,(u-v)/2
        L = (W*(pu[1]+pv[1])/(pu[0]-pv[0])-w-r)/2
        D = w+r/2
        residuals.extend((
            r*e-2*slot.delta*W*W,
            4*w*w-r*r-e*e/slot.delta,
            f*g+1+4*(THETA-slot.delta)*Z,
            (f+g)**2-16*slot.b**2*Z*(1+4*THETA*Z),
            THETA*s*s-L*(L+r),
            THETA*t*t-L*(L+2*D)-r*D,
        ))
        observations.append((f,g,u,v))

    J = -sum(u-f for f,g,u,v in observations)
    K = -sum(v-g for f,g,u,v in observations)
    M = -sum(slot.rho*(u+f) for slot,(f,g,u,v) in zip(SLOTS,observations,strict=True))
    N = -sum(g+1 for f,g,u,v in observations)
    assert min(J.v,K.v) >= 0 and (M.v,N.v) == (-d0,-d1)

    # These are matrix fixtures. The 19-register carrier has no contact rows.
    A = Padic(1)
    B = Padic(p) if b == 1 else 1/Padic(p)
    T = GAMMA*GAMMA/B
    phi = B+T
    R,V = (J*J+phi)/M,(K*K+2*phi)/N
    assert phi.v == -1 and (R.v,V.v) == (d0-1,d1-1)
    determinant = 1-GAMMA*GAMMA
    G,Y = (R*R-B*V*V)/determinant,(V*V-T*R*R)/determinant
    H = (1-GAMMA)**2-2*R*V+G*Y
    score_root = 1-GAMMA
    assert (H/(score_root*score_root)-1).v >= 1
    for _ in range(7):
        score_root = (score_root+H/score_root)/2
    t0,u0,z0 = RHO*score_root,-RHO*score_root,score_root
    residuals.extend((A*G+B*Y-R*R,T*G+A*Y-V*V,t0*t0-2*H,u0*u0-2*H,z0*z0-(t0+u0)**2-H))
    depth = min(value.v for value in residuals)
    assert depth >= 15 and H.v == 0
    return {"W":W,"orientation":first,"vB":b,"formal_depths":[d0,d1],"min_residual":depth}


if __name__ == "__main__":
    cases = [verify_case(*case) for case in product((2,-2,3),range(2),(-1,1))]
    print(json.dumps({"prime":PRIME,"cases":len(cases),"min_residual":min(t["min_residual"] for t in cases),
                      "lifts":cases},indent=2))
