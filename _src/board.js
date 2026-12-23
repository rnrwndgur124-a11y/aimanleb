/* 주막 게시판: 가입 없이 쓰는 200자 글과 댓글 */
(function () {
  var root = document.getElementById('board'); if (!root) return;
  var FB = 'https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/', MAX = 200;
  var CAT = { free: '자유', tip: '공략', ask: '질문', bug: '버그·건의' }, cur = 'all', posts = [], openId = '';
  var BAD = /(https?:|www\.|\.com|\.co\.kr|\.net|01[016789][- .]?\d{3,4}|텔레그램|씨발|시발|ㅅㅂ|ㅆㅂ|병신|ㅂㅅ|좆|개새|썅|지랄|미친놈|미친년|니애미|느금)/i;
  var $ = function (q, e) { return (e || root).querySelector(q); };
  var E = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) {} return null; }
  function arr(k) { try { return JSON.parse(ls(k) || '[]'); } catch (e) { return []; } }
  var mem; function uid() { var u = ls('kk_uid') || mem; if (!u) { u = 'u' + Math.random().toString(36).slice(2, 12) + Date.now().toString(36); mem = u; ls('kk_uid', u); } return u; }
  var me = uid().slice(-4);
  function ago(t) { var s = (Date.now() - t) / 1000; if (s < 60) return '방금'; if (s < 3600) return (s / 60 | 0) + '분 전'; if (s < 86400) return (s / 3600 | 0) + '시간 전'; var d = new Date(t); return (d.getMonth() + 1) + '월 ' + d.getDate() + '일'; }
  function get(p) { return fetch(FB + p).then(function (r) { if (!r.ok) throw r.status; return r.json(); }); }
  /* 저장 모양: [닉네임]제목\n본문 */
  function parse(t) { var m = /^\[([^\]\n]{1,8})\]([^\n]*)\n?([\s\S]*)$/.exec(t); return m ? { n: m[1], h: m[2].trim(), b: m[3].trim() } : { n: '나그네', h: '', b: t }; }
  function rows(room, o) { var hide = arr('kk_hide'), blk = arr('kk_block'); return Object.keys(o || {}).map(function (k) { var p = o[k]; if (!p || !p.t || BAD.test(p.t) || blk.indexOf(p.u) >= 0 || hide.indexOf(k) >= 0) return null; var q = parse(p.t); q.k = k; q.u = p.u; q.d = p.d; q.room = room; q.cr = 'kc-' + p.d + '-' + String(p.u).toLowerCase(); return q; }).filter(Boolean); }
  /* 서로 다른 3명이 신고한 글은 자동으로 가림 */
  function reported(room) { return get('rp/' + room + '.json').then(function (o) { var r = {}; Object.keys(o || {}).forEach(function (k) { if (o[k] && Object.keys(o[k]).length >= 3) r[k] = 1; }); return r; }).catch(function () { return {}; }); }
  function pull(room, n) { return Promise.all([get('ch/' + room + '.json?orderBy="$key"&limitToLast=' + n), reported(room)]).then(function (x) { return rows(room, x[0]).filter(function (p) { return !x[1][p.k]; }); }); }
  function send(room, t) { return fetch(FB + 'ch/' + room + '.json', { method: 'POST', body: JSON.stringify({ t: t, d: { '.sv': 'timestamp' }, u: me, j: '' }) }).then(function (r) { if (!r.ok) throw r.status; }); }
  function guard(msg) { var l = +(ls('kk_last') || 0), w = 15 - (Date.now() - l) / 1000; if (w > 0) { msg.textContent = '도배를 막으려고 ' + Math.ceil(w) + '초 뒤에 쓸 수 있습니다.'; return 0; } return 1; }
  function fail(msg) { return function () { msg.textContent = '올리지 못했습니다. 주소나 전화번호가 들어 있으면 올라가지 않습니다. 고친 뒤 다시 눌러 주세요.'; }; }

  root.innerHTML = '<form class="wr fr" novalidate><div class="l1"><select aria-label="말머리">' + Object.keys(CAT).map(function (c) { return '<option value="' + c + '">' + CAT[c] + '</option>'; }).join('') + '</select><input class="nk" maxlength="8" placeholder="닉네임" aria-label="닉네임" autocomplete="nickname"></div><input class="ti" maxlength="30" placeholder="제목" aria-label="제목"><textarea rows="4" placeholder="무슨 이야기든 좋습니다" aria-label="내용"></textarea><label class="ag"><input type="checkbox"> <span><a href="#rule">이용 규칙</a>을 지키겠습니다. 쓴 글은 직접 지울 수 없고, 메일로 요청하면 지워 드립니다.</span></label><div class="l2"><span class="ct" aria-live="polite"></span><button class="btn" type="submit">글 올리기</button></div><p class="ms" role="status"></p></form><div class="tabs" role="group" aria-label="말머리로 보기"><button type="button" data-c="all" aria-pressed="true">전체</button>' + Object.keys(CAT).map(function (c) { return '<button type="button" data-c="' + c + '" aria-pressed="false">' + CAT[c] + '</button>'; }).join('') + '</div><div class="ls" aria-live="polite"><p class="note">글을 불러오는 중입니다.</p></div>';
  var F = $('form'), sel = $('select'), nk = $('.nk'), ti = $('.ti'), tx = $('textarea'), ag = $('.ag input'), ct = $('.ct'), ms = $('.ms'), L = $('.ls');
  nk.value = ls('kk_nick') || ''; if (ls('kk_agree')) ag.checked = true;
  function nick() { return nk.value.replace(/[\[\]\n]/g, '').trim().slice(0, 8) || '나그네'; }
  function full() { return '[' + nick() + ']' + ti.value.trim() + '\n' + tx.value.trim(); }
  function count() { var n = MAX - full().length; ct.textContent = n >= 0 ? n + '자 더 쓸 수 있습니다' : -n + '자 넘었습니다'; ct.classList.toggle('over', n < 0); return n; }
  F.addEventListener('input', count); count();
  F.onsubmit = function (e) { e.preventDefault(); ms.textContent = '';
    if (!ti.value.trim()) { ms.textContent = '제목을 적어 주세요.'; ti.focus(); return; } if (!tx.value.trim()) { ms.textContent = '내용을 적어 주세요.'; tx.focus(); return; }
    if (count() < 0) { ms.textContent = '닉네임, 제목, 내용을 합쳐 ' + MAX + '자까지 쓸 수 있습니다.'; return; } if (!ag.checked) { ms.textContent = '이용 규칙에 동의해 주세요.'; return; }
    var t = full(); if (BAD.test(t)) { ms.textContent = '주소, 전화번호, 욕설이 든 글은 올릴 수 없습니다.'; return; } if (!guard(ms)) return;
    var b = $('.btn', F); b.disabled = true; send('kk-' + sel.value, t).then(function () { ls('kk_last', Date.now()); ls('kk_nick', nk.value.trim()); ls('kk_agree', 1); ti.value = tx.value = ''; count(); ms.textContent = '글을 올렸습니다.'; return load(); }).catch(fail(ms)).then(function () { b.disabled = false; }); };
  root.querySelectorAll('.tabs button').forEach(function (b) { b.onclick = function () { cur = b.dataset.c; root.querySelectorAll('.tabs button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); if (cur !== 'all') sel.value = cur; show(); }; });
  function load() { return Promise.all(Object.keys(CAT).map(function (c) { return pull('kk-' + c, 60).then(function (r) { r.forEach(function (p) { p.c = c; }); return r; }); })).then(function (x) { posts = [].concat.apply([], x).sort(function (a, b) { return b.d - a.d; }); show(); }).catch(function () { if (!posts.length) L.innerHTML = '<p class="note">글을 불러오지 못했습니다. 잠시 뒤 새로고침해 주세요.</p>'; }); }
  function tools(p) { return p.u === me ? '' : '<span class="tl"><button type="button" data-rp="' + E(p.k) + '" data-room="' + E(p.room) + '">신고</button><button type="button" data-bk="' + E(p.u) + '">이 사람 숨기기</button></span>'; }
  function show() { var a = posts.filter(function (p) { return cur === 'all' || p.c === cur; });
    L.innerHTML = a.length ? a.map(function (p) { return '<article class="po" data-id="' + E(p.k) + '"><button type="button" class="hd" aria-expanded="' + (openId === p.k) + '"><i class="c-' + p.c + '">' + CAT[p.c] + '</i><b>' + E(p.h || p.b.slice(0, 30)) + '</b><small>' + E(p.n) + ' · ' + ago(p.d) + '</small></button><div class="bd"' + (openId === p.k ? '' : ' hidden') + '></div></article>'; }).join('') : '<div class="empty"><b>아직 글이 없습니다</b><p>첫 손님이 되어 주세요. 궁금한 것도, 바라는 것도 좋습니다.</p></div>';
    if (openId) { var x = L.querySelector('[data-id="' + openId + '"]'); if (x) fill(x); } }
  function find(id) { return posts.filter(function (p) { return p.k === id; })[0]; }
  function fill(x) { var p = find(x.dataset.id), d = $('.bd', x); if (!p) return; d.innerHTML = '<p class="tx">' + E(p.b).replace(/\n/g, '<br>') + '</p>' + tools(p) + '<div class="cm"><p class="note">댓글을 불러오는 중입니다.</p></div><form class="cf"><input maxlength="120" placeholder="댓글 쓰기" aria-label="댓글"><button class="btn gold" type="submit">등록</button></form><p class="ms" role="status"></p>';
    var C = $('.cm', d), f = $('.cf', d), m = $('.ms', d);
    var lc = function () { return pull(p.cr, 80).then(function (r) { C.innerHTML = r.length ? r.map(function (c) { return '<div class="co"><b>' + E(c.n) + '</b><small>' + ago(c.d) + '</small>' + tools(c) + '<p>' + E(c.h || c.b) + '</p></div>'; }).join('') : ''; }).catch(function () { C.innerHTML = '<p class="note">댓글을 불러오지 못했습니다.</p>'; }); }; lc();
    f.onsubmit = function (e) { e.preventDefault(); var i = $('input', f), v = i.value.trim(); if (!v) return; if (!ls('kk_agree') && !ag.checked) { m.textContent = '위 글쓰기 칸에서 이용 규칙에 먼저 동의해 주세요.'; return; } if (BAD.test(v)) { m.textContent = '주소, 전화번호, 욕설은 올릴 수 없습니다.'; return; } if (!guard(m)) return; ls('kk_agree', 1); send(p.cr, '[' + nick() + ']' + v).then(function () { ls('kk_last', Date.now()); i.value = ''; m.textContent = ''; return lc(); }).catch(fail(m)); }; }
  L.addEventListener('click', function (e) { var h = e.target.closest('.hd'), r = e.target.closest('[data-rp]'), b = e.target.closest('[data-bk]');
    if (h) { var x = h.parentNode, on = h.getAttribute('aria-expanded') !== 'true'; L.querySelectorAll('.po').forEach(function (y) { $('.hd', y).setAttribute('aria-expanded', false); $('.bd', y).hidden = true; }); openId = on ? x.dataset.id : ''; if (on) { h.setAttribute('aria-expanded', true); $('.bd', x).hidden = false; fill(x); } return; }
    if (r) { if (r.dataset.sure) { fetch(FB + 'rp/' + r.dataset.room + '/' + r.dataset.rp + '/' + uid() + '.json', { method: 'PUT', body: JSON.stringify({ r: 'other', d: { '.sv': 'timestamp' } }) }).catch(function () {}); var a = arr('kk_hide'); a.push(r.dataset.rp); ls('kk_hide', JSON.stringify(a.slice(-300))); ms.textContent = '신고했습니다. 그 글은 이제 보이지 않습니다.'; load(); } else { r.dataset.sure = 1; r.textContent = '한 번 더 누르면 신고'; } }
    if (b) { var k = arr('kk_block'); k.push(b.dataset.bk); ls('kk_block', JSON.stringify(k.slice(-300))); ms.textContent = '이 사람의 글을 숨겼습니다.'; load(); } });
  load(); setInterval(function () { if (!document.hidden && !openId && document.activeElement !== tx) load(); }, 30000);
})();
