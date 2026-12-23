# 4-slide seamless carousel: "One message -> a website that sells" (panorama 4320x1350)
exec(open('gen/car.py').read().split("P = ''")[0])
A.update({k: '/_blob/' + v for k, v in _j.load(open('gen/blobsX.json')).items()})
BG = '#edf1f3'
NS = 4
def step(n, title, desc, w=520):
    return f'''<div style="width: {w}px"><div style="display: flex; align-items: baseline; gap: 18px"><span style="font: 900 92px Archivo, sans-serif; font-stretch: 70%; letter-spacing: -0.04em; line-height: 0.9; color: {R}">{n}</span>
      <span style="font: 800 36px Archivo, sans-serif; letter-spacing: -0.025em; line-height: 1.05; color: {INK}">{title}</span></div>
      <div style="margin-top: 12px; font: 500 24px Archivo, sans-serif; line-height: 1.35; color: {SUB}">{desc}</div></div>'''
def bubble(t, me):
    return f'''<div style="display: flex; justify-content: {'flex-end' if me else 'flex-start'}"><div style="max-width: 360px; padding: 14px 18px; border-radius: 18px; {'border-bottom-right-radius: 4px; background: #d9fdd3' if me else 'border-bottom-left-radius: 4px; background: #fff'}; box-shadow: 0 1px 1px rgba(0,0,0,0.08); font: 500 22px Archivo, sans-serif; line-height: 1.3; color: {INK}">{t}</div></div>'''

P = ''
# continuous elements
P += f'<div style="position: absolute; left: {2160-280}px; top: -170px; width: 560px; height: 560px; border-radius: 50%; background: {Y}"></div>'
nodes = [(130, ''), (1080+130, '01'), (1080+600, '02'), (2160+130, '03'), (3240+640, '04')]
P += f'<svg aria-hidden="true" style="position: absolute; left: 0; top: 0" width="4320" height="1350"><path d="M 0 1262 H 4100" stroke="{INK}" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round" fill="none"/><path d="M 4060 1240 L 4100 1262 L 4060 1284" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
for x, n in nodes:
    P += ab(x - 30, 1232, f'<div style="width: 60px; height: 60px; border-radius: 50%; background: {Y if n else INK}; border: 4px solid {INK}; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font: 800 20px {MONO}; color: {INK}">{n}</div>')
P += ab(4110, 1238, f'<div style="font: 800 15px {MONO}; letter-spacing: 0.14em; color: #fff; background: {R}; padding: 13px 14px; border-radius: 6px">LIVE</div>')

# slide 1: hook
s = topbar(INK, R, '1 / 4 &nbsp;·&nbsp; swipe', R)
s += ab(64, 150, label('How it works · 4 steps', R, 17))
s += ab(64, 192, H('One message.<br>A website<br>that sells.', 150))
chat = f'''<div style="width: 470px; padding: 26px 22px; border-radius: 26px; background: #efe7dc; box-shadow: 0 30px 60px rgba(30,40,60,0.15); transform: rotate(-2.5deg); display: flex; flex-direction: column; gap: 12px">
  <div style="display: flex; align-items: center; gap: 12px; padding-bottom: 10px; border-bottom: 1px solid rgba(20,13,0,0.1)">{wa_icon(INK, Y, 40)}<div style="font: 800 22px Archivo, sans-serif; color: {INK}">Atom Dive<div style="font: 500 15px Archivo, sans-serif; color: {SUB}">online</div></div></div>
  {bubble('<b>WEBSITE</b>', True)}{bubble('Hi! What is your business called, and what do you sell?', False)}
  {bubble('Mama Rose Bakery, Ntinda. Cakes and bread.', True)}{bubble('Lovely. We will send you a design to see first.', False)}</div>'''
s += ab(64, 640, chat)
s += ab(64, 1140, swipe('Swipe: here is how'))
P += slide_frame(0, s)
P += ab(600, 540, img('X1', 720, 'Desktop, tablet and phone showing sample restaurant and shop websites'))   # crosses 1|2

# slide 2: steps 1-2
s = topbar(INK, R, '2 / 4', R)
s += ab(64, 150, label('Day one', R, 17))
s += ab(64, 192, H('Tell us about<br>your business.', 150))
s += ab(460, 560, step('01', 'Send “WEBSITE”', 'Share your business name, a few photos and what you sell. That is all we need.', 556))
s += ab(460, 830, step('02', 'See it first', 'We send a homepage design straight to your phone. You say what to change.', 556))
P += slide_frame(1, s)

