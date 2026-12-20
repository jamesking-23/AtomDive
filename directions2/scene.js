/* AtomStudio round 2: the shared intro. A layered-hills landscape with a sun, drawn on a canvas,
   themed per page. Atom.scene(canvas, cfg) returns a state object the page animates (rise, scroll). */
(function () {
  const Atom = window.Atom;
  Atom.LOGO = '<span class="logo"><b>~/</b>atomstudio</span>';

  Atom.scene = function (cv, cfg) {
    const cx = cv.getContext('2d');
    const S = { rise: 0, scroll: 0, mx: 0, my: 0 };
    let W = 0, H = 0, dpr = 1;
    const size = () => { dpr = Math.min(devicePixelRatio, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = Math.max(1, W * dpr); cv.height = Math.max(1, H * dpr); };
    size(); new ResizeObserver(size).observe(cv);
    const n = cfg.layers.length, top = cfg.top ?? .58, bot = cfg.bottom ?? .9;
    const layers = cfg.layers.map((c, i) => ({ c, y: top + (bot - top) * (i / Math.max(1, n - 1)), a: 70 - i * 6, f: 1.3 + i * .7, s: i + 1 + (cfg.seed || 0), p: .1 + i * .18 }));
    const hill = (x, L) => Math.sin(x * L.f + L.s) * .55 + Math.sin(x * L.f * 2.3 + L.s * 3) * .28 + Math.sin(x * L.f * 5.1 + L.s * 7) * .12;
    const rnd = (k => () => (k = (k * 16807) % 2147483647) / 2147483647)(7 + (cfg.seed || 0));
    const birds = cfg.birds ? Array.from({ length: 7 }, () => ({ x: rnd(), y: .16 + rnd() * .2, s: .6 + rnd() * .7, v: .00025 + rnd() * .0003, ph: rnd() * 6 })) : [];
    const stars = Array.from({ length: cfg.stars || 0 }, () => ({ x: rnd(), y: rnd() * .6, r: .4 + rnd() * 1.3, ph: rnd() * 6 }));
    let smx = 0, smy = 0;
    addEventListener('pointermove', e => { S.mx = e.clientX / innerWidth - .5; S.my = e.clientY / innerHeight - .5; });
    const reduce = Atom.reduce;

    const sunPos = () => {
      const p = cfg.path || 'rise', k = S.scroll, r = S.rise;
      if (p === 'set') return [W * (cfg.sunX ?? .7), H * (.34 + k * .44 - r * .5)];
      if (p === 'cross') { const u = .82 - k * .64; return [W * u, H * (.62 - Math.sin(u * Math.PI) * .42 - r * .5)]; }
      return [W * (cfg.sunX ?? .7), H * ((cfg.sunBase ?? .74) - (k + r) * .42)];
    };

    const draw = (ms) => {
      const t = reduce ? 0 : ms / 1000;
      smx += (S.mx - smx) * .05; smy += (S.my - smy) * .05;
      cx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const g = cx.createLinearGradient(0, 0, 0, H);
      cfg.sky.forEach((c, i) => g.addColorStop(i / (cfg.sky.length - 1), c));
      cx.fillStyle = g; cx.fillRect(0, 0, W, H);
      stars.forEach(s => { cx.globalAlpha = .35 + .65 * Math.abs(Math.sin(t * .8 + s.ph)); cx.fillStyle = cfg.starColor || '#fff'; cx.fillRect(s.x * W, s.y * H, s.r, s.r); });
      cx.globalAlpha = 1;
      const [sx, sy] = sunPos(), sr = Math.min(W, H) * (cfg.sunR ?? .16);
      if (cfg.rays) {
        cx.save(); cx.translate(sx, sy); cx.rotate(t * .05);
        cx.fillStyle = cfg.rays;
        for (let i = 0; i < 18; i++) { cx.rotate(Math.PI / 9); cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(Math.max(W, H), -40); cx.lineTo(Math.max(W, H), 40); cx.fill(); }
        cx.restore();
      }
      const glow = cx.createRadialGradient(sx, sy, 0, sx, sy, sr * 3.4);
      glow.addColorStop(0, cfg.glow || 'rgba(255,240,180,.9)'); glow.addColorStop(1, 'rgba(255,240,180,0)');
      cx.fillStyle = glow; cx.fillRect(0, 0, W, H);
      cx.fillStyle = cfg.sun; cx.beginPath(); cx.arc(sx, sy, sr, 0, 7); cx.fill();
      if (cfg.moon) { cx.fillStyle = cfg.sky[0]; cx.beginPath(); cx.arc(sx + sr * .38, sy - sr * .18, sr * .9, 0, 7); cx.fill(); }
      if (cfg.equator) {
        cx.strokeStyle = cfg.equator; cx.lineWidth = 1; cx.setLineDash([6, 8]); cx.lineDashOffset = -t * 20;
        cx.beginPath(); cx.moveTo(0, H * .5); cx.lineTo(W, H * .5); cx.stroke(); cx.setLineDash([]);
        cx.font = '600 11px "JetBrains Mono",monospace'; cx.fillStyle = cfg.equator; cx.fillText('0°00′00″ — THE EQUATOR, 72 KM FROM KAMPALA', 20, H * .5 - 10);
      }
      cx.strokeStyle = cfg.birds || '#000'; cx.lineWidth = 2; cx.lineCap = 'round';
      birds.forEach(b => {
        if (!reduce) b.x = (b.x + b.v) % 1.1;
        const bx = (b.x - .05) * W, by = b.y * H + Math.sin(t + b.ph) * 6, w = 9 * b.s, fl = Math.sin(t * 6 + b.ph) * 4;
        cx.beginPath(); cx.moveTo(bx - w, by - fl); cx.quadraticCurveTo(bx - w / 2, by - w / 2, bx, by); cx.quadraticCurveTo(bx + w / 2, by - w / 2, bx + w, by - fl); cx.stroke();
      });
      const horizon = cfg.lake ? H * (1 - cfg.lake) : H;
      layers.forEach((L, i) => {
        const off = smx * L.p * 120 + t * .02 * (i + 1);
        const base = (cfg.lake ? horizon - (1 - i / Math.max(1, n - 1)) * H * .15 - H * .015 : H * L.y) + H * S.scroll * L.p * .12 + smy * L.p * 14;
        cx.fillStyle = L.c; cx.beginPath(); cx.moveTo(0, horizon);
        for (let x = 0; x <= W + 8; x += 8) cx.lineTo(x, base - hill(x / W * 3 + off * .01, L) * L.a * (cfg.lake ? .55 : 1));
        cx.lineTo(W, horizon); cx.closePath(); cx.fill();
        if (cfg.mist && (i === 1 || i === 2)) {
          const mg = cx.createLinearGradient(0, base - 60, 0, base + 40);
          mg.addColorStop(0, 'rgba(255,255,255,0)'); mg.addColorStop(.6, cfg.mist); mg.addColorStop(1, 'rgba(255,255,255,0)');
          cx.fillStyle = mg; cx.fillRect(0, base - 60, W, 100);
        }
      });
      if (cfg.lake) {
        // mirror the landscape into the water, row by row, with a ripple
        cx.setTransform(1, 0, 0, 1, 0, 0);
        const hz = Math.floor(horizon * dpr), step = 2 * dpr;
        for (let y = hz; y < H * dpr; y += step) {
          const src = hz - (y - hz) * 1.05; if (src < 0) break;
          const off = Math.sin(y * .045 / dpr + t * 2) * (2 + (y - hz) / dpr * .03) * dpr;
          cx.drawImage(cv, 0, src, W * dpr, step, off, y, W * dpr, step);
        }
        cx.setTransform(dpr, 0, 0, dpr, 0, 0);
        const wg = cx.createLinearGradient(0, horizon, 0, H);
        wg.addColorStop(0, cfg.water[0]); wg.addColorStop(1, cfg.water[1]);
        cx.fillStyle = wg; cx.fillRect(0, horizon, W, H - horizon);
        cx.strokeStyle = 'rgba(255,255,255,.35)'; cx.lineWidth = 1;
        for (let i = 0; i < 14; i++) { const yy = horizon + (H - horizon) * ((i * .37 + t * .02) % 1), ww = 30 + i * 9, xx = (i * 211 + t * 12) % W; cx.beginPath(); cx.moveTo(xx, yy); cx.lineTo(xx + ww, yy); cx.stroke(); }
      }
      requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);

    S.bind = (hero) => {
      const G = window.gsap;
      if (!G || !window.ScrollTrigger) return;
      G.to(S, { scroll: 1, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: true } });
      const nav = document.querySelector('nav.top');
      if (nav) window.ScrollTrigger.create({ trigger: hero, start: 'bottom top+=70', onEnter: () => nav.classList.add('dk'), onLeaveBack: () => nav.classList.remove('dk') });
      const ht = hero.querySelector('.ht');
      if (ht) G.to(ht, { yPercent: -18, opacity: .0, ease: 'none', scrollTrigger: { trigger: hero, start: '35% top', end: 'bottom bottom', scrub: true } });
    };
    return S;
  };
})();
