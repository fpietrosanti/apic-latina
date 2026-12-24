#!/usr/bin/env python3
"""Volantini A3 fronte/retro (ticket #9).

Genera HTML e PDF con Chrome headless:
  documenti/volantini/APIC_Volantino_Comunita_A3.pdf   fronte cinese, retro italiano
  documenti/volantini/APIC_Volantino_Partecipa_A3.pdf  fronte e retro italiano
Uso: python3 operazioni/volantini/genera_volantini.py
Il dominio si cambia in SITO (QR e testo). Richiede: google-chrome, python3-qrcode.
"""
import pathlib, subprocess, io, base64
import qrcode, qrcode.image.svg

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'documenti' / 'volantini'
BUILD = ROOT / 'operazioni' / 'volantini' / 'build'
SITO = 'apiclatina.it'          # dominio provvisorio (#7): cambiarlo qui
URL = f'https://{SITO}/'
HERO = (ROOT / 'site/dist/hero.png').as_uri()
QR_WECHAT = (ROOT / 'site/dist/img/qr-wechat-wenqiu-ke.jpg').as_uri()


def qr_svg(data):
    img = qrcode.make(data, image_factory=qrcode.image.svg.SvgPathImage, border=0,
                      error_correction=qrcode.constants.ERROR_CORRECT_M)
    buf = io.BytesIO(); img.save(buf)
    return 'data:image/svg+xml;base64,' + base64.b64encode(buf.getvalue()).decode()


QR_SITO = qr_svg(URL)

CSS = """
@page{size:297mm 420mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#172e29;--green:#204d40;--deep:#122d25;--red:#ad4133;--paper:#fbf9f4;--soft:#efece4;--line:#d6d4ca;--muted:#4f5b54}
html,body{background:var(--paper)}
body{font-family:"Source Sans 3","Noto Sans CJK SC",sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:297mm;height:420mm;overflow:hidden;position:relative;display:flex;flex-direction:column;page-break-after:always;background:var(--paper)}
.serif{font-family:"Source Serif 4","Noto Serif CJK SC",serif}
.top{display:flex;align-items:center;justify-content:space-between;padding:11mm 16mm 9mm}
.brand{display:flex;align-items:center;gap:5mm}
.mark{position:relative;width:25mm;height:9mm}
.mark i{position:absolute;top:0;left:0;width:16mm;height:9mm;border:3.2mm solid var(--green);border-bottom:0;border-radius:8mm 8mm 0 0}
.mark i+i{left:8.5mm;border-color:var(--red)}
.brand b{display:block;font-size:19pt;letter-spacing:.5pt;line-height:1.15}
.brand small{display:block;font-size:10.5pt;color:var(--muted);margin-top:1mm}
.tag{border:.5mm solid var(--red);color:var(--red);font-weight:700;font-size:11pt;padding:2mm 4mm;border-radius:1.5mm;letter-spacing:.5pt}
.hero{height:128mm;background:url(HERO) center 62%/cover}
.hero.tall{height:165mm}
.body{padding:11mm 16mm 0;flex:1;display:flex;flex-direction:column}
.eyebrow{color:var(--red);font-weight:700;font-size:13pt;letter-spacing:1.5pt;text-transform:uppercase;margin-bottom:3mm}
h1{font-family:"Source Serif 4","Noto Serif CJK SC",serif;font-weight:600;font-size:56pt;line-height:1.08;letter-spacing:-.5pt;margin-bottom:6mm}
h1 em{font-style:normal;color:var(--red)}
.zh h1{font-family:"Noto Sans CJK SC";font-weight:700;letter-spacing:1pt;font-size:54pt;line-height:1.2}
.intro{font-size:16pt;line-height:1.55;color:var(--muted);max-width:250mm}
.zh,.zh .intro,.zh .card p{font-family:"Noto Sans CJK SC",sans-serif}.zh .intro{font-size:16.5pt;line-height:1.7}
h2{font-size:19pt;font-weight:700;color:var(--green);margin:9mm 0 4.5mm;padding-top:4mm;border-top:.6mm solid var(--red)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm 7mm}
.card h3{font-size:13.5pt;font-weight:700;margin-bottom:1.5mm;color:var(--ink)}
.card p{font-size:12pt;line-height:1.55;color:var(--muted)}
.zh .card p{font-size:12pt;line-height:1.65}
.start{margin-top:8mm;background:var(--soft);border-left:2mm solid var(--red);padding:5mm 7mm}
.start h3{font-size:15pt;color:var(--red);margin-bottom:1.5mm}
.start p{font-size:12pt;line-height:1.6}
.principi{margin-top:5mm;font-size:11.5pt;font-weight:700;color:var(--green);letter-spacing:.8pt}
.band{background:var(--green);color:#fff;padding:9mm 16mm;display:flex;gap:10mm;align-items:center;margin-top:auto}
.band .qr{background:#fff;border-radius:2mm;padding:2.5mm;flex-shrink:0}
.band .qr img{display:block}
.band h3{font-size:17pt;margin-bottom:2mm}
.band p{font-size:11.5pt;line-height:1.55;color:#e3ebe5}
.band .url{font-size:19pt;font-weight:700;color:#fff;letter-spacing:.5pt;margin-top:1mm}
.band .col{flex:1}
.band .sep{width:.3mm;align-self:stretch;background:#4d7a6c}
.foot{background:var(--deep);color:#c1d1c7;font-size:9pt;padding:3.5mm 16mm;line-height:1.5}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:10mm}
.stats div{border-top:.6mm solid var(--red);padding-top:3mm}
.stats strong{display:block;font-family:"Source Serif 4","Noto Serif CJK SC";font-size:46pt;font-weight:600;color:var(--green);line-height:1.1}
.stats span{font-size:12pt;line-height:1.45;color:var(--muted);display:block}
.zhline{margin-top:9mm;font-size:15pt;color:var(--green);letter-spacing:2pt}
.mission{font-family:"Source Serif 4","Noto Serif CJK SC";font-size:28pt;line-height:1.3;margin:2mm 0 4mm}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10mm}
.txt{font-size:13pt;line-height:1.6;color:var(--muted)}
.area h3{font-size:15pt;color:var(--red);margin-bottom:1.5mm}
.area li{font-size:12.5pt;line-height:1.55;list-style:none;padding-left:4mm;position:relative}
.area li:before{content:"";position:absolute;left:0;top:2.4mm;width:1.6mm;height:1.6mm;background:var(--green);border-radius:50%}
.roles{display:grid;grid-template-columns:1fr 1fr;gap:3mm 9mm}
.roles p{font-size:12.5pt;line-height:1.5;color:var(--muted)}
.roles b{color:var(--ink)}
"""


