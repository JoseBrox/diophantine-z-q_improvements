#!/usr/bin/env python3
from pathlib import Path
import json, hashlib
from collections import Counter
p=Path(__file__).parent
raw=(p/'parent129.json').read_bytes()
d=json.loads((p/'certificate.json').read_text());s=json.loads(raw)
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==d['sourceGitBlob']
assert (len(s['coordinates']),len(s['residuals']))==(129,110)
rows={r['name']:r['terms'] for r in s['residuals']}
def present(row,ns):
    return any(sorted(s['coordinates'][i-1] for i in t['monomial'])==sorted(ns) for t in rows[row])
for comb in d['combinations']:
    out=Counter()
    for c,row,ns in comb['terms']:
        assert len(ns)==2 and not set(ns)&{'x155','x156','x157'} and present(row,ns)
        for n in ns:
            if n!='x1':out[n]+=c
        out['row:'+row]-=c
    assert {k:v for k,v in out.items() if v}==comb['expected']
assert present('A',['A']) and present('VG2.a',['x157','x157'])
print('PASS: two exact certificates and conflicting residual-degree inequalities')
