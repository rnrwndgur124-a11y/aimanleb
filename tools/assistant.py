#!/usr/bin/env python3
"""AI만렙 AI 비서(/assistant/): 말하거나 입력하면 알아듣고, 해당 서비스 화면까지 열어 준다.
회장님 결정(2026-12-11): 「열어주기까지만」 — 예약·결제·주문은 이용자가 직접. 로그인 정보는 받지 않는다.
python3 tools/assistant.py  (저장소 루트에 assistant/index.html, 메뉴 링크, sitemap 추가)"""
import os, re, html, json, datetime, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
T = open('tools/_tpl.html', encoding='utf-8').read()
HEAD = T[:T.find('<main>')]; FOOT = T[T.find('</main>'):]
E = lambda s: html.escape(s, quote=True)
TODAY = datetime.date.today().isoformat()
URL = 'https://aimanleb.com/assistant/'
TITLE = 'AI 비서 — 말하면 찾아서 화면까지 열어 드려요 (최저가·맛집·길찾기·일정) | AI만렙'
DESC = '“김치 제일 싼 거”, “강남역 파스타 맛집”, “내일 3시 치과 일정”처럼 말하거나 입력하면 AI만렙 비서가 알아듣고 쇼핑·지도·캘린더 화면을 바로 열어 줘요. 주문·예약은 내가 직접.'

