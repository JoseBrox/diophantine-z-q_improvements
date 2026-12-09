"""Exact coefficient generator and regression checks for the two-anchor theorem.

Only coefficients chosen as in the existence proof are defining members.
The default numerical root/anchor/shift lists are algebraic fixtures.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
import importlib.util
import json
from math import lcm
from pathlib import Path

PARENT = Path(__file__).resolve().parents[1] / "square_ratio_contacts_20261209" / "check.py"
spec = importlib.util.spec_from_file_location("square_ratio_parent", PARENT)
parent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(parent)


def build(left_roots, right_roots, B, shift):
    B, shift = Q(B), Q(shift)
    obj = parent.build(parent.source(), parent.coefficients(left_roots),
                       parent.coefficients(right_roots), False)
    den = lcm(B.denominator, shift.denominator)
    out = []
    for r in obj["residuals"]:
        if r["name"] != "height.linearTrace":
            assert all(p == 0 for p, _, _ in parent.unpack(r))
            out.append(r)
            continue
        terms = defaultdict(Q)
        for p, m, c in parent.unpack(r):
            terms[m] += c * B**p
        terms[(26,)] -= 16 * shift
        terms = [(0, m, den*c) for m, c in sorted(terms.items()) if c]
        assert all(c.denominator == 1 for _, _, c in terms)
        out.append(parent.row(r["name"], [(p, m, int(c)) for p, m, c in terms]))
    obj.update(status="Algebraic specialization; defining only with the proof's sufficient coefficient choices",
               residuals=out, parameter=None, anchor=str(B), shift=str(shift),
               height_row_multiplier=den)
    return obj


def check(obj, left, right, B, shift):
    rows = obj["residuals"]
    assert obj["variables"] == 45 and len(rows) == 35
    assert max(len(m) for r in rows for _, m, _ in parent.unpack(r)) == 2
    old = parent.build(parent.source(), parent.coefficients(left), parent.coefficients(right), False)
    for r, o in zip(rows, old["residuals"]):
        assert r["name"] == o["name"]
        if r["name"] != "height.linearTrace":
            assert r == o
        else:
            den = obj["height_row_multiplier"]
            for j in range(1, 21):
                values = {i: Q(i-j, j+1) for i in range(1, 46)}
                assert parent.row_value(r, values) == den * (parent.row_value(o, values, Q(B))
                                                              -16*Q(shift)*values[26])
    first = parent.expansion(rows, False)
    assert first == parent.expansion(rows, True)
    assert first[0, (1, 1, 1, 1)] == 1
    assert max(len(m) for _, m in first) == 4
    assert {i for _, m in first for i in m} == set(range(1, 46))
    return len(first)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--left-roots", type=int, nargs=4, default=[1, 4, 7, 8])
    parser.add_argument("--right-roots", type=int, nargs=4, default=[2, 3, 5, 9])
    parser.add_argument("--anchor", type=Q, default=Q(41,9))
    parser.add_argument("--shift", type=Q, default=Q(241,25))
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    for B,c in [(args.anchor,args.shift),(Q(9),Q(8)),(Q(123457,121),Q(169,36))]:
        obj = build(args.left_roots,args.right_roots,B,c)
        n = check(obj,args.left_roots,args.right_roots,B,c)
        print(f"PASS: B={B}, c={c}: 45 variables, 35 quadrics, {n} monomials, degree 4, primitive")
    if args.write:
        args.write.write_text(json.dumps(build(args.left_roots,args.right_roots,args.anchor,args.shift),indent=2)+"\n")
    # Two independent coefficient curves and their nonisogeny at 23.
    for a2,a4,y,lam,j,count,double in [
            (-10,24,8,Q(3,2),Q(21952,9),24,(Q(25,4),Q(-15,8))),
            (6,-40,24,Q(-5,2),Q(3796416,1225),32,(Q(169,36),Q(-1495,216)))]:
        x,y = Q(8),Q(y)
        assert y*y == x**3+a2*x*x+a4*x
        slope = (3*x*x+2*a2*x+a4)/(2*y)
        x2 = slope*slope-a2-2*x
        assert (x2,-y+slope*(x-x2)) == double
        assert (9*x2+3*a2).denominator > 1
        assert 256*(1-lam+lam*lam)**3/(lam*lam*(1-lam)**2) == j
        assert j.denominator > 1
        assert 1+sum((v*v-x*x*x-a2*x*x-a4*x)%23==0
                     for x in range(23) for v in range(23)) == count
    eta,kinv=Q(1,1000),Q(1,10000)
    assert Q(1,4)-Q(1,100)-2*(1+eta)*kinv > Q(23,100)
    assert 2-Q(1,100)-2*eta*kinv > Q(198,100)
    assert Q(97,100)*Q(239,100)-Q(226,100) == Q(583,10000)
    for a in range(1,5):
        for x in [Q(-1,3),Q(1,5),Q(3)]:
            for r in [Q(0),Q(3,7),Q(-4,9)]:
                B=Q(41,9)
                assert B-2*r*r/a+8*a*(x*x+r/(2*a))**2 == B+8*(a*x**4+r*x*x)
    print("PASS: elliptic identities, two point counts, square completion, strict margins.")
    print("No numerical defining specialization or independent verification of the conjectures is claimed.")

if __name__ == "__main__":
    main()
