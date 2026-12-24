#!/usr/bin/env python3
"""Prepara _site/ per GitHub Pages: sito (site/dist) + area materiali per la revisione
(documenti PDF/DOCX/MD, presentazione, schede, dati). Uso: python3 operazioni/assemble_pages.py"""
from pathlib import Path
import html, shutil
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT/'_site'
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT/'site/dist', OUT)
M = OUT/'materiali'
shutil.copytree(ROOT/'documenti', M/'documenti')
shutil.copytree(ROOT/'presentazione', M/'presentazione', ignore=shutil.ignore_patterns('layout'))
shutil.copytree(ROOT/'dati', M/'dati')
shutil.copytree(ROOT/'materiali_social', M/'materiali_social')
for f in ('conoscenza/schede_progetti_bilingui.md', 'conoscenza/BRIEF_E_DECISIONI.md', 'conoscenza/STATO_E_GOVERNANCE.md', 'operazioni/revisione_zh/GLOSSARIO.md'):
    (M/'conoscenza').mkdir(exist_ok=True); shutil.copy(ROOT/f, M/'conoscenza'/Path(f).name)
(OUT/'.nojekyll').write_text('')
REPO = 'https://github.com/fpietrosanti/apic-latina/blob/main/'
docs = [('Dossier costitutivo e piano operativo', 'APIC_Dossier_costitutivo_e_piano_operativo', 'Manifesto, bozza di statuto e atto costitutivo, piano operativo 2027'),
        ('Progetto strategico e programma operativo', 'APIC_Progetto_strategico_e_programma_operativo', 'Visione, 15 progetti, crescita 2027–2029, budget'),
        ('Rete romana, Business Club e Innovazione', 'APIC_Rete_romana_Business_Club_e_Innovazione', 'Mappa interlocutori, Business Club, Forum, AI Beyond Borders')]
def a(h, t): return f'<a href="{h}">{html.escape(t)}</a>'
rows = ''.join(f'<li><strong>{html.escape(t)}</strong><br><span>{html.escape(d)}</span><br>{a(f"documenti/pdf/{n}.pdf","PDF")} · {a(f"documenti/docx/{n}.docx","Word")} · {a(REPO+f"documenti/markdown/{n}.md","Testo (GitHub)")}</li>' for t, n, d in docs)
other = [('Presentazione strategica (15 slide)', 'presentazione/index.html', 'presentazione/APIC_Presentazione_strategica.pdf'),
         ('Schede progetti bilingui', REPO+'conoscenza/schede_progetti_bilingui.md', None),
         ('Glossario italiano–cinese', REPO+'operazioni/revisione_zh/GLOSSARIO.md', None),
         ('Brief e decisioni', REPO+'conoscenza/BRIEF_E_DECISIONI.md', None),
         ('Stato e governance', REPO+'conoscenza/STATO_E_GOVERNANCE.md', None),
         ('Volantino A3 comunità cinese (fronte cinese, retro italiano)', 'documenti/volantini/APIC_Volantino_Comunita_A3.pdf', None),
         ('Volantino A3 per chi vuole contribuire (italiano)', 'documenti/volantini/APIC_Volantino_Partecipa_A3.pdf', None),
         ('Foto profilo per i gruppi WhatsApp e WeChat (PNG)', 'materiali_social/avatar-whatsapp-apic.png', None)]
rows2 = ''.join(f'<li>{a(h,t)}' + (f' · {a(p,"PDF")}' if p else '') + '</li>' for t, h, p in other)
dati = ''.join(f'<li>{a("dati/"+f.name, f.name)}</li>' for f in sorted((ROOT/'dati').glob('*.csv')))
(M/'index.html').write_text(f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Materiali di lavoro · APIC</title><link rel="stylesheet" href="../editorial.css"></head><body>
<section class="pagehero"><div class="wrap narrow"><p class="eyebrow">Area di lavoro</p><h1>Materiali in revisione</h1><p class="intro">Documenti, presentazione e dati del progetto APIC, in fase costitutiva. Sono bozze di lavoro: nulla qui è approvato o ufficiale.</p></div></section>
<section class="section wrap narrow"><h2>Documenti</h2><ul>{rows}</ul><h2>Altri materiali</h2><ul>{rows2}</ul><h2>Dati (CSV)</h2><ul>{dati}</ul>
<p class="fine">{a("../index.html","← Torna al sito")} · {a("https://github.com/fpietrosanti/apic-latina","Repository GitHub")}</p></section></body></html>''')
print(f'OK: {sum(1 for _ in OUT.rglob("*") if _.is_file())} file in _site/')
