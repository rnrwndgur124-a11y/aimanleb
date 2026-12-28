/* 첫 화면 단추 줄이기: 처음엔 꼭 필요한 것만 보이고, 진행하면 하나씩 열린다. 게임이 다 뜬 뒤에 불러온다.
   숨은 기능은 「메뉴」 안에 그대로 있어서 못 쓰는 기능은 없다. 이미 하던 사람은 전부 열린 채로 시작한다(SV.pdop). */
(() => {
  const W = window, D = document, MV = W.MV; let sv; try { sv = () => SV; if (!MV || !sv() || !sv().idle) return; } catch (e) { return; } if (W.__pdop) return;
  const st = () => { const i = sv().idle; return Math.max(i.st || 0, i.best || 0); }, lv = () => sv().idle.lv || 1, gd = () => sv().gd || 0;
  /* k: 저장 이름 · q: 숨길 것 · ok: 열리는 때 · n: 열렸다고 알려 줄 이름(없으면 조용히) */
  const T = [
    { k: 'def', q: '#idleHud .iup[data-k="d"]', ok: () => gd() >= 3 || lv() >= 5 || st() >= 1, n: '방어력' },
    { k: 'gold', q: '#idleHud .iup[data-k="g"]', ok: () => gd() >= 3 || lv() >= 5 || st() >= 1 },
    { k: 'auto', q: '#clsTab .pdauto', ok: () => gd() >= 3 || st() >= 1 },
    { k: 'quest', q: '#pdRS [data-hp="quest"]', ok: () => gd() >= 4 || st() >= 2, n: '임무' },
    { k: 'att', q: '#pdRS [data-hp="att"]', ok: () => gd() >= 5 || st() >= 3, n: '출석' },
    { k: 'tal', q: '#pdRS [data-hp="tal"]', ok: () => gd() >= 5 || st() >= 4, n: '특성' },
    { k: 'chal', q: '#pdBR .pdupc:not(.pdupa):not(.pduph)', ok: () => gd() >= 7 || st() >= 5, n: '도전' },
    { k: 'gift', q: '#pdHB [data-hb="gift"]', ok: () => st() >= 6, n: '복주머니' },
    { k: 'shop', q: '#pdTopShop', ok: () => st() >= 7, n: '상점', v: 1 },
    { k: 'day', q: '#pdHB [data-ps5]', ok: () => st() >= 8, n: '매일 곡옥' },
    { k: 'fame', q: '#pdBR .pduph', ok: () => st() >= 12, n: '명예의 전당' }
  ];
  const s0 = sv(); if (!s0.pdop) { const old = st() >= 3 || lv() >= 10 || gd() >= 6; s0.pdop = {}; if (old) for (const t of T) s0.pdop[t.k] = 1; }
  const css = D.createElement('style'); css._dk = 1; css._mp = 1; D.head.appendChild(css);
  css.textContent = T.map(t => 'html:not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_) body.pdop-' + t.k + ' ' + t.q + (t.v ? '{visibility:hidden!important;pointer-events:none!important}' : '{display:none!important}')).join('\n') + `
html:not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_) body #lineBar .lsk.pdopH,html:not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_) body #clsTab .pdlk,html:not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_) body #clsTab.pdop1 .c0{display:none!important}
.pdopN{animation:pdopP 1s ease-out 5}@keyframes pdopP{0%,100%{filter:none}40%{filter:brightness(1.6) drop-shadow(0 0 9px #ffd45e)}}`;
  const tell = t => { try { pdSay(t, 2600); } catch (e) {} }; let q = [], lt = 0, gx = '';
  /* 가이드 글이 지금 단추 자리와 달라서 바로잡는다 */
  const gb = D.getElementById('pdGd'), fix = () => { const s = gb.querySelector('small'); if (s && /오른쪽 아래 「도전」/.test(s.textContent)) s.textContent = s.textContent.replace('오른쪽 아래 「도전」', '왼쪽 아래 「도전」'); }; if (gb) { fix(); new MutationObserver(fix).observe(gb, { childList: true, subtree: true, characterData: true }); }
  const covered = () => { if (D.body.classList.contains('playing') && !D.body.classList.contains('idle-on')) return true; const e = D.elementFromPoint(innerWidth * .5, innerHeight * .5); return !!e && e.id !== 'gl' && !e.closest('#idleHud,#hud'); }; /* 창이 열려 있거나 백귀야행 중이면 미룬다 */
  const fight = () => covered() || ['pdArT', 'pdRock', 'pdRkW', 'pdRkT'].some(i => { const e = D.getElementById(i); return e && e.getBoundingClientRect().width > 10 && getComputedStyle(e).visibility !== 'hidden'; }); /* 싸우는 중에는 알림이 보스 이름을 가리므로 끝나고 알린다 */
  const run = quiet => { const o = sv().pdop || (sv().pdop = {}), B = D.body.classList; for (const t of T) { if (!o[t.k] && t.ok()) { o[t.k] = 1; if (!quiet && t.n) q.push(t); } const h = !o[t.k]; if (B.contains('pdop-' + t.k) !== h) B.toggle('pdop-' + t.k, h); }
    D.querySelectorAll('#lineBar .lsk').forEach(e => { const m = /Lv\.(\d+)/.exec(e.dataset.hl || ''), far = e.dataset.h === 'lk' && m && +m[1] > lv(); e.classList.toggle('pdopH', !!far); });
    const c = D.getElementById('clsTab'); if (c) { const one = c.querySelectorAll('[data-c]:not(.pdlk)').length < 2; if (c.classList.contains('pdop1') !== one) c.classList.toggle('pdop1', one); }
    const S = D.getElementById('pdTopShop'), G = D.getElementById('pdTopSet'); if (S && G) { if (o.shop) { if (gx) G.style.translate = gx = ''; } else { const a = S.getBoundingClientRect(), b = G.getBoundingClientRect(), z = b.width / (G.offsetWidth || 1) || 1, d = a.right - b.right; if (a.width && b.width && Math.abs(d) > 1) { gx = (parseFloat(gx) || 0) + d / z + 'px'; G.style.translate = gx; } } }
    if (q.length && Date.now() - lt > 3200 && !D.querySelector('#pdMenu.on') && !fight()) { const t = q.shift(); lt = Date.now(); const e = D.querySelector(t.q); if (e) { e.classList.add('pdopN'); setTimeout(() => e.classList.remove('pdopN'), 5200); } tell('새로 열렸어요: ' + t.n); } };
  run(1); setInterval(run, 700); W.__pdop = { T, run };
})();
