#!/usr/bin/env python3
"""Applica le sostituzioni di interfaccia_zh.py a site/build-site.py (idempotente)."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from interfaccia_zh import R
f = Path(__file__).resolve().parents[2] / 'site' / 'build-site.py'
s = f.read_text()
for old, new in R:
    if old in s:
        s = s.replace(old, new)
    elif new not in s:
        sys.exit(f'Stringa non trovata: {old}')
f.write_text(s)
print(f'OK: {len(R)} sostituzioni verificate')
