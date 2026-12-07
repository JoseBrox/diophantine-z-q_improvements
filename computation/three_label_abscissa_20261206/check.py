"""Verify the stored quartic against independently reconstructed physical equations."""
from collections import Counter
from functools import cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import prod
from pathlib import Path
import json

import sympy as sp


HERE = Path(__file__).resolve().parent
JOINT = HERE.parent / "joint_contact_pole_20261206"
C, P = sp.symbols("ordinary_contact_weight scalar_parameter")
rho = sp.sqrt(2)
weights = json.loads((HERE/"weights.json").read_text())


def name(n):
    return sp.Symbol(n)


def field(n):
    return name(n+"a")+rho*name(n+"b")


def old(i):
    return name("x"+str(i))


def original_field(i, imag=1):
    return old(i)+rho*imag*old(i+1)


def bar(x):
    return x.xreplace({rho:-rho})


def physical_rows():
    rows = {}

    def equation(label, expression):
        expanded = sp.expand(expression)
        real = expanded.coeff(rho, 0)
        imag = expanded.coeff(rho, 1)
        if imag:
            rows[label+".a"] = real
            rows[label+".b"] = imag
        else:
            rows[label] = real

    f, S = original_field(15), original_field(17)
    T, f2, B02 = original_field(99),original_field(50,2),original_field(19,2)
    D = 11-6*rho
    R = old(86)
    inv = name("rinv")
    K = 7*193*P**2
    k = 2**26*3**4*7**2*P**3
    g = 1+2*(old(37)-old(1))
    equation("Rinv",inv*R-P**2)

    slopes, opposite, fg, abscissas = {}, {}, {}, {}
    for idx, role in enumerate(("n","t","z")):
        s,t,F,G,h,l = [field(role+suffix) for suffix in ("s","t","F","G","h","d")]
        slopes[role],opposite[role],fg[role] = s,t,(F,G)
        abscissas[role] = h*(s+t+h)
        equation(role+"d1",l-F*(h+s+t))
        equation(role+"d2",l-G*h)
        equation(role+"sum",(F+G)*D-h*(s-t)+t**2)
        equation(role+"unit",1+D*F*G-(s-t)*l)
        equation(f"E{idx}",field(f"E{idx}")-(S*bar(t)-bar(T)*s))
    xt,xz = field("pT"),field("pZ")
    xh = S**2+D*f
    equation("pT",xt-abscissas["t"])
    equation("pZ",xz-abscissas["z"])
    Z, relative = field("Zratio"),field("Zerror")
    equation("zquot", Z*xz-xh)
    equation("eqquot",xt*relative-(inv/P**2)*k*xz)

    n,t,z = (slopes[r] for r in ("n","t","z"))
    inp, L, gs, pell = (field(r) for r in ("inputerror","Lt","gS","H"))
    equation("inputerror",(1-K*inv/P**2)*(inp-n+4*S)-193*3*sp.Rational(45441143,32*13824)*n*g)
    equation("Lt",t*L-(t+2*S)*z-2*S*t)
    equation("gS",n*gs-4*S**2)
    equation("H",pell-(L**2+4*S**2-z**2-4*gs*L))
    es = [field("E"+str(i)) for i in range(3)]
    aa,bb = zip(*(fg[r] for r in ("n","t","z")))
    an_square = field("exsq0")
    equation("exsq0",an_square-aa[0]**2)
    data = (
        (C*es[0], C*es[1], bar(bb[1]), an_square),
        (C*pell, C*es[2], bar(bb[2]), bar(B02)),
        (bar(bb[0])+C*aa[2], C*inp, aa[1], f2),
    )
    factors = [field("VG"+str(i)) for i in range(3)]
    for i,(left,right,reciprocal,known_square) in enumerate(data):
        label = "H"+str(i)
        plus,minus = field(label+"P"),field(label+"M")
        equation(label+"s",plus+minus-2*left**2)
        equation(label+"d",plus-minus-2*C*right**2)
        equation("VG"+str(i),factors[i]-1-C*plus*minus
                 -C**2*reciprocal**2-C**4*known_square**2)
    w01 = field("mmVG0VG1")
    equation("mmVG0VG1",w01-factors[0]*factors[1])
    equation("Wfinal",C**2*original_field(150)-w01*factors[2])
    x,y,c=sp.symbols("x y c")
    assert sp.expand(c*(x**2+c*y**2)*(x**2-c*y**2))==c*x**4-c**3*y**4
    # Point reciprocals have even valuation. For both signs of the odd
    # contact depth, these four monomials and the constant occupy disjoint
    # valuation classes modulo eight. Zero entries are simply absent.
    for mu in range(-15,16,2):
        classes = [{0}, {(mu+4*i)%8 for i in range(2)},
                   {(3*mu+4*i)%8 for i in range(2)},
                   {(2*mu+4*i)%8 for i in range(2)}, {(4*mu)%8}]
        assert sum(map(len,classes))==len(set.union(*classes))==8

    J=field("ScW")
    norm, receiver = name("ScNorm"),name("ScS")
    equation("ScW",J-(P**2*(R+Z**2+relative**2)+inv*f2))
    equation("ScNorm",norm-J*bar(J))
    equation("ScS",receiver*norm-R*(norm+P**2*(J+bar(J))))
    for label, expression in pole_equations("scalarPole",R,receiver,7,9*P**2).items():
        equation("scalarPole_"+label,expression)
    abscissa_sum=sp.expand(abscissas["n"]+xt+xz)
    equation("aggregate",2*(old(2)-old(68))+32+abscissa_sum.coeff(rho,0))
    return rows


