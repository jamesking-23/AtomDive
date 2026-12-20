/* AtomStudio direction core: preloader, smooth scroll, split-text reveals, cursor,
   magnetic buttons, WhatsApp button and the full-screen project case studies.
   Every page calls Atom.init({...}) after GSAP, ScrollTrigger and Lenis load. */
(function () {
  const WA = 'https://wa.me/256700000000';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const G = window.gsap;
  const waIcon = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>';

  // Sample projects: swap in the studio's real work.
  const P = [
    { id: 'soko', name: 'SokoPay', type: 'Fintech', tags: ['Fintech', 'Mobile'], year: '2025', color: '#1f5cff', device: 'ph',
      line: 'Mobile money checkout for online shops',
      brief: 'Small online shops were losing buyers at checkout: copying merchant codes, switching apps and waiting for an SMS that never came.',
      body: 'A one-tap checkout that takes MTN MoMo and Airtel Money, confirms in seconds and gives every merchant a live dashboard of sales and payouts.',
      did: ['Product strategy', 'Android and iOS app', 'Payments API integration', 'Merchant dashboard'], stack: 'Flutter, Node.js, PostgreSQL' },
    { id: 'boda', name: 'Boda Go', type: 'Mobile', tags: ['Mobile'], year: '2025', color: '#ff5a1f', device: 'ph',
      line: 'Safe, tracked boda boda rides',
      brief: 'Passengers wanted fixed prices and the peace of mind of a tracked trip; riders wanted fewer empty kilometres.',
      body: 'Rider and passenger apps with live tracking, fixed fares and trip sharing, engineered for budget phones and patchy 3G.',
      did: ['UX research with riders', 'Passenger and rider apps', 'Live maps and dispatch'], stack: 'React Native, Firebase, Mapbox' },
    { id: 'clinic', name: 'ClinicLink', type: 'Web', tags: ['Web'], year: '2024', color: '#0f9f8f', device: 'dt',
      line: 'Patient records for private clinics',
      brief: 'Clinics ran on paper files and a shared spreadsheet. Records went missing and reception queues ran out of the door.',
      body: 'A web platform to register patients, book visits and keep records in one secure place, with offline mode when the internet drops.',
      did: ['Discovery workshops', 'Web platform', 'Offline sync', 'Role-based access'], stack: 'Next.js, PostgreSQL, IndexedDB' },
    { id: 'shamba', name: 'ShambaMarket', type: 'Web', tags: ['Web', 'Mobile'], year: '2024', color: '#e0a100', device: 'ph',
      line: 'Farmers selling direct to buyers',
      brief: 'Farmers sold through several middlemen and rarely knew the real market price of their harvest.',
      body: 'A marketplace connecting farmers with buyers directly, with live prices and SMS alerts for farmers without smartphones.',
      did: ['Marketplace design', 'Web and Android apps', 'SMS gateway'], stack: 'Laravel, Kotlin, Africa’s Talking' },
    { id: 'edu', name: 'EduTrack', type: 'Web', tags: ['Web'], year: '2024', color: '#6a4cff', device: 'dt',
      line: 'School fees and results in one place',
      brief: 'Bursars chased fees on paper and parents waited weeks to see report cards.',
      body: 'School management for fees, report cards and parent updates, with mobile money fee payments reconciled automatically.',
      did: ['Product design', 'Admin and parent portals', 'Fee payments'], stack: 'Django, React' },
    { id: 'duka', name: 'Duka POS', type: 'Fintech', tags: ['Fintech', 'Web'], year: '2023', color: '#e5244f', device: 'dt',
      line: 'Point of sale for retail shops',
      brief: 'Shop owners closed each day counting cash and matching mobile money messages by hand.',
      body: 'A fast point of sale and stock tool with daily reports and automatic mobile money reconciliation.',
      did: ['POS interface', 'Inventory system', 'Reporting'], stack: 'Electron, Node.js, SQLite' }
  ];

  const item = (c, t, s, a, col) => `<div class="p-it"><span class="p-av" style="background:${col}">${c}</span><div>${t}<small>${s}</small></div><b>${a}</b></div>`;
  function mock(p) {
    const S = `style="--pc:${p.color}"`;
    if (p.id === 'soko') return `<div class="mk mk-ph" ${S}><div class="ph"><div class="ph-s">
      <div class="p-top"><div style="opacity:.8">Wallet balance</div><div class="p-big">UGX 2,480,000</div><div class="p-btns"><span>Pay</span><span>Request</span></div></div>
      <div class="p-list">${item('M', 'Nakato Grocers', 'Today, 09:14', '−45,000', '#f2b705')}${item('A', 'Kato Electronics', 'Today, 08:02', '+310,000', '#e3262e')}${item('M', 'Shell Ntinda', 'Yesterday', '−60,000', '#f2b705')}${item('A', 'Refund · Jumia', 'Mon', '+18,500', '#e3262e')}</div>
      <div class="p-cta">Scan to pay</div></div></div></div>`;
    if (p.id === 'boda') return `<div class="mk mk-ph" ${S}><div class="ph"><div class="ph-s">
      <svg viewBox="0 0 100 120" preserveAspectRatio="xMidYMid slice" style="flex:1;width:100%;background:#eef0ea"><g stroke="#fff" stroke-width="5" fill="none"><path d="M-5 30 L105 45"/><path d="M20 -5 L35 125"/><path d="M-5 85 L105 70"/><path d="M70 -5 L80 125"/></g><path d="M28 100 C30 70 55 75 60 55 S 75 30 76 18" stroke="${p.color}" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="28" cy="100" r="4.5" fill="#111"/><circle cx="76" cy="18" r="6" fill="${p.color}"/><circle cx="76" cy="18" r="2.4" fill="#fff"/></svg>
      <div style="padding:5cqw 6cqw 0"><div class="row" style="display:flex;justify-content:space-between"><b>Musa · UBF 123K</b><span style="color:#888">★ 4.9</span></div><div style="color:#888;margin-top:1cqw">Arrives in 3 min · Ntinda → Kololo</div></div>
      <div class="p-cta" style="margin-top:5cqw;background:${p.color}">Confirm · UGX 7,000</div></div></div></div>`;
    if (p.id === 'shamba') return `<div class="mk mk-ph" ${S}><div class="ph"><div class="ph-s">
      <div class="p-top" style="padding-bottom:6cqw"><div style="opacity:.85">Today’s prices</div><div class="p-big" style="font-size:8cqw">Fresh from the farm</div></div>
      <div class="p-grid"><div><b style="background:#f4d35e"></b>Maize<br><span style="color:#888">1,200 / kg</span></div><div><b style="background:#8d5b3c"></b>Beans<br><span style="color:#888">4,500 / kg</span></div><div><b style="background:#5b3a29"></b>Coffee<br><span style="color:#888">9,000 / kg</span></div><div><b style="background:#7bb661"></b>Matooke<br><span style="color:#888">25,000 / bunch</span></div></div>
      <div class="p-cta">Sell my harvest</div></div></div></div>`;
    const side = `<div class="side"><b style="font-size:1.6cqw">${p.name}</b><i class="on"></i><i></i><i></i><i></i></div>`;
    if (p.id === 'clinic') return `<div class="mk mk-dt" ${S}><div class="dt"><div class="dt-s">${side}<div class="main">
      <div class="row"><b style="font-size:2.4cqw">Today’s patients</b><span class="chip">12 booked</span></div>
      <div class="card"><table>${[['Sarah Namutebi', '09:00', 'Checked in'], ['John Okello', '09:30', 'Waiting'], ['Grace Achieng', '10:15', 'Booked'], ['Peter Ssali', '11:00', 'Booked'], ['Ruth Auma', '11:45', 'Booked']].map(r => `<tr><td>${r[0]}</td><td class="muted">${r[1]}</td><td style="text-align:right"><span class="chip">${r[2]}</span></td></tr>`).join('')}</table></div>
      <div class="row"><div class="card" style="flex:1"><span class="muted">Records synced</span><br><b style="font-size:2.6cqw">All up to date</b></div><div class="card" style="flex:1"><span class="muted">Next visit</span><br><b style="font-size:2.6cqw">09:30</b></div></div></div></div></div></div>`;
    if (p.id === 'edu') return `<div class="mk mk-dt" ${S}><div class="dt"><div class="dt-s">${side}<div class="main">
      <div class="row"><b style="font-size:2.4cqw">Term 1 overview</b><span class="chip">P.1 – P.7</span></div>
      <div class="row" style="align-items:stretch"><div class="card" style="flex:2"><span class="muted">Fees collected by week</span><div class="bars" style="margin-top:1.4cqw">${[40, 55, 48, 70, 62, 85, 92, 78].map(h => `<span style="height:${h}%"></span>`).join('')}</div></div>
      <div class="card" style="flex:1"><span class="muted">Report cards</span><br><b style="font-size:3.4cqw">Published</b><br><span class="muted">Parents notified by SMS</span></div></div>
      <div class="card"><table>${[['Amina K.', 'P.6', 'Paid'], ['Brian M.', 'P.4', 'Part paid'], ['Daniel O.', 'P.7', 'Paid']].map(r => `<tr><td>${r[0]}</td><td class="muted">${r[1]}</td><td style="text-align:right"><span class="chip">${r[2]}</span></td></tr>`).join('')}</table></div></div></div></div></div>`;
    return `<div class="mk mk-dt" ${S}><div class="dt"><div class="dt-s">${side}<div class="main" style="display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:1.6cqw">
      <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.2cqw;align-content:start">${['Sugar 1kg', 'Rice 2kg', 'Soap', 'Bread', 'Milk', 'Airtime', 'Salt', 'Oil 1L', 'Tea'].map((n, i) => `<div class="card"><div style="height:5.5cqw;border-radius:.8cqw;background:color-mix(in srgb,var(--pc) ${12 + i * 6}%,#fff);margin-bottom:.8cqw"></div>${n}</div>`).join('')}</div>
      <div class="card" style="display:flex;flex-direction:column;gap:1cqw"><b style="font-size:2cqw">Current sale</b>${[['Sugar 1kg', '5,500'], ['Rice 2kg', '9,000'], ['Oil 1L', '8,000'], ['Bread', '4,000']].map(r => `<div class="row"><span>${r[0]}</span><span>${r[1]}</span></div>`).join('')}<div style="flex:1"></div><div class="row" style="font-size:2.2cqw"><b>Total</b><b>26,500</b></div><div style="background:var(--pc);color:#fff;border-radius:1cqw;padding:1.2cqw;text-align:center;font-weight:600">Pay with mobile money</div></div></div></div></div></div>`;
  }

  // split text into masked words; keeps nested elements and <br>
  function split(el) {
    if (el._w) return el._w;
    const out = [];
    const walk = (node) => {
      [...node.childNodes].forEach((c) => {
        if (c.nodeType === 3) {
          const parts = c.textContent.split(/(\s+)/);
          const frag = document.createDocumentFragment();
          parts.forEach((t) => {
            if (!t) return;
            if (/^\s+$/.test(t)) { frag.appendChild(document.createTextNode(' ')); return; }
            const w = document.createElement('span'); w.className = 'sw';
            const i = document.createElement('span'); i.className = 'si'; i.textContent = t;
            w.appendChild(i); frag.appendChild(w); out.push(i);
          });
          c.replaceWith(frag);
        } else if (c.nodeType === 1 && c.tagName !== 'BR' && !c.classList.contains('sw')) walk(c);
      });
    };
    walk(el);
    el._w = out;
    return out;
  }

  const Atom = { P, mock, split, WA, waIcon, reduce, lenis: null };
  window.Atom = Atom;

  Atom.init = function (o) {
    o = o || {};
    const has = !!(G && window.ScrollTrigger);
    if (has) G.registerPlugin(window.ScrollTrigger);

    // smooth scroll
    if (window.Lenis && !reduce) {
      const l = new window.Lenis({ duration: 1.25, easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)), smoothWheel: true });
      Atom.lenis = l;
      if (has) { l.on('scroll', window.ScrollTrigger.update); G.ticker.add((t) => l.raf(t * 1000)); G.ticker.lagSmoothing(0); }
      else { const raf = (t) => { l.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
    }
    document.addEventListener('click', (e) => {
      const a = e.target.closest('a[href^="#"]');
      if (!a) return;
      const id = a.getAttribute('href');
      const t = id.length > 1 && document.querySelector(id);
      if (!t) return;
      e.preventDefault();
      if (Atom.lenis) Atom.lenis.scrollTo(t, { duration: 1.6, offset: o.navOffset || 0 });
      else t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    });

    // cursor
    if (matchMedia('(hover:hover) and (pointer:fine)').matches && o.cursor !== false) {
      const d = document.createElement('div'); d.className = 'cur';
      const r = document.createElement('div'); r.className = 'cur-r'; r.innerHTML = '<span></span>';
      document.body.append(d, r);
      let mx = innerWidth / 2, my = innerHeight / 2, rx = mx, ry = my;
      addEventListener('mousemove', (e) => { mx = e.clientX; my = e.clientY; d.style.transform = `translate(${mx}px,${my}px) translate(-50%,-50%)`; });
      const loop = () => { rx += (mx - rx) * 0.16; ry += (my - ry) * 0.16; r.style.transform = `translate(${rx}px,${ry}px) translate(-50%,-50%)`; requestAnimationFrame(loop); };
      loop();
      document.addEventListener('mouseover', (e) => {
        const c = e.target.closest('[data-cursor]');
        const h = e.target.closest('a,button');
        r.classList.toggle('big', !!c);
        r.classList.toggle('hov', !c && !!h);
        r.firstChild.textContent = c ? c.dataset.cursor : '';
      });
    }

    // magnetic
    if (has && !reduce) document.querySelectorAll('[data-magnetic]').forEach((el) => {
      const s = parseFloat(el.dataset.magnetic) || 0.35;
      el.addEventListener('mousemove', (e) => {
        const b = el.getBoundingClientRect();
        G.to(el, { x: (e.clientX - b.left - b.width / 2) * s, y: (e.clientY - b.top - b.height / 2) * s, duration: 0.6, ease: 'power3.out' });
      });
      el.addEventListener('mouseleave', () => G.to(el, { x: 0, y: 0, duration: 1.1, ease: 'elastic.out(1,0.35)' }));
    });

    // split + reveals
    document.querySelectorAll('[data-split],[data-intro]').forEach(split);
    const intro = has ? G.timeline({ paused: true }) : null;
    if (has && !reduce) {
      intro.from(document.querySelectorAll('[data-intro] .si'), { yPercent: 118, rotate: 4, duration: 1.4, stagger: 0.06, ease: 'expo.out' }, 0)
        .from('[data-intro-fade]', { y: 40, opacity: 0, duration: 1.4, stagger: 0.1, ease: 'expo.out' }, 0.25);
      document.querySelectorAll('[data-split]').forEach((el) => G.from(el._w, { yPercent: 118, duration: 1.2, stagger: 0.035, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 88%' } }));
      document.querySelectorAll('[data-reveal]').forEach((el) => G.from(el, { y: 70, opacity: 0, duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 90%' } }));
      document.querySelectorAll('[data-stagger]').forEach((el) => G.from(el.children, { y: 60, opacity: 0, duration: 1.2, stagger: 0.08, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 88%' } }));
      document.querySelectorAll('[data-parallax]').forEach((el) => G.to(el, { yPercent: -100 * parseFloat(el.dataset.parallax), ease: 'none', scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true } }));
      document.querySelectorAll('[data-scale-in]').forEach((el) => G.fromTo(el, { clipPath: 'inset(12% 8% 12% 8% round 32px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', ease: 'none', scrollTrigger: { trigger: el, start: 'top 90%', end: 'top 20%', scrub: true } }));
    }
    if (o.intro && intro) o.intro(intro, G);

    // WhatsApp button
    if (o.fab !== false) {
      const f = document.createElement('a');
      f.className = 'fab'; f.href = WA; f.target = '_blank'; f.rel = 'noopener';
      f.innerHTML = waIcon + '<span>Chat with us</span>';
      document.body.appendChild(f);
      addEventListener('scroll', () => f.classList.toggle('on', scrollY > innerHeight * 0.8), { passive: true });
    }

    const nv = document.querySelector('nav');
    if (nv) { const f = () => nv.classList.toggle('scrolled', scrollY > 40); addEventListener('scroll', f, { passive: true }); f(); }

    buildOverlay(has, o);

    // preloader
    const start = () => { if (intro) intro.play(); if (o.ready) o.ready(); };
    if (has && !reduce && o.preloader !== false) {
      const pl = document.createElement('div'); pl.className = 'pl';
      pl.innerHTML = `<div class="pl-bar"></div><div class="pl-w">${o.loaderWord || 'AtomStudio'}</div><div class="pl-n">0</div>`;
      document.body.appendChild(pl);
      if (Atom.lenis) Atom.lenis.stop();
      const n = pl.querySelector('.pl-n'), v = { v: 0 };
      G.timeline()
        .to(v, { v: 100, duration: 1.7, ease: 'power3.inOut', onUpdate: () => { n.textContent = Math.round(v.v); } })
        .to(pl.querySelector('.pl-bar'), { scaleX: 1, duration: 1.7, ease: 'power3.inOut' }, 0)
        .to(pl.children, { yPercent: -40, opacity: 0, duration: 0.6, ease: 'power3.in' }, '+=.1')
        .to(pl, { clipPath: 'inset(0% 0% 100% 0%)', duration: 1.1, ease: 'expo.inOut' }, '-=.2')
        .add(start, '-=.55')
        .add(() => { pl.remove(); if (Atom.lenis) Atom.lenis.start(); });
    } else start();
  };

  function buildOverlay(has, o) {
    const ov = document.createElement('div');
    ov.className = 'ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', 'Project case study');
    ov.innerHTML = `<div class="ov-bg"></div><div class="ov-sc" data-lenis-prevent><div class="ov-top"><span style="font-weight:600">${o.brand || 'AtomStudio'}</span><button class="ov-x" type="button">Close <span aria-hidden="true">✕</span></button></div><div class="ov-in"></div></div>`;
    document.body.appendChild(ov);
    const bg = ov.querySelector('.ov-bg'), sc = ov.querySelector('.ov-sc'), inn = ov.querySelector('.ov-in'), x = ov.querySelector('.ov-x');
    let last = null, busy = false;

    const fill = (p) => {
      const nx = P[(P.indexOf(p) + 1) % P.length];
      inn.innerHTML = `<div class="wrap">
        <p class="ov-note" data-ovi>Sample project — swap in your real work.</p>
        <div data-ovi style="opacity:.65">${p.type} · ${p.year}</div>
        <h2 class="ov-h">${p.name}</h2>
        <dl class="ov-meta" data-ovi><div><dt>Sector</dt><dd>${p.type}</dd></div><div><dt>Services</dt><dd>${p.did.slice(0, 3).join(', ')}</dd></div><div><dt>Stack</dt><dd>${p.stack}</dd></div><div><dt>Year</dt><dd>${p.year}</dd></div></dl>
        <div class="ov-hero" style="--pc:${p.color}" data-ovi>${mock(p)}</div>
        <div class="ov-body" data-ovi><div><h3>The brief</h3><p>${p.brief}</p></div><div><h3>What we built</h3><p>${p.body}</p></div></div>
        <div class="ov-body" data-ovi><div><h3>Scope</h3></div><ul class="ov-li">${p.did.map((d) => `<li>${d}</li>`).join('')}</ul></div>
        <button class="ov-next" type="button" data-next="${nx.id}"><small>Next project</small><b>${nx.name} →</b></button></div>`;
      split(inn.querySelector('.ov-h'));
      sc.scrollTop = 0;
    };
    const animIn = () => {
      if (!has || reduce) return;
      G.from(inn.querySelectorAll('.ov-h .si'), { yPercent: 118, duration: 1.2, stagger: 0.05, ease: 'expo.out' });
      G.from(inn.querySelectorAll('[data-ovi]'), { y: 50, opacity: 0, duration: 1.2, stagger: 0.07, ease: 'expo.out', delay: 0.1 });
    };
    Atom.open = (id) => {
      const p = P.find((q) => q.id === id);
      if (!p || busy) return;
      last = document.activeElement;
      fill(p);
      ov.classList.add('open');
      if (Atom.lenis) Atom.lenis.stop(); else document.documentElement.style.overflow = 'hidden';
      x.focus({ preventScroll: true });
      if (!has || reduce) { bg.style.clipPath = 'none'; return; }
      busy = true;
      G.set(sc, { opacity: 1 });
      G.fromTo(bg, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.05, ease: 'expo.inOut', onComplete: () => { busy = false; } });
      G.delayedCall(0.55, animIn);
    };
    const close = () => {
      if (!ov.classList.contains('open') || busy) return;
      const done = () => { ov.classList.remove('open'); bg.style.clipPath = ''; inn.innerHTML = ''; busy = false; if (Atom.lenis) Atom.lenis.start(); else document.documentElement.style.overflow = ''; if (last) last.focus({ preventScroll: true }); };
      if (!has || reduce) return done();
      busy = true;
      G.timeline().to(sc, { opacity: 0, duration: 0.35, ease: 'power2.in' })
        .to(bg, { clipPath: 'inset(0% 0% 100% 0%)', duration: 0.9, ease: 'expo.inOut' }, '-=.1').add(done);
    };
    x.addEventListener('click', close);
    addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
    ov.addEventListener('click', (e) => {
      const n = e.target.closest('[data-next]');
      if (!n) return;
      const p = P.find((q) => q.id === n.dataset.next);
      if (!has || reduce) { fill(p); return; }
      G.to(sc, { opacity: 0, duration: 0.35, onComplete: () => { fill(p); G.to(sc, { opacity: 1, duration: 0.3 }); animIn(); } });
    });
    document.addEventListener('click', (e) => {
      const t = e.target.closest('[data-project]');
      if (t) { e.preventDefault(); Atom.open(t.dataset.project); }
    });
  }
})();
