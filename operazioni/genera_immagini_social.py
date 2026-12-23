#!/usr/bin/env python3
"""Genera le immagini di anteprima social e le icone in site/dist/img/ (ticket #6).
Richiede Pillow e fonts-noto-cjk."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT/'site/dist/img'; OUT.mkdir(exist_ok=True)
NOTO = '/usr/share/fonts/opentype/noto/'
def font(name, size, idx=2): return ImageFont.truetype(NOTO+name, size, index=idx)  # idx 2 = SC
INK, GREEN, RED, PAPER, MUTED = '#172e29', '#204d40', '#ad4133', '#fbf9f4', '#5e6962'
def logo(d, x, y, r, w):
    for dx, col in ((0, GREEN), (r, RED)):  # due arcate (U rovesciate) come nel marchio
        d.arc([x+dx, y, x+dx+2*r, y+2*r], 180, 360, fill=col, width=w)
        d.line([x+dx+w//2, y+r, x+dx+w//2, y+2*r], fill=col, width=w)
        d.line([x+dx+2*r-w//2, y+r, x+dx+2*r-w//2, y+2*r], fill=col, width=w)
hero = Image.open(ROOT/'site/dist/hero.png').convert('RGB')
# 1200x630
im = Image.new('RGB', (1200, 630), PAPER); d = ImageDraw.Draw(im)
im.paste(ImageOps.fit(hero, (480, 630)), (720, 0))
logo(d, 70, 70, 38, 13)
d.text((70, 175), 'APIC', font=font('NotoSerifCJK-Bold.ttc', 96), fill=INK)
d.text((72, 300), 'Associazione Pontina Italo-Cinese', font=font('NotoSansCJK-Regular.ttc', 34), fill=INK)
d.text((72, 352), '拉蒂纳省中意交流协会', font=font('NotoSansCJK-Bold.ttc', 40), fill=GREEN)
d.line([72, 430, 200, 430], fill=RED, width=4)
d.text((72, 455), 'Due culture. Una comunità.', font=font('NotoSerifCJK-Regular.ttc', 34), fill=INK)
d.text((72, 507), '两种文化，同一个社区。', font=font('NotoSansCJK-Regular.ttc', 32), fill=MUTED)
d.text((72, 572), 'Latina e provincia · 拉蒂纳省', font=font('NotoSansCJK-Regular.ttc', 22), fill=MUTED)
im.save(OUT/'anteprima-social.jpg', quality=86, optimize=True, progressive=True)
# 600x600 (WeChat, ritagli quadrati)
sq = Image.new('RGB', (600, 600), PAPER); d = ImageDraw.Draw(sq)
logo(d, 214, 70, 43, 15)
d.text((300, 255), 'APIC', font=font('NotoSerifCJK-Bold.ttc', 104), fill=INK, anchor='mm')
d.text((300, 360), 'Associazione Pontina Italo-Cinese', font=font('NotoSansCJK-Regular.ttc', 30), fill=INK, anchor='mm')
d.text((300, 420), '拉蒂纳省中意交流协会', font=font('NotoSansCJK-Bold.ttc', 40), fill=GREEN, anchor='mm')
d.text((300, 510), '两种文化，同一个社区。', font=font('NotoSansCJK-Regular.ttc', 28), fill=MUTED, anchor='mm')
sq.save(OUT/'anteprima-quadrata.jpg', quality=88, optimize=True)
# icone
ic = Image.new('RGB', (180, 180), PAPER); logo(ImageDraw.Draw(ic), 24, 46, 44, 16); ic.save(OUT/'apple-touch-icon.png')
ic.resize((32, 32), Image.LANCZOS).save(OUT/'favicon-32.png')
(OUT/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 44"><g fill="none" stroke-width="8"><path d="M4 44V24a16 16 0 0 1 32 0v20" stroke="#204d40"/><path d="M28 44V24a16 16 0 0 1 32 0v20" stroke="#ad4133"/></g></svg>\n')
print('OK:', ', '.join(sorted(p.name for p in OUT.iterdir())))
