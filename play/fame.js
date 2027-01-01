/* 명예의 전당 서버 순위 — 2026-12-26 23:27 회장님 "그리고서버랭킹순위반영해 바로" · 23:48 "통합으로해"(스토어 구분 없이 한 순위표)
   · 올리기: kg/r/<내 번호> = { n 이름, p 전투력, l 레벨, c 도전 단계, f 얼굴 열쇠, s 스토어, t 서버 시각 } · 장비: kg/g/<내 번호> = { g: 글, t }
   · 내 번호 = 파이어베이스 익명 로그인 번호(가입 화면 없이 기기마다 하나). 서버 규칙이 "자기 번호 줄만 고칠 수 있다"를 확인한다 → 남의 줄을 덮어쓸 수 없다.
   · 서버에서 받은 기록만 보여 준다(지어낸 순위 없음). 못 받으면 예전처럼 "집계 전" 그대로 둔다.
   · 서버는 낮아지는 기록을 받지 않는다(최고 기록) → 내 최고 기록을 폰에도 적어 두고(pd_rkb) 그 값으로 올린다.
   · 서버에서 온 글(이름·장비 이름)은 꺾쇠·따옴표를 지우고 길이를 자른 뒤에만 화면에 넣는다.
   · 무료 서버 한도를 아끼려고: 순위는 위에서 100명만 받는다. 뒤에서 받는 것은 30분에 한 번, 하루 횟수 제한(pd_rkq).
   · 스토어: 원스토어(웹 주소 host)는 그대로 켜지고, 구글·토스 빌드는 window.__fameCF = { any: 1, s: 'g' | 't' } 를 넣으면 같은 순위표에 올라간다. */
