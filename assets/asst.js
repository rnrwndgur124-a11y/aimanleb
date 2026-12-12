(function(){
const $=s=>document.querySelector(s), log=$('#as-log'), q=$('#as-q');
const enc=encodeURIComponent;
(function(){try{const L=$('#as-log'),F=$('#as-f'),H=$('#as-hot');if(!L||!F||L.parentNode.classList.contains('as-chat'))return;const W=document.createElement('div');W.className='as-chat';L.parentNode.insertBefore(W,L);W.appendChild(L);if(H)W.appendChild(H);W.appendChild(F);const g=$('#as-go');if(g){g.innerHTML='<span aria-hidden="true">↑</span>';g.setAttribute('aria-label','보내기')}}catch(e){}})();
function down(){if(log)setTimeout(()=>{const m=log.querySelectorAll('.as-me');const last=m[m.length-1];log.scrollTop=last?Math.max(0,last.offsetTop-log.offsetTop-10):log.scrollHeight},30)}
try{new MutationObserver(down).observe(log,{childList:true,subtree:true})}catch(e){}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const EX=['김치 제일 싼 거 찾아줘','감사합니다 영어로','받을 수 있는 지원금','강남역 파스타 맛집','내일 오후 3시 치과 일정 등록','서울역 가는 길','부산 날씨','KTX 예매','거래처에 회의 미루자는 메일 써 줘','에어팟 최저가'];
function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
function chips(){const rec=(store('am_asst_hist')||[]).slice(0,4);const all=rec.concat(EX.filter(x=>!rec.includes(x))).slice(0,8);
 $('#as-ex').innerHTML=all.map(x=>'<button type="button">'+esc(x)+'</button>').join('')}
chips();
if($('#as-hot'))$('#as-hot').onclick=e=>{const b=e.target.closest('button');if(!b)return;q.value=b.dataset.q;try{ev('card:9'+[...b.parentNode.querySelectorAll('button')].indexOf(b))}catch(_){}run(b.dataset.q)};
log.addEventListener('click',e=>{const b=e.target.closest('.as-pick,.as-fu button');if(!b)return;try{ev('ask')}catch(_){}run(b.dataset.q)});
$('#as-ex').onclick=e=>{const b=e.target.closest('button');if(!b)return;q.value=b.textContent;run(b.textContent)};
$('#as-f').onsubmit=e=>{e.preventDefault();const t=q.value.trim();if(t)run(t)};

/* ---------- 말 다듬기 ---------- */
const FILL=/(좀|좀만|제발|부탁해|부탁|해\s?줘|해\s?주세요|해\s?줄래|줘|주세요|알려\s?줘|알려\s?주세요|찾아\s?줘|찾아\s?주세요|찾아\s?봐|보여\s?줘|열어\s?줘|검색해\s?줘|검색|할래|하고\s?싶어|싶어)/g;
const clean=s=>s.replace(FILL,' ').replace(/[?？!.]+/g,' ').replace(/\s+/g,' ').trim();

/* ---------- 날짜·시간 ---------- */
const WD='일월화수목금토';
function parseWhen(s){
 const now=new Date();let d=new Date(now.getFullYear(),now.getMonth(),now.getDate());let dayHit=false,m;
 if(/모레/.test(s)){d.setDate(d.getDate()+2);dayHit=true}
 else if(/글피/.test(s)){d.setDate(d.getDate()+3);dayHit=true}
 else if(/내일/.test(s)){d.setDate(d.getDate()+1);dayHit=true}
 else if(/오늘/.test(s)){dayHit=true}
 if((m=s.match(/(\d{1,2})\s*월\s*(\d{1,2})\s*일/))){d=new Date(now.getFullYear(),+m[1]-1,+m[2]);if(d<new Date(now.getFullYear(),now.getMonth(),now.getDate()))d.setFullYear(d.getFullYear()+1);dayHit=true}
 else if((m=s.match(/(?:^|\s)(\d{1,2})\s*일(?!정|요)/))){d=new Date(now.getFullYear(),now.getMonth(),+m[1]);if(d<new Date(now.getFullYear(),now.getMonth(),now.getDate()))d.setMonth(d.getMonth()+1);dayHit=true}
 if((m=s.match(/(다음\s?주|담주|이번\s?주)?\s*([일월화수목금토])요일/))){const want=WD.indexOf(m[2]);let add=(want-now.getDay()+7)%7;if(m[1]&&/다음|담/.test(m[1]))add=add+7;else if(add===0)add=7;
   d=new Date(now.getFullYear(),now.getMonth(),now.getDate()+add);dayHit=true}
 let hh=null,mm=0;
 if((m=s.match(/(오전|오후|아침|낮|저녁|밤|새벽)?\s*(\d{1,2})\s*시\s*(반|(\d{1,2})\s*분)?/))){hh=+m[2];mm=m[3]==='반'?30:(m[4]?+m[4]:0);
   const ap=m[1]||'';if(/오후|저녁|밤/.test(ap)&&hh<12)hh+=12;else if(/낮/.test(ap)&&hh<7)hh+=12;else if(!ap&&hh>=1&&hh<=7)hh+=12;if(/오전|새벽|아침/.test(ap)&&hh===12)hh=0}
 else if((m=s.match(/(\d{1,2}):(\d{2})/))){hh=+m[1];mm=+m[2]}
 return {d,hh,mm,hit:dayHit||hh!==null}
}
const p2=n=>String(n).padStart(2,'0');
const ymd=d=>d.getFullYear()+p2(d.getMonth()+1)+p2(d.getDate());
function calTitle(s){let t=s.replace(/(오늘|내일|모레|글피|다음\s?주|담주|이번\s?주|[일월화수목금토]요일|\d{1,2}\s*월|\d{1,2}\s*일(?!정)|(오전|오후|아침|낮|저녁|밤|새벽)|\d{1,2}\s*시(\s*반|\s*\d{1,2}\s*분)?|\d{1,2}:\d{2}|에\b)/g,' ');
 t=clean(t).replace(/(일정|약속|스케줄|캘린더|달력)(에|으로)?/g,' ').replace(/(등록|추가|잡아|넣어|기록|저장|예약|메모)(해)?/g,' ').replace(/\s+/g,' ').trim();return t||'일정'}

/* ---------- 의도 나누기 ---------- */
function intent(raw){
 const s=raw.trim(), c=clean(s);
 if(/^[\d\s+\-*/×÷().,%]+=?\??$/.test(s)&&/\d\s*[+\-*/×÷]\s*\d/.test(s))return{t:'calc'};
 if(/(번역|영어로|일본어로|중국어로|한국어로|영어로\s?뭐|뭐라고\s?(해|하)|뜻이\s?뭐)/.test(s)&&!/(메일|보고서|문서|자기소개서)/.test(s)){let tk='en';if(/일본어/.test(s))tk='ja';else if(/중국어/.test(s))tk='zh-CN';else if(/한국어|뜻/.test(s))tk='ko';
   const tx=s.replace(/(을|를)?\s*(영어|일본어|중국어|한국어)로\s*(번역|바꿔|뭐라고)?[\s\S]*$/,'').replace(/(번역해\s?줘|번역|해\s?줘|뜻이\s?뭐야?|뭐라고\s?해\??)/g,'').replace(/["“”']/g,'').trim();let tx2=tx;if(!tx2||/^(이거|이건|이\s?말|이\s?문장|이거는)$/.test(tx2)){const m=s.match(/(?:로|어로)\s*(?:번역해?\s?줘|뭐라고\s?해?|바꿔\s?줘)?\s*[:：]?\s*(.+)$/);tx2=m?m[1].replace(/["“”']/g,'').trim():s}return{t:'trans',tk,tx:tx2}}
 if(/(택배|송장|운송장|배송\s?조회|배송\s?어디)/.test(s)){const n=(s.match(/\d[\d-]{8,15}\d/)||[''])[0].replace(/-/g,'');return{t:'parcel',n}}
 if(/(해지|구독\s?취소|구독\s?끊|멤버십\s?취소|자동\s?결제\s?(취소|해지|끊)|정기\s?결제\s?(취소|해지)|회원\s?탈퇴|탈퇴|계정\s?삭제)/.test(s))return{t:'cancel',q:c.replace(/(해지|구독\s?취소|구독|취소|끊기|끊어|끊고\s?싶어|멤버십|자동\s?결제|정기\s?결제|회원\s?탈퇴|탈퇴|계정\s?삭제|하고\s?싶어|해\s?줘|하는\s?법|방법|어떻게|해|줘)/g,' ').replace(/\s+/g,' ').trim()};
 if(/(민원|고객센터|상담원|환불|교환|반품|항의|클레임|피해\s?구제|신고)/.test(s)&&!/(택배|송장)/.test(s))return{t:'cs',q:c};
 if(/(지원금|보조금|정부\s?지원|복지|수당|바우처|받을\s?수\s?있는\s?(돈|혜택)|청년\s?혜택|에너지\s?바우처)/.test(s))return{t:'benefit',q:c};
 if(/(운세|사주|궁합|타로|띠\s?운세|별자리|꿈\s?해몽|해몽|mbti|MBTI)/.test(s))return{t:'fortune',s};
 if(/(환율|달러|엔화|유로|주가|코스피|코스닥|비트코인|금\s?시세|금값|유가|기름값)/.test(s)&&!/(싼|최저가|사고)/.test(s))return{t:'quote',q:c};
 if(/(메일|이메일|문자|카톡|답장|편지|글|보고서|요약|번역|자기소개서|자소서|소개글|문구|사과문|축사|인사말|기획서)/.test(s)&&/(써|작성|만들어|다듬|고쳐|요약|번역|정리)/.test(s))return{t:'write'};
 if(/(일정|약속|스케줄|캘린더|달력|미팅|회의|예약)/.test(s)&&/(등록|추가|잡아|넣어|기록|저장)/.test(s)){const w=parseWhen(s);if(w.hit)return{t:'cal',w,title:calTitle(s)}}
 if(/(오늘|내일|모레|\d{1,2}\s*일|[일월화수목금토]요일)/.test(s)&&/\d{1,2}\s*시/.test(s)&&!/(날씨|가는|맛집|예약|웨이팅)/.test(s)){const w=parseWhen(s);return{t:'cal',w,title:calTitle(s)}}
 if(/(날씨|기온|비\s?와|비\s?오|눈\s?와|눈\s?오|미세먼지|우산)/.test(s)){const place=c.replace(/(오늘|내일|모레|이번\s?주|주말)?\s*(날씨|기온|미세먼지|비\s?와\??|비\s?오나|눈\s?와|눈\s?오나|우산\s?챙겨야\s?해|어때|어떄|알려|챙겨야|돼|해)/g,' ').replace(/\s+/g,' ').trim();return{t:'weather',place,when:/내일/.test(s)?'내일':(/모레/.test(s)?'모레':'')}}
 if(/(고속버스|시외버스|버스\s?(예매|예약|표|티켓|시간표)|버스터미널|터미널\s?(예매|예약))/.test(s))return{t:'bus'};
 if(/(예약|자리\s?있|웨이팅)/.test(s)&&!/(기차|열차|ktx|KTX|srt|SRT|버스|비행기|항공)/.test(s)){const k=c.replace(/(예약|해\s?줘|해\s?주세요|가능|할래|하고\s?싶어|자리\s?있어|자리|웨이팅|오늘|내일|모레|이번\s?주|주말|(오전|오후|저녁|점심)\s?|\d{1,2}\s?시(\s?\d{1,2}\s?분)?|\d{1,2}\s?(명|인|분))/g,' ').replace(/\s+/g,' ').trim()||'근처 맛집';return{t:'place',q:k,rsv:1}}
 if(/(ktx|KTX|srt|SRT|기차|열차|코레일|무궁화|새마을|itx|ITX)/.test(s))return{t:'train'};
 if(/(가는\s?길|가는\s?법|길\s?찾기|길찾기|어떻게\s?가|까지\s?가|가려면|가고\s?싶어)/.test(s)){let to=s.replace(/(까지)?\s*(가는\s?길|가는\s?법|길\s?찾기|길찾기|어떻게\s?가(요|나|지)?|가려면|가고\s?싶어)[\s\S]*$/,'').replace(/(여기서|지금|집에서)\s*/g,'');to=clean(to);return{t:'route',to:to||c}}
 if(/(장어|고기집|갈비|삼겹살|국밥|해장국|횟집|회집|초밥|스시|라멘|돈까스|짜장|짬뽕|중국집|치킨|피자|족발|보쌈|곱창|막창|닭갈비|순대|칼국수|냉면|분식|떡볶이|한정식|오마카세|브런치|디저트|[가-힣]{1,6}집(?!에서|으로))/.test(s)&&!/(집\s?(값|주소|청소|정리|에\s?가))/.test(s)&&!/(가는\s?길|길\s?찾기|길찾기|가려면)/.test(s))return{t:'place',q:c.replace(/(찾아|추천|알려|어디|있어|좀)/g,' ').replace(/\s+/g,' ').trim()};
 if(/(맛집|식당|카페|술집|음식점|레스토랑|빵집|베이커리|병원|약국|미용실|헤어샵|네일|헬스장|pc방|PC방|노래방|주차장|편의점|마트|세탁소|동물병원|치과|안과|한의원|근처|주변|가볼\s?만한)/.test(s))return{t:'place',q:c.replace(/(예약|추천|어디)/g,' ').replace(/\s+/g,' ').trim()};
 if(/(유튜브|영상|동영상|노래|음악|뮤비|브이로그|강의)/.test(s))return{t:'video',q:c.replace(/(유튜브에서|유튜브|틀어|들려)/g,' ').replace(/\s+/g,' ').trim()};
 if(/(싼|싸게|저렴|최저가|가격|얼마|사고\s?싶|살래|살까|사야|구매|주문|쇼핑|할인|핫딜|쿠팡|네이버쇼핑)/.test(s)){
   const k=c.replace(/(제일|가장|젤|제일로|진짜|싼\s?거|싼\s?것|싼|싸게|저렴한\s?거|저렴한|저렴하게|최저가|가격\s?비교|가격|얼마야|얼마|사고\s?싶어|사고\s?싶은|살래|살까|사야\s?돼|사야|구매|주문|쇼핑|할인|핫딜|쿠팡에서|쿠팡|네이버쇼핑|어디서|파는\s?곳|거|것|비교)/g,' ').replace(/\s+/g,' ').trim();return{t:'shop',q:k||c}}
 return{t:'ai'}
}

/* ---------- 카드 ---------- */
function act(icon,title,sub,href,btn){return '<a class="as-act" href="'+esc(href)+'" target="_blank" rel="noopener nofollow"><i>'+icon+'</i><span><b>'+esc(title)+'</b><small>'+esc(sub)+'</small></span><em>'+(btn||'열기 ›')+'</em></a>'}
function bot(say,inner,note){return '<div class="as-bot">'+(say?'<p class="as-say">'+say+'</p>':'')+(inner?'<div class="as-acts">'+inner+'</div>':'')+(note?'<p class="as-note">'+note+'</p>':'')+'</div>'}
const DECIDE='주문·예약·결제는 열린 화면에서 직접 눌러 주세요.';
function render(raw,it){
 switch(it.t){
 case'cancel':{const k=it.q||'';const L=[[/넷플릭스|netflix/i,'넷플릭스 멤버십 해지','https://www.netflix.com/cancelplan'],[/유튜브|youtube/i,'유튜브 프리미엄 해지','https://www.youtube.com/paid_memberships'],[/디즈니|disney/i,'디즈니+ 구독 관리','https://www.disneyplus.com/account/subscription'],[/스포티파이|spotify/i,'스포티파이 구독 관리','https://www.spotify.com/account/subscription/'],[/네이버\s?플러스|네이버\s?멤버십/i,'네이버플러스 멤버십 관리','https://nid.naver.com/membership/my'],[/구글\s?플레이|플레이\s?스토어|안드로이드/i,'구글 플레이 정기결제 관리','https://play.google.com/store/account/subscriptions'],[/애플|아이폰|앱스토어|icloud|아이클라우드/i,'애플 구독 관리','https://apps.apple.com/account/subscriptions']];
   const hit=L.filter(x=>x[0].test(raw));let h=hit.map(x=>act('✂️',x[1],'해지 화면으로 바로 가요',x[2],'해지하러 ›')).join('');
   h+=act('📱','앱에서 결제한 구독 한 번에 보기 (안드로이드)','구글 플레이 정기결제 목록','https://play.google.com/store/account/subscriptions')+act('🍎','앱에서 결제한 구독 한 번에 보기 (아이폰)','애플 구독 목록','https://apps.apple.com/account/subscriptions');
   if(/탈퇴|계정\s?삭제/.test(raw))h+=act('🧹','내가 가입한 사이트 찾아 한 번에 탈퇴','e프라이버시 클린서비스 (정부·무료)','https://www.eprivacy.go.kr');
   h+=act('🔍',(k||'이 서비스')+' 해지 화면 찾기','네이버 검색','https://search.naver.com/search.naver?query='+enc((k||raw)+' 해지 방법'));
   return bot((k?'“'+esc(k)+'” ':'')+'해지·탈퇴 화면을 바로 열어 드릴게요.',h,'해지 버튼은 열린 화면에서 직접 눌러 주세요. 남은 기간·환불 여부도 그 화면에 나와요.')}
 case'cs':{return bot('따질 건 제가 글로 써 드리고, 넣을 곳을 바로 열어 드릴게요.',
   act('🧾','소비자상담센터 1372','환불·교환 분쟁 상담 (공정위)','https://www.1372.go.kr')+act('🏛️','국민신문고 민원 넣기','관공서·공공기관 민원','https://www.epeople.go.kr')+act('📞','이 회사 고객센터 번호 찾기','네이버 검색','https://search.naver.com/search.naver?query='+enc(it.q+' 고객센터 전화번호')),'')}
 case'shop':{const k=it.q;return bot('“'+esc(k)+'” 가격을 비교할 수 있는 곳을 열어 드릴게요.',
   act('🟢','네이버쇼핑 — 낮은 가격순','여러 쇼핑몰 가격을 한 번에','https://search.shopping.naver.com/search/all?query='+enc(k)+'&sort=price_asc')+
   act('🚀','쿠팡에서 찾기','로켓배송 상품 위주로 보기','https://www.coupang.com/np/search?q='+enc(k))+
   act('📊','다나와 가격 비교','전자제품·가전 최저가 비교에 강해요','https://search.danawa.com/dsearch.php?query='+enc(k))+
   act('🟩','G마켓에서 찾기','스마일배송·쿠폰 할인','https://browse.gmarket.co.kr/search?keyword='+enc(k))+
   act('🟥','11번가에서 찾기','쿠폰·카드 할인 많은 곳','https://search.11st.co.kr/Search.tmall?kwd='+enc(k))+
   act('🛍️','SSG닷컴에서 찾기','이마트·신세계 상품, 쓱배송','https://www.ssg.com/search.ssg?query='+enc(k))+
   act('🔴','롯데ON에서 찾기','롯데마트·백화점 상품','https://www.lotteon.com/search/search/search.ecn?render=search&platform=pc&q='+enc(k))+
   act('🟨','옥션에서 찾기','중고·경매·특가','https://browse.auction.co.kr/search?keyword='+enc(k)),
   '같은 상품이라도 옵션(용량·색상)과 배송비에 따라 실제 가격이 달라요. '+DECIDE)}
 case'place':{const k=it.q;if(it.rsv)return bot('“'+esc(k)+'” 예약할 곳 바로 찾아 드릴게요. 아래에서 고르면 그 가게 예약 화면으로 넘어가요.',
   act('🗓️','네이버 예약으로 찾기','리뷰 보고 날짜·인원 고르면 끝','https://map.naver.com/p/search/'+enc(k+' 예약'))+
   act('🍽️','캐치테이블에서 찾기','식당 예약·웨이팅','https://app.catchtable.co.kr/')+
   act('📍','카카오맵에서 보기','위치·전화번호','https://map.kakao.com/?q='+enc(k)),'로그인돼 있으면 바로 예약돼요. 날짜·인원을 고르고 확정 버튼만 눌러 주세요.');
   return bot('“'+esc(k)+'”, 지도에서 찾아 드릴게요.',
   act('🗺️','네이버지도에서 보기','리뷰·영업시간·예약 버튼까지','https://map.naver.com/p/search/'+enc(k))+
   act('📍','카카오맵에서 보기','길찾기·주변 장소','https://map.kakao.com/?q='+enc(k)),DECIDE)}
 case'route':{const k=it.to;return bot('“'+esc(k)+'” 가는 길을 지도에서 열어 드릴게요.',
   act('🧭','네이버지도에서 목적지 열기','열린 뒤 “도착”을 누르면 길찾기','https://map.naver.com/p/search/'+enc(k))+
   act('📍','카카오맵에서 목적지 열기','대중교통·자동차·도보','https://map.kakao.com/link/search/'+enc(k)),'출발지는 지도 앱에서 현재 위치로 잡혀요.')}
 case'weather':{const k=((it.place||'')+' '+(it.when||'')+' 날씨').trim();return bot('“'+esc(k)+'”를 바로 보여 드릴게요.',
   act('☀️','네이버 날씨','시간별 날씨·미세먼지','https://search.naver.com/search.naver?query='+enc(k))+
   act('🌧️','기상청 날씨누리','공식 예보','https://www.weather.go.kr/w/index.do'))}
 case'bus':return bot('버스 예매 화면을 열어 드릴게요. 고속버스와 시외버스는 예매처가 달라요.',
   act('🚌','고속버스 예매 (코버스)','전국 고속버스 통합 예매','https://www.kobus.co.kr/')+
   act('🚍','시외버스 예매 (티머니)','시외버스 통합 예매','https://txbus.t-money.co.kr/')+
   act('🚏','시외버스 예매 (버스타고)','다른 시외버스 터미널','https://www.bustago.or.kr/'),'출발지·날짜·좌석은 열린 화면에서 고르고, 결제는 직접 해 주세요.');
 case'train':return bot('기차 예매 화면을 열어 드릴게요.',
   act('🚄','코레일 (KTX·ITX·무궁화)','승차권 예매','https://www.korail.com/')+
   act('🚅','SRT','수서·동탄 출발','https://etk.srail.kr/'),'출발역·날짜는 열린 화면에서 고르고, 결제는 직접 해 주세요.');
 case'calc':{let v=null;try{const ex=raw.replace(/[×]/g,'*').replace(/[÷]/g,'/').replace(/,/g,'').replace(/[=?\s]/g,'');if(/^[\d+\-*/().%]+$/.test(ex))v=Function('return ('+ex.replace(/(\d+(?:\.\d+)?)%/g,'($1/100)')+')')()}catch(e){}
   return v===null||!isFinite(v)?'':bot('🧮 '+esc(raw.replace(/[=?]/g,''))+' = <b>'+esc((Math.round(v*1e6)/1e6).toLocaleString('ko-KR'))+'</b>','')}
 case'trans':{const L={en:'영어',ja:'일본어','zh-CN':'중국어',ko:'한국어'}[it.tk];return bot('“'+esc(it.tx)+'”를 '+L+'로 번역해 드릴게요.',
   act('🔤','파파고에서 번역 보기','발음 듣기·다른 표현까지','https://papago.naver.com/?sk=auto&tk='+it.tk+'&st='+enc(it.tx))+
   act('🌐','구글 번역','다른 번역과 비교','https://translate.google.com/?sl=auto&tl='+it.tk+'&text='+enc(it.tx)+'&op=translate'))}
 case'parcel':return bot(it.n?'송장 번호 '+esc(it.n)+' 배송 상황을 찾아 드릴게요.':'택배 조회 화면을 열어 드릴게요. 송장 번호를 같이 말하면 바로 찾아요.',
   act('📦','네이버에서 배송 조회',it.n?'택배사를 몰라도 번호로 찾아요':'택배사 고르고 번호 넣기','https://search.naver.com/search.naver?query='+enc((it.n?it.n+' ':'')+'택배 조회')));
 case'benefit':return bot('받을 수 있는 지원금·혜택을 찾는 곳을 열어 드릴게요.',
   act('🏛️','보조금24 (정부24)','본인 인증하면 내가 받을 수 있는 혜택을 한 번에','https://www.gov.kr/portal/rcvfvrSvc/main')+
   act('🤝','복지로','복지 서비스 모의 계산·신청','https://www.bokjiro.go.kr/')+
   act('🔍','네이버에서 찾아보기','“'+it.q+'” 최신 소식','https://search.naver.com/search.naver?query='+enc(it.q)),'본인 인증·신청은 열린 화면에서 직접 해 주세요.');
 case'fortune':{const s=it.s;let h='/playground/',n='AI 놀이터';if(/사주/.test(s)){h='/ai/saju/';n='AI 사주'}else if(/궁합/.test(s)){h='/ai/gunghap/';n='AI 궁합'}else if(/해몽|꿈/.test(s)){h='/ai/dream/';n='AI 꿈해몽'}else if(/mbti|MBTI/.test(s)){h='/ai/mbti/';n='AI MBTI'}
   return bot('🔮 재미로 보는 '+esc(n)+'로 안내해 드릴게요.','<a class="as-act" href="'+h+'"><i>🔮</i><span><b>'+esc(n)+'</b><small>AI만렙에서 바로 보기</small></span><em>열기 ›</em></a>','재미로만 봐 주세요.')}
 case'quote':return bot('“'+esc(it.q)+'” 지금 시세를 보여 드릴게요.',act('📈','네이버에서 지금 시세 보기','실시간에 가까운 시세·그래프','https://search.naver.com/search.naver?query='+enc(it.q)));
 case'video':{const k=it.q;return bot('유튜브에서 “'+esc(k)+'”를 찾아 드릴게요.',act('▶️','유튜브 검색 결과','관련 영상 보기','https://www.youtube.com/results?search_query='+enc(k)))}
 case'cal':{const w=it.w,d=w.d;let gdates,label;
   if(w.hh!==null){const st=new Date(d.getFullYear(),d.getMonth(),d.getDate(),w.hh,w.mm),en=new Date(st.getTime()+3600e3);
     const f=x=>ymd(x)+'T'+p2(x.getHours())+p2(x.getMinutes())+'00';gdates=f(st)+'/'+f(en);label=(d.getMonth()+1)+'월 '+d.getDate()+'일('+WD[d.getDay()]+') '+(w.hh<12?'오전 ':'오후 ')+((w.hh%12)||12)+'시'+(w.mm?' '+w.mm+'분':'');it.ics=[f(st),f(en)]}
   else{const n=new Date(d.getTime()+864e5);gdates=ymd(d)+'/'+ymd(n);label=(d.getMonth()+1)+'월 '+d.getDate()+'일('+WD[d.getDay()]+') 하루 종일';it.ics=[ymd(d),ymd(n),1]}
   const g='https://calendar.google.com/calendar/render?action=TEMPLATE&text='+enc(it.title)+'&dates='+gdates+'&ctz=Asia/Seoul';
   window.__ics=it;
   return bot('📅 '+esc(label)+' “'+esc(it.title)+'” 일정을 넣을게요.',
   act('📆','구글 캘린더에 넣기','열린 화면에서 “저장”만 누르세요',g)+
   '<button type="button" class="as-act" data-ics="1"><i>📱</i><span><b>폰 캘린더에 넣기</b><small>파일을 열면 삼성·아이폰 캘린더에 추가돼요</small></span><em>받기 ›</em></button>',
   '날짜·시간이 틀렸으면 “12월 20일 오후 2시 치과 일정 등록”처럼 다시 말해 주세요.')}
 }
 return ''
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-ics]');if(!b||!window.__ics)return;const it=window.__ics;
 const allday=it.ics[2];const st=allday?'DTSTART;VALUE=DATE:'+it.ics[0]:'DTSTART:'+it.ics[0];const en=allday?'DTEND;VALUE=DATE:'+it.ics[1]:'DTEND:'+it.ics[1];
 const body=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//AImanleb//KO','BEGIN:VEVENT','UID:'+Date.now()+'@aimanleb.com','DTSTAMP:'+new Date().toISOString().replace(/[-:]/g,'').slice(0,15)+'Z',st,en,'SUMMARY:'+it.title.replace(/[,;\\]/g,' '),'END:VEVENT','END:VCALENDAR'].join('\r\n');
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([body],{type:'text/calendar'}));a.download='일정.ics';document.body.appendChild(a);a.click();a.remove()});

/* ---------- AI (Puter, 쓸 때만 로그인) ---------- */
const P=()=>window.puter;
function loadP(){return window.puter?Promise.resolve():new Promise((ok,no)=>{const t=document.createElement('script');t.src='https://js.puter.com/v2/';t.onload=()=>ok();t.onerror=()=>no(new Error('AI를 불러오지 못했어요'));document.head.appendChild(t)})}
async function askAI(msgs){await loadP();const p=P();if(!p)throw new Error('AI를 불러오지 못했어요. 잠시 뒤 다시 해 주세요.');
 let on=false;try{on=p.auth.isSignedIn()}catch(e){}if(!on)await p.auth.signIn();
 const r=await p.ai.chat(msgs);return typeof r==='string'?r:(r&&r.message&&(typeof r.message.content==='string'?r.message.content:(Array.isArray(r.message.content)?r.message.content.map(x=>x.text||'').join(''):'')))||String(r||'')}
const SYS_ROUTE='너는 한국어 생활 비서의 분류기다. 사용자의 말을 보고 JSON 한 줄만 출력한다. 형식: {"t":"shop|place|route|weather|train|video|cal|write|chat","q":"검색어(짧게)"}. 상품을 사거나 가격을 묻으면 shop, 장소·가게는 place, 가는 길은 route, 일정 등록은 cal, 글을 써 달라면 write, 그 밖의 질문은 chat.';
const SYS_WRITE='너는 한국 직장인과 사장님을 돕는 글쓰기 비서다. 바로 보낼 수 있는 완성본만 쓴다. 설명·머리말 없이 본문만. 존댓말, 짧고 자연스럽게. 이름·날짜처럼 모르는 부분은 [이름]처럼 빈칸으로 둔다.';
const SYS_CHAT='너는 친절한 한국어 생활 비서다. 핵심만 5줄 이내로 쉽게 답한다. 확실하지 않은 사실은 모른다고 말한다.';
function aiBox(raw,mode){const id='a'+Date.now();
 return '<div class="as-bot" id="'+id+'"><p class="as-say">'+(mode==='write'?'✍️ 바로 쓸 수 있게 써 드릴게요.':'🤖 AI에게 물어볼게요.')+'</p><p class="as-sm">처음 한 번은 무료 Puter 계정 로그인 창이 떠요. AI 글쓰기에 쓴 말은 AI 회사로 보내져요.</p><button type="button" class="as-act" data-ai="'+mode+'" data-q="'+esc(raw)+'" data-id="'+id+'"><i>🤖</i><span><b>AI로 이어서 하기</b><small>'+(mode==='write'?'완성된 글을 바로 받아요':'답을 바로 받아요')+'</small></span><em>시작 ›</em></button></div>'}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ai]');if(!b)return;const box=document.getElementById(b.dataset.id),raw=b.dataset.q,mode=b.dataset.ai;
 b.disabled=true;b.querySelector('em').textContent='생각 중…';
 try{
  if(mode==='route'){const out=await askAI([{role:'system',content:SYS_ROUTE},{role:'user',content:raw}]);let j=null;try{j=JSON.parse((out.match(/\{[\s\S]*\}/)||['{}'])[0])}catch(x){}
    if(j&&j.t&&!/^(chat|write)$/.test(j.t)){const it=j.t==='cal'?intent(raw+' 일정 등록'):Object.assign({t:j.t,q:j.q||raw,to:j.q||raw,place:j.q||''},{});const html=render(raw,it.t==='ai'?{t:'shop',q:j.q||raw}:it);if(html){box.outerHTML=html;return}}
    const ans=await askAI([{role:'system',content:j&&j.t==='write'?SYS_WRITE:SYS_CHAT},{role:'user',content:raw}]);box.innerHTML='<div class="as-ans">'+esc(ans)+'</div><button type="button" class="as-act" data-copy="1"><i>📋</i><span><b>복사하기</b></span></button>';return}
  const ans=await askAI([{role:'system',content:mode==='write'?SYS_WRITE:SYS_CHAT},{role:'user',content:raw}]);
  box.innerHTML='<p class="as-say">'+(mode==='write'?'✍️ 완성본이에요. 고칠 곳만 고쳐서 보내세요.':'🤖 답이에요.')+'</p><div class="as-ans">'+esc(ans)+'</div><button type="button" class="as-act" data-copy="1"><i>📋</i><span><b>복사하기</b><small>메일·카톡에 붙여 넣으세요</small></span><em>복사 ›</em></button>';
 }catch(err){b.disabled=false;b.querySelector('em').textContent='다시 ›';const m=document.createElement('p');m.className='as-note';m.textContent='잘 안 됐어요: '+(err&&err.message?err.message:'로그인 창이 닫혔거나 팝업이 막혔어요. 팝업을 허용하고 다시 눌러 주세요.');box.appendChild(m)}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(!b)return;const t=b.parentNode.querySelector('.as-ans');if(!t)return;try{navigator.clipboard.writeText(t.innerText);b.querySelector('b').textContent='복사됨 ✓'}catch(x){}});

