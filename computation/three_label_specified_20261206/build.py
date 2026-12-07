"""Build the three-slope specialization of the three-label quartic."""
from argparse import ArgumentParser
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "three_label_abscissa_20261206"
EXPONENT = 108
EXTRA = ("slope2", "contact2_square", "contact2_root", "contact2_partial",
         "inner_weight", "outer_cover", "inner_root", "outer_square",
         "outer_weight", "slope_correction", "correction", "correction_square")


def build():
    source = json.loads((PARENT / "system.json").read_text())
    names = source["coordinates"] + list(EXTRA)
    symbols = dict(zip(names, sp.symbols(" ".join(names))))
    rows = [row for row in source["residuals"] if row["name"] not in {"joint.gauge", "aggregate"}]

    def add(name, value):
        terms = []
        local = sorted(value.free_symbols, key=str)
        for monomial, coefficient in sp.Poly(value, *local).terms():
            ids = sorted(names.index(str(v)) + 1 for v, n in zip(local, monomial) for _ in range(n))
            assert len(ids) <= 2 and coefficient.is_Integer
            terms.append(dict(parameterPower=0, monomial=ids, coefficient=str(coefficient)))
        rows.append(dict(name=name, terms=sorted(terms, key=lambda t: (t["parameterPower"], t["monomial"]))))

    z, z2, q, Z, u, Z2, Q, h, S, S2 = (
        symbols[k] for k in ("cover", "cover_square", *EXTRA[4:]))
    c = symbols["x155"]

    def cubic(t, square, w):
        # 4096*w*t*(t-1) = (16*t-25)^3; t^2 is pinned separately.
        return 4096*w*(square-t) - (4096*t*square-19200*square+30000*t-15625)

    add("tower.inner", cubic(z, z2, q))
    add("tower.inner_root", q*Z-u*u)
    add("tower.outer_square", Z2-Z*Z)
    add("tower.outer", cubic(Z, Z2, Q))
    add("tower.slope_correction", (1+q)*h-(Z-1))
    add("tower.correction", (1+q)*(S-1)-h)
    add("tower.correction_square", S2-S*S)
    add("tower.common_weight", c-Q*S2)

    t, sq, root, partial = (symbols[k] for k in EXTRA[:4])
    def pair(a, b):
        return 1024*sq-32*(a+b)*t+a*b
    add("joint.list2.square", sq-t*t)
    add("joint.list2.partial", root*partial-pair(21,-75)*pair(51,77))
    add("joint.list2.factorized_cover", (Z-1)*root-pair(-77,23)*partial)

    t0, t1 = symbols["x2"], symbols["x68"]
    ha, hb = symbols["nha"], symbols["nhb"]
    pa = ha + symbols["nsa"] + symbols["nta"]
    pb = hb + symbols["nsb"] + symbols["ntb"]
    real = ha*pa + 2*hb*pb + symbols["pTa"] + symbols["pZa"]
    imag = ha*pb + hb*pa + symbols["pTb"] + symbols["pZb"]
    add("aggregate.real", 2*(t0-t1)+64+real)
    add("aggregate.both", 2*(t1-t)+64+real-imag)

    return dict(variables=len(names), input=1, parameter=f"C=193^{EXPONENT}",
                coordinates=names, residuals=rows)


def main(write):
    spec = spec_from_file_location("quartic_writer", HERE.parent / "fifth_power_scalar_20261206" / "build.py")
    writer = module_from_spec(spec)
    spec.loader.exec_module(writer)
    source = build()
    poly = writer.coefficients(source["residuals"], 193**EXPONENT)
    assert max(map(len, poly)) == 4 and poly[(1,)*4] == 1
    assert set().union(*map(set,poly)) == set(range(1,source["variables"]+1))
    literal = writer.literal(poly)
    census = dict(total_variables=source["variables"], exponent=EXPONENT, residuals=len(source["residuals"]),
                  monomials=len(poly), coefficient_bits=max(abs(x).bit_length() for x in poly.values()),
                  bytes=len(literal), sha256_expanded=sha256(literal.encode("ascii")).hexdigest())
    for name, body in (("system.json", json.dumps(source,separators=(",",":"))+"\n"),
                       ("expanded-specified.txt", literal), ("census.json", json.dumps(census, indent=2)+"\n")):
        path = HERE/name
        if write:
            path.write_text(body, encoding="ascii")
        else:
            assert path.read_text(encoding="ascii") == body, name
    print(json.dumps(census))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    main(parser.parse_args().refresh)
