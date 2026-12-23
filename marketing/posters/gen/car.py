# 3-slide seamless carousel, 1080x1350 each (panorama 3240 wide, cut into 3 boards)
import subprocess
src = open('gen/art.py').read().split('# ================= DECEMBER')[0]
exec(src)
def tick(col, bg, s=20):
    return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 20 20" style="flex: none"><circle cx="10" cy="10" r="10" fill="{bg}"/><path d="M5.5 10.4l3 3 6-6.4" fill="none" stroke="{col}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

BG = '#f5f0e6'; INK = K; SUB = 'rgba(20,13,0,0.58)'
H = lambda t, s, col=INK, st=66: f'<div style="font: 900 {s}px Archivo, sans-serif; font-stretch: {st}%; letter-spacing: -0.045em; line-height: 0.86; color: {col}; text-transform: uppercase">{t}</div>'
SUBT = lambda t, s=46, col=R: f'<div style="font: 700 {s}px Archivo, sans-serif; letter-spacing: -0.03em; line-height: 1.08; color: {col}">{t}</div>'
def slide_frame(i, inner):  # place per-slide content in panorama coordinates
    return f'<div style="position: absolute; left: {1080*i}px; top: 0; width: 1080px; height: 1350px">{inner}</div>'
def swipe(t, col=INK):
    return f'''<div style="display: flex; align-items: center; gap: 16px; font: 800 30px Archivo, sans-serif; letter-spacing: -0.02em; color: {col}">{t}
      <svg aria-hidden="true" width="74" height="30" viewBox="0 0 74 30"><path d="M2 15h66M54 3l14 12-14 12" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'''

P = ''
# ---------- continuous elements ----------
P += f'<div style="position: absolute; left: {2160-300}px; top: -150px; width: 600px; height: 600px; border-radius: 50%; background: {Y}"></div>'   # sun cut by seam 2|3
P += f'<div style="position: absolute; left: 0; top: 1300px; width: 3240px; height: 6px; background: linear-gradient(90deg, {R} 0 33.33%, {Y} 33.33% 66.66%, {R} 66.66%)"></div>'

# ---------- slide 1: hook ----------
s1 = topbar(INK, R, '1 / 3 &nbsp;·&nbsp; swipe', R)
s1 += ab(64, 150, label('Stop scrolling for 5 seconds', R, 17))
s1 += ab(64, 192, H('Your customers<br>are Googling<br>you.', 150))
s1 += ab(64, 594, SUBT('Right now. What do they find?', 50))
search = f'''<div style="width: 560px; background: #fff; border-radius: 22px; box-shadow: 0 30px 60px rgba(60,40,10,0.16), 0 2px 0 rgba(0,0,0,0.04); padding: 26px; transform: rotate(-3deg)">
  <div style="display: flex; align-items: center; gap: 14px; padding: 16px 20px; border-radius: 999px; background: #f1ede4; font: 500 24px Archivo, sans-serif; color: {INK}">
    <svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>best salon near me</div>
  <div style="margin-top: 22px; padding: 18px 4px; border-bottom: 1px solid rgba(20,13,0,0.1)">
    <div style="display: flex; justify-content: space-between; align-items: center"><div style="font: 800 26px Archivo, sans-serif; color: {INK}">Lumière Beauty Studio</div><div style="font: 700 18px Archivo, sans-serif; color: #c58a00">★ 4.9</div></div>
    <div style="margin-top: 6px; font: 500 18px Archivo, sans-serif; color: {SUB}">Ntinda · Open now</div>
    <div style="margin-top: 12px; display: flex; gap: 10px"><span style="font: 700 16px Archivo, sans-serif; background: {INK}; color: #fff; padding: 9px 16px; border-radius: 999px">Website</span><span style="font: 700 16px Archivo, sans-serif; background: #e8f5ec; color: #1c7a3e; padding: 9px 16px; border-radius: 999px">Book online</span></div></div>
  <div style="padding: 18px 4px 6px; opacity: 0.55">
    <div style="display: flex; justify-content: space-between; align-items: center"><div style="font: 800 26px Archivo, sans-serif; color: {INK}">Your business</div></div>
    <div style="margin-top: 6px; font: 500 18px Archivo, sans-serif; color: {SUB}">No website · No photos · No booking</div></div>
  <div style="position: absolute; right: -14px; bottom: 74px; transform: rotate(6deg); font: 800 15px {MONO}; letter-spacing: 0.14em; color: #fff; background: {R}; padding: 10px 14px; border-radius: 6px">INVISIBLE</div>
</div>'''
s1 += ab(64, 712, f'<div style="position: relative">{search}</div>')
s1 += ab(64, 1206, swipe('Swipe to see what happens'))
P += slide_frame(0, s1)
# laptop crossing seam 1|2
P += ab(630, 700, img('C2', 880, 'Laptop and phone showing a sample salon website with online booking'))

