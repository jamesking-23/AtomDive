import subprocess, json
src = open('gen/art.py').read()
exec(src[:src.index('# ================= DECEMBER')])   # shared helpers: Y R K C O MONO SERIF grain ab label topbar contact wa_icon sunglow rings hr
BX = json.load(open('gen/blobsX.json'))
def imgX(k, w, alt, extra=''):
    return f'<img src="/_blob/{BX[k]}" alt="{alt}" style="display: block; width: {w}px; height: auto{extra}">'
def pageQ(bg, body):
    return f'<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: {bg}; font-family: Archivo, sans-serif">\n{body}\n</div>'
def writeQ(name, title, html):
    out = defont(subprocess.run(['gen/wrapQ.sh', title], input=html, capture_output=True, text=True).stdout)
    open(f'project/{name}.dc.html', 'w').write(out)
def tick(col, bg, s=20):
    return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 20 20" style="flex: none"><circle cx="10" cy="10" r="10" fill="{bg}"/><path d="M5.5 10.4l3 3 6-6.4" fill="none" stroke="{col}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def topbarQ(c, a, right, rc=None):
    return ab(56, 50, f'<div style="width: 968px; display: flex; justify-content: space-between; align-items: center">{logo(c, a, 28)}{label(right, rc or c, 14)}</div>')

PKF = [('Starter', '700,000', '350,000', ['Up to 5 pages', 'Works on every phone', 'Contact form', 'WhatsApp chat button', 'Basic Google SEO']),
       ('Business', '1,200,000', '600,000', ['Up to 10 pages', 'Everything in Starter', 'Google Maps location', 'Photo gallery', 'Blog you can update']),
       ('Online Shop', '2,000,000', '1,000,000', ['Products & prices', 'Orders to WhatsApp', 'Everything in Business', 'Advanced Google SEO', 'Priority support'])]

def cards(theme, top=330):
    """theme: dict side_bg, side_fg, side_sub, side_line, mid_bg, mid_fg, mid_sub, mid_line, mid_acc, tick_side, tick_mid, strike, ribbon_bg, ribbon_fg"""
    T = theme; out = ''
    for i, (n, o, p, f) in enumerate(PKF):
        mid = i == 1
        bg, fg, sub, line = (T['mid_bg'], T['mid_fg'], T['mid_sub'], T['mid_line']) if mid else (T['side_bg'], T['side_fg'], T['side_sub'], T['side_line'])
        tk = T['tick_mid'] if mid else T['tick_side']
        feats = ''.join(f'<div style="display: flex; gap: 10px; align-items: center; padding: 11px 0; border-top: 1px solid {line}; font: 500 19px Archivo, sans-serif; color: {fg}">{tick(*tk)}{x}</div>' for x in f)
        y = top - 26 if mid else top
        h = 536 if mid else 484
        rib = f'<div style="position: absolute; left: 50%; top: -15px; transform: translateX(-50%); white-space: nowrap; font: 700 12px {MONO}; letter-spacing: 0.18em; padding: 7px 12px; border-radius: 999px; background: {T["ribbon_bg"]}; color: {T["ribbon_fg"]}">MOST POPULAR</div>' if mid else ''
        shadow = 'box-shadow: 0 30px 60px rgba(0,0,0,0.28);' if mid else T.get('side_shadow', '')
        out += ab(56 + i*(312+16), y, f'''<div style="position: relative; width: 312px; height: {h}px; box-sizing: border-box; padding: 30px 24px 22px; border-radius: 22px; background: {bg}; {T.get('side_border','') if not mid else ''} {shadow} display: flex; flex-direction: column">{rib}
          <div style="font: 700 13px {MONO}; letter-spacing: 0.18em; color: {T['mid_acc'] if mid else sub}">0{i+1}</div>
          <div style="margin-top: 6px; font: 800 34px Archivo, sans-serif; letter-spacing: -0.025em; color: {fg}">{n}</div>
          <div style="margin-top: 14px">{feats}</div>
          <div style="margin-top: auto">
            <div style="font: 600 19px Archivo, sans-serif; color: {sub}; text-decoration: line-through; text-decoration-color: {T['strike']}; text-decoration-thickness: 2px">UGX {o}</div>
            <div style="display: flex; align-items: baseline; gap: 8px"><span style="font: 700 15px {MONO}; color: {sub}">UGX</span><span style="font: 900 {58 if len(p) < 9 else 50}px Archivo, sans-serif; font-stretch: 72%; letter-spacing: -0.04em; line-height: 1; color: {T['mid_acc'] if mid else fg}">{p}</span></div>
          </div></div>''')
    return out