# slide 3: step 3
s = topbar(INK, R, '3 / 4', R)
s += ab(64, 150, label('We do the work', R, 17))
s += ab(64, 192, H('We build.<br>You relax.', 168))
s += ab(64, 600, step('03', 'Every page, done', 'Menu, prices, photos, bookings and WhatsApp orders. You approve each step.', 560))
rows = ''.join(f'''<div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-top: 1px solid rgba(20,13,0,0.08); font: 600 22px Archivo, sans-serif; color: {INK}"><span style="display: flex; gap: 12px; align-items: center">{tick('#fff', '#1c9a4a' if st == 'done' else '#c9cfd4', 24)}{t}</span><span style="font: 700 14px {MONO}; letter-spacing: 0.12em; color: {'#1c9a4a' if st == 'done' else R}; text-transform: uppercase">{st}</span></div>''' for t, st in [('Homepage', 'done'), ('Menu &amp; prices', 'done'), ('Photo gallery', 'done'), ('WhatsApp orders', 'building')])
s += ab(64, 820, f'''<div style="width: 560px; box-sizing: border-box; padding: 22px 26px; border-radius: 20px; background: #fff; box-shadow: 0 16px 34px rgba(30,40,60,0.1); transform: rotate(1.5deg)">
   <div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font: 800 24px Archivo, sans-serif; color: {INK}">Your website</span><span style="font: 900 34px Archivo, sans-serif; font-stretch: 75%; color: {INK}">80%</span></div>
   <div style="margin: 12px 0 10px; height: 12px; border-radius: 6px; background: #e6eaed"><div style="width: 80%; height: 100%; border-radius: 6px; background: {Y}"></div></div>{rows}</div>''')
P += slide_frame(2, s)
P += ab(2780, 610, img('D1', 760, 'Laptop and phone showing a sample hotel website'))   # crosses 3|4

# slide 4: go live + offer
s = topbar(INK, R, '4 / 4', R)
s += ab(64, 150, label('Launch day', R, 17))
s += ab(64, 192, H('Go live.<br>Get found.', 168))
s += ab(500, 560, step('04', 'Customers find you', 'On Google, on Maps and on WhatsApp. Day and night.', 516))
s += ab(500, 790, f'''<div style="width: 516px; padding: 22px 26px; box-sizing: border-box; border-radius: 18px; background: #fff; box-shadow: 0 12px 28px rgba(30,40,60,0.08)">
   {label('December · 50% off', R, 14)}
   <div style="margin-top: 8px; display: flex; align-items: baseline; gap: 12px"><span style="font: 600 22px Archivo, sans-serif; color: {SUB}; text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">700,000</span>
   <span style="font: 900 70px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.04em; line-height: 0.95; color: {INK}">350,000</span><span style="font: 700 18px {MONO}; color: {SUB}">UGX</span></div>
   <div style="margin-top: 4px; font: 500 19px Archivo, sans-serif; color: {SUB}">Websites from. Shops from 1,000,000.</div></div>''')
s += ab(64, 1030, f'''<div style="width: 952px; box-sizing: border-box; padding: 22px 30px; border-radius: 22px; background: {INK}; display: flex; justify-content: space-between; align-items: center">
   <div>{label('Step 01 starts here · Send “WEBSITE”', Y, 14)}<div style="margin-top: 8px; font: 800 42px Archivo, sans-serif; letter-spacing: -0.025em; color: #fff; white-space: nowrap">0700 203 841 <span style="opacity: 0.35; font-weight: 300">/</span> 0784 119 867</div></div>
   {wa_icon(Y, INK, 72)}</div>''')
P += slide_frame(3, s)

names = [('Car2Hook', 'Carousel B 1/4 — One message, a website that sells'), ('Car2Tell', 'Carousel B 2/4 — Tell us about your business'),
         ('Car2Build', 'Carousel B 3/4 — We build, you relax'), ('Car2Live', 'Carousel B 4/4 — Go live, get found')]
for i, (n, t) in enumerate(names):
    body = f'<div style="position: absolute; left: {-1080*i}px; top: 0; width: 4320px; height: 1350px">{P}</div>' + grain(0.2, 'multiply')
    write(n, t, page(BG, body))
print('ok')
