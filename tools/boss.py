# /boss/ 사장님 AI — 업종 상관없이 리뷰 답글·홍보 글·공지·문의 답장·장부·가격 계산 (taaft.py 안에서 exec, page·_addsm 사용)
# 12/12 회장님 「모든 자영업자들이 쓸 수 있도록 만들어봐」 「딸깍으로 이길 수 있게」
_BSV = str(int(os.path.getmtime('assets/boss.js'))) if os.path.exists('assets/boss.js') else '1'
_bscss = ('<style>'
  '.bs-hero{background:linear-gradient(135deg,#2a2213,#1b1f2b);border:1px solid rgba(255,181,71,.35);border-radius:20px;padding:18px 18px 14px;margin:6px 0 16px}'
  '.bs-hero h1{margin:0 0 6px;font-size:clamp(24px,5.6vw,34px);line-height:1.25}.bs-hero p{margin:0;color:#d6d9e2;font-size:16px;line-height:1.6}'
  '.bs-hero .bs-pill{display:inline-block;margin:10px 6px 0 0;font-size:13px;font-weight:800;color:#ffb547;background:rgba(255,181,71,.12);border-radius:99px;padding:4px 10px}'
  '#bsApp{margin:0 0 22px}.bs-h{font-size:19px;margin:6px 0 10px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}.bs-h small{font-size:13px;color:#b4bac8;font-weight:600}'
  '.bs-form{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;background:#1b1f2b;border:1px solid rgba(255,255,255,.12);border-radius:16px;padding:14px}'
  '.bs-form label,.bs-grid label{display:flex;flex-direction:column;gap:5px;font-weight:700;font-size:14.5px;color:#eef0f4}.bs-form small,.bs-grid small,.bs-lab small{color:#b4bac8;font-weight:500}'
  '#bsApp input,#bsApp select,#bsApp textarea{font:inherit;font-size:16.5px;color:#eef0f4;background:#12151e;border:1.5px solid rgba(255,255,255,.18);border-radius:12px;padding:11px 12px;width:100%;box-sizing:border-box}'
  '#bsApp input:focus,#bsApp select:focus,#bsApp textarea:focus{outline:2px solid #ffb547;outline-offset:1px}'
  '.bs-go{grid-column:1/-1;display:block;width:100%;margin:12px 0 4px;border:0;border-radius:14px;background:#ffb547;color:#14110a!important;font:inherit;font-size:18px;font-weight:900;padding:15px;cursor:pointer}'
  '.bs-go:active{transform:scale(.99)}.bs-lk{border:1px solid rgba(255,181,71,.5);background:none;color:#ffb547;border-radius:10px;padding:5px 10px;font:inherit;font-size:13.5px;font-weight:800;cursor:pointer}'
  '.bs-tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:14px 0}@media(max-width:620px){.bs-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}'
  '.bs-tile{display:flex;flex-direction:column;align-items:flex-start;gap:3px;text-align:left;border:1.5px solid rgba(255,255,255,.12);background:#1b1f2b;color:#eef0f4;border-radius:16px;padding:14px;font:inherit;cursor:pointer;min-height:104px}'
  '.bs-tile .i{font-size:26px}.bs-tile b{font-size:17px}.bs-tile small{font-size:13px;color:#b4bac8;line-height:1.4}.bs-tile.on{border-color:#ffb547;background:#2a2416}'
  '.bs-work{background:#1b1f2b;border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:16px;scroll-margin-top:80px}.bs-work h3{margin:0 0 10px;font-size:20px}'
  '.bs-lab{display:block;font-weight:800;font-size:15px;margin:12px 0 6px;color:#eef0f4}.bs-chips{display:flex;gap:7px;flex-wrap:wrap}'
  '.bs-chip{border:1.5px solid rgba(255,255,255,.16);background:#232838;color:#eef0f4;border-radius:99px;padding:8px 13px;font:inherit;font-size:15px;font-weight:700;cursor:pointer}.bs-chip.on{background:#ffb547;color:#14110a!important;border-color:#ffb547}'
  '.bs-wait{padding:18px 4px;color:#d6d9e2;font-weight:700}.bs-wait span{display:inline-block;width:8px;height:8px;margin-right:4px;border-radius:50%;background:#ffb547;animation:bsb 1s infinite}.bs-wait span:nth-child(2){animation-delay:.15s}.bs-wait span:nth-child(3){animation-delay:.3s}'
  '@keyframes bsb{0%,80%,100%{opacity:.25}40%{opacity:1}}@media(prefers-reduced-motion:reduce){.bs-wait span{animation:none}}'
  '.bs-res{display:grid;gap:10px;margin-top:14px}.bs-card{position:relative;background:#12151e;border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:14px 14px 12px 44px}'
  '.bs-card .n{position:absolute;left:13px;top:13px;width:22px;height:22px;border-radius:50%;background:#ffb547;color:#14110a;font-weight:900;font-size:13px;display:flex;align-items:center;justify-content:center}'
  '.bs-card p{margin:0 0 10px;font-size:16.5px;line-height:1.7;color:#eef0f4;white-space:normal;overflow-wrap:anywhere}.bs-copy{border:0;border-radius:10px;background:#ffb547;color:#14110a!important;font:inherit;font-weight:900;padding:9px 14px;cursor:pointer}'
  '.bs-more{display:flex;gap:7px;flex-wrap:wrap;align-items:center;margin:12px 0 4px}.bs-more span{font-weight:800;font-size:14px;color:#b4bac8}.bs-note,.bs-sub{font-size:14px;color:#b4bac8;margin:8px 0}.bs-err{color:#ff8a80;font-weight:700}'
  '.bs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}'
  '.bs-sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin:14px 0 6px}.bs-sum div{background:#12151e;border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:10px 12px}'
  '.bs-sum small{display:block;color:#b4bac8;font-size:12.5px}.bs-sum b{font-size:19px;color:#eef0f4}.bs-sum .net{border-color:#ffb547}.bs-sum .net b{color:#ffb547}'
  '.bs-tb{width:100%;border-collapse:collapse;margin:8px 0;font-size:14.5px}.bs-tb th,.bs-tb td{padding:7px 6px;border-bottom:1px solid rgba(255,255,255,.1);text-align:right}.bs-tb th:first-child,.bs-tb td:first-child{text-align:left}'
  '#bsApp .bs-go,#bsApp .bs-copy,#bsApp .bs-chip.on,#bsApp .bs-card .n{background:#ffb547!important;color:#14110a!important;-webkit-text-fill-color:#14110a!important}'
  '.bs-x{border:0;background:none;color:#b4bac8;font-size:18px;cursor:pointer}'
  '</style>')