def page(lang, content):
    return f'<section class="page {lang}">{content}</section>'


def top(tag, lang='it'):
    if lang == 'zh':
        names = '<b>拉蒂纳省中意交流协会</b><small>APIC – Associazione Pontina Italo-Cinese</small>'
    else:
        names = '<b>APIC – Associazione Pontina Italo-Cinese</b><small>拉蒂纳省中意交流协会</small>'
    return f'<div class="top"><div class="brand"><div class="mark"><i></i><i></i></div><div>{names}</div></div><span class="tag">{tag}</span></div>'


def cards(items):
    return '<div class="grid">' + ''.join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in items) + '</div>'


def qr(src, mm):
    return f'<div class="qr"><img src="{src}" style="width:{mm}mm"></div>'


# ---------- Volantino 1: comunità cinese ----------
ZH_CARDS = [
    ('春节文化节', '每年在拉蒂纳市中心一起欢度春节。我们将向市政府提出申请，具体时间和地点待定。'),
    ('羽毛球、麻将、象棋与围棋', '先从小范围的兴趣小组开始，再逐步向全市居民开放。麻将仅供娱乐，不涉及任何赌注。'),
    ('语言与文化课程', '为华人朋友开设意大利语、意大利历史与公民教育课程；也向意大利朋友教授中文，介绍中国历史与美食。'),
    ('家庭与儿童', '走进学校开展中国文化活动，让孩子们在两种文化的滋养中快乐成长。'),
    ('经贸交流', '结识本地企业家和专业人士，参加商务交流活动，寻找合作机会。'),
    ('科技与创新', '举办人工智能交流日，介绍开源模型，分享中欧合作的新进展。'),
]
IT_CARDS = [
    ('Capodanno cinese', 'Festeggiare ogni anno il Capodanno cinese nel centro di Latina. Lo proporremo al Comune: data e luogo sono da definire.'),
    ('Badminton, Mahjong, Xiangqi e Weiqi', 'Si parte da piccoli gruppi, poi si apre a tutta la città. Il Mahjong è solo un gioco, senza puntate.'),
    ('Lingue e cultura', 'Italiano, storia ed educazione civica per chi viene dalla Cina; cinese, storia e cucina cinese per gli italiani.'),
    ('Famiglie e bambini', 'Attività di cultura cinese nelle scuole, perché i bambini crescano bene fra due culture.'),
    ('Incontri d’affari', 'Conoscere imprenditori e professionisti del territorio e trovare occasioni di collaborazione.'),
    ('Tecnologia e innovazione', 'Una giornata sull’intelligenza artificiale: modelli aperti e cooperazione fra Europa e Cina.'),
]

