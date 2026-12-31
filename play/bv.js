/* 12-31 16:20 회장님 "자동 업뎃하게 하라고 사람들": 웹·원스토어판은 하는 중에 새 판이 올라오면 기록을 저장하고 저절로 새로 켠다(pub.sh 가 bv.json 에 새 번호를 적는다). 구글 앱은 hot.js 가 한다. 끄기 MV.AUTOUP = 0 */
(() => { 'use strict'; const W = window, D = document; if (W.__GP || W.__bv) return; const X = W.__bv = { b: 0, nx: 0, t: 0, err: '' }, L = W.localStorage;
  const ask = X.ask = async () => { try { const r = await fetch('bv.json?t=' + Math.floor(Date.now() / 6e4), { cache: 'no-store' }); if (!r.ok) return; const b = +(await r.json()).b || 0; if (!b) return; if (!X.b) { X.b = b; return; } if (b > X.b && !X.nx) { X.nx = b; X.t = Date.now(); } } catch (e) { X.err = String(e); } };
  setTimeout(ask, 6000); setInterval(ask, 3e5);
  const quiet = () => { try { return MV.AUTOUP !== 0 && !D.hidden && scene === 'play' && !MV._arena && !MV._rockOn && !(MV.winOpen && MV.winOpen()) && !D.querySelector('#pdStart,#pdMs.on,#pdGf1.on,#pdGf3,#awayPop,#pdNk1.on,#pdM4.on,.pdDk,#pdSt9,#pdRkW'); } catch (e) { return false; } };
  /* 받아 둔 옛 파일(10분)이 다 지난 뒤에 켜야 섞이지 않는다 */ const ripe = () => X.nx && Date.now() - X.t > 12e4 && performance.now() > 66e4 && +(L.getItem('kk_rl') || 0) !== X.nx; let tch = 0, hid = 0, q = 0, go = 0; addEventListener('pointerdown', () => { tch = Date.now(); }, true);
  const re = X.go = () => { if (go) return; go = 1; try { L.setItem('kk_rl', String(X.nx)); W.save && W.save(); } catch (e) {} setTimeout(() => location.reload(), 500); };
  D.addEventListener('visibilitychange', () => { if (D.hidden) hid = Date.now(); else { ask(); if (ripe() && hid && Date.now() - hid > 3e4 && quiet()) re(); } });
  setInterval(() => { if (go || !ripe()) return; q = quiet() && Date.now() - tch < 2e4 && Date.now() - tch > 2500 ? q + 1 : 0; if (q === 1) try { toast('새 내용이 올라왔어요 · 기록은 그대로 두고 새로 켤게요', 3000); } catch (e) {} if (q >= 4) re(); }, 1000);
})();
