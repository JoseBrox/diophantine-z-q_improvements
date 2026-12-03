#!/usr/bin/env python3
"""Check the root README's structure, navigation, record tables and math delimiters."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[1]
s = (root / "README.md").read_text()
headings = re.findall(r"^## (.+)$", s, re.M)
expected = [
    "Overview", "Contributors and citation", "Current constructions",
    "Fewest variables currently recorded for undecidability",
    "Current complexity records for Diophantine models",
    "Current complexity records for Diophantine interpretations",
    "Number-field results", "Research history", "Open problems", "Reproduction",
]
assert headings == expected, headings
anchors = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}
links = re.findall(r"\]\(([^)]+)\)", s)
assert anchors == {link[1:] for link in links if link.startswith("#")}
for link in links:
    if not link.startswith(("#", "https://", "http://")):
        assert (root / link.split("#")[0]).exists(), link

# GitHub supports dollar-delimited inline/display math and fenced math.
assert r"\(" not in s and r"\[" not in s
assert all(line.count("$") % 2 == 0 for line in s.splitlines())
assert s.count("\n" + chr(96)*3 + "math\n") >= 1
assert s.count(chr(96)*3) % 2 == 0
for table in re.findall(r"(?m)(?:^\|[^\n]*\n)+", s):
    assert len({line.count("|") for line in table.splitlines()}) == 1, table

contributors = re.search(r"(?ms)^## Contributors and citation\n.*?(?=^## |\Z)", s)
assert contributors
assert hashlib.sha256(contributors.group().encode()).hexdigest() == "7c4e19ff00bd3f87f97db5ba836cea716e72fa8b583756c1a4fd7c5b5a075214"

def section(name, next_name):
    return s.split("## " + name + "\n", 1)[1].split("## " + next_name + "\n", 1)[0]

models = section(expected[4], expected[5])
interpretations = section(expected[5], expected[6])
records = json.loads((root / "models/records_20261202.json").read_text())
def profile(p):
    degree = str(p["degree"]) if isinstance(p["degree"], int) else r"\mathrm{UD}"
    vals = [p["d"], p["N_D"], p["N_eq"], p["N_add"], p["N_mul"]]
    return "$(" + str(vals[0]) + ";" + ",".join("-" if x is None else str(x) for x in vals[1:]) + ";" + degree + ")$"

for rec in records["models_and_interpretations"]:
    for kind in ("quartic", "unrestricted"):
        block = rec[kind]
        p = block["model_profile"]
        assert profile(p) + " | **" + str(p["C_ring"]) + "**" in models
        q = block["genuine_quotient_profile"] or p
        assert profile(q) in interpretations and "**" + str(q["C_ring"]) + "**" in interpretations

print("PASS: README section order, navigation, relative link paths, math delimiters, contributors and model/interpretation profiles")