comunita_zh = page('zh', top('筹备中', 'zh') + '<div class="hero"></div><div class="body">'
    '<p class="eyebrow">致拉蒂纳省的华人朋友</p>'
    '<h1>两种文化，同一个社区。</h1>'
    '<p class="intro">无论你在拉蒂纳省生活、工作还是求学，都欢迎加入我们：大家相互认识、彼此照应，一起组织丰富多彩的活动。</p>'
    '<h2>我们想和你一起做的事</h2>' + cards(ZH_CARDS) +
    '<div class="start"><h3>我们刚刚起步</h3><p>协会由Wenqiu Ke和Fabio Pietrosanti共同发起，目前正在筹建中。我们诚邀志同道合的朋友成为联合创始人，一起拟定章程、选定首批活动。你的想法和建议，对我们都很重要。</p></div>'
    '<p class="principi">非营利 · 自愿参与 · 向所有人开放</p></div>'
    '<div class="band">' + qr(QR_WECHAT, 50) + '<div class="col"><h3>扫码加入协会微信群</h3><p>用微信扫描二维码，添加Wenqiu Ke为好友，她会邀请你加入协会微信群。</p></div>'
    '<div class="sep"></div>' + qr(QR_SITO, 34) + f'<div class="col"><h3>访问协会网站</h3><p class="url">{SITO}</p><p>网站提供中文和意大利语两种版本。</p></div></div>')

comunita_it = page('it', top('In via di costituzione') + '<div class="hero"></div><div class="body">'
    '<p class="eyebrow">Alla comunità cinese della provincia di Latina</p>'
    '<h1>Due culture. Una comunità.</h1>'
    '<p class="intro">Vivi, lavori o studi in provincia di Latina? Unisciti a noi: per conoscerci, darci una mano a vicenda e organizzare insieme tante iniziative.</p>'
    '<h2>Cosa vogliamo fare insieme</h2>' + cards(IT_CARDS) +
    '<div class="start"><h3>Siamo all’inizio</h3><p>L’associazione nasce dall’iniziativa di Wenqiu Ke e Fabio Pietrosanti ed è in via di costituzione. Cerchiamo co-fondatrici e co-fondatori con cui scrivere lo statuto e scegliere le prime attività. Le tue idee contano.</p></div>'
    '<p class="principi">SENZA SCOPO DI LUCRO · PARTECIPAZIONE VOLONTARIA · APERTA A TUTTI</p></div>'
    '<div class="band">' + qr(QR_WECHAT, 50) + '<div class="col"><h3>Entra nel gruppo WeChat</h3><p>Scansiona il QR con WeChat e aggiungi Wenqiu Ke: ti inserirà nel gruppo dell’associazione.</p></div>'
    '<div class="sep"></div>' + qr(QR_SITO, 34) + f'<div class="col"><h3>Visita il sito</h3><p class="url">{SITO}</p><p>In italiano e in cinese.</p></div></div>')

# ---------- Volantino 2: italiani che vogliono contribuire ----------
partecipa_fronte = page('it', top('In via di costituzione') + '<div class="hero tall"></div><div class="body">'
    '<p class="eyebrow">Latina e provincia</p>'
    '<h1>Due culture. Una comunità.<br><em>Costruiamola insieme.</em></h1>'
    '<p class="intro">APIC – Associazione Pontina Italo-Cinese vuole far incontrare chi vive, lavora e cresce fra Italia e Cina: cittadini italiani, residenti cinesi, italiani di cultura cinese, famiglie miste. Siamo all’inizio e cerchiamo persone che vogliano contribuire a realizzarla.</p>'
    '<div class="stats"><div><strong>851</strong><span>cittadini cinesi residenti in provincia di Latina*</span></div>'
    '<div><strong>15</strong><span>progetti già definiti, pronti per essere avviati</span></div>'
    '<div><strong>6</strong><span>aree: cultura, sport, famiglie, economia, innovazione, comunità</span></div></div>'
    '<p class="zhline">两种文化，同一个社区。 · 拉蒂纳省中意交流协会</p></div>'
    '<div class="band">' + qr(QR_SITO, 40) + f'<div class="col"><h3>Cerchiamo co-fondatori, volontari e partner</h3><p>Scopri i progetti e proponiti sul sito:</p><p class="url">{SITO}</p></div></div>'
    '<div class="foot">* ISTAT, residenti con cittadinanza cinese al 1° gennaio 2025. Il dato non comprende gli italiani di cultura cinese.</div>')

