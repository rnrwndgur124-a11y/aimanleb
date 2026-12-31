/* 12-31 17:40 회장님 "폰 날짜 속이기 막기": 폰 시계를 앞으로 돌려 쉰 시간 보상 · 출석 · 하루 몇 번을 거저 받는 것을 막는다.
   꺼져 있던 시간이 30분이 넘어 보이면(또는 시계가 거꾸로 갔으면) 게임을 부르기 전에 구글 시계(로그인 표에 적힌 시각)와 견주고, 5분 넘게 다르면 게임 안의 시각을 진짜 시각으로 고쳐 쓴다.
   인터넷이 안 되거나 2.5초 안에 답이 없으면 폰 시계를 그대로 믿는다. 기록은 읽기만 하고 건드리지 않는다. 끄기: 저장에 pd_ck0 = 1 */
(() => { try { const W = window, D = document, L = localStorage, S = sessionStorage, D0 = Date, X = W.__clk = { off: 0, n: 0, err: '' }; if (L.getItem('pd_ck0')) return; const GAP = 18e5, now0 = () => D0.now(), AK = 'AIzaSyCMKWVGmU4JDZ55aJ0ZAQmSihq6ZtZG9Gw';
  const put = o => { X.off = o; if (o && !X.on) { X.on = 1; const T = () => D0.now() - X.off; W.Date = new Proxy(D0, { construct: (t, a) => a.length ? new t(...a) : new t(T()), apply: () => new D0(T()).toString(), get: (t, k) => k === 'now' ? T : t[k] }); } };
  const real = async () => { let a = null; try { a = JSON.parse(L.getItem('pd_rka') || 'null'); } catch (e) {} if (!a || !a.r) return null; const c = new AbortController(), t = setTimeout(() => c.abort(), 2500); try { const r = await fetch('https://securetoken.googleapis.com/v1/token?key=' + AK, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: 'grant_type=refresh_token&refresh_token=' + encodeURIComponent(a.r), signal: c.signal, cache: 'no-store' }); if (!r.ok) return null; const j = await r.json(), p = JSON.parse(atob(String(j.id_token).split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))); X.n++; return p.iat > 17e8 ? p.iat * 1000 : null; } catch (e) { X.err = String(e); return null; } finally { clearTimeout(t); } };
  const diff = async () => { const t = await real(); if (!t) return 0; const o = now0() - t; return Math.abs(o) > 3e5 ? o : 0; };
  const last = +L.getItem('pd_ck') || 0, done = S.getItem('pd_ckd'); S.removeItem('pd_ckd');
  if (done !== null) put(+done || 0);
  else if (last && L.getItem('bgy_save_v2') && L.getItem('pd_rka') && D.readyState === 'loading') { const g = now0() - last; if (g > GAP || g < -3e5) { X.wait = 1; W.__PICK = 1;
    D.write('<style>html,body{margin:0;height:100%;background:#1b2a4a url(a/e5e91ba55a84.jpg) center top/cover no-repeat!important}plaintext{display:none!important}</style><body><div id="pdStart"></div>');
    diff().then(o => { try { S.setItem('pd_ckd', String(o)); const k = +L.getItem('kk_hotT') || 0; if (k > 0) L.setItem('kk_hotT', String(k - 1)); } catch (e) {} location.reload(); }); D.write('<plaintext>'); return; } }
  const beat = () => { try { if (!D.hidden) L.setItem('pd_ck', String(W.Date.now())); } catch (e) {} }; beat(); setInterval(beat, 15000);
  /* 켜 둔 채 내려놨다 돌아올 때도 1시간이 넘었으면 먼저 견준 뒤에 게임에 알린다 */
  let hid = 0, pass = 0; W.addEventListener('visibilitychange', e => { if (pass) return; if (D.hidden) { beat(); hid = now0(); return; } const g = hid ? now0() - hid : 0; hid = 0; if (!(g > 36e5 || g < -3e5) || !L.getItem('pd_rka')) return; e.stopImmediatePropagation(); diff().then(o => { put(o); pass = 1; try { D.dispatchEvent(new Event('visibilitychange', { bubbles: true })); } finally { pass = 0; } }); }, true);
} catch (e) { try { window.__clk = { err: String(e) }; } catch (x) {} } })();
