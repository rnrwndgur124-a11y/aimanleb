/* 12-29 14:08 회장님 "레이드도 포기하기 넣어 · 게임 도중에 포기할 수 있도록 해 버튼" + 14:46 "두 번 누르는 게 아니라 · 정말 나가시겠습니까 예 아니오 이게 떠야지":
   레이드·한계의 탑·도전 중 오른쪽 위에 큰 「포기하기」를 늘 띄운다(필살기 위에도). 누르면 「정말 나가시겠습니까?」 예 / 아니오. 끄기 MV.QUITB = 0 */
(() => { 'use strict'; const W = window, D = document; if (W.__quit) return; const Q = W.__quit = { n: 0 };
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; const H = 'html' + ':not(#_)'.repeat(18) + ' body ', F = 'Jua,"Noto Sans KR",sans-serif';
  st.textContent = `${H}#pdArT .gv,${H}#pdRkT .pdrkgv{visibility:hidden!important;height:0!important;margin:0!important;padding:0!important;border:0!important;overflow:hidden!important}
${H}#pdQuit{position:fixed;right:max(12px,env(safe-area-inset-right));top:max(10px,env(safe-area-inset-top));z-index:99980;display:none;align-items:center;justify-content:center;box-sizing:border-box;min-width:92px;height:38px;padding:0 14px;border-radius:12px;border:1.5px solid rgba(255,255,255,.55);background:rgba(24,20,24,.88);color:#fff;font:400 15px/1 ${F};letter-spacing:-.2px;box-shadow:0 2px 8px rgba(0,0,0,.55);pointer-events:auto;cursor:pointer;user-select:none;-webkit-user-select:none;touch-action:manipulation}
${H}#pdQuit.on{display:flex}
${H}#pdQuitW{position:fixed;inset:0;z-index:99985;display:none;align-items:center;justify-content:center;background:rgba(6,5,8,.62);touch-action:manipulation}
${H}#pdQuitW.on{display:flex}
${H}#pdQuitW .w{box-sizing:border-box;width:min(360px,86vw);padding:22px 20px 18px;border-radius:16px;border:1.5px solid #c9a253;background:#262326;color:#fff;text-align:center;box-shadow:0 10px 34px rgba(0,0,0,.6);font-family:${F}}
${H}#pdQuitW .t{margin:0;font:400 21px/1.35 ${F};color:#ffe08a;word-break:keep-all}
${H}#pdQuitW .s{margin:7px 0 0;font:400 14px/1.45 ${F};color:#d8d0cb;word-break:keep-all}
${H}#pdQuitW .r{display:flex;gap:10px;margin-top:17px}
${H}#pdQuitW .r div{flex:1;height:46px;display:flex;align-items:center;justify-content:center;border-radius:12px;font:400 18px/1 ${F};cursor:pointer;user-select:none;-webkit-user-select:none;border:1.5px solid rgba(255,255,255,.35)}
${H}#pdQuitW .y{background:#c8261c;color:#fff}
${H}#pdQuitW .n{background:#4a454b;color:#fff}`;
  (D.head || D.documentElement).appendChild(st);
  const b = D.createElement('div'); b.id = 'pdQuit'; b.setAttribute('role', 'button'); b.textContent = '포기하기'; D.body.appendChild(b);
  const w = D.createElement('div'); w.id = 'pdQuitW'; w.innerHTML = '<div class="w"><p class="t">정말 나가시겠습니까?</p><p class="s"></p><div class="r"><div class="y" role="button">예</div><div class="n" role="button">아니오</div></div></div>'; D.body.appendChild(w);
  const src = () => D.querySelector('#pdArT .gv') || D.querySelector('#pdRkT .pdrkgv'), shut = () => w.classList.remove('on'), ding = () => { try { sfx('ui'); } catch (e) {} };
  const raid = () => /토벌/.test((D.querySelector('#pdArT b') || {}).textContent || ''); let tm = 0;
  /* 누른 손가락이 떨어질 때 예/아니오가 같이 눌리지 않게, 창이 뜬 뒤 누르기 시작한 것만 받는다 */
  b.addEventListener('pointerdown', ev => { ev.stopPropagation(); ev.preventDefault(); if (!src()) return; ding(); w.querySelector('.s').textContent = raid() ? '나가면 이번에는 보상이 없어요. 오늘 다시 도전할 수 있어요.' : '나가면 이번 싸움은 진 것으로 끝나요.'; tm = performance.now(); w.classList.add('on'); });
  const act = ev => { ev.stopPropagation(); ev.preventDefault(); if (performance.now() - tm < 250) return; const y = ev.target.closest('.y'), n = ev.target.closest('.n'); if (!y && !n) return; ding(); shut(); if (!y) return; const s = src(); if (!s) return; Q.n++; s.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true, isPrimary: true, pointerType: 'touch' })); b.classList.remove('on'); };
  w.addEventListener('pointerdown', act); for (const e of [b, w]) for (const k of ['click', 'pointerup', 'touchstart', 'touchend']) e.addEventListener(k, ev => ev.stopPropagation(), { passive: true });
  setInterval(() => { try { const on = !!src() && !(W.MV && MV.QUITB === 0); if (on !== b.classList.contains('on')) b.classList.toggle('on', on); if (!on && w.classList.contains('on')) shut(); } catch (e) {} }, 150);
})();
