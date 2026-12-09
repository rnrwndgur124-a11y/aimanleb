/* AI만렙 공통 기능: Ctrl+K·/ 검색 단축키, 「무료만 보기」 스위치 */
(function () {
  function typing(t) { return t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable); }
  function goSearch() {
    var hq = document.getElementById('amhq');
    if (hq && hq.offsetParent) { hq.focus(); hq.select && hq.select(); return; }
    var i = document.querySelector('#sq, input[type=search], input[name=q]');
    if (i && location.pathname.indexOf('/search/') === 0) { i.focus(); i.select && i.select(); return; }
    location.href = '/search/';
  }
  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); goSearch(); }
    else if (e.key === '/' && !typing(e.target) && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); goSearch(); }
  });

  var K = 'am_free';
  function isOn() { try { return localStorage.getItem(K) === '1'; } catch (e) { return false; } }
  function setOn(v) { try { localStorage.setItem(K, v ? '1' : '0'); } catch (e) {} }
  function apply() {
    var f = isOn(), n = 0;
    document.querySelectorAll('.tl2 > li').forEach(function (li) {
      var paid = li.querySelector('.bg.p');
      if (paid) { li.style.display = f ? 'none' : ''; if (f) n++; }
    });
    var b = document.getElementById('amfree');
    if (b) { b.textContent = f ? '💚 무료만 켜짐' : '무료만'; b.setAttribute('aria-pressed', f ? 'true' : 'false'); b.className = 'amf' + (f ? ' on' : ''); }
    var note = document.getElementById('amfreen');
    if (f && n) {
      if (!note) {
        note = document.createElement('div'); note.id = 'amfreen';
        note.style.cssText = 'background:#e6f7ee;border:1px solid #b7e4c7;border-radius:12px;padding:9px 12px;margin:8px 0;font-size:14px';
        var first = document.querySelector('.tl2'); if (first && first.parentNode) first.parentNode.insertBefore(note, first);
      }
      note.innerHTML = '💚 무료만 보기가 켜져 있어서 유료 AI ' + n + '개를 숨겼어요. <a href="#" id="amfreeoff">모두 보기</a>';
      var off = document.getElementById('amfreeoff');
      if (off) off.onclick = function (e) { e.preventDefault(); setOn(false); apply(); };
    } else if (note) { note.parentNode.removeChild(note); }
    if (window.__amlfRun) window.__amlfRun();
  }
  function headSearch() {
    var nav = document.querySelector('header .nav');
    if (!nav || document.getElementById('amhq') || location.pathname.indexOf('/search/') === 0) return;
    var st = document.createElement('style');
    st.textContent = '.amhs{display:none;margin-left:auto;margin-right:10px}.amhs input{width:220px;padding:8px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);color:#fff;font-size:14px;font-family:inherit}.amhs input::placeholder{color:#c9cbe6}@media(min-width:1100px){.amhs{display:block}}';
    document.head.appendChild(st);
    var f = document.createElement('form'); f.className = 'amhs'; f.action = '/search/'; f.method = 'get'; f.setAttribute('role', 'search');
    f.innerHTML = '<input id="amhq" name="q" type="search" placeholder="🔍 AI 검색 (Ctrl+K)" aria-label="AI 검색">';
    var navEl = nav.querySelector('nav');
    if (navEl) nav.insertBefore(f, navEl); else nav.appendChild(f);
  }
  // 목록 거르기 (무료로 시작 · 한국어 잘 됨 · 요금 확인) — 줄이 8개 넘는 목록에만
  function listFilter() {
    var lists = [].slice.call(document.querySelectorAll('.tl2'));
    var tot = 0; lists.forEach(function (u) { tot += u.querySelectorAll(':scope > li').length; });
    if (tot < 8 || document.getElementById('amlf')) return;
    var st = document.createElement('style');
    st.textContent = '#amlf{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}#amlf button{border:1px solid #dfe1ee;background:#fff;border-radius:99px;padding:6px 12px;font-size:13.5px;cursor:pointer;font-family:inherit;color:#333}#amlf button.on{background:#5b4cf0;border-color:#5b4cf0;color:#fff;font-weight:700}#amlf small{align-self:center;color:#777;margin-left:4px}#amlf button .c{font-size:12px;opacity:.7;font-weight:600}#amsort{margin-left:auto;border:1px solid #dfe1ee;border-radius:99px;padding:6px 10px;font-size:13.5px;background:#fff;font-family:inherit;color:#333}';
    document.head.appendChild(st);
    var bar = document.createElement('div'); bar.id = 'amlf'; bar.setAttribute('role', 'group'); bar.setAttribute('aria-label', '목록 거르기');
    var F = [['all', '전체'], ['free', '💚 무료로 시작'], ['ko', '🗣️ 한국어 잘 됨'], ['kr', '🇰🇷 국산'], ['price', '💰 요금 확인됨'], ['new', '🆕 NEW']];
    var cur = 'all';
    F.forEach(function (f) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = f[1]; b.dataset.f = f[0]; if (f[0] === 'all') b.className = 'on';
      b.onclick = function () { cur = f[0]; [].forEach.call(bar.querySelectorAll('button'), function (x) { x.className = x.dataset.f === cur ? 'on' : ''; }); run(); };
      bar.appendChild(b);
    });
    var cnt = document.createElement('small'); bar.appendChild(cnt);
    var lq = document.createElement('input'); lq.type = 'search'; lq.id = 'amlq'; lq.placeholder = '🔎 이 목록에서 찾기'; lq.setAttribute('aria-label', '이 목록에서 찾기');
    lq.style.cssText = 'border:1px solid #dfe1ee;border-radius:99px;padding:6px 12px;font-size:13.5px;font-family:inherit;min-width:150px;flex:1 1 150px;max-width:240px';
    var qv = ''; lq.oninput = function () { qv = lq.value.replace(/\s+/g, '').toLowerCase(); run(); };
    bar.appendChild(lq);
    var hasD = lists.some(function (u) { return u.querySelector(':scope > li[data-d]'); });
    if (hasD && location.pathname !== '/new/') {
      var sel = document.createElement('select'); sel.id = 'amsort'; sel.setAttribute('aria-label', '정렬');
      [['', '↕ 추천순'], ['new', '🆕 최근 추가순'], ['chk', '✅ 확인 많은 순'], ['abc', '가나다순']].forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op); });
      lists.forEach(function (u) { [].forEach.call(u.querySelectorAll(':scope > li'), function (li, i) { li.dataset.o = i; }); });
      sel.onchange = function () {
        var m = sel.value;
        lists.forEach(function (u) {
          var a = [].slice.call(u.querySelectorAll(':scope > li'));
          a.sort(function (x, y) {
            if (m === 'new') return (y.dataset.d || '').localeCompare(x.dataset.d || '') || (x.dataset.o - y.dataset.o);
            if (m === 'chk') return (+(y.dataset.c || 0)) - (+(x.dataset.c || 0)) || (x.dataset.o - y.dataset.o);
            if (m === 'abc') { var p = x.querySelector('.nm'), q = y.querySelector('.nm'); return (p ? p.textContent : '').localeCompare(q ? q.textContent : '', 'ko'); }
            return x.dataset.o - y.dataset.o;
          });
          a.forEach(function (li) { u.appendChild(li); });
        });
      };
      bar.appendChild(sel);
    }
    var allLi = []; lists.forEach(function (u) { allLi = allLi.concat([].slice.call(u.querySelectorAll(':scope > li'))); });
    [].forEach.call(bar.querySelectorAll('button'), function (b) { var keep = cur; cur = b.dataset.f; var c = allLi.filter(ok).length; cur = keep; if (b.dataset.f !== 'all' && !c) b.style.display = 'none'; var sp = document.createElement('span'); sp.className = 'c'; sp.textContent = ' ' + c; b.appendChild(sp); });
    lists[0].parentNode.insertBefore(bar, lists[0]);
    function ok(li) {
      if (cur === 'free') return !!li.querySelector('.bg.f');
      if (cur === 'ko') return li.querySelector('.km') ? +li.dataset.k >= 2 : li.textContent.indexOf('한국어 잘 됨') >= 0;
      if (cur === 'kr') return li.dataset.n === '1' || !!li.querySelector('.bg.kr');
      if (cur === 'price') return li.textContent.indexOf('💰') >= 0;
      if (cur === 'new') return !!li.querySelector('.bg.nw');
      return true;
    }
    function run() {
      var n = 0, freeOn = isOn();
      lists.forEach(function (u) { [].forEach.call(u.querySelectorAll(':scope > li'), function (li) {
        var show = ok(li) && !(freeOn && li.querySelector('.bg.p')) && (!qv || li.textContent.replace(/\s+/g, '').toLowerCase().indexOf(qv) >= 0);
        li.style.display = show ? '' : 'none'; if (show) n++; }); });
      cnt.textContent = (cur === 'all' && !qv) ? '' : n + '개';
    }
    window.__amlfRun = run;
  }
  // 넓은 PC 화면: 왼쪽 고정 메뉴
  function sideNav() {
    if (document.getElementById('amside')) return;
    var L = [['/', '🏠', '홈'], ['/search/', '🔍', '검색'], ['/tasks/', '✅', '할 일로 찾기'], ['/new/', '🆕', '새로 나온 AI'], ['/rank/', '🏆', '순위'],
             ['/deals/', '🎁', '혜택'], ['/mini-tools/', '🧰', '미니 도구'], ['/companies/', '🏢', '회사별'], ['/countries/', '🌍', '나라별'], ['/lists/', '📚', '모음집'],
             ['/prompts/', '📎', '프롬프트'], ['/news/', '📰', '뉴스'], ['/events/', '📅', '행사'], ['/newsletter/', '📮', '뉴스레터'], ['/market/', '🛒', 'AI 마켓'], ['/submit/', '➕', 'AI 등록'],
             ['/advertise/', '📣', '광고·제휴'], ['/contact/', '✉️', '문의']];
    var st = document.createElement('style');
    st.textContent = '#amside{display:none}@media(min-width:1780px){#amside{display:block;position:fixed;left:18px;top:88px;width:186px;max-height:calc(100vh - 110px);overflow:auto;background:#fff;border:1px solid #e6e8f0;border-radius:16px;padding:8px;z-index:20;box-shadow:0 4px 18px rgba(20,20,60,.05)}#amside a{display:flex;gap:9px;align-items:center;padding:8px 10px;border-radius:10px;text-decoration:none;color:#2a2a3a;font-size:14.5px}#amside a:hover{background:#f3f2ff}#amside a.on{background:#5b4cf0;color:#fff;font-weight:700}#amside hr{border:0;border-top:1px solid #eef0f6;margin:6px 4px}}';
    document.head.appendChild(st);
    var n = document.createElement('nav'); n.id = 'amside'; n.setAttribute('aria-label', '빠른 메뉴');
    var p = location.pathname, h = '';
    L.forEach(function (x, i) {
      var on = (x[0] === '/' ? p === '/' : p.indexOf(x[0]) === 0);
      if (i === 10 || i === 13) h += '<hr>';
      h += '<a href="' + x[0] + '"' + (on ? ' class="on" aria-current="page"' : '') + '><span>' + x[1] + '</span><span>' + x[2] + '</span></a>';
    });
    n.innerHTML = h; document.body.appendChild(n);
  }
  // 다시 온 사람: 지난 방문 뒤 새로 들어온 AI
  function since() {
    var today = new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10), prev = null;
    try {
      var cur = localStorage.getItem('am_vcur'); prev = localStorage.getItem('am_vprev');
      if (cur !== today) { if (cur) { prev = cur; localStorage.setItem('am_vprev', cur); } localStorage.setItem('am_vcur', today); }
    } catch (e) { return; }
    if (!prev) return;
    var st = document.createElement('style');
    st.textContent = '.amnew{display:inline-block;background:#fff4d6;color:#8a5a00;border:1px solid #f3d27a;border-radius:99px;font-size:11.5px;font-weight:700;padding:1px 7px;margin-left:4px;vertical-align:2px}#amsince{color:#1d1d2b;text-align:left;background:linear-gradient(90deg,#eef0ff,#f6efff);border:1px solid #dcd8ff;border-radius:14px;padding:10px 14px;margin:10px 0;font-size:15px}#amsince a{font-weight:700;color:#4f3fe0}';
    document.head.appendChild(st);
    [].forEach.call(document.querySelectorAll('.tl2 > li[data-d]'), function (li) {
      if (li.dataset.d > prev) { var nm = li.querySelector('.nm'); if (nm && !li.querySelector('.amnew')) { var t = document.createElement('span'); t.className = 'amnew'; t.textContent = '지난 방문 뒤 추가'; nm.parentNode.insertBefore(t, nm.nextSibling); } }
    });
    var p = location.pathname;
    if (p !== '/' && p !== '/new/') return;
    fetch('/assets/ai-index.json').then(function (r) { return r.json(); }).then(function (I) {
      var n = Object.keys(I).filter(function (s) { return I[s][7] && I[s][7] > prev; }).length;
      var main = document.querySelector('main'); if (!main || document.getElementById('amsince')) return;
      var d = prev.split('-'), b = document.createElement('div'); b.id = 'amsince';
      b.innerHTML = n ? '👋 다시 오셨네요! 지난 방문(' + (+d[1]) + '월 ' + (+d[2]) + '일) 뒤 새로 들어온 AI <b>' + n + '개</b>' + (p === '/' ? ' — <a href="/new/">새로 들어온 AI 보기 →</a>' : ' — 아래에 <span class="amnew">지난 방문 뒤 추가</span> 표시가 붙어 있어요.')
                      : '👋 다시 오셨네요! 지난 방문(' + (+d[1]) + '월 ' + (+d[2]) + '일) 뒤로는 새로 들어온 AI가 아직 없어요. <a href="/deals/">AI 혜택</a>·<a href="/news/">AI 뉴스</a>를 확인해 보세요.';
      var h = main.querySelector('h1'); if (h) h.parentNode.insertBefore(b, h.nextSibling); else main.insertBefore(b, main.firstChild);
    }).catch(function () {});
  }
  // 공유: 휴대폰은 공유 창(카톡 등), PC는 링크 복사
  function shareBar() {
    var p = location.pathname;
    if (p === '/' || document.getElementById('amshare')) return;
    if (!/^\/(tool|task|for|how|alt|compare|vs|news|deals|events|daily|modu-ai|calc|free|new|rated|lists?|companies|company|countries|country|mini-tools|commercial|report|stats|rank)\b/.test(p) && !document.querySelector('main h1')) return;
    var h = document.querySelector('main h1'); if (!h) return;
    var st = document.createElement('style');
    st.textContent = '#amshare{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 10px}#amshare button{border:1px solid #dfe1ee;background:#fff;border-radius:99px;padding:5px 12px;font-size:13.5px;cursor:pointer;font-family:inherit;color:#333}#amshare button:hover{border-color:#5b4cf0}';
    document.head.appendChild(st);
    var bar = document.createElement('div'); bar.id = 'amshare';
    var url = location.origin + location.pathname, title = document.title.replace(/ \| AI만렙$/, '');
    function copy(b) { var done = function () { b.textContent = '복사됨 ✓'; setTimeout(function () { b.textContent = '🔗 링크 복사'; }, 1500); };
      try { navigator.clipboard.writeText(url).then(done, function () { prompt('링크를 복사하세요', url); }); } catch (e) { prompt('링크를 복사하세요', url); } }
    if (navigator.share) { var s = document.createElement('button'); s.type = 'button'; s.textContent = '↗ 공유하기'; s.onclick = function () { navigator.share({ title: title, url: url }).catch(function () {}); }; bar.appendChild(s); }
    var c = document.createElement('button'); c.type = 'button'; c.textContent = '🔗 링크 복사'; c.onclick = function () { copy(c); }; bar.appendChild(c);
    var a = h, up = h.parentNode;
    for (var i = 0; i < 2 && up && up.tagName !== 'MAIN'; i++) { if ((getComputedStyle(up).display || '').indexOf('flex') >= 0) { a = up; break; } up = up.parentNode; }
    if (a === h && h.nextElementSibling && /meta|ag/.test(h.nextElementSibling.className || '')) a = h.nextElementSibling;
    a.parentNode.insertBefore(bar, a.nextSibling);
  }
  // 짧은 낱말(8자 이하)이 줄 끝에서 둘로 쪼개지지 않게
  function keepShort() {
    [].forEach.call(document.querySelectorAll('main p a, main p b, main li b, main td b, .mw'), function (e) {
      if (!e.children.length && e.textContent.trim().length <= 8) e.style.whiteSpace = 'nowrap';
    });
  }
  // 인기 AI 순위용 조회 수(날짜별 +1, 누가 봤는지는 저장 안 함)
  function countView() {
    var m = location.pathname.match(/^\/tool\/([a-z0-9-]+)\/$/);
    if (!m || location.hostname !== 'aimanleb.com' || navigator.webdriver || /bot|crawl|spider|headless|preview/i.test(navigator.userAgent)) return;
    var s = m[1], k = 'am_vw_' + s;
    try { if (sessionStorage.getItem(k)) return; } catch (e) {}
    setTimeout(function () {
      if (document.hidden) return;
      var d = new Date(Date.now() + 324e5).toISOString().slice(0, 10);
      fetch('https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/views/' + d + '/' + s + '.json', { method: 'PUT', body: '{".sv":{"increment":1}}' })
        .then(function (r) { if (r.ok) try { sessionStorage.setItem(k, '1'); } catch (e) {} }).catch(function () {});
    }, 4000);
  }
  function recent() {
    var K = 'am_recent', L = [];
    try { L = JSON.parse(localStorage.getItem(K) || '[]') || []; } catch (e) { L = []; }
    var m = location.pathname.match(/^\/tool\/([a-z0-9-]+)\/$/);
    if (m) {
      L = [m[1]].concat(L.filter(function (x) { return x !== m[1]; })).slice(0, 12);
      try { localStorage.setItem(K, JSON.stringify(L)); } catch (e) {}
      return;
    }
    var home = location.pathname === '/', saved = location.pathname === '/saved/';
    if ((!home && !saved) || !L.length) return;
    var anchor = home ? document.querySelector('nav.etabs') : document.querySelector('main h1');
    if (!anchor) return;
    fetch('/assets/ai-index.json').then(function (r) { return r.json(); }).then(function (I) {
      var items = L.filter(function (s) { return I[s]; }).slice(0, 10);
      if (!items.length) return;
      var box = document.createElement('section');
      box.className = 'amrc'; box.setAttribute('aria-label', '최근 본 AI');
      var st = '<style>.amrc{max-width:980px;margin:0 auto 14px;padding:0 2px}.amrc .h{display:flex;align-items:center;justify-content:space-between;margin:0 2px 6px}.amrc b.t{font-size:15px}.amrc button{background:none;border:0;color:#9aa;font-size:12.5px;cursor:pointer}'
        + '.amrc .r{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}.amrc .r::-webkit-scrollbar{display:none}.amrc a{flex:none;display:inline-flex;align-items:center;gap:6px;border:1px solid #e1e3ee;border-radius:12px;padding:5px 10px 5px 5px;background:#fff;color:#1d1d2b;text-decoration:none;font-size:14px;font-weight:700;white-space:nowrap}'
        + '.amrc a i{width:22px;height:22px;border-radius:7px;color:#fff;font-style:normal;font-size:12px;display:flex;align-items:center;justify-content:center}</style>';
      box.innerHTML = st + '<div class="h"><b class="t">👀 최근 본 AI</b><button type="button">지우기</button></div><div class="r">' + items.map(function (s) {
        var t = I[s], n = String(t[0]).split(' (')[0].replace(/</g, '&lt;');
        return '<a href="/tool/' + s + '/"><i style="background:' + t[6] + '">' + n.charAt(0) + '</i>' + n + '</a>';
      }).join('') + '</div>';
      box.querySelector('button').onclick = function () { try { localStorage.removeItem(K); } catch (e) {} box.remove(); };
      if (home) anchor.parentNode.insertBefore(box, anchor.nextSibling); else anchor.parentNode.insertBefore(box, anchor.nextSibling);
    }).catch(function () {});
  }
  // 🧭 내가 본 AI와 비슷한 AI(해외 1등식 맞춤 추천): 이 브라우저의 최근 본 AI 기록만으로 계산, 서버에 안 보냄
  function foryou() {
    if (location.pathname !== '/') return;
    var L = [];
    try { L = JSON.parse(localStorage.getItem('am_recent') || '[]') || []; } catch (e) { L = []; }
    if (!L.length) return;
    Promise.all([fetch('/assets/sim.json').then(function (r) { return r.json(); }), fetch('/assets/ai-index.json').then(function (r) { return r.json(); })]).then(function (R) {
      var S = R[0], I = R[1], sc = {}, seen = {};
      L.forEach(function (s) { seen[s] = 1; });
      L.slice(0, 6).forEach(function (s, i) { (S[s] || []).forEach(function (u, j) { if (!seen[u] && I[u]) sc[u] = (sc[u] || 0) + (6 - i) * (6 - j); }); });
      var top = Object.keys(sc).sort(function (a, b) { return sc[b] - sc[a]; }).slice(0, 8);
      if (top.length < 3) return;
      var anchor = document.querySelector('section.amrc') || document.querySelector('nav.etabs');
      if (!anchor) return;
      var box = document.createElement('section');
      box.className = 'amfy'; box.setAttribute('aria-label', '내가 본 AI와 비슷한 AI');
      var st = '<style>.amfy{max-width:980px;margin:0 auto 14px;padding:0 2px}.amfy .h{margin:0 2px 6px;font-size:15px;font-weight:800}.amfy .h small{color:#8a8fa3;font-weight:500;font-size:12px;margin-left:6px}'
        + '.amfy .r{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:8px}.amfy a{display:flex;gap:8px;align-items:flex-start;border:1px solid #e1e3ee;border-radius:12px;padding:8px 10px;background:#fff;color:#1d1d2b;text-decoration:none;min-width:0}'
        + '.amfy a i{flex:none;width:26px;height:26px;border-radius:8px;color:#fff;font-style:normal;font-size:13px;display:flex;align-items:center;justify-content:center}.amfy a b{display:block;font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.amfy a span{display:block;color:#666;font-size:12.5px;line-height:1.4;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}.amfy a div{min-width:0}@media(max-width:600px){.amfy a:nth-child(n+5){display:none}}</style>';
      box.innerHTML = st + '<div class="h">🧭 내가 본 AI와 비슷한 AI<small>최근 본 AI와 쓰임새가 겹치는 AI · 이 기기에서만 계산</small></div><div class="r">' + top.map(function (s) {
        var t = I[s], n = String(t[0]).split(' (')[0].replace(/</g, '&lt;'), d = String(t[2]).replace(/</g, '&lt;');
        return '<a href="/tool/' + s + '/"><i style="background:' + t[6] + '">' + n.charAt(0) + '</i><div><b>' + n + (t[3] === 'Y' ? ' · 무료' : '') + '</b><span>' + d + '</span></div></a>';
      }).join('') + '</div>';
      anchor.parentNode.insertBefore(box, anchor.nextSibling);
    }).catch(function () {});
  }
  // 🎲 아무 AI나 구경하기(해외 1등식 '랜덤'): 서비스 중인 AI 하나로 바로 이동
  function dice() {
    var p = location.pathname;
    if (p !== '/' && p !== '/tools/' && p !== '/new/') return;
    var anchor = p === '/' ? document.querySelector('nav.etabs') : document.querySelector('main h1');
    if (!anchor) return;
    var w = document.createElement('div'); w.className = 'amdice';
    w.innerHTML = '<style>.amdice{max-width:980px;margin:0 auto 10px;padding:0 2px}.amdice button{border:1px dashed #b9c0e6;background:#f7f8ff;color:#3b44a8;border-radius:12px;padding:7px 14px;font-size:14px;font-weight:700;cursor:pointer;font-family:inherit}.amdice button:hover{background:#eef0ff}.amdice small{color:#8a8fa3;margin-left:8px;font-size:12px}</style>'
      + '<button type="button">🎲 아무 AI나 구경하기</button><small>모르는 AI를 하나씩 만나 보세요</small>';
    w.querySelector('button').onclick = function () {
      var b = this; b.disabled = true;
      fetch('/assets/ai-index.json').then(function (r) { return r.json(); }).then(function (I) {
        var ks = Object.keys(I), last = '';
        try { last = sessionStorage.getItem('am_dice') || ''; } catch (e) {}
        var k = ks[Math.floor(Math.random() * ks.length)];
        if (k === last && ks.length > 1) k = ks[(ks.indexOf(k) + 1) % ks.length];
        try { sessionStorage.setItem('am_dice', k); } catch (e) {}
        location.href = '/tool/' + k + '/';
      }).catch(function () { b.disabled = false; });
    };
    anchor.parentNode.insertBefore(w, anchor.nextSibling);
  }
  // 요즘 많이 보는 AI(해외 1등식 인기 목록): 최근 3일 AI 상세 조회 수 합계 순, 3개 이상일 때만
  // AI 상세: 최근 7일 AI만렙 조회 수(5회 이상일 때만, 실제 집계)
  function viewCount() {
    var m = location.pathname.match(/^\/tool\/([a-z0-9-]+)\/$/), h1 = document.querySelector('main h1');
    if (!m || !h1) return;
    var R = 'https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/views/', now = Date.now() + 324e5, q = [];
    for (var i = 0; i < 7; i++) q.push(fetch(R + new Date(now - i * 864e5).toISOString().slice(0, 10) + '/' + m[1] + '.json').then(function (r) { return r.ok ? r.json() : 0; }).catch(function () { return 0; }));
    Promise.all(q).then(function (a) {
      var n = a.reduce(function (x, v) { return x + (+v || 0); }, 0);
      if (n < 5) return;
      var p = document.createElement('p'); p.className = 'amvc';
      p.style.cssText = 'margin:4px 0 8px;font-size:13.5px;color:#c2410c;font-weight:700';
      p.textContent = '👀 최근 7일 AI만렙에서 ' + n.toLocaleString('ko-KR') + '번 봤어요';
      h1.parentNode.insertBefore(p, h1.nextSibling);
    });
  }
  // 목록 카드에 「🔥 인기」 표시: 최근 3일 AI만렙 방문자 조회가 많은 AI(3회 이상, 상위 12개)
  function trend() {
    var lis = [].slice.call(document.querySelectorAll('.tl2 > li'));
    if (lis.length < 5) return;
    var R = 'https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/views/', now = Date.now() + 324e5, days = [];
    for (var i = 0; i < 3; i++) days.push(new Date(now - i * 864e5).toISOString().slice(0, 10));
    Promise.all(days.map(function (d) { return fetch(R + d + '.json').then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); })).then(function (a) {
      var C = {};
      a.forEach(function (v) { if (v) for (var k in v) C[k] = (C[k] || 0) + (+v[k] || 0); });
      var top = Object.keys(C).filter(function (k) { return C[k] >= 3; }).sort(function (x, y) { return C[y] - C[x]; }).slice(0, 12), set = {};
      if (!top.length) return;
      top.forEach(function (k) { set[k] = 1; });
      var st = document.createElement('style'); st.textContent = '.bg.hot{background:#fff1f2;color:#be123c;font-weight:800;border:1px solid #fecdd3}'; document.head.appendChild(st);
      lis.forEach(function (li) {
        var an = li.querySelector('a.nm'); if (!an || li.querySelector('.bg.hot')) return;
        var m = (an.getAttribute('href') || '').match(/^\/tool\/([a-z0-9-]+)\/$/); if (!m || !set[m[1]]) return;
        var sp = document.createElement('span'); sp.className = 'bg hot'; sp.title = '최근 3일 AI만렙 방문자가 많이 본 AI'; sp.textContent = '🔥 인기';
        var ds = li.querySelector('.ds'); if (ds) ds.parentNode.insertBefore(sp, ds.nextSibling);
      });
    }).catch(function () {});
  }
  function hot() {
    var p = location.pathname, isTask = /^\/task\/[a-z0-9-]+\/$/.test(p), only = null;
    if (p !== '/' && p !== '/tools/' && !isTask) return;
    var anchor = p === '/' ? document.querySelector('nav.etabs') : document.querySelector('main h1');
    if (!anchor) return;
    if (isTask) {
      only = {};
      [].forEach.call(document.querySelectorAll('.tl2 a[href^="/tool/"]'), function (a) { var m = a.getAttribute('href').match(/^\/tool\/([a-z0-9-]+)\/$/); if (m) only[m[1]] = 1; });
      if (Object.keys(only).length < 4) return;
    }
    var R = 'https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/views/', now = Date.now() + 324e5, days = [], nd = isTask ? 7 : 3;
    for (var i = 0; i < nd; i++) days.push(new Date(now - i * 864e5).toISOString().slice(0, 10));
    Promise.all([fetch('/assets/ai-index.json').then(function (r) { return r.json(); })].concat(days.map(function (d) {
      return fetch(R + d + '.json').then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
    }))).then(function (a) {
      var I = a[0], C = {};
      a.slice(1).forEach(function (v) { if (v) for (var k in v) if (I[k] && (!only || only[k])) C[k] = (C[k] || 0) + (+v[k] || 0); });
      var top = Object.keys(C).sort(function (x, y) { return C[y] - C[x]; }).slice(0, isTask ? 5 : 8);
      if (top.length < (isTask ? 2 : 3)) return;
      var box = document.createElement('section');
      box.className = 'amhot'; box.setAttribute('aria-label', '요즘 많이 보는 AI');
      box.innerHTML = '<style>.amhot{max-width:980px;margin:0 auto 14px;padding:0 2px}.amhot .h{display:flex;align-items:baseline;gap:8px;margin:0 2px 6px}.amhot b.t{font-size:15px}.amhot small{color:#8a8fa3;font-size:12px}'
        + '.amhot ol{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding:0 0 2px;margin:0;list-style:none}.amhot ol::-webkit-scrollbar{display:none}.amhot a{flex:none;display:inline-flex;align-items:center;gap:6px;border:1px solid #ffd9c2;border-radius:12px;padding:5px 10px 5px 5px;background:#fffaf6;color:#1d1d2b;text-decoration:none;font-size:14px;font-weight:700;white-space:nowrap}'
        + '.amhot a em{font-style:normal;color:#c2410c;font-size:12px;font-weight:800}.amhot a i{width:22px;height:22px;border-radius:7px;color:#fff;font-style:normal;font-size:12px;display:flex;align-items:center;justify-content:center}</style>'
        + '<div class="h"><b class="t">🔥 ' + '요즘 많이 보는 AI</b><small>' + (isTask ? '이 일 AI 중 · 최근 7일 조회 순' : '최근 3일 AI만렙 방문자 조회 순') + '</small></div><ol>' + top.map(function (s, n) {
          var t = I[s], nm = String(t[0]).split(' (')[0].replace(/</g, '&lt;');
          return '<li><a href="/tool/' + s + '/"><em>' + (n + 1) + '</em><i style="background:' + t[6] + '">' + nm.charAt(0) + '</i>' + nm + '</a></li>';
        }).join('') + '</ol>';
      anchor.parentNode.insertBefore(box, anchor.nextSibling);
    }).catch(function () {});
  }
  // 검색창 바로 추천(해외 1등식): 치는 대로 할 일·AI가 아래에 떠요. ↑↓로 고르고 Enter, Esc로 닫기
  function suggest() {
    if (location.pathname.indexOf('/search/') === 0) return;
    var ins = [].slice.call(document.querySelectorAll('form[action="/search/"] input[name=q]'));
    if (!ins.length) return;
    var D = null, P = null, FR = { Y: ['f', '무료로 시작'], L: ['l', '무료 맛보기'], N: ['p', '유료'] };
    function load() {
      if (!P) P = fetch('/assets/suggest.json').then(function (r) { return r.json(); }).then(function (j) {
        j.t.forEach(function (t) { t.nn = nz(t[1]); t.hh = nz(t[6]); });
        j.k.forEach(function (k) { k.nn = nz(k[1]); k.hh = nz(k[3]); });
        j.sk = Object.keys(j.s).map(function (k) { return [nz(k), nz(j.s[k])]; });
        D = j; return j;
      }).catch(function () { P = null; });
      return P;
    }
    function nz(s) { return String(s).toLowerCase().replace(/\s+/g, ''); }
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function toks(q) {
      var free = false, out = [];
      q.toLowerCase().split(/\s+/).forEach(function (w) {
        if (!w) return;
        if (w === '무료' || w === '공짜' || w === 'free') { free = true; return; }
        if (w === 'ai' || w === '에이아이') return;
        var v = [w];
        D.sk.forEach(function (p) { if (p[0] && w.indexOf(p[0]) >= 0) { v.push(w.split(p[0]).join(p[1])); v.push(p[1]); } });
        out.push(v);
      });
      return { free: free, t: out };
    }
    function sc(n, h, tk) {
      var tot = 0;
      for (var i = 0; i < tk.length; i++) {
        var best = 0;
        tk[i].forEach(function (v) { if (!v) return; if (n.indexOf(v) === 0) best = Math.max(best, 100); else if (n.indexOf(v) >= 0) best = Math.max(best, 70); else if (h.indexOf(v) >= 0) best = Math.max(best, 30); });
        if (!best) return 0;
        tot += best;
      }
      return tot;
    }
    var st = document.createElement('style');
    st.textContent = '.amsg{position:absolute;left:0;right:0;top:calc(100% + 6px);z-index:60;background:#fff;border:1px solid #dfe1ee;border-radius:14px;box-shadow:0 14px 34px rgba(20,20,60,.18);padding:6px;text-align:left;max-height:70vh;overflow:auto;color:#1d1d2b;font-size:15px;box-sizing:border-box}'
      + '.amsg[hidden]{display:none}.amsg .sgh{font-size:12px;font-weight:800;color:#8a8aa0;margin:6px 8px 2px;letter-spacing:0;line-height:1.4}'
      + '.amsg a{display:flex;align-items:center;gap:9px;padding:8px 9px;border-radius:10px;color:#1d1d2b;text-decoration:none;line-height:1.3}'
      + '.amsg a.on,.amsg a:hover{background:#f1efff}.amsg .sge{width:26px;height:26px;border-radius:8px;display:flex;align-items:center;justify-content:center;flex:none;font-size:15px;background:#f3f4f8}'
      + '.amsg .sge.i{color:#fff;font-weight:800;font-size:13px}.amsg .sgn{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:700}'
      + '.amsg .sgc{flex:none;font-size:12px;color:#5b4cf0;font-weight:800}.amsg .sgb{flex:none;font-size:11.5px;border-radius:99px;padding:1px 7px;border:1px solid #e1e3ee;color:#555;font-weight:700;background:#fff}'
      + '.amsg .sgb.f{background:#e6f7ee;border-color:#b7e4c7;color:#127a3e}.amsg .sgb.l{background:#fff7e6;border-color:#f3d9a4;color:#8a5a00}'
      + '.amsg a.sga{justify-content:center;color:#4f3fe0;font-weight:700;border-top:1px solid #eef0f6;border-radius:0 0 10px 10px;margin-top:4px}';
    document.head.appendChild(st);
    ins.forEach(function (inp, ix) {
      var f = inp.form; if (!f || inp.dataset.amsg) return;
      inp.dataset.amsg = '1';
      if (getComputedStyle(f).position === 'static') f.style.position = 'relative';
      var box = document.createElement('div'); box.className = 'amsg'; box.id = 'amsg' + ix; box.hidden = true; box.setAttribute('role', 'listbox');
      if (f.classList.contains('amhs')) { box.style.left = 'auto'; box.style.width = '380px'; }
      f.appendChild(box);
      inp.setAttribute('autocomplete', 'off'); inp.setAttribute('role', 'combobox'); inp.setAttribute('aria-autocomplete', 'list');
      inp.setAttribute('aria-expanded', 'false'); inp.setAttribute('aria-controls', box.id);
      var cur = -1;
      function hide() { box.hidden = true; inp.setAttribute('aria-expanded', 'false'); inp.removeAttribute('aria-activedescendant'); cur = -1; }
      function render() {
        var q = inp.value.trim();
        if (!q || !D) { hide(); return; }
        var T = toks(q), ks = [], ts = [], h = '';
        if (T.t.length) {
          D.k.forEach(function (k) { var s = sc(k.nn, k.hh, T.t); if (s) ks.push([s + k[4] / 1000, k]); });
          D.t.forEach(function (t, i) { if (T.free && t[2] !== 'Y') return; var s = sc(t.nn, t.hh, T.t); if (s) ts.push([s - i / 10000, t]); });
        } else if (T.free) {
          D.t.forEach(function (t, i) { if (t[2] === 'Y') ts.push([1 - i / 10000, t]); });
        }
        ks.sort(function (a, b) { return b[0] - a[0]; }); ts.sort(function (a, b) { return b[0] - a[0]; });
        var nt = Math.max(1, T.t.length), bt = ts.length ? ts[0][0] : 0, bk = ks.length ? ks[0][0] : 0;
        if (bt >= 70 * nt) ks = ks.filter(function (x) { return x[0] >= 70 * nt; });
        ks = ks.slice(0, 4); ts = ts.slice(0, 6);
        var hk = ks.length ? '<div class="sgh">할 일로 찾기</div>' + ks.map(function (x) { var k = x[1];
          return '<a role="option" href="/task/' + k[0] + '/"><span class="sge">' + esc(k[2]) + '</span><span class="sgn">' + esc(k[1]) + '</span><span class="sgc">AI ' + k[4] + '개</span></a>'; }).join('') : '';
        var ht = ts.length ? '<div class="sgh">AI' + (T.free ? ' · 무료로 시작' : '') + '</div>' + ts.map(function (x) { var t = x[1], fr = FR[t[2]] || FR.L;
          return '<a role="option" href="/tool/' + t[0] + '/"><span class="sge i" style="background:' + t[5] + '">' + esc(t[1].charAt(0)) + '</span><span class="sgn">' + esc(t[1]) + '</span>'
            + (t[4] ? '<span class="sgb" title="국산">🇰🇷</span>' : '') + '<span class="sgb ' + fr[0] + '">' + fr[1] + '</span></a>'; }).join('') : '';
        h += bt > bk ? ht + hk : hk + ht;
        h += '<a role="option" class="sga" href="/search/?q=' + encodeURIComponent(q) + '">🔍 「' + esc(q) + '」 전체 검색' + (ks.length || ts.length ? '' : ' — 바로 맞는 게 없어요') + '</a>';
        box.innerHTML = h;
        [].forEach.call(box.querySelectorAll('a'), function (a, i) { a.id = box.id + '-' + i; });
        box.hidden = false; inp.setAttribute('aria-expanded', 'true'); cur = -1;
      }
      function go() { if (D) render(); else { var p = load(); if (p) p.then(render); } }
      inp.addEventListener('input', go);
      inp.addEventListener('focus', function () { load(); if (inp.value.trim()) go(); });
      inp.addEventListener('blur', function () { setTimeout(hide, 120); });
      box.addEventListener('mousedown', function (e) { e.preventDefault(); });
      inp.addEventListener('keydown', function (e) {
        if (box.hidden) return;
        var L = box.querySelectorAll('a');
        if (!L.length) return;
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
          e.preventDefault();
          cur = e.key === 'ArrowDown' ? (cur + 1) % L.length : (cur <= 0 ? L.length - 1 : cur - 1);
          [].forEach.call(L, function (a, i) { a.classList.toggle('on', i === cur); });
          inp.setAttribute('aria-activedescendant', L[cur].id);
          if (L[cur].scrollIntoView) L[cur].scrollIntoView({ block: 'nearest' });
        } else if (e.key === 'Enter' && cur >= 0 && L[cur]) { e.preventDefault(); location.href = L[cur].href; }
        else if (e.key === 'Escape') { hide(); }
      });
    });
  }
  // 비교함(해외 1등식 목록 기능): 목록 카드의 「⚖️ 비교 담기」로 2~3개를 담아 아래 막대에서 바로 나란히 비교
  function cmpTray() {
    if (location.pathname.indexOf('/compare/') === 0) return;
    var K = 'am_cmp';
    function g() { try { var a = JSON.parse(localStorage.getItem(K) || '[]'); return Array.isArray(a) ? a.filter(function (x) { return x && x.s; }).slice(0, 3) : []; } catch (e) { return []; } }
    function s(a) { try { localStorage.setItem(K, JSON.stringify(a.slice(0, 3))); } catch (e) {} }
    function esc(x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    var rows = [].slice.call(document.querySelectorAll('.tl2 > li')).filter(function (li) { return li.querySelector('[data-sv]') && li.querySelector('.nm'); });
    if (!rows.length && !g().length) return;
    var st = document.createElement('style');
    st.textContent = '.cmpb{display:inline-block;margin:6px 0 0 4px;border:1px solid #dfe1ee;background:#fff;border-radius:99px;padding:3px 10px;font-size:12.5px;font-weight:700;color:#4a4a63;cursor:pointer;font-family:inherit;vertical-align:middle;white-space:nowrap}.cmpb.on{background:#eef0ff;border-color:#5b4cf0;color:#4f3fe0}'
      + '#amcmp{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:55;width:min(560px,calc(100% - 20px));box-sizing:border-box;background:#1d1d2b;color:#fff;border-radius:16px;box-shadow:0 10px 30px rgba(10,10,40,.28);padding:10px 12px;display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:14px}'
      + '#amcmp[hidden]{display:none}#amcmp b{white-space:nowrap}#amcmp .cn{flex:1;min-width:0;display:flex;gap:5px;flex-wrap:wrap}#amcmp .cn span{background:rgba(255,255,255,.12);border-radius:99px;padding:3px 9px;font-size:12.5px;max-width:11em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
      + '#amcmp a.go{background:#5b4cf0;color:#fff;font-weight:800;border-radius:10px;padding:8px 12px;text-decoration:none;white-space:nowrap}#amcmp a.go.off{background:#4a4a63;pointer-events:none;opacity:.75}#amcmp button{background:none;border:0;color:#c9cbe6;font-size:12.5px;cursor:pointer;font-family:inherit;white-space:nowrap}';
    document.head.appendChild(st);
    var bar = document.createElement('div'); bar.id = 'amcmp'; bar.hidden = true; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', '비교함');
    document.body.appendChild(bar);
    rows.forEach(function (li) {
      if (li.querySelector('.cmpb')) return;
      var sv = li.querySelector('[data-sv]'), nm = li.querySelector('.nm');
      var b = document.createElement('button'); b.type = 'button'; b.className = 'cmpb'; b.dataset.cmp = sv.dataset.sv;
      b.dataset.n = (nm.textContent || '').split(' (')[0].trim();
      (li.querySelector('.bd') || nm.parentNode).appendChild(b);
    });
    function paint() {
      var a = g();
      rows.forEach(function (li) {
        var b = li.querySelector('.cmpb'); if (!b) return;
        var on = a.some(function (x) { return x.s === b.dataset.cmp; });
        b.classList.toggle('on', on); b.textContent = on ? '✓ 비교함에 담김' : '⚖️ 비교 담기'; b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      if (!a.length) { bar.hidden = true; document.body.style.paddingBottom = ''; return; }
      bar.hidden = false; document.body.style.paddingBottom = '96px';
      bar.innerHTML = '<b>⚖️ 비교함 ' + a.length + '/3</b><span class="cn">' + a.map(function (x) { return '<span>' + esc(x.n) + '</span>'; }).join('') + '</span>'
        + '<a class="go' + (a.length < 2 ? ' off' : '') + '" href="/compare/?a=' + a.map(function (x) { return encodeURIComponent(x.s); }).join(',') + '">' + (a.length < 2 ? '하나 더 담아 주세요' : '나란히 비교 →') + '</a>'
        + '<button type="button" data-cx="1">비우기</button>';
    }
    document.addEventListener('click', function (e) {
      var b = e.target.closest('.cmpb');
      if (b) {
        e.preventDefault();
        var a = g(), i = -1;
        a.forEach(function (x, j) { if (x.s === b.dataset.cmp) i = j; });
        if (i >= 0) a.splice(i, 1); else { if (a.length >= 3) a.shift(); a.push({ s: b.dataset.cmp, n: b.dataset.n }); }
        s(a); paint(); return;
      }
      if (e.target.closest('#amcmp [data-cx]')) { s([]); paint(); }
    });
    paint();
  }
  function init() {
    countView();
    recent();
    foryou();
    dice();
    hot();
    trend();
    viewCount();
    keepShort();
    sideNav();
    headSearch();
    suggest();
    since();
    shareBar();
    cmpTray();
    if (!document.querySelector('.tl2')) return;
    listFilter();
    var nav = document.querySelector('header .nav nav');
    if (nav && !document.getElementById('amfree')) {
      var st = document.createElement('style');
      st.textContent = '.amf{border:1px solid rgba(255,255,255,.35);border-radius:99px;padding:3px 10px;font-size:13px;background:transparent;color:#e3e6ff;cursor:pointer;margin:0 4px;white-space:nowrap;font-family:inherit}.amf.on{background:#e6f7ee;color:#127a3e;border-color:#9dd9b4;font-weight:700}';
      document.head.appendChild(st);
      var b = document.createElement('button'); b.type = 'button'; b.id = 'amfree'; b.className = 'amf'; b.title = '켜면 유료 AI를 목록에서 숨겨요';
      b.onclick = function () { setOn(!isOn()); apply(); };
      var s = nav.querySelector('a[href="/search/"]');
      if (s && s.nextSibling) nav.insertBefore(b, s.nextSibling); else nav.appendChild(b);
    }
    apply();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* 앱 안에서 연 페이지: 앱과 같은 위쪽 바 + 아래 탭바 */
(function(){try{if(location.pathname.indexOf('/app/')==0)return;var d=document.documentElement,on=d.classList.contains('amapp');
if(!on){var q=/[?&]src=app/.test(location.search),st=window.matchMedia&&matchMedia('(display-mode: standalone)').matches,ss=false;try{ss=sessionStorage.getItem('am_app')=='1'}catch(e){}if(q||st||ss){d.classList.add('amapp');on=true}}
if(!on)return;try{sessionStorage.setItem('am_app','1')}catch(e){}
var t=(document.title||'AI만렙').split(/\s[-|—·]\s|\s\|\s/)[0].replace(/^AI만렙\s*/,'')||'AI만렙';
var top=document.createElement('div');top.className='amtop';top.innerHTML='<button type="button" aria-label="뒤로"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button><b></b><a href="/app/" aria-label="앱 홈"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg></a>';
top.querySelector('b').textContent=t;top.querySelector('button').onclick=function(){var r=document.referrer;if(history.length>1&&r&&r.indexOf(location.origin)==0)history.back();else location.href='/app/'};
var T=[['home','홈','<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" fill="currentColor"/>'],['pro','따라하기','<path d="M12 3l2.6 5.6 6 .8-4.4 4.2 1.1 6-5.3-2.9-5.3 2.9 1.1-6L3.4 9.4l6-.8z" fill="currentColor"/>'],['box','내 AI','<path d="M12 3a9 9 0 1 0 9 9h-9z" fill="currentColor"/><path d="M14 2.2V10h7.8A8 8 0 0 0 14 2.2z" fill="currentColor"/>'],['com','채팅','<path d="M4 5h11a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z" fill="currentColor"/>'],['news','AI 뉴스','<rect x="4" y="3" width="16" height="18" rx="3" fill="currentColor"/><path d="M8 9h8M8 13h8M8 17h5" stroke="#1b1f2b" stroke-width="2"/>'],['more','더보기','<path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>']];
var tab=document.createElement('nav');tab.className='amtab';tab.setAttribute('aria-label','앱 메뉴');tab.innerHTML=T.map(function(x){return'<a href="/app/?v='+x[0]+'"><svg viewBox="0 0 24 24">'+x[2]+'</svg>'+x[1]+'</a>'}).join('');
function put(){document.body.appendChild(top);document.body.appendChild(tab);var m=document.querySelector('meta[name="theme-color"]');if(m)m.setAttribute('content','#10131b')}
if(document.body)put();else document.addEventListener('DOMContentLoaded',put)}catch(e){}})();

/* 앱 안에서 연 페이지: 밝은 바탕·어두운 글씨가 남은 칸을 찾아 어둡게 (글씨 안 보이는 곳 없게) */
(function(){if(!document.documentElement.classList.contains('amapp')&&!(function(){try{return location.pathname.indexOf('/app/')!=0&&(/[?&]src=app/.test(location.search)||matchMedia('(display-mode: standalone)').matches||sessionStorage.getItem('am_app')=='1')}catch(e){return false}})())return;
function rgb(c){var m=String(c).match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);if(!m)return null;return{r:+m[1],g:+m[2],b:+m[3],a:m[4]===undefined?1:+m[4]}}
function L(o){return(.2126*o.r+.7152*o.g+.0722*o.b)/255}function S(o){return Math.max(o.r,o.g,o.b)-Math.min(o.r,o.g,o.b)}
var SKIP={IMG:1,SVG:1,PATH:1,VIDEO:1,CANVAS:1,IFRAME:1,INS:1,SCRIPT:1,STYLE:1,NOSCRIPT:1,BR:1,svg:1,path:1,circle:1,rect:1,g:1,line:1,polyline:1,text:1};
function fix(root){var r0=root||document.body,all=[r0].concat(Array.prototype.slice.call(r0.getElementsByTagName('*')));for(var i=0;i<all.length;i++){var e=all[i];if(!e||e.nodeType!=1)continue;if(SKIP[e.tagName]||e.__amf)continue;if(e.closest&&e.closest('.amtop,.amtab,.amkeep'))continue;e.__amf=1;var cs=getComputedStyle(e);for(var pass=0;pass<2;pass++){var bg=rgb(cs.backgroundColor);
if(bg&&bg.a>=.35&&L(bg)>.78){e.style.setProperty('background-color',S(bg)>18?'rgba('+bg.r+','+bg.g+','+bg.b+',.10)':'#1b1f2b','important')}
var bi=cs.backgroundImage;if(bi&&bi.indexOf('gradient')>=0){var cols=bi.match(/rgba?\([^)]*\)/g)||[],lt=cols.filter(function(c){var o=rgb(c);return o&&o.a>.3&&L(o)>.8}).length;if(lt&&lt>=cols.length/2){e.style.setProperty('background-image','none','important');e.style.setProperty('background-color','#1b1f2b','important')}}
var t=rgb(cs.color);if(t&&L(t)<.5){if(S(t)>40){var k=.55;e.style.setProperty('color','rgb('+Math.round(t.r+(255-t.r)*k)+','+Math.round(t.g+(255-t.g)*k)+','+Math.round(t.b+(255-t.b)*k)+')','important')}else e.style.setProperty('color','#e7e9ee','important')}
var bd=rgb(cs.borderTopColor);if(bd&&parseFloat(cs.borderTopWidth)>0&&L(bd)>.75&&S(bd)<30)e.style.setProperty('border-color','rgba(255,255,255,.10)','important')}}}
function clr(e){e.__amf=0;var c=e.getElementsByTagName('*');if(c.length<400)for(var j=0;j<c.length;j++)c[j].__amf=0}function run(){fix();document.documentElement.classList.add('amok');if(window.MutationObserver){new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var m=ms[i];if(m.type=='childList'){for(var j=0;j<m.addedNodes.length;j++){var n=m.addedNodes[j];if(n.nodeType==1)fix(n)}}else if(m.target&&m.target.nodeType==1&&!(m.target.closest&&m.target.closest('.amtop,.amtab'))){clr(m.target);fix(m.target)}}}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['class','open','aria-expanded','aria-selected','aria-pressed']})}}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',run);else run()})();

