"""Generate the one-coordinate reduction of the one-conic source."""
from argparse import ArgumentParser
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "one_conic_quartic_20261206" / "system.json"
FIXTURE_N = 20


def build():
    base = json.loads(BASE.read_text())
    old = base["coordinates"]
    coordinates = [x for x in old if x != "u2"]
    index = {name: i for i, name in enumerate(coordinates, 1)}
    old_to_new = {j: index[name] for j, name in enumerate(old, 1) if name in index}
    removed = {"aggregate", "u2", "ls"}
    rows = []
    for row in base["residuals"]:
        if row["name"] in removed:
            continue
        copied = [{**term, "monomial": [old_to_new[i] for i in term["monomial"]]}
                  for term in row["terms"]]
        rows.append({"name": row["name"], "terms": copied})
    F, J, A, t0, t1, ls, d0, d1 = sp.symbols("F J A x2 x68 ls contact0_root contact1_root")
    for name, expression in (("aggregate", F*(t1-t0+17) + 6*(A+F+J)**2),
                             ("ls", F*(1-ls) - (d0+d1)**2)):
        variables = sorted(expression.free_symbols, key=str)
        terms = []
        for powers, coefficient in sp.Poly(expression, *variables).terms():
            monomial = sorted(index[str(v)] for v, p in zip(variables,powers)
                              for _ in range(p))
            assert len(monomial) <= 2 and coefficient.is_Integer
            terms.append({"parameterPower": 0, "monomial": monomial, "coefficient": str(coefficient)})
        terms.sort(key=lambda term: (term["parameterPower"], term["monomial"]))
        rows.append({"name": name, "terms": terms})
    assert len(coordinates) == 129 and coordinates[0] == "x1" and len(rows) == 110
    return {"variables": len(coordinates), "input": 1, "parameter": base["parameter"],
            "coordinates": coordinates, "residuals": rows}


def main(refresh):
    path = HERE.parent / "fifth_power_scalar_20261206" / "build.py"
    spec = spec_from_file_location("quartic_writer", path)
    writer = module_from_spec(spec)
    spec.loader.exec_module(writer)
    system = build()
    polynomial = writer.coefficients(system["residuals"], 193**FIXTURE_N)
    assert max(map(len, polynomial)) == 4 and polynomial[(1,)*4] == 1
    assert set().union(*map(set, polynomial)) == set(range(1, system["variables"]+1))
    expansion = writer.literal(polynomial)
    census = {"total_variables": system["variables"], "residuals": len(system["residuals"]),
              "fixture_exponent": FIXTURE_N, "monomials": len(polynomial),
              "coefficient_bits": max(abs(v).bit_length() for v in polynomial.values()),
              "bytes": len(expansion), "sha256_expanded": sha256(expansion.encode("ascii")).hexdigest()}
    files = {"system.json": json.dumps(system, separators=(",", ":"))+"\n",
             "census.json": json.dumps(census, indent=2)+"\n",
             "expanded-fixture.txt": expansion}
    for filename, content in files.items():
        if refresh:
            (HERE / filename).write_text(content, encoding="ascii")
        else:
            assert (HERE / filename).read_text(encoding="ascii") == content, filename
    print(json.dumps(census))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    main(parser.parse_args().refresh)