h = HEAD
h = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + '</title>', h, count=1)
h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + E(DESC) + '">', h, 1)
h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + URL + '">', h, 1)
h = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + E(TITLE) + '">', h, 1)
h = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + E(DESC) + '">', h, 1)
h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + URL + '">', h, 1)
h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps({
    '@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'AI만렙 AI 비서', 'url': URL, 'applicationCategory': 'UtilitiesApplication',
    'operatingSystem': 'Web', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW'}, 'description': DESC}, ensure_ascii=False) + '</script>', h, 1, flags=re.S)

CSSX = r'''<style>
.asst{max-width:760px;margin:0 auto}
.asst h1{font-size:28px;margin:8px 0 6px}
.asst .as-lead{color:var(--sub);margin:0 0 14px;line-height:1.6}
.asst .as-bar{display:flex;gap:8px;align-items:stretch;position:sticky;top:8px;z-index:5}
.asst .as-bar input{flex:1;font-size:18px;padding:14px 16px;border-radius:16px;border:2px solid var(--brand);background:var(--card);color:var(--tx);min-width:0}
.asst .as-bar button{border:0;border-radius:16px;padding:0 16px;font-size:18px;font-weight:800;cursor:pointer}
.asst #as-mic{background:var(--bg2);color:var(--tx);border:2px solid var(--ln);font-size:22px}
.asst #as-mic.on{background:#e5484d;color:#fff;border-color:#e5484d;animation:pl 1s infinite}
@keyframes pl{50%{opacity:.6}}
.asst #as-go{background:#f5b301!important;color:#111!important}
.asst .as-ex{margin:12px 0 4px}.as-chat{border:1px solid #262b36;border-radius:20px;background:#0b0d12;overflow:hidden;display:flex;flex-direction:column;margin:0 0 10px}.asst .as-chat .as-log{border:0!important;border-radius:0!important;margin:0!important;background:transparent!important;height:400px;padding:14px 12px 10px}.asst .as-chat .as-bot,.asst .as-chat .as-me+.as-bot{position:relative;margin:18px 0 0 42px!important;max-width:calc(100% - 52px)}.asst .as-chat .as-bot::before{content:'AI만렙 비서';display:block!important;position:absolute;top:-18px;left:2px;font-size:12px;color:#9aa0ab;background:none;width:auto;height:auto}.asst .as-chat .as-bot::after{content:'';position:absolute;left:-42px;top:-16px;width:34px;height:34px;border-radius:12px;background:url(/assets/logo.svg) center/cover no-repeat}.asst .as-chat .as-bot+.as-bot{margin-top:6px!important}.asst .as-chat .as-bot+.as-bot::before,.asst .as-chat .as-bot+.as-bot::after{display:none!important}.asst .as-chat .as-me{margin:4px 0 0!important}.asst .as-chat .as-me span{border-radius:18px 18px 4px 18px!important;padding:9px 14px}.as-dots{display:inline-flex;gap:4px;padding:4px 2px}.as-dots i{width:7px;height:7px;border-radius:50%;background:#9aa0ab;animation:asd 1s infinite}.as-dots i:nth-child(2){animation-delay:.15s}.as-dots i:nth-child(3){animation-delay:.3s}@keyframes asd{0%,60%,100%{opacity:.25;transform:translateY(0)}30%{opacity:1;transform:translateY(-3px)}}.asst .as-chat .as-hot{display:flex!important;gap:6px;overflow-x:auto;padding:8px 10px;margin:0!important;border-top:1px solid #1d212b;scrollbar-width:none}.asst .as-chat .as-hot::-webkit-scrollbar{display:none}.asst .as-chat .as-hot-t,.asst .as-chat .as-hot button em{display:none!important}.asst .as-chat .as-hot button{flex:none;display:inline-block!important;min-height:0!important;padding:7px 13px!important;font-size:14px!important;font-weight:600!important;border-radius:99px!important;border:1px solid #303644!important;background:#151820!important}.asst .as-chat .as-bar,.asst .as-chat #as-f{position:static!important;display:flex!important;flex-wrap:nowrap!important;align-items:center;gap:6px;padding:8px 8px 10px!important;background:#151820;border-top:1px solid #232733;margin:0!important}.asst .as-chat #as-f input#as-q{flex:1 1 auto!important;min-width:0;height:44px!important;min-height:44px!important;padding:0 16px!important;font-size:16px!important;border-radius:22px!important;border:1px solid #303644!important;background:#0b0d12!important;color:#fff}.asst .as-chat #as-f #as-mic{flex:none!important;width:44px!important;height:44px!important;min-height:44px!important;padding:0!important;border-radius:50%!important;background:transparent!important;border:0!important;font-size:18px!important}.asst .as-chat #as-f #as-go{flex:none!important;width:44px!important;height:44px!important;min-height:44px!important;padding:0!important;border-radius:50%!important;font-size:20px!important;font-weight:800}.asst .as-chat .as-act{padding:9px 11px;gap:10px;border-radius:12px;background:#151820;border-color:#2a2f3a}.asst .as-chat .as-act i{font-size:18px;width:24px}.asst .as-chat .as-act b{font-size:14px;line-height:1.35}.asst .as-chat .as-act small{font-size:12px;line-height:1.35}.asst .as-chat .as-bot .as-say{font-size:15px;line-height:1.55}@media(max-width:560px){.asst .as-chat .as-log{height:380px;padding:12px 8px 8px}}html.as-w .asst .as-chat .as-log{height:calc(100vh - 250px)}.asst .as-chat .as-bot,.asst .as-chat .as-me+.as-bot{margin:30px 0 0 0!important;max-width:100%!important;width:100%;box-sizing:border-box}.asst .as-chat .as-bot.as-think{width:auto}.asst .as-chat .as-bot::before{top:-22px;left:30px}.asst .as-chat .as-bot::after{left:0;top:-26px;width:24px;height:24px;border-radius:8px}.asst .as-chat .as-me+.as-bot::before{display:block!important;content:'AI만렙 비서'!important;background:none!important;width:auto!important;height:auto!important;top:-22px!important;left:30px!important}.as-picks{display:flex;flex-direction:column;gap:6px;margin:10px 0 2px}.as-pk-t{margin:0 0 2px;font-size:13px;color:#9aa0ab}.as-pick,.as-fu button{display:flex;align-items:center;gap:8px;width:100%;text-align:left;font:inherit;font-size:15px;font-weight:600;color:#eceef2;background:#151820;border:1px solid #2a2f3a;border-radius:12px;padding:10px 12px;cursor:pointer}.as-pick i{font-style:normal;width:22px;text-align:center}.as-pick:hover,.as-pick:focus-visible,.as-fu button:hover,.as-fu button:focus-visible{border-color:#f5b301;outline:none}.as-fu{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}.as-fu button{width:auto;font-size:14px;padding:7px 12px;border-radius:99px}
.asst .as-log{background:#0b0d12;border:1px solid #232733;border-radius:16px;padding:14px 12px;height:360px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;margin:0 0 12px;overscroll-behavior:contain}.asst .as-log>*{flex:none}.asst .as-me{margin:0!important;text-align:right}.asst .as-me span{background:#f5b301!important;color:#111!important;border-radius:16px 16px 4px 16px!important;font-weight:600;max-width:82%}.asst .as-bot,.asst .as-me+.as-bot{align-self:flex-start;max-width:90%;background:#1c2029!important;border:0!important;border-radius:4px 16px 16px 16px!important;padding:10px 13px!important;min-height:0!important;color:#eceef2}.asst .as-me+.as-bot::before{display:none!important}.asst .as-bot .as-say{margin:0 0 6px;font-size:15px}.asst .as-bot .as-note{font-size:13px;color:#9aa0ab;margin:4px 0 0}@media(max-width:560px){.asst .as-log{height:340px;padding:12px 8px}.asst .as-bot,.asst .as-me+.as-bot{max-width:96%}}html.as-w .asst .as-log{height:calc(100vh - 300px);min-height:300px}
.as-hd{margin:4px 0 14px}html body .asst p.as-hd1{color:#fff!important;-webkit-text-fill-color:#fff}html body .asst p.as-hd2{color:#9aa0ab!important}#as-f #as-go{background:#f5b301!important;color:#111!important;border:0!important}.as-hd1{margin:0;font-size:22px;font-weight:800;color:#fff!important;letter-spacing:-.02em;line-height:1.35}.as-hd2{margin:6px 0 0;font-size:14px;color:#9aa0ab!important;line-height:1.55}.as-hot{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:16px 0 8px}.as-hot-t{grid-column:1/-1;margin:0 0 2px;font-size:13px;font-weight:700;color:#9aa0ab;letter-spacing:.01em}.as-hot button{display:flex;flex-direction:column;align-items:flex-start;gap:2px;text-align:left;font-size:16px!important;font-weight:700;padding:12px 14px!important;border-radius:12px!important;border:1px solid #2a2f3a!important;background:#151820!important;color:#fff!important;cursor:pointer;transition:border-color .15s}.as-hot button em{font-style:normal;font-size:12px;font-weight:600;color:#f5b301}.as-hot button:hover,.as-hot button:focus-visible{border-color:#f5b301!important;outline:none}
@media(max-width:560px){.asst .as-bar{flex-wrap:wrap}.asst .as-bar input{flex:1 1 100%;font-size:17px}.asst #as-mic{flex:0 0 64px;height:48px}.asst #as-go{flex:1;height:48px}}
.asst .as-quota{margin:8px 2px 0;font-size:14px;color:var(--sub)}.asst .as-quota b{color:#f5b301}.asst .as-quota a{color:#f5b301;font-weight:700}
.asst .as-ans{font-size:16px;line-height:1.75;color:var(--tx)}
.asst .as-ex button{border:1px solid var(--ln);background:var(--card);color:var(--tx);border-radius:99px;padding:7px 12px;margin:4px 4px 0 0;font-size:14px;cursor:pointer}
.asst .as-log{margin:16px 0}
.asst .as-me{margin:18px 0 8px;text-align:right}
.asst .as-me span{display:inline-block;background:var(--brand);color:#fff;border-radius:16px 16px 4px 16px;padding:9px 14px;max-width:85%;text-align:left}
.asst .as-bot{background:var(--card);border:1px solid var(--ln);border-radius:16px 16px 16px 4px;padding:14px;line-height:1.6}
.asst .as-bot .as-say{margin:0 0 10px;font-weight:700}
.asst .as-acts{display:grid;gap:8px}
.asst .as-act{display:flex;align-items:center;gap:12px;border:1px solid var(--ln);border-radius:14px;padding:12px 14px;text-decoration:none;color:var(--tx);background:var(--bg2);cursor:pointer;font:inherit;text-align:left;width:100%}
.asst .as-act:hover{border-color:var(--brand)}
.asst .as-act i{font-style:normal;font-size:24px;width:32px;text-align:center}
.asst .as-act b{display:block}
.asst .as-act small{color:var(--sub)}
.asst .as-act em{margin-left:auto;font-style:normal;color:var(--brand);font-weight:800;white-space:nowrap}
.asst .as-note{font-size:13px;color:var(--mut);margin:10px 0 0}
.asst .as-ans{white-space:pre-wrap;background:var(--bg2);border-radius:12px;padding:12px;margin:8px 0}
.asst .as-sm{font-size:13px;color:var(--sub)}
.asst .as-can{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:10px 0}
.asst .as-can div{border:1px solid var(--ln);border-radius:12px;padding:10px;font-size:14px;background:var(--card)}
.asst .as-can b{display:block;margin-bottom:2px}
.asst .as-me+.as-bot{position:relative;padding-left:64px;min-height:56px}
.asst .as-me+.as-bot::before{content:'';position:absolute;left:12px;top:12px;width:42px;height:42px;background:url(/assets/manleb-bot.svg) center/contain no-repeat}
.asst .as-think::before{animation:mbj .8s ease-in-out infinite}
@keyframes mbj{50%{transform:translateY(-5px)}}
.asst .as-hero{display:flex;align-items:center;gap:14px;margin:6px 0 12px}
.asst .as-hero img{width:76px;height:76px;flex:none;animation:mbj 2.4s ease-in-out infinite}
.asst .as-bub{position:relative;background:var(--card);border:2px solid #f5b301;border-radius:18px;padding:10px 14px;font-weight:700;line-height:1.5}
.asst .as-bub::before{content:'';position:absolute;left:-9px;top:22px;border:8px solid transparent;border-right-color:#f5b301;border-left:0}
.asst .as-bub small{display:block;font-weight:500;color:var(--sub);font-size:13px}
@media (prefers-reduced-motion:reduce){.asst .as-hero img,.asst .as-think::before{animation:none}}
.asst .as-rule{border-left:4px solid var(--brand);padding:8px 12px;margin:16px 0;background:var(--bg2);border-radius:0 12px 12px 0;font-size:14px}
.asst .as-tabs{display:flex;gap:6px;overflow-x:auto;padding:2px 0 8px;margin:18px 0 4px;scrollbar-width:none}
.asst .as-tabs button{flex:none;border:1px solid var(--ln);background:var(--card);color:var(--tx);border-radius:99px;padding:8px 13px;font-size:14px;font-weight:700;cursor:pointer}
.asst .as-tabs button.on{background:#f5b301!important;color:#111!important;border-color:#f5b301}
.asst .as-cards{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:640px){.asst .as-cards{grid-template-columns:1fr}}
.asst .as-card{display:flex;gap:12px;align-items:flex-start;border:1px solid var(--ln);background:var(--card);border-radius:16px;padding:14px}
.asst .as-card>i{font-style:normal;font-size:30px;line-height:1;flex:none}
.asst .as-card b{display:block;font-size:16px;line-height:1.4}
.asst .as-card p{margin:4px 0 8px;color:var(--sub);font-size:14px;line-height:1.55}
.asst .as-card button{border:0;border-radius:99px;padding:7px 16px;font-weight:800;font-size:14px;cursor:pointer;background:#f5b301!important;color:#111!important}
.asst .as-more{display:block;text-align:center;margin:10px 0 0;font-weight:700}
</style>'''

JS = r'''(function(){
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
'''

import json as _json, importlib.util as _iu
_sp=_iu.spec_from_file_location('asst_cards','tools/asst_cards.py');_m=_iu.module_from_spec(_sp);_sp.loader.exec_module(_m)
_CARDJS = ("const CATS=" + _json.dumps(_m.CATS, ensure_ascii=False) + ",CARDS=" + _json.dumps(_m.CARDS, ensure_ascii=False) + ";" + r"""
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
""")
JS = JS.replace('/* ---------- 실행 ---------- */', _CARDJS + '/* ---------- 실행 ---------- */', 1)
VER = __import__('hashlib').md5(JS.encode()).hexdigest()[:8]
BODY = r'''<section class="asst">
<h1 style="font-size:24px">AI 비서 만렙이 <span class="as-sm">베타</span></h1><div class="as-hd"><p class="as-hd1">말만 하세요. 다 찾아 드릴게요</p><p class="as-hd2">쿠팡 최저가 · 맛집 예약 · 길찾기부터 나에게 맞는 AI까지, AI만렙 비서. 무료예요.</p></div><div class="as-log" id="as-log" aria-live="polite"><div class="as-bot"><p class="as-say">안녕하세요, AI만렙 비서예요. 사고 싶은 거, 가고 싶은 곳, 필요한 AI까지 말만 하세요. 바로 찾아 드릴게요.</p><div class="as-picks"><p class="as-pk-t">뭘 물어볼지 모르겠으면 하나 눌러 보세요</p><button type="button" class="as-pick" data-q="생수 2L, 배송비까지 합쳐서 제일 싼 거"><i>🛒</i>생수 2L, 배송비까지 합쳐서 제일 싼 거</button><button type="button" class="as-pick" data-q="강남역 점심 맛집 3곳 찾아 줘"><i>🍽️</i>강남역 점심 맛집 3곳 찾아 줘</button><button type="button" class="as-pick" data-q="서울 가는 고속버스 예매"><i>🚌</i>서울 가는 고속버스 예매</button><button type="button" class="as-pick" data-q="회의 미루자는 메일 정중하게 써 줘"><i>✉️</i>회의 미루자는 메일 정중하게 써 줘</button><button type="button" class="as-pick" data-q="&quot;감사합니다&quot; 일본어로"><i>🌏</i>&quot;감사합니다&quot; 일본어로</button><button type="button" class="as-pick" data-q="PPT 만들어 주는 AI 추천"><i>🤖</i>PPT 만들어 주는 AI 추천</button></div></div></div>

<form class="as-bar" id="as-f" autocomplete="off"><input id="as-q" type="text" placeholder="예: 생수 2L 최저가" enterkeyhint="send" aria-label="AI 비서에게 말하기"><button type="button" id="as-mic" title="말로 하기" aria-label="말로 하기">🎤</button><button id="as-go" type="submit">보내기</button></form>
<div class="as-hot" id="as-hot"><p class="as-hot-t">많이 찾는 최저가</p><button type="button" data-q="생수 2L 쿠팡 최저가"><span>생수 2L</span><em>최저가 보기</em></button><button type="button" data-q="화장지 30롤 쿠팡 최저가"><span>화장지 30롤</span><em>최저가 보기</em></button><button type="button" data-q="기저귀 쿠팡 최저가"><span>기저귀</span><em>최저가 보기</em></button><button type="button" data-q="에어팟 프로 쿠팡 최저가"><span>에어팟 프로</span><em>최저가 보기</em></button></div><p class="as-quota" id="as-quota"></p><div class="as-ex" id="as-ex"></div><p style="margin:8px 0 0"><button type="button" id="as-inst" class="as-act" style="width:auto;display:inline-flex"><i>📲</i><span><b>홈 화면에 설치</b><small>앱처럼 아이콘으로 열기</small></span></button></p>

<h2 id="cards">만렙이에게 맡길 수 있는 일</h2><p style="color:var(--sub);margin:0">고르고 「시작」을 누르면 만렙이가 바로 정리·계산해 드리고, 공식 사이트를 열어 드려요.</p><div id="as-cardbox"></div>
<h2>이렇게 말해도 돼요</h2>
<div class="as-can">
<div><b>🛒 최저가 찾기</b>“김치 제일 싼 거” → 네이버쇼핑·쿠팡·다나와·G마켓·11번가·SSG·롯데ON·옥션 검색 화면</div>
<div><b>🍝 맛집·가게</b>“강남역 파스타 맛집” → 네이버지도·카카오맵</div>
<div><b>🧭 길찾기</b>“서울역 가는 길” → 지도에서 목적지 열기</div>
<div><b>📅 일정 등록</b>“내일 오후 3시 치과” → 구글 캘린더·폰 캘린더에 넣기</div>
<div><b>🚄 기차</b>“KTX 예매” → 코레일·SRT 예매 화면</div>
<div><b>☀️ 날씨</b>“부산 날씨” → 오늘 날씨 바로 보기</div>
<div><b>▶️ 영상</b>“김치찌개 레시피 영상” → 유튜브 검색</div>
<div><b>🔤 번역</b>“감사합니다 영어로” → 파파고</div><div><b>📦 택배 조회</b>“택배 6012345678901” → 배송 상황</div><div><b>🏛️ 지원금 찾기</b>“받을 수 있는 지원금” → 보조금24·복지로</div><div><b>📈 시세</b>“달러 환율”, “코스피” → 지금 시세</div><div><b>🔮 운세</b>“오늘 운세”, “궁합” → AI 놀이터</div><div><b>🧮 계산</b>“35000*12” → 바로 답</div><div><b>✍️ 글쓰기</b>“일정 미루는 메일 써 줘” → AI가 바로 써 줘요</div>
</div>
<div class="as-rule"><b>약속 3가지</b><br>① 열어 주기까지만 해요. 주문·예약·결제 버튼은 내가 눌러요.<br>② 다른 서비스의 아이디·비밀번호를 받지 않아요.<br>③ 최근 요청은 이 기기에 저장돼요. AI 답이 필요할 때는 질문이 AI 회사(구글)로 보내지고, 서비스를 고치려고 질문 문장만 이름·주소·기기 정보 없이 30일 보관해요(긴 숫자는 가려요).</div>
<h2>자주 묻는 질문</h2>
<details><summary>앱을 깔아야 하나요?</summary><p>아니요. 이 페이지에서 바로 써요. 폰 브라우저 메뉴에서 “홈 화면에 추가”를 누르면 앱처럼 아이콘으로 열 수 있어요.</p></details>
<details><summary>말로 하기가 안 돼요.</summary><p>처음 한 번 마이크 사용을 허용해야 해요. 안드로이드 크롬에서 가장 잘 되고, 일부 브라우저는 말로 하기를 지원하지 않아 글로 입력해야 해요.</p></details>
<details><summary>정말 제일 싼 걸 골라 주나요?</summary><p>지금은 쇼핑몰 검색 화면을 열어 드리는 단계예요. 네이버쇼핑은 낮은 가격순으로 열려요. 배송비·옵션까지 따져 정확한 최저가를 골라 주는 기능은 준비 중이에요.</p></details>
<details><summary>돈이 드나요?</summary><p>무료예요. 글쓰기처럼 AI가 직접 답을 만드는 기능은 처음 쓸 때 무료 Puter 계정 로그인이 한 번 필요해요.</p></details>
</section>
<script src="/assets/asst.js?v=%%VER%%" defer></script>'''
BODY = BODY.replace('%%VER%%', VER)

open('assets/asst.js', 'w', encoding='utf-8').write(JS)

# 첫 화면 검색창 바로 밑: 홈에서 바로 쓰는 AI 비서 (회장님 12/11 「홈에 사람이 쓰게」)
HOMEBOX = ('<!--ASST-->' + CSSX + '<section class="asst" aria-label="AI 비서" style="max-width:720px;margin:4px auto 18px;border:1px solid #2a2f3a;border-radius:20px;padding:18px 16px 12px;background:#111419">'
  '<div class="as-hd"><p class="as-hd1">말만 하세요. 다 찾아 드릴게요</p><p class="as-hd2">쿠팡 최저가 · 맛집 예약 · 길찾기부터 나에게 맞는 AI까지, AI만렙 비서. 무료예요.</p></div><div class="as-log" id="as-log" aria-live="polite"><div class="as-bot"><p class="as-say">안녕하세요, AI만렙 비서예요. 사고 싶은 거, 가고 싶은 곳, 필요한 AI까지 말만 하세요. 바로 찾아 드릴게요.</p><div class="as-picks"><p class="as-pk-t">뭘 물어볼지 모르겠으면 하나 눌러 보세요</p><button type="button" class="as-pick" data-q="생수 2L, 배송비까지 합쳐서 제일 싼 거"><i>🛒</i>생수 2L, 배송비까지 합쳐서 제일 싼 거</button><button type="button" class="as-pick" data-q="강남역 점심 맛집 3곳 찾아 줘"><i>🍽️</i>강남역 점심 맛집 3곳 찾아 줘</button><button type="button" class="as-pick" data-q="서울 가는 고속버스 예매"><i>🚌</i>서울 가는 고속버스 예매</button><button type="button" class="as-pick" data-q="회의 미루자는 메일 정중하게 써 줘"><i>✉️</i>회의 미루자는 메일 정중하게 써 줘</button><button type="button" class="as-pick" data-q="&quot;감사합니다&quot; 일본어로"><i>🌏</i>&quot;감사합니다&quot; 일본어로</button><button type="button" class="as-pick" data-q="PPT 만들어 주는 AI 추천"><i>🤖</i>PPT 만들어 주는 AI 추천</button></div></div></div>'
  '<form class="as-bar" id="as-f" autocomplete="off" style="position:static"><input id="as-q" type="text" placeholder="예: 생수 2L 최저가" enterkeyhint="send" aria-label="AI 비서에게 말하기">'
  '<button type="button" id="as-mic" title="말로 하기" aria-label="말로 하기">🎤</button><button id="as-go" type="submit">보내기</button></form>'
  '<div class="as-hot" id="as-hot"><p class="as-hot-t">많이 찾는 최저가</p><button type="button" data-q="생수 2L 쿠팡 최저가"><span>생수 2L</span><em>최저가 보기</em></button><button type="button" data-q="화장지 30롤 쿠팡 최저가"><span>화장지 30롤</span><em>최저가 보기</em></button><button type="button" data-q="기저귀 쿠팡 최저가"><span>기저귀</span><em>최저가 보기</em></button><button type="button" data-q="에어팟 프로 쿠팡 최저가"><span>에어팟 프로</span><em>최저가 보기</em></button></div><p class="as-quota" id="as-quota"></p><div class="as-ex" id="as-ex"></div><button type="button" id="as-inst" hidden></button>'
  '<div id="as-cardbox" data-lim="6"></div>'
  '<script src="/assets/asst.js?v=' + VER + '" defer></script></section><!--/ASST-->')
_hp = 'index.html'
_hs = open(_hp, encoding='utf-8').read()
_hs = re.sub(r'<!--ASST-->.*?<!--/ASST-->', '', _hs, flags=re.S)
_hs = re.sub(r'<a [^>]*class="asmini"[^>]*>.*?</a>', '', _hs, flags=re.S)
_i = _hs.find('<form action="/search/"')
if _i >= 0:
    _j = _hs.find('</form>', _i) + len('</form>')
    _hs = _hs[:_j] + '<!--ASST--><a href="/assistant/" class="asmini" style="display:flex;align-items:center;gap:12px;max-width:720px;margin:10px auto 16px;padding:12px 16px;border:1px solid #2a2f3a;border-radius:14px;background:#111419;color:#eceef2;text-decoration:none"><img src="/assets/logo.svg" alt="" width="32" height="32" style="border-radius:9px;flex:none"><span style="flex:1;min-width:0;line-height:1.45"><b style="font-size:15px">AI만렙 비서</b><small style="display:block;font-size:13px;color:#9aa0ab">최저가·맛집·번역, 말로 물어보면 바로 찾아 줘요 · 무료</small></span><em style="font-style:normal;color:#f5b301;font-weight:800;flex:none">물어보기 ›</em></a><!--/ASST-->' + _hs[_j:]
    open(_hp, 'w', encoding='utf-8').write(_hs)
    print('assistant home box ok')
else:
    print('assistant home box: search form not found')

out = h + '<main><div class="wrap"><p class="crumb"><a href="/">홈</a> › AI 비서</p>' + CSSX + BODY + '</div>' + FOOT
os.makedirs('assistant', exist_ok=True)
open('assistant/index.html', 'w', encoding='utf-8').write(out)

# 메뉴: 🔍 다음에 🤖 AI 비서 (모든 html + 템플릿)
LINK = '<a href="/assistant/">🤖 AI 비서</a>'
SRCH = '<a href="/search/" aria-label="전체 검색" title="전체 검색">🔍</a>'
n = 0
for f in ['tools/_tpl.html'] + glob.glob('**/*.html', recursive=True):
    if f.startswith(('node_modules', '.git')):
        continue
    try:
        s = open(f, encoding='utf-8').read()
    except Exception:
        continue
    for _sr in (SRCH, '<a aria-label="전체 검색" href="/search/" title="전체 검색">🔍</a>'):
        if _sr in s and LINK not in s:
            s = s.replace(_sr, _sr + LINK, 1); open(f, 'w', encoding='utf-8').write(s); n += 1
print('assistant menu', n)

sm = open('sitemap.xml', encoding='utf-8').read()
if URL not in sm:
    open('sitemap.xml', 'w', encoding='utf-8').write(sm.replace('</urlset>', '<url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (URL, TODAY)))
print('assistant ok')

# /plus/ 만렙 플러스(월 1,200원) — 결제 대행(PG) 연결 전이라 결제 버튼은 '준비 중'으로 둔다(가짜 결제 금지)
PT = '만렙 플러스 — 30일 1,200원 · AI 비서 하루 100번 · 광고 없음 | AI만렙'
PD = 'AI만렙 AI 비서를 하루 100번, 광고 없이 쓰는 30일 1,200원 이용권. 자동 결제 없음.'
ph = HEAD
ph = re.sub(r'<title>.*?</title>', '<title>' + E(PT) + '</title>', ph, count=1)
ph = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + E(PD) + '">', ph, 1)
ph = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://aimanleb.com/plus/">', ph, 1)
ph = ph.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,follow">', 1)
PBODY = '''<style>.plus{max-width:760px;margin:0 auto}.plus h1{font-size:28px;margin:8px 0}.plg{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}@media(max-width:620px){.plg{grid-template-columns:1fr}}
.plc{border:1px solid var(--ln);border-radius:18px;padding:18px;background:var(--card)}.plc.on{border:2px solid #f5b301;box-shadow:0 0 0 4px rgba(245,179,1,.12)}.plc h2{margin:0 0 4px;font-size:20px}.plc .pr{font-size:30px;font-weight:900;margin:6px 0;border:0!important;background:none!important;padding:0!important;box-shadow:none!important}.plc .pr small{font-size:15px;color:var(--sub);font-weight:600}.plc ul{padding-left:18px;line-height:1.9;margin:8px 0}
.plb{display:block;width:100%;border:0;border-radius:14px;padding:14px;font-size:17px;font-weight:800;margin-top:10px;cursor:pointer;text-align:center;text-decoration:none}.plb.go{background:#f5b301!important;color:#111!important}.plb.off{background:var(--bg2)!important;color:var(--sub)!important;cursor:default}.plb.free{background:var(--bg2)!important;color:var(--tx)!important;border:1px solid var(--ln)}
.plbadge{display:inline-block;background:#f5b301;color:#111;font-size:12px;font-weight:800;border-radius:99px;padding:2px 9px;vertical-align:middle;margin-left:6px}
.plhero{display:flex;gap:12px;align-items:center;margin:8px 0 4px}.plhero img{width:64px;height:64px}
.plt{width:100%;border-collapse:collapse;margin:10px 0 18px;font-size:15px}.plt th,.plt td{border-bottom:1px solid var(--ln);padding:10px 6px;text-align:center}.plt th:first-child,.plt td:first-child{text-align:left}.plt td.y{color:#f5b301;font-weight:800}</style>
<section class="plus"><div class="plhero"><img src="/assets/manleb-bot.svg" alt="AI 비서 만렙이" width="64" height="64"><div><h1 style="margin:0">만렙 플러스</h1><p style="margin:4px 0 0;color:var(--sub)">AI 비서 만렙이를 매일 넉넉하게, 광고 없이</p></div></div>
<div class="plg"><div class="plc"><h2>무료</h2><div class="pr">0원</div><ul><li>AI 비서 <b>하루 20번</b></li><li>최저가·맛집·일정·번역·글쓰기</li><li>광고 있음</li></ul><a class="plb free" href="/assistant/">지금 무료로 쓰기</a></div>
<div class="plc on"><h2>만렙 플러스<span class="plbadge">추천</span></h2><div class="pr">1,200원 <small>/ 30일</small></div><ul><li>AI 비서 <b>하루 100번</b> (무료의 5배)</li><li><b>실시간 검색 답</b>: 가격·맛집·날씨</li><li><b>광고 없음</b></li><li>자동 결제 없음 — 30일 뒤 끝나요</li></ul>
<button type="button" class="plb off" disabled>💳 카드 결제 곧 열려요</button><p style="font-size:13px;color:var(--sub);margin:8px 0 0;line-height:1.6">카드·간편결제 연결 심사를 받고 있어요. 열리면 이 버튼에서 바로 결제할 수 있어요. 그 전에는 돈이 나가지 않아요. <a href="/refund/">환불 규정</a></p></div></div>
<h2>무료와 무엇이 다른가요?</h2>
<table class="plt"><tr><th></th><th>무료</th><th>플러스</th></tr><tr><td>AI 비서 하루 이용</td><td>20번</td><td class="y">100번</td></tr><tr><td>최저가·맛집·일정·번역</td><td>✓</td><td class="y">✓</td></tr><tr><td>실시간 검색 답</td><td>일부</td><td class="y">✓</td></tr><tr><td>광고</td><td>있음</td><td class="y">없음</td></tr></table>
<h2>자주 묻는 질문</h2><details><summary>무료 20번은 언제 다시 생겨요?</summary><p>매일 밤 12시(한국 시간)에 다시 20번이 생겨요.</p></details>
<details><summary>매달 자동으로 결제되나요?</summary><p>아니요. 한 번 결제하면 30일 동안 쓰고 끝나요. 더 쓰고 싶으면 그때 다시 결제하면 돼요.</p></details>
<details><summary>환불되나요?</summary><p>결제하고 7일 안에 플러스 기능을 쓰지 않았다면 전액 환불해 드려요. 자세한 내용은 <a href="/refund/">환불 규정</a>을 봐 주세요.</p></details>
<div style="margin-top:22px;font-size:13px;color:var(--sub);line-height:1.8;border-top:1px solid var(--ln);padding-top:12px"><b>판매자 정보</b><br>상호 영상떡상레이더 · 대표 국중혁 · 사업자등록번호 348-26-02083<br>주소 전북특별자치도 전주시 완산구 신촌2길 20, 3동 1506호<br>전화 070-4579-4427 · 이메일 rnrwndgur124@naver.com</div></section>'''
open('plus/index.html' if os.path.isdir('plus') else (os.makedirs('plus', exist_ok=True) or 'plus/index.html'), 'w', encoding='utf-8').write(
    ph + '<main><div class="wrap"><p class="crumb"><a href="/">홈</a> › 만렙 플러스</p>' + PBODY + '</div>' + FOOT)
print('plus ok')

FAB = ('<!--FAB--><style>@keyframes amfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}'
       '.am-fab{animation:amfloat 2.8s ease-in-out infinite}.am-fab:hover{animation-play-state:paused;filter:brightness(1.06)}'
       '.am-fab:focus-visible{outline:3px solid #fff;outline-offset:3px}@media(prefers-reduced-motion:reduce){.am-fab{animation:none}}'
       '@media(max-width:560px){.am-fab{right:12px!important;bottom:14px!important}}</style>'
       '<a href="/assistant/" class="am-fab" aria-label="AI 비서에게 물어보기" style="position:fixed;right:18px;bottom:20px;z-index:60;display:flex;align-items:center;gap:8px;'
       'background:#f5b301!important;color:#111!important;font-weight:800;text-decoration:none;border-radius:99px;padding:6px 16px 6px 6px;box-shadow:0 10px 26px rgba(0,0,0,.35),0 0 0 1px rgba(255,255,255,.15) inset;font-size:15px;line-height:1">'
       '<img src="/assets/logo.svg" alt="" width="34" height="34" style="width:34px;height:34px;border-radius:50%">AI 비서에게 물어보기</a><!--/FAB-->')
nf = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')) or f in ('assistant/index.html',):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    x = re.sub(r'<!--FAB-->.*?<!--/FAB-->', '', x, flags=re.S)
    if '</body>' not in x or ('noindex' in x[:3000] and '/plus/' not in f and 'refresh' in x[:600]):
        continue
    open(f, 'w', encoding='utf-8').write(x.replace('</body>', FAB + '</body>', 1)); nf += 1
print('assistant fab', nf)

# /refund/ 환불 규정 (토스페이먼츠 심사·전자상거래법 안내용)
RT = '환불 규정 — 만렙 플러스 이용권 | AI만렙'
rh = HEAD
rh = re.sub(r'<title>.*?</title>', '<title>' + E(RT) + '</title>', rh, count=1)
rh = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="AI만렙 만렙 플러스(30일 이용권 1,200원) 결제 취소·환불 규정.">', rh, 1)
rh = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://aimanleb.com/refund/">', rh, 1)
rh = rh.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,follow">', 1)
RBODY = '''<section style="max-width:760px;margin:0 auto;line-height:1.8"><h1>환불 규정</h1>
<p>AI만렙(이하 "회사")이 판매하는 <b>만렙 플러스 30일 이용권</b>(디지털 서비스, 1,200원)의 결제 취소와 환불 기준이에요.</p>
<h2>1. 상품</h2><ul><li>상품: 만렙 플러스 30일 이용권 — AI 비서 이용 한도 확대, 광고 제거, 아침 맞춤 요약</li><li>가격: 1,200원(부가세 포함)</li><li>제공: 결제가 끝나는 즉시 이용할 수 있어요. 실물 배송은 없어요.</li><li>이용 기간: 결제한 때부터 30일. 기간이 끝나면 자동으로 다시 결제되지 않아요.</li></ul>
<h2>2. 청약 철회(전액 환불)</h2><ul><li>결제한 날부터 <b>7일 이내</b>이고 만렙 플러스 기능(늘어난 AI 비서 한도)을 <b>한 번도 쓰지 않았다면</b> 전액 환불해 드려요.</li></ul>
<h2>3. 이용을 시작한 뒤의 환불</h2><ul><li>만렙 플러스 기능을 쓰기 시작했다면, 남은 날수만큼 날짜 비율로 계산해 환불해 드려요. 계산: 1,200원 × (남은 날수 ÷ 30)</li><li>결제 대행 수수료 등 실제로 든 비용은 뺄 수 있어요.</li></ul>
<h2>4. 환불이 어려운 경우</h2><ul><li>이용 기간 30일이 모두 지난 경우</li><li>이용 약관을 어겨 이용이 제한된 경우(이 경우에도 법이 정한 범위의 환불은 해 드려요)</li></ul>
<h2>5. 회사 사정으로 서비스를 못 쓴 경우</h2><ul><li>서비스 장애 등 회사 사정으로 24시간 넘게 쓰지 못했다면, 그 기간만큼 이용 기간을 늘려 드리거나 환불해 드려요.</li></ul>
<h2>6. 신청 방법</h2><ul><li>이메일 <a href="mailto:rnrwndgur124@naver.com">rnrwndgur124@naver.com</a>으로 결제한 이메일·결제 날짜·환불 사유를 보내 주세요.</li><li>확인 후 영업일 3일 안에 처리하고, 카드 결제는 카드사 사정에 따라 취소가 반영되기까지 3~7일이 걸릴 수 있어요.</li></ul>
<h2>7. 판매자 정보</h2><ul><li>상호: 영상떡상레이더 · 대표자: 국중혁 · 사업자등록번호: 348-26-02083</li><li>주소: 전북특별자치도 전주시 완산구 신촌2길 20, 3동 1506호</li><li>전화: 070-4579-4427 · 이메일: rnrwndgur124@naver.com</li></ul>
<p class="small" style="color:#888">시행일: 2026년 12월 11일. 이 규정에 없는 내용은 「전자상거래 등에서의 소비자보호에 관한 법률」 등 관련 법을 따라요.</p></section>'''
os.makedirs('refund', exist_ok=True)
open('refund/index.html', 'w', encoding='utf-8').write(rh + '<main><div class="wrap"><p class="crumb"><a href="/">홈</a> › 환불 규정</p>' + RBODY + '</div>' + FOOT)
print('refund ok')

# ===== 12/12 사업자정보 하단 + 만렙 플러스 구매 흐름(장바구니 → 주문서 → 토스 테스트 결제창) =====
BIZ = ('<!--BIZ--><p class="bizinfo" style="font-size:10px;line-height:1.5;opacity:.55;margin:4px 0">상호 영상떡상레이더 · 대표 국중혁 · 사업자등록번호 348-26-02083<br>'
       '주소 전북특별자치도 전주시 완산구 신촌2길 20, 3동 1506호 · 전화 070-4579-4427 · 이메일 rnrwndgur124@naver.com · '
       '<a href="/refund/">환불 규정</a> · <a href="/terms/">이용약관</a></p><!--/BIZ-->')
# 12/12 회장님: 주소·전화는 법상 꼭 필요한 곳(첫 화면·결제·환불·약관)에만. 나머지 페이지는 짧게.
BIZS = ('<!--BIZ--><p class="bizinfo" style="font-size:10px;line-height:1.5;opacity:.55;margin:4px 0">상호 영상떡상레이더 · 대표 국중혁 · 사업자등록번호 348-26-02083 · 이메일 rnrwndgur124@naver.com · '
        '<a href="/refund/">환불 규정·판매자 정보</a> · <a href="/terms/">이용약관</a></p><!--/BIZ-->')
nb = 0
for f in ['tools/_tpl.html'] + glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    y = re.sub(r'<!--BIZ-->.*?<!--/BIZ-->', '', x, flags=re.S)
    _full = f in ('index.html',) or f.startswith(('plus/', 'refund/'))
    if '<p>© 2026 AI만렙. All rights reserved.</p>' in y:
        y = y.replace('<p>© 2026 AI만렙. All rights reserved.</p>', (BIZ if _full else BIZS) + '<p>© 2026 AI만렙. All rights reserved.</p>', 1)
    if y != x:
        open(f, 'w', encoding='utf-8').write(y); nb += 1
print('bizinfo', nb)
FOOT2 = re.sub(r'<!--BIZ-->.*?<!--/BIZ-->', '', FOOT, flags=re.S).replace('<p>© 2026 AI만렙. All rights reserved.</p>', BIZ + '<p>© 2026 AI만렙. All rights reserved.</p>', 1)

TOSS_CK = 'test_gck_docs_Ovk5rk1EwkEbP0W43n07xlzm'  # 토스 결제위젯 '테스트' 클라이언트 키(공개용). 라이브 키로 바꿀 때 서버 승인(시크릿 키)도 같이 붙인다.
PRICE = 1200
def _page(path, title, body, extra_head=''):
    hh = HEAD
    hh = re.sub(r'<title>.*?</title>', '<title>' + E(title) + ' | AI만렙</title>', hh, count=1)
    hh = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://aimanleb.com/' + path + '">', hh, count=1)
    hh = hh.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,nofollow">', 1).replace('</head>', extra_head + '</head>', 1)
    os.makedirs(path, exist_ok=True)
    open(path + 'index.html', 'w', encoding='utf-8').write(hh + '<main><div class="wrap">' + body + '</div>' + (FOOT2 if path.startswith('plus/') else re.sub(r'<!--BIZ-->.*?<!--/BIZ-->', BIZS, FOOT2, flags=re.S)))
SHOPCSS = '''<style>.shop{max-width:720px;margin:0 auto}.shop h1{font-size:26px;margin:10px 0}.sbox{border:1px solid var(--ln);background:var(--card);border-radius:18px;padding:16px;margin:12px 0}
.sitem{display:flex;gap:14px;align-items:center}.sitem img{width:72px;height:72px;border-radius:14px;background:#2a2410;padding:6px;flex:none}.sitem b{font-size:17px;display:block}.sitem small{color:var(--sub)}
.srow{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--ln)}.srow:last-child{border:0}.stot{font-size:22px;font-weight:900}
.sbtn{display:block;width:100%;text-align:center;border:0;border-radius:14px;padding:15px;font-size:17px;font-weight:800;margin-top:10px;cursor:pointer;text-decoration:none}
.sbtn.y{background:#f5b301!important;color:#111!important}.sbtn.g{background:var(--bg2)!important;color:var(--tx)!important;border:1px solid var(--ln)}
.steps{display:flex;gap:6px;font-size:13px;color:var(--sub);margin:6px 0 4px}.steps b{color:#f5b301}
.testnote{background:#3a2f05;color:#ffe08a;border-radius:12px;padding:10px 12px;font-size:13px;margin:10px 0}
.shop label{display:block;font-weight:700;margin:10px 0 4px}.shop input[type=email]{width:100%;font-size:16px;padding:12px;border-radius:12px;border:1px solid var(--ln);background:var(--bg2);color:var(--tx)}</style>'''
ITEM = ('<div class="sitem"><img src="/assets/manleb-bot.svg" alt="만렙 플러스" width="72" height="72"><div><b>만렙 플러스 30일 이용권</b>'
        '<small>AI 비서 하루 100번 · 실시간 검색 답 · 광고 없음 · 자동 결제 없음</small></div></div>')
TESTNOTE = '<p class="testnote">지금은 카드사 심사 중이라 <b>테스트 결제창</b>이에요. 실제로 돈이 나가지 않고 이용권도 생기지 않아요. 심사가 끝나면 이 화면에서 바로 결제돼요.</p>'
_page('plus/cart/', '장바구니 — 만렙 플러스', SHOPCSS + '<section class="shop"><p class="crumb"><a href="/">홈</a> › <a href="/plus/">만렙 플러스</a> › 장바구니</p>'
      '<div class="steps"><b>① 장바구니</b> › ② 주문서 › ③ 결제</div><h1>🛒 장바구니</h1>'
      '<div class="sbox">' + ITEM + '<div style="margin-top:12px"><div class="srow"><span>수량</span><span>1개 (30일)</span></div><div class="srow"><span>상품 금액</span><span>1,200원</span></div>'
      '<div class="srow"><span>배송비</span><span>없음 (디지털 서비스)</span></div><div class="srow"><span>결제 예정 금액</span><span class="stot">1,200원</span></div></div></div>'
      '<a class="sbtn y" href="/plus/order/">비회원으로 구매하기</a><a class="sbtn g" href="/plus/">다른 상품 보기</a>'
      '<p style="font-size:13px;color:var(--sub);margin-top:10px">회원가입 없이 이메일만으로 구매할 수 있어요. 이용권은 결제한 기기·브라우저에 적용되고, 이메일로 영수증을 보내 드려요. <a href="/refund/">환불 규정</a></p></section>')
ORDER_JS = '''<script>
(async function(){const ck='%CK%',price=%P%,btn=document.getElementById('pay'),em=document.getElementById('em'),msg=document.getElementById('pmsg');
 try{const tp=TossPayments(ck);const w=tp.widgets({customerKey:TossPayments.ANONYMOUS});
  await w.setAmount({currency:'KRW',value:price});
  await Promise.all([w.renderPaymentMethods({selector:'#payment-method',variantKey:'DEFAULT'}),w.renderAgreement({selector:'#agreement',variantKey:'AGREEMENT'})]);
  btn.disabled=false;btn.textContent='1,200원 결제하기';
  btn.onclick=async()=>{const e=em.value.trim();if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(e)){msg.textContent='영수증 받을 이메일을 입력해 주세요.';em.focus();return}msg.textContent='';
   try{await w.requestPayment({orderId:'AM'+Date.now()+Math.random().toString(36).slice(2,8),orderName:'만렙 플러스 30일 이용권',successUrl:location.origin+'/plus/success/',failUrl:location.origin+'/plus/fail/',customerEmail:e})}catch(x){msg.textContent=x.message||'결제창을 열지 못했어요.'}}
 }catch(x){msg.textContent='결제창을 불러오지 못했어요. 잠시 뒤 새로고침해 주세요.'}})();
</script>'''.replace('%CK%', TOSS_CK).replace('%P%', str(PRICE))
_page('plus/order/', '주문서 — 만렙 플러스', SHOPCSS + '<section class="shop"><p class="crumb"><a href="/">홈</a> › <a href="/plus/">만렙 플러스</a> › 주문서</p>'
      '<div class="steps">① 장바구니 › <b>② 주문서</b> › ③ 결제</div><h1>📝 주문서</h1>' + TESTNOTE +
      '<div class="sbox"><b style="display:block;margin-bottom:10px">주문 상품</b>' + ITEM + '</div>'
      '<div class="sbox"><b>구매자 정보</b><label for="em">이메일 (영수증·이용 안내 받을 곳)</label><input id="em" type="email" placeholder="example@naver.com" autocomplete="email"></div>'
      '<div class="sbox"><div class="srow"><span>상품 금액</span><span>1,200원</span></div><div class="srow"><span>할인</span><span>0원</span></div><div class="srow"><span>최종 결제 금액</span><span class="stot">1,200원</span></div></div>'
      '<div class="sbox" style="padding:6px"><div id="payment-method"></div><div id="agreement"></div></div>'
      '<button type="button" id="pay" class="sbtn y" style="background:#f5b301;color:#111;opacity:1" disabled>결제창 불러오는 중…</button><p id="pmsg" style="color:#ff8a8a;font-size:14px;margin:8px 0 0"></p>'
      '<p style="font-size:13px;color:var(--sub)">결제는 토스페이먼츠가 처리해요. 30일 이용권이며 자동으로 다시 결제되지 않아요. <a href="/refund/">환불 규정</a></p></section>' + ORDER_JS,
      '<script src="https://js.tosspayments.com/v2/standard"></script>')
_page('plus/success/', '결제 완료', SHOPCSS + '<section class="shop"><div class="steps">① 장바구니 › ② 주문서 › <b>③ 결제</b></div><h1>✅ 결제 요청이 끝났어요</h1>' + TESTNOTE +
      '<div class="sbox"><div class="srow"><span>주문 번호</span><span id="oid">-</span></div><div class="srow"><span>금액</span><span id="amt">-</span></div></div>'
      '<a class="sbtn y" href="/assistant/">AI 비서로 가기</a></section><script>const u=new URLSearchParams(location.search);document.getElementById("oid").textContent=u.get("orderId")||"-";document.getElementById("amt").textContent=(+u.get("amount")||0).toLocaleString()+"원";</script>')
_page('plus/fail/', '결제 실패', SHOPCSS + '<section class="shop"><h1>결제가 끝나지 않았어요</h1><div class="sbox"><p id="fm">결제를 취소했거나 문제가 생겼어요. 돈은 나가지 않았어요.</p></div>'
      '<a class="sbtn y" href="/plus/order/">다시 결제하기</a></section><script>const m=new URLSearchParams(location.search).get("message");if(m)document.getElementById("fm").textContent=m+" (돈은 나가지 않았어요)";</script>')
# /plus/ 버튼 → 장바구니
_pp = open('plus/index.html', encoding='utf-8').read()
_pp = _pp.replace('<button type="button" class="plb off" disabled>💳 카드 결제 곧 열려요</button>', '<a class="plb go" href="/plus/cart/">🛒 장바구니에 담기 · 1,200원</a>')
_pp = _pp.replace('카드·간편결제 연결 심사를 받고 있어요. 열리면 이 버튼에서 바로 결제할 수 있어요. 그 전에는 돈이 나가지 않아요.', '지금은 카드사 심사 중이라 테스트 결제창이 열려요(돈이 나가지 않아요). 심사가 끝나면 바로 실제 결제가 돼요.')
open('plus/index.html', 'w', encoding='utf-8').write(_pp)
print('shop flow ok')

# ===== 12/12 회장님 「무엇이든 물어보세요 크게 · 한눈에 보기 빼고 직업별 AI 추천 · 그 밑에 내 유튜브 성공 사례 영상」 =====
import importlib.util as _iu2
_sv = _iu2.spec_from_file_location('success_videos', 'tools/success_videos.py'); _svm = _iu2.module_from_spec(_sv); _sv.loader.exec_module(_svm)
_fh = open('for/index.html', encoding='utf-8').read()
_roles = re.findall(r'<a class="rcard" href="(/for/[^"]+/)"><span>(.*?)</span><b>(.*?)</b>', _fh)
_RCSS = ('<style>.amrole{max-width:980px;margin:22px auto}.amrole h2{font-size:22px;margin:0 0 4px}.amrg{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:8px;margin:12px 0}'
         '.amrg a{display:flex;align-items:center;gap:8px;padding:12px;border:1px solid var(--ln);border-radius:14px;background:var(--card);text-decoration:none;color:var(--tx);font-weight:700;font-size:15px}'
         '.amrg a span{font-size:22px}.amrg a:hover{border-color:#f5b301}.amvid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 0}@media(max-width:700px){.amvid{grid-template-columns:1fr}}'
         '.amvid figure{margin:0}.amvid .fr{position:relative;padding-top:56.25%;border-radius:14px;overflow:hidden;background:#000}.amvid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}'
         '.amvid figcaption{font-size:14px;font-weight:700;margin-top:6px;line-height:1.5}</style>')
_ROLE = ('<section class="amrole" id="roles"><h2>👥 직업별 AI 추천</h2><p class="small" style="margin:0">내 직업을 누르면 그 일에 많이 쓰는 AI를 할 일별로 모아 보여 줘요.</p>'
         '<div class="amrg">' + ''.join('<a href="%s"><span>%s</span>%s</a>' % r for r in _roles[:16]) + '</div><a href="/for/" style="font-weight:700">직업 ' + str(len(_roles)) + '개 전체 보기 ›</a></section>')
_VID = ('<section class="amrole" id="success"><h2>🏆 AI로 성공한 사례</h2><p class="small" style="margin:0">AI만렙 운영자의 유튜브 채널 <a href="' + _svm.CHANNEL + '" target="_blank" rel="noopener">AI성공학</a>에서 혼자·작은 팀으로 AI를 써서 성공한 사례를 정리했어요.</p>'
        '<div class="amvid">' + ''.join('<figure><div class="fr"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="%s" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><figcaption>%s</figcaption></figure>' % (v, E(t), E(t)) for v, t in _svm.VIDEOS[:4])
        + '</div><a href="/success/" style="font-weight:700">성공 사례 글로 보기 ›</a> · <a href="' + _svm.CHANNEL + '" target="_blank" rel="noopener" style="font-weight:700">유튜브 채널 구독 ›</a></section>')
_hh = open('index.html', encoding='utf-8').read()
_hh = re.sub(r'<!--OWN-->.*?<!--/OWN-->', '<!--OWN-->' + _RCSS + _ROLE + _VID + '<!--/OWN-->', _hh, count=1, flags=re.S)
# 홈 AI 비서 칸 크게
_hh = _hh.replace('<!--ASST-->', '<!--ASST--><style>#as-f input#as-q{font-size:18px!important;padding:16px 16px!important;border:1px solid #3a4050!important;box-shadow:none!important;min-height:56px}#as-f input#as-q:focus{border-color:#f5b301!important;outline:none}#as-f #as-go,#as-f #as-mic{min-height:64px;font-size:19px!important}.asst .as-bub{font-size:19px}@media(max-width:560px){#as-f input#as-q{font-size:18px!important}}</style>', 1)
open('index.html', 'w', encoding='utf-8').write(_hh)
print('home roles+videos', len(_roles), len(_svm.VIDEOS))

# ===== 12/12 측정: 클라우드플레어 웹 분석(쿠키 없음) 전 페이지 + 결제 단계 이용 수 =====
CFWA = "<!--CFWA--><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"9de4320bcaa4492886ebc192f36cdadf\"}'></script><!--/CFWA-->"
EVJS = "<script>try{fetch('https://aimanleb-ai.rnrwndgur124.workers.dev/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ev:'%s'}),keepalive:true}).catch(function(){})}catch(e){}</script>"
for _pth, _e in [('plus/index.html', 'plus'), ('plus/cart/index.html', 'cart'), ('plus/order/index.html', 'order')]:
    _x = open(_pth, encoding='utf-8').read()
    _x = re.sub(r'<!--EV-->.*?</script>', '', _x, flags=re.S)
    if True:
        _x = _x.replace('</body>', '<!--EV-->' + EVJS % _e + '</body>', 1); open(_pth, 'w', encoding='utf-8').write(_x)

# ===== 첫 화면 「오늘」 카드: 매일 바뀌는 것(AI 소식 3·새 AI 3·오늘의 AI 한 수) — 다시 오게 (12/12) =====
try:
    import importlib.util as _tu
    _sa = _tu.spec_from_file_location('aidb_t', 'tools/aidb.py'); _ma = _tu.module_from_spec(_sa); _sa.loader.exec_module(_ma)
    _sg = _tu.spec_from_file_location('aig_t', 'tools/aiguide.py'); _mg = _tu.module_from_spec(_sg); _sg.loader.exec_module(_mg)
    _TN = {t[0]: t[1] for t in _ma.TOOLS}
    _new = [t for t in sorted(_ma.TOOLS, key=lambda t: t[10], reverse=True) if os.path.isdir('tool/' + t[0])][:3]
    def _nd(n):
        m = re.search(r'(\d+)월\s*(\d+)일', n.get('date', ''))
        return (int(m.group(1)) % 12 + (100 if int(m.group(1)) == 12 else 0), int(m.group(2))) if m else (0, 0)
    _nw = sorted(json.load(open('news/items.json', encoding='utf-8'))[:15], key=_nd, reverse=True)[:3]
    _fam = ['chatgpt','claude','gemini','perplexity','notebooklm','wrtn','gamma','vrew','canva','clova-note','lilys','deepl','papago','suno','midjourney','cursor','copilot','grok','napkin','gemini-gem','felo','genspark','liner','gamma-app','capcut','miricanvas','typecast','elevenlabs','heygen','kling','runway','ideogram','notion-ai','zapier','perplexity-pages','chatgpt-voice','google-ai-mode','naver-ai-briefing','adot','getgpt']
    _tips = [[k, _TN[k], _mg.G[k]['q']] for k in _fam if k in _mg.G and k in _TN and os.path.isdir('tool/' + k) and _mg.G[k].get('q')]
    def _e(x): return html.escape(str(x), quote=True)
    _td = ('<!--TODAY--><section id="amtoday" style="max-width:720px;margin:0 auto 16px;border:1px solid #2a2f3a;border-radius:16px;background:#111419;padding:14px 16px;color:#eceef2">'
        '<p style="margin:0 0 10px;font-size:13px;color:#f5b301;font-weight:700" id="amtd-d">오늘</p><style>#amtoday #amtd-d{color:#f5b301!important}</style>'
        '<div style="display:grid;gap:12px">'
        '<div><b style="font-size:15px">📰 오늘의 AI 소식</b><ul style="margin:6px 0 0;padding:0;list-style:none;display:grid;gap:6px">'
        + ''.join('<li><a href="/news/" style="color:#eceef2;text-decoration:none;font-size:14px;line-height:1.5"><span style="color:#9aa0ab;font-size:12px">' + _e(n.get('date','')) + '</span> ' + _e(n.get('title','')) + '</a></li>' for n in _nw)
        + '</ul></div>'
        '<div><b style="font-size:15px">🆕 새로 들어온 AI</b><div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px">'
        + ''.join('<a href="/tool/' + _e(t[0]) + '/" style="border:1px solid #2a2f3a;border-radius:99px;padding:6px 11px;font-size:13px;color:#eceef2;text-decoration:none;background:#151820">' + _e(re.sub(r'\s*\(.*?\)\s*$', '', t[1])) + '</a>' for t in _new)
        + '<a href="/new/" style="padding:6px 4px;font-size:13px;color:#f5b301;text-decoration:none">더 보기 ›</a></div></div>'
        '<div id="amtd-tip"></div></div>'
        '<script>(function(){try{var T=' + json.dumps(_tips, ensure_ascii=False).replace('</', '<\\/') + ';var n=new Date(Date.now()+324e5);'
        'var d=document.getElementById("amtd-d");d.textContent="오늘 "+(n.getUTCMonth()+1)+"월 "+n.getUTCDate()+"일 · 매일 바뀌어요";'
        'var k=Math.floor(n.getTime()/864e5)%T.length,t=T[k],e=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c]})};'
        'document.getElementById("amtd-tip").innerHTML="<b style=\\"font-size:15px\\">💡 오늘의 AI 한 수 · "+e(t[1])+"</b><p style=\\"margin:6px 0 8px;font-size:14px;line-height:1.6;color:#c9ced8\\">이렇게 물어보세요: “"+e(t[2])+"”</p>'
        '<button type=\\"button\\" id=\\"amtd-c\\" style=\\"border:0!important;border-radius:99px;padding:7px 13px;font-weight:700;background:#f5b301!important;color:#111!important;cursor:pointer\\">복사하기</button> <a href=\\"/tool/"+e(t[0])+"/\\" style=\\"font-size:13px;color:#f5b301;margin-left:6px\\">"+e(t[1])+" 쓰는 법 ›</a>";'
        'document.getElementById("amtd-c").onclick=function(){try{navigator.clipboard.writeText(t[2]);this.textContent="복사됐어요"}catch(_){}}}catch(_){}})();</script>'
        '</section><!--/TODAY-->')
    _hs2 = open('index.html', encoding='utf-8').read()
    _hs2 = re.sub(r'<!--TODAY-->.*?<!--/TODAY-->', '', _hs2, flags=re.S)
    _hs2 = re.sub(r'<section id="amtoday".*?</section>', '', _hs2, flags=re.S)
    _k2 = _hs2.find('<!--/ASST-->')
    if _k2 >= 0 and _tips:
        _k2 += len('<!--/ASST-->')
        _hs2 = _hs2[:_k2] + _td + _hs2[_k2:]
        open('index.html', 'w', encoding='utf-8').write(_hs2)
        print('today card ok', len(_tips), 'tips')
except Exception as _ex:
    print('today card skipped', _ex)

# ===== /start/ 유튜브에서 온 사람 첫 화면 =====
_sh = ('<style>.st{max-width:820px;margin:0 auto}.st h1{font-size:30px;line-height:1.35;margin:12px 0 6px}.st .lead{font-size:17px;color:var(--sub);line-height:1.7}'
       '.st .step{border:1px solid var(--ln);background:var(--card);border-radius:18px;padding:18px;margin:14px 0}.st .step h2{margin:0 0 6px;font-size:21px}.st .num{display:inline-block;background:#f5b301;color:#111;border-radius:99px;width:30px;height:30px;text-align:center;line-height:30px;font-weight:900;margin-right:8px}'
       '.st .go{display:inline-block;background:#f5b301!important;color:#111!important;font-weight:800;border-radius:14px;padding:12px 18px;text-decoration:none;margin-top:6px}.st .chips a{display:inline-block;border:1px solid var(--ln);border-radius:99px;padding:8px 13px;margin:4px 4px 0 0;text-decoration:none;color:var(--tx);font-weight:700;font-size:14px}</style>')
_sb = (_sh + '<section class="st"><p class="crumb"><a href="/">홈</a> › 시작하기</p>'
       '<h1>영상에서 본 것처럼,<br>나도 AI로 일을 줄여 보세요</h1>'
       '<p class="lead">혼자서 AI로 성과를 낸 사람들의 공통점은 「매일 하는 일 하나를 AI에 맡긴 것」에서 시작했다는 점이에요. 아래 3단계를 5분이면 해 볼 수 있어요. 가입 없이 무료예요.</p>'
       '<div class="step"><h2><span class="num">1</span>AI 비서에게 지금 한 가지 맡겨 보기</h2><p>말로 하거나 입력하면 바로 답해 줘요. 오늘 무료 20번.</p>'
       + HOMEBOX + '</div>'
       '<div class="step"><h2><span class="num">2</span>내 직업에 맞는 AI 고르기</h2><p>직업을 고르면 그 일에 많이 쓰는 AI를 할 일별로 보여 줘요.</p><div class="chips">'
       + ''.join('<a href="%s">%s %s</a>' % r for r in _roles[:12]) + '</div><a class="go" href="/for/">직업 전체 보기 ›</a></div>'
       '<div class="step"><h2><span class="num">3</span>성공한 사람들이 실제로 쓴 방법 보기</h2><p>영상 속 사례를 기사·본인 발표로 다시 확인해 글로 정리했어요.</p>'
       '<div class="amvid">' + ''.join('<figure><div class="fr"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="%s" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><figcaption>%s</figcaption></figure>' % (v, E(t), E(t)) for v, t in _svm.VIDEOS[:2])
       + '</div><a class="go" href="/success/">성공 사례 글 보기 ›</a></div>'
       '<div class="step"><h2>📬 매주 AI 소식 3줄, 무료로 받기</h2><p>새로 나온 AI와 돈 되는 활용법만 골라 매주 한 번 보내 드려요.</p><a class="go" href="https://maily.so/aimanleb" target="_blank" rel="noopener">무료 구독하기 ›</a> <a class="go" href="/free/" style="background:var(--bg2)!important;color:var(--tx)!important">무료 AI 모음 ›</a></div>'
       '</section>' + EVJS % 'start')
_page('start/', '시작하기 — 영상 보고 왔다면 여기서부터', _RCSS + _sb)
# /start/는 검색 노출 안 함(_page가 noindex). 전 페이지 측정 코드
nw = 0
for f in ['tools/_tpl.html'] + glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    y = re.sub(r'<!--CFWA-->.*?<!--/CFWA-->', '', x, flags=re.S)
    if '</body>' in y:
        y = y.replace('</body>', CFWA + '</body>', 1)
    if y != x:
        open(f, 'w', encoding='utf-8').write(y); nw += 1
print('cf web analytics', nw)
# 개인정보처리방침 3항에 한 줄
_pv = open('privacy/index.html', encoding='utf-8').read()
if 'cloudflareinsights' not in _pv.split('<h2>3. 방문 통계</h2>')[-1][:3000]:
    _pv = _pv.replace('<h2>4. 공개 채팅</h2>', '<p>페이지별 방문 수와 유입 경로를 보기 위해 클라우드플레어 웹 분석(Cloudflare Web Analytics)을 써요. 쿠키를 쓰지 않고 개인을 구별하지 않아요. AI 비서의 할 일 카드·결제 단계를 누른 횟수는 날짜별 숫자로만 세요.</p><h2>4. 공개 채팅</h2>', 1)
    open('privacy/index.html', 'w', encoding='utf-8').write(_pv)

# ===== 12/12 회장님 「결제(만렙 플러스) 홈에 잘 보이게」 =====
PLUSBAR = ('<!--PLUSBAR--><a href="/plus/" class="amplus" style="display:flex;align-items:center;gap:14px;max-width:720px;margin:0 auto 18px;padding:16px 18px;border-radius:18px;'
           'background:linear-gradient(90deg,#f5b301,#ffd54a)!important;color:#111!important;text-decoration:none;box-shadow:0 6px 20px rgba(245,179,1,.25)">'
           '<span style="font-size:34px;line-height:1">⭐</span><span style="flex:1;line-height:1.45"><b style="font-size:19px;display:block">만렙 플러스 — 30일 1,200원</b>'
           '<span style="font-size:14px">AI 비서 하루 100번 · 실시간 최저가·검색 답 · 광고 없음 · 자동 결제 없음</span></span>'
           '<span style="background:#111;color:#f5b301;font-weight:800;border-radius:12px;padding:10px 14px;white-space:nowrap">지금 보기 ›</span></a><!--/PLUSBAR-->')
_hh = open('index.html', encoding='utf-8').read()
# 12/12 회장님: 쿠팡 최저가 비서 알림(실제로 되는 것만)
SHOPBAR = ('<!--SHOPBAR--><div style="max-width:720px;margin:0 auto 14px;padding:16px 18px;border-radius:18px;border:2px solid #f5b301;background:#15120a;color:#fff;line-height:1.6">'
  '<b style="font-size:19px;color:#f5b301">🛒 쿠팡에서 살 거, 말만 하세요</b><br>'
  '<span style="font-size:16px">"생수 2L 제일 싼 거"처럼 물어보면 몇 초 만에 싼 상품부터 찾아 드려요.</span><br>'
  '<span style="font-size:14px;color:#ccc">지금은 베타예요. 계속 업데이트해서 <b style="color:#fff">제일 싼 상품 화면까지 한 번에</b> 열어 드릴게요. 앱도 만들고 있어요. 자주 써 주세요!</span><br>'
  '<a href="#as-q" onclick="var q=document.getElementById(\'as-q\');if(q){q.value=\'생수 2L 쿠팡 최저가\';q.focus();}return false;" style="display:inline-block;margin-top:10px;background:#f5b301;color:#111;font-weight:800;border-radius:12px;padding:10px 16px;text-decoration:none">지금 물어보기 ›</a>'
  '</div><!--/SHOPBAR-->')
_hh = re.sub(r'<!--SHOPBAR-->.*?<!--/SHOPBAR-->', '', _hh, flags=re.S)
_hh = re.sub(r'<!--PLUSBAR-->.*?<!--/PLUSBAR-->', '', _hh, flags=re.S)
_hh = re.sub(r'<a [^>]*class="amplus"[^>]*>.*?</a>', '', _hh, flags=re.S)
_hh = _hh.replace('<!--/ASST-->', '<!--/ASST-->' + PLUSBAR, 1)
open('index.html', 'w', encoding='utf-8').write(_hh)
# 모든 페이지 상단 메뉴: 🤖 AI 비서 다음에 ⭐ 플러스
PL = '<a href="/plus/" style="color:#f5b301;font-weight:800">⭐ 플러스</a>'
npl = 0
for f in ['tools/_tpl.html'] + glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    if LINK in x and PL not in x:
        open(f, 'w', encoding='utf-8').write(x.replace(LINK, LINK + PL, 1)); npl += 1
print('plus bar + menu', npl)

# ===== 12/12 회장님: AI 비서를 피클처럼 '그 창 안에서' 바로 쓰기 (페이지 이동 없이 전체 화면 창) =====
ASPANEL = r'''<!--ASPANEL--><style>
#am-asp{position:fixed;right:20px;bottom:20px;width:440px;height:min(640px,calc(100vh - 40px));z-index:2147483000;display:none;flex-direction:column;background:#0b0d12;border:1px solid #2a2f3a;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.55);transform:translateY(24px) scale(.98);opacity:0;transition:transform .22s ease,opacity .22s ease}
#am-asp.on{display:flex}#am-asp.up{transform:none;opacity:1}
@media(max-width:560px){#am-asp{left:8px;right:8px;bottom:8px;width:auto;height:min(78vh,640px)}}
#am-asp .asp-h{display:flex;align-items:center;gap:10px;padding:12px 12px 12px 14px;background:#151820;border-bottom:1px solid #232733;color:#fff}
#am-asp .asp-h img{width:42px;height:42px;border-radius:12px;display:block}
#am-asp .asp-n{flex:1;line-height:1.25}#am-asp .asp-n b{display:block;font-size:16px}#am-asp .asp-n small{font-size:12px;color:#ffb547}
#am-asp .asp-x{border:0;background:transparent;color:#cfd3da;font-size:22px;width:40px;height:40px;border-radius:12px;cursor:pointer}#am-asp .asp-x:hover{background:#232733}
#am-asp iframe{flex:1;width:100%;border:0;background:#0b0d12}
@media (prefers-reduced-motion:reduce){#am-asp{transition:none}}
</style><div id="am-asp" role="dialog" aria-modal="true" aria-label="AI 비서"><div class="asp-h"><img src="/assets/logo.svg" alt="AI만렙"><div class="asp-n"><b>AI만렙 비서</b><small>말만 하면 다 찾아 주는 AI 비서</small></div><button type="button" class="asp-x" aria-label="닫기">✕</button></div></div>
<script>(function(){var P=document.getElementById('am-asp');if(!P)return;var F=null,open=false;
function show(q){if(!F){F=document.createElement('iframe');F.title='AI 비서';F.allow='microphone';P.appendChild(F);}
var u='/assistant/?w=1'+(q?'&q='+encodeURIComponent(q):'');if(!F.src||q)F.src=u;
P.classList.add('on');requestAnimationFrame(function(){P.classList.add('up')});if(innerWidth<561)document.documentElement.style.overflow='hidden';
if(!open){open=true;try{history.pushState({asp:1},'')}catch(e){}}}
function hide(back){P.classList.remove('up');setTimeout(function(){P.classList.remove('on')},280);document.documentElement.style.overflow='';
if(open){open=false;if(back)try{history.back()}catch(e){}}}
P.querySelector('.asp-x').addEventListener('click',function(){hide(true)});
window.addEventListener('popstate',function(){if(open){open=false;hide(false)}});
window.amAsk=show;
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href="/assistant/"],a[href="https://aimanleb.com/assistant/"]');
if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();show();},true);})();</script><!--/ASPANEL-->'''
EMBED = r'''<!--ASEMBED--><script>if(/[?&]w=1/.test(location.search))document.documentElement.classList.add('as-w');</script>
<style>.am-fab{display:none!important}html.as-w header,html.as-w footer,html.as-w .crumb,html.as-w .am-fab,html.as-w .amplus,html.as-w #am-asp,html.as-w .amtop,html.as-w .amtab{display:none!important}
html.as-w.amapp body{padding-top:0!important;padding-bottom:0!important}html.as-w body{margin:0;background:#0b0d12!important}html.as-w main .wrap{padding:0!important;max-width:none!important}html.as-w .asst>*:not(.as-chat){display:none!important}html.as-w .asst{max-width:none!important;margin:0!important}html.as-w .asst .as-chat{position:fixed!important;inset:0;height:auto;border:0!important;border-radius:0!important;margin:0!important;z-index:50}html.as-w .asst .as-chat .as-log{flex:1;height:auto!important;min-height:0}html.as-w .nlb,html.as-w section:not(.asst){display:none!important}
html.as-w body{padding-bottom:0}html.as-w main .wrap{padding-top:6px}html.as-w .asst h1{font-size:22px}</style>
<script>document.addEventListener('DOMContentLoaded',function(){var m=location.search.match(/[?&]q=([^&]+)/);if(!m)return;var q=document.getElementById('as-q');if(!q)return;q.value=decodeURIComponent(m[1]);var g=document.getElementById('as-go');if(g)setTimeout(function(){g.click()},150);});</script><!--/ASEMBED-->'''
na = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    y = re.sub(r'<!--ASPANEL-->.*?<!--/ASPANEL-->', '', x, flags=re.S)
    y = re.sub(r'<!--ASEMBED-->.*?<!--/ASEMBED-->', '', y, flags=re.S)
    if f == 'assistant/index.html':
        y = y.replace('</head>', EMBED + '</head>', 1)
    elif '</body>' in y and 'href="/assistant/"' in y:
        y = y.replace('</body>', ASPANEL + '</body>', 1)
    if y != x:
        open(f, 'w', encoding='utf-8').write(y); na += 1
print('ai panel', na)

# ===== 12/12 회장님: 글자가 단어 중간에서 끊겨 아래로 내려가는 문제 → 전 페이지 단어 단위 줄바꿈 =====
KEEPALL = '<!--KEEPALL--><style>body,div,span,b,strong,a,button,label,small,em{word-break:keep-all;overflow-wrap:anywhere}pre,code,textarea,input{word-break:normal}html.amdk .home4 h1,html .home4 .herox h1{background:none!important;color:#fff!important;-webkit-text-fill-color:#fff!important}</style><!--/KEEPALL-->'
nk = 0
for f in ['tools/_tpl.html'] + glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    y = re.sub(r'<!--KEEPALL-->.*?<!--/KEEPALL-->', '', x, flags=re.S)
    if '</head>' in y:
        y = y.replace('</head>', KEEPALL + '</head>', 1)
    if y != x:
        open(f, 'w', encoding='utf-8').write(y); nk += 1
print('keepall', nk)

# 12/12 회장님: AI 비서 질문 익명 보관(30일) 알림
_pv = open('privacy/index.html', encoding='utf-8').read()
if 'AI 비서 질문 문장' not in _pv:
    _pv = _pv.replace('<h2>4. 공개 채팅</h2>', '<p><b>AI 비서 질문 문장</b>: 서비스를 고치려고 AI 비서에 입력한 문장과 날짜만 30일 보관한 뒤 자동으로 지워요. 인터넷 주소(IP)·기기 정보·이름은 함께 저장하지 않고, 전화번호·카드번호처럼 긴 숫자와 이메일 주소는 저장 전에 가려요. AI 답이 필요한 질문은 답을 만들려고 구글(제미나이)로 보내져요.</p><h2>4. 공개 채팅</h2>', 1)
    open('privacy/index.html', 'w', encoding='utf-8').write(_pv)

# ===== 12/12 회장님: 카톡 공유 미리보기·폰 주소창이 보라색 → 검정·황금으로 =====
no = 0
for f in ['tools/_tpl.html'] + glob.glob('**/*.html', recursive=True):
    if f.startswith(('.git', 'node_modules')):
        continue
    try:
        x = open(f, encoding='utf-8').read()
    except Exception:
        continue
    y = x.replace('/assets/og.jpg', '/assets/og3.jpg').replace('/assets/og2.jpg', '/assets/og3.jpg').replace('content="#5b4cf0"', 'content="#10131b"')
    if f == 'index.html':
        y = re.sub(r'<meta content="[^"]*" property="og:title"/>', '<meta content="AI만렙 — 할 일로 찾는 AI · AI 순위 · AI 비교" property="og:title"/>', y, count=1)
        y = re.sub(r'<meta content="[^"]*" property="og:description"/>', '<meta content="PPT·영상·그림·번역, 하고 싶은 일로 나한테 맞는 AI를 찾아 드려요. 한국어 지원·무료 여부·순위·비교까지 한곳에서." property="og:description"/>', y, count=1)
    if y != x:
        open(f, 'w', encoding='utf-8').write(y); no += 1
_mf = open('manifest.webmanifest', encoding='utf-8').read()
_mf2 = _mf.replace('"theme_color": "#5b4cf0"', '"theme_color": "#10131b"').replace('"background_color": "#0e1122"', '"background_color": "#0b0d12"')
if _mf2 != _mf:
    open('manifest.webmanifest', 'w', encoding='utf-8').write(_mf2)
print('og/theme fixed', no)

# ===== 첫 화면: 1등 사이트 구조(12/12 회장님 「1등 사이트처럼, AI 비서만 냅두고」) =====
# 순서: 제목+숫자 → 빠른 버튼 → 검색 → 할 일 칩 → 탭(새로 나온·인기·무료·한국어) AI 카드 목록 → 오늘 카드 → 숫자 줄 → 나머지
try:
    from bs4 import BeautifulSoup as _BS3
    import importlib.util as _hu
    _ha = _hu.spec_from_file_location('aidb_h', 'tools/aidb.py'); _hm = _hu.module_from_spec(_ha); _ha.loader.exec_module(_hm)
    _IDX = json.load(open('assets/ai-index.json', encoding='utf-8'))
    _ALL = [t for t in _hm.TOOLS if os.path.isdir('tool/' + t[0]) and t[0] in _IDX and not t[12]]
    _NT = len(_hm.TOOLS); _NK = len([d for d in os.listdir('task') if os.path.isdir('task/' + d)])
    _NN = len(json.load(open('news/items.json', encoding='utf-8')))
    def _he(x): return html.escape(str(x), quote=True)
    _today = datetime.date.today()
    def _ago(d):
        try:
            n = (_today - datetime.date.fromisoformat(d)).days
        except Exception:
            return ''
        return '오늘' if n <= 0 else ('어제' if n == 1 else '%d일 전' % n)
    def _card(t, show_age):
        v = _IDX[t[0]]; nm = re.sub(r'\s*\(.*?\)\s*$', '', t[1]); col = v[6] if len(v) > 6 and v[6] else '#f5b301'
        pr = {'Y': '무료', 'L': '부분 무료', 'N': '유료'}.get(t[4], '')
        bd = ('<em class="%s">%s</em>' % ('fr' if t[4] == 'Y' else '', pr) if pr else '') + ('<em>한국어</em>' if t[5] == 'Y' else '')
        ag = ('<span class="fag">%s 추가</span>' % _ago(t[10])) if show_age and t[10] else ''
        return ('<li><a href="/tool/%s/"><span class="fic" style="background:%s" aria-hidden="true">%s</span><span class="ftx"><b>%s</b>'
                '<small>%s</small><span class="fbd">%s%s</span></span><span class="fgo" aria-hidden="true">›</span></a></li>'
                % (_he(t[0]), _he(col), _he(nm[:1]), _he(nm), _he(v[2]), bd, ag))
    _new = sorted(_ALL, key=lambda t: t[10], reverse=True)[:10]
    _pop = _ALL[:10]
    _free = [t for t in _ALL if t[4] == 'Y'][:10]
    _kor = [t for t in _ALL if t[3] == '한국'][:10]
    _TABS = [('pop', '🔥 많이 쓰는', _pop, False, '/rank/', 'AI 순위 보기'), ('new', '🆕 새로 나온', _new, True, '/new/', '새로 나온 AI 전체'),
             ('free', '🆓 무료', _free, False, '/free/', '무료 AI 전체'), ('kor', '🇰🇷 국산 AI', _kor, False, '/lists/korean-ok/', '한국어 되는 AI 전체')]
    _TABS = [x for x in _TABS if x[2]]
    _QB = [('🖼️', '그림 만들기', '/task/image/'), ('🎬', '영상 만들기', '/task/video/'), ('✍️', '글쓰기', '/task/writing/'), ('📊', 'PPT', '/task/ppt/'),
           ('🌐', '번역', '/task/translate/'), ('🆓', '무료만 보기', '/free/')]
    _QB = [q for q in _QB if os.path.isdir(q[2].strip('/'))]
    _CH = [('엑셀', '/task/excel/'), ('PPT', '/task/ppt/'), ('영상 만들기', '/task/video/'), ('영어 공부', '/task/english/'), ('자막', '/task/subtitle/'),
           ('번역', '/task/translate/'), ('요약', '/task/summary/'), ('회의록', '/task/meeting/'), ('자기소개서', '/task/resume/'), ('블로그', '/task/blog/'), ('그림 만들기', '/task/image/')]
    _CH = [c for c in _CH if os.path.isdir(c[1].strip('/'))]
    _HCSS = ('<style id="amh3">'
             '.herox .hstat{margin:6px 0 14px;font-size:14px;color:#f5b301;font-weight:700}'
             '.amqb{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;margin:0 auto 14px;max-width:760px}'
             '.amqb a{display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border-radius:99px;background:#1b1f2b;border:1px solid #2a2f3a;color:#eceef2!important;text-decoration:none;font-weight:700;font-size:14px}'
             '.amqb a:hover,.amqb a:focus-visible{border-color:#f5b301;outline:none}'
             '.amgo{display:grid;grid-template-columns:1fr 1fr;gap:8px;max-width:760px;margin:0 auto 14px;text-align:left}@media(min-width:760px){.amgo{grid-template-columns:repeat(4,1fr)}}'
             '.amgo a{display:flex;flex-direction:column;gap:3px;padding:14px 12px;border-radius:16px;background:linear-gradient(160deg,#20242f,#151820);border:1px solid rgba(245,179,1,.35);color:#f6f3ea!important;text-decoration:none;min-height:104px}'
             '.amgo a:hover,.amgo a:focus-visible{border-color:#f5b301;outline:none;transform:translateY(-1px)}.amgo i{font-style:normal;font-size:24px;line-height:1}'
             '.amgo b{font-size:15.5px;line-height:1.35;margin-top:4px}.amgo small{font-size:12.5px;color:#a7aebc;line-height:1.4}'
             '.amch{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;max-width:760px;margin:12px auto 0;padding-bottom:2px}.amch::-webkit-scrollbar{display:none}'
             '.amch a{flex:none;padding:6px 12px;border-radius:99px;border:1px solid #2a2f3a;color:#c9cfdb!important;text-decoration:none;font-size:13px}.amch a:hover{border-color:#f5b301}'
             '.amfeed{max-width:760px;margin:18px auto;text-align:left;padding:0!important}.herox .hstat{text-align:center}.amfeed .tb{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;border-bottom:1px solid #232733;padding-bottom:8px}.amfeed .tb::-webkit-scrollbar{display:none}'
             '.amfeed .tb button{flex:none;border:1px solid #2a2f3a!important;background:transparent!important;color:#c9cfdb!important;border-radius:99px;padding:7px 13px;font-weight:700;font-size:14px;cursor:pointer}'
             '.amfeed .tb button[aria-selected=true]{background:#f5b301!important;border-color:#f5b301!important;color:#14110a!important}'
             '.amfeed ol{list-style:none;margin:6px 0 0;padding:0}.amfeed li+li{border-top:1px solid #1d212b}'
             '.amfeed li a{display:flex;align-items:center;gap:12px;padding:12px 4px;text-decoration:none;color:#eceef2!important}.amfeed li a:hover{background:#151820}'
             '.amfeed .fic{flex:none;width:42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:18px}'
             '.amfeed .ftx{flex:1;min-width:0}.amfeed .ftx b{font-size:16px}.amfeed .ftx small{display:block;color:#9aa0ab;font-size:13px;line-height:1.45;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
             '.amfeed .fbd{background:none!important;border:0!important;padding:0!important;box-shadow:none!important;display:flex;gap:5px;align-items:center;margin-top:4px;flex-wrap:wrap}.amfeed .fbd em{font-style:normal;font-size:11.5px;font-weight:700;padding:2px 8px;border-radius:99px;background:#232838;color:#c9cfdb}'
             '.amfeed .fbd em.fr{color:#7ee2a8}.amfeed .fag{font-size:11.5px;color:#f5b301}.amfeed .fgo{color:#5b6272;font-size:20px}'
             '.amfeed .mr{display:inline-block;margin-top:8px;color:#f5b301!important;font-weight:700;font-size:14px;text-decoration:none}'
             '.amh{font-size:20px;margin:22px 0 10px;color:#f6f3ea;text-align:left}.amh small{font-size:12.5px;color:#9aa0ab;font-weight:600;margin-left:8px}'
             '.amexp{max-width:1000px;margin:6px auto 0;text-align:left;padding:0!important}.amexp .eg{display:grid;gap:8px}@media(min-width:760px){.amexp .eg{grid-template-columns:repeat(3,1fr)}}'
             '.amexp .eg a{display:block;padding:14px;border-radius:14px;background:#151820;border:1px solid #2a2f3a;color:#eceef2!important;text-decoration:none}.amexp .eg a:hover{border-color:#f5b301}'
             '.amexp .k{font-size:11.5px;font-weight:800;color:#f5b301}.amexp b{display:block;font-size:15px;line-height:1.45;margin:5px 0}.amexp small{display:block;font-size:12.5px;color:#9aa0ab;line-height:1.45}'
             '.amexp .mr,.amf3 .mr{display:inline-block;margin-top:8px;color:#f5b301!important;font-weight:700;font-size:14px;text-decoration:none}'
             '.amf3{max-width:1000px!important;display:grid;gap:4px 22px}@media(min-width:900px){.amf3{grid-template-columns:repeat(3,1fr)}}.amf3>div{min-width:0}.amf3 ol{margin:0!important}'
             '.amgo{max-width:1000px!important}.herox .amh{max-width:1000px;margin-left:auto;margin-right:auto}'
             '.amcnt2{max-width:760px;margin:16px auto;display:flex;flex-wrap:wrap;gap:6px;justify-content:center}.amcnt2 a{padding:6px 11px;border-radius:10px;background:#151820;border:1px solid #232733;color:#c9cfdb!important;text-decoration:none;font-size:13px}.amcnt2 b{color:#f6f3ea}'
             '</style>')
    _GO = [('🎯', '30초 맞춤 AI 찾기', '질문 몇 개로 나에게 맞는 AI', '/find/'), ('🛠️', '할 일로 AI 찾기', '%d가지 업무·생활' % _NK, '/tasks/'),
           ('🧭', '직업별 AI 찾기', '119가지 직업', '/for/'), ('🤖', 'AI 비서 찾기', '일을 대신 해 주는 비서 앱', '/task/personal-agent/')]
    _GO = [g for g in _GO if os.path.isdir(g[3].strip('/'))]
    _GOH = ('<h2 class="amh">어떤 AI가 필요하세요?</h2><nav class="amgo" aria-label="나에게 맞는 AI 찾기">' + ''.join('<a href="%s"><i aria-hidden="true">%s</i><b>%s</b><small>%s</small></a>' % (_he(u), i, _he(t), _he(x)) for i, t, x, u in _GO) + '</nav>'
            '<a class="ambs" href="/boss/" style="display:flex;gap:10px;align-items:center;max-width:1000px;margin:0 auto 14px;padding:12px 14px;border-radius:14px;border:1px dashed rgba(245,179,1,.55);color:#f6f3ea!important;text-decoration:none;text-align:left;font-size:15px"><span style="font-size:22px" aria-hidden="true">🏪</span><span><b>가게 사장님이세요?</b> 리뷰 답글·홍보 글·공지·장부를 버튼 한 번에 — <b style="color:#f5b301">사장님 AI ›</b></span></a>')
    _QBH = '<nav class="amqb" aria-label="자주 하는 일">' + ''.join('<a href="%s"><span aria-hidden="true">%s</span>%s</a>' % (_he(u), i, _he(t)) for i, t, u in _QB) + '</nav>'
    _CHH = '<nav class="amch" aria-label="할 일 더 보기">' + ''.join('<a href="%s">%s</a>' % (_he(u), _he(t)) for t, u in _CH) + '<a href="/tasks/">전체 %d가지 ›</a></nav>' % _NK
    _tsrc = open('tools/taaft.py', encoding='utf-8').read()
    _TLX = re.findall(r"\('(/test/[^']+)', '([^']+)', '([^']+)'\)", _tsrc[_tsrc.find('_TL = ['):_tsrc.find('_tlb =')])
    _EXP = ('<section class="amexp" aria-labelledby="amexp-t"><h2 class="amh" id="amexp-t">🧪 직접 써 보고 비교했습니다<small>실험 %d편 · 매일 추가</small></h2><div class="eg">' % len(_TLX)
            + ''.join('<a href="%s"><span class="k">직접 실험</span><b>%s</b><small>%s</small></a>' % (_he(u), _he(t), _he(d)) for u, t, d in _TLX[:3])
            + '</div><a class="mr" href="/test/">실험 전체 보기 ›</a></section>')
    _COLS = [('🔥 요즘 많이 찾는 AI', _pop[:5], False, '/rank/', 'AI 순위'), ('🆓 무료로 쓰는 AI', [t for t in _ALL if t[4] == 'Y' and t[0] not in {x[0] for x in _pop[:5]} and t[0] not in {x[0] for x in _new[:5]}][:5], False, '/free/', '무료 AI 전체'), ('🆕 새로 등장한 AI', _new[:5], True, '/new/', '새로 나온 AI 전체')]
    _FD3 = ('<section class="amfeed amf3" aria-label="AI 목록">'
            + ''.join('<div><h2 class="amh">%s</h2><ol>%s</ol><a class="mr" href="%s">%s ›</a></div>' % (_he(h), ''.join(_card(t, a) for t in l), _he(u), _he(m)) for h, l, a, u, m in _COLS)
            + '</section>')
    _FD = ('<section class="amfeed" aria-label="AI 목록"><div class="tb" role="tablist">'

           + ''.join('<button type="button" role="tab" id="amt-%s" aria-controls="amp-%s" aria-selected="%s">%s</button>' % (k, k, 'true' if n == 0 else 'false', lb) for n, (k, lb, _l, _a, _u, _m) in enumerate(_TABS))
           + '</div>'
           + ''.join('<div role="tabpanel" id="amp-%s" aria-labelledby="amt-%s"%s><ol>%s</ol><a class="mr" href="%s">%s ›</a></div>' % (k, k, '' if n == 0 else ' hidden', ''.join(_card(t, a) for t in l), _he(u), _he(m)) for n, (k, lb, l, a, u, m) in enumerate(_TABS))
           + '<script>(function(){var b=document.querySelectorAll(".amfeed .tb button");b.forEach(function(x){x.addEventListener("click",function(){b.forEach(function(y){var on=y===x;y.setAttribute("aria-selected",on);var p=document.getElementById(y.getAttribute("aria-controls"));if(p)p.hidden=!on})})})})();</script></section>')
    _CNT = ('<nav class="amcnt2" aria-label="AI만렙 한눈에">'
            + ''.join('<a href="%s"><b>%s</b> %s</a>' % (u, n, t) for n, t, u in [(format(_NT, ','), 'AI', '/tools/'), (_NK, '할 일', '/tasks/'), (_NN, '최근 소식', '/news/'), ('119', '직업', '/for/')] )
            + '<a href="/events/">📅 행사</a><a href="/deals/">🎁 혜택</a><a href="/compare/">⚖️ 비교</a><a href="/submit/">➕ AI 등록</a></nav>')
    _H3 = open('index.html', encoding='utf-8').read()
    _b3 = _BS3(_H3, 'html.parser')
    _hx3 = _b3.select_one('.home4 > .wrap > .herox')
    if _hx3 is not None:
        for _old in _b3.select('a.ambs, section.amfeed, section.amexp, h2.amh, nav.amcnt2, nav.amqb, nav.amch, nav.amgo, p.hstat, style#amh3, style#amh2, section.amh2'):
            _old.decompose()
    if _hx3 is not None:
        _h1 = _hx3.find('h1'); _sub = _hx3.select_one('p.hsub'); _frm = _hx3.find('form', recursive=False)
        if _h1: _h1.string = '나에게 딱 맞는 AI 찾기'
        if _sub:
            _sub.string = 'AI를 몰라도 괜찮아요. %s개 AI 중 필요한 AI를 찾아드려요.' % format(_NT, ',')
            _sub.insert_after(_BS3('<p class="hstat">AI %s개 · 할 일 %d가지 · 매일 업데이트</p>' % (format(_NT, ','), _NK), 'html.parser'))
        for _pp in _hx3.find_all('p', recursive=False):
            if _pp.find('a', href=re.compile(r'^/task')):
                _pp.decompose()
        _hs3 = _hx3.select_one('p.hstat')
        _hs3.insert_after(_BS3(_HCSS, 'html.parser'))
        if _frm is not None:
            _frm.insert_after(_BS3(_CHH, 'html.parser'))
            _after = _hx3.select_one('nav.amch')
        else:
            _after = _hs3
        _feed = _BS3(_GOH + _EXP + _FD3 + _CNT, 'html.parser')
        # 검색 → 할 일 칩 → AI 비서 한 줄 → AI 목록 → 오늘 카드 → 숫자 줄 → 플러스 → 직업·사례
        _mini = _hx3.select_one('a.asmini'); _td3 = _hx3.select_one('#amtoday'); _plus = _hx3.select_one('a.amplus')
        _last = _after
        if _mini is not None:
            _mini.decompose()
        _last.insert_after(_feed)
        _fs = _hx3.select_one('section.amf3'); _cn = _hx3.select_one('nav.amcnt2')
        if _td3 is not None:
            _td3.extract(); _fs.insert_after(_td3); _td3.insert_after(_cn.extract())
        if _plus is not None:
            _plus.extract(); _cn.insert_after(_plus)
        for _f in _b3.select('.home4 > .wrap > section.hfeed'):
            _f.decompose()
        # 넓은 화면(PC) 왼쪽에 늘 열려 있는 메뉴(1등 사이트처럼)
        for _o in _b3.select('nav.amside, style#amsidecss'):
            _o.decompose()
        _SD = [('찾기', [('🎯', '나한테 맞는 AI', '/find/'), ('🛠️', '할 일로 찾기', '/tasks/'), ('🧭', '직업별 AI', '/for/'), ('🤖', '비서 AI', '/task/personal-agent/'), ('🏪', '사장님 AI', '/boss/'), ('🔍', '전체 검색', '/search/')]),
               ('보기', [('🔥', 'AI 순위', '/rank/'), ('🆕', '새로 나온 AI', '/new/'), ('🆓', '무료 AI', '/free/'), ('🇰🇷', '한국어 되는 AI', '/lists/korean-ok/'), ('⚖️', 'AI 비교', '/compare/')]),
               ('배우기·소식', [('🧪', '직접 실험', '/test/'), ('📰', 'AI 뉴스', '/news/'), ('📅', 'AI 행사', '/events/'), ('🎁', 'AI 혜택', '/deals/'), ('💡', '활용법', '/guide/')])]
        _SDH = ('<style id="amsidecss">.amside{display:none}@media(min-width:1180px){.amside{display:block;position:fixed;left:16px;top:84px;bottom:16px;width:196px;overflow-y:auto;z-index:30;padding:10px 8px;border-radius:16px;border:1px solid #232733;background:rgba(17,20,25,.96);scrollbar-width:thin}'
                '.amside p{margin:12px 10px 4px;font-size:11.5px;font-weight:800;color:#7d8596;letter-spacing:.02em}.amside p:first-child{margin-top:2px}'
                '.amside a{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:10px;color:#dfe3ea!important;text-decoration:none;font-size:14px;font-weight:600}'
                '.amside a:hover,.amside a:focus-visible{background:#1d212b;color:#fff!important;outline:none}.amside a span{width:20px;text-align:center}'
                '.amside a.ab{margin-top:12px;background:#f5b301!important;color:#14110a!important;font-weight:800;justify-content:center}'
                '.home4{padding-left:212px}.home4 .herox{width:auto!important;max-width:none!important;margin-left:0!important;margin-right:0!important;padding-left:24px!important;padding-right:24px!important;border-radius:20px}}</style>'
                '<nav class="amside" aria-label="AI만렙 메뉴">'
                + ''.join('<p>%s</p>' % _he(g) + ''.join('<a href="%s"><span aria-hidden="true">%s</span>%s</a>' % (_he(u), i, _he(t)) for i, t, u in it if os.path.isdir(u.strip('/')) or u == '/') for g, it in _SD)
                + '<a class="ab" href="/assistant/" style="color:#14110a!important;-webkit-text-fill-color:#14110a">AI 비서에게 물어보기</a></nav>')
        _h4 = _b3.select_one('.home4')
        if _h4 is not None:
            _h4.insert_before(_BS3(_SDH, 'html.parser'))
        open('index.html', 'w', encoding='utf-8').write(str(_b3))
        print('home taaft ok', [(x[0], len(x[2])) for x in _TABS])
except Exception as _ex3:
    import traceback as _tb3; _tb3.print_exc()
    print('home redesign skipped', _ex3)

# ===== 방문 집계: 사람만 센다(12/12) — 우리 주소에서만, 로봇 제외, 화면 4초 이상 또는 손으로 만졌을 때 =====
_K = '<script type="module">try{const C={databaseURL:"https://tuzaworld-f5ebf'
_G = ('<script type="module">try{const __H=await new Promise(res=>{const ua=navigator.userAgent||"";'
      'if(navigator.webdriver||/bot|crawl|spider|slurp|headless|lighthouse|preview|scrap|yeti|daum|facebookexternalhit|bytespider|petal|gptbot|ccbot|semrush|ahrefs|mj12/i.test(ua)||!/^(www\\.)?aimanleb\\.com$/.test(location.hostname))return res(0);'
      'let d=0;const ok=()=>{if(!d){d=1;res(1)}};["pointerdown","keydown","scroll","touchstart"].forEach(e=>addEventListener(e,ok,{once:true,passive:true}));'
      'let v=0;const t=setInterval(()=>{if(document.visibilityState==="visible"&&++v>=4){clearInterval(t);ok()}},1000)});if(!__H)throw 0;'
      'const C={databaseURL:"https://tuzaworld-f5ebf')
_ng = 0
for _f in glob.glob('**/*.html', recursive=True):
    if _f.startswith(('app/', 'node_modules/')):
        continue
    try:
        _x = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    if _K in _x and '__H=await' not in _x:
        open(_f, 'w', encoding='utf-8').write(_x.replace(_K, _G)); _ng += 1
print('human-only counter', _ng)
