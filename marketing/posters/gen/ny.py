# 3 new-year sample posts (no laptop / no client photos). 1080x1350, light.
exec(open('gen/art.py').read().split('# ================= DECEMBER')[0])
def lab(t, c, s=17, ls='0.14em', o=1):
    return f'<div style="font: 800 {s}px Archivo, sans-serif; font-stretch: 112%; letter-spacing: {ls}; color: {c}; opacity: {o}; text-transform: uppercase">{t}</div>'
def hd(t, s=170, c=K):
    return f'<div style="font: 900 {s}px/0.84 Archivo, sans-serif; font-stretch: 66%; text-transform: uppercase; color: {c}">{t}</div>'
def top(date='27 · 12 · 2026'):
    return ab(64, 58, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{logo(K, R)}{lab(date, R)}</div>')
def foot(note='Websites from', y=1190):
    return ab(64, y, f'''<div style="width: 952px; border-top: 3px solid {K}; padding-top: 22px; display: flex; justify-content: space-between; align-items: flex-end">
  <div>{lab(note, K, 14, o=.6)}<div style="display: flex; gap: 14px; align-items: baseline; margin-top: 6px"><span style="position: relative; font: 800 28px Archivo, sans-serif; font-stretch: 80%; color: rgba(20,13,0,.5)">700,000<i style="position: absolute; left: -2px; right: -2px; top: 52%; height: 4px; background: {R}"></i></span>
   <span style="font: 900 68px/1 Archivo, sans-serif; font-stretch: 66%; color: {K}">UGX 350,000</span></div></div>
  <div style="text-align: right">{lab("Call or WhatsApp", K, 14, o=.6)}<div style="font: 900 52px/1 Archivo, sans-serif; font-stretch: 72%; color: {K}; margin-top: 8px">0700 203 841</div>
   <div style="font: 800 24px Archivo, sans-serif; font-stretch: 80%; color: rgba(20,13,0,.6); margin-top: 4px">0784 119 867</div></div></div>''')
CUR = '<svg width="64" height="64" viewBox="0 0 24 24" style="filter: drop-shadow(0 6px 8px rgba(0,0,0,.3))"><path d="M4 2.5v17.2l4.6-4.3 2.9 6.6 3-1.3-2.9-6.5H18z" fill="#111" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>'

# ---------- 1. GOALS NOTE ----------
def item(t, done, last=False):
    box = (f'<span style="flex: none; width: 50px; height: 50px; border: 4px solid {K}; position: relative">'
           + (f'<svg style="position: absolute; left: -6px; top: -14px" width="66" height="62" viewBox="0 0 66 62"><path d="M6 32 L24 50 L60 6" fill="none" stroke="{R}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>' if done else '')
           + '</span>')
    st = 'text-decoration: line-through; text-decoration-thickness: 3px; opacity: .55' if done else ''
    return f'<div style="display: flex; gap: 26px; align-items: center; padding: 20px 0; border-bottom: 2px solid rgba(20,13,0,.18)">{box}<span style="font: 800 46px Archivo, sans-serif; font-stretch: 90%; letter-spacing: -0.02em; color: {K}; {st}">{t}</span></div>'
note = f'''<div style="position: relative; width: 720px; padding: 70px 56px 50px; background: {Y}; box-shadow: 0 30px 50px rgba(20,13,0,.18), 0 4px 0 rgba(0,0,0,.04); transform: rotate(-2.5deg)">
  <div style="position: absolute; left: 270px; top: -26px; width: 180px; height: 52px; background: rgba(255,255,255,.55); transform: rotate(3deg)"></div>
  {lab("My business · 2027 goals", K, 20, o=.7)}
  <div style="margin-top: 18px">{item("Open a second branch", True)}{item("More customers", True)}{item("Post every week", True)}{item("Get a website", False)}</div>
  <div style="position: absolute; left: 106px; bottom: 34px; width: 80px; height: 80px; border-radius: 50%; border: 5px solid {R}; opacity: .5"></div>
  <div style="position: absolute; left: 140px; bottom: 6px">{CUR}</div></div>'''
b = top() + ab(64, 150, hd('One box<br>left to tick<span style="color: '+R+'">.</span>', 160))
b += ab(170, 520, note)
b += foot()
b += grain(0.12, 'multiply')
write('NYGoals', 'New year goals note', page('#e8edf1', b))

# ---------- 2. SEARCH ----------
def res(name, kind, dashed=False):
    if dashed:
        return f'''<div style="border: 4px dashed {R}; border-radius: 22px; height: 150px; display: flex; align-items: center; justify-content: center; gap: 16px; background: rgba(217,0,0,.04)">
          <span style="font: 900 50px Archivo, sans-serif; font-stretch: 70%; text-transform: uppercase; color: {R}">Your business?</span></div>'''
    btn = lambda t: f'<span style="padding: 8px 16px; border-radius: 999px; border: 2px solid #d6d6d2; font: 700 17px Archivo, sans-serif; color: {K}">{t}</span>'
    return f'''<div style="background: #fff; border-radius: 22px; padding: 22px 24px; box-shadow: 0 2px 0 rgba(0,0,0,.04)">
      <div style="display: flex; gap: 18px; align-items: center"><span style="width: 70px; height: 70px; border-radius: 16px; background: {kind}"></span>
       <div><div style="font: 800 28px Archivo, sans-serif; letter-spacing: -0.02em; color: {K}">{name}</div><div style="font: 600 18px Archivo, sans-serif; color: #5c5c5c; margin-top: 4px">Hair salon · Kampala · Open now</div></div></div>
      <div style="display: flex; gap: 10px; margin-top: 16px">{btn("Website")}{btn("Directions")}{btn("WhatsApp")}</div></div>'''
phone = f'''<div style="width: 560px; height: 900px; border-radius: 70px; background: #111; padding: 16px; box-shadow: 0 40px 70px rgba(20,13,0,.25)">
  <div style="width: 100%; height: 100%; border-radius: 56px; background: #f0f0ed; overflow: hidden; padding: 60px 26px 0; box-sizing: border-box">
   <div style="height: 76px; border-radius: 38px; background: #fff; display: flex; align-items: center; gap: 16px; padding: 0 26px; box-shadow: 0 6px 16px rgba(0,0,0,.08)">
    <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{K}" stroke-width="2.6"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>
    <span style="font: 700 28px Archivo, sans-serif; color: {K}">salon near me</span><span style="width: 3px; height: 34px; background: {R}"></span></div>
   <div style="margin-top: 26px; display: flex; flex-direction: column; gap: 16px">{res("Glow Hair Studio", "linear-gradient(135deg,#f6b26b,#e06666)")}{res("Nakato Beauty Lounge", "linear-gradient(135deg,#8ecae6,#219ebc)")}{res("", "", True)}{res("Bella Braids & Nails", "linear-gradient(135deg,#b5e48c,#52b69a)")}</div>
  </div></div>'''
b = top() + ab(64, 150, hd('When they<br>search, are<br>you there<span style="color: '+R+'">?</span>', 120))
b += ab(580, 478, f'<div style="transform: rotate(4deg) scale(.73); transform-origin: 0 0">{phone}</div>')
b += ab(64, 560, f'<div style="width: 440px; font: 700 36px/1.2 Archivo, sans-serif; letter-spacing: -0.02em; color: {K}">In 2027, customers search before they buy. If you are not there, your competitor <span style="background: {Y}; padding: 0 6px">gets the call.</span></div>')
b += foot(y=1190)
b += grain(0.12, 'multiply')
write('NYSearch', 'When they search, are you there', page('#f3f2ee', b))

# ---------- 3. RECEIPT ----------
def row(a, v, bold=False, col=K):
    w = 900 if bold else 600
    return f'<div style="display: flex; justify-content: space-between; font: {w} {34 if bold else 27}px Archivo, sans-serif; letter-spacing: -0.01em; color: {col}; padding: 9px 0; font-variant-numeric: tabular-nums"><span>{a}</span><span>{v}</span></div>'
zig = "radial-gradient(circle at 12px 0, transparent 12px, #fff 13px)"
receipt = f'''<div style="position: relative; width: 600px; transform: rotate(3deg); filter: drop-shadow(0 30px 40px rgba(20,13,0,.22))">
  <div style="height: 14px; background: {zig}; background-size: 24px 14px; transform: rotate(180deg)"></div>
  <div style="background: #fff; padding: 30px 46px 26px">
   <div style="text-align: center">{logo(K, R, 34)}<div style="margin-top: 10px">{lab("New year deal · Kampala", K, 15, o=.6)}</div></div>
   <div style="border-top: 3px dashed rgba(20,13,0,.35); margin: 24px 0 10px"></div>
   {row("Website design", "✓")}{row("Works on every phone", "✓")}{row("WhatsApp button", "✓")}{row("Google Maps location", "✓")}{row("Your prices online", "✓")}
   <div style="border-top: 3px dashed rgba(20,13,0,.35); margin: 14px 0 6px"></div>
   {row("Subtotal", "700,000")}{row("New year discount", "−350,000", col=R)}
   <div style="border-top: 4px solid {K}; margin: 10px 0 4px"></div>
   {row("TOTAL (UGX)", "350,000", True)}
   <div style="margin-top: 26px; height: 70px; background: repeating-linear-gradient(90deg, {K} 0 3px, transparent 3px 7px, {K} 7px 12px, transparent 12px 14px, {K} 14px 15px, transparent 15px 20px)"></div>
   <div style="text-align: center; margin-top: 14px">{lab("See you online in 2027", K, 15, o=.7)}</div>
  </div>
  <div style="height: 14px; background: {zig}; background-size: 24px 14px"></div></div>'''
b = top() + ab(64, 150, hd('Your 2027<br>starter pack<span style="color: '+R+'">.</span>', 132))
b += ab(450, 420, f'<div style="transform: scale(.9); transform-origin: 0 0">{receipt}</div>')
b += ab(64, 470, f'<div style="width: 360px; font: 700 36px/1.2 Archivo, sans-serif; letter-spacing: -0.02em; color: {K}">Everything your business needs to be found online. Half price this week.</div>')
b += ab(64, 1190, f'''<div style="width: 952px; border-top: 3px solid {K}; padding-top: 22px; display: flex; justify-content: space-between; align-items: center">
  {lab("Call or WhatsApp", K, 18, o=.7)}<div style="font: 900 64px/1 Archivo, sans-serif; font-stretch: 72%; color: {K}">0700 203 841 <span style="opacity: .45; font-size: 40px">/ 0784 119 867</span></div></div>''')
b += grain(0.12, 'multiply')
stamp = f'''<div style="width: 270px; height: 270px; border-radius: 50%; border: 8px solid {R}; display: flex; flex-direction: column; align-items: center; justify-content: center; transform: rotate(-12deg); color: {R}; box-shadow: inset 0 0 0 6px {Y}, inset 0 0 0 10px {R}">
  <div style="font: 900 96px/0.85 Archivo, sans-serif; font-stretch: 66%">50%</div><div style="font: 900 40px/1 Archivo, sans-serif; font-stretch: 70%; letter-spacing: .04em">OFF</div>
  <div style="font: 800 15px Archivo, sans-serif; letter-spacing: .16em; margin-top: 8px">THIS WEEK ONLY</div></div>'''
b += ab(90, 760, stamp)
write('NYReceipt', 'Your 2027 starter pack', page(Y, b))
print('ok')