def pole_equations(prefix,R,receiver,numerator,denominator):
    p,z,p_root,q_root,x,u,v = [
        name(prefix+"_"+label) for label in ("P","Z","p","q","X","U","V")]
    return {
        "p":denominator*R*p-numerator*p_root**2,
        "q":denominator*R*z-numerator*q_root**2,
        "x":x-1+p*z,
        "uv":denominator*(u*v-receiver**2)+numerator*R,
        "ratio":x*(u-v)+(p-z)*(u+v),
    }


def ordinary_pole_rows():
    a,b=old(150),old(151)
    norm,receiver=name("ordinaryNorm"),name("ordinaryS")
    c,u=old(155),old(156)
    rows={"norm":norm-a*a+2*b*b,"s":receiver*norm-norm-2*u*a}
    rows.update(pole_equations("ordinaryPole",c,receiver,7,9))
    return {"ordinaryPole."+k:v for k,v in rows.items()}


def native_projection_fixtures():
    # Factor the selector row and verify all four replacements as identities.
    p,z,root_p,root_q,e,u,v,b,s=sp.symbols("P Z p q e u v b s")
    X=1-p*z
    assert sp.expand(X+p-z-(1+p)*(1-z))==sp.expand(X-p+z-(1-p)*(1+z))==0
    p=(1-e)/(1+e)
    z=(u-v)/(u+v)
    assert sp.cancel((p-b*(root_p/(1+e))**2)*(1+e)**2-(1-e*e-b*root_p**2))==0
    assert sp.cancel((z-b*(root_q/(u+v))**2)*(u+v)**2-(u*u-v*v-b*root_q**2))==0
    assert sp.cancel((1+p)*(1-z)*s*u-(1-p)*(1+z)*s*v/e)==0
    assert sp.cancel((s*u)*(s*v/e)-s**2*(1-b)-s**2/e*(u*v-e*(1-b)))==0
    # The local test also covers zero p', q' and s; the sign of the odd
    # valuation of dR plays no role in the parity contradiction.
    for delta in range(-15,16,2):
        for vR in range(-4,5):
            for vp in range(-4,5):
                assert (delta-2*vR+2*vp)%2==1
        for vs in list(range(-15,16))+[float("inf")]:
            if 2*vs>=delta:
                assert min(2*vs,delta)==delta and 2*vs!=delta
    Q=sp.Rational
    for b,s0,d,R,e,rp,u,v,rq in (
        (Q(1,4),2,1,1,Q(3,5),Q(8,5),Q(3,4),Q(3,5),Q(9,10)),
        (Q(3,4),2,Q(7,9),Q(27,7),Q(1,2),1,Q(1,2),Q(1,4),Q(1,2)),
        (Q(3,4),2,Q(7,9),Q(27,7),1,0,Q(1,2),Q(1,2),0)):
        assert e**2+b*rp**2==1 and u*v==e*(1-b) and u*u-v*v==b*rq**2
        p,z=sp.cancel((1-e)/sp.sympify(1+e)),sp.cancel((u-v)/(u+v))
        values=(p,z,R*rp/(s0*sp.sympify(1+e)),R*rq/(s0*(u+v)),1-p*z,s0*u,s0*v/e)
        sub={name("T_"+k):w for k,w in zip(("P","Z","p","q","X","U","V"),values)}
        assert d*R==b*s0**2 and all(sp.cancel(f.subs(sub))==0
               for f in pole_equations("T",R,s0,d,1).values())


