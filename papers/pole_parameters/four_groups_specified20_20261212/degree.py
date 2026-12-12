"""Weighted filtration upper bounds. The arithmetic tracks an explicit circuit."""
from dataclasses import dataclass

guards = []
roots = []
@dataclass(frozen=True)
class W:
    a: int
    b: int = 0

    def __mul__(self, other):
        return W(self.a+other.a,self.b+other.b)

    def __add__(self, other):
        return W(max(self.a+other.b,self.b+other.a),self.b+other.b)

    def __sub__(self, other):
        return self+other

    def __pow__(self,power):
        if power<0:
            return z / (self**(-power))
        return W(self.a*power,self.b*power)

    def __truediv__(self,other):
        # Even scalar inversions may use conjugate and norm.
        guards.append(2*other.a)
        return self * W(other.a+other.b,2*other.a)

    def guard(self):
        guards.append(2*self.a)
        return self

    def root(self):
        roots.append((self.a+self.b+1)//2)
        guards.append(self.b)
        return W(roots[-1],self.b)

    def ell(self):
        # Degree 61 in Z with denominator put over the 61st power
        return W(61*max(self.a,self.b),61*self.b)

z=W(0)
X=T=w=s=v=W(1)
class Point:
    """Jacobian coordinates with weights 2r,3r,r."""
    def __init__(self,r):
        self.r=r
        self.x0=W(2*r)
        self.y0=W(3*r)
        self.z0=W(r)
        self.z0.guard()
    def twice(self):
        return Point(4*self.r)
    def times64(self):
        P=self
        for _ in range(6):
            P=P.twice()
        return P
    def __sub__(self,other):
        return Point(3*(self.r+other.r))
    def x(self):
        return self.x0/(self.z0**2)
    def f(self):
        return (self.z0**2)/self.x0
    def ell(self):
        return ((self.x0*self.z0)/self.y0).ell()

for _ in range(7):
    X.guard()   # point slopes
H,Qn,Qm,Qz,Un,Um,Uz=[Point(1).twice() for _ in range(7)]
Q=[Qn,Qm,Qz]
Z=[Un,Um,Uz]
G=Point(0)
S=Qn.x()+Qm.x()+Qz.x()
r0=r1=z/(S**2-z)
Y=z+X**2
F=((Y-z)**4).guard()
D=F+z/F
gamma=z+F*(X**2+z)
ru=(D**5-r0**2).guard()
U=ru**2
rv=(U*(D**5-r1**2)).guard()
V=rv**2
t=[T.guard(),(F*T+z+U).guard(),(F*T+z+V).guard()]
g=[((ti-z)**7).guard() for ti in t]
u=[(F*gi*(w-z)).root().guard() for gi in g]
d=F**3*g[0]*g[1]*g[2]
ri=F**(-2)*(rv/ru)/(t[0]**4*t[1]**3*t[2]**4)
P=w*(w-z)*(w-z)
J=(d*((z+ri*P**4)/(z+P**4)*(w**2-z)/(w**2+z))**2).guard()
Lo=(F-J)**2/(F**2+J**2)
Ls=[]
for i,l in enumerate([1,1,2]):
    r=(u[l]/u[0])*(t[0]/t[l])**3
    Ls.append((w-z)**2/(z+w**2)*g[i]/(t[i]-z)**7*(F-r**2)**2/(F**2+r**4))
vJ=((z-J)/(z+J)).guard()
o=[]
D0=H-G.times64()
D1=[A-B.times64() for A,B in zip(Z,Q)]
for A in [H]+Z+[D0]+D1:
    o.append((A.f(),1,Lo))
l0=H.ell()
l1=D0.ell()
n,m,r=[A.ell()/l0 for A in Z]
for L,A in zip((n,m,r),D1):
    o.append((L-A.ell()/l1,64,Lo))
o.append((n-gamma,64,Lo))
o.append(((m+r)*(m+r+z)-n*r*(m+r+z)+r**2,64,Lo))
assert len(o)==13
for sh in Ls:
    for E,k in zip([H.f(),H.x()*Qz.f(),Qz.x()*Qm.f()],[1,32,1]):
        o.append((E,k,sh**(4*k+2)))
assert len(o)==22
W0=z
for E,k,L in o:
    clip=E**4/(z+J**2*E**4)
    W0=W0*(z+J**(1-8*k)*(vJ*L*clip)**2)
theta=z/W0
e=J/(theta**2)
term=((z-e)*(s**4-e**2)*(v**4-e**2)).root()

D=4**7*2**len(roots)
assert D==262144
# Point block generators b0,b1 of weight 2. Basis max weight 4.
count=14+len(roots)
count_branches=(1+count*(D*(D-1)//2+D))*D
basis=7*4+sum(roots)
generator=max([2]+roots)
guard=sum(guards)
bound=count_branches*2*D*max((D**2+1)*(guard+generator)+1,guard+2*basis)
print('Rank, generators, guard count:',D,count,len(guards))
print('Root weights:',roots)
print('Basis max, generator max, guard:',basis,generator,guard)
print('Degree <=',bound,'< 2^',bound.bit_length())
