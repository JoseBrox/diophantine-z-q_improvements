#!/usr/bin/env python3
"""Expand a sextic carrier export without its generator and verify published bytes."""

from math import gcd
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from random import Random
import re


EXPANDED_TERM = re.compile(r'([+-]?\d+)((?:\*x\d+)*)')
VARIABLE = re.compile(r'\*x(\d+)')


def as_json(path):
    with path.open() as stream:
        return json.load(stream)


def exact_expansion(rows, scale):
    result = defaultdict(int)
    compiled_rows = []
    for row in rows:
        terms = defaultdict(int)
        for term in row['terms']:
            powers = term['parameterPower']
            monomial = tuple(term['monomial'])
            assert powers >= 0 and monomial == tuple(sorted(monomial)) and len(monomial) <= 3
            terms[monomial] += int(term['coefficient'])*scale**powers
        terms = {m: c for m, c in terms.items() if c}
        assert terms
        compiled_rows.append(terms)
        for term, c in terms.items():
            result[tuple(sorted(term+term))] += c*c
        for (m1, c1), (m2, c2) in combinations(terms.items(), 2):
            result[tuple(sorted(m1+m2))] += 2*c1*c2
    return compiled_rows, {m: c for m, c in result.items() if c}


def parse_expanded(text):
    result = {}
    end = 0
    for match in EXPANDED_TERM.finditer(text):
        start, new_end = match.span()
        assert start == end
        end = new_end
        coefficient, factors = match.groups()
        monomial = tuple(map(int, VARIABLE.findall(factors)))
        assert monomial not in result
        result[monomial] = int(coefficient)
    assert end == len(text.rstrip('\n'))
    return result


def eval_mod(terms, assignment, p):
    result = 0
    for monomial, coefficient in terms.items():
        this_term = coefficient % p
        for position in monomial:
            this_term = this_term*assignment[position] % p
        result = (result + this_term) % p
    return result


def replay(folder):
    coefficients = as_json(folder/'system.json')
    census = as_json(folder/'census.json')
    text = (folder/'expanded-fixture.txt').read_text(encoding='ascii')
    variables = coefficients['variables']
    assert variables == len(set(coefficients['coordinates']))
    assert coefficients['input'] == 1 and coefficients['coordinates'][0] == 'x1'
    assert coefficients['parameter'] == 'C=193^N'
    compiled_rows, actual = exact_expansion(coefficients['residuals'], 193**census['fixture_exponent'])
    parsed = parse_expanded(text)
    assert actual == parsed
    restored = ''.join(f'{c:+d}'+''.join(f'*x{i}' for i in m) for m, c in sorted(actual.items())).lstrip('+')+'\n'
    assert text == restored
    assert set(i for m in actual for i in m) == set(range(1, variables+1))
    degree = max(map(len, actual))
    assert degree == 6
    actual_census = dict(total_variables=variables, residuals=len(compiled_rows),
                         fixture_exponent=census['fixture_exponent'], monomials=len(actual),
                         coefficient_bits=max(abs(c).bit_length() for c in actual.values()),
                         bytes=len(text), sha256_expanded=sha256(text.encode('ascii')).hexdigest())
    assert actual_census == census
    modular_checks = 0
    rng = Random(210796)
    for p in (2, 3, 5, 7, 193, 337, 1009):
        for _ in range(5):
            inputs = [0]+[rng.randrange(p) for _ in range(variables)]
            assert eval_mod(actual, inputs, p) == sum(eval_mod(row, inputs, p)**2 for row in compiled_rows) % p
            modular_checks += 1
    return dict(status='PASS', **actual_census, degree=degree, modular_checks=modular_checks,
                residual_degrees=dict(sorted(Counter(max(map(len, row)) for row in compiled_rows).items())))


def verify99(folder):
    parent_digest = sha256((folder/'system138.json').read_bytes()).hexdigest()
    assert parent_digest == 'd15f0fd58a8e4af8776bdf6ab0e2565030743a917f496b606eec754cb1ec01e0'
    data = json.loads((folder/'system.json').read_text())
    census = json.loads((folder/'census.json').read_text())
    variables = data['variables']
    assert variables==len(set(data['coordinates'])) and data['input']==1 and data['coordinates'][0]=='x1'
    rows = []
    for row in data['residuals']:
        monomials = row['terms']
        assert gcd(*(a for m,a in monomials)) == 1
        rows.append(dict(terms=[dict(monomial=m,coefficient=a,parameterPower=0) for m,a in monomials]))
    compiled, expanded = exact_expansion(rows,1)
    text = (folder/'expanded-specified.txt').read_text(encoding='ascii')
    assert parse_expanded(text)==expanded
    assert text==''.join(f'{a:+d}'+''.join(f'*x{v}' for v in m) for m,a in sorted(expanded.items())).lstrip('+')+'\n'
    assert set.union(*(set(m) for m in expanded)) == set(range(1,variables+1))
    result = dict(variables=variables, rows=len(compiled),
                  degrees={str(d):n for d,n in Counter(max(map(len,row)) for row in compiled).items()},
                  monomials=len(expanded), degree=max(map(len,expanded)), content=gcd(*expanded.values()),
                  max_bits=max(abs(a).bit_length() for a in expanded.values()),bytes=len(text),
                  sha256=sha256(text.encode('ascii')).hexdigest())
    assert result==census
    rng = Random(934360)
    modular=0
    for p in (2,3,7,193,311,359,1009):
        for _ in range(5):
            v = [0]+[rng.randrange(p) for _ in range(variables)]
            assert eval_mod(expanded,v,p)==sum(eval_mod(row,v,p)**2 for row in compiled)%p
            modular+=1
    return dict(status='PASS', **result, modular_checks=modular, parent_sha256=parent_digest)



if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    family = replay(here)
    fixed = verify99(here.parent/'sextic_specified99_20261212')
    assert (family['total_variables'], family['residuals']) == (94, 87)
    assert (fixed['variables'], fixed['rows']) == (99, 89)
    print(json.dumps(dict(family=family, specified=fixed), indent=2))
