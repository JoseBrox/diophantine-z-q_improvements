#!/usr/bin/env python3
"""Selected-place unscaled carrier and the full local matrix/terminal lift."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--helper-dir',type=Path,default=Path(__file__).resolve().parent.parent/'alternate_carrier_20261213'/'_support')
    args=parser.parse_args();sys.path.insert(0,str(args.helper_dir))
    import padic38 as local
    from padic38 import Padic,crt,ec_add,power,root_of_two
    p=5527441;local.P=p;power.cache_clear()
    class Slot:
        def __init__(self,rho,annihilator):
            self.rho=rho;self.annihilator=annihilator;self.theta=Padic(-1)
            self.b=12-7*rho;self.gamma=3*(7-4*rho)**2
            self.R=(self.theta,self.theta*self.b)
            self.R1=(self.gamma-1,-self.b*(1+self.gamma))
            x,y=self.multiple(annihilator,False);self.epsilon=-x.v//2
            assert x.v==-2*self.epsilon and y.v==-3*self.epsilon and self.epsilon>=1
        @lru_cache(None)
        def multiple(self,n,iso):
            assert n
            step,c=(self.R1,-4*self.gamma) if iso else (self.R,self.gamma)
            P=None
            for bit in bin(abs(n))[2:]:
                P=ec_add(P,P,c,doubling=True)
                if bit=='1':P=ec_add(P,step,c)
            x,y=P;assert (y*y-x**3+c*x).v>=12
            return x,y if n>0 else -y
        def ref(self,n):
            x,y=self.multiple(n,True);s,q=y/x,x-4*self.gamma/x
            Z=1/(s*s-4*self.theta)
            return (q-2*self.b*s)*Z,-(q+2*self.b*s)*Z,Z
    rho=Padic(root_of_two(1851312).unit,cap=78)
    slots=(Slot(rho,86333),Slot(-rho,1382393))
    large,auxiliary=307,1249;mu=Padic(1)/(large*auxiliary);chi=Padic(auxiliary)/large
    scales=(1,3,7);Kb=chi*7/3;gamma=Padic(7**10)/(1+120*7**10)
    def contact(A,F):
        P=(1-F**2)/(4*A);nn=[a*A+P/a+1 for a in scales]
        B=Kb*nn[0]*nn[1]/nn[2];T=(gamma*A)**2/B
        return P,B,T,nn
    _,Bzero,Tzero,_=contact(Padic(1),Padic(0))
    C1=-4-mu*(Bzero+Tzero);C2=-4-2*mu*(Bzero+Tzero)
    def case(W,o,k,sign):
        bsign=1 if k!=2 else -1
        e0=slots[o].epsilon+(bsign==1);e1=slots[1-o].epsilon+(bsign==-1)
        co,cr=[slots[i].annihilator for i in (o,1-o)]
        h,_=crt((((co-1)//2,co),((cr+1)//2,cr),((p-bsign)*pow(2,-1,p*p)%(p*p),p*p)))
        mod=co*cr*p**(2*max(e0,e1)+1)
        i=((W*(2*h+1)-1)*pow(2,-1,mod))%mod+mod;j=i-W
        assert (2*i+1-W*(2*h+1))%mod==0 and (2*j+1-W*(2*h-1))%mod==0
        D,rvec,f,g,u,v=[],[],[],[],[],[];carrier=[]
        for slot in slots:
            x,y=slot.multiple(W,False);sc=y/x;r=W*sc;e=2*slot.gamma*W/sc
            w=W*(x+slot.gamma/x)/(2*sc);di=w+r/2
            fi,gi,Z=slot.ref(h);ui,vi=W*slot.ref(i)[0],W*slot.ref(j)[0]
            pu,pv=slot.multiple(2*i+1,False),slot.multiple(2*j+1,False)
            Lm=W*(pu[1]+pv[1])/(pu[0]-pv[0]);L=(Lm-di-r/2)/2
            s,t=(ui+vi)/2,(ui-vi)/2
            carrier+=(r*e-2*slot.gamma*W**2,4*w*w-r*r-e*e/slot.gamma,
                      fi*gi+1+4*(slot.theta+slot.gamma/slot.theta)*Z,
                      (fi+gi)**2-16*slot.b**2*Z*(1+4*slot.theta*Z),
                      slot.theta*s*s-L*(L+r),slot.theta*t*t-L*(L+2*di)-r*di)
            for arr,value in zip((D,rvec,f,g,u,v),(di,r,fi,gi,ui,vi),strict=True):arr.append(value)
        Qsrc=D[0]*D[1];F=Qsrc**2/large
        A=(-1+sign*F)/(2*scales[k])+p
        P,B,T,NN=contact(A,F)
        assert (A.v,B.v,T.v)==(0,bsign,-bsign)
        J=-sum(ui-fi for ui,fi in zip(u,f,strict=True));Kc=-sum(vi-gi for vi,gi in zip(v,g,strict=True))
        M=-sum(slot.rho*(ui+fi) for slot,ui,fi in zip(slots,u,f,strict=True));N=-sum(gi+1 for gi in g)
        r0=(rvec[0]+rvec[1])/2;r1=(rvec[0]-rvec[1])/(2*rho)
        Hc=(r0-1)**2+273538*r1**2;Phi=mu*A*(B+T)+mu**3*Hc
        assert (M.v,N.v,Phi.v)==(-e0,-e1,-1) and min(J.v,Kc.v)>=0
        R=(J*J+Phi+C1)/M;V=(Kc*Kc+2*Phi+mu**3*W**2+C2)/N
        assert (R.v,V.v)==(e0-1,e1-1)
        S=gamma*A;det=A*A-S*S;G=(A*R*R-B*V*V)/det;Y=(A*V*V-T*R*R)/det
        H=(A-S)**2-2*R*V+G*Y;assert (H/(A-S)**2-1).v>=1
        root=A-S
        for _ in range(7):root=(root+H/root)/2
        residuals=(*carrier,Qsrc-D[0]*D[1],large*F-Qsrc**2,4*A*P-1+F**2,
                   B*NN[2]-Kb*NN[0]*NN[1],B*T-S*S,A*G+B*Y-R*R,T*G+A*Y-V*V,
                   M*R-J*J-Phi-C1,N*V-Kc*Kc-2*Phi-mu**3*W**2-C2,H-root**2)
        depth=min(x.v for x in residuals);assert depth>=12
        return dict(W=W,orientation=o,root=[k+1,sign],vB=B.v,depths=[e0,e1],vR=R.v,vV=V.v,vH=H.v,residual_depth=depth)
    tests=[case(w,o,k,sgn) for w,o,k,sgn in product((2,-2,3),range(2),range(3),(-1,1))]
    print(json.dumps(dict(prime=p,annihilators=[s.annihilator for s in slots],checked=len(tests),min_depth=min(r['residual_depth'] for r in tests)),indent=2))

if __name__=='__main__':main()
