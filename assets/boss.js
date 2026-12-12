// 사장님 AI (/boss/) — 업종 상관없이 리뷰 답글·홍보 글·공지·문의 답장·장부·가격 계산을 버튼 한 번에
(function () {
  'use strict';
  var AIURL = 'https://aimanleb-ai.rnrwndgur124.workers.dev/';
  var K = 'am_boss', KL = 'am_boss_ledger';
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function E(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function won(n) { n = Math.round(Number(n) || 0); return n.toLocaleString('ko-KR') + '원'; }
  function num(v) { return Number(String(v || '').replace(/[^\d.-]/g, '')) || 0; }
  function ev(n) { try { fetch(AIURL, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ev: 'boss:' + n }), keepalive: true }).catch(function () {}); } catch (e) {} }

  // 업종: [이름, 파는 것 부르는 말, 홍보 거리, 자주 오는 문의]
  var BIZ = {
    food: ['음식점', '메뉴', ['신메뉴', '오늘의 추천', '점심 특선', '단체 예약', '포장 할인'], ['예약', '포장', '주차', '단체석', '매운 정도']],
    cafe: ['카페·디저트', '메뉴', ['신메뉴', '시즌 음료', '디저트 입고', '쿠폰 이벤트', '케이크 예약'], ['케이크 예약', '콘센트·와이파이', '주차', '단체 주문', '영업시간']],
    bar: ['술집·포차', '메뉴', ['신메뉴', '오늘의 안주', '단체 예약', '경기 단체 관람', '해피아워'], ['예약', '단체석', '콜키지', '영업시간', '주차']],
    hair: ['미용실', '시술', ['이달의 시술', '신규 고객 할인', '디자이너 소개', '예약 빈자리', '시즌 스타일'], ['예약 가능 시간', '가격', '시술 시간', '주차', '예약 변경']],
    nail: ['네일·속눈썹·피부관리', '시술', ['이달의 디자인', '신규 고객 할인', '예약 빈자리', '시즌 이벤트', '재방문 쿠폰'], ['예약 가능 시간', '가격', '소요 시간', '제거 비용', '예약 변경']],
    gym: ['헬스·필라테스·요가', '수업', ['신규 회원 모집', '체험 수업', '새 강좌 개설', '회원 이벤트', '휴관 안내'], ['가격', '체험 수업', '시간표', '샤워 시설', '환불 규정']],
    academy: ['학원·과외·공부방', '수업', ['신규 반 모집', '방학 특강', '설명회', '상담 안내', '수강 후기 이벤트'], ['수강료', '시간표', '레벨 테스트', '차량 운행', '환불 규정']],
    shop: ['옷·잡화 가게', '상품', ['신상 입고', '시즌 세일', '재입고', '사이즈 안내', '선물 포장'], ['재고', '교환·환불', '사이즈', '택배 발송', '영업시간']],
    mart: ['마트·편의점·정육·반찬', '상품', ['오늘 들어온 상품', '할인 행사', '배달 안내', '명절 선물세트', '반찬 신메뉴'], ['배달', '재고', '예약 주문', '영업시간', '주차']],
    flower: ['꽃집·선물가게', '상품', ['시즌 꽃', '기념일 예약', '졸업·입학 꽃다발', '화분 입고', '당일 배송'], ['당일 배송', '가격', '예약', '리본 문구', '픽업 시간']],
    bakery: ['빵집·떡집', '메뉴', ['오늘 나온 빵', '신메뉴', '예약 케이크·떡', '마감 할인', '명절 선물'], ['예약', '나오는 시간', '단체 주문', '보관법', '영업시간']],
    pet: ['반려동물 미용·용품', '서비스', ['미용 예약 빈자리', '신규 고객 할인', '용품 입고', '목욕 이벤트', '호텔 예약'], ['예약 가능 시간', '가격', '소요 시간', '픽업', '입질·예민한 아이']],
    stay: ['펜션·숙박', '객실', ['주말 빈방', '시즌 할인', '연박 할인', '바비큐 안내', '새 시설'], ['빈방', '입·퇴실 시간', '바비큐', '반려동물 동반', '환불 규정']],
    repair: ['수리·인테리어·청소', '서비스', ['이달 할인', '시공 사례', '견적 문의 환영', '시즌 점검', '빠른 출장'], ['견적', '방문 가능 날짜', 'AS 기간', '작업 시간', '결제 방법']],
    laundry: ['세탁·수선', '서비스', ['계절 세탁', '운동화 세탁', '수선 안내', '빠른 세탁', '단골 할인'], ['맡긴 옷 찾는 날', '가격', '얼룩 제거', '수선 기간', '영업시간']],
    studio: ['사진관·스튜디오', '촬영', ['증명사진', '가족사진 이벤트', '프로필 촬영', '예약 빈자리', '시즌 촬영'], ['예약', '가격', '보정', '촬영 시간', '파일 받는 날']],
    etc: ['기타 가게', '상품·서비스', ['새 소식', '할인 행사', '이벤트', '예약 안내', '감사 인사'], ['가격', '예약', '영업시간', '위치·주차', '교환·환불']]
  };
  var TONE = { friendly: '친근하고 따뜻한 말투(존댓말)', polite: '정중하고 깔끔한 말투', fun: '밝고 유쾌한 말투(존댓말, 이모지 1~2개까지)' };

  var P = load(K, null);
  function biz() { return BIZ[(P && P.biz) || 'etc'] || BIZ.etc; }
  function prof() {
    var b = biz();
    return '가게 정보: 이름 「' + (P.name || '우리 가게') + '」, 업종 ' + b[0] + (P.area ? ', 지역 ' + P.area : '') + (P.items ? ', 대표 ' + b[1] + ' ' + P.items : '') + '. 말투: ' + TONE[P.tone || 'friendly'] + '.' + (P.sign ? ' 끝인사 서명: ' + P.sign + '.' : '');
  }
  var RULE = '\n규칙: 서로 다른 버전 3개만 써. 각 버전은 줄 맨 앞에 "1)", "2)", "3)"를 붙이고 버전 사이에 빈 줄. 설명·제목·추천 문장은 쓰지 마. 내가 말하지 않은 할인·가격·날짜·효과는 지어내지 마(필요하면 [가격]처럼 빈칸). 과장·최고·1등 같은 표현 금지. 손님 이름·개인정보는 쓰지 마.';

  // ── 가게 정보 ──
  function renderProfile() {
    var box = $('#bsP');
    var opts = Object.keys(BIZ).map(function (k) { return '<option value="' + k + '"' + (P && P.biz === k ? ' selected' : '') + '>' + BIZ[k][0] + '</option>'; }).join('');
    var p = P || {};
    box.innerHTML = '<h2 class="bs-h">' + (P ? '🏪 ' + E(P.name) + ' <button type="button" class="bs-lk" id="bsEdit">가게 정보 고치기</button>' : '🏪 먼저 가게를 알려 주세요 <small>(한 번만, 이 기기에만 저장)</small>') + '</h2>'
      + '<form id="bsF" class="bs-form"' + (P ? ' hidden' : '') + '>'
      + '<label>가게 이름<input name="name" required maxlength="30" value="' + E(p.name || '') + '" placeholder="예: 전주 할매국밥"></label>'
      + '<label>업종<select name="biz">' + opts + '</select></label>'
      + '<label>동네 <small>(선택)</small><input name="area" maxlength="20" value="' + E(p.area || '') + '" placeholder="예: 서신동"></label>'
      + '<label>대표 메뉴·상품·서비스 <small>(선택)</small><input name="items" maxlength="60" value="' + E(p.items || '') + '" placeholder="예: 순대국밥, 수육"></label>'
      + '<label>말투<select name="tone"><option value="friendly">친근하고 따뜻하게</option><option value="polite"' + (p.tone === 'polite' ? ' selected' : '') + '>정중하고 깔끔하게</option><option value="fun"' + (p.tone === 'fun' ? ' selected' : '') + '>밝고 유쾌하게</option></select></label>'
      + '<label>끝인사 서명 <small>(선택)</small><input name="sign" maxlength="20" value="' + E(p.sign || '') + '" placeholder="예: 사장 드림"></label>'
      + '<button class="bs-go" type="submit">저장하고 시작하기</button></form>';
    $('#bsF').onsubmit = function (e) {
      e.preventDefault();
      var f = e.target, n = {};
      ['name', 'biz', 'area', 'items', 'tone', 'sign'].forEach(function (k) { n[k] = (f[k].value || '').trim(); });
      if (!n.name) return;
      var first = !P; P = n; save(K, P); renderProfile(); renderTools(); if (first) ev('start:' + n.biz);
      $('#bsT').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    var ed = $('#bsEdit'); if (ed) ed.onclick = function () { $('#bsF').hidden = !$('#bsF').hidden; };
  }

  // ── 도구 ──
  var TOOLS = [
    ['review', '⭐', '리뷰 답글', '리뷰 붙여 넣으면 답글 3개'],
    ['promo', '📣', '홍보 글', '당근·인스타·카톡·문자용'],
    ['notice', '📌', '공지 만들기', '휴무·가격·시간 변경'],
    ['reply', '💬', '손님 문의 답장', '예약·가격 문의에 답'],
    ['ledger', '📒', '오늘 장부', '매출·비용 넣으면 남은 돈'],
    ['price', '🧮', '가격·마진 계산', '원가·수수료 빼고 얼마 남나']
  ];
  var cur = 'review';
  function renderTools() {
    var t = $('#bsT');
    if (!P) { t.innerHTML = ''; return; }
    t.innerHTML = '<div class="bs-tiles">' + TOOLS.map(function (x) {
      return '<button type="button" class="bs-tile' + (x[0] === cur ? ' on' : '') + '" data-t="' + x[0] + '"><span class="i">' + x[1] + '</span><b>' + x[2] + '</b><small>' + x[3] + '</small></button>';
    }).join('') + '</div><div id="bsW" class="bs-work"></div>';
    $$('.bs-tile', t).forEach(function (b) { b.onclick = function () { cur = b.getAttribute('data-t'); renderTools(); $('#bsW').scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }; });
    ({ review: wReview, promo: wPromo, notice: wNotice, reply: wReply, ledger: wLedger, price: wPrice })[cur]();
  }
  function chips(name, list, sel) {
    return '<div class="bs-chips" data-n="' + name + '">' + list.map(function (c) { return '<button type="button" class="bs-chip' + (c === sel ? ' on' : '') + '" data-v="' + E(c) + '">' + E(c) + '</button>'; }).join('') + '</div>';
  }
  function bindChips(w) {
    $$('.bs-chips', w).forEach(function (g) {
      $$('.bs-chip', g).forEach(function (b) { b.onclick = function () { $$('.bs-chip', g).forEach(function (x) { x.classList.remove('on'); }); b.classList.add('on'); }; });
    });
  }
  function pick(w, n) { var b = $('.bs-chips[data-n="' + n + '"] .bs-chip.on', w); return b ? b.getAttribute('data-v') : ''; }

  function wReview() {
    var w = $('#bsW');
    w.innerHTML = '<h3>⭐ 리뷰 답글</h3><label class="bs-lab">손님 리뷰를 붙여 넣으세요</label><textarea id="bsIn" rows="4" maxlength="800" placeholder="예: 국물이 진하고 양도 많아요! 다만 주차가 조금 불편했어요."></textarea>'
      + '<label class="bs-lab">별점</label>' + chips('star', ['자동', '5점', '4점', '3점', '2점', '1점'], '자동')
      + '<label class="bs-lab">어디 리뷰예요?</label>' + chips('pf', ['네이버', '배민', '쿠팡이츠', '요기요', '카카오맵', '구글', '당근'], '네이버')
      + '<button type="button" class="bs-go" id="bsRun">✨ 답글 3개 만들기</button><div id="bsOut"></div>';
    bindChips(w);
    $('#bsRun').onclick = function () {
      var r = $('#bsIn').value.trim(); if (!r) { $('#bsIn').focus(); return; }
      var st = pick(w, 'star');
      ask('review', prof() + '\n' + pick(w, 'pf') + '에 올라온 손님 리뷰' + (st !== '자동' ? '(별점 ' + st + ')' : '') + '에 사장님 답글을 써 줘.\n리뷰: """' + r + '"""\n답글은 2~4문장. 리뷰에 나온 내용을 한 가지 꼭 짚고, 불만이 있으면 변명하지 말고 사과 + 고칠 점을 구체적으로, 마지막 문장은 다음 방문을 부드럽게 권해.' + RULE);
    };
  }
  function wPromo() {
    var w = $('#bsW'), b = biz();
    w.innerHTML = '<h3>📣 홍보 글</h3><label class="bs-lab">어디에 올려요?</label>' + chips('ch', ['당근 소식', '인스타그램', '카카오톡 채널', '네이버 플레이스 소식', '문자(단골)'], '당근 소식')
      + '<label class="bs-lab">무엇을 알려요?</label>' + chips('what', b[2], b[2][0])
      + '<label class="bs-lab">자세한 내용 한 줄 <small>(가격·날짜는 여기 적은 것만 들어가요)</small></label><input id="bsIn" maxlength="120" placeholder="예: 굴국밥 새로 나왔어요, 11,000원, 12월 한정">'
      + '<button type="button" class="bs-go" id="bsRun">✨ 홍보 글 3개 만들기</button><div id="bsOut"></div>';
    bindChips(w);
    $('#bsRun').onclick = function () {
      var ch = pick(w, 'ch'), d = $('#bsIn').value.trim();
      var how = { '당근 소식': '동네 이웃에게 말하듯 4~6문장, 동네 이름 자연스럽게 한 번', '인스타그램': '첫 줄은 눈에 띄는 한 문장, 본문 3~5줄, 마지막 줄에 해시태그 6~8개', '카카오톡 채널': '3~5문장, 맨 끝에 예약·문의 안내 한 줄', '네이버 플레이스 소식': '제목 한 줄 + 본문 3~5문장', '문자(단골)': '90자 안팎 짧게. 반드시 맨 앞에 "(광고)"와 가게 이름, 맨 끝에 "무료수신거부 080-000-0000" 자리를 넣어(번호는 빈칸 그대로)' }[ch];
      ask('promo', prof() + '\n' + ch + '에 올릴 홍보 글을 써 줘. 알릴 것: ' + pick(w, 'what') + (d ? ' — ' + d : '') + '.\n형식: ' + how + '.' + RULE);
    };
  }
  function wNotice() {
    var w = $('#bsW');
    w.innerHTML = '<h3>📌 공지 만들기</h3><label class="bs-lab">무슨 공지예요?</label>' + chips('k', ['정기 휴무', '임시 휴무', '가격 인상', '영업시간 변경', '재료·재고 소진', '이전·리뉴얼', '신규 ' + biz()[1]], '임시 휴무')
      + '<label class="bs-lab">날짜·내용 <small>(적은 것만 들어가요)</small></label><input id="bsIn" maxlength="120" placeholder="예: 12월 24~25일 휴무, 26일부터 정상 영업">'
      + '<button type="button" class="bs-go" id="bsRun">✨ 공지 3개 만들기</button><div id="bsOut"></div>';
    bindChips(w);
    $('#bsRun').onclick = function () {
      var k = pick(w, 'k'), d = $('#bsIn').value.trim();
      ask('notice', prof() + '\n손님에게 보여 줄 「' + k + '」 공지를 써 줘.' + (d ? ' 내용: ' + d + '.' : ' 날짜는 [날짜] 빈칸으로.') + ' 가게 문·플레이스·단톡방에 그대로 붙일 수 있게 3~5줄. 가격 인상이면 이유를 솔직하고 짧게, 미안함과 고마움을 함께.' + RULE);
    };
  }
  function wReply() {
    var w = $('#bsW');
    w.innerHTML = '<h3>💬 손님 문의 답장</h3><label class="bs-lab">손님이 보낸 말을 붙여 넣으세요 <small>(없으면 아래 주제만 골라도 돼요)</small></label><textarea id="bsIn" rows="3" maxlength="600" placeholder="예: 토요일 저녁 7시에 6명 예약 되나요?"></textarea>'
      + '<label class="bs-lab">주제</label>' + chips('k', biz()[3], biz()[3][0])
      + '<label class="bs-lab">답에 꼭 넣을 내용 <small>(선택)</small></label><input id="bsIn2" maxlength="120" placeholder="예: 7시는 꽉 차서 8시 가능, 주차 2대">'
      + '<button type="button" class="bs-go" id="bsRun">✨ 답장 3개 만들기</button><div id="bsOut"></div>';
    bindChips(w);
    $('#bsRun').onclick = function () {
      var q = $('#bsIn').value.trim(), a = $('#bsIn2').value.trim();
      ask('reply', prof() + '\n손님 문의(주제: ' + pick(w, 'k') + ')에 카톡·문자로 보낼 답장을 써 줘.' + (q ? '\n손님 말: """' + q + '"""' : '') + (a ? '\n꼭 넣을 내용: ' + a : '\n모르는 정보는 [시간], [가격]처럼 빈칸으로.') + '\n2~4문장, 바로 보낼 수 있게.' + RULE);
    };
  }

  // ── AI 호출 ──
  var last = null;
  function ask(kind, q) {
    last = { kind: kind, q: q };
    var o = $('#bsOut');
    o.innerHTML = '<div class="bs-wait"><span></span><span></span><span></span> 만드는 중이에요…</div>';
    ev(kind);
    fetch(AIURL, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ q: q, it: 'boss', ok: (function () { try { return localStorage.getItem('am_okey') || undefined; } catch (e) {} })() }) })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (x) {
        if (!x.ok || !x.d.text) { o.innerHTML = '<p class="bs-err">' + E((x.d && x.d.error) || '지금은 답을 만들지 못했어요. 잠시 뒤 다시 눌러 주세요.') + '</p>'; return; }
        show(x.d.text);
      })
      .catch(function () { o.innerHTML = '<p class="bs-err">인터넷 연결을 확인하고 다시 눌러 주세요.</p>'; });
  }
  function split(t) {
    t = String(t).replace(/\n\s*\**추천\**\s*[:：][^\n]*$/, '').replace(/\*\*/g, '').trim();
    var parts = t.split(/(?:^|\n)\s*(?:[1-3]\s*[)\.]|버전\s*[1-3]\s*[:：)]?)\s*/).map(function (s) { return s.trim(); }).filter(Boolean);
    if (parts.length < 2) parts = [t];
    return parts.slice(0, 3);
  }
  function show(text) {
    var o = $('#bsOut'), L = split(text);
    o.innerHTML = '<div class="bs-res">' + L.map(function (s, i) {
      return '<div class="bs-card"><span class="n">' + (i + 1) + '</span><p>' + E(s).replace(/\n/g, '<br>') + '</p><button type="button" class="bs-copy" data-i="' + i + '">📋 복사</button></div>';
    }).join('') + '</div><div class="bs-more"><span>다시 다듬기:</span>'
      + ['더 짧게', '더 정중하게', '더 친근하게', '다시 만들기'].map(function (m) { return '<button type="button" class="bs-chip" data-m="' + m + '">' + m + '</button>'; }).join('') + '</div>'
      + '<p class="bs-note">AI가 만든 글이에요. 가격·날짜·사실이 맞는지 한 번 보고 올려 주세요.</p>';
    $$('.bs-copy', o).forEach(function (b) {
      b.onclick = function () {
        var s = L[+b.getAttribute('data-i')];
        var done = function () { b.textContent = '✓ 복사됐어요'; ev('copy:' + last.kind); setTimeout(function () { b.textContent = '📋 복사'; }, 1800); };
        if (navigator.clipboard) navigator.clipboard.writeText(s).then(done, function () { window.prompt('복사해서 쓰세요', s); });
        else window.prompt('복사해서 쓰세요', s);
      };
    });
    $$('.bs-more .bs-chip', o).forEach(function (b) {
      b.onclick = function () {
        var m = b.getAttribute('data-m');
        ask(last.kind, last.q.replace(/\n추가 요청:[^\n]*$/, '') + (m === '다시 만들기' ? '\n추가 요청: 앞과 다른 표현으로 새로 써 줘.' : '\n추가 요청: ' + m + ' 고쳐 줘.'));
      };
    });
  }

  // ── 장부 ──
  function wLedger() {
    var w = $('#bsW'), today = new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);
    w.innerHTML = '<h3>📒 오늘 장부</h3><p class="bs-sub">숫자만 넣으면 이번 달 실제로 남은 돈이 나와요. 이 기기에만 저장돼요.</p>'
      + '<div class="bs-grid"><label>날짜<input type="date" id="lgD" value="' + today + '"></label>'
      + '<label>매장·카드·현금 매출<input inputmode="numeric" id="lgS" placeholder="0"></label>'
      + '<label>배달앱 매출<input inputmode="numeric" id="lgB" placeholder="0"></label>'
      + '<label>배달앱 수수료 % <small>(내 계약 기준)</small><input inputmode="decimal" id="lgR" placeholder="예: 10" value="' + E(load(KL + '_r', '')) + '"></label>'
      + '<label>재료·물건값<input inputmode="numeric" id="lgM" placeholder="0"></label>'
      + '<label>기타 비용 <small>(월세·인건비 나눠서)</small><input inputmode="numeric" id="lgE" placeholder="0"></label></div>'
      + '<button type="button" class="bs-go" id="lgAdd">＋ 오늘 장부에 넣기</button><div id="lgOut"></div>';
    $('#lgAdd').onclick = function () {
      var r = { d: $('#lgD').value, s: num($('#lgS').value), b: num($('#lgB').value), r: num($('#lgR').value), m: num($('#lgM').value), e: num($('#lgE').value) };
      if (!r.d || !(r.s || r.b || r.m || r.e)) return;
      save(KL + '_r', $('#lgR').value);
      var L = load(KL, []).filter(function (x) { return x.d !== r.d; }); L.push(r); L.sort(function (a, b) { return a.d < b.d ? 1 : -1; }); save(KL, L.slice(0, 400));
      ev('ledger'); ['lgS', 'lgB', 'lgM', 'lgE'].forEach(function (i) { $('#' + i).value = ''; }); ledger();
    };
    ledger();
  }
  function ledger() {
    var L = load(KL, []), mo = new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 7);
    var M = L.filter(function (x) { return x.d.slice(0, 7) === mo; });
    var t = M.reduce(function (a, x) { var fee = x.b * x.r / 100; a.s += x.s + x.b; a.fee += fee; a.m += x.m; a.e += x.e; return a; }, { s: 0, fee: 0, m: 0, e: 0 });
    var net = t.s - t.fee - t.m - t.e;
    $('#lgOut').innerHTML = '<div class="bs-sum"><div><small>' + mo.replace('-', '년 ') + '월 매출</small><b>' + won(t.s) + '</b></div><div><small>배달 수수료</small><b>−' + won(t.fee) + '</b></div><div><small>재료·기타</small><b>−' + won(t.m + t.e) + '</b></div><div class="net"><small>남은 돈</small><b>' + won(net) + '</b></div></div>'
      + (t.s ? '<p class="bs-sub">매출 대비 남은 돈 ' + Math.round(net / t.s * 100) + '% · 재료비 비율 ' + Math.round(t.m / t.s * 100) + '% · 기록한 날 ' + M.length + '일</p>' : '')
      + (L.length ? '<table class="bs-tb"><tr><th>날짜</th><th>매출</th><th>비용</th><th>남은 돈</th><th></th></tr>' + L.slice(0, 14).map(function (x, i) {
        var s = x.s + x.b, c = x.b * x.r / 100 + x.m + x.e;
        return '<tr><td>' + x.d.slice(5).replace('-', '/') + '</td><td>' + won(s) + '</td><td>' + won(c) + '</td><td><b>' + won(s - c) + '</b></td><td><button type="button" class="bs-x" data-d="' + x.d + '" aria-label="지우기">×</button></td></tr>';
      }).join('') + '</table><button type="button" class="bs-lk" id="lgCsv">엑셀로 받기(CSV)</button>' : '');
    $$('.bs-x').forEach(function (b) { b.onclick = function () { save(KL, load(KL, []).filter(function (x) { return x.d !== b.getAttribute('data-d'); })); ledger(); }; });
    var c = $('#lgCsv'); if (c) c.onclick = function () {
      var rows = [['날짜', '매장매출', '배달매출', '수수료%', '재료비', '기타비용', '남은돈']].concat(load(KL, []).map(function (x) { return [x.d, x.s, x.b, x.r, x.m, x.e, Math.round(x.s + x.b - x.b * x.r / 100 - x.m - x.e)]; }));
      var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['﻿' + rows.map(function (r) { return r.join(','); }).join('\n')], { type: 'text/csv' }));
      a.download = '장부_' + ((P && P.name) || '가게') + '.csv'; a.click();
    };
  }

  // ── 가격·마진 ──
  function wPrice() {
    var w = $('#bsW'), b = biz()[1];
    w.innerHTML = '<h3>🧮 가격·마진 계산</h3><p class="bs-sub">' + E(b) + ' 하나 팔면 실제로 얼마 남는지, 원가율을 맞추려면 얼마에 팔아야 하는지 계산해요.</p>'
      + '<div class="bs-grid"><label>판매가<input inputmode="numeric" id="pcP" placeholder="예: 11000"></label>'
      + '<label>재료·원가 (1개)<input inputmode="numeric" id="pcC" placeholder="예: 3800"></label>'
      + '<label>포장·용기 등 (1개)<input inputmode="numeric" id="pcK" placeholder="0"></label>'
      + '<label>수수료 % <small>(배달앱·카드, 내 계약)</small><input inputmode="decimal" id="pcR" placeholder="0"></label>'
      + '<label>목표 원가율 %<input inputmode="decimal" id="pcT" value="30"></label></div><div id="pcOut" class="bs-calc"></div>';
    function calc() {
      var p = num($('#pcP').value), c = num($('#pcC').value) + num($('#pcK').value), r = num($('#pcR').value), t = num($('#pcT').value) || 30;
      if (!p || !c) { $('#pcOut').innerHTML = '<p class="bs-sub">판매가와 원가를 넣으면 바로 나와요.</p>'; return; }
      var fee = p * r / 100, left = p - c - fee, need = c / (t / 100);
      $('#pcOut').innerHTML = '<div class="bs-sum"><div><small>원가율</small><b>' + Math.round(c / p * 100) + '%</b></div><div><small>수수료</small><b>−' + won(fee) + '</b></div><div class="net"><small>1개 팔면 남는 돈</small><b>' + won(left) + '</b></div><div><small>원가율 ' + t + '%가 되는 가격</small><b>' + won(Math.ceil(need / 100) * 100) + '</b></div></div>'
        + '<p class="bs-sub">월세·인건비는 빠진 금액이에요. 하루 ' + Math.max(1, Math.ceil(100000 / Math.max(left, 1))) + '개를 팔아야 이 ' + E(b) + '로 하루 10만 원이 남아요.</p>';
    }
    $$('#bsW input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
  }

  var inited = false;
  function init() { if (inited || !$('#bsApp')) return; inited = true; renderProfile(); renderTools(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
