from fractions import Fraction as Q
from math import prod, factorial
P=2*3*7*17*67*113*233
K=P**8
T=(1224*(67**2+1))**2
pref=Q(7,9)**2*102**2*67**3
fixed=(2,3,7,17,67,113,233)

def val(n,p):
    n=Q(n);assert n
    def w(k):
        k=abs(k);a=0
        while k%p==0:k//=p;a+=1
        return a
    return w(n.numerator)-w(n.denominator)

def unit(n,p,mod):
    r=Q(n)/Q(p)**val(n,p)
    return r.numerator*pow(r.denominator,-1,mod)%mod

def q_at(beta):return T*beta*(beta-1)/((beta-2401)*(32*beta+343))
def d_at(beta):return (beta-2401)*(32*beta+343)+7*T*beta*(beta-1)
d0=d_at(2477)
assert d0==1296672213985935496532
h=pow(d0//4,-1,P**3)
lam=pref*7*T*Q(h*h,16)
assert lam.denominator==1
assert [val(1632*factorial(466)**2,p)-val(d0,p) for p in fixed]==[925,459,152,57,12,8,4]
def poly(tau):
    beta=1632*tau+845
    return lam*beta*(beta-1)*(beta-2401)*(32*beta+343)

def base(x):
    x=Q(x);g=prod(x.numerator-i*x.denominator for i in range(466))
    tau=1+Q(g,x.denominator**466)**2
    q=q_at(1632*tau+845)
    assert q>1
    return tau, pref*7*q/(1+7*q)**2

def raw(x,m,sig):
    tau,rho0=base(x)
    return poly(tau)*tau*prod(1+K*(i+sig*x) for i in range(1,m+1))

c=[0]*4
rho_base=base(Q(0))[1]
assert val(rho_base,2)>=10 and unit(rho_base,2,8)==7
assert val(rho_base,3)==2 and val(rho_base,7)==3 and val(rho_base,67)==3
assert q_at(Q(845))!=0 and 1+7*q_at(Q(845))!=0
for x in (-1,0,1,465,466,467):
    tau,rho0=base(Q(x))
    for m in (5,7,11):
        R=poly(tau)*tau*prod(1+K*(i+abs(x)) for i in range(1,m+1))
        assert R>0 and R.denominator==1
        for p in fixed:
            assert val(R,p)==val(rho0,p)
            assert val(R/rho0-1,p)>=(3 if p==2 else 2)
            if rho0!=rho_base:assert val(rho0/rho_base-1,p)>=(3 if p==2 else 2)
            c[0]+=1

# Exact samples at polar input; the symbolic leading-coefficient check covers arbitrary depths.
for p in (11,13,19,23,29,31,37,41,43,47,53,59,61,71,73,79,83,89,97):
    constants=(lam,Q(1632),Q(32),Q(K))
    if any(val(t,p)!=0 for t in constants):continue
    for e in (1,2):
        x=Q(1,p**e)
        tau,rho0=base(x)
        assert val(tau,p)==-932*e and val(poly(tau),p)==-3728*e
        for m in (5,7,11):
            v=val(poly(tau),p)+val(tau,p)+sum(val(1+K*(i+x),p) for i in range(1,m+1))
            assert v==-(4660+m)*e
            c[1]+=1

# Odd valuation normalization and full charge from the same rational carriers.
for k in (3,4,8,17,64):
    s=2*k+1
    for mu in range(-39,40,2):
        for nu in range(-100,101):
            h=2*nu-s*mu
            assert h!=0
            mu1=mu+2*min(0,h)
            assert mu1%2 and mu1<=mu
            if mu<0:assert mu1<0
            if mu1>0:
                assert mu>0
                if h<0:assert 4*nu>(2*s-1)*mu
                else:assert mu1==mu
                # The tag k+1 gives delta>(k+1/4)*mu1.
                min_delta=1+((4*k+1)*mu1)//4
                # With nu=v(M)=a_c-2*a_j and a_j>=1, delta=nu+a_j.
                assert max(min_delta,nu+1)>k*mu
            c[2]+=1

# Exact rational normalization, including valuation of the odd scalar at 2.
for p in (2,3,5,7,11,13,17,19,23,29):
    for k in (3,5,9):
        s=2*k+1
        for mu in (-7,-3,-1,1,3,9):
            R=Q(p)**mu
            for nu in (-7,-2,0,1,5,13):
                M=Q(p)**nu
                rho=R*(1-M*M/R**s)**2
                assert rho and val(rho,p)==mu+2*min(0,2*nu-s*mu)
                c[3]+=1
print(c)
# Executed output: [126, 108, 40200, 1080]
