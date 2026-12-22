import subprocess, urllib.parse
import json as _j
A = {k: '/_blob/' + v for k, v in _j.load(open('gen/blobs3d.json')).items()}
Y, R, K, C, O = '#fcdc04', '#d90000', '#140d00', '#fff6dc', '#ff7a45'
MONO = "'JetBrains Mono', monospace"; SERIF = "'Instrument Serif', serif"
noise = urllib.parse.quote("<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")
def grain(op=0.16, blend='overlay'):
    return f'<div style="position: absolute; inset: 0; pointer-events: none; opacity: {op}; mix-blend-mode: {blend}; background-image: url(\'data:image/svg+xml;utf8,{noise}\'); z-index: 20"></div>'
def ab(x, y, inner, extra=''):
    return f'<div style="position: absolute; left: {x}px; top: {y}px{extra}">{inner}</div>'
def img(k, w, alt, extra=''):
    return f'<img src="{A[k]}" alt="{alt}" style="display: block; width: {w}px; height: auto{extra}">'
def logo(c, a, s=30):
    return f'<div style="font: 800 {s}px {MONO}; color: {c}; letter-spacing: -0.01em"><span style="color: {a}">~/</span>atomdive</div>'
def label(t, c, s=15, ls='0.22em'):
    return f'<div style="font: 700 {s}px {MONO}; letter-spacing: {ls}; color: {c}; text-transform: uppercase">{t}</div>'