def footQ(c, sub, ibg, ifg, note, nc):
    return ab(56, 978, f'<div style="width: 968px; display: flex; justify-content: space-between; align-items: center">{contact(c, sub, ibg, ifg, 32)}<div style="font: italic 400 26px {SERIF}; color: {nc}; text-align: right; line-height: 1.1">{note}</div></div>')

def q1():
    INK = '#22180a'
    b = ab(56, 50, f'<div style="width: 968px; display: flex; justify-content: space-between; align-items: center">{logo(INK, R, 28)}{label("December prices · 50% off", R, 14)}</div>')
    b += ab(56, 112, f'''<div style="font: 900 128px Archivo, sans-serif; font-stretch: 68%; letter-spacing: -0.045em; line-height: 0.86; color: {INK}; text-transform: uppercase">Website packages</div>
      <div style="margin-top: 10px; font: italic 400 58px {SERIF}; color: {R}">built to bring you customers.</div>''')
    b += cards(dict(side_bg='#ffffff', side_fg=INK, side_sub='rgba(34,24,10,0.55)', side_line='rgba(34,24,10,0.1)', side_shadow='box-shadow: 0 14px 30px rgba(60,40,10,0.08);',
                    mid_bg=INK, mid_fg=C, mid_sub='rgba(255,246,220,0.55)', mid_line='rgba(255,246,220,0.12)', mid_acc=Y,
                    tick_side=('#fff', INK), tick_mid=(INK, Y), strike=R, ribbon_bg=Y, ribbon_fg=INK), top=404)
    b += footQ(INK, 'rgba(34,24,10,0.55)', INK, '#f6efe1', 'Free domain &amp; hosting<br>for the first year', 'rgba(34,24,10,0.7)')
    b += grain(0.2, 'multiply')
    writeQ('SqPkCream', 'Square packages — Cream', pageQ('radial-gradient(120% 90% at 50% 30%, #fbf6ea 0%, #efe4cc 100%)', b))

def q2():
    b = sunglow(540, 160, 560, 0.75) + rings(540, 160, [220, 340, 480], C, 0.08)
    b += topbarQ(C, Y, 'Website packages', Y)
    b += ab(0, 104, f'''<div style="width: 1080px; text-align: center"><div style="font: italic 400 70px {SERIF}; line-height: 1; color: {C}">Choose your</div>
      <div style="font: 900 170px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.84; color: {C}; text-transform: uppercase">Package<span style="color: {Y}">.</span></div></div>''')
    b += cards(dict(side_bg='rgba(255,246,220,0.06)', side_fg=C, side_sub='rgba(255,246,220,0.5)', side_line='rgba(255,246,220,0.12)', side_border='border: 1px solid rgba(255,246,220,0.16);',
                    mid_bg=Y, mid_fg=K, mid_sub='rgba(20,13,0,0.55)', mid_line='rgba(20,13,0,0.14)', mid_acc=K,
                    tick_side=(K, Y), tick_mid=(Y, K), strike=R, ribbon_bg=K, ribbon_fg=Y), top=408)
    b += footQ(C, 'rgba(255,246,220,0.55)', Y, K, 'December: everything<br>half price', 'rgba(255,246,220,0.75)')
    b += grain(0.16)
    writeQ('SqPkDark', 'Square packages — Dark', pageQ('#0d0904', b))