/* ---------- AI 바로 답 (AI만렙 서버) ---------- */
const AIURL='https://aimanleb-ai.rnrwndgur124.workers.dev/';
function aiSlot(id){return '<div class="as-bot as-think" id="'+id+'"><span class="as-dots" aria-label="답을 쓰는 중"><i></i><i></i><i></i></span></div>'}
const FREE=20;
function used(add){const k=new Date(Date.now()+324e5).toISOString().slice(0,10);let o=store('am_asst_use')||{};if(o.d!==k)o={d:k,n:0};if(add){o.n++;store('am_asst_use',o)}return o.n}
function isPlus(){return !!store('am_plus')}
function quota(){const e=document.getElementById('as-quota');if(!e)return;e.innerHTML=isPlus()?'⭐ 만렙 플러스 이용 중':'오늘 무료 <b>'+Math.max(0,FREE-used())+'번</b> 남았어요 · 더 쓰려면 <a href="/plus/">만렙 플러스 1,200원 ›</a>'}
quota();
let LAST=[],HIST=[],AREA='';
/* ---------- 최저가 상품 바로 사러 가기 ---------- */
const MALL=[[/쿠팡|coupang/i,'쿠팡',k=>'https://www.coupang.com/np/search?q='+enc(k)+'&sorter=salePriceAsc'],[/g\s?마켓|gmarket/i,'G마켓',k=>'https://browse.gmarket.co.kr/search?keyword='+enc(k)+'&s=1'],[/11번가|11st/i,'11번가',k=>'https://search.11st.co.kr/Search.tmall?kwd='+enc(k)+'&sortCd=L'],[/ssg|쓱|이마트/i,'SSG닷컴',k=>'https://www.ssg.com/search.ssg?query='+enc(k)+'&sort=prc_asc'],[/롯데\s?on|lotteon|롯데온/i,'롯데ON',k=>'https://www.lotteon.com/search/search/search.ecn?render=search&platform=pc&q='+enc(k)],[/옥션|auction/i,'옥션',k=>'https://browse.auction.co.kr/search?keyword='+enc(k)+'&s=1'],[/다나와|danawa/i,'다나와',k=>'https://search.danawa.com/dsearch.php?query='+enc(k)+'&sort=priceASC']];
let BUY=[];
function buyBtns(txt,src){const out=[];const seen={};BUY=[];
 const lines=txt.replace(/\*\*/g,'').split(/\n/);
 for(const ln of lines){const m=ln.match(/^\s*(\d)[.)]\s*(.+?)\s*[—–-]\s*(.+?)\s*[—–-]\s*([\d,]{3,})\s*원(?:\s*[—–-]\s*(.+))?/);if(!m)continue;
  const seller=m[2].trim(),prod=m[3].trim().slice(0,60),price=m[4],ship=(m[5]||'').trim();
  let mall=MALL.find(x=>x[0].test(seller)),href,where;
  const hit=src.find(x=>x&&x.u&&((x.t||'')+' '+x.u).toLowerCase().indexOf(mall?mall[1].toLowerCase():seller.toLowerCase())>=0);
  if(mall){href=mall[2](prod);where=mall[1]}else{href='https://search.shopping.naver.com/search/all?query='+enc(prod)+'&sort=price_asc';where='네이버쇼핑 ('+seller+')'}
  const key=where+prod;if(seen[key])continue;seen[key]=1;
  BUY.push({prod:prod,where:where,href:href,price:price,seller:seller,mall:mall?mall[1]:''});
  out.push(act(['🥇','🥈','🥉'][out.length]||'🛒',price+'원 · '+where,prod+(ship?' · '+(/배송/.test(ship)?ship:'배송비 '+ship):''),href,'사러 가기 ›'));if(out.length>=3)break}
 for(const x of src){if(out.length>=5)break;const u=x&&x.u||'';const t=(x.t||'')+' '+u;if(!/(coupang|smartstore|shopping\.naver|gmarket|11st|ssg\.com|lotteon|auction|danawa)/i.test(t))continue;
  out.push(act('🔗',(x.t||'상품 페이지')+' 바로 열기','검색에 나온 상품 페이지',u,'열기 ›'))}
 if(!out.length)return '';
 return '<p class="as-say">🛒 <b>가장 싼 상품 바로 사러 가기</b> — 누르면 그 상품이 낮은 가격순 맨 위에 떠요. 담고 결제만 하세요.</p><div class="as-acts">'+out.join('')+'</div>'}
