/* 맛보기 전투: 셋이 알아서 싸우고, 누르면 번개, 단추로 필살기 */
(function () {
  var box = document.getElementById('battle'); if (!box) return;
  var cv = box.querySelector('canvas'), g = cv.getContext('2d'), cut = box.querySelector('.cut'), vid = cut.querySelector('video'), cutN = cut.querySelector('b');
  var hudP = box.querySelector('.place'), hudB = box.querySelector('.bar i'), hudC = box.querySelector('.coin b'), btns = [].slice.call(box.querySelectorAll('.ub'));
  var PL = ['경기 · 한양', '전북 · 전주', '경북 · 경주', '제주 · 한라산', '평남 · 양덕', '함남 · 함흥'], ULT = { guk: '국이연', jin: '진량화', mun: '문다람' };
  var load = function (s) { var i = new Image(); i.src = '/img/' + s; return i; };
  var party, mobs, fx, seq, bgs = [], ready = 0, W = 900, H = 420, S = 1, FL = 368;
  var reduce = matchMedia('(prefers-reduced-motion:reduce)').matches, seen = 0, run = !reduce, last = 0;
  var st = 0, kill = 0, NEED = 14, coin = 0, sx = 0, ms = [], ps = [], fs = [], ts = [], shake = 0, fade = 0, spawnT = 0, busy = 0;
  var hero = { gx: 0, ax: 0, mx: 0, gt: 0, gk: 0, at: 0, mt: 0, ga: 0, aa: 0, ma: 0, walk: 0 }, cd = { guk: 1, jin: 1, mun: 1 };
  function size() { var r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); cv.width = r.width * d; cv.height = r.height * d; S = cv.height / H; W = cv.width / S; hero.mx = W * .1 + 18; hero.ax = hero.mx + Math.min(110, W * .15); hero.gx = hero.ax + Math.min(130, W * .18); }
  function start() { if (ready) return; ready = 1; party = load('party.webp'); mobs = load('mobs.webp'); fx = load('fx.webp'); seq = load('fxseq.webp'); bgs[0] = load('bt0.jpg'); size(); addEventListener('resize', size); requestAnimationFrame(loop); }
  function spawn() { var n = 1 + (Math.random() * 3 | 0); for (var i = 0; i < n; i++) ms.push({ k: (Math.random() * 5) | 0, x: W + 50 + i * 62 + Math.random() * 26, hp: 3, mh: 3, t: Math.random() * 9, d: 0, h: 0, v: 46 + Math.random() * 22 }); }
  function hit(m, n, c) { if (m.d) return; m.hp -= n; m.h = .16; ts.push({ x: m.x + Math.random() * 20 - 10, y: FL - 96, s: String((40 + Math.random() * 60 | 0) * n), c: c || '#fff', t: 0 });
    if (m.hp <= 0) { m.d = .001; kill++; var e = 8 + (Math.random() * 9 | 0); coin += e; ts.push({ x: m.x, y: FL - 66, s: '엽전 +' + e, c: '#ffd34d', t: -.12, sm: 1 }); hudC.textContent = coin.toLocaleString(); hudB.style.width = Math.min(100, kill / NEED * 100) + '%'; if (kill >= NEED && !fade) fade = .001; } }
  function boom(x, y, r, s) { fs.push({ x: x, y: y, r: r, s: s || 150, t: 0 }); }
  function near() { var b = null; ms.forEach(function (m) { if (!m.d && (!b || m.x < b.x)) b = m; }); return b; }
  function loop(ts0) { requestAnimationFrame(loop); var dt = Math.min(.05, (ts0 - last) / 1000 || 0); last = ts0; if (!seen || document.hidden) return; if (run && !busy) step(dt); draw(); }
  function step(dt) {
    var n = near(), melee = n && n.x < hero.gx + 96; hero.walk += dt; if (!melee) sx += dt * 92;
    spawnT -= dt; if (spawnT < 0 && ms.length < 9) { spawn(); spawnT = 1.5 + Math.random(); }
    ms.forEach(function (m) { m.t += dt; m.h -= dt; if (m.d) { m.d += dt; return; } if (m.x > hero.gx + 70 + (m.k * 7)) m.x -= dt * (m.v + (melee ? 0 : 92)); });
    ms = ms.filter(function (m) { return m.d < .75; });
    if (hero.ga) { var o = hero.ga; hero.ga += dt; if (o < .36 && hero.ga >= .36) { var c = 0; ms.forEach(function (m) { if (!m.d && m.x < hero.gx + 150 && c < 3) { hit(m, 2, '#ffb04a'); c++; } }); if (c) shake = 3; } if (hero.ga > .62) { hero.ga = 0; hero.gk ^= 1; hero.gt = .22; } } else { hero.gt -= dt; if (melee && hero.gt < 0) hero.ga = .001; }
    if (hero.aa) { o = hero.aa; hero.aa += dt; if (o < .4 && hero.aa >= .4) ps.push({ x: hero.ax + 50, y: FL - 52, k: 0, v: 640 }); if (hero.aa > .64) { hero.aa = 0; hero.at = .55; } } else { hero.at -= dt; if (n && n.x < W + 10 && hero.at < 0) hero.aa = .001; }
    if (hero.ma) { o = hero.ma; hero.ma += dt; if (o < .3 && hero.ma >= .3) ps.push({ x: hero.mx + 50, y: FL - 56, k: 1, v: 430 }); if (hero.ma > .64) { hero.ma = 0; hero.mt = 1.1; } } else { hero.mt -= dt; if (n && n.x < W && hero.mt < 0) hero.ma = .001; }
    ps.forEach(function (p) { p.x += p.v * dt; ms.forEach(function (m) { if (!p.z && !m.d && Math.abs(m.x - p.x) < 26) { p.z = 1; hit(m, 1, p.k ? '#7fd4ff' : '#b6f27a'); boom(m.x, FL - 48, p.k ? 1 : 0, 104); } }); }); ps = ps.filter(function (p) { return !p.z && p.x < W + 60; });
    fs.forEach(function (f) { f.t += dt; }); fs = fs.filter(function (f) { return f.t < .42; });
    ts.forEach(function (t) { t.t += dt; }); ts = ts.filter(function (t) { return t.t < .8; }); shake = Math.max(0, shake - dt * 22);
    for (var k in cd) if (cd[k] < 1) { cd[k] = Math.min(1, cd[k] + dt / 9); btn(k); }
    if (fade) { var a = fade; fade += dt; if (a < .5 && fade >= .5) { st = (st + 1) % PL.length; kill = 0; ms = []; ps = []; hudP.textContent = PL[st]; hudB.style.width = 0; } if (fade > 1.1) fade = 0; }
    if (kill > 5 && !bgs[(st + 1) % 6]) bgs[(st + 1) % 6] = load('bt' + (st + 1) % 6 + '.jpg');
  }
  function btn(k) { btns.forEach(function (b) { if (b.dataset.u === k) { b.style.setProperty('--p', cd[k] * 100 + '%'); b.disabled = cd[k] < 1; } }); }
  function cell(r, i, x) { g.drawImage(party, i * 190, r * 190, 190, 190, Math.round(x - 80), FL - 176, 190, 190); }
  function draw() {
    g.setTransform(S, 0, 0, S, 0, 0); g.imageSmoothingEnabled = true; g.fillStyle = '#16204a'; g.fillRect(0, 0, W, H);
    var b = bgs[st]; if (shake) g.translate((Math.random() - .5) * shake * 2, (Math.random() - .5) * shake);
    if (b && b.naturalWidth) { var bh = H, bw = b.naturalWidth / b.naturalHeight * bh, o = sx % (bw * 2); for (var i = 0; i * bw - o < W; i++) { var x = i * bw - o; if (x + bw < 0) continue; g.save(); if (i % 2) { g.translate(x + bw, 0); g.scale(-1, 1); g.drawImage(b, 0, 0, bw + 1, bh); } else g.drawImage(b, x, 0, bw + 1, bh); g.restore(); } }
    if (!party.naturalWidth) return;
    g.fillStyle = 'rgba(20,14,40,.28)'; [hero.mx, hero.ax, hero.gx].concat(ms.map(function (m) { return m.x; })).forEach(function (x) { g.beginPath(); g.ellipse(x, FL, 34, 7, 0, 0, 7); g.fill(); });
    var w = hero.walk; cell(hero.ma ? 6 : 5, hero.ma ? Math.min(8, hero.ma * 14 | 0) : (w * 9 | 0) % 6, hero.mx); cell(hero.aa ? 4 : 3, hero.aa ? Math.min(8, hero.aa * 14 | 0) : (w * 9 | 0) % 6, hero.ax);
    ms.forEach(function (m) { var r = m.k * 2 + (m.d ? 1 : 0), f = m.d ? 3 + Math.min(5, m.d * 9 | 0) : (m.t * 9 | 0) % 9; g.globalAlpha = m.d > .5 ? Math.max(0, 1 - (m.d - .5) * 4) : 1; if (m.h > 0 && !m.d) g.filter = 'brightness(1.8)'; g.drawImage(mobs, f * 125, r * 125, 125, 125, m.x - 62, FL - 116, 125, 125); g.filter = 'none'; g.globalAlpha = 1; if (!m.d && m.hp < m.mh) { g.fillStyle = '#1b1030'; g.fillRect(m.x - 25, FL - 112, 50, 8); g.fillStyle = '#ff5147'; g.fillRect(m.x - 23, FL - 110, 46 * m.hp / m.mh, 4); } });
    cell(hero.ga ? 1 + hero.gk : 0, hero.ga ? Math.min(8, hero.ga * 14.5 | 0) : (w * 10 | 0) % 8, hero.gx);
    ps.forEach(function (p) { g.drawImage(fx, p.k * 128, 0, 128, 128, p.x - 36, p.y - 36, 72, 72); });
    fs.forEach(function (f) { if (f.l) { g.drawImage(fx, 128, 128, 128, 128, f.x - 90, FL - 250, 180, 250); return; } g.drawImage(seq, Math.min(5, f.t * 14 | 0) * 128, f.r * 128, 128, 128, f.x - f.s / 2, f.y - f.s / 2, f.s, f.s); });
    g.textAlign = 'center'; g.lineJoin = 'round'; ts.forEach(function (t) { if (t.t < 0) return; g.globalAlpha = t.t > .5 ? 1 - (t.t - .5) / .3 : 1; g.font = (t.sm ? 17 : 25) + 'px Jua,sans-serif'; g.lineWidth = 5; g.strokeStyle = '#2a1330'; var y = t.y - t.t * 46; g.strokeText(t.s, t.x, y); g.fillStyle = t.c; g.fillText(t.s, t.x, y); }); g.globalAlpha = 1;
    if (fade) { g.fillStyle = 'rgba(10,8,28,' + (fade < .5 ? fade * 2 : Math.max(0, 1 - (fade - .5) / .6)) + ')'; g.fillRect(-10, -10, W + 20, H + 20); if (fade > .5) { g.fillStyle = '#ffd34d'; g.font = '40px Jua,sans-serif'; g.strokeStyle = '#2a1330'; g.lineWidth = 8; g.strokeText(PL[st], W / 2, H * .4); g.fillText(PL[st], W / 2, H * .4); } }
  }
  function ult(k) { if (cd[k] < 1 || busy) return; start(); run = true; cd[k] = 0; btn(k); busy = 1; vid.src = '/media/' + k + '.mp4'; cutN.textContent = ULT[k] + ' 필살기!'; cut.className = 'cut on'; if (window.KK && KK.on) KK.sfx(); var p = vid.play(); if (p && p.catch) p.catch(function () {});
    setTimeout(function () { cut.className = 'cut'; busy = 0; vid.pause(); shake = 12; var r = { jin: 0, mun: 1, guk: 2 }[k]; for (var i = 0; i < 6; i++) boom(hero.gx + 90 + Math.random() * (W - hero.gx - 90), FL - 40 - Math.random() * 90, r, 190 + Math.random() * 90); ms.forEach(function (m) { if (m.x < W + 30) hit(m, 9, '#ffe14d'); }); }, 1900); }
  btns.forEach(function (b) { b.onclick = function () { ult(b.dataset.u); }; });
  cv.addEventListener('pointerdown', function (e) { run = true; var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W; fs.push({ x: x, y: 0, l: 1, t: .2 }); boom(x, FL - 40, 1, 140); shake = 4; ms.forEach(function (m) { if (Math.abs(m.x - x) < 56) hit(m, 2, '#9fe3ff'); }); });
  new IntersectionObserver(function (e) { seen = e[0].isIntersecting; if (seen) start(); }, { rootMargin: '120px' }).observe(box);
})();
/* 소리(처음엔 꺼짐) · 캐릭터 고르기 · 도 고르기 · 꽃잎 */
window.KK = { on: 0, a: null, sfx: function () { try { var s = new Audio('/media/slash.mp3'); s.volume = .5; s.play(); } catch (e) {} } };
(function () {
  var $ = function (q) { return [].slice.call(document.querySelectorAll(q)); }, b = document.getElementById('snd');
  if (b) b.onclick = function () { KK.on = KK.on ? 0 : 1; if (!KK.a) { KK.a = new Audio('/media/bgm.mp3'); KK.a.loop = true; KK.a.volume = .35; } KK.on ? KK.a.play().catch(function () {}) : KK.a.pause(); b.setAttribute('aria-pressed', !!KK.on); b.textContent = KK.on ? '음악 끄기' : '음악 켜기'; };
  document.addEventListener('visibilitychange', function () { if (KK.a && KK.on) document.hidden ? KK.a.pause() : KK.a.play().catch(function () {}); });
  $('.pick button').forEach(function (x) { x.onclick = function () { $('.pick button').forEach(function (y) { y.setAttribute('aria-pressed', y === x); }); $('.hero-v').forEach(function (v) { var on = v.dataset.h === x.dataset.h, m = v.querySelector('video'); v.classList.toggle('on', on); if (m) { if (on) { m.preload = 'auto'; m.play().catch(function () {}); } else m.pause(); } }); }; });
  var pv = $('.hero-v.on video')[0]; if (pv && !matchMedia('(prefers-reduced-motion:reduce)').matches) new IntersectionObserver(function (e) { var v = $('.hero-v.on video')[0]; if (v) e[0].isIntersecting ? v.play().catch(function () {}) : v.pause(); }).observe(document.querySelector('.select'));
  $('.map button').forEach(function (x) { x.onclick = function () { $('.map button').forEach(function (y) { y.setAttribute('aria-pressed', y === x); }); $('.pv').forEach(function (v) { v.classList.toggle('on', v.dataset.v === x.dataset.p); }); }; });
})();
