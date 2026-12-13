#!/usr/bin/env python3
"""Replay coefficient metrics for illustrative (NOT defining) Alpoge fixtures."""
from pathlib import Path
import sys
import hashlib
import json
from math import comb
root=Path(__file__).resolve().parents[1]
p=root/'papers/conditional_few_variables'
sys.path.insert(0,str(p/'center35_20261212'))
import check35
sys.path.insert(0,str(p/'plane25_20261212'))
import check25

def census(rows,poly):
    terms=sorted((e,int(c)) for e,c in poly.items() if c)
    height=max(abs(c) for _,c in terms)
    bound=sum(sum(abs(int(c)) for c in r.values())**2 for r in rows)
    assert 0<height<=bound
    return dict(terms=len(terms),height=height,bits=height.bit_length(),
                coefficient_l1_bound=bound,bound_bits=bound.bit_length(),
                digest=hashlib.sha256(json.dumps(terms,separators=(',',':')).encode()).hexdigest())

rows,_,poly=check35.compile_quartic(check35.parameters(227))
c=census(rows,poly)
receipt=json.loads((p/'center35_20261212/centered_compiler.json').read_text())[0]
assert (c['terms'],c['height'],c['digest'])==(receipt['terms'],receipt['largest'],receipt['digest'])
assert c['bits']==215
print(json.dumps(dict(fixture='center35/227',**c)))
for params,ref,height,bits in zip(check25.FIXTURES,
       [json.loads(l) for l in (p/'plane25_20261212/plane25_receipt.jsonl').read_text().splitlines()[2:]],
       (863648,1966970,863648),(20,21,20),strict=True):
    rows,poly=check25.compiler(params)
    c=census(rows,poly)
    assert (c['terms'],c['digest'])==(ref['terms'],ref['digest'])
    assert (c['height'],c['bits'])==(height,bits)
    print(json.dumps(dict(fixture=params,**c)))
alt=json.loads((p/'alternate_carrier_20261213/compile_alternate.json').read_text())
assert alt['terms']==427 and alt['largest'].bit_length()==279
print(json.dumps(dict(fixture='alternate35/307',terms=alt['terms'],height=alt['largest'],bits=alt['largest'].bit_length(),digest=alt['sha256'])))
print(json.dumps(dict(support_caps={str(d):comb(n+d,d) for n,d in ((11,12545),(25,6),(35,4))})))