AREE = [
    ('Cultura e formazione', ['Capodanno cinese a Latina', 'Cinese per italiani', 'Italiano, storia ed educazione civica', 'Storia e cultura della Cina', 'Cucina e tradizioni gastronomiche']),
    ('Sport e giochi', ['Badminton Club', 'Mahjong Club, senza puntate', 'Xiangqi e Weiqi (scacchi cinesi e go)']),
    ('Famiglie e scuole', ['La Cina entra a scuola: famiglie e bambini']),
    ('Sviluppo economico', ['Business Club Italia–Cina', 'Latina–China Business Forum']),
    ('Tecnologia e innovazione', ['AI Beyond Borders – EU-China Commons']),
    ('Comunità e collaborazioni', ['Rete associativa Roma–Latina', 'Comunicazione bilingue e portale aperto', 'Comitato promotore e governance aperta']),
]
RUOLI = [
    ('Co-fondatore', 'scrivi con noi lo statuto e scegli le prime attività.'),
    ('Volontario', 'dai una mano a organizzare eventi e incontri.'),
    ('Insegnante o esperto', 'lingua italiana o cinese, storia, cucina, giochi tradizionali.'),
    ('Sportivo o giocatore', 'badminton, Xiangqi, Weiqi, Mahjong.'),
    ('Imprenditore o professionista', 'Business Club e Latina–China Business Forum.'),
    ('Comunicazione e tecnologia', 'grafica, traduzioni, social, sito web.'),
    ('Scuole, associazioni ed enti', 'collaborazioni e progetti condivisi.'),
    ('Semplice curioso', 'vieni a conoscerci e porta un amico.'),
]

partecipa_retro = page('it', top('In via di costituzione') + '<div class="body" style="padding-top:4mm">'
    '<p class="eyebrow">La nostra missione</p>'
    '<p class="mission">Connettere le persone. Valorizzare le culture. Creare opportunità per il territorio pontino.</p>'
    '<div class="two"><p class="txt">APIC nasce dall’iniziativa di <b>Wenqiu Ke</b> e <b>Fabio Pietrosanti</b>. Si sono conosciuti lavorando a un progetto di logistica internazionale nell’area ex Pacifico, insieme a GLS: un collegamento che, attraverso l’aeroporto di Fiumicino, unisce la Cina a Latina.</p>'
    '<p class="txt">Da lì l’idea: un luogo dove italiani e cinesi della provincia si conoscono, imparano gli uni dagli altri e costruiscono insieme occasioni di sviluppo. Partiamo dalla vita quotidiana: feste, sport, scuola, lavoro.</p></div>'
    '<h2>I progetti</h2><div class="grid">' + ''.join(f'<div class="area"><h3>{a}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in l) + '</ul></div>' for a, l in AREE) + '</div>'
    '<h2>Come puoi contribuire</h2><div class="roles">' + ''.join(f'<p><b>{r}</b>: {d}</p>' for r, d in RUOLI) + '</div>'
    '<h2>Come lavoriamo</h2><p class="txt">Senza scopo di lucro, aperta a tutti, con partecipazione volontaria. Usiamo un metodo aperto, come nei progetti open source: progetti, documenti e decisioni sono pubblici e chiunque può contribuire. APIC non pretende di rappresentare in esclusiva la comunità cinese.</p>'
    '</div><div class="band" style="margin-top:8mm">' + qr(QR_SITO, 36) + f'<div class="col"><h3>Proponiti sul sito</h3><p class="url">{SITO}</p><p>Progetti, documenti e modo per partecipare. Gli inviti ai gruppi Facebook e WhatsApp saranno pubblicati lì.</p></div>'
    '<div class="sep"></div>' + qr(QR_WECHAT, 36) + '<div class="col"><h3>Usi WeChat?</h3><p>Scansiona il QR e aggiungi Wenqiu Ke per entrare nel gruppo WeChat dell’associazione.</p></div></div>'
    '<div class="foot">Le iniziative descritte sono proposte: date, luoghi, partner e patrocini sono da confermare.</div>')


def doc(title, pages):
    return f'<!doctype html><html lang="it"><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=block"><style>{CSS.replace("HERO", HERO)}</style></head><body>{"".join(pages)}</body></html>'


def render(name, title, pages):
    BUILD.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    html = BUILD / f'{name}.html'
    html.write_text(doc(title, pages), encoding='utf-8')
    pdf = OUT / f'{name}.pdf'
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--allow-file-access-from-files', '--virtual-time-budget=15000', f'--print-to-pdf={pdf}', html.as_uri()],
                   check=True, capture_output=True)
    print(pdf)


if __name__ == '__main__':
    render('APIC_Volantino_Comunita_A3', 'APIC – Volantino comunità (ZH/IT)', [comunita_zh, comunita_it])
    render('APIC_Volantino_Partecipa_A3', 'APIC – Volantino partecipa (IT)', [partecipa_fronte, partecipa_retro])
