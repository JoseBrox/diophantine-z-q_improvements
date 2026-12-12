#!/usr/bin/env python3
"""Independent residue and formal-direction certificates for the mod-11 guards."""

from dataclasses import dataclass
from itertools import product
import json
from math import gcd


@dataclass(frozen=True)
class Residue:
    """An element of (Z/m)[rho], with rho²=2."""
    a: int
    b: int
    modulus: int

    def __post_init__(self):
        object.__setattr__(self, 'a', self.a % self.modulus)
        object.__setattr__(self, 'b', self.b % self.modulus)

    def coerce(self, value):
        if isinstance(value, Residue):
            assert self.modulus==value.modulus
            return value
        return Residue(value,0,self.modulus)

    def __add__(self,other):
        other=self.coerce(other)
        return Residue(self.a+other.a,self.b+other.b,self.modulus)

    __radd__=__add__

    def __neg__(self):
        return Residue(-self.a,-self.b,self.modulus)

    def __sub__(self,other):
        return self+-self.coerce(other)

    def __rsub__(self,other):
        return self.coerce(other)+-self

    def __mul__(self,other):
        other=self.coerce(other)
        return Residue(self.a*other.a+2*self.b*other.b,self.a*other.b+self.b*other.a,self.modulus)

    __rmul__=__mul__

    def __pow__(self,n):
        value=self.coerce(1)
        base=self
        while n:
            if n&1:
                value=value*base
            base=base*base
            n//=2
        return value

    def __truediv__(self,other):
        other=self.coerce(other)
        norm=(other.a*other.a-2*other.b*other.b)%self.modulus
        return self*Residue(other.a,-other.b,self.modulus)*pow(norm,-1,self.modulus)

    def __rtruediv__(self,other):
        return self.coerce(other)/self

    def trace(self):
        return 2*self.a%self.modulus

    def pair(self):
        return self.a,self.b


def constants(mod):
    rho=Residue(0,1,mod)
    theta=1+rho
    D=-4*(3-rho)**2
    a=24-16*rho
    b=7*rho/2-2
    return rho,theta,D,a,b


def add(first,second,D):
    if first is None:
        return second
    if second is None:
        return first
    x,y=first
    z,w=second
    if x==z and (y+w).pair()==(0,0):
        return None
    t=(3*x*x-D)/(2*y) if x==z else (w-y)/(z-x)
    u=t*t-x-z
    return u,t*(x-u)-y


def enumerate_reductions():
    p=11
    rho,theta,D,a,b=constants(p)
    R=(a,a*b)
    T0=(0*rho,0*rho)
    points=[None]
    H=R
    while H is not None:
        points.append(H)
        H=add(H,R,D)
        assert len(points)<121
    assert len(points)==10
    K=set(points)|{add(H,T0,D) for H in points}
    special={None:'O',R:'R1',T0:'T0',add(R,T0,D):'R1+T0'}
    traces1=set()
    traces2=set()
    table=[]
    for i,epsilon in product(range(len(points)),(0,1)):
        H=add(points[i],T0,D) if epsilon else points[i]
        if H in (None,R):
            first=second='pole'
        else:
            x,y=H
            if x==a:
                assert y==-a*b
                W=(3*a*a-D)/(2*y)
            else:
                W=(y+a*b)/(x-a)
            second=(theta*W).trace()
            V=W+b
            if V.pair()==(0,0):
                assert H in (T0,add(R,T0,D))
                first=0 if H==T0 else 'pole'
            else:
                first=(V+x/V).trace()
        if type(first)==int:
            traces1.add(first)
        if type(second)==int:
            traces2.add(second)
        if (i,epsilon) not in [(j,0) for j in range(len(points))] and H in points:
            continue
        table.append(dict(label=i,torsion=epsilon,special=special.get(H),first=first,second=second))
    assert 1 not in traces1 and 2 not in traces2
    return dict(order=len(points),size_with_torsion=len(K),first_values=sorted(traces1),
                second_values=sorted(traces2),residue_rows=table)


def double(point,D):
    X,Y,Z=point
    S=4*X*Y**2
    M=3*X**2-D*Z**4
    X3=M*M-2*S
    return X3,M*(S-X3)-8*Y**4,2*Y*Z


def mixed_add(point,step):
    X,Y,Z=point
    x,y=step
    H=x*Z**2-X
    t=y*Z**3-Y
    X3=t*t-H*H*H-2*X*H*H
    return X3,t*(X*H*H-X3)-Y*H*H*H,Z*H


def formal_direction():
    p=11
    rho,theta,D,a,b=constants(p*p)
    R=(a,a*b)
    Rj=(*R,0*rho+1)
    second=double(Rj,D)
    fourth=double(second,D)
    fifth=mixed_add(fourth,R)
    tenth=double(fifth,D)
    X,Y,Z=tenth
    assert gcd(Y.a*Y.a-2*Y.b*Y.b,p)==1
    assert Z.a%p==Z.b%p==0
    t=-X*Z/Y
    assert t.a%p==t.b%p==0
    lead=Residue(t.a//p,t.b//p,p)
    assert lead.pair()!=(0,0)
    theta=constants(p)[1]
    basic=(1/lead).trace()
    twisted=(theta/lead).trace()
    assert basic and twisted and 2*basic%p
    return dict(tenth_parameter_divided_by_11=lead.pair(),inverse_trace=basic,
                theta_inverse_trace=twisted)


def main():
    print(json.dumps(dict(**enumerate_reductions(),**formal_direction()),indent=2))


if __name__=='__main__':
    main()