def q3():
    b = topbarQ(K, R, 'Prices in UGX', K)
    b += ab(56, 104, f'''<div style="display: flex; align-items: flex-end; gap: 22px"><div style="font: 900 236px Archivo, sans-serif; font-stretch: 62%; letter-spacing: -0.05em; line-height: 0.8; color: {K}">50%</div>
      <div style="padding-bottom: 10px"><div style="font: 900 64px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.03em; line-height: 0.9; color: {K}; text-transform: uppercase">off every<br>website</div>
      <div style="margin-top: 6px; font: italic 400 42px {SERIF}; color: {R}">this December only.</div></div></div>''')
    b += cards(dict(side_bg=K, side_fg=C, side_sub='rgba(255,246,220,0.5)', side_line='rgba(255,246,220,0.12)',
                    mid_bg=R, mid_fg='#fff', mid_sub='rgba(255,255,255,0.65)', mid_line='rgba(255,255,255,0.2)', mid_acc=Y,
                    tick_side=(K, Y), tick_mid=(R, '#fff'), strike=Y, ribbon_bg=K, ribbon_fg=Y), top=408)
    b += footQ(K, 'rgba(20,13,0,0.6)', K, Y, 'Free domain &amp; hosting<br>for the first year', 'rgba(20,13,0,0.75)')
    b += grain(0.14, 'multiply')
    writeQ('SqPkYellow', 'Square packages — 50% off', pageQ(Y, b))

def q4():
    b = f'<div style="position: absolute; right: -120px; top: -160px; width: 700px; height: 600px; border-radius: 50%; background: radial-gradient(ellipse, rgba(255,214,140,0.35), rgba(255,214,140,0) 65%)"></div>'
    b += ab(640, 96, img('P1', 400, 'Laptop and phone showing a sample shop website'), '; z-index: 0')
    b += topbarQ(C, Y, '', C)
    b += ab(56, 110, f'''<div style="font: italic 400 58px {SERIF}; line-height: 1; color: {C}">Pick a package.</div>
      <div style="font: 900 96px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.045em; line-height: 0.86; color: #ffe7a8; text-transform: uppercase">Go online<br>this December</div>''')
    b += cards(dict(side_bg='#fff6dc', side_fg='#3a0a0a', side_sub='rgba(58,10,10,0.55)', side_line='rgba(58,10,10,0.12)',
                    mid_bg=K, mid_fg=C, mid_sub='rgba(255,246,220,0.55)', mid_line='rgba(255,246,220,0.12)', mid_acc='#ffe7a8',
                    tick_side=('#fff6dc', '#a30d0d'), tick_mid=(K, '#ffe7a8'), strike=R, ribbon_bg='#ffe7a8', ribbon_fg='#7a0000'), top=420)
    b += footQ(C, 'rgba(255,246,220,0.6)', '#ffe7a8', '#7a0000', 'Free domain &amp; hosting<br>for the first year', 'rgba(255,246,220,0.8)')
    b += grain(0.16)
    writeQ('SqPkRed', 'Square packages — Go online this December', pageQ('radial-gradient(110% 80% at 50% 40%, #c00000 0%, #7a0000 80%)', b))

