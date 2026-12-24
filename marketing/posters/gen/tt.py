# 5 TikTok engagement carousels, 3 slides each, 1080x1920, seamless panoramas (3240x1920)
import subprocess, json
exec(open('gen/car.py').read().split("P = ''")[0])
A.update({k: '/_blob/' + v for k, v in json.load(open('gen/blobsX.json')).items()})
CREAM, SKY, BLUSH = '#f6f1e7', '#e9f0f4', '#fbeee9'
def pageT(bg, body):
    return f'<div style="width: 1080px; height: 1920px; position: relative; overflow: hidden; background: {bg}; font-family: Archivo, sans-serif">\n{body}\n</div>'
def writeT(name, title, html):
    out = defont(subprocess.run(['gen/wrapT.sh', title], input=html, capture_output=True, text=True).stdout)
    open(f'project/{name}.dc.html', 'w').write(out)
def fr(i, inner):
    return f'<div style="position: absolute; left: {1080*i}px; top: 0; width: 1080px; height: 1920px">{inner}</div>'
def bgs(cols):
    return ''.join(f'<div style="position: absolute; left: {1080*i}px; top: 0; width: 1080px; height: 1920px; background: {c}"></div>' for i, c in enumerate(cols))
def topT(c, a, right, rc=None):
    return ab(64, 196, f'<div style="width: 830px; display: flex; justify-content: space-between; align-items: center">{logo(c, a, 32)}{label(right, rc or c, 17)}</div>')
def lab(t, c=R, y=300):
    return ab(64, y, label(t, c, 20))
def counter(i, c=K):
    return ab(64, 1446, f'<div style="font: 800 20px {MONO}; letter-spacing: 0.2em; color: {c}; opacity: 0.55">{i} / 3 &nbsp;&nbsp; SWIPE →</div>')
def pill(t, bg, fg, s=44):
    return f'<span style="display: inline-block; font: 900 {s}px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.02em; text-transform: uppercase; background: {bg}; color: {fg}; padding: 18px 30px 14px; border-radius: 999px">{t}</span>'
def card(inner, w=850, bg='#fff'):
    return f'<div style="width: {w}px; box-sizing: border-box; padding: 30px 34px; border-radius: 28px; background: {bg}; box-shadow: 0 18px 40px rgba(40,30,10,0.10)">{inner}</div>'
def offer(line1, line2=None, dark=False):
    fg = '#fff' if dark else K; sub = 'rgba(255,255,255,0.7)' if dark else SUB
    return card(f'''<div style="font: 900 52px Archivo, sans-serif; font-stretch: 72%; letter-spacing: -0.03em; line-height: 0.95; color: {fg}; text-transform: uppercase">{line1}</div>
      {f'<div style="margin-top: 10px; font: 500 26px Archivo, sans-serif; line-height: 1.35; color: {sub}">{line2}</div>' if line2 else ''}
      <div style="margin-top: 22px">{contact(fg, sub, Y if dark else '#1fa855', K if dark else '#fff', 40)}</div>''', bg=K if dark else '#fff')
def badge(x, y, rot=-8):
    return ab(x, y, f'<div style="width: 220px; height: 220px; border-radius: 50%; background: {K}; color: {Y}; display: flex; flex-direction: column; align-items: center; justify-content: center; transform: rotate({rot}deg); box-shadow: 0 16px 34px rgba(0,0,0,0.25)"><div style="font: 900 110px Archivo, sans-serif; font-stretch: 70%; line-height: 0.8">?</div><div style="font: 800 26px {MONO}; letter-spacing: 0.08em; margin-top: 6px">/ 10</div></div>')
def save(prefix, titles, P, cols):
    for i, t in enumerate(titles):
        body = f'<div style="position: absolute; left: {-1080*i}px; top: 0; width: 3240px; height: 1920px">{bgs(cols)}{P}</div>' + grain(0.16, 'multiply')
        writeT(f'{prefix}{i+1}', t, pageT(cols[i], body))

