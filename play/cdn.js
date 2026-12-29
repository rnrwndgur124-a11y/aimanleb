/* 12-29 회장님 "한 달 3천 명쯤이면 한도에 닿는 거 해결해": 큰 파일(그림·소리·영상)을 깃허브 대신 다른 저장 공간(B)에서 받는다. 게임 주소(=기록이 있는 곳)는 그대로다.
   B 가 비어 있으면 아무것도 하지 않는다. 켤 때마다 B 가 살아 있는지 물어보고, 한 번이라도 안 되면 다음부터 원래 자리에서 받는다. 받다가 실패한 파일은 바로 원래 자리에서 다시 받는다. 끄기: localStorage pd_cdn = 'x' */
(() => { 'use strict'; const W = window, B = W.__CDNB || '', H = /(^|\.)github\.io$/; let L; try { L = W.localStorage; } catch (e) { return; }
  if (!B || W.__GP || W.__far || !(H.test(location.hostname) || W.__CDNT) || L.getItem('pd_cdn') === 'x') return;
  const X = W.__cdn = { n: 0, back: 0, on: L.getItem('pd_cdn') === '1' };
  const c = new AbortController(), t = setTimeout(() => c.abort(), 8000); fetch(B + 'fx/cmp_c19.webp', { method: 'HEAD', mode: 'cors', signal: c.signal, cache: 'no-store' }).then(r => { L.setItem('pd_cdn', r.ok ? '1' : '0'); }, () => { L.setItem('pd_cdn', '0'); }).finally(() => clearTimeout(t));
  if (!X.on) return;
  const D = 'a|bgt|bx|fx|hx|mob|skin|snd|tw|ulh|ult', R1 = new RegExp('^(?:\\./)?(?:' + D + ')/[\\w./-]+\\.(?:webp|jpg|png|mp3|mp4|glb)(?:\\?.*)?$'), RQ = new RegExp('(["\'(\\s])(?:\\./)?((?:' + D + ')/[\\w./-]+\\.(?:webp|jpg|png|mp4))', 'g');
  const O = location.href.replace(/[?#].*$/, '').replace(/[^\/]*$/, ''), F = W.fetch;
  const to = u => { if (typeof u !== 'string') return u; const p = u.startsWith(O) ? u.slice(O.length) : u; if (R1.test(p)) { X.n++; return B + p.replace(/^\.\//, ''); } return u; }, home = u => O + u.slice(B.length), tx = s => typeof s === 'string' && s.indexOf('/') > 0 ? s.replace(RQ, (m, a, p) => { X.n++; return a + B + p; }) : s;
  const patch = (P, k, f) => { const d = P && Object.getOwnPropertyDescriptor(P, k); if (d && d.set) Object.defineProperty(P, k, Object.assign({}, d, { set(v) { d.set.call(this, f.call(this, v)); } })); return d; };
  const undo = el => { if (el.__cb) return; el.__cb = 1; el.addEventListener('error', e => { const u = el.currentSrc || el.src; if (!u || !u.startsWith(B)) return; e.stopImmediatePropagation(); X.back++; RAW.call(el, home(u)); if (el.load && el.tagName !== 'IMG') el.load(); }, true); };
  let RAW = null; const di = patch(HTMLImageElement.prototype, 'src', function (v) { const u = to(v); if (typeof u === 'string' && u.startsWith(B)) { if (!this.crossOrigin) this.crossOrigin = 'anonymous'; undo(this); } return u; }), dm = patch(HTMLMediaElement.prototype, 'src', function (v) { const u = to(v); if (u !== v) { if (!this.crossOrigin) this.crossOrigin = 'anonymous'; undo(this); } return u; });
  RAW = function (v) { (this.tagName === 'IMG' ? di : dm).set.call(this, v); };
  /* 글로 써 넣은(innerHTML) 그림·영상이 실패해도 원래 자리에서 다시 받는다 */ document.addEventListener('error', e => { const el = e.target; if (!el || !/^(IMG|VIDEO|AUDIO|SOURCE)$/.test(el.tagName || '') || el.__cb) return; const u = el.currentSrc || el.src || ''; if (!u.startsWith(B)) return; el.__cb = 1; X.back++; if (el.tagName === 'SOURCE') { el.setAttribute('src', home(u)); const m = el.parentNode; m && m.load && m.load(); } else { RAW.call(el, home(u)); if (el.load && el.tagName !== 'IMG') el.load(); } }, true);
  const sa = Element.prototype.setAttribute; Element.prototype.setAttribute = function (a, v) { if (a === 'src' && (this.tagName === 'IMG' || this.tagName === 'VIDEO' || this.tagName === 'AUDIO')) { this.src = v; return; } return sa.call(this, a, a === 'style' ? tx(v) : v); };
  W.fetch = function (u, o) { const v = to(u); if (v === u) return F.apply(this, arguments); return F.call(this, v, o).then(r => { if (r.ok) return r; throw 0; }).catch(() => { X.back++; return F.call(this, home(v), o); }); };
  const xo = XMLHttpRequest.prototype.open; XMLHttpRequest.prototype.open = function (m, u) { const a = [...arguments]; a[1] = to(u); return xo.apply(this, a); };
  patch(Element.prototype, 'innerHTML', tx); patch(Element.prototype, 'outerHTML', tx); const ih = Element.prototype.insertAdjacentHTML; Element.prototype.insertAdjacentHTML = function (p, h) { return ih.call(this, p, tx(h)); };
  for (const k of ['background', 'backgroundImage', 'cssText', 'borderImage', 'maskImage', 'webkitMaskImage', 'content']) patch(CSSStyleDeclaration.prototype, k, tx); const sp = CSSStyleDeclaration.prototype.setProperty; CSSStyleDeclaration.prototype.setProperty = function (k, v, i) { return sp.call(this, k, tx(v), i || ''); };
  patch(Node.prototype, 'textContent', function (v) { return this.nodeName === 'STYLE' ? tx(v) : v; });
})();