function fu(list){return '<div class="as-fu">'+list.map(x=>'<button type="button" data-q="'+esc(x)+'">'+esc(x)+'</button>').join('')+'</div>'}
function extra(k,g){g=g||[];if(k==='shop')return fu(['1번 사러 갈래','2번 사러 갈래'].concat(g.slice(0,2)));if(k==='place')return fu(['1번 예약해 줘','2번 가는 길 알려 줘'].concat(g.slice(0,2)));if(k==='card')return g.length?fu(g):'';return fu(g.length?g:['더 자세히 알려 줘','예시 하나 들어 줘'])}
async function fillAI(id,q,srch,kind){const box=document.getElementById(id);if(!box)return;setTimeout(()=>box.classList.remove('as-think'),0);
 if(!isPlus()&&used()>=FREE){box.innerHTML='<p class="as-say">오늘 무료 '+FREE+'번을 다 썼어요.</p><p class="as-note">내일 다시 무료로 쓸 수 있어요. 지금 더 쓰려면 만렙 플러스(30일 1,200원)를 이용해 주세요.</p><a class="as-act" href="/plus/"><i>⭐</i><span><b>만렙 플러스 보기</b><small>하루 넉넉하게 · 광고 없음 · 아침 맞춤 요약</small></span><em>보기 ›</em></a>';return}
 try{const r=await fetch(AIURL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q,s:srch?1:0,h:HIST.slice(-6),ok:(()=>{try{return localStorage.getItem('am_okey')||undefined}catch(e){}})()})});const d=await r.json().catch(()=>({}));
  if(!r.ok||!d.text)throw new Error(d.error||'잠시 뒤 다시 해 주세요');
  let SUG=[];{const m=d.text.match(/(?:^|\n)\s*\**추천\**\s*[:：]\s*(.+)\s*$/);if(m){SUG=m[1].split(/\s*[|｜]\s*/).map(x=>x.replace(/["“”*]/g,'').trim()).filter(x=>x&&x.length<=24).slice(0,3);d.text=d.text.slice(0,m.index).trim()}}
  used(1);quota();const left=isPlus()?'':'<p class="as-note">오늘 무료 '+Math.max(0,FREE-used())+'번 남았어요 · <a href="/plus/">만렙 플러스</a></p>';
  const srcs=(d.src||[]).filter(x=>x.u).map(x=>'<a href="'+esc(x.u)+'" target="_blank" rel="noopener nofollow">'+esc(x.t||'출처')+'</a>').join(' · ');
  try{const nm=[...d.text.matchAll(/\*\*([^*\n]{2,40}?)\*\*/g)].map(m=>m[1].replace(/[:：].*$/,'').replace(/\s*\(.*?\)\s*/g,' ').trim()).filter(x=>x&&!/(특징|위치|대표|가격|메뉴|주소)/.test(x));if(nm.length>=2)LAST=nm.slice(0,5);HIST.push({r:'u',t:q.slice(0,500)},{r:'a',t:d.text.slice(0,800)});HIST=HIST.slice(-6)}catch(_){}
  box.innerHTML='<div class="as-ans">'+esc(d.text.replace(/\s?\[\d+(?:\.\d+)*(?:\s*,\s*\d+(?:\.\d+)*)*\]/g,'')).replace(/\*\*([^*\n]+)\*\*/g,'<b>$1</b>').replace(/^\s*[*-]\s+/gm,'• ')+'</div><button type="button" class="as-act" data-copy="1" style="width:auto;display:inline-flex"><i>📋</i><span><b>복사하기</b></span></button>'+(srcs?'<p class="as-note">검색 출처: '+srcs+'</p>':'')+'<p class="as-note">📬 <a href="https://maily.so/aimanleb" target="_blank" rel="noopener">매주 AI 소식 3줄, 무료로 메일 받기</a> · <a href="/plus/">하루 100번 쓰기</a></p>'+(srch&&!d.searched?'<p class="as-note">지금은 실시간 검색 없이 답했어요. 가격·날씨는 아래 더 보기에서 확인해 주세요.</p>':'')+left+extra(kind,SUG);
  if(srch===2){const bb=buyBtns(d.text,d.src||[]);if(bb)box.insertAdjacentHTML('afterbegin',bb)}
  {const ph=[...new Set((d.text.match(/(?:\b0\d{1,2}[-\s.]?\d{3,4}[-\s.]?\d{4}\b|\b1[5-9]\d{2}[-\s.]?\d{4}\b)/g)||[]))].slice(0,3);
   if(ph.length)box.insertAdjacentHTML('beforeend','<div class="as-acts">'+ph.map(n=>'<a class="as-act" href="tel:'+n.replace(/[^\d]/g,'')+'"><i>📞</i><span><b>'+esc(n)+' 바로 전화</b><small>누르면 폰 전화 앱이 열려요</small></span><em>전화 ›</em></a>').join('')+'</div>')}
 }catch(e){box.innerHTML='<p class="as-say">AI 답을 받지 못했어요.</p><p class="as-note">'+esc(e.message||'')+'</p>'+'<button type="button" class="as-act" data-ai="route" data-q="'+esc(q)+'" data-id="'+id+'"><i>🤖</i><span><b>다른 방법으로 다시 하기</b><small>무료 Puter 로그인으로 답 받기</small></span><em>시작 ›</em></button>'}
 down()}
const CATS=[["money", "💰 돈 찾기·혜택"], ["shop", "🛒 쇼핑"], ["life", "🏠 생활·행정"], ["health", "🏥 건강"], ["trip", "✈️ 여행·이동"], ["work", "💼 일·공부"], ["family", "👨‍👩‍👧 가족"]],CARDS=[{"c": "money", "i": "🎁", "t": "내가 받을 수 있는 정부 지원금 찾기", "d": "나이·지역·상황을 말하면 받을 만한 지원금·바우처를 추려 드리고 보조금24를 열어 드려요.", "ex": "30대, 전주 거주, 1인 가구, 자영업", "p": "다음 조건의 한국 사람이 지금 신청할 수 있는 정부 지원금·바우처·감면을 마감이 가까운 순으로 5개까지, 이름·대상·신청처와 함께 짧게 알려 줘. 확실하지 않은 건 \"확인 필요\"라고 표시해. 조건:", "s": 1, "u": [["보조금24", "https://www.gov.kr/portal/rcvfvrSvc/main"], ["복지로", "https://www.bokjiro.go.kr"]]}, {"c": "money", "i": "🏦", "t": "잠자는 내 돈·휴면예금 찾기", "d": "1년 넘게 안 쓴 계좌, 휴면예금, 안 찾은 보험금을 어디서 조회하는지 순서대로 알려 드려요.", "ex": "", "p": "한국에서 잠자는 돈(휴면 계좌, 휴면예금, 미청구 보험금, 카드 포인트)을 찾는 방법을 조회처별로 3~4줄로 정리해 줘.", "s": 0, "u": [["어카운트인포", "https://www.payinfo.or.kr"], ["서민금융진흥원", "https://www.kinfa.or.kr"], ["내보험찾아줌", "https://cont.insure.or.kr"]]}, {"c": "money", "i": "💳", "t": "흩어진 카드 포인트 현금으로 바꾸기", "d": "카드사별 남은 포인트를 한 번에 조회하고 계좌로 옮기는 곳을 열어 드려요.", "ex": "", "p": "한국 카드 포인트 통합조회로 남은 포인트를 현금으로 바꾸는 순서를 4단계로 짧게 알려 줘.", "s": 0, "u": [["카드포인트 통합조회", "https://www.cardpoint.or.kr"]]}, {"c": "money", "i": "💸", "t": "세금 환급금 있는지 보기", "d": "수수료 앱 없이 홈택스에서 직접 종합소득세·국세 환급금을 확인하는 방법을 알려 드려요.", "ex": "", "p": "홈택스에서 수수료 없이 국세 환급금과 지난 5년 종합소득세 환급 가능액을 확인하는 방법을 단계별로 짧게 알려 줘.", "s": 0, "u": [["홈택스", "https://www.hometax.go.kr"]]}, {"c": "money", "i": "🧾", "t": "연말정산 미리 챙기기", "d": "올해 남은 기간에 챙기면 좋은 공제(월세·청약·기부금 등)를 내 상황에 맞춰 정리해요.", "ex": "연봉 3,500만 원, 월세 45만 원, 청약통장 있음", "p": "한국 직장인 연말정산에서 아래 사람이 12월 31일 전에 챙기면 좋은 공제를 우선순위대로 짧게 알려 줘. 금액 계산은 대략으로, 확실하지 않으면 표시해. 상황:", "s": 0, "u": [["홈택스", "https://www.hometax.go.kr"]]}, {"c": "money", "i": "🧺", "t": "고향사랑기부 세액공제 계산", "d": "기부 금액별 돌려받는 돈과 답례품을 계산해 드려요.", "ex": "10만 원 기부", "p": "한국 고향사랑기부제로 아래 금액을 기부하면 세액공제와 답례품이 대략 얼마인지 계산해서 짧게 알려 줘:", "s": 0, "u": [["고향사랑e음", "https://ilovegohyang.go.kr"]]}, {"c": "money", "i": "🚇", "t": "대중교통비 돌려받기 (K-패스)", "d": "한 달 교통비로 얼마를 돌려받을 수 있는지 계산하고 신청 사이트를 열어요.", "ex": "한 달 교통비 8만 원, 20대", "p": "한국 K-패스(모두의카드 포함)로 아래 사람이 한 달에 돌려받을 수 있는 금액을 대략 계산하고 신청 방법을 짧게 알려 줘:", "s": 1, "u": [["K-패스", "https://korea-pass.kr"]]}, {"c": "money", "i": "🏥", "t": "병원비·건보료 돌려받을 돈 찾기", "d": "본인부담상한액 초과금, 건강보험료 과오납금을 조회하는 곳을 알려 드려요.", "ex": "", "p": "국민건강보험에서 돌려받을 수 있는 돈(본인부담상한액 초과금, 보험료 과오납금)을 조회·신청하는 방법을 짧게 알려 줘.", "s": 0, "u": [["국민건강보험", "https://www.nhis.or.kr"]]}, {"c": "money", "i": "☂️", "t": "실손보험 청구 준비", "d": "영수증으로 실손보험금을 청구하는 순서와 필요한 서류를 정리해요.", "ex": "", "p": "한국 실손보험금을 청구하는 순서와 필요한 서류, 청구 기한을 짧게 정리해 줘.", "s": 0, "u": [["실손24", "https://www.silson24.or.kr"]]}, {"c": "money", "i": "🎟️", "t": "문화누리·에너지바우처 대상 확인", "d": "문화누리카드, 에너지바우처 같은 지원 대상인지 보고 신청처를 열어요.", "ex": "기초생활수급 아님, 60대 부모님", "p": "아래 사람이 문화누리카드·에너지바우처·청년문화예술패스 대상인지 기준을 짧게 알려 줘. 확실하지 않으면 \"확인 필요\":", "s": 1, "u": [["문화누리", "https://www.mnuri.kr"], ["에너지바우처", "https://www.energyv.or.kr"]]}, {"c": "shop", "i": "🏷️", "t": "사고 싶은 물건 최저가 찾기", "d": "실시간 검색으로 싼 곳 3곳을 가격과 함께 보여 드리고, 구매는 직접 눌러요.", "ex": "에어팟 프로 3", "p": "한국 온라인 쇼핑몰에서 다음 상품을 지금 가장 싸게 파는 곳 3곳을 판매처·가격(원)과 함께 알려 줘:", "s": 1, "u": [["쿠팡", "https://www.coupang.com"], ["다나와", "https://www.danawa.com"], ["G마켓", "https://www.gmarket.co.kr"], ["11번가", "https://www.11st.co.kr"], ["SSG닷컴", "https://www.ssg.com"]]}, {"c": "shop", "i": "🎁", "t": "선물 고르기", "d": "받는 사람·예산·취향을 말하면 후보를 이유와 함께 골라 드려요.", "ex": "30대 여자 친구, 5만 원, 커피 좋아함", "p": "다음 사람에게 줄 선물 후보 5개를 이유와 대략 가격과 함께 추천해 줘:", "s": 1, "u": []}, {"c": "shop", "i": "📚", "t": "책 싸게 사거나 빌리기", "d": "새 책·중고 가격과 도서관 대출 방법을 함께 알려 드려요.", "ex": "세이노의 가르침", "p": "다음 책을 한국에서 가장 싸게 사는 방법(새 책·중고)과 공공도서관에서 빌리는 방법을 짧게 알려 줘:", "s": 1, "u": [["국립중앙도서관", "https://www.nl.go.kr"]]}, {"c": "shop", "i": "🧊", "t": "냉장고 재료로 일주일 식단", "d": "있는 재료부터 쓰는 저녁 식단을 짜고, 모자란 재료만 목록으로 드려요.", "ex": "계란, 두부, 김치, 양파, 돼지고기", "p": "다음 냉장고 재료를 먼저 쓰는 7일 저녁 식단을 짜고, 추가로 살 재료만 마지막에 목록으로 정리해 줘. 재료:", "s": 0, "u": []}, {"c": "shop", "i": "📦", "t": "반품·환불 요청 글 쓰기", "d": "판매자나 고객센터에 보낼 반품·환불 요청 글을 바로 써 드려요.", "ex": "배송 온 니트에 구멍, 받은 지 3일", "p": "다음 상황으로 판매자에게 보낼 정중하고 단호한 반품·환불 요청 글을 써 줘. 상황:", "s": 0, "u": [["소비자상담센터 1372", "https://www.1372.go.kr"]]}, {"c": "shop", "i": "🛍️", "t": "해외직구 준비", "d": "개인통관고유부호 발급, 면세 한도, 배송 조회를 정리해요.", "ex": "아마존에서 운동화 200달러", "p": "다음 해외직구를 할 때 필요한 개인통관고유부호, 면세 한도, 관세 대략 금액, 주의점을 짧게 알려 줘:", "s": 1, "u": [["개인통관고유부호(관세청)", "https://unipass.customs.go.kr"]]}, {"c": "life", "i": "📄", "t": "등본·초본·가족관계증명서 떼기", "d": "어디서 무엇을 눌러 떼는지 알려 드리고 정부24를 열어요.", "ex": "", "p": "정부24에서 주민등록등본·초본, 가족관계증명서를 PDF로 발급받는 순서를 짧게 알려 줘.", "s": 0, "u": [["정부24", "https://www.gov.kr"], ["전자가족관계등록", "https://efamily.scourt.go.kr"]]}, {"c": "life", "i": "🏠", "t": "전세·월세 계약 전 위험 체크", "d": "등기부등본·건축물대장에서 봐야 할 곳과 체크리스트를 쉬운 말로 드려요.", "ex": "전세 2억, 빌라", "p": "한국에서 다음 집을 계약하기 전에 등기부등본·건축물대장에서 확인할 위험 신호와 체크리스트를 쉬운 말로 정리해 줘:", "s": 0, "u": [["인터넷등기소", "https://www.iros.go.kr"], ["정부24", "https://www.gov.kr"]]}, {"c": "life", "i": "🚚", "t": "이사 후 할 일 한 번에", "d": "전입신고부터 주소 변경까지 순서대로 챙길 목록을 드려요.", "ex": "다음 주 토요일 이사", "p": "한국에서 이사할 때 해야 할 일(전입신고, 확정일자, 우편·은행·카드 주소 변경 등)을 날짜 순서 체크리스트로 만들어 줘:", "s": 0, "u": [["정부24", "https://www.gov.kr"]]}, {"c": "life", "i": "📱", "t": "내 명의 휴대폰 몰래 개통 확인", "d": "내 이름으로 개통된 폰이 있는지 보고 새 개통을 막는 곳을 열어요.", "ex": "", "p": "엠세이퍼에서 내 명의로 개통된 휴대폰을 조회하고 가입 제한을 신청하는 방법을 짧게 알려 줘.", "s": 0, "u": [["엠세이퍼", "https://www.msafer.or.kr"]]}, {"c": "life", "i": "📶", "t": "휴대폰 요금 줄이기", "d": "쓰는 데이터·통화량을 말하면 더 싼 요금제·알뜰폰과 25% 약정할인을 비교해요.", "ex": "데이터 월 10GB, 통화 적음, 지금 월 69,000원", "p": "아래 사용량이면 한국에서 지금 요금보다 싼 방법(같은 통신사 요금제, 알뜰폰, 선택약정 25%)을 비교해서 추천해 줘:", "s": 1, "u": [["알뜰폰허브", "https://www.mvnohub.kr"]]}, {"c": "life", "i": "🧾", "t": "고지서 정리·납부 기한 챙기기", "d": "관리비·과태료·지방세 금액과 기한을 정리해 드리고 납부처를 열어요.", "ex": "자동차세 12월 고지서", "p": "다음 고지서의 납부 기한, 늦으면 붙는 가산금, 납부 방법을 짧게 알려 줘:", "s": 0, "u": [["위택스", "https://www.wetax.go.kr"]]}, {"c": "life", "i": "🛋️", "t": "대형폐기물·큰 가전 버리기", "d": "구청 대형폐기물 신고 방법과 큰 가전 무료 수거를 알려 드려요.", "ex": "전주 완산구, 냉장고", "p": "다음 지역에서 대형폐기물을 신고하는 방법과 큰 가전 무료 방문수거 신청 방법을 짧게 알려 줘:", "s": 1, "u": [["폐가전 무료수거", "https://www.15990903.or.kr"]]}, {"c": "life", "i": "🔑", "t": "잃어버린 물건 찾기", "d": "경찰청 유실물 포털 조회와 연락할 곳을 정리해요.", "ex": "지하철 2호선에서 지갑", "p": "다음 물건을 잃어버렸을 때 한국에서 찾는 순서와 연락할 곳을 짧게 알려 줘:", "s": 0, "u": [["경찰청 유실물", "https://www.lost112.go.kr"]]}, {"c": "life", "i": "✂️", "t": "창업 첫 단계 (사업자·통신판매업)", "d": "사업자등록부터 통신판매업 신고까지 순서를 정리해요.", "ex": "온라인으로 굿즈 판매", "p": "한국에서 다음 사업을 시작할 때 사업자등록, 통신판매업 신고, 필요한 서류를 순서대로 짧게 알려 줘:", "s": 0, "u": [["홈택스", "https://www.hometax.go.kr"], ["정부24", "https://www.gov.kr"]]}, {"c": "life", "i": "🧮", "t": "전자세금계산서 발급 준비", "d": "거래처 정보·금액·품목으로 무엇을 입력하는지 정리해 드려요.", "ex": "공급가 100만 원, 디자인 용역", "p": "홈택스에서 다음 거래로 전자세금계산서를 발급할 때 입력할 항목과 순서를 짧게 알려 줘:", "s": 0, "u": [["홈택스", "https://www.hometax.go.kr"]]}, {"c": "health", "i": "💉", "t": "독감 무료접종 대상 확인", "d": "무료 대상인지 보고 가까운 접종 병원을 찾는 곳을 열어요.", "ex": "65세 어머니", "p": "이번 겨울 한국 독감 무료 예방접종 대상 기준과 접종 기관 찾는 방법을 짧게 알려 줘. 대상:", "s": 1, "u": [["예방접종도우미", "https://nip.kdca.go.kr"]]}, {"c": "health", "i": "🩺", "t": "비급여 진료비 비교 (도수치료·MRI)", "d": "병원별 비급여 가격 공개 자료를 보는 법과 대략 가격대를 알려 드려요.", "ex": "전주, 허리 MRI", "p": "다음 비급여 진료의 한국 대략 가격대와 병원별 가격을 비교하는 방법을 짧게 알려 줘:", "s": 1, "u": [["건강보험심사평가원", "https://www.hira.or.kr"]]}, {"c": "health", "i": "🌙", "t": "밤·휴일 문 연 병원·약국 찾기", "d": "지금 문 연 병원·약국을 찾는 곳을 바로 열어 드려요.", "ex": "", "p": "한국에서 밤이나 휴일에 문 연 병원·약국·달빛어린이병원을 찾는 방법을 짧게 알려 줘.", "s": 0, "u": [["응급의료포털 E-gen", "https://www.e-gen.or.kr"]]}, {"c": "health", "i": "🥗", "t": "먹은 음식 칼로리 계산", "d": "먹은 메뉴를 말하면 대략 칼로리와 영양을 계산해 드려요.", "ex": "점심 김치찌개 1인분, 공깃밥", "p": "다음 음식의 대략 칼로리와 탄수화물·단백질·지방을 표 없이 짧게 알려 줘:", "s": 0, "u": []}, {"c": "health", "i": "🦷", "t": "올해 안 받은 건강보험 스케일링 챙기기", "d": "연 1회 혜택이 남았는지 보고 치과 예약 전에 알 것을 알려 드려요.", "ex": "", "p": "한국 건강보험 스케일링 혜택(연 1회, 본인부담 대략 금액, 기준 기간)을 짧게 알려 줘.", "s": 1, "u": []}, {"c": "trip", "i": "✈️", "t": "항공권 싸게 사는 법", "d": "날짜·노선을 말하면 싸게 사는 요령과 비교할 곳을 정리해요.", "ex": "1월 말 인천→오사카 왕복 2명", "p": "다음 항공권을 싸게 사는 요령(요일·시간·수하물)과 지금 대략 가격대를 짧게 알려 줘:", "s": 1, "u": []}, {"c": "trip", "i": "🧳", "t": "여행 계획 짜기", "d": "예산·기간을 말하면 날짜별 일정과 예상 비용을 만들어 드려요.", "ex": "2박 3일 제주, 2명, 60만 원", "p": "다음 여행의 날짜별 일정(오전·오후·저녁)과 예상 비용을 짜 줘:", "s": 0, "u": []}, {"c": "trip", "i": "🚄", "t": "기차·고속버스 예매", "d": "출발·도착지를 말하면 예매 사이트를 바로 열어요.", "ex": "", "p": "", "s": 0, "u": [["코레일", "https://www.korail.com"], ["SRT", "https://etk.srail.kr"], ["고속버스", "https://www.kobus.co.kr"], ["시외버스", "https://txbus.t-money.co.kr"]]}, {"c": "trip", "i": "🛂", "t": "미국 ESTA 공식 사이트에서 신청", "d": "대행 수수료 없이 공식 사이트에서 신청하는 순서를 알려 드려요.", "ex": "", "p": "미국 ESTA를 대행 없이 공식 사이트에서 신청하는 순서, 공식 수수료, 주의할 가짜 사이트 구별법을 짧게 알려 줘.", "s": 1, "u": [["ESTA 공식", "https://esta.cbp.dhs.gov"]]}, {"c": "trip", "i": "🅿️", "t": "인천공항 주차 예약", "d": "예약 주차장과 요금, 예약 여는 시기를 알려 드려요.", "ex": "", "p": "인천공항 예약주차장 종류, 대략 요금, 예약 방법을 짧게 알려 줘.", "s": 1, "u": [["인천공항", "https://www.airport.kr"]]}, {"c": "trip", "i": "🛫", "t": "비행기 지연·결항 보상 계산", "d": "받을 수 있는 보상과 항공사에 보낼 청구 글을 써 드려요.", "ex": "국제선 4시간 지연, 항공사 사정", "p": "다음 상황에서 한국 소비자분쟁해결기준으로 받을 수 있는 보상을 알려 주고, 항공사에 보낼 청구 글도 써 줘:", "s": 0, "u": [["소비자상담센터 1372", "https://www.1372.go.kr"]]}, {"c": "trip", "i": "🐶", "t": "반려동물과 해외 가기", "d": "나라별 검역 조건과 준비 순서를 날짜순으로 정리해요.", "ex": "강아지, 일본", "p": "다음 나라로 반려동물과 갈 때 필요한 검역 준비를 날짜 순서로 정리해 줘:", "s": 1, "u": [["농림축산검역본부", "https://www.qia.go.kr"]]}, {"c": "work", "i": "✉️", "t": "답장해야 할 메일 대신 쓰기", "d": "받은 메일과 하고 싶은 말을 주면 보낼 답장을 써 드려요.", "ex": "회의 다음 주로 미루자고 정중하게", "p": "다음 내용으로 보낼 비즈니스 메일을 제목과 함께 써 줘:", "s": 0, "u": []}, {"c": "work", "i": "📊", "t": "보고서·발표 자료 초안", "d": "주제와 분량을 말하면 목차와 초안을 만들어 드려요.", "ex": "2026 AI 트렌드 10분 발표", "p": "다음 주제로 발표 자료 목차와 슬라이드별 핵심 문장을 만들어 줘:", "s": 0, "u": []}, {"c": "work", "i": "🎓", "t": "국가장학금 신청 챙기기", "d": "신청 기간과 가족 정보 제공 동의까지 순서대로 알려 드려요.", "ex": "", "p": "한국장학재단 국가장학금 신청 순서와 가족 정보 제공 동의, 놓치면 생기는 일을 짧게 알려 줘.", "s": 1, "u": [["한국장학재단", "https://www.kosaf.go.kr"]]}, {"c": "work", "i": "👔", "t": "채용 공고 찾기", "d": "직무·지역·경력을 말하면 공고 찾는 곳과 지원 팁을 정리해요.", "ex": "전주, 영상 편집, 신입", "p": "다음 조건의 채용 공고를 찾는 곳과 지원서에 쓸 강점 3줄을 만들어 줘:", "s": 1, "u": [["워크넷(고용24)", "https://www.work24.go.kr"]]}, {"c": "work", "i": "🏫", "t": "가정통신문·알림장 쓰기", "d": "알릴 내용만 말하면 가정통신문과 알림장 요약을 써 드려요.", "ex": "12/20 학예회, 준비물 실내화, 회신 12/15까지", "p": "다음 내용으로 학부모에게 보낼 가정통신문과 알림장용 3줄 요약을 써 줘:", "s": 0, "u": []}, {"c": "work", "i": "🌐", "t": "외국 식당·호텔에 보낼 문의", "d": "그 나라 말로 보낼 예약·문의 메시지를 써 드려요.", "ex": "도쿄 호텔, 늦은 체크인 밤 11시 가능한지", "p": "다음 문의를 상대 나라 말로 정중하게 써 주고, 아래에 한국어 뜻도 붙여 줘:", "s": 0, "u": []}, {"c": "family", "i": "🎂", "t": "음력 생신 양력으로 바꾸기", "d": "음력 날짜를 말하면 올해·내년 양력 날짜를 알려 드려요.", "ex": "음력 3월 15일", "p": "다음 음력 날짜가 올해와 내년 양력으로 며칠인지 알려 줘:", "s": 1, "u": []}, {"c": "family", "i": "🎉", "t": "생일파티·집들이·돌잔치 준비", "d": "날짜·인원·예산으로 준비 목록과 초대 문구를 만들어요.", "ex": "돌잔치, 30명, 150만 원", "p": "다음 행사의 준비 체크리스트(장소·음식·물품)와 초대 문자 문구를 만들어 줘:", "s": 0, "u": []}, {"c": "family", "i": "💐", "t": "결혼식·장례식 소식 왔을 때", "d": "가는 길, 축의·조의 금액 감각, 보낼 문구를 정리해요.", "ex": "직장 동료 부친상, 대구", "p": "다음 상황에서 챙길 것(조의금·축의금 대략 기준, 복장, 보낼 문자 문구)을 짧게 알려 줘:", "s": 0, "u": []}, {"c": "family", "i": "🍱", "t": "아이 학교 급식 확인", "d": "학교 급식 식단과 알레르기 표시 보는 곳을 알려 드려요.", "ex": "", "p": "한국 초중고 학교 급식 식단과 알레르기 표시를 확인하는 방법을 짧게 알려 줘.", "s": 0, "u": [["학교알리미", "https://www.schoolinfo.go.kr"]]}, {"c": "family", "i": "🎒", "t": "어린이집·유치원 입학 신청", "d": "신청 시기와 순서, 필요한 것을 정리해요.", "ex": "", "p": "한국 어린이집 입소 대기와 유치원 입학 신청 시기·순서를 짧게 알려 줘.", "s": 1, "u": [["아이사랑(어린이집)", "https://www.childcare.go.kr"], ["처음학교로(유치원)", "https://www.go-firstschool.go.kr"]]}, {"c": "family", "i": "🚗", "t": "내 차 리콜·무상수리 확인", "d": "차종을 말하면 리콜 대상인지 확인하는 곳을 열어요.", "ex": "2021 아반떼", "p": "다음 차가 리콜·무상수리 대상인지 확인하는 방법과 알려진 리콜 내용을 짧게 알려 줘. 확실하지 않으면 \"확인 필요\":", "s": 1, "u": [["자동차리콜센터", "https://www.car.go.kr"]]}];
let pend=null;
function cardLinks(c){return (c.u||[]).map(x=>act('🔗',x[0]+' 열기','공식 사이트 · 신청·로그인은 직접 해요',x[1])).join('')}
function runCard(c,txt){
 const aid=c.p?'ai'+Date.now():null;
 log.insertAdjacentHTML('beforeend','<div class="as-me"><span>'+esc(c.i+' '+c.t+(txt?' — '+txt:''))+'</span></div>'+(aid?aiSlot(aid):'')+(c.u&&c.u.length?bot(aid?'<span style="font-size:13px;color:var(--sub)">공식 사이트</span>':'바로 열어 드릴게요',cardLinks(c),'만렙이는 열어 주기까지만 해요. 신청·결제·로그인은 열린 화면에서 직접 해 주세요.'):''));
 if(aid)fillAI(aid,c.p+(txt?' '+txt:''),c.s,'card');
 try{const k='am_card_use';const o=store(k)||{};o[c.t]=(o[c.t]||0)+1;store(k,o)}catch(e){}
 down()}
function ev(e){try{fetch(AIURL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ev:e}),keepalive:true}).catch(()=>{})}catch(x){}}
function startCard(c){ev('card:'+CARDS.indexOf(c));
 if(!c.ex){runCard(c,'');return}
 pend=c;q.dataset.ph=q.dataset.ph||q.placeholder;q.placeholder='예: '+c.ex;q.value='';
 log.insertAdjacentHTML('beforeend','<div class="as-bot"><p class="as-say">'+esc(c.i+' '+c.t)+'</p><p class="as-note">위 입력창에 알려 주세요. 예: <b>'+esc(c.ex)+'</b> <button type="button" class="as-ex1" style="border:1px solid var(--ln);background:var(--card);color:var(--tx);border-radius:99px;padding:3px 10px;cursor:pointer">예시로 해 보기</button></p></div>');
 log.querySelector('.as-bot:last-child .as-ex1').onclick=()=>run(c.ex);down();
 setTimeout(()=>q.focus({preventScroll:true}),200)}
