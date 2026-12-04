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
  function init() {
    headSearch();
    if (!document.querySelector('.tl2')) return;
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
