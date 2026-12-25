# Merry Christmas post: a tree made of little website windows. 1080x1350, light.
exec(open('gen/art.py').read().split('# ================= DECEMBER')[0])
BG = '#f3f2ee'; GRN = '#0e5b34'; GRN2 = '#13753f'; LT = '#7fd09b'
def lab(t, c, s=18, ls='0.14em'):
    return f'<div style="font: 800 {s}px Archivo, sans-serif; font-stretch: 112%; letter-spacing: {ls}; color: {c}; text-transform: uppercase">{t}</div>'
def win(w, h, orn=None, star=False):
    lines = ''.join(f'<i style="display: block; height: 7px; width: {p}%; background: {LT}; opacity: .55; border-radius: 4px; margin-top: 9px"></i>' for p in (70, 92, 55))
    o = ''
    if orn:
        x, y, c = orn
        o = f'<i style="position: absolute; left: {x}px; top: {y}px; width: 30px; height: 30px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #fff 0 8%, {c} 22% 70%, rgba(0,0,0,.25) 100%); box-shadow: 0 6px 12px rgba(0,0,0,.25)"></i><i style="position: absolute; left: {x+12}px; top: {y-10}px; width: 6px; height: 10px; background: #c9a227; border-radius: 2px"></i>'
    return f'''<div style="position: relative; width: {w}px; height: {h}px; border-radius: 12px; background: {GRN}; box-shadow: 0 10px 22px rgba(14,91,52,.28); overflow: visible">
      <div style="height: 20px; border-bottom: 1px solid rgba(255,255,255,.12); display: flex; gap: 6px; align-items: center; padding-left: 10px">
       <i style="width: 7px; height: 7px; border-radius: 50%; background: #ff6b5e"></i><i style="width: 7px; height: 7px; border-radius: 50%; background: #ffc83d"></i><i style="width: 7px; height: 7px; border-radius: 50%; background: #3fd07a"></i></div>
      <div style="padding: 4px 14px">{lines}</div>{o}</div>'''
W, Hh, G = 124, 86, 14
rows = [1, 2, 3, 4, 5]
orns = {(1,0):(80,50,R),(2,1):(20,46,Y),(3,0):(84,48,Y),(3,2):(30,52,R),(4,1):(76,50,R),(4,3):(18,44,Y),(2,0):(90,52,R),(4,0):(40,52,Y),(4,4):(86,48,R),(3,1):(56,40,'#ffffff')}
tree = ''
TOP, CX = 560, 540
for r, n in enumerate(rows):
    rw = n * W + (n - 1) * G; x0 = CX - rw / 2; y = TOP + r * (Hh + G)
    for i in range(n):
        tree += ab(round(x0 + i * (W + G)), y, win(W, Hh, orns.get((r, i))))
# lights garland: dots along diagonals
for r in range(5):
    for s in (-1, 1):
        n = r + 1; rw = n * W + (n - 1) * G
        x = CX + s * (rw / 2 + 8); y = TOP + r * (Hh + G) + Hh * .5
        tree += ab(round(x - 7), round(y - 7), f'<i style="display: block; width: 14px; height: 14px; border-radius: 50%; background: {Y}; box-shadow: 0 0 14px 4px rgba(252,220,4,.65)"></i>')
# star = cursor-shaped sparkle
tree += ab(CX - 52, TOP - 112, f'''<svg width="104" height="104" viewBox="0 0 24 24"><path d="M12 1.6l2.9 6.6 7.1.6-5.4 4.7 1.7 7-6.3-3.8-6.3 3.8 1.7-7L2 8.8l7.1-.6z" fill="{Y}" stroke="{K}" stroke-width=".9" stroke-linejoin="round"/></svg>''')
tree += ab(CX - 6, TOP - 8, f'<i style="display: block; width: 12px; height: 12px"></i>')
# trunk = laptop base
yb = TOP + 5 * (Hh + G) - 4
tree += ab(CX - 70, yb, f'<div style="width: 140px; height: 54px; background: linear-gradient(#3a2a1c, #23180f); border-radius: 0 0 10px 10px"></div>')
tree += ab(CX - 250, yb + 54, f'<div style="width: 500px; height: 16px; background: linear-gradient(#dcdcdf, #a7a7ac); border-radius: 0 0 16px 16px; box-shadow: 0 16px 26px rgba(0,0,0,.14)"></div>')
# snow
import random; random.seed(7); snow = ''
for _ in range(110):
    x, y, s = random.randint(0, 1080), random.randint(130, 1180), random.choice([5, 6, 8, 10])
    if (y < 480 and 40 < x < 1030) or y > 1150: continue
    snow += ab(x, y, f'<i style="display: block; width: {s}px; height: {s}px; border-radius: 50%; background: #c9d3dc; opacity: {random.choice([.5,.7,.9])}"></i>')

b = snow
b += ab(64, 58, f'<div style="width: 952px; display: flex; justify-content: space-between; align-items: center">{logo(K, R)}{lab("25 · 12 · 2026", R, 17)}</div>')
b += ab(64, 150, f'<div style="font: 900 196px/0.84 Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.01em; text-transform: uppercase; color: {K}">Merry<br>Christmas<span style="color: {R}">.</span></div>')
b += ab(700, 168, f'<div style="width: 316px; font: 600 25px/1.3 Archivo, sans-serif; letter-spacing: -0.01em; color: {K}; text-align: right">Thank you for trusting us with your websites this year.</div>')
b += tree
b += ab(64, 1190, f'<div style="width: 952px; border-top: 3px solid {K}; padding-top: 26px; display: flex; justify-content: space-between; align-items: center">'
       f'<div style="font: 900 64px/1 Archivo, sans-serif; font-stretch: 70%; text-transform: uppercase; color: {K}">& a big 2027<span style="color: {R}">.</span></div>'
       f'<div style="text-align: right">{lab("From the Atom Dive team", K, 15)}<div style="margin-top: 8px; font: 800 30px Archivo, sans-serif; letter-spacing: -0.02em; color: {K}">0700 203 841</div></div></div>')
b += grain(0.12, 'multiply')
write('Xmas', 'Merry Christmas', page(BG, b))
print('ok')
