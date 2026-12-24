#!/usr/bin/env python3
"""Volantino A4 fronte/retro (ticket #9): fronte in cinese, retro in italiano.

Un invito personale di Fabio e Wenqiu a creare l'associazione insieme alla comunità cinese di Latina.
Fronte: contatto Wenqiu (cellulare + QR WeChat). Retro: contatto Fabio (cellulare + QR WhatsApp).
Uscita: documenti/volantini/APIC_Volantino_A4.pdf
Uso: python3 operazioni/volantini/genera_volantini.py [immagine]   (richiede google-chrome e python3-qrcode)
Il dominio si cambia in SITO.
"""
import pathlib, subprocess, io, base64, sys
import qrcode, qrcode.image.svg

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'documenti' / 'volantini'
BUILD = ROOT / 'operazioni' / 'volantini' / 'build'
SITO = 'apiclatina.it'          # dominio provvisorio (#7): cambiarlo qui
HERO = pathlib.Path(sys.argv[1]).resolve().as_uri() if len(sys.argv) > 1 else (ROOT / 'site/dist/hero.png').as_uri()
QR_WECHAT = (ROOT / 'site/dist/img/qr-wechat-wenqiu-ke.jpg').as_uri()
TEL_WENQIU = '351 338 4880'
TEL_FABIO = '340 180 1049'
WHATSAPP_FABIO = 'https://wa.me/393401801049'


def qr_svg(data):
    img = qrcode.make(data, image_factory=qrcode.image.svg.SvgPathImage, border=0,
                      error_correction=qrcode.constants.ERROR_CORRECT_M)
    buf = io.BytesIO(); img.save(buf)
    return 'data:image/svg+xml;base64,' + base64.b64encode(buf.getvalue()).decode()


QR_SITO = qr_svg(f'https://{SITO}/')
QR_WA = qr_svg(WHATSAPP_FABIO)

CSS = """
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#172e29;--green:#204d40;--deep:#122d25;--red:#ad4133;--paper:#fbf9f4;--soft:#efece4;--muted:#4f5b54}
html,body{background:var(--paper)}
body{font-family:"Source Sans 3","Noto Sans CJK SC",sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;overflow:hidden;display:flex;flex-direction:column;page-break-after:always;background:var(--paper)}
.zh,.zh *{font-family:"Noto Sans CJK SC",sans-serif}
.top{display:flex;align-items:center;justify-content:space-between;padding:8mm 12mm 6mm}
.brand{display:flex;align-items:center;gap:3.5mm}
.mark{position:relative;width:17mm;height:6.5mm}
.mark i{position:absolute;top:0;left:0;width:11mm;height:6.5mm;border:2.3mm solid var(--green);border-bottom:0;border-radius:6mm 6mm 0 0}
.mark i+i{left:6mm;border-color:var(--red)}
.brand b{display:block;font-size:13pt;line-height:1.15}
.brand small{display:block;font-size:8pt;color:var(--muted);margin-top:.6mm}
.tag{border:.4mm solid var(--red);color:var(--red);font-weight:700;font-size:8.5pt;padding:1.2mm 2.5mm;border-radius:1mm}
.hero{height:84mm;background:url(HERO) center 62%/cover}
.body{padding:7mm 12mm 0;flex:1;display:flex;flex-direction:column}
.eyebrow{color:var(--red);font-weight:700;font-size:9.5pt;letter-spacing:1.2pt;text-transform:uppercase;margin-bottom:1.5mm}
h1{font-family:"Source Serif 4","Noto Serif CJK SC",serif;font-weight:600;font-size:31pt;line-height:1.1;margin-bottom:4mm}
.zh h1{font-weight:700;font-size:30pt;letter-spacing:.5pt}
.letter{font-size:12.5pt;line-height:1.55}
.zh .letter{font-size:12pt;line-height:1.75}
.letter p{margin-bottom:2.5mm}
.sign{font-family:"Source Serif 4","Noto Serif CJK SC",serif;font-style:italic;font-size:13pt;color:var(--green);text-align:right}
.zh .sign{font-style:normal;font-weight:700}
h2{font-size:11.5pt;font-weight:700;color:var(--green);margin:4mm 0 2.5mm;padding-top:2.5mm;border-top:.5mm solid var(--red)}
.chips{display:flex;flex-wrap:wrap;gap:1.8mm}
.chips span{background:var(--soft);border-radius:1mm;padding:1.4mm 2.8mm;font-size:10.5pt;font-weight:600}
.principi{margin-top:3mm;font-size:9pt;font-weight:700;color:var(--muted);letter-spacing:.6pt}
.band{background:var(--green);color:#fff;padding:6mm 12mm;display:flex;gap:6mm;align-items:center;margin-top:auto}
.qr{background:#fff;border-radius:1.5mm;padding:1.8mm;flex-shrink:0}
.qr img{display:block}
.col{flex:1}
.band h3{font-size:12.5pt;margin-bottom:1mm}
.band .tel{font-size:19pt;font-weight:700;letter-spacing:.4pt;margin:.5mm 0 1mm}
.band p{font-size:9pt;line-height:1.45;color:#e3ebe5}
.band .url{font-size:12pt;font-weight:700;color:#fff}
.sep{width:.3mm;align-self:stretch;background:#4d7a6c}
.small{width:30mm}
.foot{background:var(--deep);color:#c1d1c7;font-size:7.5pt;padding:2.2mm 12mm}
"""