(function(){const box=document.getElementById('as-cardbox');if(!box)return;const lim=+box.dataset.lim||0;
 const tabs=[['all','⭐ 전체']].concat(CATS);let cur='all';
 function draw(){const list=CARDS.filter(c=>cur==='all'||c.c===cur);const show=lim&&cur==='all'?list.slice(0,lim):list;
  box.innerHTML='<div class="as-tabs">'+tabs.map(t=>'<button type="button" data-t="'+t[0]+'"'+(t[0]===cur?' class="on" style="background:#f5b301;color:#111"':'')+'>'+esc(t[1])+'</button>').join('')+'</div><div class="as-cards">'+show.map(c=>'<div class="as-card"><i>'+c.i+'</i><div><b>'+esc(c.t)+'</b><p>'+esc(c.d)+'</p><button type="button" style="background:#f5b301 !important;color:#111 !important;border:0;border-radius:99px;padding:7px 18px;font-weight:800" data-k="'+CARDS.indexOf(c)+'">시작</button></div></div>').join('')+'</div>'+(lim&&cur==='all'&&list.length>lim?'<a class="as-more" href="/assistant/#cards">할 일 '+CARDS.length+'가지 전체 보기 ›</a>':'')}
 box.addEventListener('click',e=>{const t=e.target.closest('[data-t]');if(t){cur=t.dataset.t;draw();return}const k=e.target.closest('[data-k]');if(k)startCard(CARDS[+k.dataset.k])});
 draw()})();
