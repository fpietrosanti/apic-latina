#!/usr/bin/env python3
"""Fail on broken local links, mismatched projects/languages or legacy program references."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'site'; DIST=SITE/'dist'
errors=[]
def check(ok,msg):
    if not ok:errors.append(msg)
class Links(HTMLParser):
    def __init__(self,file):super().__init__();self.file=file;self.local=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs);url=attrs.get('href') or attrs.get('src') or '';parsed=urlsplit(url)
        if parsed.scheme or parsed.netloc or not parsed.path:return
        p=(DIST/unquote(parsed.path).lstrip('/')) if parsed.path.startswith('/') else (self.file.parent/unquote(parsed.path))
        p=p.resolve();self.local+=1
        check(p.is_relative_to(DIST.resolve()),f'Escapes document root: {self.file.name}: {url}')
        check(p.exists() or p.with_suffix('.html').is_file(),f'Broken link: {self.file.name}: {url}')
P=json.loads((SITE/'projects.json').read_text());E=json.loads((SITE/'project-enrichment.json').read_text())
ids={p['id'] for p in P}
check(len(P)==len(ids),'Duplicate project IDs');check(ids==set(E),'Project/enrichment mismatch')
check(ids=={p.stem for p in (DIST/'progetti').glob('*.html')},'Missing or stale project HTML')
files=list(DIST.rglob('*.html'));links=0
for f in files:
    text=f.read_text();l=Links(f);l.feed(text);links+=l.local
    check('lang="it"' in text and 'lang="zh-Hans"' in text,f'Missing bilingual markup: {f}')
    check(not re.search(r'osservatorio|ricerca territoriale|ricerca volontaria|dei fabbisogni|社区研究',text,re.I),f'Legacy content: {f}')
    if f.parent.name!='materiali':
        for tag in ('og:title','og:description','og:image','og:url','twitter:card'):
            check(f'property="{tag}"' in text or f'name="{tag}"' in text,f'Missing {tag}: {f}')
    if f.parent.name=='progetti':check('Contribuisci a realizzare questo progetto' in text,f'Missing CTA: {f}')
for f in ('index.html','missione.html','chi-siamo.html','roadmap.html','cinesi-a-latina.html','comunita.html','progetti.html'):
    check((DIST/f).is_file(),f'Missing required page {f}')
d=json.loads((SITE/'demografia.json').read_text())
for i,y in enumerate(d['years']):
    check(d['comune'][i]==d['comune_uomini'][i]+d['comune_donne'][i],f'Comune totals inconsistent {y}')
    check(d['provincia'][i]==d['provincia_uomini'][i]+d['provincia_donne'][i],f'Province totals inconsistent {y}')
check(sum(d['distribution'].values())==d['provincia'][-1],'Provincial distribution does not sum')
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'OK: {len(files)} HTML pages, {len(ids)} project pages, {links} checked local links; demographic totals reconcile; no project legacy references.')
