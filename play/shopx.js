/* 상점 다듬기(원스토어·토스 공통). 게임이 다 뜬 뒤에 불러온다.
   1) 분류 단추로 원하는 칸에 바로 간다  2) 결제가 아직 연결되지 않은 스토어(AndroidPay.soon)에서도 파는 물건을 모두 보여 주고, 누르면 「곧 열려요」만 알린다(돈은 나가지 않는다)
   3) 상점 그림을 미리 받아 둔다 */
(() => { const W = window, D = document, MV = W.MV; if (!MV || !MV.shopOpen) return; const SOON = !!(W.AndroidPay && W.AndroidPay.soon), REAL = !!(W.AndroidPay && !W.AndroidPay.soon), SHOW = SOON || REAL, H = D.documentElement;
  const tell = t => { try { W.pdSay && W.pdSay(t, 2200); } catch (e) {} };
  if (SHOW) H.classList.add('pdshow');
  /* 결제가 진짜로 연결된 스토어(REAL)에서도 홈의 「매일 곡옥」 단추는 그대로 두고, 월간 패스 창을 연 동안에만 사는 줄을 켠다 */
  if (SHOW) { if (SOON) H.classList.add('pdsoon'); /* 월간 패스 창을 연 동안만 프리미엄 줄을 켠다(홈의 「매일 곡옥」 단추는 그대로) */
    const p0 = MV.passWin; if (p0) MV.passWin = function () { MV.NOPAY = 0; let r; try { r = p0.apply(this, arguments); } catch (e) {} let n = 0; const t = setInterval(() => { const w = D.getElementById('pdPs'), on = w && w.getBoundingClientRect().height > 10; if (on || ++n < 4) return; clearInterval(t); MV.NOPAY = 1; }, 250); return r; }; }
  const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = `
#pdShop .pdhb h2{display:flex!important;align-items:center;gap:10px}
#pdShop .pdhb h2>em{order:3!important;margin-left:auto!important;position:static!important;transform:none!important}
#pdShop .pdhb h2>.pdXX{order:9!important;position:static!important;flex:none;margin:0 0 0 4px!important}
#pdShop .pdhb h2>.pdxT{order:2!important;display:flex;gap:6px;min-width:0;overflow-x:auto;scrollbar-width:none}
#pdShop .pdxT::-webkit-scrollbar{display:none}
#pdShop .pdxT>b{flex:none;padding:7px 13px;border-radius:9px;background:#2b282b;border:1px solid #4a454a;color:#cfc7bd;font-size:15px;font-weight:700;line-height:1.15;cursor:pointer;white-space:nowrap}
#pdShop .pdxT>b.on{background:linear-gradient(180deg,#ffe9a8,#e9b94c);border-color:#fff0c2;color:#3a2508}
#pdShop .pdsh .pdxS,#pdPs .pdxS{display:inline-block;margin-left:8px;padding:2px 9px;border-radius:20px;background:#3f5f8a;color:#e9f3ff;font-size:13px;font-weight:700;vertical-align:middle}
#pdShop .pdsq{height:auto!important;max-width:100%;white-space:normal!important;line-height:1.25!important;padding-top:3px!important;padding-bottom:3px!important}
html.pdshow #pdShop .pdsv>.pdgg{display:grid!important}
html.pdshow #pdShop .pdsv>.pdsh{display:block!important}
#pdShop .pdLvR>div{display:flex!important;align-items:center;gap:12px;text-align:left!important;padding:10px 14px!important;font-size:18px!important}
#pdShop .pdLvR>div>img.pdxI{width:46px;height:46px;object-fit:contain;flex:none;image-rendering:pixelated}
#pdShop .pdLvR>div>i{margin:0 0 0 auto!important;width:auto!important;flex:none;padding:9px 20px!important;border-radius:22px!important;font-style:normal;font-size:16px!important;font-weight:800}
html:not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_):not(#_) body #pdShop .pdLvR>div.on>i{background:linear-gradient(180deg,#8fd6df,#4c9aa6)!important;color:#0d2a30!important;opacity:1!important}
#pdShop .pdxG{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;margin:9px 0}
#pdShop .pdxG>div{display:flex;align-items:center;gap:10px;min-width:0;padding:10px 12px;border-radius:9px;background:linear-gradient(180deg,#3a3638,#2f2c2e);border:1px solid #56505a;cursor:pointer}
#pdShop .pdxG>div>s{flex:none;width:54px;height:54px;border-radius:50%;background:#1d1b1e center/cover no-repeat;border:2px solid #d9c48a;text-decoration:none}
#pdShop .pdxG>div>s.sq{border:0;border-radius:0;background-color:transparent;background-size:contain}
#pdShop .pdxG>div>span{min-width:0;flex:1;word-break:keep-all}
#pdShop .pdxG b{display:block;font-size:17px;color:#fff;line-height:1.2}
#pdShop .pdxG small{display:block;font-size:13px;color:#c9c2bb;line-height:1.3;margin-top:2px}
#pdShop .pdxG i{flex:none;font-style:normal;font-weight:800;font-size:15px;padding:8px 11px;border-radius:20px;background:linear-gradient(180deg,#ffeaa6,#f0c457);color:#3a2508}
@media (max-width:880px){#pdShop .pdxG>div{flex-wrap:wrap;gap:6px 9px;padding:9px 10px}#pdShop .pdxG>div>s{width:44px;height:44px}#pdShop .pdxG b{font-size:15.5px}#pdShop .pdxG small{font-size:12.5px}#pdShop .pdxG>div>span{flex:1 1 calc(100% - 60px)}#pdShop .pdxG i{flex:1 1 100%;text-align:center;padding:6px 8px}}
@media (max-width:760px){#pdShop .pdxT>b{padding:6px 9px;font-size:13px}#pdShop .pdhb h2{gap:6px}}
html:not(#_):not(#_):not(#_) body #pdShop .pdsc,html:not(#_):not(#_):not(#_) body #pdShop .pdgc,html:not(#_):not(#_):not(#_) body #pdShop .pdgw,html:not(#_):not(#_):not(#_) body #pdShop .pdpr,html:not(#_):not(#_):not(#_) body #pdShop .pdsc>img,html:not(#_):not(#_):not(#_) body #pdShop .pdgc img,html:not(#_):not(#_):not(#_) body #pdShop .pdgw img,html:not(#_):not(#_):not(#_) body #pdShop .pdgt>img,html:not(#_):not(#_):not(#_) body #pdShop .pdgw .pdry{animation:none!important;filter:none!important;transform:none!important}
html:not(#_):not(#_):not(#_) body #pdShop .pdsc:before,html:not(#_):not(#_):not(#_) body #pdShop .pdgc:before,html:not(#_):not(#_):not(#_) body #pdShop .pdgw:before{display:none!important}
html:not(#_):not(#_):not(#_) body #pdShop *{animation-iteration-count:1!important}
html:not(#_):not(#_):not(#_) body #pdBuyQ .nr{font-size:16px!important;font-weight:800!important;color:#ff8f7e!important;line-height:1.35!important;margin:8px 0 12px!important;word-break:keep-all}
html.pdhw #hkVig,html.pdhw #pdH3vg,html.pdhw #vig,html.pdhw #vig2,html.pdhw #flash{visibility:hidden!important}`; D.head.appendChild(st);
  /* 12-27 13:29 회장님 폰에서 곡옥 칸의 그림·제목·첫 구매 띠가 안 그려짐: 상점 안에서 그림 11·단추 9·빛 11·테두리 6 이 끝없이 움직여 폰 그래픽 메모리를 넘겼다 → 멈춘 그림으로 바꿔 겹을 줄인다 */
  /* 분류: 구역 제목으로 묶는다 */
  const G = [['무료', /일일 선물|매일 선물|무료 상점|광고 상점/], ['꾸러미', /광고 제거|꾸러미|월간 패스/], ['뽑기', /뽑기/], ['곡옥', /^곡옥/]], PAY = /광고 제거|꾸러미|^곡옥/; let lock = 0;
  const fix = () => { const w = D.getElementById('pdShop'), sv = w && w.querySelector('.pdsv'), h = w && w.querySelector('.pdhb h2'); if (!sv || !h) return; const Z = [...sv.children].filter(e => e.classList.contains('pdsh'));
    if (SHOW) { const g = sv.querySelector('.pdgg'); if (g && g.style.display) g.style.removeProperty('display'); for (const z of Z) { const n = z.firstChild && z.firstChild.textContent.trim(); if (/^곡옥/.test(n) && z.style.display) z.style.removeProperty('display'); if (SOON && PAY.test(n) && !z.querySelector('.pdxS')) z.insertAdjacentHTML('beforeend', '<span class="pdxS">곧 열려요</span>'); } }
    /* 월간 패스와 스킨도 상점에서 바로 갈 수 있게 */
    { const n1 = sv.querySelector('[data-w="noAd1"]'); if (n1 && own(n1) && !/보유 중/.test(n1.textContent)) n1.textContent = '보유 중'; }
    const pay = SOON || H.classList.contains('pdpay'); if (pay && !sv.querySelector('.pdxG')) { const z = Z.find(e => /특별 꾸러미/.test(e.textContent)); if (z) { const h2 = D.createElement('div'); h2.className = 'pdsh'; h2.innerHTML = '월간 패스 · 스킨' + (SOON ? '<span class="pdxS">곧 열려요</span>' : ''); const g2 = D.createElement('div'); g2.className = 'pdxG'; g2.innerHTML = '<div data-pdx="pass"><s style="background-image:url(bx/pass.webp)"></s><span><b>월간 패스</b><small>30일 동안 매일 곡옥을 더 받아요</small></span><i>₩9,900</i></div><div data-pdx="ward"><s style="background-image:url(a/b0af829d217f.webp)"></s><span><b>구미호 스킨 남자</b><small>푸른 여우불</small></span><i>₩5,500</i></div><div data-pdx="ward"><s style="background-image:url(a/bb8ccd018882.webp)"></s><span><b>구미호 스킨 여자</b><small>분홍 여우불</small></span><i>₩5,500</i></div>'; z.nextElementSibling.after(h2, g2); g2.onclick = e => { const b = e.target.closest('[data-pdx]'); if (b) { b.dataset.pdx === 'pass' ? MV.passWin() : MV.wardOpen(); } }; Z.splice(Z.indexOf(z) + 1, 0, h2); } }
    const r = sv.querySelector('.pdLvR>div'); if (r && !r.querySelector('.pdxI')) { const c = [...h.querySelectorAll('em img')][1]; if (c) { const i = D.createElement('img'); i.className = 'pdxI'; i.src = c.getAttribute('src'); r.prepend(i); } }
    const seen = e => e.getBoundingClientRect().height > 2, L = G.map(([n, re]) => [n, Z.find(z => seen(z) && re.test(z.textContent.trim()))]).filter(x => x[1]); let t = h.querySelector('.pdxT');
    if (!t) { t = D.createElement('span'); t.className = 'pdxT'; h.insertBefore(t, h.querySelector('em')); }
    const key = L.map(x => x[0]).join(); if (t._k !== key) { t._k = key; t.innerHTML = L.map(x => '<b>' + x[0] + '</b>').join(''); }
    const top = z => z.offsetTop - sv.offsetTop; const mark = () => { const end = sv.scrollTop + sv.clientHeight >= sv.scrollHeight - 4; let k = 0; L.forEach((x, i) => { if (x[1].isConnected && x[1].getBoundingClientRect().top - sv.getBoundingClientRect().top < sv.clientHeight * .4) k = i; }); if (lock) k = lock - 1; else if (end) k = L.length - 1; [...t.children].forEach((b, i) => b.classList.toggle('on', i === k)); };
    [...t.children].forEach((b, i) => { b.onclick = e => { e.stopPropagation(); const z = L[i][1], d = z.getBoundingClientRect().top - sv.getBoundingClientRect().top; lock = i + 1; const to = sv.scrollTop + d - 4; sv.scrollTo({ top: to, behavior: 'smooth' }); setTimeout(() => { if (z.isConnected) sv.scrollTop += z.getBoundingClientRect().top - sv.getBoundingClientRect().top - 4; }, 480); mark(); clearTimeout(t._t); t._t = setTimeout(() => { lock = 0; }, 900); }; }); sv.onscroll = mark; mark(); };
  let q = 0; const later = () => { if (q) return; q = 1; requestAnimationFrame(() => { q = 0; ob.disconnect(); try { fix(); } catch (e) {} watch(); }); }, ob = new MutationObserver(later); const watch = () => { const w = D.getElementById('pdShop'); if (w) ob.observe(w, { childList: true, subtree: true }); };
  const o0 = MV.shopOpen; MV.shopOpen = function () { const r = o0.apply(this, arguments); try { fix(); } catch (e) {} watch(); return r; };
  /* 12-27 이미 가진 물건은 「구매하시겠습니까」를 띄우지 않는다. 「모든 광고 제거」를 산 사람에게 「강제 광고 제거」를 또 팔지 않는다 */
  const own = b => { try { const k = b.dataset.w, B = (SV && SV.buy) || {}; return !!(k === 'noAd1' && (B.noAd1 || B.noAdAll) || k === 'noAdAll' && B.noAdAll || k === 'pkAuto' && B.pkAuto); } catch (e) { return false; } };
  W.addEventListener('click', e => { const b = e.target && e.target.closest && e.target.closest('#pdShop [data-w]'); if (!b || !own(b)) return; e.stopImmediatePropagation(); e.preventDefault(); tell(b.dataset.w === 'noAd1' && !SV.buy.noAd1 ? '「모든 광고 제거」에 이미 들어 있어요' : '이미 가지고 있어요'); }, true);
  /* 결제 준비 중: 사는 단추만 가로챈다(끌어서 넘기기는 그대로) */
  if (SOON) { const S = '#pdShop [data-w], #pdWard [data-buy], #pdPs [data-buy]'; for (const n of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'mousedown', 'mouseup', 'click']) W.addEventListener(n, e => { const b = e.target && e.target.closest && e.target.closest(S); if (!b) return; e.stopImmediatePropagation(); if (n === 'click') tell('아직 살 수 없어요. 결제가 곧 열려요'); }, true); }
  /* 결제가 연결된 스토어: 월간 패스 창의 「프리미엄 사기」가 아무 일도 하지 않던 것을 결제로 잇는다 */
  if (REAL) for (const n of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'mousedown', 'mouseup', 'click']) W.addEventListener(n, e => { const b = e.target && e.target.closest && e.target.closest('#pdPs [data-buy]'); if (!b) return; e.stopImmediatePropagation(); if (n !== 'click') return; try { /* 12-27 중간에 산 사람은 30칸이 끝나고 새 판이 시작돼도 옛 기간이 남아 며칠 동안 다시 살 수 없었다 → 이번 판이 프리미엄인지로 본다 */ const v5 = MV.pass5 && MV.pass5.P && MV.pass5.P(); if (v5 ? v5.prem : MV.passOn && MV.passOn()) return tell('이미 프리미엄을 쓰고 있어요'); MV.payBuy('pass30'); } catch (x) { tell('지금은 결제를 열 수 없어요'); } }, true);
  /* 12-27 회장님 "사면 끝, 환불 없음 제대로 명시": 확인 창 없이 바로 결제로 가던 물건(월간 패스·스킨)도 이름·값·환불 안내를 먼저 보여 준다. 상점 물건은 원래 확인 창에서 「예」를 누른 것이라 다시 묻지 않는다 */
  if (REAL && MV.payBuy) { let yes = 0; const NM = { pass30: ['월간 패스 (30일)', '₩9,900'], skin_gumim: ['구미호 스킨 남자', '₩5,500'], skin_gumif: ['구미호 스킨 여자', '₩5,500'], gumiM: ['구미호 스킨 남자', '₩5,500'], gumiF: ['구미호 스킨 여자', '₩5,500'], skin_nari: ['도라지 아씨 스킨', '₩5,500'], nari: ['도라지 아씨 스킨', '₩5,500'], skin_sunbi: ['갓 쓴 선비 스킨', '₩3,300'], sunbi: ['갓 쓴 선비 스킨', '₩3,300'] }; D.addEventListener('click', e => { if (e.target.closest && e.target.closest('#pdBuyQ [data-yes]')) yes = Date.now(); }, true);
    const f0 = MV.payBuy; const f = function (key) { const n = NM[key]; if (!n || Date.now() - yes < 800) return f0.apply(this, arguments); const old = D.getElementById('pdBuyQ'); if (old) old.remove(); const Q = D.createElement('div'); Q.id = 'pdBuyQ'; Q.innerHTML = '<div id="pdBuyQ2"><h3>구매하시겠습니까?</h3><div class="it">' + n[0] + '</div><div class="pr">' + n[1] + '</div><div class="nr">구매하면 바로 지급되고, 환불되지 않습니다.</div><div class="bt"><i class="n" data-no="1">아니오</i><i class="y" data-yes="1">예</i></div></div>'; D.body.appendChild(Q); for (const x of ['pointerdown', 'pointerup', 'touchstart', 'touchend', 'mousedown', 'mouseup']) Q.addEventListener(x, e => e.stopPropagation(), { passive: true }); Q.addEventListener('click', e => { e.stopPropagation(); const y = e.target.closest('[data-yes]'), no = e.target.closest('[data-no]'); if (!y && !no && e.target !== Q) return; Q.remove(); if (y) f0(key); }); }; f._once = 1; MV.payBuy = f; }
  /* 월간 패스 창: 새 그림. 값은 9,900원(12-28 19:44 회장님 "9900 으로해") */
  { const c = D.createElement('style'); c._dk = 1; c._mp = 1; c.textContent = 'html:not(#_):not(#_) body #pdPs .ban{background:linear-gradient(90deg,#3b0c0b 0 40%,#3b0c0b00 60%),url(bx/pass.webp) 100% 34%/62% auto no-repeat,#3b0c0b!important}html:not(#_):not(#_) body #pdPs .ban>i{display:none!important}'; D.head.appendChild(c);
}
  /* 그림 미리 받기: 처음 여는 상점이 빈칸으로 보이지 않게 */
  const PRE = /*PRE*/["934775ca6c6d", "6cde56420089", "95b272b1ea32", "44048b7d8564", "2c61e2ec0750", "3090ce6b963e", "e12b1e859582", "3cf273ffe39f", "117c7ec389a2", "281537225c0b", "a5f7432b890d", "b30f9419b54d", "b0af829d217f", "bb8ccd018882", "566ee7fb6de6"]/*PRE*/; let k = 0; const nx = () => { if (k >= PRE.length) return; const i = new Image(); i.onload = i.onerror = () => setTimeout(nx, 60); i.src = 'a/' + PRE[k++] + '.webp'; }; setTimeout(nx, 7000);
})();
