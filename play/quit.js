/* 12-29 14:08 회장님 "레이드도 포기하기 넣어 · 게임 도중에 포기할 수 있도록 해 버튼": 포기 단추가 있긴 했지만 아주 작고 필살기 판에 가려 안 보였다.
   레이드·한계의 탑·도전 중에는 오른쪽 위에 큰 「포기하기」를 늘 띄운다(필살기 위에도). 잘못 눌러 오늘 횟수를 날리지 않게 두 번 눌러야 나간다. 끄기 MV.QUITB = 0 */
(() => { 'use strict'; const W = window, D = document; if (W.__quit) return; const Q = W.__quit = { n: 0 };
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; const H = 'html' + ':not(#_)'.repeat(18) + ' body ';
  st.textContent = `${H}#pdArT .gv,${H}#pdRkT .pdrkgv{visibility:hidden!important;height:0!important;margin:0!important;padding:0!important;border:0!important;overflow:hidden!important}
${H}#pdQuit{position:fixed;right:max(12px,env(safe-area-inset-right));top:max(10px,env(safe-area-inset-top));z-index:99980;display:none;align-items:center;justify-content:center;box-sizing:border-box;min-width:92px;height:38px;padding:0 14px;border-radius:12px;border:1.5px solid rgba(255,255,255,.55);background:rgba(24,20,24,.88);color:#fff;font:400 15px/1 Jua,"Noto Sans KR",sans-serif;letter-spacing:-.2px;box-shadow:0 2px 8px rgba(0,0,0,.55);pointer-events:auto;cursor:pointer;user-select:none;-webkit-user-select:none;touch-action:manipulation}
${H}#pdQuit.on{display:flex}${H}#pdQuit.ask{background:#c8261c;border-color:#ffd9d2}`;
  (D.head || D.documentElement).appendChild(st);
  const b = D.createElement('div'); b.id = 'pdQuit'; b.setAttribute('role', 'button'); b.textContent = '포기하기'; D.body.appendChild(b);
  const src = () => D.querySelector('#pdArT .gv') || D.querySelector('#pdRkT .pdrkgv'); let t = 0; const calm = () => { clearTimeout(t); t = 0; b.classList.remove('ask'); b.textContent = '포기하기'; };
  b.addEventListener('pointerdown', ev => { ev.stopPropagation(); ev.preventDefault(); const s = src(); if (!s) { b.classList.remove('on'); return; } if (!t) { try { sfx('ui'); } catch (e) {} b.classList.add('ask'); b.textContent = '정말 포기?'; t = setTimeout(calm, 2600); return; } calm(); Q.n++; s.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true, isPrimary: true, pointerType: 'touch' })); b.classList.remove('on'); });
  b.addEventListener('click', ev => ev.stopPropagation());
  setInterval(() => { try { const on = !!src() && !(W.MV && MV.QUITB === 0); if (on !== b.classList.contains('on')) { b.classList.toggle('on', on); if (!on) calm(); } } catch (e) {} }, 150);
})();
