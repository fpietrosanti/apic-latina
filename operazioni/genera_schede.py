#!/usr/bin/env python3
"""Rigenera conoscenza/schede_progetti_bilingui.md e dati/progetti.csv da site/*.json.
Così schede e CSV restano allineati al sorgente del sito."""
from pathlib import Path
import csv, json, sys
ROOT = Path(__file__).resolve().parents[1]
P = json.loads((ROOT/'site/projects.json').read_text()); E = json.loads((ROOT/'site/project-enrichment.json').read_text())
out = [f'# Schede progetti bilingui ({len(P)})', '', 'Fonte: site/projects.json e site/project-enrichment.json; stato: proposta.', '']
for p in P:
    e = E[p['id']]
    out += [f"## {p['it']['title']} / {p['zh']['title']}", f"ID: {p['id']}, ambito: {p['area']}", '']
    for lang, off in (('it', 0), ('zh', 1)):
        out += [f'### {lang.upper()}', '', e[off], '', e[off+2], '', f'Pubblico / 对象: {e[off+4]}', '']
        for k, v in p[lang].items():
            out += [f'**{k}**'] + ([f'- {x}' for x in v] if isinstance(v, list) else [v]) + ['']
    out += ['']
(ROOT/'conoscenza/schede_progetti_bilingui.md').write_text('\n'.join(out))
f = ROOT/'dati/progetti.csv'
rows = list(csv.DictReader(f.open(encoding='utf-8')))
byid = {p['id']: p for p in P}
for r in rows:
    p = byid[r['id']]
    r.update(titolo_it=p['it']['title'], titolo_zh=p['zh']['title'], obiettivo_it=p['it']['goal'], obiettivo_zh=p['zh']['goal'], coordinamento_it=p['it']['lead'], impegno_it=p['it']['time'])
with f.open('w', encoding='utf-8', newline='') as h:
    w = csv.DictWriter(h, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('OK: schede e CSV rigenerati')