# ---------------- DISCOUNT squares ----------------
FEATS = ['Modern design', 'Mobile friendly', 'Fast &amp; secure', 'Easy to update']
def disc(name, title, bg, fg, sub, acc, strike, rk, head, head_size, eyebrow, band_bg, band_fg, band_sub, ibg, ifg, pill_bg, pill_fg, extra='', glow='', dark=True, tick_c=None):
    b = glow
    b += topbarQ(fg, acc, 'Limited offer · December only', acc)
    b += ab(56, 108, f'''{label(eyebrow, acc, 14)}<div style="margin-top: 12px; font: 900 {head_size}px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.84; color: {fg}; text-transform: uppercase">{head}</div>
      <div style="margin-top: 10px; font: italic 400 40px {SERIF}; color: {acc}">Professional website design.</div>''')
    b += ab(430, 312, imgX(rk, 640, 'Desktop, tablet and phone showing sample websites designed by Atom Dive'))
    b += ab(56, 470, f'''<div style="font: 700 18px {MONO}; letter-spacing: 0.14em; color: {sub}">WAS <span style="text-decoration: line-through; text-decoration-color: {strike}; text-decoration-thickness: 2px">UGX 700,000</span></div>
      <div style="display: flex; align-items: baseline; gap: 10px; margin-top: 4px; color: {fg}"><span style="font: 700 20px {MONO}">NOW</span><span style="font: 900 120px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.045em; line-height: 0.9">350,000</span></div>
      <div style="margin-top: 10px; display: inline-block; font: 700 15px {MONO}; letter-spacing: 0.12em; padding: 9px 14px; border-radius: 999px; background: {pill_bg}; color: {pill_fg}">YOU SAVE UGX 350,000</div>''')
    tc = tick_c or (bg if not bg.startswith(('radial', 'linear')) else K, acc)
    fl = ''.join(f'<div style="display: flex; gap: 10px; align-items: center; font: 600 18px Archivo, sans-serif; color: {fg}">{tick(*tc)}{x}</div>' for x in FEATS)
    b += ab(56, 720, f'''<div style="font: 800 26px Archivo, sans-serif; letter-spacing: -0.02em; color: {fg}"><span style="color: {acc}">5-page</span> business website</div>
      <div style="margin-top: 16px; width: 400px; display: grid; grid-template-columns: 1fr 1fr; gap: 14px 18px">{fl}</div>''')
    b += extra
    b += ab(0, 900, f'''<div style="width: 1080px; height: 180px; background: {band_bg}; box-sizing: border-box; padding: 0 56px; display: flex; align-items: center; justify-content: space-between">
      {contact(band_fg, band_sub, ibg, ifg, 34)}
      <div style="text-align: right"><div style="font: italic 400 30px {SERIF}; color: {band_fg}; line-height: 1">Let's get you online.</div>{label('Kampala · Uganda', band_sub, 13)}</div></div>''')
    b += grain(0.16 if dark else 0.2, 'overlay' if dark else 'multiply')
    writeQ(name, title, pageQ(bg, b))

def discounts():
    INK = '#22180a'
    disc('SqDiscCream', 'Square discount — Half price website', 'radial-gradient(120% 90% at 70% 40%, #fbf6ea 0%, #eadcc0 100%)', INK, 'rgba(34,24,10,0.6)', R, R, 'X1',
         'Half price<br>website.', 128, 'December special', INK, C, 'rgba(255,246,220,0.55)', Y, INK, R, '#fff', dark=False, tick_c=('#fbf6ea', R))
    disc('SqDiscDark', 'Square discount — December deal', '#0d0904', C, 'rgba(255,246,220,0.55)', Y, R, 'X2',
         'December<br>deal.', 128, 'Limited time offer', Y, K, 'rgba(20,13,0,0.6)', K, Y, Y, K, glow=sunglow(760, 520, 520, 0.6), tick_c=(K, Y))
    disc('SqDiscYellow', 'Square discount — 50% off', Y, K, 'rgba(20,13,0,0.6)', R, R, 'X3',
         '50% off<br>websites.', 128, 'This December only', K, C, 'rgba(255,246,220,0.55)', Y, K, K, Y, dark=False, tick_c=(Y, K))
    disc('SqDiscRed', 'Square discount — Get online before 2027', 'radial-gradient(110% 80% at 70% 40%, #c00000 0%, #6e0000 85%)', C, 'rgba(255,246,220,0.65)', '#ffe7a8', '#ffe7a8', 'X4',
         'Online<br>before 2027.', 112, 'New year special', '#fff6dc', '#3a0a0a', 'rgba(58,10,10,0.6)', '#a30d0d', '#fff6dc', '#ffe7a8', '#7a0000', tick_c=('#7a0000', '#ffe7a8'))


