/* 렉·발열 줄이기. 화면 모양은 그대로 두고 헛일만 없앤다.
   ① 이미 그림칩에 올린 그림을 복사본을 만들 때마다 다시 올리지 않는다(흙 튀김 조각 하나마다 배경 그림 전체를 다시 올리고 있었다)
   ② 자리가 거의 안 바뀌는 큰 판의 위치를 1초에 45번씩 다시 재지 않는다 */
(() => {
  const W = window, D = document; if (W.__lite) return; const T = W.__lite = { skip: 0, up: 0 };
  try { const P = W.THREE && THREE.Source && THREE.Source.prototype, d = P && Object.getOwnPropertyDescriptor(P, 'needsUpdate');
    if (d && d.set) Object.defineProperty(P, 'needsUpdate', { configurable: true, get: d.get, set(v) { if (v === true) { const m = this.data; if (m instanceof HTMLImageElement && m.complete && m.naturalWidth) { if (this.__pdS === m.src && this.version > 0) { T.skip++; return; } this.__pdS = m.src; } T.up++; } d.set.call(this, v); } }); } catch (e) { T.err = String(e); }
  const TTL = 120, hold = id => { const e = D.getElementById(id); if (!e || e.__pdR) return; e.__pdR = 1; const f = Element.prototype.getBoundingClientRect; let r = null, t = -1e9; const drop = () => { t = -1e9; }; e.getBoundingClientRect = function () { const n = performance.now(); if (!r || n - t > TTL) { r = f.call(this); t = n; } return r; }; addEventListener('resize', drop); addEventListener('orientationchange', drop); };
  ['gl', 'app', 'hud', 'lineHp'].forEach(hold);
  /* ②-2 12-31 회장님 "발열 빨리 줄이고": 늘 떠 있는 칸의 크기·보임을 1초에 수십 번 다시 재던 것을 0.4초에 한 번으로. 잴 때마다 화면 전체 모양 계산이 다시 돌아 폰이 뜨거워졌다. 끄기 MV.LITEW = 0 */
  const HP = HTMLElement.prototype, OW = Object.getOwnPropertyDescriptor(HP, 'offsetWidth').get, OH = Object.getOwnPropertyDescriptor(HP, 'offsetHeight').get, OP = Object.getOwnPropertyDescriptor(HP, 'offsetParent').get, BR = Element.prototype.getBoundingClientRect; let gen = 0;
  const slow = e => { if (e.__pdW) return; e.__pdW = 1; const c = {}; const via = (k, f) => function () { const n = performance.now(), o = c[k]; if (o && o.g === gen && n - o.t < 400 && !(W.MV && MV.LITEW === 0)) return o.v; const v = f.call(e); c[k] = { t: n, g: gen, v }; return v; };
    Object.defineProperty(e, 'offsetWidth', { configurable: true, get: via('w', OW) }); Object.defineProperty(e, 'offsetHeight', { configurable: true, get: via('h', OH) }); Object.defineProperty(e, 'offsetParent', { configurable: true, get: via('p', OP) }); if (!e.__pdR) e.getBoundingClientRect = via('r', BR); };
  const Q = '#hkArc,#lineBar,#idleHud,#idleHud .ibar,#idleHud .itp,#idleHud .iups,#idleHud .iups .iup,#hkTop,#bagBtn,#skBtn,#sndBtn,#gemBox,.hk-side'; const find = () => { try { D.querySelectorAll(Q).forEach(slow); } catch (e) {} }; setInterval(find, 1500); find();
  for (const k of ['resize', 'orientationchange']) addEventListener(k, () => gen++); addEventListener('pointerdown', () => { gen++; setTimeout(() => gen++, 60); }, true); addEventListener('click', () => { gen++; setTimeout(() => gen++, 60); }, true); /* 누르면 바로 다시 잰다 */
  /* ③ 두령을 이기고 다음 단계로 넘어갈 때 체력 1로 남은 졸개가 따라와, 새 고을 그림판에 없는 모습이라 몸 없이 체력바만 보였다. 넘어가는 순간 치운다 */
  let last = -1; setInterval(() => { try { const n = SV.idle.st; if (last >= 0 && n > last && G && Array.isArray(G.en)) for (let i = G.en.length - 1; i >= 0; i--) { const e = G.en[i]; if (e && e.hp <= 1 && e.mhp > 20) { G.en.splice(i, 1); T.gone = (T.gone || 0) + 1; } } last = n; } catch (e) {} }, 60);
})();
