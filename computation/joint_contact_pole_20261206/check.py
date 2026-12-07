"""Independent checks of the joint ordinary-pole quartic and its ASCII fixture."""
from collections import Counter
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import gcd, lcm, prod
from pathlib import Path
import json
import re

import sympy as sp


HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "seventh_power_scalar_20261206"


def read(path):
    return json.loads(path.read_text(encoding="ascii"))


def named_rows(system):
    rows = system["residuals"]
    result = {r["name"]: r["terms"] for r in rows}
    assert len(rows) == len(result)
    return result


def sparse(terms, numbering=None):
    result = {}
    for t in terms:
        m = tuple(t["monomial"])
        assert tuple(sorted(m)) == m and len(m) <= 2
        if numbering is not None:
            m = tuple(sorted(numbering[i] for i in m))
        key = (t["parameterPower"], m)
        assert key not in result and t["parameterPower"] >= 0
        result[key] = int(t["coefficient"])
        assert result[key]
    return result


def native_expression(terms, xs, parameter):
    return sum(int(t["coefficient"]) * parameter**t["parameterPower"]
               * prod(xs[i] for i in t["monomial"]) for t in terms)


def primitive_dict(expression):
    # Primitive part only. The sign of a residual does not change its square.
    expression = sp.expand(expression)
    coeffs = {m: Fraction(v) for m, v in expression.as_coefficients_dict().items()}
    denominator = lcm(*(v.denominator for v in coeffs.values()))
    integers = {m: int(v * denominator) for m, v in coeffs.items()}
    content = reduce(gcd, integers.values(), 0)
    return {m: n // content for m, n in integers.items()}


def check_chart(source, target):
    old, new = named_rows(source), named_rows(target)
    assert source["variables"] == 159 and target["variables"] == 154
    assert source["input"] == target["input"] == 1
    assert target["parameter"] == "C=193^N"
    numbered = {int(n): i for n, i in target["parent_coordinates"].items()}
    fresh = {label: int(n) for n, label in target["new_coordinates"].items()}
    assert len(numbered) == len(set(numbered.values())) == 132
    assert len(fresh) == len(target["new_coordinates"]) == 22
    assert set(numbered).isdisjoint(fresh.values())
    assert set(numbered) | set(fresh.values()) == set(range(1, 155))
    assert numbered[1] == 1

    removed = {"shared.gate0", "shared.inverse0", "shared.inverse1",
               "shared.norm_error"}
    for j in (0, 1):
        for tail in ("contactCombination", "contactFourthPower", "contactRelation", "contactSquare"):
            removed.add(f"additive.detector{j}.{tail}")
        removed.add(f"balanced.detector{j}.poleInput.definition")
        for tail in ("Bh.definition", "firstConic", "secondConic"):
            removed.add(f"bbnative.detector{j}.{tail}")
        for tail in ("p2.definition", "q2.definition"):
            removed.add(f"detector{j}.{tail}")
    assert removed <= old.keys()
    assert old.keys() - new.keys() == removed
    for name in old.keys() - removed:
        assert sparse(new[name], numbered) == sparse(old[name]), name

    xs = sp.symbols("x0:155")
    parameter = sp.Symbol("C")
    old_symbols = {i: xs[n] for n, i in numbered.items()}

    def var(label):
        return xs[fresh[label]]

    def equal(name, expression, primitive=False):
        actual = native_expression(new[name], xs, parameter)
        if primitive:
            a = primitive_dict(actual)
            b = primitive_dict(expression)
            assert a == b or a == {m: -v for m,v in b.items()}, name
            assert sp.gcd_list(list(sp.expand(actual).as_coefficients_dict().values())) == 1
        else:
            assert sp.expand(actual - expression) == 0, name

    def field(i):
        return (old_symbols[i], old_symbols[i + 1])

    def times(x, y):
        a, b = x
        d, e = y
        return (a*d + 2*b*e, a*e + b*d)

    c, u, v = [old_symbols[i] for i in (155, 156, 157)]
    equal("unit.c_inverse", c*u-1)
    equal("unit.c_inverse_square", v-u**2)
    # W gauge in pinned a90471a, homogeneous_gate_20261127/README.md §2.
    # The four symbols A1,A4,B3,B0 occur as two parity-separated factors.
    slope_recip = field(117)
    aux_recip = field(141)
    p, f, y, ws = [field(i) for i in (97, 93, 158, 150)]
    a1_square = times(slope_recip, slope_recip)
    phi = (v*(1+aux_recip[0]) + a1_square[0], v*aux_recip[1] + a1_square[1])
    lc = (v+old_symbols[131]+old_symbols[19], -old_symbols[132]-2*old_symbols[20])
    for i in range(2):
        equal(f"mixed.factor.{i}", u*f[i]-phi[i])
        equal(f"mixed.product4a.{i}", u*y[i]-times(p, f)[i])
        equal(f"mixed.product4b.{i}", v*ws[i]-times(y, lc)[i])

    # The old physical aggregate is retained. In particular the slope
    # difference still equals the unmodified weighted trace.
    t0, t1 = old_symbols[2], old_symbols[68]
    aggregate = native_expression(old["new.aggregate"], old_symbols, parameter)
    assert not sp.expand(aggregate-2*c*(t0-t1)).has(t0,t1)
    z, zz = var("cover"), var("cover_square")
    expected = {"cover_square": zz-z**2}

    # Start with the divisor presentation of c; reduce all z^2 by the
    # available square wire, including z^3 = z*zz.
    a, b = sp.Rational(25,16), sp.Rational(9,16)
    q = sp.Poly(c*z*(z-1) - (z-a)**2*(z-b), z)
    expected["gauge"] = sum(q.nth(i)*(1,z,zz,z*zz)[i] for i in range(4))

    for j, t in enumerate((t0, t1)):
        h, h2, h3, root, rsq = [var(f"contact{j}_{k}") for k in
            ("abscissa", "square", "cube", "root", "root_square")]
        expected.update({f"list{j}.abscissa": v*h-(32*t)**2,
                         f"list{j}.square": h2-h**2, f"list{j}.cube": h3-h*h2,
                         f"list{j}.square_witness": rsq-root**2})
        contact = sp.Poly(prod(h-r**2 for r in (21,23,51,75,77)), h)
        basis = (1,h,h2,h3,h2**2,h2*h3)
        expected[f"list{j}.cover"] = sum(contact.nth(i)*b for i,b in enumerate(basis))-(z-j)*rsq

    den, w, pole = [var(k) for k in ("trace_denominator","trace_ratio","joint_pole")]
    A, B = ws
    norm = A**2 - 2*B**2
    # For W=(A+B*sqrt(2))/v, c*Tr(1/W)=2*u*A/norm.
    expected["trace_denominator"] = den - (norm+2*u*A)
    expected["trace_ratio"] = (1-w)*den-2*u*A
    expected["pole"] = 9*u*pole-7*w**2
    e, p0, first, second, q0, p2, q2 = [var("pole_"+k) for k in
        ("e","p","first","second","q","p2","q2")]
    expected.update({"pole_p2": p2-p0**2, "pole_q2": q2-q0**2,
                     "native_first": e**2+pole*p2-1,
                     "native_middle": first*second-e*(1-pole),
                     "native_last": first**2-second**2-pole*q2})
    assert set("joint."+name for name in expected) == new.keys()-old.keys()
    for name, expression in expected.items():
        equal("joint."+name, expression, primitive=True)
    return len(old)-len(removed), len(expected)


def check_lucas_depths():
    def power(matrix, exponent, modulus):
        def multiply(a, b):
            return tuple(sum(a[2*i+k]*b[2*k+j] for k in (0,1)) % modulus
                         for i in (0,1) for j in (0,1))
        answer = (1,0,0,1)
        while exponent:
            if exponent % 2:
                answer = multiply(answer, matrix)
            matrix = multiply(matrix, matrix)
            exponent //= 2
        return answer

    cases = 0
    for h in range(1, 19):
        for multiplier in (1,2,3,5,8,11):
            a = 6*7**h*multiplier
            modulus = 7**(2*h+3)
            # M^a=(U_(a+1),-U_a;U_a,-U_(a-1)).
            entries = power((a+1,-1,1,0),a,modulus)
            t, numerator = entries[2], -entries[3]
            b = numerator*pow(a-1,-1,modulus) % modulus
            assert t % 7**(2*h) == 0 and t % 7**(2*h+1) != 0
            assert (b-1) % 7**h == 0 and (b-1) % 7**(h+1) != 0
            cases += 1
    squares = {i*i % 7 for i in range(1,7)}
    assert 6 not in squares
    assert all((3*x+6*y) % 7 for x in squares for y in squares)
    return cases


def parse_literal(raw):
    assert raw and raw == raw.strip()
    token = re.compile(r"([+-]?)(?:(\d+)(?=\*|[+-]|$)\*?)?((?:x\d+(?:\^\d+)?(?:\*(?=x)|(?=[+-]|$)))*)")
    result = {}
    pos = 0
    while pos < len(raw):
        m = token.match(raw, pos)
        assert m and m.end() > pos, raw[pos:pos+50]
        sign, coefficient, variables = m.groups()
        assert (not pos or sign) and (coefficient or variables)
        powers = re.findall(r"x(\d+)(?:\^(\d+))?", variables)
        monomial = tuple(sorted(i for n,e in powers for i in [int(n)]*int(e or 1)))
        assert monomial not in result
        result[monomial] = (-1 if sign=="-" else 1)*int(coefficient or 1)
        pos = m.end()
    return result


def check_expansion(system, report, literal):
    parameter = 193**report["exponent"]
    sums = Counter()
    for terms in named_rows(system).values():
        row = Counter()
        for (power, m), coeff in sparse(terms).items():
            row[m] += coeff*parameter**power
        for m, a in row.items():
            for n, b in row.items():
                sums[tuple(sorted(m+n))] += a*b
    expanded = {m:v for m,v in sums.items() if v}
    actual = parse_literal(literal)
    assert expanded == actual
    assert set(i for m in actual for i in m) == set(range(1,155))
    assert actual[(1,1,1,1)] == 1 and max(map(len,actual)) == 4
    measured = {"total_variables":154, "exponent":21, "residuals":len(system["residuals"]),
                "monomials":len(actual), "coefficient_bits":max(abs(v).bit_length() for v in actual.values()),
                "bytes":len(literal.encode("ascii")), "sha256_expanded":sha256(literal.encode("ascii")).hexdigest()}
    assert measured == report
    return measured


if __name__ == "__main__":
    source = read(PARENT/"system159.json")
    system = read(HERE/"system.json")
    retained, added = check_chart(source, system)
    cases = check_lucas_depths()
    report = check_expansion(system, read(HERE/"census.json"),
                             (HERE/"expanded-fixture.txt").read_text(encoding="ascii"))
    print(f"Verified {retained} unchanged and {added} reconstructed rows, the mixed field gauge, "
          f"{cases} exact 7-adic Lucas fixtures, and all {report['monomials']} fixture coefficients in {report['bytes']} bytes.")
