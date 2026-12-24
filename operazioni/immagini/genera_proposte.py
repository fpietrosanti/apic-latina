"""Cinque proposte di immagine principale (ticket #10): illustrazioni vettoriali 1600x900 che uniscono Latina, Cina e Italia.
Uscita: materiali_social/proposte_immagine/proposta-N.png (+ .svg). Uso: python3 operazioni/immagini/genera_proposte.py"""
import pathlib, random, subprocess, math
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT/'materiali_social'/'proposte_immagine'; OUT.mkdir(parents=True, exist_ok=True)
W, H = 1600, 900
G, R, P, GOLD, INK = '#204d40', '#ad4133', '#fbf9f4', '#d9a441', '#172e29'

def svg(body, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg>'

def torre(x, base, h=430, w=78, col='#efe6d4', shade='#d8ccb4', clock=True, lit=False):
    """Torre civica del Palazzo comunale di Latina, stilizzata."""
    t = base - h
    s = f'<rect x="{x-w/2}" y="{t}" width="{w}" height="{h}" fill="{col}"/>'
    s += f'<rect x="{x+w/2-14}" y="{t}" width="14" height="{h}" fill="{shade}"/>'
    s += f'<rect x="{x-w/2-6}" y="{t-8}" width="{w+12}" height="14" fill="{shade}"/>'
    k = w/78
    s += f'<rect x="{x-w/2+14*k}" y="{t-58*k}" width="{w-28*k}" height="{50*k}" fill="{col}"/><rect x="{x-8*k}" y="{t-50*k}" width="{16*k}" height="{36*k}" fill="{shade}"/>'
    s += f'<line x1="{x}" y1="{t-58*w/78}" x2="{x}" y2="{t-130*w/78}" stroke="{shade}" stroke-width="3"/>'
    k = w/78
    for i in range(3):
        y = t+h*.35+i*h*.16
        if y+h*.1 < base: s += f'<rect x="{x-9*k}" y="{y}" width="{18*k}" height="{h*.1}" fill="{shade}"/>'
    if clock:
        s += f'<circle cx="{x}" cy="{t+62}" r="24" fill="{"#fff6d6" if lit else "#fffdf7"}" stroke="{INK}" stroke-width="2.5"/>'
        s += f'<line x1="{x}" y1="{t+62}" x2="{x}" y2="{t+46}" stroke="{INK}" stroke-width="3"/><line x1="{x}" y1="{t+62}" x2="{x+12}" y2="{t+66}" stroke="{INK}" stroke-width="3"/>'
    return s

def palazzo(x0, x1, base, h=150, col='#efe6d4', shade='#d8ccb4', win='#cdbfa4'):
    s = f'<rect x="{x0}" y="{base-h}" width="{x1-x0}" height="{h}" fill="{col}"/><rect x="{x0}" y="{base-h}" width="{x1-x0}" height="10" fill="{shade}"/>'
    n = int((x1-x0)/46)
    for i in range(n):
        cx = x0+23+i*46
        s += f'<rect x="{cx-9}" y="{base-h+28}" width="18" height="34" fill="{win}"/>'
        s += f'<path d="M{cx-15} {base} v-38 a15 15 0 0 1 30 0 v38 z" fill="{win}"/>'
    return s

def pino(x, base, s=1.0, col='#2f5d3a', trunk='#5a4632'):
    """Pino domestico (italiano)."""
    o = f'<path d="M{x} {base} q{6*s} {-90*s} {-4*s} {-170*s}" stroke="{trunk}" stroke-width="{10*s}" fill="none"/>'
    for dx, dy, rx, ry in ((0, -190, 110, 42), (-70, -170, 70, 30), (75, -175, 75, 32), (10, -215, 80, 30)):
        o += f'<ellipse cx="{x+dx*s}" cy="{base+dy*s}" rx="{rx*s}" ry="{ry*s}" fill="{col}"/>'
    return o

def lanterna(x, y, s=1.0, col=R):
    return (f'<line x1="{x}" y1="{y-26*s}" x2="{x}" y2="{y-14*s}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x-9*s}" y="{y-18*s}" width="{18*s}" height="6" fill="{GOLD}"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{20*s}" ry="{16*s}" fill="{col}"/>'
            f'<path d="M{x-12*s} {y-12*s} q-6 12 0 24 M{x+12*s} {y-12*s} q6 12 0 24 M{x} {y-16*s} v32" stroke="#8a2f25" stroke-width="1.5" fill="none" opacity=".6"/>'
            f'<rect x="{x-7*s}" y="{y+14*s}" width="{14*s}" height="5" fill="{GOLD}"/>'
            f'<line x1="{x}" y1="{y+19*s}" x2="{x}" y2="{y+36*s}" stroke="{GOLD}" stroke-width="3"/>')

def filo(x0, x1, y, sag, n, s=1.0):
    o = f'<path d="M{x0} {y} Q{(x0+x1)/2} {y+2*sag} {x1} {y}" stroke="{INK}" stroke-width="1.6" fill="none" opacity=".7"/>'
    for i in range(1, n+1):
        t = i/(n+1); px = x0+(x1-x0)*t; py = (1-t)**2*y+2*(1-t)*t*(y+2*sag)+t*t*y
        o += lanterna(px, py+26*s, s)
    return o

def circeo(base, col, x0=700, x1=1650, peak=300, opacity=1):
    """Profilo del Monte Circeo (promontorio che sale verso ovest)."""
    return (f'<path d="M{x0} {base} C{x0+120} {base-40} {x0+200} {base-peak*.55} {x0+330} {base-peak*.7} '
            f'S{x0+560} {base-peak} {x0+640} {base-peak*.92} S{x1-120} {base-peak*.5} {x1} {base-peak*.35} L{x1} {base} Z" fill="{col}" opacity="{opacity}"/>')

def arcate(cx, base, r, w, alpha=1):
    return (f'<path d="M{cx-r*1.5-r} {base} a{r} {r} 0 0 1 {2*r} 0" stroke="{G}" stroke-width="{w}" fill="none" opacity="{alpha}"/>'
            f'<path d="M{cx-r*.5-r+r} {base} a{r} {r} 0 0 1 {2*r} 0" stroke="{R}" stroke-width="{w}" fill="none" opacity="{alpha}"/>')

def persone(x0, base, n, seed, scale=1.0, cols=(INK, G, R, '#3d5a73', '#7a5c3e')):
    rnd = random.Random(seed); o = ''
    x = x0
    for i in range(n):
        h = rnd.uniform(70, 100)*scale; c = rnd.choice(cols)
        o += f'<circle cx="{x}" cy="{base-h-12*scale}" r="{11*scale}" fill="{c}"/><path d="M{x-16*scale} {base} q0 {-h*.8} {16*scale} {-h} q{16*scale} {h*.2} {16*scale} {h} z" fill="{c}"/>'
        if rnd.random() < .25:  # bambino
            o += f'<circle cx="{x+26*scale}" cy="{base-55*scale}" r="{8*scale}" fill="{c}"/><path d="M{x+15*scale} {base} q0 -35 {11*scale} -45 q{11*scale} 10 {11*scale} 45 z" fill="{c}"/>'
        x += rnd.uniform(48, 80)*scale
    return o

# 1. La piazza in festa: Torre civica, pini, lanterne e tricolore al tramonto
def p1():
    d = '<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d9b0"/><stop offset=".7" stop-color="#fbeedc"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#s)"/><circle cx="1240" cy="330" r="90" fill="#f4b36b" opacity=".55"/>'
    b += palazzo(260, 1340, 700, 170) + torre(800, 700, 470, 90)
    b += f'<rect x="760" y="560" width="6" height="70" fill="{INK}"/><rect x="766" y="560" width="14" height="26" fill="#2e8b57"/><rect x="780" y="560" width="14" height="26" fill="#fff"/><rect x="794" y="560" width="14" height="26" fill="#ce2b37"/>'
    b += pino(150, 760, 1.5) + pino(1460, 760, 1.35, '#355f3e')
    b += f'<rect y="700" width="{W}" height="200" fill="#e5d6bd"/><rect y="700" width="{W}" height="8" fill="#d3c2a4"/>'
    b += filo(-20, 820, 120, 80, 6, 1.3) + filo(780, 1620, 140, 70, 6, 1.3)
    b += persone(300, 860, 17, 1, 1.25)
    b += f'<rect x="0" y="0" width="{W}" height="{H}" fill="none"/>'
    return svg(b, d)

# 2. Circeo a inchiostro: paesaggio shanshui con il profilo del Circeo, il mare, sole-sigillo e ponte ad arco
def p2():
    d = ('<linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f5f55"/><stop offset="1" stop-color="#3f5f55" stop-opacity=".15"/></linearGradient>'
         '<linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d968c"/><stop offset="1" stop-color="#7d968c" stop-opacity=".1"/></linearGradient>'
         '<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>')
    b = f'<rect width="{W}" height="{H}" fill="#f6f1e6"/>'
    b += f'<circle cx="420" cy="230" r="95" fill="{R}" opacity=".9"/>'
    b += circeo(640, 'url(#m2)', 200, 1700, 260) + f'<g filter="url(#blur)">{circeo(660, "url(#m1)", 520, 1700, 360)}</g>' + circeo(660, '#2f4a42', 560, 1700, 340, .85)
    b += f'<rect y="640" width="{W}" height="260" fill="#dfe6e1"/>'
    for i in range(14):
        y = 670+i*16; x = 80+(i*137) % 600
        b += f'<line x1="{x}" y1="{y}" x2="{x+300+i*20}" y2="{y}" stroke="#9fb3ab" stroke-width="2" opacity=".7"/>'
    # ponte a luna (moon bridge) che si riflette = la doppia arcata
    b += f'<path d="M150 720 a170 170 0 0 1 340 0" stroke="{G}" stroke-width="22" fill="none"/><path d="M150 720 a170 170 0 0 0 340 0" stroke="{G}" stroke-width="22" fill="none" opacity=".18"/>'
    b += f'<path d="M380 720 a170 170 0 0 1 340 0" stroke="{R}" stroke-width="22" fill="none"/><path d="M380 720 a170 170 0 0 0 340 0" stroke="{R}" stroke-width="22" fill="none" opacity=".18"/>'
    b += torre(1180, 640, 150, 30, '#e9e2d2', '#c9bfa9', False)
    b += f'<rect x="1400" y="90" width="92" height="190" rx="8" fill="none" stroke="{R}" stroke-width="5"/><text x="1446" y="175" font-family="Noto Serif CJK SC" font-size="62" fill="{R}" text-anchor="middle">中</text><text x="1446" y="250" font-family="Noto Serif CJK SC" font-size="62" fill="{R}" text-anchor="middle">意</text>'
    b += f'<text x="1446" y="320" font-family="Noto Serif CJK SC" font-size="26" fill="{INK}" text-anchor="middle" letter-spacing="4">LATINA</text>'
    return svg(b, d)

# 3. Agro Pontino: campi della bonifica, canali, eucalipti e un aquilone cinese
def p3():
    b = f'<rect width="{W}" height="{H}" fill="#f3ead4"/><circle cx="300" cy="200" r="70" fill="#f1c27b"/>'
    b += circeo(420, '#8aa596', 700, 1650, 150)
    cols = ['#9bb37d', '#c9b96d', '#7c9f6a', '#b7c58a', '#d8c27e', '#88a873']
    vx, vy = 800, 420
    xs = [-1400, -900, -450, -100, 250, 650, 1100, 1600, 2400, 3000]
    for i in range(len(xs)-1):
        b += f'<path d="M{vx} {vy} L{xs[i]} {H} L{xs[i+1]} {H} Z" fill="{cols[i % len(cols)]}"/>'
    for x in xs[1:-1]:
        b += f'<line x1="{vx}" y1="{vy}" x2="{x}" y2="{H}" stroke="#6f9db0" stroke-width="5"/>'
    for i, y in enumerate((470, 540, 650, 800)):
        b += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#6f9db0" stroke-width="{2+i*2}" opacity=".7"/>'
    for i in range(16):  # filare di eucalipti
        x = 60+i*95; b += f'<rect x="{x-3}" y="370" width="6" height="55" fill="#6b5a45"/><ellipse cx="{x}" cy="350" rx="22" ry="48" fill="#4e7356"/>'
    b += f'<rect x="1080" y="370" width="110" height="60" fill="#c9553f"/><path d="M1070 372 l65 -32 l65 32 z" fill="#8f3a2b"/><rect x="1120" y="395" width="24" height="35" fill="#f3ead4"/>'  # casale ONC
    b += torre(560, 428, 110, 20, '#efe6d4', '#d3c6ac', False)
    # aquilone (风筝) a forma di rondine con coda
    b += f'<path d="M1180 120 l70 40 l-70 70 l-70 -70 z" fill="{R}"/><path d="M1180 120 v110 M1110 160 h140" stroke="{GOLD}" stroke-width="4"/>'
    b += f'<path d="M1180 230 q-40 60 10 110 q50 50 0 110" stroke="{R}" stroke-width="4" fill="none"/>'
    for i, (dx, dy) in enumerate(((-12, 280), (14, 340), (-10, 400))):
        b += f'<path d="M{1180+dx} {dy} l12 -10 l12 10 l-12 10 z" fill="{GOLD if i % 2 else R}"/>'
    b += f'<path d="M1180 230 Q900 500 700 900" stroke="{INK}" stroke-width="1.5" fill="none" opacity=".5"/>'
    b += persone(640, 880, 3, 5, 1.6)
    return svg(b)

# 4. Due arcate: il marchio come due porte, Latina nella verde e la Cina nella rossa, le persone in mezzo
def p4():
    b = f'<rect width="{W}" height="{H}" fill="{P}"/><rect y="760" width="{W}" height="140" fill="#ece4d3"/>'
    b += f'<clipPath id="a1"><path d="M230 760 V420 a290 290 0 0 1 580 0 V760 Z"/></clipPath><clipPath id="a2"><path d="M790 760 V420 a290 290 0 0 1 580 0 V760 Z"/></clipPath>'
    b += f'<g clip-path="url(#a1)"><rect x="200" y="0" width="640" height="760" fill="#f4dcc0"/>{palazzo(240, 820, 760, 120)}{torre(520, 760, 400, 70)}{pino(300, 780, .9)}{pino(760, 780, .8)}</g>'
    pag = ''
    for i, (wd, y) in enumerate(((300, 640), (250, 530), (200, 430), (150, 340))):
        pag += f'<rect x="{1080-wd/2+30}" y="{y}" width="{wd-60}" height="{(760 if i == 0 else y+110)-y if i == 0 else 90}" fill="#b85a46"/>'
        pag += f'<path d="M{1080-wd/2-30} {y} Q{1080-wd/2} {y-10} {1080-wd/2+20} {y-36} H{1080+wd/2-20} Q{1080+wd/2} {y-10} {1080+wd/2+30} {y} Z" fill="#2c3e3a"/>'
    pag += f'<line x1="1080" y1="305" x2="1080" y2="240" stroke="#2c3e3a" stroke-width="6"/><circle cx="1080" cy="236" r="9" fill="{GOLD}"/>'
    blos = ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#f2b8c0"/>' for x, y in ((850, 300), (880, 260), (930, 240), (900, 330), (1290, 280), (1320, 330), (1260, 240)))
    b += f'<g clip-path="url(#a2)"><rect x="760" y="0" width="640" height="760" fill="#f7e3d3"/><circle cx="1240" cy="300" r="60" fill="#f1c27b" opacity=".8"/>{pag}<path d="M800 280 q60 -20 140 -60 M1360 300 q-60 -10 -110 -70" stroke="#4a3528" stroke-width="5" fill="none"/>{blos}</g>'
    b += f'<path d="M230 760 V420 a290 290 0 0 1 580 0 V760" stroke="{G}" stroke-width="44" fill="none"/><path d="M790 760 V420 a290 290 0 0 1 580 0 V760" stroke="{R}" stroke-width="44" fill="none"/>'
    b += persone(560, 840, 9, 9, 1.15) + persone(60, 860, 2, 3, 1.1) + persone(1420, 860, 2, 4, 1.1)
    return svg(b)

# 5. Capodanno in piazza: notte, Torre illuminata, danza del drago, lanterne e fuochi
def p5():
    d = '<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f2430"/><stop offset="1" stop-color="#25455a"/></linearGradient>'
    b = f'<rect width="{W}" height="{H}" fill="url(#n)"/>'
    rnd = random.Random(7)
    for cx, cy, col in ((330, 180, GOLD), (1250, 150, '#e86a5a'), (980, 260, '#f3e1a0')):
        for k in range(18):
            a = k*math.pi/9; b += f'<line x1="{cx+math.cos(a)*18}" y1="{cy+math.sin(a)*18}" x2="{cx+math.cos(a)*70}" y2="{cy+math.sin(a)*70}" stroke="{col}" stroke-width="3" stroke-linecap="round" opacity=".85"/>'
    for i in range(60):
        b += f'<circle cx="{rnd.uniform(0, W)}" cy="{rnd.uniform(0, 380)}" r="{rnd.uniform(.8, 2)}" fill="#fff" opacity=".6"/>'
    b += palazzo(260, 1340, 720, 170, '#c9b99a', '#a8987a', '#f2d48a') + torre(800, 720, 470, 90, '#d8c9aa', '#b3a384', True, True)
    b += pino(140, 780, 1.4, '#173a2a', '#2c2318') + pino(1480, 780, 1.3, '#173a2a', '#2c2318')
    b += f'<rect y="720" width="{W}" height="180" fill="#2a3a40"/>'
    b += filo(-20, 820, 90, 70, 6, 1.2) + filo(780, 1620, 100, 70, 6, 1.2)
    # drago: corpo a segmenti ondulato
    pts = [(480+i*34, 690+math.sin(i*.55)*45) for i in range(20)]
    for i, (x, y) in enumerate(reversed(pts)):
        b += f'<circle cx="{x}" cy="{y}" r="{30-i*.4}" fill="{R if i % 2 else GOLD}"/>'
        b += f'<line x1="{x}" y1="{y+28}" x2="{x}" y2="{y+90}" stroke="#e9d7b0" stroke-width="5"/>'
    hx, hy = pts[-1]
    b += f'<path d="M{hx+10} {hy-40} l70 18 l-10 30 l-60 22 z" fill="{R}"/><circle cx="{hx+38}" cy="{hy-18}" r="7" fill="#fff"/><path d="M{hx+10} {hy-40} l-20 -36 M{hx+30} {hy-36} l-6 -40" stroke="{GOLD}" stroke-width="5"/>'
    b += f'<circle cx="{hx+150}" cy="{hy-50}" r="22" fill="{GOLD}"/>'  # la perla
    b += persone(120, 880, 6, 2, 1.25, ('#0b1a20', '#13282f')) + persone(1180, 880, 6, 6, 1.25, ('#0b1a20', '#13282f'))
    return svg(b, d)

for n, f in enumerate((p1, p2, p3, p4, p5), 1):
    s = OUT/f'proposta-{n}.svg'; s.write_text(f(), encoding='utf-8')
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', f'--window-size={W},{H}',
                    f'--screenshot={OUT}/proposta-{n}.png', s.as_uri()], check=True, capture_output=True)
    print(OUT/f'proposta-{n}.png')
