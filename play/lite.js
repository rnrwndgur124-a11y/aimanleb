/* 렉·발열 줄이기. 화면 모양은 그대로 두고 헛일만 없앤다.
   ① 이미 그림칩에 올린 그림을 복사본을 만들 때마다 다시 올리지 않는다(흙 튀김 조각 하나마다 배경 그림 전체를 다시 올리고 있었다)
   ② 자리가 거의 안 바뀌는 큰 판의 위치를 1초에 45번씩 다시 재지 않는다 */
(() => {
  const W = window, D = document; if (W.__lite) return; const T = W.__lite = { skip: 0, up: 0 };
  try { const P = W.THREE && THREE.Source && THREE.Source.prototype, d = P && Object.getOwnPropertyDescriptor(P, 'needsUpdate');
    if (d && d.set) Object.defineProperty(P, 'needsUpdate', { configurable: true, get: d.get, set(v) { if (v === true) { const m = this.data; if (m instanceof HTMLImageElement && m.complete && m.naturalWidth) { if (this.__pdS === m.src && this.version > 0) { T.skip++; return; } this.__pdS = m.src; } T.up++; } d.set.call(this, v); } }); } catch (e) { T.err = String(e); }
  const TTL = 120, hold = id => { const e = D.getElementById(id); if (!e || e.__pdR) return; e.__pdR = 1; const f = Element.prototype.getBoundingClientRect; let r = null, t = -1e9; const drop = () => { t = -1e9; }; e.getBoundingClientRect = function () { const n = performance.now(); if (!r || n - t > TTL) { r = f.call(this); t = n; } return r; }; addEventListener('resize', drop); addEventListener('orientationchange', drop); };
  ['gl', 'app', 'hud', 'lineHp'].forEach(hold);
  /* ③ 두령을 이기고 다음 단계로 넘어갈 때 체력 1로 남은 졸개가 따라와, 새 고을 그림판에 없는 모습이라 몸 없이 체력바만 보였다. 넘어가는 순간 치운다 */
  let last = -1; setInterval(() => { try { const n = SV.idle.st; if (last >= 0 && n > last && G && Array.isArray(G.en)) for (let i = G.en.length - 1; i >= 0; i--) { const e = G.en[i]; if (e && e.hp <= 1 && e.mhp > 20) { G.en.splice(i, 1); T.gone = (T.gone || 0) + 1; } } last = n; } catch (e) {} }, 60);
})();
