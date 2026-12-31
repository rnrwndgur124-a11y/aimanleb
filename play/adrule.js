/* 12-30 20:32 회장님 "필요한거다해" (유튜브 「전설의 대장간 후예」의 광고 규칙에서 배운 것 · 방식만): 보고 싶을 때만 보는 광고를 덜 짜증 나게, 꼼수는 막게.
   ① 처음 15분(켜 놓고 논 시간)은 광고 없이 바로 준다(이미 하던 사람은 빼고) ② 하루 40번까지 ③ 광고가 없거나 15초 안에 안 뜨면 그냥 준다(하루 5번, 인터넷이 꺼져 있으면 안 준다). 구글 앱에서만 ③
   「엽전 2배」는 보상을 두 배로 만드는 광고라 ①에서 뺀다(__adHard). 기록 SV.adr = { s 논 시간, d 날, n 본 횟수, f 그냥 준 횟수 }. 끄기 MV.ADR = 0 */
(() => { 'use strict'; const W = window, D = document; let MV; try { MV = W.MV; if (W.__adr || !MV || typeof SV === 'undefined' || typeof adWatch !== 'function') return; } catch (e) { return; } const T = W.__adr = { err: '' }, FREE = MV.ADF15 === 1 ? 900 : 0 /* 12-31 14:30 회장님 "15분 광고유예없이 광고걍 뜨게하는게 좋은듯 · 그래야 사람들이 오류아니구나할듯" → 처음부터 광고를 보여 준다. 되돌리기 MV.ADF15 = 1 */, CAP = 40, GIFT = 5;
  const day = () => { const d = new Date(); return d.getFullYear() * 1e4 + (d.getMonth() + 1) * 100 + d.getDate(); }, st = T.st = () => { let q = SV.adr; if (!q || typeof q !== 'object') q = SV.adr = { s: SV.idle && ((SV.idle.lv || 1) > 12 || (SV.idle.st || 0) > 6) ? FREE : 0, d: 0, n: 0, f: 0 }; if (q.d !== day()) { if (day() > q.d) { q.d = day(); q.n = 0; q.f = 0; } } return q; }, say = t => { try { toast(t, 2600); } catch (e) {} };
  setInterval(() => { try { if (!D.hidden && SV && SV.idle) { const q = st(); if (q.s < FREE) q.s += 5; } } catch (e) { T.err = String(e); } }, 5000);
  const o = adWatch; adWatch = function (done, cancel, secs) { const no = () => { try { cancel && cancel(); } catch (e) {} }; if (MV.ADR === 0 || (SV.buy && SV.buy.noAdAll)) return o.apply(this, arguments); const q = st(), hard = W.__adHard; W.__adHard = 0;
    if (q.s < FREE && !hard) { W.__adFree = 1; try { sfx('chest'); } catch (e) {} say('처음 15분은 광고 없이 드려요'); try { done && done(); } finally { W.__adFree = 0; } return; }
    if (q.n >= CAP) { say('오늘 볼 수 있는 광고를 다 봤어요. 내일 또 만나요'); return no(); }
    let end = 0, hid = D.hidden, tm = 0; const see = () => { if (D.hidden) hid = 1; }; D.addEventListener('visibilitychange', see); const fin = () => { end = 1; clearTimeout(tm); D.removeEventListener('visibilitychange', see); };
    const gift = () => { if (end) return; fin(); if (navigator.onLine === false) { say('인터넷이 꺼져 있어서 광고를 볼 수 없어요'); return no(); } const z = st(); if (z.f >= GIFT) { say('지금은 볼 광고가 없어요. 잠시 뒤 다시 눌러 주세요'); return no(); } z.f++; W.__adFree = 1; say('지금은 볼 광고가 없어서 그냥 드려요'); try { done && done(); } finally { W.__adFree = 0; } };
    const app = !!(W.AndroidAds && W.AndroidAds.show); if (app) tm = setTimeout(() => { if (!hid) gift(); }, 15000);
    return o.call(this, () => { if (end) return; fin(); st().n++; done && done(); }, () => { if (end) return; if (app && !hid) return gift(); fin(); no(); }, secs); };
})();
