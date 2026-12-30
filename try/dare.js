/* 도전(바위 깨기) 난이도: 10단계가 100만, 그다음부터 한 단계 깰 때마다 권장 전투력이 30만씩 오른다(130만, 160만, 190만 …).
   이미 하던 사람은 단계 숫자를 그대로 두고, 지금 단계의 난이도에 가장 가까운 자리부터 이어 간다. */
(() => {
  const W = window, MV = W.MV; if (!MV || !MV.chalRec || !MV.chalRew || W.__pdch) return; try { if (!SV) return; } catch (e) { return; }
  const TB = [1, 1, 2, 4, 7, 12, 20, 30, 45, 70, 100], tab = t => t < 1 ? 1 : t <= 10 ? TB[t] : 100 + 30 * (t - 10), OLD = 1.15;
  const off = () => { const s = SV, c = Math.max(1, (s.idle && s.idle.chal) | 0); if (!s.pdch || typeof s.pdch.o !== 'number') { let b = 1, d = 1e9; if (c > 1) for (let t = 1; t < 4000; t++) { const e = Math.abs(tab(t) - OLD * c); if (e < d) { d = e; b = t; } else if (tab(t) > OLD * c) break; } s.pdch = { o: c > 1 ? c - b : 0 }; } return s.pdch.o; };
  const rec = n => tab(Math.max(1, (n | 0)) - off()) * 1e4; /* 파티 전투력 */
  MV.chalRec = n => rec(n) / 2.3;
  const w0 = MV.chalRew; MV.chalRew = n => { const r = Object.assign({}, w0(Math.max(1, Math.round(rec(n) / 11500)))); const t = Math.max(1, (n | 0) - off()); /* 곡옥은 뒤로 갈수록 줄이고(끝없이 쌓이지 않게) 엽전을 더 준다 */ r.gem = MV.MSW !== 0 /* 12-30 23:30 회장님 "도전도 맞는지 체크해야해 엄청 곡옥 쓸어담을거같은대": 100·80·50·20 → 20·15·10·5 */ ? (t <= 10 ? 20 : t <= 30 ? 15 : t <= 100 ? 10 : t <= 300 ? 5 : t <= 1000 ? 2 : t % 10 === 0 ? 5 : 0) : t <= 10 ? 100 : t <= 30 ? 80 : t <= 100 ? 50 : t <= 300 ? 20 : t <= 1000 ? 5 : t <= 5000 ? 1 : t % 10 === 0 ? 10 : 0; r.gold = Math.round(r.gold * (t > 30 ? 6 : 3)); return r; };
  off(); W.__pdch = { rec, off, tab };
})();