_bsbody = (_bscss
  + '<section class="bs-hero"><span class="meta" style="color:#ffb547;font-weight:800">🏪 사장님 AI · 무료</span><h1>사장님 AI — 리뷰 답글·홍보 글·공지를 버튼 한 번에</h1>'
  + '<p>음식점·카페·미용실·학원·꽃집·펜션… 업종만 고르면 우리 가게 말투로 리뷰 답글, 당근·인스타 홍보 글, 휴무 공지, 손님 문의 답장을 3개씩 만들어 드려요. 매일 매출을 넣으면 이번 달에 실제로 남은 돈도 바로 보여요.</p>'
  + '<span class="bs-pill">가입 없음</span><span class="bs-pill">업종 17가지</span><span class="bs-pill">하루 20번 무료</span><span class="bs-pill">가게 정보는 내 폰에만 저장</span></section>'
  + '%%DATES%%'
  + '<div id="bsApp"><div id="bsP"></div><div id="bsT"></div><noscript><p>이 도구는 자바스크립트를 켜야 쓸 수 있어요.</p></noscript></div>'
  + '<h2>이렇게 써요</h2><ol class="gst">'
  + '<li><b>가게 정보를 한 번만 넣어요.</b> 가게 이름, 업종, 동네, 대표 메뉴나 서비스, 말투를 고르면 이 기기에 저장돼요. 다음부터는 매번 "나는 어떤 가게 사장인데…"를 쓸 필요가 없어요.</li>'
  + '<li><b>할 일 버튼을 눌러요.</b> 리뷰 답글은 손님 리뷰를 붙여 넣기만, 홍보 글은 올릴 곳과 알릴 것을 고르기만 하면 돼요. 업종마다 자주 쓰는 주제(미용실은 예약 빈자리, 학원은 방학 특강, 펜션은 주말 빈방)가 버튼으로 미리 나와 있어요.</li>'
  + '<li><b>3개 중 마음에 드는 걸 복사해요.</b> 아쉬우면 "더 짧게", "더 정중하게"를 한 번 더 누르면 다시 다듬어 줘요. 배민·네이버·당근에는 직접 붙여 넣으세요. 사장님 계정 비밀번호는 받지 않아요.</li>'
  + '<li><b>장부는 하루 1분.</b> 매장 매출, 배달앱 매출과 내 계약 수수료, 재료비를 넣으면 이번 달 매출에서 수수료와 비용을 뺀 남은 돈이 바로 나와요. 엑셀(CSV)로 받아 세무 정리에 쓸 수 있어요.</li></ol>'
  + '<h2>챗GPT에 직접 물어보는 것과 무엇이 달라요?</h2>'
  + '<p>챗GPT·제미나이도 리뷰 답글을 잘 써요. 다만 매번 가게 이름, 업종, 말투, 리뷰 별점을 설명하고 "더 짧게"를 다시 부탁해야 해요. 사장님 AI는 그 설명을 미리 기억하고, 사장님이 매일 하는 일만 버튼으로 모아 둔 도구예요. 답글 안에 사장님이 적지 않은 할인·가격·날짜는 지어내지 않도록 정해 두었고, 모르는 부분은 [가격]처럼 빈칸으로 남겨요. 장부와 가격 계산은 AI 없이 이 기기에서 바로 계산해서 숫자가 틀릴 걱정이 없어요.</p>'
  + '<h2>올리기 전에 꼭 확인할 것</h2><ul>'
  + '<li><b>문자 홍보는 「(광고)」 표시를 해야 해요.</b> 정보통신망법은 영리 목적 광고 문자 맨 앞에 (광고)와 보내는 사람, 끝에 무료로 수신을 거부하는 방법을 적도록 정하고 있어요. 문자용 홍보 글은 이 자리를 자동으로 넣어 드리니, 실제 수신거부 번호로 바꿔서 보내세요. 미리 수신 동의를 받은 손님에게만 보내야 해요.</li>'
  + '<li><b>가격·날짜·효과는 한 번 더 확인하세요.</b> AI가 쓴 문장도 올리는 순간 가게 말이 돼요. 특히 미용·피부관리·헬스 업종은 "효과 보장" 같은 과장 표현을 쓰지 마세요.</li>'
  + '<li><b>리뷰 답글에 손님 정보를 쓰지 마세요.</b> 주문 내역, 방문 시간, 이름을 답글에 적으면 다른 사람이 볼 수 있어요.</li>'
  + '<li><b>악성 리뷰는 맞서지 말고 짧게.</b> 사실과 다르면 감정 없이 사실만 한 줄, 플랫폼의 리뷰 신고 절차도 함께 쓰세요.</li></ul>'
  + '<p>상황별 예시가 더 필요하면: <a href="/review-reply/">리뷰 답글 예시 30</a> · <a href="/bad-review-reply/">악성 리뷰 답글</a> · <a href="/baemin-review-reply/">배민 리뷰</a> · <a href="/naver-place-review-reply/">네이버 플레이스 리뷰</a> · <a href="/biz-ai-templates/">소상공인 AI 템플릿</a></p>'
  + '<p class="src" style="font-size:13px;color:#b4bac8">참고: <a href="https://www.law.go.kr/법령/정보통신망이용촉진및정보보호등에관한법률" rel="nofollow noopener" target="_blank">정보통신망법 제50조(영리목적의 광고성 정보 전송 제한)</a></p>'
  + '<script src="/assets/boss.js?v=' + _BSV + '" defer></script>')
