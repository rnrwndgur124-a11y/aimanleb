/* 2026-12-30 겹 배경(회장님 "배경 참고해"): 하늘 · 먼 산과 호수 · 정자 · 나무와 등불 · 걷는 길 · 맨 앞 가지를 따로 깔고 거리마다 다른 빠르기로 움직인다.
   그림이 다 준비되기 전이나 겹 그림이 없는 고을은 예전 그림 한 장을 그대로 쓴다 */
(function () { 'use strict';
  const W = window, T = W.THREE || (typeof THREE !== 'undefined' ? THREE : null), MV = W.MV; if (!T || !MV || W.__bgx) return; const X = W.__bgx = { err: '', on: 0 };
  const LAY = MV.BGL = {"7":{"sky":[0,260],"far":[108,372],"mid":[42,356],"near":[26,360],"road":[332,1024],"top":[0,104],"bot":[918,1024]}};
  const ORD = ['sky', 'far', 'mid', 'near', 'road', 'top', 'bot'], RATE = { sky: .03, far: .1, mid: .36, near: .82, road: 1, top: 1.3, bot: 1.5 }, RO = { sky: -20, far: -19.9, mid: -19.8, near: -19.7, road: -19.6, top: 16.6, bot: 16.7 };
  /* 그림 1536칸 = 세상 너비 WD. 길 시작 줄(GR)이 예전 땅 줄 높이(GY)에 오게 놓는다 */
  const WD = 38.8, PXU = WD / 1536, GR = 392, GY = 3.58, Z = -3, VW = 46.39, K0 = 1.163; let M = null, cur = null, G = null, sc = null; const L = new T.TextureLoader(), SET = {};
  const scene = () => { try { return SC; } catch (e) { return null; } }, cam = () => { try { return CAM; } catch (e) { return null; } };
  const find = () => { const s = scene(); if (!s) return null; for (const m of s.children) if (m.isMesh && m.renderOrder === -20 && m.material && m.material.map && !m.__bgx) return m; return null; };
  const make = (k) => { if (SET[k]) return SET[k]; const S = SET[k] = { n: 0, g: new T.Group(), m: {} }, D = LAY[k], N = ORD.filter(n => D[n]); for (const n of N) { const t = L.load('bgl/' + k + '_' + n + '.webp', () => { S.n++; if (S.n === N.length) S.ok = 1; }, undefined, () => { S.bad = 1; }); t.wrapS = T.RepeatWrapping; t.wrapT = T.ClampToEdgeWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearFilter; t.generateMipmaps = false; if (T.sRGBEncoding && M && M.material.map.encoding) t.encoding = M.material.map.encoding; const [y0, y1] = D[n], h = (y1 - y0) * PXU, front = n === 'top' || n === 'bot', mt = new T.MeshBasicMaterial({ map: t, transparent: n !== 'sky', depthTest: false, depthWrite: false, fog: false }); mt.toneMapped = M ? M.material.toneMapped : true; const q = new T.Mesh(new T.PlaneGeometry(1, 1), mt); q.scale.set(VW, h, 1); q.position.set(0, GY + (GR - (y0 + y1) / 2) * PXU, 0); q.renderOrder = RO[n]; q.frustumCulled = false; q.__bgx = 1; t.repeat.x = VW / WD; S.m[n] = q; S.g.add(q); } S.g.position.z = Z; return S; };
  /* 12-31 18:35 회장님 "저기 영상애는 몹들이안보이냐?": 요괴 그림판은 '불투명'으로 먼저 그려지는데 겹 배경(가장자리가 비치는 그림)이 그 뒤에 그려져 파주에서만 요괴를 덮었다. 겹 배경이 켜진 동안 요괴도 같은 차례(renderOrder)로 그리게 한다 */
  let mt9 = 0; const mobs = (on) => { const s = scene(); if (!s) return; s.traverse(m => { if (m.isInstancedMesh && m.material && m.material.uniforms && m.material.uniforms.cell && m.material.transparent !== on) { m.material.transparent = on; m.material.needsUpdate = true; } }); };
  const off = () => { if (G) try { mobs(false); } catch (e) {} if (G && G.g.parent) G.g.parent.remove(G.g); if (M) M.layers.set(0); G = null; X.on = 0; };
  const tick = () => { requestAnimationFrame(tick); try {
      const s = scene(), c = cam(); if (!s || !c) return; if (!M || M.parent !== s) { off(); M = find(); if (!M) return; }
      const im = M.material.map && M.material.map.image, r = im && /bgt\/(\d+)\./.exec(im.src || ''), k = r ? r[1] : null; if (k !== cur) { off(); cur = k; }
      if (MV.BGLX === 0 || !k || !LAY[k] || !M.visible) { if (G) off(); return; } const S = make(k); if (!S.ok || S.bad) return;
      if (!G) { G = S; s.add(S.g); M.layers.set(30); X.on = 1; } if (mt9++ % 20 === 0) mobs(true); const x = c.position.x; S.g.position.x = M.position.x; const col = M.material.color;
      for (const n in S.m) { const q = S.m[n], u = x * K0 * RATE[n] / WD; q.material.map.offset.x = u - Math.floor(u); q.material.color.copy(col); }
    } catch (e) { X.err = String(e && e.message || e); } }; tick();
})();
