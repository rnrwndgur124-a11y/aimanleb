/* 저장 지키기 ①: 게임보다 먼저 돈다. 저장이 사라졌거나 깨졌으면 폰 안에 따로 둔 사본으로 되살린 뒤 게임을 켠다.
   사본은 두 곳에 둔다: localStorage 「pd_bk」(바로 읽힘) · IndexedDB 「pdbk」(localStorage 가 통째로 지워졌을 때).
   이용자가 설정에서 「진행 상황 초기화」를 두 번 눌러 지운 때에는 되살리지 않고 사본도 지운다. */
/* 화면 맨 위 알림 한 줄. 게임의 알림(toast)은 화면을 깔끔하게 하려고 꺼 두어서, 꼭 봐야 하는 말은 이것으로 보인다 */
/* 12-27 14:34 회장님 "로딩 중인 창에 뭘 뜨게 왜 해 놔 · 얻는 것도 로딩창 없어지면 나오게": 시작 화면(#pdStart)이 떠 있는 동안 ① 시작 화면을 맨 위에 두고 ② 싸움을 멈춰 두어 얻는 것·레벨 오름이 뒤에서 지나가지 않게 하고 ③ 알림 말은 모았다가 화면이 걷힌 뒤 하나씩 보여 준다 */
/* 12-28 19:41 회장님 "처음에 게임 시작할 때 브금만 나오게 · 칼질 소리가 왜 나와 · 화면 켜지고 나오게": 시작 화면(#pdStart)이 떠 있는 동안 효과음·목소리는 소리문을 닫아 둔다(배경음악은 audio 태그라 그대로 나온다). 싸움터가 보이면 0.25초에 걸쳐 연다.
   소리가 아직 잠긴 때(폰은 처음 손을 대기 전까지 잠겨 있다)에 쌓인 효과음이 손을 대는 순간 한꺼번에 터지는 것도 막는다 */
(() => { try { const W = window, D = document, P = W.AudioNode && W.AudioNode.prototype; if (!P || !P.connect) return; const con = P.connect, M = new Map(), off = c => !!(W.OfflineAudioContext && c instanceof W.OfflineAudioContext); let open = 0, seen = 0; const t0 = Date.now();
  const gate = c => { let g = M.get(c); if (!g) { g = c.createGain(); g.gain.value = 0; con.call(g, c.destination); M.set(c, g); } return g; };
  P.connect = function (d) { try { const c = this.context; if (!open && c && d === c.destination && !off(c)) { const a = Array.prototype.slice.call(arguments); a[0] = gate(c); return con.apply(this, a); } } catch (e) {} return con.apply(this, arguments); };
  const go = () => { if (open) return; open = 1; P.connect = con; M.forEach((g, c) => { try { g.gain.setValueAtTime(0, c.currentTime); g.gain.linearRampToValueAtTime(1, c.currentTime + .25); } catch (e) { try { g.gain.value = 1; } catch (x) {} } }); };
  const hush = n => { try { const c = n.context; if (c && c.state !== 'running' && !n.loop && !off(c)) n.disconnect(); } catch (e) {} };
  for (const K of ['AudioBufferSourceNode', 'OscillatorNode']) { const Q = W[K] && W[K].prototype; if (!Q || !Q.start) continue; const st0 = Q.start; Q.start = function () { hush(this); return st0.apply(this, arguments); }; }
  const tm = setInterval(() => { const e = D.getElementById('pdStart'), n = Date.now(); if (e) { seen = n; if (n - t0 < 180000) return; } else if (!seen && D.readyState === 'loading' && n - t0 < 8000) return; else if (seen && n - seen < 300) return; clearInterval(tm); go(); }, 100);
  W.__sg = () => ({ open, n: M.size, v: [...M.values()].map(g => +g.gain.value.toFixed(2)) }); } catch (e) {} })();
(() => { const W = window, D = document, st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = '#pdStart{z-index:2147483647!important}'; (D.head || D.documentElement).appendChild(st); const L = W.__ld = { q: [], on: 1 }; let held = 0, seen = 0, t0 = 0;
  const tm = setInterval(() => { const e = D.getElementById('pdStart'); if (e) seen = 1; if (!e && !seen && Date.now() - (t0 || (t0 = Date.now())) < 8000 && D.readyState === 'loading') return; let G = null; try { G = W.__G && W.__G(); } catch (x) {}
    if (e) { if (G && G.idle && !G.paused) { G.paused = 1; held = G; } return; }
    clearInterval(tm); L.on = 0; if (held) { held.paused = 0; held = 0; } const A = L.q.splice(0).slice(-4); A.forEach((x, i) => setTimeout(() => W.pdSay(x[0], x[1]), 700 + i * 2600)); }, 100); })();
