/* 창 손질(12-26 전체 점검): 글씨체 하나로 · 단추 줄과 체력 막대 띄우기 · 메뉴 숫자 대신 점 · 창을 열면 필살기 화면 숨기기 · 작은 폰에서 겹치고 잘리던 글자 · 틀린 안내 글 · 장비 뽑기 레전드리 2% */
(() => { 'use strict'; const W = window, D = document; try { if (!W.MV || !SV || W.__trim) return; } catch (e) { return; } const X = W.__trim = { on: 1 }, H = 'html' + ':not(#_)'.repeat(18) + ' body ', FF = 'font-family:PTD,Pretendard,"Noto Sans KR","Apple SD Gothic Neo",sans-serif!important';
  const OLD = ['#pdSay', '#pdGr', '#pdCg', '#pdCgR', '#pdNb', '#pdSv', '#pdMg', '#pdOdd', '#pdBuyQ', '#pdBTut', '#pdBst', '#pdEvo', '#pdGift', '#pdRS', '#pdPz', '#pdPw', '#pdCsk' /* 12-27 동료 기술 고르는 창이 혼자 옛 글씨체였다 */], all = (s, f) => s.map(f).join(',');
  const P = 'background:#1a181a!important;border:1.5px solid rgba(255,255,255,.16)!important;border-radius:14px!important;box-shadow:0 14px 50px rgba(0,0,0,.7)!important';
  const YL = 'background:linear-gradient(180deg,#ffe9a8,#e9b94c)!important;color:#3a2508!important;border:1px solid #fff0c2!important;text-shadow:none!important', GR = 'background:linear-gradient(180deg,#4b454b,#353035)!important;color:#f4eee4!important;border:1px solid #857a84!important;text-shadow:none!important', TL = 'background:linear-gradient(180deg,#8fd6df,#4c9aa6)!important;color:#0d2a30!important;border:1px solid #bfeaf0!important;text-shadow:none!important', RD = 'background:linear-gradient(180deg,#d85a48,#a83428)!important;color:#fff!important;border:1px solid #f0a094!important;text-shadow:none!important';
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = `
${H}#idleHud .ipf .inick{flex:0 0 auto!important;overflow:visible!important}${H}#idleHud .ipf.pdLg .icp em{font-size:.82em!important;letter-spacing:-.4px!important}${H}#idleHud .ipf.pdXl .icp em{font-size:.7em!important;letter-spacing:-.6px!important}
${all(OLD, s => H + s + ',' + H + s + ' *')},${H}.itp::after{${FF}}
${H}.itp::after{font-weight:600!important;letter-spacing:-.2px}
${H}#pdRS>div{font-weight:700!important;letter-spacing:-.4px}
${all(['#pdMg', '#pdOdd', '#pdBTut', '#pdBst', '#pdEvo'], s => H + s)}{font-weight:600!important}
/* 메뉴: 숫자 대신 빨간 점 */
${H}#pdMenuBtn em{font-size:0!important;min-width:0!important;width:12px!important;height:12px!important;padding:0!important;border-radius:50%!important;top:-4px!important;right:-4px!important;left:auto!important;background:#ff3b30!important}
/* 위쪽 막대의 작은 국이연: 윗줄 그림이 조금 비치던 것 */
${H}.itp .pdwk{clip-path:inset(11px 0 0 0)}
/* 전사·궁수·법사 줄(회장님 12-26 18:42): 스킬 칸 왼쪽 끝부터 필살기 오른쪽 끝까지 딱 맞추고, 고른 것만 하얗게 튀지 않게 금색 글자와 테두리로만 알린다. 싸움터 체력 막대에도 닿지 않게 조금 낮춘다 */
${H}#clsTab{translate:0 7px;left:1px!important;right:-93px!important;width:auto!important;max-width:none!important;gap:5px!important;justify-content:flex-end!important}
${H}#clsTab>*{height:27px!important;line-height:25px!important;position:relative;box-sizing:border-box}
${H}#clsTab>*::after{content:"";position:absolute;inset:-7px -2px}
${H}#clsTab>[data-c]{flex:1 1 0!important;min-width:0!important;padding:0!important;text-align:center;font-size:0!important;font-weight:600!important;color:#cfc9c2!important;background:rgba(18,17,20,.72)!important;border:1.5px solid rgba(255,255,255,.15)!important}
${H}#clsTab>[data-c]::before{font-size:15.5px!important;${FF};font-weight:700!important}${H}#clsTab>.c0::before{content:"전사"}${H}#clsTab>.c2::before{content:"궁수"}${H}#clsTab>.c1::before{content:"법사"}
${H}#clsTab>[data-c].on{color:#ffe2a0!important;border-color:#e7c47a!important;background:rgba(46,38,24,.86)!important}
${H}#clsTab>.pdauto{flex:0 0 auto!important;padding:0 5px 0 9px!important;font-size:14.5px!important;letter-spacing:-.4px;white-space:nowrap}
/* 토벌·탑의 「실시간 기여도」는 왼쪽 아래로(회장님 12-26 20:13) */
${H}#pdDkC{top:auto!important;bottom:calc(8px + env(safe-area-inset-bottom,0px))!important;left:calc(8px + env(safe-area-inset-left,0px))!important}
/* 창이 열려 있으면 필살기 화면이 창을 덮지 않는다 */
${H}#app.pdwin #pdUltCut,${H.trim()}.pdwin #pdHc{display:none!important}
/* 합성·분해·확률·구매 확인·백귀야행 창도 다른 창과 같은 모양 */
${H}#pdMg .bx,${H}#pdOdd .w,${H}#pdBuyQ2,${H}#pdBTut .bx,${H}#pdEvo .bx,${H}#pdBst .pdbx{${P}}
${H}#pdMg h2,${H}#pdEvo h2{background:linear-gradient(180deg,#272426,#1e1c1e)!important;color:#f5f3ef!important;font-weight:700!important;font-size:20px!important}
${H}#pdMg h2{padding-top:0!important;padding-bottom:0!important;min-height:46px!important;height:46px!important}${H}#pdMg h2 .pdXX{width:38px!important;height:38px!important}${H}#pdMg .bx>p{margin-top:6px!important;margin-bottom:6px!important}${H}#pdMg .bx{max-height:none!important}${H}#pdMg .ls{max-height:none!important;overflow:visible!important;flex:none!important}
${H}#pdMg .cf>i{background:#2b282b!important;border:1px solid rgba(255,255,255,.15)!important;color:#beb9b4!important;font-weight:700!important}
${H}#pdMg .cf>i.on{background:#d8cdb9!important;border-color:#d8cdb9!important;color:#302b27!important}
${H}#pdMg .r2{background:#242124!important;border:1px solid rgba(255,255,255,.12)!important}
${H}#pdMg .bt{align-items:center!important}${H}#pdMg .bt .go{margin:0!important;font-weight:800!important}
${H}#pdMg .bt .go.cl{${GR}}${H}#pdMg .bt .go.al{${TL}}${H}#pdMg .bt .go:not(.cl):not(.al){${YL}}${H}#pdMg .bt .go.red:not(.cl):not(.al){${RD}}
${H}#pdBuyQ2 h3{color:#f5f3ef!important;font-weight:800!important;text-shadow:none!important}${H}#pdBuyQ2 .bt>i{font-weight:800!important}${H}#pdBuyQ2 .bt>i.n{${GR}}${H}#pdBuyQ2 .bt>i.y{${YL}}
${H}#pdOdd h3{font-weight:800!important}${H}#pdOdd .w>h3:first-of-type{padding:2px 46px 12px!important;margin:0!important}${H}#pdOdd .ok{${YL};font-weight:800!important}
${H}#pdOdd .pdOx{position:sticky;top:0;float:right;z-index:3;width:38px;height:38px;margin:-6px -10px -36px 0;border-radius:50%;background:#262326;border:1px solid #857a84;color:#fff;font-size:20px;line-height:36px;text-align:center;font-weight:800;cursor:pointer}
${H}#pdBst .pdbh{background:linear-gradient(180deg,#272426,#1e1c1e)!important}
${H}#pdBTut .r,${H}#pdBTut .bx>div{border-color:rgba(255,255,255,.12)}
/* 글자·그림 자잘한 것 */
${H}#pdCard h2 .gm::before{display:none!important}
${H}#pdTal .bt.go img{margin-right:5px!important}
${H}#pdEvo h2 .pdOrb{display:none!important}${H}#pdEvo h2 em{display:inline-flex!important;align-items:center;gap:6px;font-style:normal}
/* 도전 창: 보상 줄이 두 줄로 꺾이지 않게 */
${H}#shopPop .pdHc .rw>*{white-space:nowrap!important;flex:none!important}
/* 가방 위 단추 줄: 좁은 폰에서 창 밖으로 나가지 않게 */
${H}#bagPop .pdtabs{max-width:100%}
${H}#bagPop .pdtabs.pdfit>div{padding-left:9px!important;padding-right:9px!important;font-size:13.5px!important}${H}#bagPop .pdtabs.pdfit{gap:3px!important}
@media (max-width:860px),(max-aspect-ratio:2/1){
${H}#pdShop .pdsc{flex-wrap:wrap!important;align-items:center!important;row-gap:8px!important}
${H}#pdShop .pdsc>img{flex:0 0 auto!important;width:64px!important;height:64px!important}
${H}#pdShop .pdsc>.pdsx{flex:1 1 calc(100% - 84px)!important;min-width:0!important}
${H}#pdShop .pdsc>.pdpr{flex:1 1 100%!important;margin:0!important;text-align:center;justify-content:center}
${H}#pdShop .pdgw .pdHod{right:auto!important;left:12px!important;top:96px!important;bottom:auto!important;padding:3px 9px!important;font-size:13px!important}
${H}#pdShop .pdgw .pdgt{min-height:126px!important;align-items:flex-start!important}
${H}#pdShop .pdgw .pdsx>b{font-size:17px!important;white-space:nowrap}
${H}#pdShop .pdgb{gap:5px!important}${H}#pdShop .pdgb .pdpr{padding-left:0!important;padding-right:0!important;min-width:0!important;flex:1 1 0!important}${H}#pdShop .pdgb .pdpr span{font-size:13px!important;letter-spacing:-.5px;white-space:nowrap}
}
@media (max-width:720px){${H}#pdShop .pdgb .pdpr b{font-size:15px!important}${H}#pdShop .pdgb .pdpr span{font-size:11px!important}${H}#pdShop .pdgb .pdpr span img{width:13px!important;height:13px!important;margin-right:1px!important}
${H}#bagPop .pdtabs.pdfit>div{padding-left:7px!important;padding-right:7px!important;font-size:12.5px!important}}`; D.head.appendChild(st);
  /* 창이 열렸는지: 화면의 4분의 1을 넘게 덮는 창이 하나라도 켜져 있으면 pdwin */
  const SKIP = /^(gl|pdHc|pdUltCut|pdHd|pdGd|pdRS|pdHB|idleHud|hud|lineBar|pdPz|pdSay|pdMap|pdNb|pdCb)$/, big = e => { const r = e.getBoundingClientRect(); if (r.width * r.height < innerWidth * innerHeight * .25) return 0; const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > .05 && s.pointerEvents !== 'none'; };
  const win = () => { if (D.body.classList.contains('pdarena') || !D.body.classList.contains('idle-on')) return 0; /* 토벌·탑 싸움 화면은 창이 아니다: 필살기 화면이 그대로 나와야 한다 */ const fb = D.getElementById('pdDkB'); if (fb && fb.offsetWidth) return 0; for (const [x, y] of [[.5, .42], [.8, .3]]) { const e = D.elementFromPoint(innerWidth * x, innerHeight * y); if (!e || e.tagName === 'CANVAS' || e === D.body || e.id === 'app') continue; let a = e; while (a.parentElement && a.parentElement !== D.body && a.parentElement.id !== 'app') a = a.parentElement; if (a.id && !SKIP.test(a.id) && big(a)) return 1; } return 0; };
  /* 필살기 화면이 뜨는 순간에만 본다(평소에는 일을 하지 않는다) */
  const flag = v => { const A = D.getElementById('app'); if (D.body.classList.contains('pdwin') !== !!v) D.body.classList.toggle('pdwin', !!v); if (A && A.classList.contains('pdwin') !== !!v) A.classList.toggle('pdwin', !!v); };
  const cut = () => { const a = D.getElementById('pdHc'), b = D.getElementById('pdUltCut'), on = (a && a.classList.contains('on')) || (b && b.classList.contains('pdsh')); flag(on ? win() : 0); return on; }; X.win = win;
  let ct = 0; const cutW = () => { try { if (cut() && !ct) ct = setInterval(() => { try { if (!cut()) { clearInterval(ct); ct = 0; } } catch (e) { clearInterval(ct); ct = 0; } }, 140); } catch (e) { X.err = String(e); } };
  const cs = new WeakSet(), cutSee = () => { for (const id of ['pdHc', 'pdUltCut']) { const e = D.getElementById(id); if (e && !cs.has(e)) { cs.add(e); new MutationObserver(cutW).observe(e, { attributes: true, attributeFilter: ['class'] }); cutW(); } } };
  /* 틀린 안내 글 고치기: 창이 그려질 때마다 그 창 안의 글자만 본다 */
  const RP = [['오른쪽 아래 「도전」', '왼쪽 아래 「도전」'], ['거대 보스에게 60초 동안 피해를 넣어요 · 하루 3번', '60초 안에 거대 보스를 쓰러뜨려요 · 보스마다 하루 1번'], ['단계 클리어 · 월간 패스 · 7일 출석', '단계 클리어 · 7일 출석'], ['유니크 9%', '유니크 8%'], ['레전드리 1%', '레전드리 2%'], [/ · 치명타 \+0\.0(?!\d)/, ''], [/ · 이동 \+0\.0(?!\d)/, ''],
    ['전사 장비는 국이연, 궁수 장비는 진량화, 마법사 장비는 문다람만 낄 수 있어요.', '전사 장비는 국이연이, 궁수 장비는 궁수 동료가, 마법사 장비는 마법사 동료가 껴요.'], ['오른쪽 아래 칸(6칸)에 넣은 스킬만 쓰고, 메뉴 「스킬」에서 설명을 볼 수 있어요.', '오른쪽 아래 6칸에 넣은 스킬만 쓰고, 칸을 누르면 스킬을 고르고 설명을 볼 수 있어요.'], ['메뉴 「동료 카드」에서 싸움터에 넣거나 뺄 수 있어요.', '메뉴 「동료 카드」에서 싸움터에 넣거나 뺄 수 있고, 「동료 뽑기」는 하루 한 번 무료예요. 조각을 모으면 동료 카드가 되고, 같은 카드를 모으면 별이 올라 더 강해져요.']];
  const fixT = root => { const w = D.createTreeWalker(root, 4); let n; while ((n = w.nextNode())) { const t = n.data; if (t.length < 5) continue; let v = t; for (const [a, b] of RP) if (typeof a === 'string' ? v.includes(a) : a.test(v)) v = v.replace(a, b); if (v !== t) n.data = v; } };
  const seen = new WeakSet(), IDS = ['pdGd', 'pdDQ', 'pdMini', 'pdEvo', 'pdShop', 'pdCard', 'pdHelp', 'bagPop', 'pdOdd', 'shopPop', 'pdEnh2'];
  const fit = () => { const t = D.querySelector('#bagPop .pdtabs'); if (!t || !t.offsetWidth) return; t.classList.remove('pdfit'); const L = [...t.children].filter(e => e.offsetWidth), z = L[L.length - 1], b = t.closest('.br') || t.parentElement; if (z && b && z.getBoundingClientRect().right > b.getBoundingClientRect().right - 2) t.classList.add('pdfit'); };
  const odd = e => { const w = e.querySelector('.w'); if (w && !w.querySelector('.pdOx')) { const x = D.createElement('div'); x.className = 'pdOx'; x.textContent = '✕'; w.prepend(x); x.addEventListener('click', v => { v.stopPropagation(); const k = w.querySelector('.ok'); if (k) k.click(); if (D.getElementById('pdOdd') === e && e.offsetWidth) e.click(); if (e.isConnected && e.offsetWidth) e.remove(); }); } };
  /* 강화 창(12-28 21:59 회장님 "1번강화 10번강화 제대로 수치 제대로해놔"): 두 단추에 실제로 되는 횟수 · 실제로 빠지는 곡옥 · 누른 뒤의 능력치를 그대로 적는다.
     곡옥이 열 번 치에 모자라면 되는 만큼만(예: 7번 강화) 적고, 그만큼만 오르고 빠진다. 50강까지 남은 횟수가 열 번보다 적으면 그 횟수로 적는다 */
  const SN9 = { atk: '공격력', hp: '체력', arm: '방어력', spd: '이동 속도', crit: '치명타', boss: '두령 피해' }, st9 = it => { try { const s = itemStat(it); return [s].concat(s.x ? [s.x] : []); } catch (e) { return []; } }, up9 = (it, n) => { const c = JSON.parse(JSON.stringify(it)); for (let k = 0; k < n; k++) { try { enhStep(c); } catch (e) { c.lv = (c.lv || 1) + 1; } } return c; };
  const enhPlan = (it, max) => { let sum = 0, n = 0, can = 0, cs = 0; for (let k = 0; k < max; k++) { const l = (it.lv || 1) + k; if (l >= 50) break; sum += MV.enhCost(Object.assign({}, it, { lv: l })); n++; if (sum <= (SV.gem || 0)) { can = n; cs = sum; } } return can ? { n: can, c: cs, ok: 1, cut: can < n } : { n, c: sum, ok: 0 }; };
  const enhFix = w => { if (!MV.enhCost) return; const bs = [...w.querySelectorAll('.rt .bt [data-n]')]; if (!bs.length) return; const row = w.querySelector('.row.on[data-s]'), it = row && SV.inv.find(x => String(x.id) === row.dataset.s); if (!it) return;
    for (const b of bs) { const p = enhPlan(it, +b.dataset.n); if (!p.n) continue; const u9 = up9(it, p.n), v9 = W.__vit && W.__vit.of ? +W.__vit.of(u9) || 0 : 0, a = st9(u9).map(o => (SN9[o.k] || o.k) + ' +' + (MV.fv ? MV.fv(o.k, o.v) : Math.round(o.v))).concat(v9 > 0 ? ['체력 +' + Math.round(v9).toLocaleString('ko-KR')] : []).join(' · '), h = p.n + '번 강화<small>곡옥 ' + p.c.toLocaleString('ko-KR') + '</small><small class="pjE">→ ' + a + '</small>'; if (b.dataset.h9 !== h) { b.innerHTML = h; b.dataset.h9 = h; } const o = p.ok ? '' : '.55'; if (b.style.opacity !== o) b.style.opacity = o; } };
  { const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = 'html body #pdEnh2#pdEnh2 .bt i small.pjE{font-size:11.5px!important;line-height:14px!important;margin-top:2px!important;opacity:1!important;white-space:nowrap!important;letter-spacing:-.3px}'; D.head.appendChild(st); }
  /* 곡옥이 모자란데 눌렀을 때 아무 말이 없던 것 */
  W.addEventListener('click', e => { const b = e.target && e.target.closest && e.target.closest('#pdEnh2 .rt .bt [data-n]'), m = b && /곡옥 ([\d,]+)/.exec(b.textContent); if (!m) return; const need = +m[1].replace(/,/g, '') - (SV.gem || 0); if (need > 0) try { pdSay('곡옥이 ' + need.toLocaleString('ko-KR') + '개 모자라요', 2200); } catch (x) {} }, true);
  const work = e => { try { fixT(e); if (e.id === 'bagPop') fit(); if (e.id === 'pdOdd') odd(e); if (e.id === 'pdEnh2') enhFix(e); } catch (x) { X.err = String(x); } };
  const watch = e => { if (seen.has(e)) return; seen.add(e); let q = 0; work(e); new MutationObserver(() => { if (q) return; q = 1; Promise.resolve().then(() => { q = 0; work(e); }); }).observe(e, { childList: true, subtree: true, characterData: true }); };
  const help = () => { for (const e of D.querySelectorAll('#app > [id].on, body > [id].on')) if (!SKIP.test(e.id) && /^도움말/.test((e.textContent || '').trim().slice(0, 6))) watch(e); };
  const look = () => { cutSee(); for (const id of IDS) { const e = D.getElementById(id); if (e) watch(e); } help(); }; look(); setInterval(look, 500); for (const r of [D.body, D.getElementById('app')]) if (r) new MutationObserver(look).observe(r, { childList: true });
  addEventListener('resize', () => setTimeout(fit, 300));
  /* 복주머니: 「눌러서 열어 보세요」 글자나 빈 곳을 눌러도 열린다(예전에는 주머니 그림만 됐다) */
  const tapEl = e => { const r = e.getBoundingClientRect(), o = { bubbles: true, cancelable: true, clientX: r.x + r.width / 2, clientY: r.y + r.height / 2, pointerId: 1, isPrimary: true, pointerType: 'touch' }; try { e.dispatchEvent(new PointerEvent('pointerdown', o)); e.dispatchEvent(new PointerEvent('pointerup', o)); } catch (x) {} e.dispatchEvent(new MouseEvent('click', o)); };
  W.addEventListener('click', e => { const g = e.target && e.target.closest && e.target.closest('#pdGift'), c = g && g.querySelector('.pc'); if (c && !c.contains(e.target) && Date.now() - (X.gt || 0) > 600) { X.gt = Date.now(); setTimeout(() => tapEl(c), 0); } }, true);
  /* 장비 뽑기: 레전드리 2%(회장님 지시). 원래 유니크 9%·레전드리 1%인 것을, 뽑기 창에서 뽑을 때만 유니크 9개 가운데 1개를 레전드리로 바꿔 유니크 8%·레전드리 2%로 맞춘다 */
  { const n0 = W.newItem; let dr = 0; if (typeof n0 === 'function') { W.newItem = function (s, r) { if (dr && r === 3 && Math.random() < 1 / 9) { const a = [...arguments]; a[1] = 4; X.up = (X.up || 0) + 1; return n0.apply(this, a); } return n0.apply(this, arguments); };
      const yes = e => { const b = e.target && e.target.closest && e.target.closest('#pdBuyQ [data-yes]'); if (!b) return; const q = D.getElementById('pdBuyQ2'); if (q && /(장비|무기) 뽑기/.test(q.textContent)) { dr = 1; setTimeout(() => { dr = 0; }, 0); } }; for (const k of ['pointerdown', 'pointerup', 'touchend', 'click']) W.addEventListener(k, yes, true); } }
  /* 12-27 전투력이 억을 넘으면 이름이 「국…」으로 잘렸다 → 긴 숫자는 조금 작게 */ setInterval(() => { try { D.querySelectorAll('#idleHud .ipf').forEach(c => { const e = c.querySelector('.icp em'), n = e ? e.textContent.trim().length : 0; c.classList.toggle('pdLg', n >= 11 && n < 13); c.classList.toggle('pdXl', n >= 13); }); } catch (e) {} }, 700);
})();
/* 12-27 13:01 회장님 "도전할 때 뜨는 창 · 홈에 창은 뭐 켜면 안 보이게 해놔": 창이 하나라도 열리면 뒤에 깔린 홈 칸(전투력 · 가이드 · 업그레이드 · 단추 · 스킬 · 얻은 것 · 숫자)과 싸움 칸을 숨긴다. 닫으면 바로 다시 나온다.
   자리(크기)는 그대로 두고 안 보이게만 한다. 창이 열렸는지는 MV.winOpen 그대로 쓴다. 끄기: MV.HUDHIDE = 0 */