def row_expression(terms, variables):
    return sum(int(t["coefficient"])*P**t["parameterPower"]
               *prod(variables[i] for i in t["monomial"]) for t in terms)


def proportional(left, right, label):
    a = sp.expand(left).as_coefficients_dict()
    b = sp.expand(right).as_coefficients_dict()
    assert set(a) == set(b), label
    first = next(iter(a))
    assert all(a[m]*b[first]==b[m]*a[first] for m in a), label


def factorized_cover_rows():
    rows = {}
    for j in (0,1):
        prefix = f"contact{j}_"
        t=old((2,68)[j])
        h=32*t
        square, d, v = (name(prefix+n) for n in ("square","root","partial"))
        z = name("cover")-j
        roots = [-77,23,21,-75,51,77]
        A,B,L = [1024*square-(a+b)*h+a*b for a,b in (roots[:2],roots[2:4],roots[4:])]
        rows[f"joint.list{j}.square"]=square-t*t
        first = d*v-L*B
        second = z*d-A*v
        rows[f"joint.list{j}.partial"] = first
        rows[f"joint.list{j}.factorized_cover"] = second
        # Identities of polynomials, including d=0 and all six distinct roots.
        implied = sp.expand((d*second+A*first).subs(square,t*t))
        assert sp.expand(implied-z*d*d+prod(h-a for a in roots))==0
        assert sp.cancel(first.subs(v,L*B/d))==0
        assert sp.cancel((d*second).subs(v,L*B/d).subs(square,t*t)-implied)==0
        assert len(set(roots))==6
        for a in roots:
            value=sp.Rational(a,32)
            boundary = {t:value, square:value*value, d:0, v:0}
            assert (first.subs(boundary)==0) == (a in roots[2:])
            assert second.subs(boundary)==0
    return rows


def verify(system, parent):
    coords=system["coordinates"]
    assert coords[0]=="x1" and system["input"]==1 and len(set(coords))==len(coords)==system["variables"]
    names={i+1:n for i,n in enumerate(coords)}
    physical=physical_rows()
    lookup = {n:terms for n,terms in ((r["name"],r["terms"]) for r in system["residuals"])}
    assert len(lookup)==len(system["residuals"])
    pn={int(i):"x"+str(j) for i,j in parent["parent_coordinates"].items()}
    pn.update({int(i):n for i,n in parent["new_coordinates"].items()})
    allowed_prefixes=("inputSquare.","testSquare.40.","sharedT.reference.","scalar.depressed.","unit.c_","joint.")
    removed={f"joint.list{j}.{suffix}" for j in (0,1) for suffix in ("abscissa","square","cube","square_witness","cover")}
    removed.update("joint."+n for n in ("trace_denominator","trace_ratio","pole","pole_p2",
                                        "pole_q2","native_first","native_middle","native_last"))
    imported={r["name"]:r["terms"] for r in parent["residuals"]
              if r["name"].startswith(allowed_prefixes) and r["name"] not in removed}
    raw={i:name(n) for i,n in names.items()}
    new_covers=factorized_cover_rows()
    new_covers.update(ordinary_pole_rows())
    for label,expression in new_covers.items():
        proportional(row_expression(lookup[label],raw),expression,label)
    for label,terms in imported.items():
        ref={i:name(n) for i,n in pn.items()}
        if label.startswith("scalar.depressed."):
            ref[next(i for i,n in pn.items() if n=="x37")] /= 49
        proportional(row_expression(lookup[label],raw),row_expression(terms,ref),label)

    # Undo every stored scaling before comparing with the actual point equations.
    ungauged={}
    for i,n in names.items():
        group=n if n in weights else n[:-1]
        ungauged[i]=name(n)/C**weights.get(group,0)
    units={"x155":C,"x156":1/C,"x157":1/C**2}
    for i,n in names.items():
        if n in units: ungauged[i]=units[n]
    lifts=set(lookup)-set(imported)-set(physical)-set(new_covers)
    for label in sorted(lifts):
        assert label.startswith("lift_")
        idx=coords.index(label)+1
        expr=sp.expand(row_expression(lookup[label],ungauged))
        coefficient=expr.coeff(name(label))
        assert coefficient==1 and expr.count(name(label))==1, label
        solution=sp.expand(name(label)-expr)
        assert solution.free_symbols <= {C,name(label.split("_")[1])},label
        ungauged[idx]=solution
    for label, expr in physical.items():
        r=weights["@"+label.split(".")[0]]
        restored=row_expression(lookup[label],ungauged)*C**r
        proportional(restored,expr,label)
    return len(imported),len(physical)+len(new_covers),len(lifts)