/* ---------- 실행 ---------- */
function buyFollow(raw){if(!BUY.length)return '';if(!/(사\s?줘|살래|살게|사고\s?싶|구매|결제|주문|담아|장바구니|사러|살\s?수|어떻게\s?사|그걸로|이걸로|옥션|g\s?마켓|쿠팡|11번가|ssg|롯데)/i.test(raw))return '';
 let i=pickNum(raw);if(i<0){const m=MALL.find(x=>x[0].test(raw));if(m){const j=BUY.findIndex(b=>b.mall===m[1]);i=j}}
 if(i<0||i>=BUY.length)i=0;const b=BUY[i];const k=b.prod;const alt=MALL.filter(x=>x[1]!==b.mall).slice(0,4).map(x=>act('🛒',x[1]+'에서 같은 상품',k+' · 낮은 가격순',x[2](k),'열기 ›')).join('');
 return bot('<b>'+esc(b.prod)+'</b> ('+esc(b.price)+'원 · '+esc(b.where)+') 바로 열어 드릴게요. 맨 위 상품을 눌러 <b>구매하기</b>만 누르면 결제 화면이에요.',
  act('🥇','지금 바로 사러 가기',b.where+' · '+b.price+'원',b.href,'사러 가기 ›')+alt,'결제는 쇼핑몰 화면에서 직접 눌러 주세요. 카드·네이버페이·카카오페이·스마일페이 등 평소 쓰는 간편결제가 그대로 떠요.')}