(function () { try { const D = document, HUD = ['idleHud', 'pdMenuBtn', 'pdTopShop', 'pdTopSet', 'pdHB', 'pdRS', 'pdGd', 'lootF', 'lineBar', 'lineHp', 'bigN', 'pdH3hp', 'pdUlt', 'pdBan', 'pdStag', 'pdDown', 'hud', 'pdHn', 'pdCmpHud', 'pdBR', 'pdHPbg', 'pdHPx', 'pdRkT', 'pdDkC', /* 12-30 22:55 한계의 탑 창(pdDkT)이 레이드 창 위에서 숨던 것 → 뺌 */ 'pdNb'], SK = {}; HUD.forEach(k => { SK[k] = 1; });
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = HUD.map(k => 'html.pdhw #' + k + ',html.pdhw #' + k + ' *').join(',') + '{visibility:hidden!important;pointer-events:none!important}html.pdhw #pdSay.pdbt,html.pdhw .pdfly{visibility:hidden!important}'; D.head.appendChild(st);
  const R = D.documentElement; let on = 0; const upd = () => { try { const v = MV.HUDHIDE !== 0 && !!(MV.winOpen && MV.winOpen()); if (v !== !!on) { on = v; R.classList.toggle('pdhw', v); R.classList.toggle('pdwin', !!(MV.winOpen && MV.winOpen())); } } catch (e) {} };
  /* 싸움 알림(누가 되살아났다 · 쓰러졌다)은 창이 열려 있는 동안 창 위로 뜨지 않는다. 창에서 누른 일의 알림(강화 · 착용 등)은 그대로 뜬다 */
  const say = e => { try { if (e && e.id === 'pdSay') e.classList.toggle('pdbt', /되살(렸|아났)|돌아왔|쓰러졌|합류했|두령이|요괴가 몰려/.test(e.textContent || '')); } catch (x) {} };
  const seen = new WeakSet(), ob = new MutationObserver(upd), watch = e => { if (!e || e.nodeType !== 1 || seen.has(e) || SK[e.id] || e.id === 'app' || /^(SCRIPT|STYLE|LINK|CANVAS)$/.test(e.tagName) || /^(vig|vig2|hkVig|pdH3vg|pdSay)$/.test(e.id)) return; seen.add(e); ob.observe(e, { attributes: true, attributeFilter: ['class', 'style'] }); };
  const root = p => { if (!p) return; for (const c of p.children) watch(c); new MutationObserver(ms => { let n = 0; for (const m of ms) { m.addedNodes.forEach(x => { watch(x); say(x); }); n += m.removedNodes.length + m.addedNodes.length; } if (n) upd(); }).observe(p, { childList: true }); };
  const go = () => { root(D.body); root(D.getElementById('app')); upd(); setInterval(() => { upd(); say(D.getElementById('pdSay')); }, 300); }; if (D.body && D.getElementById('app')) go(); else D.addEventListener('DOMContentLoaded', go);
} catch (e) { console.log('pdHudHide', e); } })();
/* 12-27 13:29 회장님 폰에서 상점 곡옥 칸 그림이 안 그려진 것과 같은 까닭(폰 그래픽 메모리)으로 보스 토벌·한계의 탑 창에서도 그림이 빠질 수 있었다(메모리를 줄인 시험에서 확인).
   화면을 다 덮는 창(.pdDk)이 떠 있는 동안에는 뒤의 싸움 화면과 단추를 그리지 않는다. 자리와 진행은 그대로다. 끄기: MV.FSHIDE = 0 */
