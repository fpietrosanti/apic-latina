#!/usr/bin/env python3
import hashlib,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
manifest=root/'verifiche/SHA256SUMS.txt'
bad=[]
for line in manifest.read_text().splitlines():
    digest,name=line.split('  ',1);p=root/name
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=digest:bad.append(name)
if bad:
    print('Mismatch or missing files:',*bad,sep='\n');sys.exit(1)
print('All manifest entries verified.')