function pickNum(s){let m=s.match(/(\d)\s*(번|위)/);if(m)return +m[1]-1;if(/첫\s?번|첫째|1등|제일\s?싼|맨\s?위/.test(s))return 0;if(/두\s?번|둘째|2등/.test(s))return 1;if(/세\s?번|셋째|3등/.test(s))return 2;return -1}

function pickLast(s){if(!LAST.length)return -1;let m=s.match(/(\d)\s*번/);if(m)return +m[1]-1;if(/첫\s?번|첫째|맨\s?위/.test(s))return 0;if(/두\s?번|둘째/.test(s))return 1;if(/세\s?번|셋째/.test(s))return 2;if(/(거기|그\s?집|그\s?곳|그\s?가게)/.test(s))return 0;return -1}
function followUp(raw){if(!/(예약|자리|웨이팅|가는|길|갈게|간다|가자|가요|열어|여기로|거기로)/.test(raw))return '';const i=pickLast(raw);if(i<0||i>=LAST.length)return '';const nm=LAST[i],k=nm+(AREA&&nm.indexOf(AREA)<0?' '+AREA:''),rv=/(예약|자리|웨이팅)/.test(raw),go=/(가는|길|어떻게|가자|갈게|간다|가요)/.test(raw);
 return bot('좋아요, <b>'+esc(nm)+'</b>'+(rv?' 예약 화면을 바로 열어 드릴게요. 날짜·인원 고르고 확정만 누르면 돼요.':(go?' 가는 길을 바로 열어 드릴게요.':' 바로 열어 드릴게요.')),
  act('🗓️',(rv?'네이버 예약하기':'네이버 지도에서 보기'),nm+' · 리뷰·영업시간·예약','https://map.naver.com/p/search/'+enc(k))+act('🧭','길찾기','카카오맵으로 가는 길','https://map.kakao.com/?q='+enc(k))+act('📞','전화·영업시간 확인','네이버 검색','https://search.naver.com/search.naver?query='+enc(k+' 전화번호')),'')}