def topbar(c, a, right, rc=None):
    return ab(64, 58, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{logo(c, a)}{label(right, rc or c)}</div>')
def wa_icon(bg, fg, s=62):
    return f'''<div style="flex: none; width: {s}px; height: {s}px; border-radius: 50%; background: {bg}; display: flex; align-items: center; justify-content: center">
      <svg aria-hidden="true" width="{int(s*0.5)}" height="{int(s*0.5)}" viewBox="0 0 24 24" fill="none" stroke="{fg}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20.5l1.8-5.2A8.4 8.4 0 1 1 21 11.5z"/><path d="M9 8.6c.2-.5.6-.6 1-.5l.9 2c.1.3 0 .6-.2.8l-.5.5c.6 1.2 1.6 2.2 2.8 2.8l.5-.5c.2-.2.5-.3.8-.2l2 .9c.1.4 0 .8-.5 1-1 .6-2.3.6-3.5 0A9 9 0 0 1 9 10.6c-.4-.7-.3-1.4 0-2z" fill="{fg}" stroke="none"/></svg></div>'''
def contact(c, sub, ibg, ifg, size=40):
    return f'''<div style="display: flex; align-items: center; gap: 20px">{wa_icon(ibg, ifg)}
      <div>{label('Call or WhatsApp', sub, 14)}
      <div style="margin-top: 6px; font: 800 {size}px Archivo, sans-serif; letter-spacing: -0.025em; color: {c}; font-variant-numeric: tabular-nums; white-space: nowrap">0700 203 841 <span style="opacity: 0.35; font-weight: 300">/</span> 0784 119 867</div></div></div>'''
def price(old, new, c, sub, strike=R, ns=96, lab='Websites from'):
    return f'''<div>{label(lab, sub, 14)}
      <div style="margin-top: 8px; font: 600 26px Archivo, sans-serif; color: {sub}; text-decoration: line-through; text-decoration-color: {strike}; text-decoration-thickness: 2px">UGX {old}</div>
      <div style="display: flex; align-items: baseline; gap: 10px; color: {c}"><span style="font: 700 22px {MONO}; letter-spacing: 0.1em">UGX</span><span style="font: 900 {ns}px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.04em; line-height: 0.95">{new}</span></div></div>'''
def page(bg, body):
    return f'<div style="width: 1080px; height: 1350px; position: relative; overflow: hidden; background: {bg}; font-family: Archivo, sans-serif">\n{body}\n</div>'

import re as _re
def defont(html):
    """replace the serif italic with Archivo (no script/curly type anywhere)"""
    def f(m):
        n = int(m.group(2)); w = 700 if n >= 40 else 600
        return f"font: {w} {round(n*0.74)}px Archivo, sans-serif; letter-spacing: -0.03em"
    html = _re.sub(r"font: (italic )?400 (\d+)px 'Instrument Serif', serif", f, html)
    html = html.replace('&family=Instrument+Serif:ital@0;1', '').replace('&amp;family=Instrument+Serif:ital@0;1', '')
    return html
def write(name, title, html):
    out = defont(subprocess.run(['gen/wrapA.sh', title], input=html, capture_output=True, text=True).stdout)
    open(f'project/{name}.dc.html', 'w').write(out)
def sunglow(x, y, r=620, a=1.0):
    return f'<div style="position: absolute; left: {x-r}px; top: {y-r}px; width: {2*r}px; height: {2*r}px; border-radius: 50%; background: radial-gradient(circle, rgba(252,220,4,{0.95*a}) 0%, rgba(255,150,40,{0.7*a}) 14%, rgba(255,122,69,{0.42*a}) 28%, rgba(217,0,0,{0.2*a}) 44%, rgba(217,0,0,0) 68%)"></div>'
def rings(x, y, rs, col, op):
    return ''.join(f'<div style="position: absolute; left: {x-r}px; top: {y-r}px; width: {2*r}px; height: {2*r}px; border-radius: 50%; border: 1px solid {col}; opacity: {op}"></div>' for r in rs)
def floor(x, y, w, h, op=0.7):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border-radius: 50%; background: radial-gradient(ellipse, rgba(0,0,0,{op}) 0%, rgba(0,0,0,0) 70%); filter: blur(6px)"></div>'
def hr(c, op=0.25):
    return f'<div style="height: 1px; background: {c}; opacity: {op}"></div>'

# ================= DECEMBER =================
def d1():
    b = sunglow(560, 800, 640, 0.95) + rings(560, 800, [300, 420, 560, 720], C, 0.08)
    b += topbar(C, Y, 'December · 50% off', Y)
    b += ab(64, 140, f'''<div style="font: 900 172px Archivo, sans-serif; font-stretch: 72%; letter-spacing: -0.045em; line-height: 0.84; color: {C}; text-transform: uppercase">Half price<span style="color: {Y}">.</span></div>
      <div style="margin-top: 4px; font: italic 400 168px {SERIF}; letter-spacing: -0.02em; line-height: 0.9; color: {Y}">Full craft.</div>''')
    b += ab(40, 520, img('D1', 1000, 'Laptop and phone showing websites built by Atom Dive'))
    b += ab(64, 1112, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: flex-end">{price("700,000", "350,000", C, "rgba(255,246,220,0.6)", ns=92)}{contact(C, "rgba(255,246,220,0.6)", Y, K, 38)}</div>')
    b += grain(0.18)
    write('DecSplit', 'December — Half price, full craft', page('radial-gradient(120% 90% at 50% 60%, #241505 0%, #0d0904 70%)', b))

def d2():
    b = ab(-10, 70, f'<div style="font: 900 860px Archivo, sans-serif; font-stretch: 62%; letter-spacing: -0.06em; line-height: 0.8; color: {K}">50<span style="font-size: 420px; vertical-align: top; position: relative; top: 60px">%</span></div>')
    b += floor(170, 990, 740, 80, 0.45)
    b += ab(50, 400, img('D2', 980, 'Three phones showing apps and websites built by Atom Dive'))
    b += topbar(K, R, 'The December edit', K)
    b += ab(64, 1050, f'''<div style="font: 900 76px Archivo, sans-serif; font-stretch: 80%; letter-spacing: -0.035em; line-height: 0.95; color: {K}">Websites at half price,</div>
      <div style="font: italic 400 76px {SERIF}; line-height: 1; color: {R}">this December only.</div>''')
    b += ab(0, 1222, f'<div style="width: 1080px; height: 128px; background: {K}; box-sizing: border-box; padding: 0 64px; display: flex; align-items: center; justify-content: space-between">{contact(C, "rgba(255,246,220,0.55)", Y, K, 40)}<div style="font: 700 15px {MONO}; letter-spacing: 0.2em; color: {Y}; text-align: right; line-height: 1.6">FROM<br>UGX 350K</div></div>')
    b += grain(0.14, 'multiply')
    write('DecNight', 'December — 50', page(Y, b))

def d3():
    b = sunglow(150, 760, 560, 0.55)
    b += ab(-30, 520, f'<div style="font: 900 470px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.05em; line-height: 0.8; color: transparent; -webkit-text-stroke: 1.5px rgba(255,246,220,0.16)">2027</div>')
    b += topbar(C, O, 'New year · New website', O)
    b += ab(64, 140, f'''<div style="font: 900 172px Archivo, sans-serif; font-stretch: 72%; letter-spacing: -0.045em; line-height: 0.84; color: {C}; text-transform: uppercase">Start 2027</div>
      <div style="margin-top: 2px; font: italic 400 160px {SERIF}; letter-spacing: -0.02em; line-height: 0.9; color: {O}">already online.</div>''')
    b += ab(10, 500, img('D3', 1060, 'Laptop and phone showing the StruCal app'))
    b += ab(64, 1112, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: flex-end">{price("700,000", "350,000", C, "rgba(255,246,220,0.55)", strike=O, ns=92, lab="December price from")}{contact(C, "rgba(255,246,220,0.55)", O, K, 38)}</div>')
    b += grain(0.18)
    write('DecFestive', 'December — Start 2027 already online', page('#0b0805', b))

def d4():
    star = lambda x, y, s, o: ab(x, y, f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 20 20"><path d="M10 0C10.6 6.5 13.5 9.4 20 10 13.5 10.6 10.6 13.5 10 20 9.4 13.5 6.5 10.6 0 10 6.5 9.4 9.4 6.5 10 0z" fill="#ffe7a8"/></svg>', f'; opacity: {o}')
    b = f'<div style="position: absolute; left: 140px; top: 520px; width: 800px; height: 600px; border-radius: 50%; background: radial-gradient(ellipse, rgba(255,214,140,0.45), rgba(255,214,140,0) 65%)"></div>'
    b += ''.join(star(*a) for a in [(900, 170, 46, 0.95), (968, 260, 20, 0.7), (850, 300, 14, 0.6), (120, 600, 24, 0.7), (960, 560, 30, 0.8), (70, 470, 14, 0.5)])
    b += topbar(C, Y, 'The December gift', '#ffe7a8')
    b += ab(64, 150, f'''<div style="font: italic 400 112px {SERIF}; line-height: 0.95; color: {C}">The gift your</div>
      <div style="font: 900 196px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.045em; line-height: 0.82; color: #ffe7a8; text-transform: uppercase">Business</div>
      <div style="font: italic 400 112px {SERIF}; line-height: 0.95; color: {C}">deserves.</div>''')
    b += ab(60, 560, img('D4', 960, 'Gold laptop and phone showing websites built by Atom Dive'))
    b += ab(64, 1112, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: flex-end">{price("700,000", "350,000", C, "rgba(255,246,220,0.65)", strike="#ffe7a8", ns=92, lab="A website from")}{contact(C, "rgba(255,246,220,0.65)", "#ffe7a8", "#7a0000", 38)}</div>')
    b += grain(0.16)
    write('DecTag', 'December — The gift your business deserves', page('radial-gradient(110% 80% at 50% 45%, #c00000 0%, #7a0000 75%)', b))

# ================= PACKAGES =================
PK = [('Starter', '700,000', '350,000', ['Up to 5 pages', 'WhatsApp chat button', 'Contact form & socials']),
      ('Business', '1,200,000', '600,000', ['Up to 10 pages', 'Google Maps & gallery', 'Blog you can update']),
      ('Online Shop', '2,000,000', '1,000,000', ['Products & prices', 'Orders to WhatsApp', 'Priority support'])]

def p1():
    b = sunglow(540, 560, 560, 0.6) + rings(540, 560, [260, 380], C, 0.07)
    b += topbar(C, Y, 'Website packages · December', Y)
    b += ab(64, 130, f'<div style="font: 900 150px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.045em; line-height: 0.84; color: {C}; text-transform: uppercase">Three ways</div><div style="font: italic 400 112px {SERIF}; line-height: 0.95; color: {Y}">to go online.</div>')
    b += ab(250, 360, img('P1', 600, 'Laptop and phone showing apps built by Atom Dive'))
    cols = ''
    for i, (n, o, p, f) in enumerate(PK):
        hot = i == 1
        nc = Y if hot else C
        feats = ''.join(f'<div style="padding: 9px 0; border-top: 1px solid rgba(255,246,220,0.14); font-size: 19px; color: rgba(255,246,220,0.8)">{x}</div>' for x in f)
        cols += f'''<div style="padding: 26px 26px 18px; {'background: rgba(252,220,4,0.08); border: 1px solid rgba(252,220,4,0.5);' if hot else 'border: 1px solid rgba(255,246,220,0.12);'} border-radius: 6px">
          <div style="display: flex; justify-content: space-between">{label(f'0{i+1} · {n}', nc, 14, '0.16em')}{label('Best value', Y, 12) if hot else ''}</div>
          <div style="margin-top: 16px; font: 600 21px Archivo, sans-serif; color: rgba(255,246,220,0.45); text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">{o}</div>
          <div style="font: 900 66px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.04em; line-height: 0.95; color: {nc}">{p}</div>
          {label('UGX', 'rgba(255,246,220,0.5)', 13)}
          <div style="margin-top: 14px">{feats}</div></div>'''
    b += ab(64, 830, f'<div style="width: 952px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">{cols}</div>')
    b += ab(64, 1206, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{contact(C, "rgba(255,246,220,0.55)", Y, K, 38)}<div style="font: italic 400 30px {SERIF}; color: rgba(255,246,220,0.7); text-align: right; line-height: 1.15">Free domain &amp; hosting<br>for the first year</div></div>')
    b += grain(0.16)
    write('PkCards', 'Packages — Three ways to go online', page('#0d0904', b))

def p2():
    INK = '#2a1d0a'
    b = '<div style="position: absolute; inset: 34px; border: 1px solid rgba(42,29,10,0.5)"></div><div style="position: absolute; inset: 42px; border: 1px solid rgba(42,29,10,0.25)"></div>'
    b += ab(0, 92, f'''<div style="width: 1080px; text-align: center">{label('Atom Dive · Kampala', INK, 14, '0.3em')}
      <div style="margin-top: 18px; font: italic 400 132px {SERIF}; line-height: 0.9; color: {INK}">The Website Menu</div>
      <div style="margin-top: 18px; display: flex; justify-content: center; align-items: center; gap: 16px">{hr(R, 0.6).replace('height: 1px', 'width: 60px; height: 1px')}{label('December · everything half price', R, 14, '0.26em')}{hr(R, 0.6).replace('height: 1px', 'width: 60px; height: 1px')}</div></div>''')
    b += ab(270, 340, img('P2', 540, 'Laptop showing a website built by Atom Dive'))
    items = ''
    for n, o, p, f in PK:
        items += f'''<div style="padding: 16px 0">
          <div style="display: flex; align-items: baseline; gap: 14px">
            <div style="font: 400 48px {SERIF}; color: {INK}; white-space: nowrap">{n}</div>
            <div style="flex: 1; border-bottom: 2px dotted rgba(42,29,10,0.35); transform: translateY(-10px)"></div>
            <div style="font: 500 20px Archivo, sans-serif; color: rgba(42,29,10,0.45); text-decoration: line-through; text-decoration-color: {R}">{o}</div>
            <div style="font: 900 46px Archivo, sans-serif; font-stretch: 80%; letter-spacing: -0.03em; color: {INK}; white-space: nowrap">{p}</div>
          </div>
          <div style="margin-top: 2px; font: italic 400 24px {SERIF}; color: rgba(42,29,10,0.62)">{' · '.join(f)}</div></div>'''
    b += ab(120, 780, f'<div style="width: 840px">{items}<div style="margin-top: 2px; text-align: right">{label("Prices in UGX · free domain & hosting for year one", "rgba(42,29,10,0.55)", 12, "0.18em")}</div></div>')
    b += ab(0, 1210, f'<div style="width: 1080px; display: flex; justify-content: center">{contact(INK, "rgba(42,29,10,0.55)", INK, "#f4ecd8", 40)}</div>')
    b += grain(0.22, 'multiply')
    write('PkList', 'Packages — The Website Menu', page('radial-gradient(120% 90% at 50% 40%, #faf3e2 0%, #ecdfc2 100%)', b))

def p3():
    b = f'<div style="position: absolute; right: -80px; top: 150px; width: 700px; height: 1000px; border-radius: 50%; background: radial-gradient(ellipse, rgba(255,122,69,0.45), rgba(255,122,69,0) 65%)"></div>'
    b += ab(560, 120, img('P3', 560, 'Phone showing the CV-Certify app built by Atom Dive', '; filter: drop-shadow(-30px 50px 50px rgba(120,60,0,0.35))'))
    b += topbar(K, R, '', K)
    b += ab(64, 150, f'''{label('December pricing', R, 15)}
      <div style="margin-top: 14px; font: 900 240px Archivo, sans-serif; font-stretch: 64%; letter-spacing: -0.05em; line-height: 0.8; color: {K}; text-transform: uppercase">Half<br>price<span style="color: {R}">.</span></div>
      <div style="margin-top: 14px; font: italic 400 64px {SERIF}; line-height: 1; color: {K}">Same obsessive detail.</div>''')
    rows = ''
    for i, (n, o, p, f) in enumerate(PK):
        rows += f'''<div style="padding: 16px 0; border-top: 2px solid {K}; display: flex; justify-content: space-between; align-items: flex-end">
          <div><div style="font: 800 30px Archivo, sans-serif; letter-spacing: -0.02em; color: {K}">{n}</div><div style="margin-top: 2px; font-size: 17px; color: rgba(20,13,0,0.65)">{f[0]} · {f[1]}</div></div>
          <div style="text-align: right"><div style="font: 600 18px Archivo, sans-serif; color: rgba(20,13,0,0.5); text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">{o}</div><div style="font: 900 52px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.035em; line-height: 0.95; color: {K}">{p}</div></div></div>'''
    b += ab(64, 760, f'<div style="width: 540px">{rows}{label("Prices in UGX", "rgba(20,13,0,0.55)", 12)}</div>')
    b += ab(0, 1222, f'<div style="width: 1080px; height: 128px; background: {K}; box-sizing: border-box; padding: 0 64px; display: flex; align-items: center">{contact(C, "rgba(255,246,220,0.55)", Y, K, 40)}</div>')
    b += grain(0.14, 'multiply')
    write('PkRows', 'Packages — Half price', page(Y, b))

def p4():
    b = sunglow(540, 330, 700, 0.9) + rings(540, 330, [240, 360, 500, 660], C, 0.09)
    b += topbar(C, Y, 'Choose your website', Y)
    b += ab(0, 150, f'''<div style="width: 1080px; text-align: center"><div style="font: italic 400 120px {SERIF}; line-height: 0.9; color: {C}">Pick your</div>
      <div style="font: 900 220px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.82; color: {C}; text-transform: uppercase">Website<span style="color: {Y}">.</span></div></div>''')
    cards = ''
    for i, (n, o, p, f) in enumerate(PK):
        hot = i == 1
        cards += f'''<div style="position: relative; padding: 26px 34px; border-radius: 22px; background: {'rgba(252,220,4,0.16)' if hot else 'rgba(255,246,220,0.07)'}; border: 1px solid {'rgba(252,220,4,0.6)' if hot else 'rgba(255,246,220,0.18)'}; backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px); display: grid; grid-template-columns: 70px 1fr auto; gap: 16px; align-items: center; box-shadow: inset 0 1px 0 rgba(255,255,255,0.12)">
          <div style="font: italic 400 64px {SERIF}; color: {Y if hot else 'rgba(255,246,220,0.55)'}; line-height: 1">{i+1}</div>
          <div><div style="display: flex; gap: 12px; align-items: center"><span style="font: 800 34px Archivo, sans-serif; letter-spacing: -0.02em; color: {C}">{n}</span>{f'<span style="font: 700 12px {MONO}; letter-spacing: 0.16em; color: {K}; background: {Y}; padding: 5px 8px; border-radius: 4px">BEST VALUE</span>' if hot else ''}</div>
            <div style="margin-top: 4px; font-size: 18px; color: rgba(255,246,220,0.7)">{' · '.join(f)}</div></div>
          <div style="text-align: right"><div style="font: 600 19px Archivo, sans-serif; color: rgba(255,246,220,0.45); text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">UGX {o}</div>
            <div style="font: 900 58px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.035em; line-height: 0.95; color: {Y if hot else C}">{p}</div></div></div>'''
    b += ab(64, 560, f'<div style="width: 952px; display: flex; flex-direction: column; gap: 16px">{cards}</div>')
    b += ab(64, 1060, f'<div style="width: 952px">{hr(C, 0.2)}<div style="margin-top: 24px; display: flex; justify-content: space-between; align-items: center">{contact(C, "rgba(255,246,220,0.55)", Y, K, 38)}<div style="font: italic 400 30px {SERIF}; color: rgba(255,246,220,0.75); text-align: right; line-height: 1.15">Every package:<br>free domain &amp; hosting, year one</div></div></div>')
    b += ab(64, 1250, label('December offer · Prices in UGX · Kampala, Uganda', 'rgba(255,246,220,0.4)', 12))
    b += grain(0.16)
    write('PkTickets', 'Packages — Pick your website', page('#0d0904', b))

# ================= CASE STUDIES =================
CS = [
 ('ProjPharm', 'C1', 'restaurant', 'Fully booked, every night.', ['Menu & prices online', 'Table bookings on WhatsApp', 'Found on Google Maps'], 'Restaurants',
  'radial-gradient(110% 80% at 50% 58%, #3a1a0a 0%, #120a05 70%)', '#ff8a4c', C, 'rgba(255,246,220,0.6)', 'rgba(255,122,61,0.42)', True),
 ('ProjCV', 'C2', 'salon', 'Booked solid, all week.', ['Online appointments', 'Services & price list', 'Gallery of your work'], 'Salons & spas',
  'radial-gradient(120% 90% at 50% 45%, #fdf1ec 0%, #f2d3d9 100%)', '#c2417a', '#3b1830', 'rgba(59,24,48,0.6)', None, False),
 ('ProjStru', 'C3', 'school', 'Parents find you first.', ['Admissions & fees page', 'News, events & results', 'Campus photo gallery'], 'Schools',
  'radial-gradient(110% 80% at 50% 55%, #1b3363 0%, #0a1430 75%)', '#ffc531', C, 'rgba(255,246,220,0.6)', 'rgba(255,197,49,0.3)', True),
 ('ProjAudit', 'C4', 'hotel', 'Rooms that book themselves.', ['Rooms, photos & rates', 'Booking requests to WhatsApp', 'Maps, reviews & directions'], 'Hotels & lodges',
  'linear-gradient(180deg, #2a1636 0%, #5c2640 40%, #9a3f3c 66%, #4a1f2e 100%)', '#ffd27a', C, 'rgba(255,246,220,0.7)', 'rgba(255,210,122,0.35)', True),
]
def case(c):
    name, rk, title, tag, feats, num, bg, ac, fg, sub, glow, dark = c
    b = ''
    if glow:
        b += f'<div style="position: absolute; left: 90px; top: 460px; width: 900px; height: 640px; border-radius: 50%; background: radial-gradient(ellipse, {glow}, rgba(0,0,0,0) 65%)"></div>'
    b += topbar(fg, ac, f'Websites for {num}', ac)
    b += ab(64, 140, f'''<div style="font: italic 400 76px {SERIF}; line-height: 1; color: {fg}">Your</div><div style="font: 900 168px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.82; color: {fg}; text-transform: uppercase">{title}<span style="color: {ac}">.</span></div>
      <div style="margin-top: 12px; font: italic 400 58px {SERIF}; line-height: 1; color: {ac}">{tag}</div>''')
    w = 860 if rk == 'C3' else 960
    b += ab((1080 - w)//2, 450, img(rk, w, f'Sample {title} website on a laptop and phone, designed by Atom Dive'))
    fl = ''.join(f'<div style="padding: 8px 0; border-top: 1px solid {sub}; font: 500 19px Archivo, sans-serif; color: {fg}">{x}</div>' for x in feats)
    b += ab(64, 1060, f'''<div style="width: 952px; display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: end">
      <div>{label('What you get', sub, 13)}<div style="margin-top: 10px">{fl}</div></div>
      <div style="text-align: right"><div style="font: italic 400 44px {SERIF}; line-height: 1; color: {fg}">Want one like this?</div>
        <div style="margin-top: 8px; font: 800 26px Archivo, sans-serif; color: {ac}">Websites from UGX 350,000</div></div></div>''')
    b += ab(64, 1232, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{contact(fg, sub, ac, "#120a05" if name=="ProjPharm" else "#0a1430" if name=="ProjStru" else "#2a1636" if name=="ProjAudit" else "#fdf1ec", 34)}{label("Sample design · Atom Dive", sub, 12)}</div>')
    b += grain(0.16 if dark else 0.2, 'overlay' if dark else 'multiply')
    write(name, f'For {num} — Your {title}', page(bg, b))


# ================= LIGHT OVERRIDES (owner: no dark backgrounds) =================
PAPER, SKY, SAND, MINT = '#f6f1e7', '#eaf0f4', '#f4ebdc', '#e9f2ec'
INK = K; SUBK = 'rgba(20,13,0,0.6)'
def sun(x, y, r, col=Y, op=1):
    return f'<div style="position: absolute; left: {x-r}px; top: {y-r}px; width: {2*r}px; height: {2*r}px; border-radius: 50%; background: {col}; opacity: {op}"></div>'

def d1():
    b = sun(560, 790, 330)
    b += topbar(INK, R, 'December · 50% off', R)
    b += ab(64, 140, f"""<div style="font: 900 172px Archivo, sans-serif; font-stretch: 72%; letter-spacing: -0.045em; line-height: 0.84; color: {INK}; text-transform: uppercase">Half price<span style="color: {R}">.</span></div>
      <div style="margin-top: 14px; font: italic 400 120px {SERIF}; line-height: 0.9; color: {R}">Full craft.</div>""")
    b += ab(40, 500, img('D1', 1000, 'Laptop and phone showing a sample hotel website'))
    b += ab(64, 1112, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: flex-end">{price("700,000", "350,000", INK, SUBK, ns=92)}{contact(INK, SUBK, INK, Y, 38)}</div>')
    b += grain(0.2, 'multiply')
    write('DecSplit', 'December — Half price, full craft', page(PAPER, b))

def d3():
    b = ab(-30, 520, f'<div style="font: 900 470px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.05em; line-height: 0.8; color: transparent; -webkit-text-stroke: 2px rgba(20,13,0,0.09)">2027</div>')
    b += topbar(INK, R, 'New year · New website', R)
    b += ab(64, 140, f"""<div style="font: 900 172px Archivo, sans-serif; font-stretch: 72%; letter-spacing: -0.045em; line-height: 0.84; color: {INK}; text-transform: uppercase">Start 2027</div>
      <div style="margin-top: 14px; font: italic 400 120px {SERIF}; line-height: 0.9; color: #e0551f">already online.</div>""")
    b += ab(10, 500, img('D3', 1060, 'Laptop and phone showing a sample school website'))
    b += ab(64, 1112, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: flex-end">{price("700,000", "350,000", INK, SUBK, ns=92, lab="December price from")}{contact(INK, SUBK, "#e0551f", "#fff", 38)}</div>')
    b += grain(0.2, 'multiply')
    write('DecFestive', 'December — Start 2027 already online', page(SKY, b))

def d4():
    GOLD = '#b8862b'
    star = lambda x, y, sz, o: ab(x, y, f'<svg aria-hidden="true" width="{sz}" height="{sz}" viewBox="0 0 20 20"><path d="M10 0C10.6 6.5 13.5 9.4 20 10 13.5 10.6 10.6 13.5 10 20 9.4 13.5 6.5 10.6 0 10 6.5 9.4 9.4 6.5 10 0z" fill="{GOLD}"/></svg>', f'; opacity: {o}')
    b = ''.join(star(*a) for a in [(900, 170, 46, 0.9), (968, 260, 20, 0.6), (850, 300, 14, 0.5), (960, 560, 30, 0.7)])
    b += topbar(INK, R, 'The December gift', R)
    b += ab(64, 150, f"""<div style="font: italic 400 112px {SERIF}; line-height: 0.95; color: {INK}">The gift your</div>
      <div style="font: 900 196px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.045em; line-height: 0.82; color: {R}; text-transform: uppercase">Business</div>
      <div style="font: italic 400 112px {SERIF}; line-height: 0.95; color: {INK}">deserves.</div>""")
    b += ab(60, 560, img('D4', 960, 'Gold laptop and phone showing a sample restaurant website'))
    b += ab(64, 1112, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: flex-end">{price("700,000", "350,000", INK, SUBK, ns=92, lab="A website from")}{contact(INK, SUBK, R, "#fff", 38)}</div>')
    b += grain(0.2, 'multiply')
    write('DecTag', 'December — The gift your business deserves', page('#fbf1ea', b))

def p1():
    b = sun(540, 560, 250)
    b += topbar(INK, R, 'Website packages · December', R)
    b += ab(64, 130, f'<div style="font: 900 150px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.045em; line-height: 0.84; color: {INK}; text-transform: uppercase">Three ways</div><div style="font: italic 400 112px {SERIF}; line-height: 0.95; color: {R}">to go online.</div>')
    b += ab(250, 360, img('P1', 600, 'Laptop and phone showing a sample shop website'))
    cols = ''
    for i, (n, o, p, f) in enumerate(PK):
        hot = i == 1
        feats = ''.join(f'<div style="padding: 9px 0; border-top: 1px solid rgba(20,13,0,0.12); font-size: 19px; color: {INK}">{x}</div>' for x in f)
        cols += f"""<div style="padding: 26px 26px 18px; border-radius: 10px; {'background: ' + Y + ';' if hot else 'background: #fff; box-shadow: 0 10px 30px rgba(60,40,10,0.08);'}">
          <div style="display: flex; justify-content: space-between">{label(f'0{i+1} · {n}', INK, 14, '0.16em')}{label('Best value', R, 12) if hot else ''}</div>
          <div style="margin-top: 16px; font: 600 21px Archivo, sans-serif; color: {SUBK}; text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">{o}</div>
          <div style="font: 900 66px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.04em; line-height: 0.95; color: {INK}">{p}</div>
          {label('UGX', SUBK, 13)}
          <div style="margin-top: 14px">{feats}</div></div>"""
    b += ab(64, 830, f'<div style="width: 952px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">{cols}</div>')
    b += ab(64, 1206, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{contact(INK, SUBK, INK, Y, 38)}<div style="font: italic 400 30px {SERIF}; color: {SUBK}; text-align: right; line-height: 1.15">Free domain &amp; hosting<br>for the first year</div></div>')
    b += grain(0.2, 'multiply')
    write('PkCards', 'Packages — Three ways to go online', page(PAPER, b))

def p4():
    b = sun(540, 330, 300, Y, 1)
    b += topbar(INK, R, 'Choose your website', R)
    b += ab(0, 150, f"""<div style="width: 1080px; text-align: center"><div style="font: italic 400 120px {SERIF}; line-height: 0.9; color: {INK}">Pick your</div>
      <div style="font: 900 220px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.82; color: {INK}; text-transform: uppercase">Website<span style="color: {R}">.</span></div></div>""")
    cards = ''
    for i, (n, o, p, f) in enumerate(PK):
        hot = i == 1
        cards += f"""<div style="padding: 26px 34px; border-radius: 18px; background: {INK if hot else '#fff'}; {'' if hot else 'box-shadow: 0 10px 30px rgba(30,40,60,0.08);'} display: grid; grid-template-columns: 70px 1fr auto; gap: 16px; align-items: center">
          <div style="font: 900 60px Archivo, sans-serif; font-stretch: 70%; color: {Y if hot else 'rgba(20,13,0,0.3)'}; line-height: 1">{i+1}</div>
          <div><div style="display: flex; gap: 12px; align-items: center"><span style="font: 800 34px Archivo, sans-serif; letter-spacing: -0.02em; color: {C if hot else INK}">{n}</span>{f'<span style="font: 700 12px {MONO}; letter-spacing: 0.16em; color: {K}; background: {Y}; padding: 5px 8px; border-radius: 4px">BEST VALUE</span>' if hot else ''}</div>
            <div style="margin-top: 4px; font-size: 18px; color: {'rgba(255,246,220,0.7)' if hot else SUBK}">{' · '.join(f)}</div></div>
          <div style="text-align: right"><div style="font: 600 19px Archivo, sans-serif; color: {'rgba(255,246,220,0.5)' if hot else SUBK}; text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">UGX {o}</div>
            <div style="font: 900 58px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.035em; line-height: 0.95; color: {Y if hot else INK}">{p}</div></div></div>"""
    b += ab(64, 560, f'<div style="width: 952px; display: flex; flex-direction: column; gap: 16px">{cards}</div>')
    b += ab(64, 1060, f'<div style="width: 952px">{hr(INK, 0.2)}<div style="margin-top: 24px; display: flex; justify-content: space-between; align-items: center">{contact(INK, SUBK, INK, Y, 38)}<div style="font: italic 400 30px {SERIF}; color: {SUBK}; text-align: right; line-height: 1.15">Every package:<br>free domain &amp; hosting, year one</div></div></div>')
    b += ab(64, 1250, label('December offer · Prices in UGX · Kampala, Uganda', 'rgba(20,13,0,0.45)', 12))
    b += grain(0.2, 'multiply')
    write('PkTickets', 'Packages — Pick your website', page(SKY, b))

CS = [
 ('ProjPharm', 'C1', 'restaurant', 'Fully booked, every night.', ['Menu & prices online', 'Table bookings on WhatsApp', 'Found on Google Maps'], 'Restaurants', '#f8ebe0', '#d4541c', '#2a1208', 'rgba(42,18,8,0.6)', '#fff', False),
 ('ProjCV', 'C2', 'salon', 'Booked solid, all week.', ['Online appointments', 'Services & price list', 'Gallery of your work'], 'Salons & spas', '#fbeeea', '#c2417a', '#3b1830', 'rgba(59,24,48,0.6)', '#fff', False),
 ('ProjStru', 'C3', 'school', 'Parents find you first.', ['Admissions & fees page', 'News, events & results', 'Campus photo gallery'], 'Schools', '#e8eff8', '#1f4fb8', '#0f1f3d', 'rgba(15,31,61,0.6)', '#fff', False),
 ('ProjAudit', 'C4', 'hotel', 'Rooms that book themselves.', ['Rooms, photos & rates', 'Booking requests to WhatsApp', 'Maps, reviews & directions'], 'Hotels & lodges', '#f3ece1', '#b5532f', '#2a1636', 'rgba(42,22,54,0.6)', '#fff', False),
]
def case(c):
    name, rk, title, tag, feats, num, bg, ac, fg, sub, ifg, _ = c
    b = sun(540, 760, 280, ac, 0.12)
    b += topbar(fg, ac, f'Websites for {num}', ac)
    b += ab(64, 140, f"""<div style="font: italic 400 76px {SERIF}; line-height: 1; color: {fg}">Your</div><div style="font: 900 168px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.82; color: {fg}; text-transform: uppercase">{title}<span style="color: {ac}">.</span></div>
      <div style="margin-top: 14px; font: italic 400 58px {SERIF}; line-height: 1; color: {ac}">{tag}</div>""")
    w = 860 if rk == 'C3' else 960
    b += ab((1080 - w)//2, 460, img(rk, w, f'Sample {title} website on a laptop and phone, designed by Atom Dive'))
    fl = ''.join(f'<div style="padding: 8px 0; border-top: 1px solid {sub}; font: 500 19px Archivo, sans-serif; color: {fg}">{x}</div>' for x in feats)
    b += ab(64, 1060, f"""<div style="width: 952px; display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: end">
      <div>{label('What you get', sub, 13)}<div style="margin-top: 10px">{fl}</div></div>
      <div style="text-align: right"><div style="font: italic 400 44px {SERIF}; line-height: 1; color: {fg}">Want one like this?</div>
        <div style="margin-top: 8px; font: 800 26px Archivo, sans-serif; color: {ac}">Websites from UGX 350,000</div></div></div>""")
    b += ab(64, 1232, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{contact(fg, sub, ac, ifg, 34)}{label("Sample design · Atom Dive", sub, 12)}</div>')
    b += grain(0.2, 'multiply')
    write(name, f'For {num} — Your {title}', page(bg, b))

for f in [d1, d2, d3, d4, p1, p2, p3, p4]: f()
for c in CS: case(c)