def geometric_fixtures(parent):
    # Exact arithmetic on Q(sqrt(2)); coordinates are never sampled numerically.
    domain=sp.QQ.algebraic_field(rho)
    root=domain.from_sympy(rho)
    one=domain.one
    D=(3-root)**2
    torsion=(domain.zero,domain.zero)
    generator=(1+root,2*root)

    def add(P,Q):
        if P is None or Q is None:
            return Q if P is None else P
        x,y=P
        v,w=Q
        if x==v and y==-w:
            return None
        m=(3*x*x-D)/(2*y) if x==v else (w-y)/(v-x)
        X=m*m-x-v
        return X,m*(x-X)-y

    def negative(P):
        return P[0],-P[1]

    def components(q):
        # python-flint and Python-domain backends expose the same descending list.
        digits=q.to_list()
        digits=[domain.dom.zero]*(2-len(digits))+digits
        return tuple(domain.dom.to_sympy(z) for z in reversed(digits))

    P=add(generator,generator)
    H=add(P,P)
    candidates=(H,add(H,P),(3-root,domain.zero),add(P,(3-root,domain.zero)))
    lab={int(i):"x"+str(j) for i,j in parent["parent_coordinates"].items()}
    lab.update({int(i):n for i,n in parent["new_coordinates"].items()})
    refrows=[r for r in parent["residuals"] if r["name"].startswith(("testSquare.40.","sharedT.reference."))]
    for h in candidates:
        hp=add(h,negative(P))
        f=one/h[0]
        t=h[1]/h[0]
        g=one/hp[0]
        th=hp[1]/hp[0]
        vals={}
        for index,val,scale in ((15,f,1),(17,t,1),(19,g*g,2),(50,f*f,2),(99,th,1)):
            a,b=components(val)
            vals["x"+str(index)]=a
            vals["x"+str(index+1)]=b/scale
        for row in refrows:
            assert sum(int(q["coefficient"])*prod(vals[lab[n]] for n in q["monomial"])
                       for q in row["terms"])==0,row["name"]

    for left,right in ((H,P),(generator,negative(generator)),(P,add(P,torsion))):
        x,y=left
        X,Y=right
        s,t=y/x,Y/X
        F,G=one/x,one/X
        chord=(3*x*x-D)/(2*y) if x==X else (y+Y)/(x-X)
        h=chord-s
        pi=h+s+t
        line=pi*F
        assert F*(D*F+s*s)==one and G*(D*G+t*t)==one
        assert line==h*G and D*(F+G)==(s-t)*h-t*t
        assert line*(s-t)-D*F*G==one
        assert h*pi==add(left,negative(right))[0]
    return len(candidates),3