window.pdSay = (t, ms) => { if (window.__ld && window.__ld.on) { window.__ld.q.push([t, ms]); return; } const D = document; let e = D.getElementById('pdSay'); if (!e) { e = D.createElement('div'); e.id = 'pdSay'; e.style.cssText = 'position:fixed;left:50%;top:17%;transform:translate(-50%,-8px);z-index:2147483200;max-width:86vw;padding:9px 20px;border-radius:22px;background:rgba(24,20,24,.94);border:1px solid #c9a34a;color:#fff4d2;font-weight:800;font-size:15.5px;line-height:1.35;text-align:center;word-break:keep-all;pointer-events:none;opacity:0;transition:opacity .18s,transform .18s;box-shadow:0 4px 14px rgba(0,0,0,.5)'; (D.body || D.documentElement).appendChild(e); } /* 4초 이상 보이는 말(결제·기록)은 다른 알림이 덮지 못한다 */ const n9 = Date.now(); if ((ms || 0) < 4000 && e.__hold > n9) return; e.__hold = (ms || 0) >= 4000 ? n9 + ms : 0; const f = D.getElementById('pdGd'); if (f && !e.__f) { e.__f = 1; e.style.fontFamily = getComputedStyle(f).fontFamily; } e.textContent = t; e.style.opacity = 1; e.style.transform = 'translate(-50%,0)'; clearTimeout(e.__t); e.__t = setTimeout(() => { e.style.opacity = 0; e.style.transform = 'translate(-50%,-8px)'; }, ms || 2400); };
(() => {
  const W = window, L = W.localStorage, MAIN = 'bgy_save_v2', BK = 'pd_bk', own = k => k === BK || k === 'pd_dprc' || /^pd_bk/.test(k), mine = k => /^(bgy_|pd_)/.test(k) && !own(k);
  const S = W.__sav = { note: [], MAIN, BK };
  const ok = t => { if (!t) return null; try { const s = JSON.parse(t); return s && typeof s === 'object' && s.idle && typeof s.idle === 'object' ? s : null; } catch (e) { return null; } };
  const rank = s => s && s.idle ? (+s.idle.st || 0) * 1000 + Math.min(999, +s.idle.lv || 0) : -1;
  const pack = () => { const k = {}; for (let i = 0; i < L.length; i++) { const n = L.key(i); if (n && mine(n)) k[n] = L.getItem(n); } return { t: Date.now(), k }; };
  const slim = p => { const k = {}; for (const n in p.k) if (!/^bgy_sv2_bak/.test(n)) k[n] = p.k[n]; return { t: p.t, k }; };
  const put = p => { for (const n in p.k) if (mine(n)) L.setItem(n, p.k[n]); };
  const good = p => p && p.k && ok(p.k[MAIN]) ? p : null;
  /* IndexedDB: 이름표 now(1분마다) · d0(오늘 처음) · d1(어제) */
  let db0; const db = () => db0 || (db0 = new Promise((y, n) => { try { const r = indexedDB.open('pdbk', 1); r.onupgradeneeded = () => r.result.createObjectStore('s'); r.onsuccess = () => y(r.result); r.onerror = () => n(r.error); setTimeout(() => n('늦음'), 4000); } catch (e) { n(e); } }));
  const ig = k => db().then(d => new Promise((y, n) => { const q = d.transaction('s').objectStore('s').get(k); q.onsuccess = () => y(q.result); q.onerror = () => n(q.error); })), is = (k, v) => db().then(d => new Promise((y, n) => { const t = d.transaction('s', 'readwrite'); v === null ? t.objectStore('s').delete(k) : t.objectStore('s').put(v, k); t.oncomplete = () => y(1); t.onerror = () => n(t.error); }));
  Object.assign(S, { ok, rank, pack, slim, put, good, ig, is, wipe: () => { L.removeItem(BK); return Promise.all(['live', 'now', 'd0', 'd1'].map(k => is(k, null))).catch(() => {}); } });
  const lock = () => { const set = Storage.prototype.setItem; Storage.prototype.setItem = function (k) { if (this === L && (k === MAIN || k === BK)) return; return set.apply(this, arguments); }; };
  /* 저장 지키기 ④ (12-27 회장님 "기록 날라가거나 그런 거 절대 없어야 한다"): 게임 안의 어떤 코드도 기록을 지우거나 훨씬 낮은 기록으로 덮어쓰지 못한다.
     지우기(removeItem·clear)는 무시한다. 레벨이 갑자기 크게 떨어졌거나 깨진 기록은 적지 않고 원래 것을 지킨다(sav.js 가 원래 기록으로 다시 켠다). 폰 저장 칸이 꽉 차면 사본을 비우고 꼭 적는다 */
  const P = Storage.prototype, set0 = P.setItem, rem0 = P.removeItem, clr0 = P.clear, KEEP = k => k === MAIN || k === BK || /^bgy_(sv2_bak|wipe|reset)/.test(k); let top = 0; S.blocked = 0; S.free = 0;
  const lvl = t => { const s = ok(t); return s ? +s.idle.lv || 1 : 0; }; S.seal = () => { top = Math.max(top, lvl(L.getItem(MAIN)));
    P.removeItem = function (k) { if (this === L && !S.free && KEEP(String(k))) { S.blocked0 = (S.blocked0 || 0) + 1; return; } return rem0.apply(this, arguments); };
    P.clear = function () { if (this === L && !S.free) { S.blocked0 = (S.blocked0 || 0) + 1; return; } return clr0.apply(this, arguments); };
    P.setItem = function (k, v) { if (this !== L || k !== MAIN) return set0.apply(this, arguments); if (!S.free) { const n = lvl(String(v)); if (!n && !top) return; /* 처음 켠 사람: 아직 지킬 기록이 없다. 다시 켜지 않고 다음 저장을 기다린다(12-27: 새 사람이 첫 화면에서 저절로 한 번 다시 켜지던 것) */ if (!n || S.blocked /* 12-29: 이상한 기록을 한 번 막았으면 다시 켜질 때까지는 아무것도 덮어쓰지 않는다(그사이 레벨만 올라가 통과되던 틈) */ || (top >= 5 && n < top * .7)) { S.blocked++; return; } top = Math.max(top, n); } else top = lvl(String(v));
      try { return set0.call(this, k, v); } catch (e) { S.full = (S.full || 0) + 1; for (const x of ['bgy_sv2_bak2', 'bgy_sv2_bak', BK]) { try { rem0.call(this, x); return set0.call(this, k, v); } catch (e2) {} } throw e; } }; };
  const raw = L.getItem(MAIN); let b = null; try { b = good(JSON.parse(L.getItem(BK) || 'null')); } catch (e) {}
  if (!ok(raw)) {
    if (b) { put(b); S.note.push('ls'); S.back = { t: b.t, how: 'ls' }; }
    else if (!sessionStorage.getItem('pd_bk_try')) { /* 폰 저장이 통째로 비었다: 다른 곳의 사본을 찾아보고, 있으면 넣고 한 번만 다시 켠다 */
      ig('live').then(async p => good(p) || good(await ig('now')) || good(await ig('d0')) || good(await ig('d1'))).then(p => { if (!p) return; const cur = ok(L.getItem(MAIN)); if (cur && rank(cur) > 3000) return; sessionStorage.setItem('pd_bk_try', '1'); S.stop = 1; S.swap(p); }).catch(() => {}); }
  }
  /* 저장 지키기 ③: 폰은 localStorage 를 1분에 한 번쯤만 실제로 적는다. 앱을 바로 끄면 그 사이에 한 일(뽑기 결과까지)이 사라진다.
     그래서 IndexedDB 「live」에 몇 초마다 똑같이 남기고(sav.js), 켤 때 차례 번호(pd_n)를 견주어 live 가 더 새것이면 그것으로 한 번 다시 켠다 */
  else { const n0 = +L.getItem('pd_n') || 0, lv0 = (ok(raw).idle.lv || 1); ig('live').then(p => { const g = good(p); if (!g) return; const n1 = +g.k.pd_n || 0, s1 = ok(g.k[MAIN]); if (n1 <= n0 || (!g.f && (s1.idle.lv || 1) < lv0) || sessionStorage.getItem('pd_lv_try') === String(n1)) return; sessionStorage.setItem('pd_lv_try', String(n1)); S.stop = 1; S.free = 1; put(g); lock(); location.reload(); }).catch(() => {}); if (sessionStorage.getItem('pd_lv_try')) S.note.push('live'); }
  S.seal();
  /* 다른 기록으로 갈아 끼우기: 넣은 다음 게임이 옛 기록을 덮어쓰지 못하게 막고 다시 켠다 */
  S.swap = p => { const q = { t: p.t, k: Object.assign({}, p.k) }; q.k.pd_n = String(Math.max(+L.getItem('pd_n') || 0, +q.k.pd_n || 0) + 1); S.free = 1; put(q); try { L.setItem(BK, JSON.stringify(q)); } catch (e) {} lock(); let go = 0; const re = () => { if (!go) { go = 1; location.reload(); } }; is('live', Object.assign(slim(q), { f: 1 })).then(re, re); /* f: 이용자가 직접 고른 기록이라 레벨이 낮아도 그대로 쓴다 */ setTimeout(re, 800); };
})();
/* 이용 통계 ①: 켜자마자 한 번 센다. 불러오는 중에 나간 사람도 보이게(레벨 0으로 남는다). 이용 번호는 기록(SV.pdu) 안에도 두어, 폰 저장이 덜 남아도 같은 사람을 새 사람으로 세지 않는다 */
(() => { try { const W = window, L = W.localStorage, jp = t => { try { return JSON.parse(t); } catch (e) { return null; } }, two = n => String(n).padStart(2, '0'), d0 = new Date(), day = d0.getFullYear() + '-' + two(d0.getMonth() + 1) + '-' + two(d0.getDate());
  const s = jp(L.getItem('bgy_save_v2')), a = s && s.pdu, b = jp(L.getItem('pd_bku')), ok = x => x && typeof x.u === 'string' && /^[A-Z2-9]{20}$/.test(x.u); let T = ok(a) ? (ok(b) && b.u === a.u && (b.s || 0) > (a.s || 0) ? b : a) : ok(b) ? b : null, fresh = 0;
  if (!T) { const AB = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; let u = ''; for (const x of crypto.getRandomValues(new Uint8Array(20))) u += AB[x & 31]; T = { u, f: day, s: 0, e: {} }; fresh = 1; }
  T.e = T.e || {}; T.s = T.s || 0; try { L.setItem('pd_bku', JSON.stringify(T)); } catch (e) {} W.__pdu = { T, fresh, keys: L.length };
  if (location.hostname !== 'rnrwndgur124-a11y.github.io' || navigator.webdriver) return; const i = (s && s.idle) || {}, q = (path, v) => fetch('https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/kg/' + path + '.json?print=silent', { method: 'PUT', body: JSON.stringify(v), keepalive: true, cache: 'no-store' }).catch(() => {});
  q('v/' + day + '/' + T.u, { l: Math.floor(+i.lv || 0), s: Math.floor(+i.st || 0), m: T.d === day ? Math.round((T.ds || 0) / 6) / 10 : 0 }); if (fresh) q('u/' + T.u, { f: T.f, e: { z: 0 } }); } catch (e) {} })();
/* 처음 켤 때: 필살기 영상(2.8MB)은 홈이 뜬 뒤에 받는다. 홈이 먼저 뜨게 하려고. 90초가 지나면 그냥 받는다 */
(() => { try { const F = window.fetch; if (!F) return; const t0 = Date.now(), ok = () => document.body && document.body.classList.contains('idle-on'); let up = 0; const wait = () => new Promise(r => { const t = setInterval(() => { if (ok() && !up) up = Date.now(); if ((up && Date.now() - up > 4000) || Date.now() - t0 > 90000) { clearInterval(t); r(); } }, 300); }); window.fetch = function (u, o) { try { if (/(^|\/)ult\/[\w-]+\.mp4/.test(typeof u === 'string' ? u : (u && u.url) || '')) { const me = this, a = arguments; return wait().then(() => F.apply(window, a)); } } catch (e) {} return F.apply(window, arguments); }; } catch (e) {} })();