/* 나란히 비교 칸 수(--n) 맞추기 */
(function(){function fx(){var t=document.getElementById('ct');if(!t)return;var r=t.querySelector('tr:nth-child(2)')||t.querySelector('tr');if(!r)return;var n=r.querySelectorAll('td').length||3;t.style.setProperty('--n',n)}function go(){var t=document.getElementById('ct');if(!t)return;fx();if(window.MutationObserver)new MutationObserver(fx).observe(t,{childList:true,subtree:true})}if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go()})();

/* 12/9 회장님: 서비스 이용은 로그인 필수(구글 로그인) + 로그인 뒤 알림 받을지 묻기 */
(function(){try{if(window.__amlg)return;window.__amlg=1;var P=location.pathname;
if(/^\/(privacy|terms|about|contact|go|account-delete|ads\.txt|robots|sitemap)/.test(P)||/^\/404/.test(P))return;
var C={apiKey:"AIzaSyCMKWVGmU4JDZ55aJ0ZAQmSihq6ZtZG9Gw",authDomain:"tuzaworld-f5ebf.firebaseapp.com",projectId:"tuzaworld-f5ebf",appId:"1:813245243832:web:2a6054b1af922d847e6f4d"},B="https://www.gstatic.com/firebasejs/13.4.0/";
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){return null}}
var st=document.createElement("style");st.textContent="#amlg{position:fixed;inset:0;z-index:2147483000;background:#10131b;color:#eef0f4;display:flex;align-items:center;justify-content:center;padding:24px;font-family:inherit}#amlg .bx{width:100%;max-width:380px;text-align:center}#amlg .lg{width:76px;height:76px;margin:0 auto 18px;border-radius:22px;background:linear-gradient(140deg,#ffd98a,#ff8a2b);display:flex;align-items:center;justify-content:center;font-size:38px}#amlg h2{font-size:27px;margin:0 0 10px;letter-spacing:-.03em;color:#fff}#amlg p{font-size:16.5px;line-height:1.55;color:#a7aebc;margin:0 0 26px}#amlg button{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;font-size:18px;font-weight:800;padding:17px;border-radius:16px;border:0;cursor:pointer;font-family:inherit}#amlg .g{background:#fff!important;color:#1f1f1f!important}#amlg .y{background:linear-gradient(140deg,#ffd98a,#ff8a2b)!important;color:#1a1408!important}#amlg .n{background:transparent!important;color:#a7aebc!important;font-weight:700;margin-top:8px}#amlg small{display:block;margin-top:18px;font-size:13px;color:#7d8594;line-height:1.5}#amlg small a{color:#ffb547}#amlg .er{color:#ff8a8a;font-size:14px;margin-top:12px;min-height:1em}html.amlgon,html.amlgon body{overflow:hidden!important}#amlg .bx{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important}#amlg h2{color:#fff!important}#amlg p{color:#a7aebc!important}";document.head.appendChild(st);
var ov=null;function show(html){if(!ov){ov=document.createElement("div");ov.id="amlg";ov.className="amkeep";(document.body||document.documentElement).appendChild(ov)}ov.innerHTML='<div class="bx">'+html+'</div>';document.documentElement.classList.add("amlgon")}
function hide(){if(ov){ov.remove();ov=null}document.documentElement.classList.remove("amlgon");if(ls("am_login")&&typeof fin=="function")fin()}
var G='<svg width="22" height="22" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3 0 5.8 1.1 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3 0 5.8 1.1 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>';
function gate(){show('<button type="button" id="amlgx" aria-label="닫기" style="position:absolute;top:calc(env(safe-area-inset-top) + 12px);right:14px;width:auto;padding:8px 12px;background:transparent!important;color:#a7aebc!important;font-size:26px">✕</button><div class="lg">💬</div><h2>로그인하고 채팅하기</h2><p>커뮤니티 채팅은 로그인한 분만 쓸 수 있어요.<br>보기와 다른 기능은 로그인 없이 다 돼요.</p><button class="g" type="button" id="amlgg">'+G+'구글로 시작하기</button><div class="er" id="amlge"></div><button class="n" type="button" id="amlgm" style="font-size:14px;padding:10px">✉️ 이메일로 로그인 (테스트 · 심사용)</button><div id="amlgf" hidden style="margin-top:8px"><input id="amlgu" type="email" autocomplete="username" placeholder="이메일" style="width:100%;box-sizing:border-box;font-size:16px;padding:13px;border-radius:12px;border:1px solid rgba(255,255,255,.15);background:#1b1f2b;color:#fff;margin-bottom:8px"><input id="amlgp" type="password" autocomplete="current-password" placeholder="비밀번호" style="width:100%;box-sizing:border-box;font-size:16px;padding:13px;border-radius:12px;border:1px solid rgba(255,255,255,.15);background:#1b1f2b;color:#fff;margin-bottom:8px"><button class="y" type="button" id="amlgs">로그인</button></div><small>로그인하면 <a href="/privacy/">개인정보처리방침</a>에 동의하게 돼요.<br>이름과 로그인 정보만 쓰고, 글을 대신 올리지 않아요.</small>');document.getElementById("amlgg").onclick=login;document.getElementById("amlgx").onclick=function(e){e.stopPropagation();PEND=null;CLX=Date.now();hide()};document.getElementById("amlgm").onclick=function(){var f=document.getElementById("amlgf");f.hidden=!f.hidden};document.getElementById("amlgs").onclick=elogin}
function elogin(){var u=(document.getElementById("amlgu").value||"").trim(),pw=document.getElementById("amlgp").value||"",er=document.getElementById("amlge"),b=document.getElementById("amlgs");if(!u||!pw){er.textContent="이메일과 비밀번호를 넣어 주세요";return}b.disabled=true;fb().then(function(F){return F.U.signInWithEmailAndPassword(F.auth,u,pw)}).then(function(r){done(r.user)}).catch(function(){b.disabled=false;er.textContent="이메일 또는 비밀번호가 맞지 않아요"})}
function ask(){if(ls("am_ntf_ask")||!("Notification" in window)){hide();return}if(Notification.permission!="default"){ls("am_ntf_ask",Notification.permission);hide();return}
show('<div class="lg">🔔</div><h2>알림 받을까요?</h2><p>새로 나온 AI, 곧 끝나는 혜택,<br>내 AI 결제일을 알려 드려요.</p><button class="y" type="button" id="amny">알림 받기</button><button class="n" type="button" id="amnn">나중에</button>');
document.getElementById("amny").onclick=function(){try{Notification.requestPermission().then(function(r){ls("am_ntf_ask",r);hide()},function(){ls("am_ntf_ask","x");hide()})}catch(e){ls("am_ntf_ask","x");hide()}};document.getElementById("amnn").onclick=function(){ls("am_ntf_ask","later");hide()}}
var FA=null;function fb(){if(FA)return FA;FA=Promise.all([import(B+"firebase-app.js"),import(B+"firebase-auth.js")]).then(function(m){var A=m[0],U=m[1];var app=A.getApps().filter(function(a){return a.name=="amlg"})[0]||A.initializeApp(C,"amlg");return{U:U,auth:U.getAuth(app)}});return FA}
var PEND=null;function fin(){var f=PEND;PEND=null;if(f)setTimeout(f,50)}function done(u){ls("am_login",JSON.stringify({u:u.uid,n:u.displayName||"",t:Date.now()}));ask()}
function login(){var b=document.getElementById("amlgg"),er=document.getElementById("amlge");if(b){b.disabled=true;b.style.opacity=".6"}
fb().then(function(F){var pv=new F.U.GoogleAuthProvider();pv.setCustomParameters({prompt:"select_account"});return F.U.signInWithPopup(F.auth,pv).then(function(r){done(r.user)},function(e){if(e&&/popup-blocked|operation-not-supported|web-storage/.test(e.code||""))return F.U.signInWithRedirect(F.auth,pv);throw e})}).catch(function(e){if(b){b.disabled=false;b.style.opacity=""}if(er)er.textContent=(e&&/popup-closed|cancelled/.test(e.code||""))?"로그인 창이 닫혔어요. 다시 눌러 주세요.":"로그인이 안 됐어요. 잠시 뒤 다시 눌러 주세요."})}
window.AMLOGOUT=function(){fb().then(function(F){return F.U.signOut(F.auth)}).finally(function(){ls("am_login",null);location.reload()})};
var CLX=0;window.AMNEEDLOGIN=function(cb){if(ls("am_login"))return true;if(Date.now()-CLX<800)return false;PEND=cb||null;gate();return false};
fb().then(function(F){F.U.getRedirectResult(F.auth).then(function(r){if(r&&r.user)done(r.user)}).catch(function(){});F.U.onAuthStateChanged(F.auth,function(u){if(u){if(!ls("am_login")){done(u)}}else if(ls("am_login")){ls("am_login",null)}})}).catch(function(){})
}catch(e){}})();

/* 채팅 보내기는 로그인한 사람만 (사이트 채팅방 .amrf) */
(function(){function need(e){if(!window.AMNEEDLOGIN)return;try{if(localStorage.getItem("am_login"))return}catch(x){}var f=e.target.closest&&e.target.closest(".amrf");if(!f)return;if(e.type=="keydown"&&e.key!="Enter")return;if(e.type=="focusin"){e.target.blur()}e.preventDefault();e.stopPropagation();AMNEEDLOGIN(function(){var i=f.querySelector("input");if(i)i.focus()})}
document.addEventListener("click",need,true);document.addEventListener("keydown",need,true)})();
