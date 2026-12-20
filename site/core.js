/* Atom Dive site core: preloader, smooth scroll, split-text reveals, cursor,
   magnetic buttons, WhatsApp button and the full-screen project case studies.
   Every page calls Atom.init({...}) after GSAP, ScrollTrigger and Lenis load. */
(function () {
  const WA = 'https://wa.me/256700203841';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const G = window.gsap;
  const waIcon = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>';

  // Atom Dive projects
  const P = [
    { id: 'pharmaxis', name: 'PharmAxis', type: 'Healthcare', tags: ['Web', 'Mobile'], year: '2026', color: '#0b2e24', device: 'dt', url: 'https://pharmaxis.shop',
      line: 'The operating system for retail pharmacies',
      brief: 'Retail pharmacies juggle sales, stock in batches with expiry dates, purchasing, dispensing records and the books, usually across paper registers and separate tools that never agree.',
      body: 'One platform for sales, batch inventory, purchasing, dispensing, finance, regulatory records, staff and business reports. The point of sale keeps working offline and syncs when the connection returns, and an Android companion app takes it onto the shop floor.',
      did: ['Product design', 'Web app and installable PWA', 'Offline-first point of sale', 'Android companion app', 'Database, security and reports'], stack: 'Next.js, React Native (Expo), PostgreSQL (Supabase)' },
    { id: 'cvcertify', name: 'CV-Certify', type: 'Careers', tags: ['Web'], year: '2026', color: '#178055', device: 'ph', url: 'https://jamesking-23.github.io/cvcertify/',
      line: 'Resumes recruiters can verify',
      brief: 'Job seekers rewrite the same CV for every application and every country, and recruiters have no quick way to tell whether a document is genuine.',
      body: 'Build one master profile, then generate recruiter-ready, ATS-friendly resumes and cover letters for any country. Every finished resume gets a document ID that a recruiter can check online, without creating an account.',
      did: ['Product design', 'Web app', 'AI writing and ATS scoring', 'Public document verification'], stack: 'JavaScript, PostgreSQL (Supabase), Edge Functions' },
    { id: 'strucal', name: 'StruCal', type: 'Engineering', tags: ['Web', 'Desktop'], year: '2026', color: '#1f4fe0', device: 'dt',
      line: 'Traceable Eurocode calculations for structural engineers',
      brief: 'Structural engineers check beams, columns, slabs and foundations against the Eurocodes, and every number has to be traceable back to a clause and the inputs behind it.',
      body: 'A calculation and verification platform with 26 design modules across concrete, steel, timber, masonry and foundations. One deterministic Rust engine runs both in the browser through WebAssembly and in a native Windows app, so both give the same answer. Each step on the calculation sheet shows its clause, formula and substituted values.',
      did: ['Calculation engine', 'Web workbench', 'Native Windows app', 'Projects, review and approval'], stack: 'Rust, WebAssembly, Next.js, PostgreSQL (Supabase)' },
    { id: 'auditflow', name: 'Audit Flow', type: 'Finance', tags: ['Desktop'], year: '2026', color: '#1e3a5f', device: 'dt',
      line: 'Internal audit reports, written in minutes',
      brief: 'Church internal auditors turned their field notes into long, standardised reports by hand, retyping figures from Excel and formatting every table themselves.',
      body: 'An offline Windows app that turns an auditor’s notes into a finished internal audit report. A finding composer fills in risk, cause and action from a built-in library, tables accept data pasted from Excel, totals calculate themselves, and the report exports to PDF or Word. It saves continuously and updates itself.',
      did: ['Product design', 'Windows desktop app', 'Report engine with PDF and Word export', 'Automatic updates'], stack: 'Electron, React, TypeScript' }
  ];

  function mock(p) {
    const S = `style="--pc:${p.color}"`;
    if (p.id === 'cvcertify') return `<div class="mk mk-ph" ${S}><div class="ph"><div class="ph-s">
      <div class="p-top"><div style="opacity:.85">Document check</div><div class="p-big" style="font-size:8.4cqw">✓ Verified resume</div><div style="margin-top:2cqw;font:600 3.8cqw ui-monospace,monospace;opacity:.9">ID CVC-7F3K-92QD</div></div>
      <div class="p-list">${[['Holder', 'Grace Namuli'], ['Role', 'Senior Accountant'], ['Issued', '12 Nov 2026'], ['Format', 'ATS-friendly · UK']].map(r => `<div class="p-it"><div><small>${r[0]}</small>${r[1]}</div></div>`).join('')}</div>
      <div class="p-cta" style="background:${p.color}">View resume</div></div></div></div>`;
    if (p.id === 'strucal') return `<div class="mk mk-dt" ${S}><div class="dt"><div class="dt-s" style="grid-template-columns:24% minmax(0,1fr) 22%;background:#f4f6fb">
      <div style="padding:1.8cqw;border-right:1px solid #dde2ee;display:flex;flex-direction:column;gap:1.1cqw"><b style="font-size:1.7cqw">RC beam · Design</b>${[['Span', '6.00 m'], ['Width b', '300 mm'], ['Depth h', '500 mm'], ['Concrete', 'C30/37'], ['Steel', 'B500B'], ['Load', '45 kN/m']].map(r => `<div style="display:flex;justify-content:space-between;background:#fff;border:1px solid #dde2ee;border-radius:.6cqw;padding:.8cqw 1cqw"><span style="color:#6b7488">${r[0]}</span><b>${r[1]}</b></div>`).join('')}</div>
      <div style="padding:1.8cqw;display:flex;flex-direction:column;gap:1.2cqw"><div style="display:flex;gap:1cqw"><span style="background:#fff;border:1px solid #dde2ee;border-radius:.6cqw;padding:.5cqw 1.2cqw;font-weight:700">Section</span><span style="color:#6b7488;padding:.5cqw 1.2cqw">Loading</span></div>
        <svg viewBox="0 0 120 100" style="flex:1;width:100%;background:#fff;border:1px solid #dde2ee;border-radius:.8cqw"><rect x="40" y="14" width="40" height="66" fill="#eef1f7" stroke="#10151d" stroke-width=".9"/><g fill="#10151d">${[47, 55.7, 64.3, 73].map(x => `<circle cx="${x}" cy="73" r="2.4"/>`).join('')}<circle cx="47" cy="21" r="1.6"/><circle cx="73" cy="21" r="1.6"/></g><g stroke="${p.color}" stroke-width=".5" fill="${p.color}" font-size="4.6" font-family="monospace"><path d="M40 88h40M40 85v6M80 85v6"/><text x="50" y="96" stroke="none">300</text><path d="M90 14v66M87 14h6M87 80h6"/><text x="92" y="49" stroke="none">500</text></g><text x="44" y="68" font-size="4.4" font-family="monospace" fill="#10151d">4H20</text></svg>
        <div style="background:#fff;border:1px solid #dde2ee;border-radius:.6cqw;padding:1cqw 1.2cqw;font-family:ui-monospace,monospace;font-size:1.25cqw;color:#363f52">6.1(3) · M<sub>Ed</sub> = wL²/8 = 45 × 6.0² / 8 = <b style="color:#10151d">202.5 kNm</b></div></div>
      <div style="padding:1.8cqw;border-left:1px solid #dde2ee;display:flex;flex-direction:column;gap:1.1cqw"><div style="background:#e6f6ee;color:#146646;border-radius:.6cqw;padding:1cqw;text-align:center;font-weight:800;font-size:2cqw">PASS</div>${[['Bending', 0.74], ['Shear', 0.58], ['Deflection', 0.81], ['Crack width', 0.66]].map(r => `<div><div style="display:flex;justify-content:space-between"><span>${r[0]}</span><b>η ${r[1].toFixed(2)}</b></div><div style="height:.6cqw;border-radius:1cqw;background:#e8ebf0;margin-top:.5cqw"><div style="height:100%;width:${r[1] * 100}%;border-radius:1cqw;background:${p.color}"></div></div></div>`).join('')}</div>
      </div></div></div>`;
    if (p.id === 'auditflow') return `<div class="mk mk-dt" ${S}><div class="dt"><div class="dt-s" style="grid-template-columns:22% minmax(0,1fr);grid-template-rows:auto minmax(0,1fr);background:#e9edf3">
      <div style="grid-column:1/-1;background:${p.color};color:#fff;display:flex;gap:2.4cqw;padding:1.2cqw 1.8cqw;font-weight:600">${['File', 'Home', 'Findings', 'Tables', 'Review', 'Export'].map((t, i) => `<span style="${i === 2 ? 'border-bottom:.3cqw solid #fff' : 'opacity:.7'}">${t}</span>`).join('')}</div>
      <div style="padding:1.6cqw;display:flex;flex-direction:column;gap:1cqw;border-right:1px solid #cfd8e3">${[['1 Introduction', 1], ['2 Summary', 1], ['3 Findings', 1], ['4 Income', .6], ['5 Expenditure', .3], ['6 Tithe', 0], ['7 Controls', 0]].map(r => `<div><div style="display:flex;justify-content:space-between"><span>${r[0]}</span><span style="color:#2b4c77">${r[1] === 1 ? '✓' : ''}</span></div><div style="height:.4cqw;background:#cfd8e3;border-radius:1cqw;margin-top:.4cqw"><div style="height:100%;width:${r[1] * 100}%;background:#2b4c77;border-radius:1cqw"></div></div></div>`).join('')}</div>
      <div style="padding:1.6cqw;display:flex;justify-content:center;overflow:hidden"><div style="background:#fff;width:72%;box-shadow:0 .4cqw 1.6cqw rgba(0,0,0,.12);padding:2.6cqw 3cqw;color:#000;font-family:Georgia,serif;font-size:1.15cqw;line-height:1.45"><div style="text-align:center;font-weight:700;font-size:1.7cqw">INTERNAL AUDIT REPORT</div><div style="text-align:center;margin:.6cqw 0 1.8cqw">Local church · Year ended 31 Dec 2025</div><b>3. Findings</b><table style="margin-top:.8cqw;font-size:1.05cqw">${[['3.1', 'Receipts not issued for offerings', 'High'], ['3.2', 'Bank reconciliation not reviewed', 'Medium'], ['3.3', 'Petty cash over limit', 'Low']].map(r => `<tr><td style="border:1px solid #000;padding:.5cqw">${r[0]}</td><td style="border:1px solid #000;padding:.5cqw">${r[1]}</td><td style="border:1px solid #000;padding:.5cqw">${r[2]}</td></tr>`).join('')}</table><div style="margin-top:1.6cqw"><b>4. Income</b></div><div style="display:flex;justify-content:space-between;margin-top:.6cqw"><span>Total income</span><span>UGX 48,260,000</span></div><div style="display:flex;justify-content:space-between"><span>Net surplus</span><span>UGX 6,915,000</span></div></div></div>
      </div></div></div>`;
    const side = `<div class="side"><b style="font-size:1.6cqw">${p.name}</b><i class="on"></i><i></i><i></i><i></i></div>`;
    return `<div class="mk mk-dt" ${S}><div class="dt"><div class="dt-s">${side}<div class="main" style="display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:1.6cqw">
      <div style="display:flex;flex-direction:column;gap:1.2cqw"><div class="row"><b style="font-size:2.2cqw">Point of sale</b><span class="chip" style="background:#e3f3ec">● Works offline</span></div>
      <div class="card"><table>${[['Amoxicillin 500mg caps', 'B-2291 · exp 08/27', '12,000'], ['Paracetamol 500mg tabs', 'B-1840 · exp 03/28', '2,500'], ['ORS sachets × 10', 'B-0932 · exp 11/27', '5,000'], ['Vitamin C 1000mg', 'B-3310 · exp 06/27', '15,000']].map(r => `<tr><td>${r[0]}<br><span class="muted" style="font-size:1.15cqw">${r[1]}</span></td><td style="text-align:right">${r[2]}</td></tr>`).join('')}</table></div>
      <div class="row"><div class="card" style="flex:1"><span class="muted">Today’s sales</span><br><b style="font-size:2.4cqw">UGX 1.84M</b></div><div class="card" style="flex:1"><span class="muted">Expiring in 90 days</span><br><b style="font-size:2.4cqw">7 batches</b></div></div></div>
      <div class="card" style="display:flex;flex-direction:column;gap:1cqw"><b style="font-size:2cqw">Current sale</b>${[['Amoxicillin', '12,000'], ['Paracetamol', '2,500'], ['ORS × 10', '5,000']].map(r => `<div class="row"><span>${r[0]}</span><span>${r[1]}</span></div>`).join('')}<div style="flex:1"></div><div class="row" style="font-size:2.2cqw"><b>Total</b><b>19,500</b></div><div style="background:var(--pc);color:#fff;border-radius:1cqw;padding:1.2cqw;text-align:center;font-weight:600">Charge · Cash or MoMo</div></div></div></div></div></div>`;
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
      pl.innerHTML = `<div class="pl-bar"></div><div class="pl-w">${o.loaderWord || 'Atom Dive'}</div><div class="pl-n">0</div>`;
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
    ov.innerHTML = `<div class="ov-bg"></div><div class="ov-sc" data-lenis-prevent><div class="ov-top"><span style="font-weight:600">${o.brand || 'Atom Dive'}</span><button class="ov-x" type="button">Close <span aria-hidden="true">✕</span></button></div><div class="ov-in"></div></div>`;
    document.body.appendChild(ov);
    const bg = ov.querySelector('.ov-bg'), sc = ov.querySelector('.ov-sc'), inn = ov.querySelector('.ov-in'), x = ov.querySelector('.ov-x');
    let last = null, busy = false;

    const fill = (p) => {
      const nx = P[(P.indexOf(p) + 1) % P.length];
      inn.innerHTML = `<div class="wrap">
                <div data-ovi style="opacity:.65">${p.type} · ${p.year}</div>
        <h2 class="ov-h">${p.name}</h2>
        <dl class="ov-meta" data-ovi><div><dt>Sector</dt><dd>${p.type}</dd></div><div><dt>Services</dt><dd>${p.did.slice(0, 3).join(', ')}</dd></div><div><dt>Stack</dt><dd>${p.stack}</dd></div><div><dt>Year</dt><dd>${p.year}</dd></div></dl>
        ${p.url ? `<a class="ov-live" data-ovi href="${p.url}" target="_blank" rel="noopener">Visit ${p.url.replace(/^https?:\/\//, '').replace(/\/$/, '')} ↗</a>` : ''}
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
