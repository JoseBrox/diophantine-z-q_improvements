"""Verify the four saturation rows and the exact free-variable specialization."""
import argparse
import hashlib
import json
from pathlib import Path

HASHES = {
    35: '805b6972d5f94ebd1c7b9f5fb43a1c5c14fe253538c6769d6432f0b1b25a2c28',
    37: '40376eb65e12192b4d5e38dfecd01f8cfc3aa1c32e1d5f71b7709976a358e0a1',
}


def run(path):
    raw = path.read_bytes()
    obj = json.loads(raw)
    width = obj['variables']
    assert hashlib.sha256(raw).hexdigest() == HASHES[width]
    shift = width-35
    u = 30+shift
    free = {i+shift for i in [25,26,27,28,33]}
    top = {}
    for row in obj['residuals']:
        terms = [t for t in row['terms'] if len(t['monomial']) == 3]
        if not terms:
            continue
        assert all(t['parameterPower'] == 0 for t in terms)
        cubics = {tuple(t['monomial']):int(t['coefficient']) for t in terms}
        assert all(u in monomial or not free.intersection(monomial) for monomial in cubics)
        top[row['name']] = cubics
    assert len(top) == 17
    def times_u(a,b):
        return tuple(sorted([a+shift,b+shift,u]))
    expected = {
        'commonScale.product': {times_u(23,23):-1,times_u(25,26):1},
        'commonScale.first': {times_u(27,27):-7},
        'commonScale.second': {times_u(28,28):-7},
        'contact.harmonicSix': {times_u(33,33):3,times_u(34,34):-3},
    }
    for name,p in expected.items():
        assert top[name] == p, (width,name)
    print(f'{width} variables: all four multiples of u and free-coordinate supports certified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('system', nargs='+', type=Path)
    for path in parser.parse_args().system:
        run(path)
