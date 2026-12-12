#!/usr/bin/env python3
"""Check preserved source bytes and replay the audit receipts."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys

import sympy

PACKAGE = Path(__file__).resolve().parent
CHECKS = (
    ('common_scale/corrected/check_double_cover_20261212.py', (), 'common_scale/corrected/producer.txt'),
    ('common_scale/no_go6_exact.py', (), 'common_scale/no_go6_exact.json'),
    ('common_scale/no_go6_line.py', (), 'common_scale/no_go6_line.json'),
    ('alternate_norm40/verify_norm40_20261212.py', (), 'alternate_norm40/producer.jsonl'),
    ('alternate_norm40/independent_norm40.py', ('--compare',), 'alternate_norm40/independent_norm40.json'),
    ('alternate_norm40/norm40_terminal.py', (), 'alternate_norm40/norm40_terminal.json'),
    ('cubic_sextic/cubic_sextic_chart.py', (), 'cubic_sextic/cubic_sextic_chart.json'),
    ('asymmetric_guard/isogenous_guards11.py', (), 'asymmetric_guard/isogenous_guards11.json'),
    ('asymmetric_guard/asymmetry_zero_guard11.py', (), 'asymmetric_guard/asymmetry_zero_guard11.json'),
    ('unrestricted11/check_shift.py', (), 'unrestricted11/check_shift.txt'),
)


def verify_sources():
    checked = []
    for line in (PACKAGE/'sources.sha256').read_text().splitlines():
        expected, file = line.split(maxsplit=1)
        actual = sha256((PACKAGE/file).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f'Source hash differs for {file}')
        checked.append(file)
    return checked


def replay(check):
    script, args, receipt = check
    result = subprocess.run([sys.executable, '-B', script, *args], cwd=PACKAGE,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if result.returncode:
        raise RuntimeError(f'{script} exited with status {result.returncode}\n'
                           f'{result.stderr.decode(errors="replace")}')
    if result.stdout != (PACKAGE/receipt).read_bytes():
        raise ValueError(f'{script} output differs from {receipt}')
    return dict(check=script, receipt=receipt, sha256=sha256(result.stdout).hexdigest())


def main():
    sources = verify_sources()
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(replay,CHECKS))
    print(json.dumps(dict(python=platform.python_version(),sympy=sympy.__version__,
                          source_hashes=sources,replayed=results),indent=2))


if __name__ == '__main__':
    main()