def top(tag, zh=False):
    names = ('<b>拉蒂纳省中意交流协会</b><small>APIC – Associazione Pontina Italo-Cinese</small>' if zh
             else '<b>APIC – Associazione Pontina Italo-Cinese</b><small>拉蒂纳省中意交流协会</small>')
    return f'<div class="top"><div class="brand"><div class="mark"><i></i><i></i></div><div>{names}</div></div><span class="tag">{tag}</span></div>'


def qr(src, mm):
    return f'<div class="qr"><img src="{src}" style="width:{mm}mm"></div>'


def chips(items):
    return '<div class="chips">' + ''.join(f'<span>{x}</span>' for x in items) + '</div>'


fronte_zh = ('<section class="page zh">' + top('筹备中', True) + '<div class="hero"></div><div class="body">'
    '<p class="eyebrow">Fabio和Wenqiu的邀请</p>'
    '<h1>两种文化，同一个社区。</h1>'
    '<div class="letter"><p>亲爱的朋友：</p>'
    '<p>我们是Fabio和Wenqiu，一对中意伴侣。我们希望和拉蒂纳的华人朋友一起，创办一个属于大家的协会：彼此认识、互相帮助，一起过春节、打羽毛球、下棋、学语言，也为家庭、孩子和事业创造更多机会。</p>'
    '<p>协会刚刚起步，章程和首批活动都还有待确定。诚邀你和我们一起创建协会——你的想法和建议，对我们都很重要。</p></div>'
    '<p class="sign">Fabio 和 Wenqiu</p>'
    '<h2>我们想一起做的事</h2>' + chips(['春节文化节', '羽毛球', '麻将（仅供娱乐）', '象棋与围棋', '中文与意大利语课程', '家庭与学校', '经贸交流', '科技与创新']) +
    '<p class="principi">非营利 · 自愿参与 · 向所有人开放</p></div>'
    '<div class="band">' + qr(QR_WECHAT, 30) + f'<div class="col"><h3>联系Wenqiu</h3><p class="tel">{TEL_WENQIU}</p><p>欢迎来电，或用微信扫描二维码添加Wenqiu为好友，她会邀请你加入协会微信群。</p></div>'
    '<div class="sep"></div>' + qr(QR_SITO, 20) + f'<div class="small"><h3>协会网站</h3><p class="url">{SITO}</p><p>中文 / 意大利语</p></div></div></section>')

retro_it = ('<section class="page">' + top('In via di costituzione') + '<div class="hero"></div><div class="body">'
    '<p class="eyebrow">Un invito da Fabio e Wenqiu</p>'
    '<h1>Due culture. Una comunità.</h1>'
    '<div class="letter"><p>Cari amici,</p>'
    '<p>siamo Fabio e Wenqiu, una coppia italo-cinese. Vogliamo creare a Latina, insieme alla comunità cinese, un’associazione aperta a tutti: per conoscerci, aiutarci a vicenda, festeggiare il Capodanno cinese, giocare a badminton e a scacchi cinesi, imparare le lingue e creare occasioni per famiglie, bambini e imprese.</p>'
    '<p>Siamo all’inizio: statuto e prime attività sono ancora da scrivere. Ti invitiamo a costruirla con noi, come socio fondatore, come volontario o semplicemente partecipando. Le tue idee contano.</p></div>'
    '<p class="sign">Fabio e Wenqiu</p>'
    '<h2>Cosa vogliamo fare insieme</h2>' + chips(['Capodanno cinese', 'Badminton', 'Mahjong senza puntate', 'Xiangqi e Weiqi', 'Corsi di cinese e di italiano', 'Famiglie e scuole', 'Incontri d’affari', 'Tecnologia e innovazione']) +
    '<p class="principi">SENZA SCOPO DI LUCRO · PARTECIPAZIONE VOLONTARIA · APERTA A TUTTI</p></div>'
    '<div class="band">' + qr(QR_WA, 27) + f'<div class="col"><h3>Contatta Fabio</h3><p class="tel">{TEL_FABIO}</p><p>Chiama o inquadra il QR per scrivere a Fabio su WhatsApp.</p></div>'
    '<div class="sep"></div>' + qr(QR_SITO, 20) + f'<div class="small"><h3>Il sito</h3><p class="url">{SITO}</p><p>Progetti e documenti, in italiano e in cinese</p></div></div>'
    '<div class="foot">Le iniziative sono proposte: date, luoghi e collaborazioni sono da definire insieme.</div></section>')


def render(name, title, pages):
    BUILD.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    html = BUILD / f'{name}.html'
    html.write_text('<!doctype html><html lang="it"><head><meta charset="utf-8"><title>' + title + '</title>'
                    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;1,8..60,500&display=block">'
                    '<style>' + CSS.replace('HERO', HERO) + '</style></head><body>' + ''.join(pages) + '</body></html>', encoding='utf-8')
    pdf = OUT / f'{name}.pdf'
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--allow-file-access-from-files', '--virtual-time-budget=15000', f'--print-to-pdf={pdf}', html.as_uri()],
                   check=True, capture_output=True)
    print(pdf)


if __name__ == '__main__':
    render('APIC_Volantino_A4', 'APIC – Volantino A4 (fronte cinese, retro italiano)', [fronte_zh, retro_it])
