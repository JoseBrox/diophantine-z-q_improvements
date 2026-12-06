"""Audit the specified three-list equations, source gauge and every quartic coefficient."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import json
import re

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "seventh_power_scalar_20261206" / "system173.json"


def residual(row, coordinates, parameter):
    return sum(int(t["coefficient"]) * parameter ** t["parameterPower"]
               * prod(coordinates[i] for i in t["monomial"]) for t in row["terms"])


def primitive_coefficients(expression):
    coefficients = sp.expand(expression).as_coefficients_dict()
    lcm = sp.ilcm(*[value.q for value in coefficients.values()])
    values = {m: int(lcm * a) for m, a in coefficients.items()}
    common = gcd(*values.values())
    return {m: a // common for m, a in values.items()}


def check_rows(system):
    source = json.loads(SOURCE.read_text())
    old = {row["name"]: row for row in source["residuals"]}
    new = {row["name"]: row for row in system["residuals"]}
    assert len(old) == len(source["residuals"]) == 145
    assert len(new) == len(system["residuals"]) == 138
    assert system["variables"] == 164 and system["input"] == 1 and system["parameter"] == "C=193^71"
    removed = {"shared.gate0", "shared.norm_error"}
    for j in range(3):
        removed.add(f"shared.inverse{j}")
        removed.add(f"balanced.detector{j}.poleInput.definition")
        for tail in ("contactCombination", "contactFourthPower", "contactRelation", "contactSquare"):
            removed.add(f"additive.detector{j}.{tail}")
        for tail in ("Bh.definition", "firstConic", "secondConic"):
            removed.add(f"bbnative.detector{j}.{tail}")
        for tail in ("p2.definition", "q2.definition"):
            removed.add(f"detector{j}.{tail}")
    assert old.keys() - new.keys() == removed
    parent = {int(n):i for n,i in system["parent_coordinates"].items()}
    fresh = {int(n):label for n,label in system["new_coordinates"].items()}
    assert set(parent).isdisjoint(fresh) and set(parent) | set(fresh) == set(range(1,165))
    assert parent[1] == 1 and len(set(parent.values())) == 133 and len(set(fresh.values())) == 31
    for label in old.keys()-removed:
        restored = [dict(t, monomial=[parent[i] for i in t["monomial"]]) for t in new[label]["terms"]]
        assert restored == old[label]["terms"], label

    src = {i:sp.Symbol(f"parent_{i}") for i in range(1,174)}
    names = {label:sp.Symbol(label) for label in fresh.values()}
    variables = {i:src[j] for i,j in parent.items()} | {i:names[label] for i,label in fresh.items()}
    N = sp.Symbol("parameter")
    v = names.__getitem__

    # Read the source gauge from the actual N=71 norm relation.  The
    # coordinate pair is uW with u=1/c, and the old D-coordinate is uD.
    A,B,oldD = (src[i] for i in (151,152,153))
    c,u,u2 = (src[i] for i in (157,158,159))
    assert sp.expand(residual(old["shared.norm_error"],src,N).subs(u2,u**2)
                     - (2*A*oldD-(A-u)**2+2*B**2)) == 0
    assert sp.expand(residual(old["unit.c_inverse"],src,N)-(u*c-1)) == 0
    assert sp.expand(residual(old["unit.c_inverse_square"],src,N)-(u2-u**2)) == 0
    Wreal,Wimag = A/u,B/u
    trace = 2*Wreal/(Wreal**2-2*Wimag**2)
    assert sp.cancel(trace/u - 2*A/(A**2-2*B**2)) == 0
    # Both legacy aggregate rows use unscaled slope coordinates. Check
    # the retained abscissa gauges separately against all three source lists.
    slopes = [src[i] for i in (2,68,160)]
    for j,(t,coord) in enumerate(zip(slopes,(60,69,165))):
        assert sp.expand(residual(old[f"additive.detector{j}.contactSquare"],src,N) -
                         ((32*t)**2-src[coord])) == 0

    expected = {}
    a = sp.Rational(25,16)
    z,Z,q,D = (v(k) for k in ("first","second","first_weight","second_weight"))
    for prefix,T,g in (("first",z,q),("second",Z,D)):
        T2 = v(prefix+"_square")
        expected[prefix+".square"] = T2-T**2
        numerator = sp.Poly(g*T*(T-1)-(T-a)**3,T)
        expected[prefix+".weight"] = sum(numerator.nth(k)*basis for k,basis in
                                         enumerate((1,T,T2,T2*T)))
        assert a*(a-1) != 0
    denominator,S,S2 = (v(k) for k in ("denominator","correction","correction_square"))
    expected.update({"cover.bridge":v("bridge")**2-q*Z,
                     "cover.denominator":denominator-(1+q)**2,
                     "cover.correction":denominator*(S-1)-(Z-1),
                     "cover.correction_square":S2-S**2,
                     "cover.scalar":c-D*S2})

    for j,(slope,branch) in enumerate(zip(slopes,(z,z-1,Z-1))):
        label = f"list{j}"
        h,hh,root,partial = [v(label+"_"+k) for k in ("abscissa","square","root","partial")]
        A0,B0,L0 = (h-77**2)*(h-23**2),(h-21**2)*(h-75**2),h-51**2

        def reduced(expression):
            return sp.expand(expression).subs(h**3, h*hh).subs(h**2,hh)

        expected[label+".abscissa"] = h-(32*slope)**2
        expected[label+".square"] = hh-h**2
        lhs,rhs = root*partial-L0*B0, branch*root-A0*partial
        expected[label+".partial"],expected[label+".target"] = reduced(lhs),reduced(rhs)
        assert sp.expand(A0*lhs+root*rhs -
                         (branch*root**2-prod(h-i*i for i in (77,23,21,75,51)))) == 0

    norm,s = v("norm"),v("receiver")
    P,T,p,t,X,U,V = (v("native_"+k) for k in ("P","Z","p","q","X","U","V"))
    d = sp.Rational(7,9)
    expected.update({"receiver.norm":norm-(A**2-2*B**2), "receiver.trace":(s-1)*norm-2*A,
                     "native.P":c*P-d*p**2, "native.Z":c*T-d*t**2,
                     "native.X":X-(1-P*T), "native.UV":U*V-(s**2-d*c),
                     "native.ratio":(X+P-T)*U-(X-P+T)*V})
    assert sp.expand(expected["native.ratio"].subs(X,1-P*T) -
                     ((1+P)*(1-T)*U-(1-P)*(1+T)*V)) == 0
    assert new.keys() - old.keys() == expected.keys() and len(expected)==28
    for label,expression in expected.items():
        lhs = primitive_coefficients(residual(new[label], variables, N))
        rhs = primitive_coefficients(expression)
        assert lhs == rhs or lhs == {m:-k for m,k in rhs.items()}, label
        assert gcd(*(int(t["coefficient"]) for t in new[label]["terms"])) == 1
    # Exact native example at d=7/9, b=1/4; unequal torus coordinates.
    example = {c:sp.Rational(9,7),s:2,P:sp.Rational(1,4),T:sp.Rational(1,9),
               p:sp.Rational(9,14),t:sp.Rational(3,7),X:sp.Rational(35,36),
               U:sp.Rational(3,2),V:2}
    assert all(expression.subs(example)==0 for label,expression in expected.items()
               if label.startswith("native."))


def check_local_examples():
    # Exercise the three odd-support implications independently of the
    # completeness theorem. Include exterior numerator/denominator behavior.
    a = Fraction(25,16)
    positions = tuple(Fraction(k,32) for i in (77,23,21,75,51) for k in (i,-i))
    gamma = {2,3,5,7,11,13,17,19,23,37,41,2399}
    for x,y in combinations(positions,2):
        assert set(sp.factorint(abs((x-y).numerator))) <= gamma
    for x in (a,a-1):
        assert set(sp.factorint(abs(x.numerator)*x.denominator)) <= gamma

    def phi(x):
        return (x-a)**3/(x*(x-1))

    for p in (29,31,43):
        def ordp(x):
            assert x
            def of(value):
                k=0
                while value%p==0:
                    k += 1
                    value //= p
                return k
            return of(x.numerator)-of(x.denominator)

        samples = sorted({center+unit*Fraction(p)**depth for center in (0,1,a)
                          for unit in (1,2,-1) for depth in (-3,-2,-1,1,2,3)}-{0,1,a})
        seen = set()
        for z in samples:
            q = phi(z)
            if q == -1:
                continue
            for Z in samples:
                if ordp(q*Z)%2:
                    continue
                correction = 1+(Z-1)/(1+q)**2
                if not correction:
                    continue
                order = ordp(phi(Z)*correction**2)
                mask = tuple(ordp(x)%2 for x in (z,z-1,Z-1))
                seen.add(mask)
                if any(mask):
                    assert order < 0 and order%2
        assert {(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)} <= seen


def check_literal(system):
    poly = Counter()
    for row in system["residuals"]:
        terms = [(t["monomial"], int(t["coefficient"])*193**(71*t["parameterPower"]))
                 for t in row["terms"]]
        assert all(len(m)<=2 for m,_ in terms)
        for m,c in terms:
            for n,d in terms:
                poly[tuple(sorted(m+n))] += c*d
    poly = {m:c for m,c in poly.items() if c}
    raw = (HERE/"expanded-specified.txt").read_bytes()
    text = raw.decode("ascii")
    parts = re.findall(r"[+-]?[^+-]+",text)
    assert "".join(parts)==text
    parsed = {}
    for token in parts:
        sign = -1 if token[0]=="-" else 1
        factors = token.lstrip("+-").split("*")
        coefficient = sign if factors[0].startswith("x") else sign*int(factors.pop(0))
        indices = []
        for factor in factors:
            match = re.fullmatch(r"x([1-9][0-9]*)(?:\^([2-4]))?",factor)
            assert match, factor
            indices += [int(match[1])]*int(match[2] or 1)
        monomial = tuple(indices)
        assert indices == sorted(indices) and monomial not in parsed
        parsed[monomial] = coefficient
    assert parsed == poly and max(map(len, poly)) == 4 and poly[(1,1,1,1)] == 1
    assert set().union(*(set(m) for m in poly)) == set(range(1,165))
    census = {"total_variables":164, "exponent":71, "residuals":138,
              "monomials":len(poly), "coefficient_bits":max(abs(n).bit_length() for n in poly.values()),
              "bytes":len(raw), "sha256_expanded":sha256(raw).hexdigest()}
    assert census == json.loads((HERE/"census.json").read_text())
    print("110 retained and 28 reconstructed quadratic rows verified; "
          "source gauge, local branch examples and full quartic coefficients verified.")
    print(json.dumps(census))


if __name__=="__main__":
    system = json.loads((HERE/"system.json").read_text())
    check_rows(system)
    check_local_examples()
    check_literal(system)
