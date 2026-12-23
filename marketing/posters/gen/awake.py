exec(open('gen/car.py').read().split("P = ''")[0])
BGI = '/_blob/b72f6a36155c5c1a2c64b2fb237471c5'
CR = '#fff6dc'; GLOW = '#ff7a45'; SKY = '#6fd3f0'; DIM = 'rgba(255,246,220,0.62)'
b = f'<img src="{BGI}" alt="Laptop glowing in a dark room" style="position: absolute; left: 0; top: 150px; width: 1080px; height: 1200px; display: block">'
b += f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 420px; background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,0.78))"></div>'
b += topbar(CR, R, '24 / 7', SKY)
b += ab(64, 150, label('Open all night', GLOW, 17))
b += ab(64, 192, f'''<div style="font: 900 128px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.045em; line-height: 0.86; color: {CR}; text-transform: uppercase">Your website<br>stays awake<span style="color: {GLOW}">.</span></div>
   <div style="margin-top: 18px; font: 700 54px Archivo, sans-serif; letter-spacing: -0.035em; line-height: 1; background: linear-gradient(90deg, {SKY}, #ff8a5c 70%, {GLOW}); -webkit-background-clip: text; background-clip: text; color: transparent">So you can sleep well.</div>''')
b += ab(64, 1036, f'''<div style="width: 952px">
   <div style="font: 500 24px Archivo, sans-serif; color: {DIM}; letter-spacing: -0.01em">Showing your prices and taking orders at 2 a.m. while you rest.</div>
   <div style="margin-top: 14px; font: 900 96px Archivo, sans-serif; font-stretch: 66%; letter-spacing: -0.045em; line-height: 0.9; color: {CR}; text-transform: uppercase">Get yours today<span style="color: {GLOW}">.</span></div>
   <div style="margin-top: 24px; display: flex; justify-content: space-between; align-items: center">{contact(CR, DIM, GLOW, '#140d00', 38)}
     <div style="text-align: right">{label('Websites from', DIM, 13)}<div style="margin-top: 6px; font: 900 40px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.03em; color: {CR}">UGX 350,000</div></div></div></div>''')
b += grain(0.12, 'overlay')
write('Awake', 'Your website stays awake', page('#000', b))
print('ok')