# ============ SET 1: HOT TAKE ============
P = ''
P += ab(1080 - 160, 1180, f'<div style="width: 320px; height: 320px; border-radius: 50%; background: {R}; display: flex; align-items: center; justify-content: center; font: 900 260px Archivo, sans-serif; font-stretch: 70%; color: #fff; line-height: 1">?</div>')
s = topT(K, R, 'Hot take', R) + lab('Unpopular opinion')
s += ab(64, 346, H('No website?<br>Then it’s<br>a hobby<span style="color: ' + R + '">,</span><br>not a<br>business.', 172))
s += ab(64, 1120, SUBT('Agree or disagree?', 60, R))
s += ab(64, 1220, swipe('Swipe before you comment'))
s += counter(1); P += fr(0, s)
s = topT(K, R, 'Hot take', R) + lab('Here is why')
s += ab(64, 346, H('Here’s<br>why.', 200))
rs = [('01', 'Customers Google you before they pay you.'), ('02', 'Instagram can lock your account tomorrow. Your website stays yours.'), ('03', 'WhatsApp status disappears in 24 hours. A website doesn’t.')]
s += ab(64, 760, '<div style="width: 850px; display: flex; flex-direction: column; gap: 34px">' + ''.join(f'<div style="display: flex; gap: 26px; align-items: flex-start"><span style="flex: none; font: 900 100px Archivo, sans-serif; font-stretch: 70%; line-height: 0.85; color: {R}">{n}</span><span style="font: 800 42px Archivo, sans-serif; letter-spacing: -0.03em; line-height: 1.12; color: {K}">{t}</span></div>' for n, t in rs) + '</div>')
P += fr(1, s)
s = topT(K, R, 'Your turn', R) + lab('Still not convinced?')
s += ab(64, 346, H('Still<br>disagree?', 200))
s += ab(64, 760, SUBT('Tell us why in the comments.<br>We reply to every single one.', 44, K))
s += ab(64, 900, label('Comment one word', SUB, 18))
s += ab(64, 940, f'<div style="display: flex; gap: 18px">{pill("Agree", K, Y, 56)}{pill("Disagree", R, "#fff", 56)}</div>')
s += ab(64, 1100, offer('Or skip the argument.', 'Get a website from UGX 350,000. December, half price.'))
P += fr(2, s)
save('TkHot', ['TikTok A1 — No website? Then it is a hobby', 'TikTok A2 — Here is why', 'TikTok A3 — Still disagree?'], P, [Y, CREAM, Y])

# ============ SET 2: A OR B ============
def status_phone():
    return f'''<div style="width: 400px; height: 720px; border-radius: 58px; background: #111; padding: 14px; box-sizing: border-box; box-shadow: 0 30px 60px rgba(0,0,0,0.25); transform: rotate(-4deg)">
  <div style="position: relative; width: 100%; height: 100%; border-radius: 46px; overflow: hidden; background: linear-gradient(160deg, #7b5aa6, #4e3a7a)">
   <div style="position: absolute; left: 18px; right: 18px; top: 26px; display: flex; gap: 6px"><i style="flex: 1; height: 4px; border-radius: 2px; background: #fff"></i><i style="flex: 1; height: 4px; border-radius: 2px; background: rgba(255,255,255,0.4)"></i><i style="flex: 1; height: 4px; border-radius: 2px; background: rgba(255,255,255,0.4)"></i></div>
   <div style="position: absolute; left: 20px; top: 46px; display: flex; gap: 12px; align-items: center"><i style="width: 44px; height: 44px; border-radius: 50%; background: #d9c7a8"></i><div style="font: 700 20px Archivo, sans-serif; color: #fff">Mama’s Kitchen<div style="font: 500 15px Archivo, sans-serif; opacity: 0.7">3 hours ago</div></div></div>
   <div style="position: absolute; left: 30px; right: 30px; top: 260px; text-align: center; font: 600 38px Archivo, sans-serif; line-height: 1.25; color: #fff">Food available.<br>Inbox for menu<br>and price.</div>
   <div style="position: absolute; left: 18px; right: 18px; bottom: 22px; height: 54px; border-radius: 27px; border: 2px solid rgba(255,255,255,0.5); font: 500 18px Archivo, sans-serif; color: rgba(255,255,255,0.75); display: flex; align-items: center; padding-left: 22px">Reply…</div>
  </div></div>'''
def big_letter(t, bg, fg):
    return f'<div style="width: 230px; height: 230px; border-radius: 40px; background: {bg}; color: {fg}; display: flex; align-items: center; justify-content: center; font: 900 200px Archivo, sans-serif; font-stretch: 70%; line-height: 1">{t}</div>'
