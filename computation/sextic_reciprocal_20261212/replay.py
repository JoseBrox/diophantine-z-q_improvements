"""Re-expand both corrected sextics without either compiler."""
from pathlib import Path
import sys
import json
from hashlib import sha256
from random import Random
from math import gcd

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'sextic_family94_20261212'))
from replay import exact_expansion, eval_mod, parse_expanded, replay

def specified():
    source=json.loads((here/'system98.json').read_text())
    rows, target=exact_expansion(source['residuals'], 1)
    assert source['variables']==len(set(source['coordinates']))==98
    assert source['input']==1 and source['coordinates'][0]=='x1'
    assert all(t['parameterPower']==0 for row in source['residuals'] for t in row['terms'])
    text=(here/'expanded-specified.txt').read_text('ascii')
    assert parse_expanded(text)==target
    assert set.union(*(set(m) for m in target))==set(range(1,99))
    rng=Random(120698)
    for p in (2,3,7,193,311,359,1009):
        for _ in range(5):
            vals=[None]+[rng.randrange(p) for _ in range(98)]
            assert eval_mod(target,vals,p)==sum(eval_mod(r,vals,p)**2 for r in rows)%p
    check=dict(variables=98,rows=len(rows),cubics=sum(max(map(len,r))==3 for r in rows),
               degree=max(map(len,target)),content=gcd(*target.values()),
               monomials=len(target),max_bits=max(abs(a).bit_length() for a in target.values()),
               bytes=len(text),sha256=sha256(text.encode('ascii')).hexdigest())
    assert check==json.loads((here/'census98.json').read_text())
    return check

if __name__=='__main__':
    family=replay(here)
    fixed=specified()
    assert (family['total_variables'], family['residuals'])==(93,86)
    assert (fixed['variables'], fixed['rows'])==(98,88)
    print(json.dumps(dict(family=family,specified=fixed),indent=2))
