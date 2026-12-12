#!/usr/bin/env python3
"""Independent exact calculations for the three-witness obstruction."""

from itertools import product
import json
from sympy import Matrix, Poly, Rational as R, expand, factor, symbols
from no_go6_line import checks as line_only_counterexample


def branch_classes():
    # Odd orders at the two branch points of each of the three factors.
    a=(1,1,0,0,0,0)
    d=(0,0,1,1,0,0)
    e=(0,0,0,0,1,1)

    def add(x,y):
        return tuple(j^k for j,k in zip(x,y))

    prescribed=(add(a,d),add(a,e))
    group={tuple((i*j+k*l)%2 for j,l in zip(*prescribed)) for i,k in product(range(2),repeat=2)}
    assert len(group)==4 and a not in group and add(d,e) in group
    inertia=[2 if any(p[i] for p in prescribed) else 1 for i in range(6)]
    assert inertia==[2]*6
    degree=4
    genus=1+(-2*degree+sum(degree-degree//i for i in inertia))//2
    assert genus==3
    return dict(extension_degree=degree,genus=genus,independent_third_class=True)


def real_open():
    t=symbols('t')
    V,W,T,U,a,b=1,t,3*(1+t)/10,3*(1+t)/4,(9*t-1)/10,(t-9)/10
    q=a*b+V*W-T*T
    assert expand(q)==0
    factors=(a*b,U*U-V*V,U*U-W*W)
    roots=sorted((R(-7,3),R(-3,7),R(1,9),R(1,3),R(3),R(9)))
    assert all(sum(Poly(f,t).eval(x)==0 for f in factors)==1 for x in roots)
    samples=(roots[0]-1,*[(i+j)/2 for i,j in zip(roots,roots[1:])],roots[-1]+1)
    signs=[]
    for value in samples:
        row=[1 if Poly(f,t).eval(value)>0 else -1 for f in factors]
        assert min(row)<0<max(row)
        signs.append(row)
    for x in roots:
        row=[Poly(f,t).eval(x) for f in factors]
        keep=[v for v in row if v]
        assert len(keep)==2 and keep[0]*keep[1]<0
    leading=[Poly(f,t).LC() for f in factors]
    assert min(leading)<0<max(leading)
    return dict(roots=list(map(str,roots)),signs=signs,leading_signs=[1 if c>0 else -1 for c in leading])


def cone_and_ranks():
    a,b,V,W,T,U,m,n=symbols('a b V W T U m n')
    coords=(a,b,V,W,T,U)
    q=a*b+V*W-T*T
    A=a*b
    D=U*U-V*V
    E=U*U-W*W

    def hessian(f,indices):
        basis=[coords[j] for j in indices]
        return Matrix([[f.diff(x).diff(y) for x in basis] for y in basis])

    assert hessian(q,range(6)).rank()==5
    certificates={}
    for f,indices,expected,label in (
        (D-m*E-n*q,(0,1,4),-2*n**3,'moving_pair_n_nonzero'),
        (D-m*E,(2,3,5),-8*m*(1-m),'moving_pair_n_zero'),
        (A-m*D-n*q,(0,1,5),2*m*(1-n)**2,'A_pair_n_not_one'),
        (A-m*E-n*q,(0,1,5),2*m*(1-n)**2,'A_other_n_not_one'),
        (A-m*D-q,(2,3,4,5),4*m,'A_pair_n_one'),
        (A-m*E-q,(2,3,4,5),4*m,'A_other_n_one'),
    ):
        det=factor(hessian(f,indices).det())
        assert expand(det-expected)==0, (label,det,expected)
        certificates[label]=str(det)
    assert expand(D-E-(-V+W)*(V+W))==0

    # A geometric family of null-plane directions at a smooth real base point.
    s,t,g,h,j=symbols('s t g h j')
    substitutions={V:s,a:t,T:g*s+h*t,W:g*g*s+(g*h+j)*t,b:(g*h-j)*s+h*h*t}
    assert expand(q.subs(substitutions,simultaneous=True))==0
    # At (V,a,W,b,T,U)=(1,0,0,0,0,0), a tangent has W=0, b*a=T^2
    # for null-plane directions after removing the radial part. Three null
    # directions in (a,b,T) span this orthogonal quotient.
    nulls=Matrix([[1,0,1],[0,1,1],[0,0,1]])
    assert nulls.det()==1
    assert all(column[0]*column[1]==column[2]**2 for column in zip(*nulls.tolist()))
    return dict(rank_minors=certificates,radial_quotient_rank=3)


def pencil():
    # The quartic in x after eliminating y has cubic coefficient -2 a11.
    x,a11,a12,a21,a22,b1,b2=symbols('x a11 a12 a21 a22 b1 b2')
    yscaled=x*x-a11*x-b1
    p=Poly(yscaled**2-a12*a22*yscaled-a12*a12*(a21*x+b2),x)
    assert p.monic().nth(3)==-2*a11

    A,D,E=symbols('A D E')
    c1,c2,c3=symbols('c1 c2 c3')
    # Multiplication on basis (1, sqrt(AD), sqrt(AE), sqrt(DE)).
    diagonal=(A*D,A*E,D*E)
    product_cache={(0,1):(2,A),(0,2):(1,D),(1,2):(0,E)}
    terms=[0,0,0,0]
    c=[c1,c2,c3]
    for i,j in product(range(3),repeat=2):
        if i==j:
            terms[0]+=c[i]*c[j]*diagonal[i]
        else:
            ix,sp=product_cache[tuple(sorted((i,j)))]
            terms[1+ix]+=c[i]*c[j]*sp
    assert terms[1:]==[2*c2*c3*E,2*c1*c3*D,2*c1*c2*A]

    # An equation for each vector's square matched to the other's linear
    # combination allows no three-support vector since A,D,E are independent.
    support_sets=[frozenset(i for i in range(3) if n&(1<<i)) for n in range(1,8)]
    support_cases=[]
    def square_cross(s):
        return frozenset(next(iter({0,1,2}-{i,j})) for i,j in product(s,s) if i<j)
    for c_support,d_support in product(support_sets,repeat=2):
        if len(c_support)==3 or len(d_support)==3:
            continue
        cross_c=square_cross(c_support); cross_d=square_cross(d_support)
        if cross_c and cross_c!=d_support or cross_d and cross_d!=c_support:
            continue
        if len(c_support|d_support)<2:
            continue
        support_cases.append((tuple(sorted(c_support)),tuple(sorted(d_support))))
    assert len(support_cases)==12
    assert sum(len(c)==len(d)==1 for c,d in support_cases)==6
    return dict(cubic_coefficient=str(p.nth(3)),support_cases=len(support_cases),single_distinct=6)


if __name__=='__main__':
    print(json.dumps(dict(branch_cover=branch_classes(),real_open=real_open(),cone=cone_and_ranks(),
                          pencil=pencil(),line_only_counterexample=line_only_counterexample()),indent=2))