# ---------- slide 2: the turn ----------
s2 = topbar(INK, R, '2 / 3', R)
s2 += ab(64, 150, label('Meanwhile, next door', R, 17))
s2 += ab(64, 192, H('They booked<br>the one with<br>a website.', 150))
s2 += ab(64, 594, SUBT('Every day without one, a customer<br>walks to your competitor.', 40, INK))
feats = [('Found on Google &amp; Maps', 'Show up when people search'), ('Orders &amp; bookings on WhatsApp', 'Straight to your phone'),
         ('Open 24 hours, 7 days', 'Sells while you sleep'), ('Looks great on every phone', 'Fast, modern, trusted')]
rows = ''.join(f'''<div style="display: flex; gap: 18px; align-items: flex-start; padding: 20px 0; border-top: 1px solid rgba(20,13,0,0.12)">{tick(INK, Y, 34)}
    <div><div style="font: 800 28px Archivo, sans-serif; letter-spacing: -0.02em; color: {INK}">{a}</div><div style="margin-top: 4px; font: 500 20px Archivo, sans-serif; color: {SUB}">{b}</div></div></div>''' for a, b in feats)
s2 += ab(500, 760, f'<div style="width: 516px">{rows}</div>')
s2 += ab(64, 1210, label('Sample design · Atom Dive', SUB, 13))
s2 += ab(560, 1200, swipe('See the price'))
P += slide_frame(1, s2)

# ---------- slide 3: offer ----------
s3 = topbar(INK, R, '3 / 3', R)
s3 += ab(64, 150, label('December only · 50% off', R, 17))
s3 += ab(64, 192, H('Half price.<br>This month.', 168))
s3 += ab(64, 540, SUBT('Professional websites from UGX 350,000.', 40, INK))
tiers = [('Starter', '700,000', '350,000', 'Up to 5 pages · WhatsApp button'), ('Business', '1,200,000', '600,000', 'Up to 10 pages · Maps · Gallery'),
         ('Online Shop', '2,000,000', '1,000,000', 'Products · Orders to WhatsApp')]
tr = ''
for i, (n, o, p, d) in enumerate(tiers):
    hot = i == 1
    tr += f'''<div style="display: flex; justify-content: space-between; align-items: center; padding: 22px 30px; border-radius: 18px; background: {'#fff' if not hot else Y}; box-shadow: 0 12px 28px rgba(60,40,10,{0.07 if not hot else 0.14})">
      <div><div style="display: flex; gap: 12px; align-items: center"><span style="font: 800 32px Archivo, sans-serif; letter-spacing: -0.02em; color: {INK}">{n}</span>{f'<span style="font: 700 12px {MONO}; letter-spacing: 0.16em; color: {Y}; background: {INK}; padding: 5px 8px; border-radius: 4px">MOST POPULAR</span>' if hot else ''}</div>
        <div style="margin-top: 4px; font: 500 18px Archivo, sans-serif; color: {SUB}">{d}</div></div>
      <div style="text-align: right"><div style="font: 600 19px Archivo, sans-serif; color: {SUB}; text-decoration: line-through; text-decoration-color: {R}; text-decoration-thickness: 2px">UGX {o}</div>
        <div style="font: 900 56px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.035em; line-height: 0.95; color: {INK}">{p}</div></div></div>'''
s3 += ab(64, 630, f'<div style="width: 952px; display: flex; flex-direction: column; gap: 14px">{tr}</div>')
s3 += ab(64, 1022, f'''<div style="width: 952px; display: flex; gap: 34px; font: 700 22px Archivo, sans-serif; color: {INK}">
   <div style="display: flex; gap: 10px; align-items: center">{tick('#fff', R, 26)}See your design before you pay</div>
   <div style="display: flex; gap: 10px; align-items: center">{tick('#fff', R, 26)}Free domain &amp; hosting, year one</div></div>''')
s3 += ab(64, 1092, f'''<div style="width: 952px; box-sizing: border-box; padding: 26px 32px; border-radius: 22px; background: {INK}; display: flex; justify-content: space-between; align-items: center">
   <div>{label('Send “WEBSITE” on WhatsApp', Y, 15)}<div style="margin-top: 8px; font: 800 44px Archivo, sans-serif; letter-spacing: -0.025em; color: #fff; white-space: nowrap">0700 203 841 <span style="opacity: 0.35; font-weight: 300">/</span> 0784 119 867</div></div>
   {wa_icon(Y, INK, 76)}</div>''')
P += slide_frame(2, s3)

names = [('CarHook', 'Carousel 1/3 — Your customers are Googling you'), ('CarTurn', 'Carousel 2/3 — They booked the one with a website'), ('CarOffer', 'Carousel 3/3 — Half price this month')]
for i, (n, t) in enumerate(names):
    body = f'<div style="position: absolute; left: {-1080*i}px; top: 0; width: 3240px; height: 1350px">{P}</div>' + grain(0.2, 'multiply')
    write(n, t, page(BG, body))
print('ok')