(() => { try {
  const W = window, D = document; if (W.__fame) return; W.__fame = 1;
  const CF = Object.assign({ on: 1, url: 'https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/kg/', ak: 'AIzaSyCMKWVGmU4JDZ55aJ0ZAQmSihq6ZtZG9Gw', host: 'rnrwndgur124-a11y.github.io', any: 0, s: '', top: 100, gap: 240000 }, W.__fameCF || {});
  const live = () => !!(CF.on && (CF.test || ((CF.any || location.hostname === CF.host) && !navigator.webdriver)));
  const store = () => /^[a-z]{1,2}$/.test(CF.s || '') ? CF.s : (location.hostname === CF.host ? 'o' : '');
  const L = W.localStorage, jp = t => { try { return JSON.parse(t); } catch (e) { return null; } };
  const lget = k => { try { return jp(L.getItem(k)); } catch (e) { return null; } }, lset = (k, v) => { try { L.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const sv = () => { try { return SV || {}; } catch (e) { return {}; } }, mv = () => { try { return MV; } catch (e) { return null; } };
  const KEY = ['p', 'c', 'w', 'b', 'y'] /* 12-29 레벨 순 뺌(레벨은 올리기만 한다) · 한계의 탑 w · 레이드 b · 백귀야행 y 추가 */, EX = ['w', 'b', 'y'], EXM = { w: 100, b: 30999, y: 50 },
    /* 레이드 점수 b = 보스·단계 차례(권장 전투력이 낮은 것부터 1~30) × 1000 + (999 - 걸린 시간×10). 높은 것을 깬 사람이 위, 같으면 빨리 깬 사람이 위. 서버에 이미 올라간 값이라 이 차례(RO)는 바꾸지 않는다. '보스_단계' */
    RO = ['0_0', '1_0', '0_1', '2_0', '1_1', '0_2', '2_1', '1_2', '0_3', '2_2', '1_3', '0_4', '2_3', '1_4', '0_5', '1_5', '2_4', '0_6', '2_5', '1_6', '0_7', '2_6', '1_7', '0_8', '2_7', '1_8', '2_8', '0_9', '1_9', '2_9'],
    rdBest = () => { let b = 0; const B = sv().rdb; if (B && typeof B === 'object') for (const k in B) { const i = RO.indexOf(k), t = B[k] && +B[k].t; if (i < 0 || !(t > 0) || t > 60) continue; b = Math.max(b, (i + 1) * 1000 + Math.max(0, 999 - Math.round(t * 10))); } return b; },
    rdTx = v => { const i = Math.floor(v / 1000), k = RO[i - 1]; if (!k) return '-'; const m = mv(), nm = ((m && m.RDB && m.RDB[+k[0]]) || {}).n || '보스'; return nm + ' ' + (+k[2] + 1) + '단계 · ' + ((999 - v % 1000) / 10).toFixed(1) + '초'; },
    /* 12-31 17:26 회장님 "명예의전당 전투력 보여주지말고 검을 보여줘 몇강인지 · 그거로 순위하자 · 그다음 단계 어디까지 갔는지": 첫 탭 = 검 강수 순, 같으면 사냥 단계 순. 강수와 단계는 kg/g 글(검 칸 + s:'go' 칸)에서 읽는다(서버 규칙 그대로) */ stTx = v => { if (!(v > 0)) return '-'; try { const t = mv().pdTitle(v - 1).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), q = t.match(/^(?:(이지|하드) )?(\S+) · (\S+) (\d+) \/ \d+$/); return q ? (q[1] === '하드' ? '하드 ' : '') + q[2] + ' ' + q[3] + ' ' + q[4] + '단계' : t; } catch (e) { return v + '단계'; } },
    VAL = { p: x => stTx(x.st), c: x => x.c + '단계', w: x => x.w > 50 ? '하드 ' + (x.w - 50) + '층' : x.w + '층', b: x => rdTx(x.b), y: x => x.y + '단계' }, SLOT = ['weapon', 'sub', 'helm', 'armor', 'legs', 'shoes', 'hand', 'ring', 'neck', 'shin'], UID = /^[A-Za-z0-9]{20,40}$/;
  /* 12-30 23:39 회장님 "닉네임 욕 , 음란물도못하게해": 예전에 그런 이름으로 올라온 기록은 이름을 가린다 */ const okN = t => { try { return window.__nick && window.__nick.bad(t) ? '이름 없는 검객' : t; } catch (e) { return t; } }; const clean = (t, n) => String(t == null ? '' : t).replace(/[&<>"'`\\]/g, '').replace(/[\u0000-\u001f\u007f\u200b-\u200f\u2028-\u202e]/g, '').replace(/\s+/g, ' ').trim().slice(0, n);
  const num = (v, max) => { v = Math.floor(+v); return v > 0 && isFinite(v) ? Math.min(v, max) : 0; };

  /* 익명 로그인: 가입 화면이 없다. 받은 번호는 폰(pd_rka)과 저장(pdr)에 적어 두어 다음에도 같은 줄에 올린다 */
  let AU = null, auP = null, auBad = 0;
  const auLoad = () => { let a = lget('pd_rka'); if (!a || typeof a.r !== 'string') { a = null; try { const s = sv().pdr; if (s && typeof s.r === 'string') a = { u: s.u, r: s.r }; } catch (e) {} } return a && UID.test(a.u || '') ? a : null; };
  const auSave = a => { lset('pd_rka', a); try { const s = sv(); if (s && typeof s === 'object') s.pdr = { u: a.u, r: a.r }; } catch (e) {} };
  const idp = async (url, body, form) => { const c = new AbortController(), tm = setTimeout(() => c.abort(), 9000); try { const r = await fetch(url + '?key=' + CF.ak, { method: 'POST', headers: { 'content-type': form ? 'application/x-www-form-urlencoded' : 'application/json' }, body: form ? body : JSON.stringify(body), signal: c.signal, cache: 'no-store' }); const j = await r.json().catch(() => null); if (!r.ok) { const e = new Error('로그인 ' + r.status); e.st = r.status; throw e; } return j; } finally { clearTimeout(tm); } };
  const auth = () => { if (AU && AU.t && AU.x > Date.now() + 120000) return Promise.resolve(AU); if (auP) return auP; if (auBad > 2 || !CF.ak) return Promise.reject(new Error('로그인 못 함'));
    auP = (async () => { try { const a = AU || auLoad(); if (a && a.t && a.x > Date.now() + 120000) return (AU = a);
        if (a && a.r) { try { const j = await idp('https://securetoken.googleapis.com/v1/token', 'grant_type=refresh_token&refresh_token=' + encodeURIComponent(a.r), 1); if (!j || !j.id_token || !UID.test(j.user_id || '')) throw new Error('답이 이상함'); AU = { u: j.user_id, t: j.id_token, r: j.refresh_token || a.r, x: Date.now() + (+j.expires_in || 3600) * 1000 }; auSave(AU); return AU; } catch (e) { if (e.st !== 400) throw e; /* 400 = 그 번호가 서버에서 없어짐 → 아래에서 새로 받는다 */ } }
        const j = await idp('https://identitytoolkit.googleapis.com/v1/accounts:signUp', { returnSecureToken: true }); if (!j || !j.idToken || !UID.test(j.localId || '')) throw new Error('답이 이상함');
        AU = { u: j.localId, t: j.idToken, r: j.refreshToken, x: Date.now() + (+j.expiresIn || 3600) * 1000 }; auSave(AU); return AU; } catch (e) { auBad++; throw e; } finally { auP = null; } })(); return auP; };
  /* 12-31 10:40 회장님 "국이연 내거 여러개더 못하게해 · 내거중복도 다빼버려": 「국이연」이 들어간 이름은 회장님 번호 하나만 쓴다. 다른 줄은 순위에서 뺀다 */
  /* 01-01 14:56 회장님 "가짜결제된애들순위에서다빼": 구글 주문은 없는데 결제 번호가 수십 개이고 도장이 가짜인 기록. 게임 기록은 지우지 않고 순위에서만 뺀다(잘못이면 여기서 지우면 바로 돌아온다). 새로 가짜 도장이 걸린 기기(SV.fkp)는 올리지도 않는다 */
  const BAN = new Set(W.__rkBan || ['lwftyQLX2uV1hqlSMQRRzUwvRL03', 'tRcoEX7y8gSqT7hXCfta315V5PY2']), fake = () => { try { return !!sv().fkp; } catch (e) { return false; } };
  const OWN = 'hM1JYPpnjof7DCNctSrrD9gVYk02', guk = n => /국이연/.test(String(n || '').normalize('NFKC').replace(/[\s\d._\-~*·ㄱ-ㅎㅏ-ㅣ]/g, ''));
  let PUB = ''; try { const a = auLoad(); if (a) PUB = a.u; } catch (e) {}
  const pub = async () => { PUB = (await auth()).u; return PUB; };

  const nick = () => { let has = 0; try { has = L.getItem('pd_nick'); } catch (e) {} const n = clean(has && !sv().nkw /* 이름 장부에 아직 못 올린 이름은 겹칠 수 있어 순위에 안 올린다 */ ? sv().nick || '' : '', 12); return !n || (guk(n) && PUB !== OWN) ? '이름 없는 검객' : n; };
  const faceKey = () => { try { const m = mv(), g = W.GLB || {}, v = m && m.faceNow && m.faceNow(); if (!v) return ''; for (const k of ['op_f_hero', 'op_f_heroF'].concat((m.SKN || []).map(x => x.face))) if (k && /^[A-Za-z0-9_]{1,24}$/.test(k) && g[k] === v) return k; } catch (e) {} return ''; };
  /* 지금 내 기록. 전투력은 화면 왼쪽 위 숫자(쉼표만 있는 숫자일 때만), 폰에 적어 둔 최고 기록과 견주어 큰 쪽 */
  const mine = () => { const I = sv().idle || {}, e = D.querySelector('#idleHud .icp em'), t = e ? e.textContent.trim() : '', p = /^[\d,]+$/.test(t) ? +t.replace(/,/g, '') : 0, B = lget('pd_rkb') || {};
    const r = { n: nick(), p: Math.max(num(p, 1e12), num(B.p, 1e12)), l: Math.max(num(I.lv || 1, 99999), num(B.l, 99999)), c: Math.max(num(Math.max(0, (I.chal || 1) - 1, I.brk || 0), 99999), num(B.c, 99999)), f: faceKey() };
    { const S = sv(), t = num((S.tw || {}).f, 50), h = num((S.twh || {}).f, 50); r.w = Math.max(t >= 50 ? 50 + h : t, num(B.w, 100)); r.b = Math.max(rdBest(), num(B.b, 30999)); r.y = Math.max(num(S.bgClr, 50), num(B.y, 50)); }
    if (r.p !== B.p || r.l !== B.l || r.c !== B.c || EX.some(k => r[k] !== (B[k] || 0))) lset('pd_rkb', { p: r.p, l: r.l, c: r.c, w: r.w, b: r.b, y: r.y }); return r; };

  const call = async (m, path, body) => { const c = new AbortController(), tm = setTimeout(() => c.abort(), 9000); try { const r = await fetch(CF.url + path, { method: m, body: body === undefined ? undefined : JSON.stringify(body), signal: c.signal, cache: 'no-store' }); if (!r.ok) { const e = new Error('서버 ' + r.status); e.st = r.status; throw e; } return m === 'GET' ? await r.json() : true; } finally { clearTimeout(tm); } };
  /* 하루에 순위를 받는 횟수 제한(무료 서버 한도 보호): 전부 240번, 그중 뒤에서 받는 것 24번 */
  const spend = bgUse => { const d = new Date().toISOString().slice(0, 10); let q = lget('pd_rkq'); if (!q || q.d !== d) q = { d, n: 0, b: 0 }; if (q.n >= 240 || (bgUse && q.b >= 24)) return false; q.n++; if (bgUse) q.b++; lset('pd_rkq', q); return true; };

  /* 받기: 탭마다 위에서 CF.top 명 */
  /* 2027-01-01 10:46 회장님 "명예전당누르면 바로 순위나오게해라 어디갔다가가지냐": 마지막으로 본 순위를 폰에 적어 두었다가 누르는 순간 바로 보여 주고, 새 순위는 뒤에서 받아 한 번에 바꾼다. 처음이라 적어 둔 것이 없으면 빈 줄 대신 '불러오는 중'만 보인다 */
  const CA = {}, SH = {}; { const o = lget('pd_rkc'); if (o && typeof o === 'object') for (const f of KEY) { const c = o[f]; if (c && Array.isArray(c.list) && c.list.length && c.list.length <= 200 && c.list.every(x => x && UID.test(x.k) && x.p > 0)) SH[f] = CA[f] = { at: Math.min(+c.at || 0, Date.now() - 31000), list: c.list, full: !!c.full }; } } let kt = 0; const keep = () => { clearTimeout(kt); kt = setTimeout(() => lset('pd_rkc', SH), 400); };
  { const s = D.createElement('style'); s._dk = 1; s._mp = 1; s.textContent = 'html:not(#_):not(#_):not(#_) body #pdHall.pdrkw .pdwl{display:none!important}html:not(#_):not(#_):not(#_) body #pdHall.pdrkw .pdhb>p{margin:70px 0!important;font-size:20px!important;text-align:center!important}'; D.head.appendChild(s); }
  let denied = 0, opened = (lget('pd_rkh') || {}).ok ? 1 : 0;
  const pull = async (tab, bgUse) => { const f = KEY[tab] || 'p', c = CA[f]; if (c && Date.now() - c.at < 30000) return c.list; if (!spend(bgUse)) { if (c) return c.list; throw new Error('오늘 받을 횟수를 다 씀'); }
    const o = await call('GET', 'r.json?orderBy=%22' + f + '%22&limitToLast=' + CF.top), list = []; let raw = 0; opened = 1; denied = 0;
    if (o && typeof o === 'object') for (const k in o) { raw++; const r = o[k]; if (!r || typeof r !== 'object' || !UID.test(k)) continue; const p = num(r.p, 1e12); if (!p || (f !== 'p' && f !== 'c' && !(num(r[f], EXM[f]) > 0))) continue; list.push({ k, w: num(r.w, 100), b: num(r.b, 30999), y: num(r.y, 50), n: clean(r.n, 12) || '이름 없는 검객', p, l: num(r.l, 99999) || 1, c: num(r.c, 99999), f: /^[A-Za-z0-9_]{1,24}$/.test(r.f || '') ? r.f : '', t: +r.t || 0 }); }
    list.sort((a, b) => (b[f] - a[f]) || (a.t - b.t)); CA[f] = { at: Date.now(), list, full: raw >= CF.top }; if (f !== 'p') { SH[f] = CA[f]; keep(); } return list; };

  /* 올리기: 서버가 읽기를 허락한 것을 한 번이라도 확인한 기기에서만(막혀 있을 때 헛 번호를 만들지 않게) */
  const myGo = () => num((sv().idle || {}).st || 0, 99998) + 1, mySwN = () => { try { return swOf(mv().hallMine().eq); } catch (e) { return 0; } },
    /* 검 강수 1~349. 옛날 장비(등급과 강이 안 맞는 것)는 아직 새 게임을 안 켠 사람이라 맨 뒤 */ mlOf = s => !s ? 0 : s.c !== 'sw' && /^m\d+$/.test(s.c) ? s.lv : s.r > 4 ? (s.lv >= 50 ? s.lv : 0) : Math.floor(s.lv / 10) === s.r ? s.lv : 0; let lastG = '';
  let lastPush = 0, lastKey = '', pushing = null, gearKey = '', gearAt = 0;
  const gear = async a => { try { const m = mv(); if (!m || !m.hallMine) return; const P = m.hallMine(), eq = ((P && P.eq) || []).filter(e => e && e.n).map(e => ({ s: e.s, c: e.c, r: e.r, n: clean(e.n, 16), lv: num(e.lv, 9999) || 1, ...(e.s === 'weapon' && e.dp > 0 ? { dp: num(e.dp, 10) } : {}) })).concat([{ s: 'go', c: 'x', r: 0, n: '단계', lv: myGo() }]), g = JSON.stringify(eq); if (g === gearKey || g.length > 1500 || Date.now() - gearAt < 60000) return; await call('PUT', 'g/' + a.u + '.json?print=silent&auth=' + a.t, { g, t: { '.sv': 'timestamp' } }); gearKey = g; gearAt = Date.now(); } catch (e) {} };
  const push = force => { if (!live() || denied > 2 || !opened || fake() || BAN.has(PUB)) return Promise.resolve(false); if (pushing) return pushing;
    pushing = (async () => { try { const r = mine(); if (!(r.p > 0)) return false; const key = [r.n, r.p, r.l, r.c, r.f, r.w, r.b, r.y].join('|'), g9 = myGo() + '/' + mlOf(mySwN()), now = Date.now();
      if (key === lastKey) { if (g9 !== lastG && force) { const a = await auth(); PUB = a.u; lastG = g9; await gear(a); } return true; } if (!force && lastPush && now - lastPush < CF.gap) return false;
      const a = await auth(); PUB = a.u; const path = 'r/' + a.u + '.json', Q = '?print=silent&auth=' + a.t, body = { n: r.n, p: r.p, l: r.l, c: r.c, f: r.f, s: store(), t: { '.sv': 'timestamp' } }; for (const k of EX) if (r[k] > 0) body[k] = r[k];
      try { await call('PUT', path + Q, body); }
      catch (e) { if (e.st !== 401 && e.st !== 403) throw e; /* 서버에 더 높은 기록이 있으면 거절된다 → 서버 것과 합쳐 한 번 더 */ let s = null; try { s = await call('GET', path); } catch (e2) { denied++; return false; } if (!s) { denied++; return false; }
        body.p = Math.max(body.p, num(s.p, 1e12)); body.l = Math.max(body.l, num(s.l, 99999)); body.c = Math.max(body.c, num(s.c, 99999)); for (const k of EX) { const v = Math.max(body[k] || 0, num(s[k], EXM[k])); if (v > 0) body[k] = v; } lset('pd_rkb', { p: body.p, l: body.l, c: body.c, w: body.w || 0, b: body.b || 0, y: body.y || 0 }); await call('PUT', path + Q, body); }
      lastPush = Date.now(); lastG = g9; lastKey = [body.n, body.p, body.l, body.c, body.f, body.w || 0, body.b || 0, body.y || 0].join('|'); gear(a); return true; } catch (e) { return false; } finally { pushing = null; } })(); return pushing; };

  /* 목록 + 내 지금 기록(방금 올린 것이 목록에 아직 없어도 바로 반영) */
  const ready = () => { const c = CA.p; return !!c && c.list.every(x => x.k === PUB || (GE[x.k] && GE[x.k].st !== undefined)); };
  const merged = f => { let c = CA[f]; if (f === 'p') { if (c && ready()) { if (SH.p !== c) { SH.p = c; keep(); } } else c = SH.p; /* 새 명단의 검을 다 받기 전에는 지난 순위를 그대로 보여 준다 */ } if (!c) return null; const my = PUB, mr = mine();
    let A = c.list.filter(x => !BAN.has(x.k) && !(x.k === my && fake())).map(x => x.k === my ? Object.assign({}, x, { n: mr.n, p: Math.max(x.p, mr.p), l: Math.max(x.l, mr.l), c: Math.max(x.c, mr.c), w: Math.max(x.w, mr.w), b: Math.max(x.b, mr.b), y: Math.max(x.y, mr.y), f: mr.f || x.f }) : x);
    if (my && !BAN.has(my) && !fake() && mr.p > 0 && lastPush && !A.some(x => x.k === my) && mr[f] > 0 && (!c.full || mr[f] >= A[A.length - 1][f])) A.push({ k: my, n: mr.n, p: mr.p, l: mr.l, c: mr.c, w: mr.w, b: mr.b, y: mr.y, f: mr.f, t: Date.now() });
    if (f === 'p') { for (const x of A) { const g = x.k === my ? { s: mySwN(), st: myGo() } : GE[x.k] || {}; x.ml = mlOf(g.s); x.st = g.st || 0; } } A.sort((a, b) => (f === 'p' ? (b.ml - a.ml) || (b.st - a.st) || (b.p - a.p) : b[f] - a[f]) || (a.t - b.t)); /* 12-31 09:56 회장님 "중복닉네임다없애고": 같은 이름은 점수가 가장 높은 한 사람만 보인다(내 줄은 늘 남긴다) */ { const S = new Set(), nm = x => String(x.n || '').normalize('NFKC').toLowerCase().replace(/[\s._\-~*·]/g, ''), me = my && A.find(x => x.k === my), mn = me ? nm(me) : ''; A = A.filter(x => { const q = nm(x); if (guk(q) && x.k !== OWN) return false; if (!q || q === '이름없는검객' || x === me) return true; if (q === mn || S.has(q)) return false; S.add(q); return true; }); } A = A.slice(0, CF.top); return { A, i: my ? A.findIndex(x => x.k === my) : -1, full: c.full }; };
  /* 왼쪽 위 순위 칸·프로필용: 전투력 순위. 전체 인원은 목록이 100명 미만일 때만 정확히 안다 → 그때만 "상위 몇 %" */
  const setRank = () => { try { const M = merged('p'); if (!M) return; const ri = M.i >= 0 ? { rank: M.i + 1, pct: (M.full || M.A.length < 30) ? 0 : Math.max(.1, (M.i + 1) / M.A.length * 100) /* 사람이 30명이 안 될 때는 "상위 몇 %"를 빼고 순위만(1명일 때 "1위 · 상위 100%"가 되는 것을 막는다) */ } : (M.full ? { rank: 0, pct: 0, out: CF.top } : null); if (ri) { MV.rankInfo = ri; lset('pd_rkh', { ok: 1, at: Date.now(), ri }); } else lset('pd_rkh', { ok: 1, at: Date.now() }); } catch (e) {} };

  /* 그리기 */
  { const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent =
    'html:not(#_):not(#_):not(#_) #pdHall .pdht{display:flex!important;flex-wrap:nowrap!important;gap:5px!important}html:not(#_):not(#_):not(#_) #pdHall .pdht>div{flex:1 1 0!important;width:auto!important;min-width:0!important;padding-left:2px!important;padding-right:2px!important;white-space:nowrap!important;text-align:center!important}' +
    '#pdHall .pdrkl{margin:10px 12px 0;max-height:280px;overflow-y:auto;display:flex;flex-direction:column;gap:4px;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}' +
    '#pdHall .pdrkr{display:grid;grid-template-columns:54px 36px 1fr auto;align-items:center;column-gap:10px;padding:6px 12px;border-radius:10px;background:#1b1b1b;border:1px solid #3a3a3a;font-size:18px;line-height:24px;color:#e8e8e8;cursor:pointer;flex:none}' +
    '#pdHall .pdrkr.me{border-color:#ffd24a;background:#2c2510}#pdHall .pdrkr b{font-weight:400;color:#ffe08a;white-space:nowrap}#pdHall .pdrkr.r1 b{color:#ffd700}#pdHall .pdrkr.r2 b{color:#d8e0ea}#pdHall .pdrkr.r3 b{color:#e0a060}' +
    '#pdHall .pdrkr i{width:36px;height:36px;border-radius:8px;background:#111 center 18%/150% no-repeat;display:block}#pdHall .pdrkr span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}#pdHall .pdrkr em{font-style:normal;color:#ffd24a;white-space:nowrap}' +
    '#pdHall .pdrke{padding:14px 8px;text-align:center;color:#a9a9a9;font-size:15px}#pdHall .pdrkg{flex:none;margin:0 2px 4px}#pdHall .pdrkg .pdrke{padding:6px}' +
    /* 순위가 뜨면 아래 내 줄은 작게. "장비 보기" 글씨가 숫자와 겹치지 않게 오른쪽 가운데로 */
    '#pdHall.pdrkon .pdhr2{margin:8px 12px!important;padding:6px 12px!important}#pdHall.pdrkon .pdhr2 i{width:44px!important;height:44px!important}#pdHall.pdrkon .pdhr2 em{font-size:22px!important;margin-right:66px!important}#pdHall.pdrkon .pdhr2 .pdhv9{bottom:50%!important;transform:translateY(50%)}#pdHall.pdrkon p{margin-bottom:10px!important}' +
    '#pdHall .pdhb>.pdhg{margin-left:12px!important;margin-right:12px!important}';
    D.head.appendChild(st); }
  /* 12-31 12:24 회장님 "랭킹 볼때 편하게 볼수있게 · 닉넴 기록 옆에 칼 보여줘 · 누르면 나오는게아니라 바로": 창을 크게, 한 줄에 순위 · 얼굴 · 닉네임 · 칼 그림과 강수 · 기록. 칼은 줄이 보이면 저절로 받아 온다(10분 기억) */
  { const st = D.createElement('style'); st._dk = 1; st._mp = 1; const H = 'html' + ':not(#_)'.repeat(18) + ' body #pdHall.pdrkon'; st.textContent =
    `${H} .pdhb{position:absolute!important;left:50%!important;top:50%!important;transform:translate(-50%,-50%)!important;box-sizing:border-box!important;width:min(900px,95vw)!important;max-width:none!important;height:96%!important;max-height:none!important;margin:0!important;display:flex!important;flex-direction:column!important;overflow:hidden!important}${H} .pdhb>*{flex:none}${H} .pdhr2,${H} .pdhb>.pdhg{display:none!important}${H} .pdhb>p{margin:4px 12px 6px!important;font-size:14px!important}
${H} .pdrkl{flex:1 1 0!important;min-height:0!important;max-height:none!important;margin:8px 12px 0!important;gap:5px!important}
${H} .pdrkr{display:grid!important;grid-template-columns:56px 44px minmax(0,1fr) minmax(150px,220px) minmax(96px,auto)!important;column-gap:12px!important;padding:5px 14px 5px 8px!important;min-height:52px;box-sizing:border-box;cursor:default!important;font-size:18px!important}
${H} .pdrkr b{font-size:19px!important;font-weight:700!important;text-align:center!important}${H} .pdrkr i{width:42px!important;height:42px!important}${H} .pdrkr>span{font-size:19px!important;font-weight:700!important;color:#fff!important}${H} .pdrkr em{font-size:20px!important;font-weight:700!important;text-align:right!important}
${H} .pdrks{display:flex;align-items:center;gap:8px;min-width:0;font-size:15px;line-height:1.15;color:#cfc8c0}${H} .pdrks img{flex:none!important;width:48px!important;height:48px!important;max-width:none!important;object-fit:contain;filter:drop-shadow(0 1px 2px #000)}${H} .pdrks u{text-decoration:none;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}${H} .pdrks u small{display:block;font-size:16px;font-weight:700;color:#fff}
${H}[data-t="0"] .pdrkr em{font-size:16px!important;font-weight:400!important;color:#e8e0d4!important}${H}[data-t="0"] .pdrks{font-size:16px}${H}[data-t="0"] .pdrks u small{font-size:21px;color:#ffd45e}${H} .pdrkm{margin:6px 12px 0!important}${H} .pdrkm .pdrkr{border-color:#ffd24a!important;background:#2c2510!important}
@media (max-width:640px){${H} .pdrkr{grid-template-columns:44px 38px minmax(0,1fr) minmax(112px,140px) auto!important;column-gap:8px!important}${H} .pdrkr>span{font-size:16px!important}${H} .pdrkr em{font-size:17px!important}${H} .pdrks{font-size:12px}${H} .pdrks img{width:36px;height:36px}${H} .pdrks u small{font-size:14px}}`; D.head.appendChild(st); }
  const GC = ['#e8eef7', '#6ab8ff', '#c99bff', '#ffd45e', '#7df59a', '#ff7a6a'], GE = lget('pd_rkg') || {}; const swOf = L => { const e = (Array.isArray(L) ? L : []).find(e => e && e.s === 'weapon' && e.n && /^[a-z0-9]{1,8}$/i.test(e.c || '')); return e ? { c: e.c, r: Math.max(0, Math.min(5, Math.floor(+e.r) || 0)), n: clean(e.n, 16), lv: num(e.lv, 9999) || 1, dp: Math.min(10, num(e.dp, 10)) } : 0; };
  const swH = s => { if (s === undefined) return '<u>…</u>'; if (!s) return '<u>-</u>'; const u = (W.GLB || {})['gi_' + s.c + '_weapon_' + s.r], lv = s.r > 4 && s.lv < 50 ? '' : (W.__msw && W.__msw.lvN ? W.__msw.lvN(s.lv) : s.lv) + '강'; return (u ? '<img src="' + u + '" alt="">' : '') + '<u style="color:' + GC[s.r] + '">' + s.n + (lv ? '<small>' + lv + '</small>' : '') + '</u>'; };
  let gBusy = 0; const gQ = []; const gNext = () => { while (gBusy < 16 && gQ.length) { const k = gQ.shift(); gBusy++; call('GET', 'g/' + k + '.json').then(o => { const L9 = o && typeof o.g === 'string' ? jp(o.g) : null, go = (Array.isArray(L9) ? L9 : []).find(e => e && e.s === 'go'); GE[k] = { at: Date.now(), s: swOf(L9), st: go ? num(go.lv, 99999) : 0 }; }).catch(() => { GE[k] = { at: Date.now() - 540000, s: (GE[k] || {}).s || 0, st: (GE[k] || {}).st || 0 }; }).then(() => { gBusy--; D.querySelectorAll('#pdHall [data-sk="' + k + '"]').forEach(e => { e.innerHTML = swH(GE[k].s); }); { const P = D.getElementById('pdHall'); if (P && P._f9 && CA[KEY[P._f9 - 1]] && merged(KEY[P._f9 - 1]).A.slice(0, 3).some(x => x.k === k)) fill(P, P._f9 - 1); } if (!gBusy && !gQ.length) try { const K = Object.keys(GE).sort((a, b) => GE[b].at - GE[a].at).slice(0, 120), O = {}; K.forEach(q => { O[q] = GE[q]; }); lset('pd_rkg', O); } catch (e) {} gNext(); }); } };
  const swNeed = el => { const q = el.getBoundingClientRect(); for (const e of el.querySelectorAll('[data-sk]')) { const r = e.getBoundingClientRect(), t3 = e.parentElement && /\br[123]\b/.test(e.parentElement.className) /* 1~3위는 시상대에 뜬다 */; if (!t3 && (r.bottom < q.top - 200 || r.top > q.bottom + 300)) continue; const k = e.dataset.sk; if (!k || k === PUB || e._q) continue; const c = GE[k]; if (c && c.st !== undefined && Date.now() - c.at < 600000) continue; e._q = 1; if (!gQ.includes(k)) gQ.push(k); } gNext(); };
  /* 첫 탭 순위에 필요한 검 · 단계를 모두 받는다(최대 100명, 한 번 받은 것은 10분 · 뒤에서는 1시간 기억) */
  const gAll = async old => { const c = CA.p; if (!c) return; for (const x of c.list) { const q = GE[x.k]; if (x.k === PUB || (q && q.st !== undefined && Date.now() - q.at < old) || gQ.includes(x.k)) continue; gQ.push(x.k); } gNext(); const t0 = Date.now(); while ((gQ.length || gBusy) && Date.now() - t0 < 15000) await new Promise(r => setTimeout(r, 120)); };
  let openK = '';
  const fill = (POP, tab) => { const box = POP.firstChild, f = KEY[tab] || 'p', M = merged(f); POP._f9 = (tab | 0) + 1; POP.dataset.t = tab | 0; if (!box || !M) return; let el = box.querySelector('.pdrkl'); if (!el) { el = D.createElement('div'); el.className = 'pdrkl'; box.insertBefore(el, box.querySelector('.pdhr2') || null);
      el.addEventListener('pointerdown', ev => ev.stopPropagation()); }
    const g = W.GLB || {}, A = M.A, i = M.i, val = x => x[f] > 0 || f === 'c' ? VAL[f](x) : '-', face = x => (x.f && g[x.f]) || g.op_f_hero || '';
    openK = ''; const mySw = (() => { try { return swOf(mv().hallMine().eq); } catch (e) { return 0; } })(), row = (x, j) => '<div class="pdrkr' + (j < 3 ? ' r' + (j + 1) : '') + (j === i ? ' me' : '') + '" data-rk="' + x.k + '"><b>' + (j + 1) + '위</b><i' + (face(x) ? ' style="background-image:url(' + face(x) + ')"' : '') + '></i><span>' + okN(x.n) + '</span><div class="pdrks" data-sk="' + (j === i ? '' : x.k) + '">' + swH(j === i ? mySw : (GE[x.k] || {}).s) + '</div><em>' + val(x) + '</em></div>';
    const top0 = el._f === f ? el.scrollTop : 0; el._f = f; el.innerHTML = A.length ? A.map(row).join('') : '<div class="pdrke">아직 오른 기록이 없어요</div>'; el.scrollTop = top0;
    let mr = box.querySelector('.pdrkm'); if (i > 4) { if (!mr) { mr = D.createElement('div'); mr.className = 'pdrkm'; el.after(mr); } mr.innerHTML = row(A[i], i); } else if (mr) mr.remove(); /* 내 줄은 아래에 늘 보이게(5위 안이면 위에서 바로 보인다) */
    setTimeout(() => swNeed(el), 30); if (!el._sc) { el._sc = 1; el.addEventListener('scroll', () => { clearTimeout(el._t); el._t = setTimeout(() => swNeed(el), 120); }, { passive: true }); }
    POP.classList.remove('pdrkw'); POP.classList.add('pdrkon'); try { W.__hallx && W.__hallx.pod(POP, tab, A, val, (x, j) => j === i ? mySw : (GE[x.k] || {}).s, okN); if (el._pd !== 1) { el._pd = 1; } } catch (e) {} const p = box.querySelector('p');
    if (p) p.textContent = i >= 0 ? '내 순위 ' + (i + 1).toLocaleString() + '위' + (M.full ? '' : ' · 전체 ' + A.length.toLocaleString() + '명') : (!(mine()[f] > 0) ? '아직 내 기록이 없어요. 한 번 깨면 순위에 올라가요' : M.full ? '아직 ' + CF.top + '위 밖이에요. 더 키워서 올라가 보세요!' : '내 기록은 잠시 뒤 순위에 올라가요');
    if (tab === 0) setRank(); };
  let seq = 0;
  const NOT = '순위는 아직 집계 전이에요 · 지금은 내 기록만 보여요. 검을 키워 두세요!';
  MV.hallVal = f => { try { const r = mine(); return r[f] > 0 ? VAL[f](r) : '아직 없음'; } catch (e) { return '-'; } };
  const hook = (POP, tab) => { if (!live() || !POP) return; const f = KEY[tab] || 'p', id = ++seq, c = CA[f], box = POP.firstChild, p = box && box.querySelector('p');
    { const w = !merged(f) && denied < 3; POP.classList.toggle('pdrkw', w); if (w) { if (p) p.textContent = '순위를 불러오는 중이에요…'; } else fill(POP, tab); }
    if (denied > 2 || (c && lastPush && Date.now() - c.at < 30000)) return; /* 방금 받았으면 다시 받지 않는다(탭 넘기기·장비 펼치기 때) */
    (async () => { const stale = () => id !== seq || !POP.classList.contains('on'); try { await pull(tab); if (f === 'p') await gAll(600000); if (stale()) return; fill(POP, tab); if (await push(true) && !stale()) fill(POP, tab); }
      catch (e) { if (e && (e.st === 401 || e.st === 403)) denied++; if (stale()) return; const p2 = POP.firstChild && POP.firstChild.querySelector('p'); POP.classList.remove('pdrkw'); if (p2 && !merged(f)) p2.textContent = NOT; } })(); };
  const arm = () => { const m = mv(); if (!m) return false; m.hallRank = hook; try { const h = lget('pd_rkh'); if (h && h.ri && Date.now() - h.at < 7200000 && !m.rankInfo) m.rankInfo = h.ri; } catch (e) {} return true; }; if (!arm()) { let n = 0; const tm = setInterval(() => { if (arm() || ++n > 100) clearInterval(tm); }, 200); }

  /* 뒤에서: 켜고 조금 뒤 한 번, 그 뒤 30분마다. 받은 지 30분이 안 됐으면 받지 않고, 100위 밖이 확실하면 올리기만 한다 */
  let bgN = 0;
  const bg = async () => { try { if (!live() || denied > 2 || D.visibilityState !== 'visible') return; const r = mine(); if (!(r.p > 0)) return; const h = lget('pd_rkh') || {}, c = CA.p, far = c && c.full && c.list.length && r.p < c.list[c.list.length - 1].p;
      if (!(far && bgN) && !(h.at && Date.now() - h.at < 1500000 && opened)) await pull(0, 1); if (CA.p) await gAll(3600000); bgN++; await push(false); setRank(); } catch (e) { if (e && (e.st === 401 || e.st === 403)) denied++; } };
  setTimeout(bg, 9000); setInterval(bg, 1800000);
  W.__fameT = { top: merged, okN, CF, live, pub, mine, push, pull, hook, auth, state: () => ({ denied, opened, auBad, PUB, lastPush }) };
} catch (e) { try { console.log('fame', e); } catch (e2) {} } })();