(() => { try { const D = document, R = D.documentElement, ID = ['gl', 'ov', 'hkVig', 'pdH3vg', 'vig', 'vig2', 'flash', 'hud', 'lineHp', 'lineBar', 'lootF', 'idleHud', 'bigN', 'pdMenuBtn', 'pdTopShop', 'pdTopSet', 'pdHB', 'pdRS', 'pdGd', 'pdH3hp', 'pdUlt', 'pdHn', 'pdCmpHud', 'pdBR', 'pdHPbg', 'pdHPx', 'pdNb', 'pdFl'];
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = ID.map(k => 'html.pdfs #' + k + ',html.pdfs #' + k + ' *').join(',') + '{visibility:hidden!important}'; D.head.appendChild(st);
  let on = 0; const upd = () => { let v = 0; if (MV.FSHIDE !== 0) for (const e of D.querySelectorAll('.pdDk')) { const r = e.getBoundingClientRect(), s = getComputedStyle(e); if (r.width * r.height > innerWidth * innerHeight * .95 && s.visibility !== 'hidden' && +s.opacity > .95 && /^rgb\(/.test(s.backgroundColor)) v = 1; } if (v !== on) { on = v; R.classList.toggle('pdfs', !!v); } };
  let q = 0; new MutationObserver(() => { if (!q) { q = 1; requestAnimationFrame(() => { q = 0; upd(); }); } }).observe(D.getElementById('app') || D.body, { childList: true }); setInterval(upd, 300); } catch (e) { console.log('pdfs ' + e); } })();
/* 12-27 폰을 세로로 들면 화면을 90도 돌려 보여 주는데(html.rot), 동료 뽑기 창의 크기 셈(vw·vh·화면 높이 조건)은 돌지 않아 창이 화면 밖으로 나가고 「확인」을 누를 수 없었다 → 돌아간 동안 가로·세로를 바꿔 셈한다 */
(() => { try { const D = document, R = D.documentElement, flip = t => t.replace(/([\d.])v([wh])\b/g, (m, a, b) => a + 'v' + (b === 'w' ? 'h' : 'w')).replace(/@media[^{]+\{/g, m => m.replace(/(max|min)-(height|width)/g, (x, a, b) => a + '-' + (b === 'height' ? 'width' : 'height')).replace(/portrait|landscape/g, x => x === 'portrait' ? 'landscape' : 'portrait'));
  let on = 0; const upd = () => { const v = R.classList.contains('rot') ? 1 : 0; for (const s of D.querySelectorAll('style')) { if (s.__pf === undefined) { const t = s.textContent; s.__pf = t.length < 60000 && t.includes('#pdCgR') && /\dv[wh]\b|@media/.test(t) ? t : ''; } if (s.__pf && (s.__pr || 0) !== v) { s.__pr = v; s.textContent = v ? flip(s.__pf) : s.__pf; } } on = v; };
  new MutationObserver(() => upd()).observe(R, { attributes: true, attributeFilter: ['class'] }); upd(); setTimeout(upd, 1500); } catch (e) { console.log('pdrotfix ' + e); } })();
/* 12-27 14:33 회장님 "필요 없는 거 지우라고": 지역이 바뀌는 4~5초 동안 새 화면 표시(body.bk)가 잠깐 꺼지면서, 숨겨 두기만 했던 옛 홈 단추들(분홍 「도전 5분 퇴마」 · 할 일 흰 칸 · 강화/장비/상점/스킬/옷장/마을 줄 · 처음으로 · 가호 고르기)이 드러났다 → 언제나 안 보이게 */
(() => { const st = document.createElement('style'); st._dk = 1; st._mp = 1; const H = 'html:not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_) body #idleHud '; st.textContent = ['.ich', '.itabs', '.iqs', '.irs', '.irp', '.ivl'].map(x => H + x).join(',') + '{display:none!important;pointer-events:none!important}'; document.head.appendChild(st); })();
/* 12-27 「휘청!」 글씨가 단계 이름 띠와 겹쳐 둘 다 안 읽혔다 → 띠 아래로 내린다 */
(() => { const st = document.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = 'html:not(#_):not(#_):not(#_) body #pdStag{top:49%!important}/* 전투력 오른 숫자가 왼쪽 위 전투력 칸을 덮던 것 → 칸 오른쪽으로 */html:not(#_):not(#_):not(#_) body #pdCpF{margin-left:38px!important}'; document.head.appendChild(st); })();
