/* 가방 알아보기(회장님 12-28 20:29 "저말 적용시켜 · 해소시켜줘", 친구 말: "뭐가 쌓였는지 눈에 안 띈다 · 같은 건 숫자가 뜨거나, 새로 들어오면 NEW가 장비에도 카테고리에도 뜨면 바로 알아본다")
   · 새로 들어온 장비·소비템에 빨간 NEW, 맨 앞줄로 올림 · 장비/소비/전체/전사/궁수/마법사 탭과 왼쪽 칸·사람 단추에 새로 온 개수 · 똑같은 장비는 한 칸에 모아 ×개수
   · 「봤다」는 그 갈래를 화면에 띄운 뒤 가방을 닫을 때 적는다(SV.pdnw). 안 열어 본 갈래의 NEW는 남는다. 장비 자체(SV.inv)는 건드리지 않는다 */
(() => { 'use strict'; const W = window, D = document; try { if (!W.MV || !SV || W.__nw) return; } catch (e) { return; }
  const X = W.__nw = { on: 1, err: '' }, H = 'html' + ':not(#_)'.repeat(18) + ' body #bagPop ', CL = ['sw', 'gu', 'mu'], cls = i => (CL.indexOf(i && i.c) < 0 ? 'sw' : i.c);
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = `
html body #awayPop{z-index:96!important}
${H}.pdgr9 .cl{position:relative!important}
${H}.pdgr9 .cl.pdnwh{display:none!important}
${H}i.pdnwb{position:absolute!important;left:-1px!important;bottom:-1px!important;top:auto!important;right:auto!important;z-index:4;margin:0!important;padding:0 3px!important;height:13px!important;line-height:13px!important;border-radius:3px 6px 3px 6px!important;background:#e8261c!important;color:#fff!important;-webkit-text-fill-color:#fff;font:italic 800 9.5px/13px PTD,Pretendard,"Noto Sans KR",sans-serif!important;letter-spacing:.2px!important;text-shadow:none!important;box-shadow:0 0 0 1px rgba(255,255,255,.55),0 0 8px rgba(255,60,40,.8)!important;pointer-events:none;width:auto!important}
${H}em.pdnwc{position:absolute!important;right:1px!important;bottom:0!important;left:auto!important;top:auto!important;z-index:4;margin:0!important;padding:0 3px!important;height:15px!important;border-radius:4px!important;background:rgba(10,9,12,.82)!important;color:#fff!important;-webkit-text-fill-color:#fff;font:800 11.5px/15px PTD,Pretendard,"Noto Sans KR",sans-serif!important;letter-spacing:-.2px!important;text-shadow:none!important;pointer-events:none;width:auto!important}
${H}.cl:has(>.pdnwb)>em.pdnwc{bottom:13px!important}
${H}.cl.stk>i.pdnwb{bottom:auto!important;top:-1px!important;left:auto!important;right:-1px!important}
${H}i.pdnwd{position:absolute!important;right:-4px!important;top:-6px!important;left:auto!important;bottom:auto!important;z-index:5;box-sizing:border-box!important;min-width:16px!important;width:auto!important;height:16px!important;margin:0!important;padding:0 4px!important;border-radius:8px!important;background:#e8261c!important;color:#fff!important;-webkit-text-fill-color:#fff;font:800 10.5px/16px PTD,Pretendard,"Noto Sans KR",sans-serif!important;font-style:normal!important;letter-spacing:-.2px!important;text-align:center!important;text-shadow:none!important;box-shadow:0 0 0 1.5px #1a181a!important;pointer-events:none}
${H}.pdgr9 .pdnwt{grid-column:1/-1!important;box-sizing:border-box!important;display:flex!important;align-items:center!important;gap:6px!important;width:100%!important;height:19px!important;min-height:0!important;aspect-ratio:auto!important;margin:0!important;padding:0 2px!important;border:0!important;background:none!important;color:#ffb3a8!important;-webkit-text-fill-color:currentColor;font:800 12px/19px PTD,Pretendard,"Noto Sans KR",sans-serif!important;letter-spacing:-.2px!important;pointer-events:none}
${H}.pdgr9 .pdnwt.old{color:#b9b4ac!important}
${H}.pdgr9 .pdnwt::after{content:"";flex:1;height:1px;background:currentColor;opacity:.35}
${H}.pdgr9 .cl:has(>.pdnwb){outline:1.5px solid #ff5a45!important;outline-offset:-1px}
${H}.pdtabs>[data-bt],${H}.pdcls9>[data-bc],${H}.bl [data-who],${H}.bl .es{position:relative;overflow:visible!important}
${H}.pdtabs,${H}.pdcls9{overflow:visible!important}
${H}.bl [data-who] i.pdnwd{top:2px!important;right:2px!important;box-shadow:none!important}
${H}.bl .es i.pdnwd{right:auto!important;left:50%!important;margin-left:12px!important;top:-4px!important}`;
  (D.head || D.documentElement).appendChild(st);
  /* 장비 번호 앞 여덟 자리가 들어온 때다 */
  const born = it => { const v = parseInt(String((it && it.id) || '').slice(0, 8), 36); return v > 179e10 && v < Date.now() + 6e4 ? v : 0; };
  const goods = () => ({ scr: +(SV.idle && SV.idle.scr) || 0, pot: +SV.potTk || 0, tk1: +SV.talTk1 || 0, tk5: +SV.talTk5 || 0, tk60: +SV.talTk || 0 });
  const mem = () => { let m = SV.pdnw; const now = Date.now(); if (!m || typeof m !== 'object' || !m.t || typeof m.t !== 'object') { const t = (SV.inv || []).length > 1 ? now : 1; m = SV.pdnw = { t: { sw: t, gu: t, mu: t }, c: goods() }; }
    if (!m.c || typeof m.c !== 'object') m.c = goods(); for (const c of CL) if (!(m.t[c] > 0) || m.t[c] > now + 6e4) m.t[c] = now; return m; };
  const fresh = (it, m) => !!it && born(it) > m.t[cls(it)];
  const gNew = m => { const g = goods(), o = {}; for (const k in g) { const w = +m.c[k] || 0; if (g[k] > w) o[k] = g[k] - w; else if (g[k] < w) m.c[k] = g[k]; } if (MV.NOSCR) { delete o.scr; delete o.pot; } return o; };
  MV.nwN = () => { try { const m = mem(); let n = 0; for (const it of SV.inv || []) if (fresh(it, m)) n++; return n + Object.keys(gNew(m)).length; } catch (e) { X.err = String(e); return 0; } };
  let POP = null, seen = {}, gSeen = null;
  const pin = (e, n) => { if (!e || !(n > 0)) return; const i = D.createElement('i'); i.className = 'pdnwd'; i.textContent = n > 99 ? '99+' : n; e.appendChild(i); };
  const dec = () => { const br = POP.querySelector('.bx>.br'), bl = POP.querySelector('.bx>.bl'); if (!br || br._nw) return; br._nw = 1;
    const m = mem(), inv = SV.inv || [], by = new Map(inv.map(i => [String(i.id), i])), tb = MV._bagTab || 0, cf = MV._bagCls || 'all', now = Date.now(), open = POP.classList.contains('on') || X.opening;
    const nw = inv.filter(i => fresh(i, m)), gn = gNew(m), N = { all: nw.length, sw: 0, gu: 0, mu: 0 }; for (const i of nw) N[cls(i)]++;
    const grid = br.querySelector('.pdgr9 .grid');
    if (tb === 0 && grid) { const cells = [...grid.children].filter(e => e.dataset && e.dataset.eq), worn = new Set(); for (const x of MV.BAGCH || []) { try { const E = MV.EQ(x.k) || {}; for (const s in E) worn.add(String(E[s])); } catch (e) {} }
      const G = new Map(), first = []; for (const e of cells) { const it = by.get(e.dataset.eq); if (!it) continue; const plain = !MV._bagInh && !worn.has(String(it.id)) && (it.lv || 1) <= 1 && !it.st && !it.rs && !it.lk && !(it.pt && it.pt.length); const k = plain ? [it.n, it.r, it.s, cls(it)].join('|') : '#' + it.id; let g = G.get(k); if (!g) G.set(k, g = { L: [], nw: 0 }); g.L.push(e); if (fresh(it, m)) g.nw++; }
      let hid = 0; for (const g of G.values()) { const pick = g.L.find(e => e.dataset.eq === String(MV._bagTip) || e.dataset.eq === String(MV._bagSel)) || g.L[0]; for (const e of g.L) if (e !== pick) { e.classList.add('pdnwh'); hid++; }
        if (g.L.length > 1) { const c = D.createElement('em'); c.className = 'pdnwc'; c.textContent = '×' + g.L.length; pick.appendChild(c); }
        if (g.nw) { const b = D.createElement('i'); b.className = 'pdnwb'; b.textContent = g.L.length > 1 ? '+' + g.nw : 'NEW'; pick.appendChild(b); first.push(pick); } }
      if (first.length && !MV._bagInh) { /* 12-29 14:05 친구 말 "개수랑 알림은 떠 있는데 뭐가 더 많아지고 뭐가 추가된 건지 모르겠다": 새것끼리 제목 줄 아래 따로 모으고, 겹친 칸에는 몇 개 늘었는지 +개수 */
        const hd = (t, c) => { const e = D.createElement('div'); e.className = 'pdnwt' + c; e.textContent = t; return e; }, nn = cells.reduce((a, e) => { const it = by.get(e.dataset.eq); return a + (it && fresh(it, m) ? 1 : 0); }, 0); grid.prepend(hd('새로 들어온 장비 ' + nn + '개', ''), ...first, hd('가지고 있던 장비', ' old')); setTimeout(X.rows, 0); }
      const vis = grid.querySelectorAll('.cl').length - hid; if (hid && vis < 42) { const f = D.createDocumentFragment(); for (let i = vis; i < 42; i++) { const e = D.createElement('div'); e.className = 'cl emp'; f.appendChild(e); } grid.appendChild(f); }
      if (open) for (const c of cf === 'all' ? CL : [cf]) seen[c] = now; }
    if (tb === 1 && grid) { for (const e of grid.querySelectorAll('[data-scr]')) if (gn[e.dataset.scr]) { const b = D.createElement('i'); b.className = 'pdnwb'; b.textContent = '+' + gn[e.dataset.scr]; e.appendChild(b); } if (open) gSeen = goods(); }
    pin(br.querySelector('.pdtabs>[data-bt="0"]'), N.all); pin(br.querySelector('.pdtabs>[data-bt="1"]'), Object.keys(gn).length);
    for (const e of br.querySelectorAll('.pdcls9>[data-bc]')) pin(e, N[e.dataset.bc]);
    if (bl) { const ch = MV.BAGCH || [], who = ch.find(x => x.k === MV._bagWho && (!MV.chJoined || MV.chJoined(x.k))) || ch[0]; for (const e of bl.querySelectorAll('[data-who]')) { const x = ch.find(q => q.k === e.dataset.who); if (x) pin(e, N[x.c]); }
      if (who) { const S = {}; for (const i of nw) if (cls(i) === who.c) S[i.s] = (S[i.s] || 0) + 1; for (const e of bl.querySelectorAll('.es')) { const a = (e.style.gridArea || '').split('/')[0].trim(); if (S[a]) pin(e, S[a]); } } } };
  const shut = () => { if (!Object.keys(seen).length && !gSeen) return; try { const m = mem(); for (const c in seen) m.t[c] = Math.max(m.t[c], seen[c]); if (gSeen) m.c = gSeen; seen = {}; gSeen = null; save(); } catch (e) { X.err = String(e); } };
  const hook = () => { const p = D.getElementById('bagPop'), bx = p && p.querySelector('.bx'); if (!bx) return; clearInterval(T); POP = p; let was = p.classList.contains('on');
    new MutationObserver(() => { try { dec(); } catch (e) { X.err = String(e); } }).observe(bx, { childList: true });
    new MutationObserver(() => { const on = p.classList.contains('on'); if (on === was) return; was = on; if (on) { const tb = MV._bagTab || 0, cf = MV._bagCls || 'all', now = Date.now(); if (tb === 0) for (const c of cf === 'all' ? CL : [cf]) seen[c] = now; else if (tb === 1) gSeen = goods(); } else shut(); }).observe(p, { attributes: true, attributeFilter: ['class'] }); };
  /* 제목 줄이 장비 칸만큼 높아지지 않게 줄 높이를 따로 정한다(칸 높이는 게임이 화면 너비에서 셈해 넣는다) */
  X.rows = () => { const g = POP && POP.classList.contains('on') && POP.querySelector('.pdgr9 .grid'); if (!g || !g.querySelector('.pdnwt')) return; const s = getComputedStyle(g), h = (s.gridAutoRows || '').split(' ')[0], c = s.gridTemplateColumns.split(' ').length || 7; const n = [...g.children].filter(e => !e.classList.contains('pdnwh')).findIndex(e => e.classList.contains('old')) - 1; if (!(n > 0) || !/px$/.test(h)) return; const v = '20px repeat(' + Math.ceil(n / c) + ',' + h + ') 20px'; if (g._r !== v) { g._r = v; g.style.setProperty('grid-template-rows', v, 'important'); } };
  setInterval(() => { try { X.rows(); } catch (e) { X.err = String(e); } }, 250);
  const T = setInterval(hook, 400); hook(); try { mem(); } catch (e) { X.err = String(e); }
  X.dec = () => { if (POP) dec(); };
})();