P = ''
s = topT(K, R, 'A or B?', R) + lab('Same food. Same price.')
s += ab(64, 346, H('Which one<br>gets your<br>money?', 172))
s += ab(64, 900, big_letter('A', K, '#fff'))
s += ab(380, 860, status_phone())
s += counter(1); P += fr(0, s)
P += ab(1080 - 130, 1300, f'<div style="width: 260px; height: 260px; border-radius: 50%; background: {Y}; border: 10px solid {K}; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font: 900 120px Archivo, sans-serif; font-stretch: 70%; color: {K}; line-height: 1">VS</div>')
s = topT(K, R, 'A or B?', R) + lab('Or this one')
s += ab(64, 346, big_letter('B', R, '#fff'))
s += ab(330, 372, f'<div style="width: 520px; font: 800 46px Archivo, sans-serif; letter-spacing: -0.03em; line-height: 1.1; color: {K}">Menu, prices and table booking.<br><span style="color: {R}">One tap to order.</span></div>')
s += ab(30, 640, img('C1', 1010, 'Laptop and phone showing a sample restaurant website with menu and booking'))
P += fr(1, s)
s = topT(K, R, 'Be honest', R) + lab('No wrong answers')
s += ab(64, 346, H('Comment<br>A or B.', 200))
s += ab(64, 760, SUBT('Now look at your own business.<br>Which one are you?', 48, R))
s += ab(64, 960, offer('We turn A into B.', 'Your menu, prices, location and WhatsApp button, online. From UGX 350,000.', dark=True))
P += fr(2, s)
save('TkAB', ['TikTok B1 — Which one gets your money?', 'TikTok B2 — Shop B', 'TikTok B3 — Comment A or B'], P, [CREAM, CREAM, BLUSH])

# ============ SET 3: GUESS THE PRICE ============
P = ''
P += ab(560, 860, img('X2', 860, 'Desktop, tablet and phone showing a sample lakeside hotel website'))
s = topT(K, R, 'Guess the price', R) + lab('Be honest')
s += ab(64, 346, H('How much<br>did this<br>website<br>cost?', 172))
s += ab(64, 1000, f'<div style="width: 470px; font: 800 40px Archivo, sans-serif; letter-spacing: -0.03em; line-height: 1.15; color: {K}">Comment your guess <span style="color: {R}">before</span> you swipe.</div>')
s += counter(1); P += fr(0, s)
s = topT(K, R, 'Guess the price', R) + lab('A hint')
s += ab(64, 346, H('It costs<br>less than<br>a new<br>phone.', 172))
s += ab(380, 1040, card(f'''{label('The price', SUB, 16)}<div style="margin-top: 8px; display: flex; align-items: baseline; gap: 14px"><span style="font: 700 26px {MONO}; color: {K}">UGX</span><span style="font: 900 110px Archivo, sans-serif; font-stretch: 75%; letter-spacing: -0.04em; line-height: 0.95; color: {K}; filter: blur(16px)">600,000</span></div>
   <div style="margin-top: 10px; font: 700 26px Archivo, sans-serif; color: {R}">Wrong answers only. Then swipe.</div>''', w=560))
P += fr(1, s)
s = topT(K, R, 'The answer', R) + lab('Did you guess right?')
s += ab(64, 350, f'<div style="font: 700 34px {MONO}; color: {K}">UGX</div>')
s += ab(64, 396, H('600,000<span style="color: ' + R + '">.</span>', 250))
s += ab(64, 640, '<div style="width: 850px">' + SUBT('A full hotel website: rooms, photos, maps and booking requests to WhatsApp. December price, half off.', 40, K) + '</div>')
s += ab(64, 860, f'<div style="font: 800 40px Archivo, sans-serif; letter-spacing: -0.02em; color: {R}">Was your guess higher or lower? Comment it.</div>')
s += ab(64, 1000, offer('Smaller business?', 'Websites from UGX 350,000.'))
P += fr(2, s)
save('TkPrice', ['TikTok C1 — How much did this website cost?', 'TikTok C2 — Less than a new phone', 'TikTok C3 — The answer'], P, [SKY, SKY, Y])

# ============ SET 4: RATE 1-10 ============
P = ''
P += f'<div style="position: absolute; left: 64px; top: 1486px; width: 3112px; height: 6px; border-radius: 3px; background: {K}; opacity: 0.85"></div>'
for i in range(10):
    x = 200 + i * 316
    P += ab(x - 34, 1455, f'<div style="width: 68px; height: 68px; border-radius: 50%; background: {Y if i < 9 else R}; border: 5px solid {K}; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font: 800 24px {MONO}; color: {K if i < 9 else "#fff"}">{i+1}</div>')
