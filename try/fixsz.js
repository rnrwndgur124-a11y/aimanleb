/* 01-02 18:09 회장님 "국이연 죽고 올 때 크게 걸어오다가 작아진다 · 크기를 왜 왔다 갔다 하는 거야 고정으로 해놔야지":
   여자 국이연 · 구미호 둘 · 나리는 예전에 뽑은 달리기 · 스킬 그림이, 나중에 뽑은 싸우는 그림보다 8~14% 크게 그려져 있었다(머리 크기를 재서 확인: /home/claude/test/hd.py).
   어느 그림판이 나와도 싸울 때와 머리 크기가 똑같게 맞춘다. 걸어 들어올 때 몸이 앞뒤로 까딱이던 것도 없앤다. 끄기 MV.FIXSZ = 0 */
(() => { 'use strict'; let MV; try { MV = window.MV; if (!MV || MV._fxz || typeof drawWorld !== 'function') return; } catch (e) { return; } MV._fxz = 1;
  /* [달리기, 스킬 그림판, 예전 평타 그림판] */
  const K = MV.FIXK = { gukF: [.885, .87, .86], gumiM: [.93, .93, .985], gumiF: [.86, .88, .885], nari: [.91, .92, .92] };
  const sheet = m => { if (!m || !m.image) return -1; const k = m._swKey; if (k) return k === 'pl_guk' ? 0 : k === 'pl_guk2' ? 1 : 2; const s = String(m.image.currentSrc || m.image.src || '').split('?')[0]; const q = /pl_[A-Za-z]+([23]?)\.webp$/.exec(s); if (q) return q[1] === '2' ? 1 : q[1] === '3' ? 2 : 0; return m.image.width === 1512 ? (m._row ? 0 : 3) : m.image.width === 1440 ? 3 : -1; };
  const _d = drawWorld; drawWorld = function () { const r = _d.apply(this, arguments); try { if (MV.FIXSZ === 0) return r; const S = MV._plS, H = MV._hFx; if (!S || !H || !S.visible || MV._down) return r; const m = S.material.map, n = sheet(m); if (n < 0) return r;
      const k = (K[MV.swSkin ? MV.swSkin() : ''] || [1, 1, 1])[n] || 1, c = m.image.width === 1512 ? 168 : 180, g = S.scale.x < 0 ? -1 : 1, h = H * c / 180 * k; S.scale.set(g * h, h, 1); /* 168칸 그림은 발이 조금 아래에 그려져 있다 → 땅 높이도 맞춘다 */ if (c === 168) S.position.y += h * .045; if (MV._walkIn) S.material.rotation = 0; } catch (e) { if (!MV._fxzE) { MV._fxzE = 1; console.log('fixsz ' + e); } } return r; };
})();