page('/boss/', '사장님 AI - 리뷰 답글·홍보 글·공지·장부를 버튼 한 번에 (자영업자 무료 도구) | AI만렙',
     '음식점·카페·미용실·학원 등 업종만 고르면 우리 가게 말투로 리뷰 답글, 당근·인스타 홍보 글, 휴무 공지, 손님 문의 답장을 3개씩. 매출을 넣으면 이번 달 남은 돈까지. 가입 없이 무료.',
     '사장님 AI', _bsbody,
     [('정말 무료예요?', '가입 없이 하루 20번까지 무료로 글을 만들 수 있어요. 장부와 가격 계산은 횟수 제한 없이 무료예요.'),
      ('가게 정보와 장부는 어디에 저장돼요?', '사장님 폰이나 컴퓨터의 브라우저에만 저장돼요. AI만렙 서버에는 가게 이름과 장부가 남지 않아요. 브라우저 기록을 지우면 함께 지워지니 장부는 가끔 CSV로 받아 두세요.'),
      ('배민·네이버에 자동으로 올려 주나요?', '아니요. 사장님 계정 비밀번호를 받지 않기 위해 복사해서 붙여 넣는 방식으로만 만들었어요.'),
      ('우리 업종이 목록에 없어요.', '「기타 가게」를 고르고 대표 상품·서비스 칸에 무엇을 파는지 적어 주세요. 그 내용에 맞춰 써 드려요.')],
     '사장님 AI')
_put_ld('boss/index.html', [_crumb([('홈', '/'), ('사장님 AI', '/boss/')])])
_addsm('/boss/')
print('boss ok')