# ---- light overrides ----
SUBK = 'rgba(20,13,0,0.6)'
def q2():
    b = f'<div style="position: absolute; left: 340px; top: -140px; width: 400px; height: 400px; border-radius: 50%; background: {Y}"></div>'
    b += topbarQ(K, R, 'Website packages', R)
    b += ab(0, 104, f"""<div style="width: 1080px; text-align: center"><div style="font: italic 400 70px {SERIF}; line-height: 1; color: {K}">Choose your</div>
      <div style="font: 900 170px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.05em; line-height: 0.84; color: {K}; text-transform: uppercase">Package<span style="color: {R}">.</span></div></div>""")
    b += cards(dict(side_bg='#ffffff', side_fg=K, side_sub=SUBK, side_line='rgba(20,13,0,0.1)', side_shadow='box-shadow: 0 14px 30px rgba(30,40,60,0.08);',
                    mid_bg=Y, mid_fg=K, mid_sub=SUBK, mid_line='rgba(20,13,0,0.14)', mid_acc=K,
                    tick_side=('#fff', K), tick_mid=(Y, K), strike=R, ribbon_bg=K, ribbon_fg=Y), top=408)
    b += footQ(K, SUBK, K, Y, 'December: everything<br>half price', SUBK)
    b += grain(0.2, 'multiply')
    writeQ('SqPkDark', 'Square packages — Choose your package', pageQ('#eef1f4', b))

def q4():
    b = ab(640, 96, img('P1', 400, 'Laptop and phone showing a sample shop website'))
    b += topbarQ(K, R, '', K)
    b += ab(56, 110, f"""<div style="font: italic 400 58px {SERIF}; line-height: 1; color: {K}">Pick a package.</div>
      <div style="font: 900 96px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.045em; line-height: 0.86; color: {R}; text-transform: uppercase">Go online<br>this December</div>""")
    b += cards(dict(side_bg='#ffffff', side_fg=K, side_sub=SUBK, side_line='rgba(20,13,0,0.1)', side_shadow='box-shadow: 0 14px 30px rgba(120,20,20,0.08);',
                    mid_bg=R, mid_fg='#fff', mid_sub='rgba(255,255,255,0.7)', mid_line='rgba(255,255,255,0.22)', mid_acc='#fff',
                    tick_side=('#fff', R), tick_mid=(R, '#fff'), strike=R, ribbon_bg=K, ribbon_fg=Y), top=420)
    b += footQ(K, SUBK, R, '#fff', 'Free domain &amp; hosting<br>for the first year', SUBK)
    b += grain(0.2, 'multiply')
    writeQ('SqPkRed', 'Square packages — Go online this December', pageQ('#fbefec', b))

def discounts():
    INK = '#22180a'
    disc('SqDiscCream', 'Square discount — Half price website', '#f6f1e7', INK, 'rgba(34,24,10,0.6)', R, R, 'X1',
         'Half price<br>website.', 128, 'December special', INK, C, 'rgba(255,246,220,0.55)', Y, INK, R, '#fff', dark=False, tick_c=('#fbf6ea', R))
    disc('SqDiscDark', 'Square discount — December deal', '#eaf0f4', K, SUBK, R, R, 'X2',
         'December<br>deal.', 128, 'Limited time offer', Y, K, 'rgba(20,13,0,0.6)', K, Y, Y, K, dark=False, tick_c=('#eaf0f4', K),
         glow=f'<div style="position: absolute; left: 600px; top: 250px; width: 520px; height: 520px; border-radius: 50%; background: {Y}"></div>')
    disc('SqDiscYellow', 'Square discount — 50% off', Y, K, 'rgba(20,13,0,0.6)', R, R, 'X3',
         '50% off<br>websites.', 128, 'This December only', K, C, 'rgba(255,246,220,0.55)', Y, K, K, Y, dark=False, tick_c=(Y, K))
    disc('SqDiscRed', 'Square discount — Get online before 2027', '#fbefec', K, SUBK, R, R, 'X4',
         'Online<br>before 2027.', 112, 'New year special', R, '#fff', 'rgba(255,255,255,0.75)', '#fff', R, R, '#fff', dark=False, tick_c=('#fbefec', R))

q1(); q2(); q3(); q4(); discounts()
