#!/usr/bin/env python3
"""Check README navigation, section order, math delimiters and local link paths."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
s=(root/'README.md').read_text()
headings=re.findall(r'^## (.+)$',s,re.M)
wanted=['Overview','Contributors and citation','Current constructions',
        'Fewest variables currently recorded for undecidability',
        'Current complexity records for Diophantine models',
        'Current complexity records for Diophantine interpretations',
        'Research history','Number-field results','Open problems','Reproduction']
assert headings==wanted
anchors={re.sub(r'[^\w\- ]','',x.lower()).replace(' ','-') for x in headings}
links=re.findall(r'\]\(([^)]+)\)',s)
assert anchors=={x[1:] for x in links if x.startswith('#')}
for link in links:
    if not link.startswith(('#','https://','http://')):
        assert (root/link.split('#')[0]).exists(),link
assert r'\(' not in s and r'\[' not in s
assert all(line.count('$')%2==0 for line in s.splitlines())
assert sum(line.strip()=='$$' for line in s.splitlines())%2==0
for table in re.findall(r'(?m)(?:^\|[^\n]*\n)+',s):
    assert len({line.count('|') for line in table.splitlines()})==1,table
print('PASS: README section order, anchors, local link paths, math delimiters, and table columns')