function run(raw){raw=raw.trim().slice(0,300);if(!raw)return;q.value='';if(pend){const c=pend;pend=null;q.placeholder=q.dataset.ph||q.placeholder;return runCard(c,raw)}
 const h=store('am_asst_hist')||[];store('am_asst_hist',[raw].concat(h.filter(x=>x!==raw)).slice(0,10));chips();
 try{fetch(AIURL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lg:raw.slice(0,200),it:(pend?'card':'')}),keepalive:true}).catch(()=>{})}catch(_){}
 {const g=buyFollow(raw);if(g){log.insertAdjacentHTML('beforeend','<div class="as-me"><span>'+esc(raw)+'</span></div>'+g);down();return}}
 {const f=followUp(raw);if(f){log.insertAdjacentHTML('beforeend','<div class="as-me"><span>'+esc(raw)+'</span></div>'+f);down();return}}
 const it=intent(raw);let out=render(raw,it);
 let ask=null,srch=0;
 if(it.t==='shop'){ask='한국 온라인 쇼핑몰에서 "'+it.q+'" 지금 가장 싼 상품 3개를 찾아 줘. 표(|)는 쓰지 말고 반드시 한 줄에 하나씩 이 모양으로만 써: 1. 판매처 — 정확한 상품명(용량·구성 포함) — 가격원 — 배송비. 판매처는 쿠팡·네이버 스마트스토어 가게 이름·G마켓·11번가·SSG닷컴·롯데ON·옥션·다나와 중 실제 파는 곳. 그 아래에 한 줄로 가장 싼 이유나 개당 가격을 짧게 덧붙여.';srch=2}
 else if(it.t==='cs'){ask='다음 상황으로 회사 고객센터나 민원창에 바로 붙여 넣을 글을 써 줘. 정중하지만 단호하게, 원하는 해결(환불·교환·사과 등)과 기한을 분명히. 그 아래에 이 회사 고객센터 전화번호를 찾으면 "고객센터: 번호" 한 줄로 적고, 전화할 때 읽을 30초 통화 대본도 짧게 붙여 줘. 상황: '+raw;srch=1}
 else if(it.t==='cancel'){ask='"'+(it.q||raw)+'" 해지(또는 탈퇴)하는 방법을 앱과 웹 순서로 3~5단계로 짧게 알려 줘. 남은 기간 환불 여부도. 고객센터 번호를 알면 "고객센터: 번호" 한 줄로.';srch=1}
 else if(it.t==='place'){AREA=(it.q.match(/^[가-힣]+(시|군|구|동|역)?/)||[''])[0];ask='"'+it.q+'" 실제 가게 3곳을 찾아서 가게 이름·특징 한 줄·위치(동)·대표 메뉴와 가격을 목록으로 알려 줘.';srch=1}
 else if(it.t==='weather'){ask=((it.place||'서울')+' '+(it.when||'오늘'))+' 날씨를 기온·비나 눈·미세먼지 위주로 짧게 알려 줘.';srch=1}
 else if(it.t==='quote'){ask=it.q+' 지금 시세를 숫자로 짧게 알려 줘. 기준 시각도.';srch=1}
 if(it.t==='trans'){const L={en:'영어',ja:'일본어','zh-CN':'중국어',ko:'한국어'}[it.tk];ask='다음 말을 '+L+'로 자연스럽게 번역해 줘. 번역문만, 필요하면 한글 발음을 괄호로: '+it.tx}
 if(!out){srch=/(찾아|추천|어디|알려|맛집|가게|가격|얼마|최저|싼|후기|리뷰|영업|전화번호|주소|오늘|요즘|최신|뉴스)/.test(raw)?1:0;ask=raw+'\n\n(답하는 방법: 너는 AI만렙 비서다. "할 수 없다", "직접 하세요", "검색창에 입력해 보세요" 같은 말은 하지 마. 바로 할 수 있는 방법과 들어갈 사이트를 짧게 알려 주고, 말이 짧거나 막연해도 되묻지 말고 가장 흔한 경우로 가정해서 바로 답해. [장소명] 같은 빈칸은 쓰지 마.)';out=''}
 const aid=ask?'ai'+Date.now():null;
 if(aid)out=aiSlot(aid)+(out?out.replace('<div class="as-bot">','<div class="as-bot"><p class="as-say" style="font-size:13px;color:var(--sub)">더 보기</p>'):'');
 log.insertAdjacentHTML('beforeend','<div class="as-me"><span>'+esc(raw)+'</span></div>'+out);
 if(aid)fillAI(aid,ask,srch,it.t);
 down();

}
try{if(/^\/assistant\//.test(location.pathname)){const u=new URLSearchParams(location.search).get('q');if(u)run(u)}}catch(e){}

/* ---------- 홈 화면 설치 ---------- */
let dp=null;window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();dp=e});
$('#as-inst').onclick=async()=>{if(dp){dp.prompt();try{await dp.userChoice}catch(e){}dp=null;return}
 const ios=/iphone|ipad|ipod/i.test(navigator.userAgent);log.insertAdjacentHTML('beforeend',bot(ios?'아이폰: 아래쪽 <b>공유 버튼(□↑)</b> → <b>홈 화면에 추가</b>를 누르세요.':'브라우저 메뉴(⋮) → <b>홈 화면에 추가</b> 또는 <b>앱 설치</b>를 누르세요.',''));log.lastElementChild.scrollIntoView({behavior:'smooth',block:'nearest'})};
/* ---------- 말로 하기 ---------- */
const SR=window.SpeechRecognition||window.webkitSpeechRecognition,mic=$('#as-mic');
if(!SR){mic.title='이 브라우저는 말로 하기를 지원하지 않아요';mic.onclick=()=>{q.placeholder='이 브라우저는 말로 하기를 지원하지 않아요. 글로 입력해 주세요.';q.focus()}}
else{let rec=null,heard='';mic.onclick=()=>{if(rec){rec.stop();return}
 rec=new SR();rec.lang='ko-KR';rec.interimResults=true;rec.maxAlternatives=1;heard='';
 rec.onresult=ev=>{heard=Array.from(ev.results).map(r=>r[0].transcript).join('');q.value=heard};
 rec.onerror=ev=>{q.placeholder=ev.error==='not-allowed'?'마이크 사용을 허용해 주세요':'잘 못 들었어요. 다시 눌러 말해 주세요'};
 rec.onend=()=>{mic.classList.remove('on');rec=null;if(heard.trim())run(heard)};
 mic.classList.add('on');q.value='';q.placeholder='듣고 있어요… 말씀하세요';try{rec.start()}catch(e){mic.classList.remove('on');rec=null}}}
})();
