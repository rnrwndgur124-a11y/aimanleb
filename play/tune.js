/* 충북 여덟 고을 요괴(그림은 mob/c8~c15): 이름 · 두령 이름 · 두령 크기 · 멀리서 쏘는지 */
(function () { try {
  const T = window.__CMOB = window.__CMOB || {}, A = {
    8: [['가야금 귀신', '가야금 원혼', 6.4, 0], ['조개방패 수달', '수달 두령', 6.6, 0], ['탄금대 창병 원혼', '탄금대 장수 원혼', 6.4, 0], ['물총새 궁수', '물총새 두령', 6.6, 1]],
    9: [['활자 거인', '큰 활자 거인', 6.2, 0], ['두꺼비 보부상', '보부상 두목', 6.4, 0], ['먹물 책귀신', '먹물 책대왕', 6.6, 1]],
    10: [['황기 뿌리 요괴', '천년 황기', 6.6, 0], ['의림지 빙어 창병', '빙어 장군', 6.4, 0], ['박달재 토끼 검객', '토끼 검객 두령', 6.6, 0], ['약탕기 요괴', '큰 약탕기', 6.6, 1]],
    11: [['소나무 요괴', '천년 소나무', 6.2, 0], ['목탁 동자 귀신', '목탁 큰귀신', 6.6, 0], ['속리산 산양', '산양 두령', 6.2, 0], ['불머리 야차', '야차 대장', 6.4, 0], ['범종 요괴', '큰 범종 요괴', 6.2, 0]],
    12: [['동굴 박쥐 요괴', '박쥐 대왕', 6.2, 0], ['종유석 거인', '종유석 대왕', 6.0, 0], ['마늘 요괴', '육쪽마늘 대장', 6.6, 0], ['도롱뇽 검객', '도롱뇽 두령', 6.4, 0], ['독거미', '왕독거미', 6.4, 1]],
    13: [['쏘가리 어부', '왕쏘가리', 6.4, 0], ['지게 도깨비', '지게 도깨비 두목', 6.4, 0], ['그림자 귀신', '큰 그림자 귀신', 6.4, 0], ['포도 요괴', '포도 대장', 6.6, 1], ['까치 요괴', '까치 두령', 6.8, 1]],
    14: [['북 요괴', '큰북 대장', 6.4, 0], ['곶감 요괴', '곶감 대장', 6.6, 0], ['호두 장수', '호두 대장군', 6.4, 0], ['해금 귀신', '해금 원혼', 6.4, 0], ['피리 부는 뱀', '피리 구렁이', 6.4, 1]],
    15: [['고추 창병', '고추 대장', 6.6, 0], ['올갱이 요괴', '왕올갱이', 6.2, 0], ['푸른 산적', '산적 두목', 6.2, 0], ['새끼 멧돼지 떼', '멧돼지 떼 두목', 6.0, 0], ['고춧가루 도깨비', '고춧가루 두목', 6.4, 1]],
    /* 충남 여덟 고을(mob/c16~c23) */
    16: [['밤송이 요괴', '밤송이 대장', 6.6, 0], ['무덤지기 돌짐승', '큰 돌짐승', 6.2, 0], ['금강 잉어 사공', '잉어 사공 두령', 6.4, 0], ['금관 왕비 귀신', '금관 왕비 원혼', 6.4, 1]],
    17: [['황소 장사', '황소 대장', 6.2, 0], ['새우 창병', '새우 장군', 6.4, 0], ['토굴 두더지', '두더지 두목', 6.4, 0], ['김 도깨비', '김 도깨비 두령', 6.6, 1]],
    18: [['낙화암 원혼', '낙화암 큰 원혼', 6.4, 0], ['백마강 백마 귀신', '백마 귀신 대장', 6.0, 0], ['도깨비 기와', '큰 도깨비 기와', 6.4, 0], ['향로 요괴', '큰 향로 요괴', 6.6, 1]],
    19: [['굴 껍데기 장사', '왕굴 장사', 6.4, 0], ['성문 요괴', '큰 성문 요괴', 6.2, 0], ['소금 거인', '소금 대왕', 6.2, 0], ['가창오리 궁수', '가창오리 두령', 6.6, 1]],
    20: [['오골계 검객', '오골계 두령', 6.6, 0], ['황산벌 갑옷 귀신', '황산벌 장군 귀신', 6.2, 0], ['굴비 장사', '굴비 두목', 6.4, 0], ['딸기 요괴', '딸기 대장', 6.6, 1]],
    21: [['은행나무 장수', '은행나무 대장군', 6.4, 0], ['초가집 요괴', '큰 초가집 요괴', 6.2, 0], ['왜가리 선비', '왜가리 대감', 6.4, 0], ['온천 김 귀신', '온천 큰 귀신', 6.6, 1]],
    22: [['주꾸미 요괴', '왕주꾸미', 6.4, 0], ['소라게 무사', '왕소라게', 6.4, 0], ['모래 괴물', '모래 대왕', 6.2, 0], ['해당화 요괴', '해당화 대장', 6.6, 1]],
    23: [['진흙 괴물', '진흙 대왕', 6.2, 0], ['석탄 요괴', '석탄 대장', 6.4, 0], ['해파리 귀신', '왕해파리', 6.4, 0], ['벼루 요괴', '큰 벼루 요괴', 6.6, 1]] };
  const P = window.GLB; if (P) for (const k in A) if (!T[k]) { P['sm_atlas_c' + k] = 'mob/c' + k + '.webp'; T[k] = A[k]; }
} catch (e) { console.log('mob table', e.message); } })();
/* 맞춤: 도전 곡옥 · 도전 권장 전투력 표시 · 사냥 뒤쪽 난이도 · 윗등급으로 갈아입을 때 강화 넘겨받기 */
(() => { 'use strict'; const W = window, D = document; try { if (!W.MV || !SV || !SV.idle || W.__tune) return; } catch (e) { return; } const X = W.__tune = Object.assign({ on: 1, n0: 1100, n1: 1800, F: 1, rec: 1, carry: .6 }, W.__tuneCF || {});
  const say = (t, ms) => { try { pdSay(t, ms || 3600); } catch (e) {} };
  /* ── 사냥: 1,100단계까지는 그대로, 그 뒤로 요괴 체력을 서서히 올린다 ── */
  X.f = n => { if (!X.on || !(n > X.n0)) return 1; return Math.pow(X.F, Math.min(1, (n - X.n0) / (X.n1 - X.n0))); };
  for (const k of ['mobHp', 'mobH', 'bossHp']) { const o = MV[k]; if (typeof o === 'function') MV[k] = function (n) { const v = o.apply(this, arguments); return typeof v === 'number' && typeof n === 'number' ? Math.round(v * X.f(n)) : v; }; }
  /* ── 도전 권장 전투력: 12-28 21:57 회장님 "그렇게 안 오르잖아": 화면 숫자를 1.3배로 부풀려 보여 줘서 30만씩이 40만씩으로 보였다 → 정한 값 그대로 보여 주고(100만 · 130만 · 160만 …). 실제로 해 보니 권장 전투력이면 40초 안에 깨진다 ── */
  X.recOf = v => Math.round(v * X.rec);
  { const o = MV.chalHtml; if (o) MV.chalHtml = function () { let h = o.apply(this, arguments); if (!X.on || typeof h !== 'string') return h; try { let need = 0; h = h.replace(/(권장 파티 전투력<em>)([\d,]+)(<\/em>)/, (m, a, n, c) => { need = X.recOf(+n.replace(/,/g, '')); return a + need.toLocaleString('en-US') + c; }); if (need && MV.partyPow() < need) h = h.replace(/<span>(내 파티<em>)/, '<span class="no">$1'); } catch (e) { X.err = String(e); } return h; }; }
  /* ── 동료 레벨: 앞으로 국이연과 똑같이 오른다. 이미 더 높은 동료는 내리지 않고, 국이연이 따라올 때까지 그 레벨에 머문다 ── */
  { const K = 'pd_clv', L = W.localStorage; let F = null; try { F = JSON.parse(L.getItem(K)); } catch (e) {} if (!F || typeof F !== 'object') F = {};
    X.clv = () => { if (!X.on) return; const i = SV.idle, c = i && i.cxp; if (!c) return; const me = i.lv || 1; let ch = 0; for (const w of ['cmpA', 'cmpM']) { const q = c[w]; if (!q || typeof q.lv !== 'number') continue; if (typeof F[w] !== 'number') { F[w] = q.lv; ch = 1; } const want = Math.max(F[w], me); if (q.lv !== want) { q.lv = want; q.xp = 0; X.clvN = (X.clvN || 0) + 1; } else if (q.xp) q.xp = 0; } if (ch) { try { L.setItem(K, JSON.stringify(F)); } catch (e) {} setTimeout(() => say('이제 동료 레벨은 국이연과 똑같이 올라요', 5000), 9000); } };
    setInterval(() => { try { X.clv(); } catch (e) { X.err = String(e); } }, 1000); try { X.clv(); } catch (e) {} }
  /* ── 강화 넘겨받기: 같은 칸의 윗등급 장비로 갈아입을 때 낀 장비 강화의 10분의 6을 옮긴다 ── */
  const inv = id => SV.inv.find(i => i.id === id), eqOf = it => it.c === 'gu' ? (SV.ceq || {}).cmpA : it.c === 'mu' ? (SV.ceq || {}).cmpM : SV.eq;
  X.can = it => { if (!X.on || !it) return null; const m = eqOf(it); if (!m) return null; const cur = inv(m[it.s]); if (!cur || cur.id === it.id || (cur.c || 'sw') !== (it.c || 'sw')) return null; if ((it.r || 0) <= (cur.r || 0)) return null; const lv = 1 + Math.round(((cur.lv || 1) - 1) * X.carry); return lv > (it.lv || 1) ? { cur, lv } : null; };
  X.move = it => { const q = X.can(it); if (!q) return 0; it.lv = q.lv; q.cur.lv = 1; try { MV.flow(); W.save && save(); } catch (e) {} say('「' + (q.cur.n || '낀 장비') + '」의 강화를 넘겨받아 +' + (it.lv - 1) + '이 됐어요'); return 1; };
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = '#pdIt .pdCy{display:block;margin:6px 0 0;padding:9px 6px;border-radius:10px;text-align:center;font-style:normal;font-weight:800;font-size:14.5px;color:#3a2508;background:linear-gradient(180deg,#ffe9a8,#e9b94c);border:1px solid #fff0c2;cursor:pointer}#pdIt .pdCy small{display:block;font-weight:600;font-size:11.5px;opacity:.8}'; D.head.appendChild(st);
  const btn = () => { const q = D.getElementById('pdIt'); if (!q || !q.offsetWidth) return; const it = inv(q.dataset.id), c = X.can(it); let b = q.querySelector('.pdCy'); if (!c) { if (b) b.remove(); return; } const h = '강화 넘겨받기 → +' + (c.lv - 1) + '<small>지금 낀 「' + (c.cur.n || '장비') + '」 +' + ((c.cur.lv || 1) - 1) + ' 은 +0 이 돼요</small>'; if (!b) { b = D.createElement('i'); b.className = 'pdCy'; const a = q.querySelector('.bt') || q.lastElementChild; a.before(b); b.addEventListener('click', e => { e.stopPropagation(); if (!b.dataset.s) { b.dataset.s = 1; b.firstChild.textContent = '한 번 더 누르면 넘겨받아요'; return; } const t = inv(q.dataset.id); if (X.move(t)) { b.remove(); const x = q.querySelector('.x'); x && x.click(); } }); } if (!b.dataset.s && b.innerHTML !== h) b.innerHTML = h; };
  let tq = 0; const w = new MutationObserver(() => { if (!tq) tq = setTimeout(() => { tq = 0; try { btn(); } catch (e) { X.err = String(e); } }, 0); }); const look = () => { const e = D.getElementById('bagPop'); if (e && !e.__ty) { e.__ty = 1; w.observe(e, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'data-id'] }); } }; look(); new MutationObserver(look).observe(D.getElementById('app') || D.body, { childList: true });
})();
/* 맞을 때 번쩍임: 요괴가 통째로 하얗게 사라지지 않고 모습이 보이게 약하게 한다 */
(() => { const W = window, V = 1.8; const go = () => { try { const B = W.MV && MV._mobBK; if (!B) return; for (const k in B) { const m = B[k] && B[k].im; if (!m || m.__soft || !m.setColorAt) continue; m.__soft = 1; const o = m.setColorAt; m.setColorAt = function (i, c) { if (c.r > 2.5 && c.g > 2.5 && c.b > 2.5) { const r = c.r, g = c.g, b = c.b; c.setRGB(V, V, V); const z = o.call(this, i, c); c.r = r; c.g = g; c.b = b; return z; } return o.call(this, i, c); }; } } catch (e) {} }; setInterval(go, 1000); })();
/* 처음 온 사람: 켜질 때 잘못 들어오던 엽전 5만 3천을 뺀다(어떤 사람은 받고 어떤 사람은 못 받던 것) */
(() => { let n = 0; const t = setInterval(() => { try { const i = SV.idle; if ((i.lv || 1) <= 1 && !(i.st > 0) && SV.gold >= 50000) { SV.gold = Math.max(0, SV.gold - 53000); clearInterval(t); } } catch (e) {} if (++n > 60) clearInterval(t); }, 100); try { const i = SV.idle; if ((i.lv || 1) <= 1 && !(i.st > 0) && SV.gold >= 50000) SV.gold = Math.max(0, SV.gold - 53000); } catch (e) {} })();
/* 레이드·탑의 피해량 표: 다른 동료를 끼웠으면 그 동료 이름으로 보여준다 */
(() => { const D = document, nm = w => { try { const k = (SV.idle.cslot || {})[w]; return k && MV.HEROC[k] && MV.HEROC[k].n; } catch (e) { return ''; } }; const fix = e => { const a = nm('cmpA'), m = nm('cmpM'); if (!a && !m) return; const w = D.createTreeWalker(e, 4); let n; while ((n = w.nextNode())) { const t = n.data; let v = t; if (a) v = v.replace('진량화', a); if (m) v = v.replace('문다람', m); if (v !== t) n.data = v; } }; setInterval(() => { try { for (const id of ['pdDkC', 'pdDkB']) { const e = D.getElementById(id); if (e && !e.__nm) { e.__nm = 1; fix(e); new MutationObserver(() => fix(e)).observe(e, { childList: true, subtree: true, characterData: true }); } } } catch (e) {} }, 700); })();

/* 첫 싸움 버그 고침(12-27 21:58): 시작 화면 뒤에서 잠깐 도는 옛 싸움의 센 요괴(brute, 체력 2640·공격 14.4)가 사냥길에 그대로 남아, 켤 때마다 맨 앞에서 길을 막았다(새 사람은 여기서 쓰러질 뻔). 사냥길 요괴는 모두 _line 표시가 있으므로, 켠 직후 표시 없는 것을 치운다. 끄기 MV.STRAY = 0 */
(() => { let t0 = 0; const tm = setInterval(() => { try { const G = window.__G && window.__G(); if (!G || !G.idle) return; if (!t0) t0 = Date.now(); if (MV.STRAY === 0 || Date.now() - t0 > 6000 && !document.getElementById('pdStart')) { clearInterval(tm); return; } for (let i = G.en.length - 1; i >= 0; i--) { const e = G.en[i]; if (e && !e._line && !e.boss && !e._rock && !e.g) G.en.splice(i, 1); } } catch (e) {} }, 60); })();
