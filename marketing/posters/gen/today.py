# 27 Dec 2026 poster: "5 days to 2027". 1080x1350, light.
exec(open('gen/art.py').read().split('# ================= DECEMBER')[0])
BG = '#f3f2ee'; AP = '/_blob/2c400f00ef201808d706266066de6d11'
def lab(t, c, s=17, ls='0.14em'):
    return f'<div style="font: 800 {s}px Archivo, sans-serif; font-stretch: 112%; letter-spacing: {ls}; color: {c}; text-transform: uppercase">{t}</div>'
def chip(t):
    return f'<div style="display: flex; align-items: center; gap: 14px; height: 64px; padding: 0 22px; background: {K}; color: #fff; font: 700 24px Archivo, sans-serif; letter-spacing: -0.01em"><span style="color: {Y}; font-weight: 900">✓</span>{t}</div>'
cal = f'''<div style="position: relative; width: 270px; transform: rotate(5deg)">
  <div style="position: absolute; left: 10px; top: 14px; width: 270px; height: 300px; background: #fff; box-shadow: 0 6px 14px rgba(0,0,0,.08); transform: rotate(-4deg)"></div>
  <div style="position: relative; width: 270px; height: 300px; background: #fff; box-shadow: 0 22px 40px rgba(20,13,0,.16)">
   <div style="height: 76px; background: {R}; color: #fff; display: flex; align-items: center; justify-content: center; font: 900 40px Archivo, sans-serif; font-stretch: 80%; letter-spacing: .08em">JANUARY</div>
   <div style="text-align: center; font: 900 176px/1 Archivo, sans-serif; font-stretch: 70%; color: {K}; margin-top: 8px">1</div>
   <div style="text-align: center; font: 800 26px Archivo, sans-serif; letter-spacing: .2em; color: {K}; opacity: .55">2027</div>
   <div style="position: absolute; left: 50px; top: -14px; width: 16px; height: 34px; border-radius: 8px; background: #2b2b2b"></div>
   <div style="position: absolute; right: 50px; top: -14px; width: 16px; height: 34px; border-radius: 8px; background: #2b2b2b"></div>
  </div></div>'''
b = ''
b += ab(64, 58, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{logo(K, R)}{lab("27 · 12 · 2026", R)}</div>')
b += ab(64, 150, f'<div style="font: 900 222px/0.84 Archivo, sans-serif; font-stretch: 66%; text-transform: uppercase; color: {K}">5 days<br>to 2027<span style="color: {R}">.</span></div>')
b += ab(770, 150, f'<div style="transform: scale(.92); transform-origin: 0 0">{cal}</div>')
b += ab(64, 560, f'<div style="width: 900px; font: 700 40px/1.15 Archivo, sans-serif; letter-spacing: -0.02em; color: {K}">New year, new customers. Start 2027 with your business <span style="background: {Y}; padding: 0 6px">online.</span></div>')
b += ab(20, 690, f'<img src="{AP}" alt="Laptop showing a portfolio website made by Atom Dive" style="display: block; width: 610px; height: auto">')
b += ab(668, 740, '<div style="display: flex; flex-direction: column; gap: 14px">' + ''.join(chip(t) for t in ['Works on every phone', 'WhatsApp button', 'Google Maps location', 'Your prices online']) + '</div>')
b += ab(668, 1052, lab('Every website comes with these', K, 14, '.12em').replace('color: #140d00', 'color: rgba(20,13,0,.6)'))
b += ab(64, 1180, f'''<div style="width: 952px; border-top: 3px solid {K}; padding-top: 24px; display: flex; justify-content: space-between; align-items: flex-end">
  <div><div style="display: flex; gap: 16px; align-items: center"><span style="background: {K}; color: {Y}; padding: 6px 12px; font: 800 16px Archivo, sans-serif; letter-spacing: .14em">DISCOUNT</span>
   <span style="position: relative; font: 800 30px Archivo, sans-serif; font-stretch: 80%; color: rgba(20,13,0,.5)">UGX 700,000<i style="position: absolute; left: -2px; right: -2px; top: 52%; height: 4px; background: {R}"></i></span></div>
   <div style="font: 900 70px/1 Archivo, sans-serif; font-stretch: 66%; color: {K}; margin-top: 6px">UGX 350,000</div></div>
  <div style="text-align: right">{lab("Call or WhatsApp", K, 14).replace('color: #140d00', 'color: rgba(20,13,0,.6)')}
   <div style="font: 900 52px/1 Archivo, sans-serif; font-stretch: 72%; color: {K}; margin-top: 8px">0700 203 841</div>
   <div style="font: 800 24px Archivo, sans-serif; font-stretch: 80%; color: rgba(20,13,0,.6); margin-top: 4px">0784 119 867</div></div></div>''')
b += grain(0.12, 'multiply')
write('Today2027', '5 days to 2027', page(BG, b))
print('ok')
