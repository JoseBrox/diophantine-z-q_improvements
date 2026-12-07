"""Audit the 130-to-129 symbolic change and parse every N=20 coefficient."""
from collections import Counter
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def read_rows(package):
    table = json.loads((package/"system.json").read_text())
    names = table["coordinates"]
    assert len(names) == len(set(names)) == table["variables"]
    assert names[table["input"]-1] == "x1"
    rows = {}
    for row in table["residuals"]:
        assert row["name"] not in rows
        form = {}
        for term in row["terms"]:
            ids = term["monomial"]
            assert ids == sorted(ids) and len(ids) <= 2
            assert all(1 <= i <= len(names) for i in ids)
            power = term["parameterPower"]
            assert isinstance(power, int) and power >= 0
            key = (power, tuple(sorted(names[i-1] for i in ids)))
            assert key not in form and int(term["coefficient"]) != 0
            form[key] = int(term["coefficient"])
        rows[row["name"]] = form
    return table, rows


def phase_zero(row):
    return {(0, tuple(sorted(key))): value for key, value in row.items()}


def square_system(table, exponent):
    result = Counter()
    for row in table["residuals"]:
        form = Counter()
        for term in row["terms"]:
            form[tuple(term["monomial"])] += int(term["coefficient"])*193**(exponent*term["parameterPower"])
        for (left, a), (right, b) in combinations_with_replacement(form.items(), 2):
            result[tuple(sorted(left+right))] += (1 if left == right else 2)*a*b
    return {monomial:value for monomial,value in result.items() if value}


def parse_literal(body, width):
    expression = body.strip()
    pieces = re.findall(r"[+-]?[^+-]+", expression)
    assert "".join(pieces) == expression
    values = {}
    for term in pieces:
        sign = -1 if term.startswith("-") else 1
        factors = term.lstrip("+-").split("*")
        coefficient = 1
        if factors[0].isdigit():
            coefficient = int(factors.pop(0))
        monomial = []
        for factor in factors:
            match = re.fullmatch(r"x([1-9][0-9]*)(?:\^([1-4]))?", factor)
            assert match, factor
            index = int(match[1])
            assert index <= width
            monomial.extend([index]*int(match[2] or 1))
        assert monomial == sorted(monomial) and len(monomial) <= 4
        key = tuple(monomial)
        assert key not in values and coefficient != 0
        values[key] = sign*coefficient
    return values


def main():
    base, old = read_rows(HERE.parent/"one_conic_quartic_20261206")
    table, new = read_rows(HERE)
    assert [x for x in base["coordinates"] if x != "u2"] == table["coordinates"]
    assert table["variables"] == 129 and len(new) == 110
    unchanged = set(old) - {"u2", "ls", "aggregate"}
    assert set(new) == unchanged | {"ls", "aggregate"}
    assert all(old[name] == new[name] for name in unchanged)
    assert new["ls"] == phase_zero({
        ("F",): 1, ("F","ls"): -1, ("contact0_root","contact0_root"): -1,
        ("contact0_root","contact1_root"): -2, ("contact1_root","contact1_root"): -1})
    assert new["aggregate"] == phase_zero({
        ("F","x68"): 1, ("F","x2"): -1, ("F",): 17,
        ("A","A"): 6, ("F","F"): 6, ("J","J"): 6,
        ("A","F"): 12, ("A","J"): 12, ("F","J"): 12})

    census = json.loads((HERE/"census.json").read_text())
    body = (HERE/"expanded-fixture.txt").read_bytes()
    exponent = census["fixture_exponent"]
    assert isinstance(exponent, int) and exponent == 20
    expected = square_system(table, exponent)
    assert parse_literal(body.decode("ascii"), 129) == expected
    assert expected[(1,1,1,1)] == 1 and max(map(len, expected)) == 4
    assert set().union(*map(set, expected)) == set(range(1,130))
    assert census == {"total_variables": 129, "residuals": 110, "fixture_exponent": exponent,
                      "monomials": len(expected), "coefficient_bits": max(abs(v).bit_length() for v in expected.values()),
                      "bytes": len(body), "sha256_expanded": sha256(body).hexdigest()}
    print(f"PASS: all 108 retained rows, both new rows and {len(expected)} coefficients")


if __name__ == "__main__":
    main()
