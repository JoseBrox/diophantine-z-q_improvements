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

# Record inventory includes pinned research snapshots, not only merged packages.
inventory = json.loads((root / "data/record_frontier_20261206.json").read_text())
literal = section(expected[2], expected[3])
actual_rows = [
    line for line in literal.splitlines()
    if line.startswith("| ") and not line.startswith("| Construction ")
]
wanted = inventory["literal_rows"] + inventory["additional_hypothesis_rows"]
assert actual_rows == [row["row"] for row in wanted], "Literal record table differs from inventory"
for row in wanted:
    assert f"| **{row['total_variables']}** |" in row["row"]
    if row["degree"]["kind"] == "exact":
        assert f"| **{row['degree']['value']}, exact** |" in row["row"]
    assert row["status"] in {
        "integrated", "integrated_alternative", "integrated_conditional",
        "external_theorem_and_research_snapshot", "research_snapshot",
        "reported_conditional_research_snapshot",
    }
    if "source_commit" in row:
        assert row["source_commit"] in row["proof"] and row["source_commit"] in row["row"]
    else:
        assert (root / row["proof"]).is_file()
by_id = {row["id"]: row for row in wanted}
assert by_id["sun_li_shared_cover"]["total_variables"] == 1 + by_id["sun_li_shared_cover"]["source_existential_unknowns"]
assert by_id["folded_wm16"]["status"] == "reported_conditional_research_snapshot"
assert by_id["abc_degree8_48"]["degree"] == {"kind": "exact", "value": 8}
assert by_id["abc_quartic50"]["degree"] == {"kind": "exact", "value": 4}
assert by_id["abc_unrestricted11"]["degree"]["value"] == 179969
assert "before" in literal and "joint integer-membership tests" in literal

general = json.loads((root / "computation/one_conic_quartic129_20261206/census.json").read_text())
specified = json.loads((root / "computation/three_label_specified_20261206/census.json").read_text())
compact = json.loads((root / "computation/three_list_specified_20261206/census.json").read_text())
for kind, entry in (("general", general), ("specified", specified), ("specified", compact)):
    record = by_id[f"{kind}_quartic{entry['total_variables']}"]
    assert record["rows"] == entry["residuals"]
    assert record["monomials"] == entry["monomials"]
    assert record["expanded_bytes"] == entry["bytes"]
    assert record["coefficient_height_bits"] == entry["coefficient_bits"]
    assert record["exponent"] == (entry["fixture_exponent"] if kind == "general" else entry["exponent"])

frontier = json.loads((root / inventory["undecidability_ledger"]).read_text())
ud_section = section(expected[3], expected[4])
ud_rows = [line for line in ud_section.splitlines() if re.search(r"\| \*\*\d+\*\* \|", line)]
ud_counts = [int(re.search(r"\| \*\*(\d+)\*\* \|", line).group(1)) for line in ud_rows]
mixed = frontier["unrestricted_with_Sun_source_and_mixed_class"]
bb = frontier["unrestricted_independent_BB_Sun"]
assert ud_counts == mixed[:2] + bb[:2] + [mixed[2]] + frontier["quartic_counts"]
for key in ("unrestricted_with_published_mixed_domain_source_and_mixed_class", "unrestricted_independent_BB_published_source"):
    assert "/".join(map(str, frontier[key][:2])) in ud_section

print("PASS: README structure, navigation, math delimiters, literal inventory, undecidability ledger and model/interpretation profiles")
