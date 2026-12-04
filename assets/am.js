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
    var lists = [].slice.call(document.querySelectorAll('.tl2')).filter(function (u) { return u.querySelectorAll(':scope > li').length >= 8; });
    if (!lists.length || document.getElementById('amlf')) return;
    var st = document.createElement('style');
    st.textContent = '#amlf{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}#amlf button{border:1px solid #dfe1ee;background:#fff;border-radius:99px;padding:6px 12px;font-size:13.5px;cursor:pointer;font-family:inherit;color:#333}#amlf button.on{background:#5b4cf0;border-color:#5b4cf0;color:#fff;font-weight:700}#amlf small{align-self:center;color:#777;margin-left:4px}#amsort{margin-left:auto;border:1px solid #dfe1ee;border-radius:99px;padding:6px 10px;font-size:13.5px;background:#fff;font-family:inherit;color:#333}';
    document.head.appendChild(st);
    var bar = document.createElement('div'); bar.id = 'amlf'; bar.setAttribute('role', 'group'); bar.setAttribute('aria-label', '목록 거르기');
    var F = [['all', '전체'], ['free', '💚 무료로 시작'], ['ko', '🇰🇷 한국어 잘 됨'], ['price', '💰 요금 확인됨']];
    var cur = 'all';
    F.forEach(function (f) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = f[1]; b.dataset.f = f[0]; if (f[0] === 'all') b.className = 'on';
      b.onclick = function () { cur = f[0]; [].forEach.call(bar.querySelectorAll('button'), function (x) { x.className = x.dataset.f === cur ? 'on' : ''; }); run(); };
      bar.appendChild(b);
    });
    var cnt = document.createElement('small'); bar.appendChild(cnt);
    var hasD = lists.some(function (u) { return u.querySelector(':scope > li[data-d]'); });
    if (hasD && location.pathname !== '/new/') {
      var sel = document.createElement('select'); sel.id = 'amsort'; sel.setAttribute('aria-label', '정렬');
      [['', '↕ 추천순'], ['new', '🆕 최근 추가순'], ['abc', '가나다순']].forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op); });
      lists.forEach(function (u) { [].forEach.call(u.querySelectorAll(':scope > li'), function (li, i) { li.dataset.o = i; }); });
      sel.onchange = function () {
        var m = sel.value;
        lists.forEach(function (u) {
          var a = [].slice.call(u.querySelectorAll(':scope > li'));
          a.sort(function (x, y) {
            if (m === 'new') return (y.dataset.d || '').localeCompare(x.dataset.d || '') || (x.dataset.o - y.dataset.o);
            if (m === 'abc') { var p = x.querySelector('.nm'), q = y.querySelector('.nm'); return (p ? p.textContent : '').localeCompare(q ? q.textContent : '', 'ko'); }
            return x.dataset.o - y.dataset.o;
          });
          a.forEach(function (li) { u.appendChild(li); });
        });
      };
      bar.appendChild(sel);
    }
    lists[0].parentNode.insertBefore(bar, lists[0]);
    function ok(li) {
      if (cur === 'free') return !!li.querySelector('.bg.f');
      if (cur === 'ko') return li.textContent.indexOf('한국어 잘 됨') >= 0;
      if (cur === 'price') return li.textContent.indexOf('💰') >= 0;
      return true;
    }
    function run() {
      var n = 0, freeOn = isOn();
      lists.forEach(function (u) { [].forEach.call(u.querySelectorAll(':scope > li'), function (li) {
        var show = ok(li) && !(freeOn && li.querySelector('.bg.p'));
        li.style.display = show ? '' : 'none'; if (show) n++; }); });
      cnt.textContent = cur === 'all' ? '' : n + '개';
    }
    window.__amlfRun = run;
  }
  // 넓은 PC 화면: 왼쪽 고정 메뉴
  function sideNav() {
    if (document.getElementById('amside')) return;
    var L = [['/', '🏠', '홈'], ['/search/', '🔍', '검색'], ['/tasks/', '✅', '할 일로 찾기'], ['/new/', '🆕', '새로 나온 AI'], ['/rank/', '🏆', '순위'],
             ['/deals/', '🎁', '혜택'], ['/mini-tools/', '🧰', '미니 도구'], ['/companies/', '🏢', '회사별'], ['/countries/', '🌍', '나라별'], ['/lists/', '📚', '모음집'],
             ['/prompts/', '📎', '프롬프트'], ['/news/', '📰', '뉴스'], ['/events/', '📅', '행사'], ['/newsletter/', '📮', '뉴스레터'], ['/submit/', '➕', 'AI 등록'],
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
  function init() {
    countView();
    recent();
    keepShort();
    sideNav();
    headSearch();
    since();
    shareBar();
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
