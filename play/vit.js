/* 방어구를 입으면 체력이 오른다: 등급과 강화만큼 숫자로 더해진다 */
(() => { 'use strict'; const W = window, D = document; if (!W.MV || !MV.flow || W.__vit) return; const X = W.__vit = { on: 1, k: 1 };
  const BASE = [15, 30, 60, 110, 180, 280], PART = { armor: 1.5, helm: 1.2, legs: 1.2, hand: .7, shoes: .7, shin: .7 };
  /* 강화 단계: 저장값 1 이 +0, 다 올린 50 은 50강 */
  const plus = it => { const l = (it.st || 0) * 49 + (it.lv || 1); return l >= 50 ? 50 : l - 1; }, num = (s, r, p) => PART[s] ? Math.round((BASE[r] || 0) * PART[s] * (1 + p * .03)) : 0, of = it => it ? num(it.s, it.r || 0, plus(it)) : 0; X.of = of; X.num = num;
  /* 12-27 찾은 것: 50강을 찍고 게임을 껐다 켜면 불러오는 쪽이 옛 돌파 규칙대로 「노란 별 1개 + 1강」으로 바꿔 버려서, 방어구 체력이 +0 값으로 줄고 강화 한도가 99로 풀렸다(껐다 켤 때마다 더 오름). 세기가 똑같은 「50강」으로 되돌리고 한도는 50에 고정한다. 이미 50을 넘긴 장비는 깎지 않고 거기서 멈춘다. 끄기: MV.E50 = 0 */
  const fix50 = () => { try { if (MV.E50 === 0 || !SV || !Array.isArray(SV.inv)) return; for (const it of SV.inv) if (it && it.st === 1 && (it.lv || 1) === 1) { it.lv = 50; delete it.st; } } catch (e) { X.err = String(e); } }; X.fix50 = fix50; fix50(); setInterval(fix50, 3000);
  /* 12-27 찾은 것: 새로 주운 장비 번호(SV.newIt)는 옛 첫 화면에서만 비워지는데 그 화면이 이제 안 나와서, 사냥할수록 끝없이 쌓여 저장이 무거워졌다. 가방에 남은 것 중 최근 60개만 둔다 */
  const trimNew = () => { try { const L = SV && SV.newIt; if (!Array.isArray(L) || L.length < 90) return; const has = new Set((SV.inv || []).map(i => i.id)); SV.newIt = L.filter(id => has.has(id)).slice(-60); } catch (e) { X.err = String(e); } }; trimNew(); setInterval(trimNew, 20000);
  { const c0 = MV.enhCap; if (c0) MV.enhCap = it => MV.E50 === 0 ? c0(it) : Math.max(50, ((it && it.st) || 0) * 49 + ((it && it.lv) || 1)); }
  const nx1 = it => plus({ lv: Math.min(50, (it.lv || 1) + 1) });
  let idx = null, inv0 = null, len0 = -1; const find = id => { if (!id) return null; if (typeof id === 'object') return id; if (inv0 !== SV.inv || len0 !== SV.inv.length || !idx) { idx = new Map(SV.inv.map(i => [i.id, i])); inv0 = SV.inv; len0 = SV.inv.length; } const it = idx.get(id); if (it) return it; idx = null; return SV.inv.find(i => i.id === id) || null; };
  const sum = eq => { let n = 0; for (const s in PART) n += of(find(eq && eq[s])); return Math.round(n * X.k); };
  X.me = () => X.on ? sum(SV.eq) : 0; X.cmp = w => X.on ? sum((SV.ceq || {})[w]) : 0;
  /* 레벨로 정해지는 체력(게임이 정한 값)은 그대로 두고 그 위에 더한다. 남은 체력의 비율은 지킨다 */
  let S0 = null, base = 0, want = 0; const quiet = f => { const h = W.__herox; if (h && h.quiet) h.quiet(f); else f(); };
  const put = () => { const S = G.S; if (!S || !(S.maxHp > 0)) return; const b = S.maxHp, r = G.hp / b; base = b; S0 = S; want = Math.round(b + X.me()); if (want !== b) { S.maxHp = want; if (G.hp > 1) quiet(() => { G.hp = Math.min(want, r * want); }); } };
  const back = () => { const S = G && G.S; if (!S || S !== S0 || !base || S.maxHp !== want || want === base) return; const r = G.hp / want; S.maxHp = base; if (G.hp > 1) quiet(() => { G.hp = Math.max(1, r * base); }); };
  /* 12-31 00:10: 장비를 다시 셈하는 길(MV.gearNow → MV._idleApply)은 여기를 안 거쳐서, 싸우는 도중에 한 번이라도 불리면 줄어든 체력이 도로 꽉 찼다. 두 길 모두 「되돌리기 → 셈 → 다시 얹기」로 싸고, 겹쳐 불리면 맨 바깥에서 한 번만 한다 */
  let dp = 0; const wrap = f0 => function () { let ok = 0; try { if (!dp && typeof G === 'object' && G && G.S) { back(); ok = 1; } } catch (e) { X.err = String(e); } dp++; try { return f0.apply(this, arguments); } finally { dp--; if (ok) try { put(); } catch (e) { X.err = String(e); } } };
  MV.flow = wrap(MV.flow); if (MV._idleApply) MV._idleApply = wrap(MV._idleApply);
  /* 레이드·탑 보스 기술은 최대 체력의 몇 분의 몇으로 때린다 → 방어구로 늘어난 만큼은 덜 아프게 */
  let nb = 0; const h0 = MV._nbHit; if (h0) MV._nbHit = function () { nb++; try { return h0.apply(this, arguments); } finally { nb--; } };
  X.prop = () => X.on && !nb && want > base && base && G.S === S0 && D.body.classList.contains('pdarena') ? base / want : 1;
  /* ── 보여 주기: 장비 설명·총 능력치·강화 창 ── */
  const nf = n => Math.round(n).toLocaleString('ko-KR'), set = (e, h) => { if (e && e.innerHTML !== h) e.innerHTML = h; }, row = (after, html) => { let e = after.nextElementSibling; if (!e || !e.classList.contains('pdVt')) { e = after.cloneNode(false); e.classList.add('pdVt'); after.after(e); } set(e, html); return e; }, isDef = e => /^방어/.test(((e && e.firstElementChild) || {}).textContent || '');
  const item = () => { const q = D.getElementById('pdIt'); if (!q || !q.offsetWidth) return; const it = find(q.dataset.id); if (!it || !PART[it.s]) return; const R = [...q.querySelectorAll('.bd > .rw:not(.pdVt)')], d = R.find(isDef), had = R.some(e => e !== d && /^체력/.test(e.textContent) && !/→/.test(e.textContent)); if (had && d && d.nextElementSibling && d.nextElementSibling.classList.contains('pdVt')) d.nextElementSibling.remove(); if (d && !had) row(d, '<span>체력</span><b>' + nf(of(it)) + '</b>'); const n = R.find(e => /\+\d+\s*→\s*\+\d+/.test(e.firstElementChild ? e.firstElementChild.textContent : '')); if (n) row(n, '<span>체력</span><b>' + nf(of(it)) + ' → ' + nf(num(it.s, it.r || 0, nx1(it))) + '</b>'); };
  const tip = () => { const q = D.querySelector('#bagPop.on .pdtip'); if (!q) return; const b = q.querySelector('[data-id],[data-eq]'), it = b && find(b.dataset.id || b.dataset.eq); if (!it || !PART[it.s]) return; const d = [...q.querySelectorAll('.tx > i')].find(e => /^방어력/.test(e.textContent)); if (d) { let e = q.querySelector('.pdVt'); if (!e) { e = D.createElement('i'); e.className = 'pdVt'; d.after(e); } set(e, '체력 +' + nf(of(it))); } };
  const tot = () => { const q = D.querySelector('#bagPop.on .pdtot'); if (!q) return; const r = [...q.children].find(e => e.firstElementChild && e.firstElementChild.textContent === '체력'); if (!r) return; const o = D.querySelector('#bagPop .pdwho .on[data-who]'), w = o ? o.dataset.who : 'me'; set(r.lastElementChild, '+' + nf(w === 'me' ? X.me() : X.cmp(w))); };
  const enh = () => { const q = D.getElementById('pdEnh2'); if (!q || !q.classList.contains('on')) return; const st = q.querySelector('.rt .st'); if (!st) return; const d = [...st.children].find(e => !e.classList.contains('pdVt') && isDef(e)); if (!d) return; const o = q.querySelector('.row.on[data-s]'), it = o && find(o.dataset.s); if (!it || !PART[it.s]) return; const now = of(it), nx = num(it.s, it.r || 0, nx1(it)); row(d, '<span>체력</span><b>+' + nf(now) + (/→/.test(d.textContent) ? '<i>→ +' + nf(nx) + '</i>' : '') + '</b>'); };
  let tq = 0; const go = () => { tq = 0; for (const f of [item, tip, tot, enh]) try { f(); } catch (e) { X.uerr = f.name + ' ' + e; } }; X.go = go;
  const ask = () => { if (!tq) tq = setTimeout(go, 0); }, watch = () => { const w = new MutationObserver(ask), seen = new WeakSet(), look = () => { for (const id of ['bagPop', 'pdEnh2', 'pdIt']) { const e = D.getElementById(id); if (e && !seen.has(e)) { seen.add(e); w.observe(e, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] }); ask(); } } }; look(); const a = D.getElementById('app') || D.body; new MutationObserver(look).observe(a, { childList: true }); if (a !== D.body) new MutationObserver(look).observe(D.body, { childList: true }); };
  { const st = D.createElement('style'); st._dk = 1; st._mp = 1; st.textContent = '#pdEnh2 h2 .gm>img{display:none!important}'; D.head.appendChild(st); }
  if (D.body) watch(); else D.addEventListener('DOMContentLoaded', watch);
  X.st = () => ({ base, want, add: X.me(), cmpA: X.cmp('cmpA'), cmpM: X.cmp('cmpM') });
  /* 동료: 체력을 비율로만 가지고 있어서, 입은 방어구만큼 덜 깎이게 한다 */
  X.soft = w => { if (!X.on) return 1; const a = X.cmp(w); if (!a) return 1; const lv = (SV.idle && ((SV.idle.cxp || {})[w] || {}).lv) || 1, b = 1010 + 53.2 * lv; return b / (b + a); };
})();