s = topT(K, R, 'Rate it', R) + lab('Be honest. We can take it.')
s += ab(64, 346, H('Rate this<br>website<br>1 to 10.', 172))
s += badge(720, 640)
s += ab(40, 830, img('C2', 1000, 'Laptop and phone showing a sample salon website'))
P += fr(0, s)
s = topT(K, R, 'Rate it', R) + lab('Next one')
s += ab(64, 346, H('And<br>this one?', 200))
s += badge(740, 690, 7)
s += ab(90, 760, img('C3', 900, 'Laptop and phone showing a sample school website'))
P += fr(1, s)
s = topT(K, R, 'Rate it', R) + lab('Last one')
s += ab(64, 346, H('And this?', 200))
s += badge(720, 470, -6)
s += ab(90, 560, img('C4', 900, 'Laptop and phone showing a sample hotel website'))
s += ab(64, 1150, f'''<div style="display: flex; gap: 18px; align-items: center"><i style="width: 64px; height: 64px; border-radius: 50%; background: #d8cfc4; flex: none"></i>
   <div style="background: #fff; border-radius: 26px; padding: 18px 26px; box-shadow: 0 12px 26px rgba(40,30,10,0.1)"><div style="font: 700 18px Archivo, sans-serif; color: {SUB}">your comment</div><div style="font: 800 40px Archivo, sans-serif; color: {K}">8, 9, 10</div></div>
   <div style="font: 800 34px Archivo, sans-serif; letter-spacing: -0.02em; line-height: 1.1; color: {R}; width: 330px">Comment your 3 scores like this.</div></div>''')
s += ab(64, 1316, f'<div style="font: 600 24px Archivo, sans-serif; color: {SUB}">All three by Atom Dive · from UGX 350,000 · 0700 203 841</div>')
P += fr(2, s)
save('TkRate', ['TikTok D1 — Rate this website 1 to 10', 'TikTok D2 — And this one?', 'TikTok D3 — Comment your scores'], P, [CREAM, BLUSH, SKY])

# ============ SET 5: TAG A BUSINESS ============
P = ''
P += ab(1080 - 300, 1385, f'<div style="position: relative; padding: 30px 44px; border-radius: 40px; background: #fff; box-shadow: 0 18px 40px rgba(0,0,0,0.15); font: 900 64px Archivo, sans-serif; font-stretch: 72%; text-transform: uppercase; color: {K}; white-space: nowrap; transform: rotate(-5deg)">“DM for price” <span style="color: {R}">✕</span></div>')
s = topT(K, R, 'Tag them', R) + lab('Be honest')
s += ab(64, 346, H('Tag a<br>business<br>that still<br>says “DM<br>for price.”', 168))
s += ab(64, 1110, SUBT('You know at least one.', 60, R))
s += counter(1); P += fr(0, s)
s = topT(K, R, 'Tag them', R) + lab('Why customers walk away')
s += ab(64, 346, H('5 things<br>that make<br>customers<br>leave.', 160))
items = ['“DM for price.”', '“Inbox us.” Then no reply for 3 days.', '“Location? Ask.”', 'Prices only on a status that disappears.', '“Our page was hacked. Follow our new page.”']
s += ab(64, 930, '<div style="width: 800px; display: flex; flex-direction: column; gap: 22px">' + ''.join(f'<div style="display: flex; gap: 20px; align-items: center"><span style="flex: none; width: 54px; height: 54px; border-radius: 50%; background: {R}; color: #fff; display: flex; align-items: center; justify-content: center; font: 900 30px Archivo, sans-serif">✕</span><span style="font: 800 36px Archivo, sans-serif; letter-spacing: -0.025em; line-height: 1.1; color: {K}">{t}</span></div>' for t in items) + '</div>')
P += fr(1, s)
s = topT(K, R, 'Do them a favour', R) + lab('Tag 3 business owners')
s += ab(64, 346, H('Tag them<br>below.', 200))
s += ab(64, 760, '<div style="width: 850px">' + SUBT('One website fixes all 5: your prices, location and a WhatsApp button, on a site you own.', 42, K) + '</div>')
s += ab(64, 980, offer('Websites from UGX 350,000.', 'December, half price.'))
s += ab(64, 1330, pill('Tag 3 people ↓', R, '#fff', 40))
P += fr(2, s)
save('TkTag', ['TikTok E1 — Tag a business that says DM for price', 'TikTok E2 — 5 things that make customers leave', 'TikTok E3 — Tag them below'], P, [Y, CREAM, Y])
print('ok')