def shifted_pell_fixtures():
    # The t-labelled physical pair now represents r=t-z. Check the numerator
    # identity independently of the field equations and the choice of gauges.
    S,n,r,z = sp.symbols("S slope_n slope_r slope_z", nonzero=True)
    nn,rr,zz = 4*S/n,2*S/r,2*S/z
    L = z*(1+rr)+2*S
    H = L**2-z**2+4*S**2-4*(4*S**2/n)*L
    delta=(rr+zz+1)**2-2*nn*zz*(rr+zz+1)+zz**2-1
    assert sp.cancel(H-z**2*delta)==0
    for mu in range(-19,20,2):
        assert {0,(-2*mu)%4,(-3*mu)%4,(-mu)%4}==set(range(4))
    for exponent in range(0,40,2):
        mu=2*exponent+1
        terms=(0,-2*mu,-mu,6*exponent-3*mu)
        assert len({v%4 for v in terms})==4
        for trace_order in range(-3,mu+3):
            if trace_order==mu:
                continue  # Cancellation only increases the denominator order.
            pole_order=-2*exponent-mu-2*min(0,trace_order-mu)
            assert (pole_order>=0)==(trace_order<=0)
        assert -2*exponent-mu+2*mu==1
    # A combined scalar radical 5*7 and the stronger fixture anchor. Work in
    # the finite Pell rings so that even the fixture anchor is inexpensive.
    rad=5*7
    anchor=(2*20+1)//4+1
    exponent=193**anchor*rad
    for n in (1+193*rad,1-193*rad):
        for p,depth in ((193,anchor),(5,1),(7,1)):
            modulus=p**(depth+3)

            def multiply(a,b):
                x,z=a
                y,w=b
                return ((x*y+(n*n-1)*z*w)%modulus,(x*w+z*y)%modulus)

            e=exponent
            coeff=(1,0)
            base=(n,1)
            while e:
                if e%2:
                    coeff=multiply(coeff,base)
                base=multiply(base,base)
                e//=2
            y,z=coeff
            r=((n-1)*z+y-1)%modulus
            assert z%p**depth==0 and z%p**(depth+1)
            assert r%p**(depth+1)==0 and r%p**(depth+2)
            assert (y*y-(n*n-1)*z*z)%modulus==1

    # n=8 is divisible by four and n-1 has exact 7-adic order one.
    # Verify actual abscissa orders and leading classes over both 7-adic slots
    # for two Pell powers. The first slot has bad reduction in the given model.
    p,modulus=7,7**12
    labels=[]
    y,z=1,0
    for j in range(1,57):
        y,z=8*y+63*z,y+8*z
        if j in (28,56):
            r=7*z+y-1
            assert (r+z+1)**2-16*z*(r+z+1)+z*z==1
            assert (r//7)%7==0 and z%7==0 and z%49!=0
            labels.append((z,r))
    trace_terms={j:[] for j in range(len(labels))}
    for root_mod_p in (3,4):
        root=root_mod_p
        for _ in range(4):
            root=(root-(root*root-2)*pow(2*root,-1,modulus))%modulus
        assert (root*root-2)%modulus==0
        x,y=1+root,2*root
        a=-(3-root)**2
        inverse=pow(2*y,-1,modulus)
        initial=(0,1,2*y,3*x**4+6*a*x*x-a*a,
                 4*y*(x**6+5*a*x**4-5*a*a*x*x-a**3))

        @cache
        def psi(m):
            if m<=4:
                return initial[m]%modulus
            k=m//2
            if m%2:
                return (psi(k+2)*psi(k)**3-psi(k-1)*psi(k+1)**3)%modulus
            return (psi(k)*inverse*(psi(k+2)*psi(k-1)**2-psi(k-2)*psi(k+1)**2))%modulus

        def abscissa(m):
            denominator_root=psi(m)
            numerator=(x*denominator_root**2-psi(m-1)*psi(m+1))%modulus
            assert numerator%p and denominator_root%p==0 and denominator_root
            depth=0
            while denominator_root%p==0:
                denominator_root//=p
                depth+=1
            leading=numerator*pow(denominator_root,-2,p)%p
            assert leading in {1,2,4}
            return -2*depth,leading

        for j,(z,r) in enumerate(labels):
            vz,az=abscissa(z)
            vr,ar=abscissa(r)
            assert vz-vr==2 and az==ar
            trace_terms[j].append((vr,ar))
    for terms in trace_terms.values():
        low=min(v for v,_ in terms)
        assert low<0 and sum(unit for v,unit in terms if v==low)%p
    return len(labels)*2


def expansion(system, report):
    rows=system["residuals"]
    ex=193**20
    poly=Counter()
    for row in rows:
        residual=Counter()
        for t in row["terms"]:
            m=tuple(t["monomial"])
            assert m==tuple(sorted(m)) and len(m)<=2
            residual[m]+=int(t["coefficient"])*ex**t["parameterPower"]
        for a,ai in residual.items():
            for b,bi in residual.items():
                poly[tuple(sorted(a+b))]+=ai*bi
    poly={m:c for m,c in poly.items() if c}
    text=(HERE/"expanded-fixture.txt").read_text(encoding="ascii")
    spec=spec_from_file_location("joint_fixture_checker", JOINT/"check.py")
    joint=module_from_spec(spec)
    spec.loader.exec_module(joint)
    assert joint.parse_literal(text)==poly
    assert max(map(len,poly))==4 and poly[1,1,1,1]==1
    assert set(i for m in poly for i in m)==set(range(1,system["variables"]+1))
    assert report==dict(total_variables=system["variables"],exponent=20,residuals=len(rows),
                        monomials=len(poly),coefficient_bits=max(abs(c).bit_length() for c in poly.values()),
                        bytes=len(text),sha256_expanded=sha256(text.encode("ascii")).hexdigest())


if __name__=="__main__":
    system=json.loads((HERE/"system.json").read_text())
    parent=json.loads((JOINT/"system.json").read_text())
    report=json.loads((HERE/"census.json").read_text())
    a,b,d=verify(system,parent)
    refs,pairs=geometric_fixtures(parent)
    local=shifted_pell_fixtures()
    native_projection_fixtures()
    expansion(system,report)
    print(f"Verified {a} inherited, {b} independently reconstructed and {d} lift rows; "
          f"{refs} exact reference, {pairs} secant/tangent/torsion and {local} shifted seven-adic fixtures; "
          f"all {report['monomials']} fixture coefficients in {report['total_variables']} variables.")
