#!/usr/bin/env python3
"""A local lift with opposite deck signs and the wrong label modulo p."""

import json

from odd_root_check_20261212 import (
    Original, P, Padic, Slot, TARGET, crt, formulas, root_of_two, rows, rows_ref,
)


def main():
    rho=Padic(root_of_two(9633).unit,cap=78)
    c_o,c_r=43993,2753
    h,_=crt((((c_o-1)//2,c_o),((c_r+1)//2,c_r),(3,P**4)))
    i,_=crt(((h,c_o),(h,c_r),(h,P**4)))
    j,_=crt(((h-1,c_o),(h-1,c_r),(-h,P**4)))
    N=1
    m=i-j
    assert (i+j+1)%P==N and m%P==6
    assert N not in {m%P,(-m)%P}
    assert i and j and m
    data=[]
    for slot_no,(rr,c) in enumerate(((rho,c_o),(-rho,c_r))):
        slot=Slot(rr,c)
        original=Original(rr,c)
        d,theta=slot.d0,slot.theta
        b=2*rr/theta
        f,g,Z=formulas(slot.multiple(h),theta,d,b)
        u=N*formulas(slot.multiple(i),theta,d,b)[0]
        v=-N*formulas(slot.multiple(j),theta,d,b)[0]
        x,y=slot.multiple(m)
        w=-N*y/(2*x)
        r=N*(4*d*d/x)/(2*d)
        e=N*N/r
        left,right=original.multiple(2*i+1),original.multiple(2*j+1)
        L=N*(left[1]+right[1])/(left[0]-right[0])
        w0=slot.R[1]/(2*slot.R[0])
        L0=(w0*w0-slot.R[0]/2-theta*f*g)/w0
        residuals=(*rows_ref(f,g,Z,theta,d,b),*rows(N,u,v,w,L,e,r,theta,d))
        precision=min(value.v for value in residuals)
        assert precision>=TARGET
        pairs=(f,u,g,v) if slot_no==0 else (g,v,f,u)
        assert tuple(a.v for a in pairs)==(-1,-1,0,0)
        error=(u+v-f-g).v
        angular=(L-L0).v
        assert error>=0 and (angular>=1 if slot_no==0 else angular==-1)
        data.append(dict(slot=slot_no,sum_error_valuation=error,
                         angular_error_valuation=angular,residual_depth=precision))
    print(json.dumps(dict(prime=P,input=N,difference_residue=m%P,
                          wrong_label_residue=(i+j+1)%P,slots=data),indent=2))


if __name__=='__main__':
    main()
