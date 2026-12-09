# /app/ 고급 디자인 + 앱 모드 (회장님 2026-12-09 02:37 「더리치 + 해외 1등식, 무조건 편리하게, 디자인 고급스럽게」)
# - 폰·설치 앱에서는 홈페이지 머리말·바닥글·빵부스러기를 숨기고 앱 위쪽 막대(로고 · 검색 · 결제 알림)를 띄운다
# - 색: 짙은 남색 + 샴페인 골드 포인트, 흰 카드에 부드러운 그림자
# - 「이 앱은 이렇게 만들어요」·자주 묻는 질문은 더보기 탭으로 옮긴다(내용은 그대로)
_ap_v3_head = ('<script>(function(){try{var m=matchMedia("(max-width: 820px)").matches||matchMedia("(display-mode: standalone)").matches'
               '||/[?&]src=(twa|pwa|app)/.test(location.search);if(m){document.documentElement.classList.add("apmode");var tc=document.querySelector(\'meta[name="theme-color"]\');if(tc)tc.setAttribute("content","#0b0d12")}}catch(e){}})();</script>')

_ap_v3_css = '''<style>
.ap{--navy:#0b1220;--navy2:#1b2440;--gold:#c9a24b;--gold2:#f1d48b;--bg:#f3f4f7;--card:#fff;--sh:0 1px 2px rgba(11,18,32,.04),0 10px 28px rgba(11,18,32,.07)}
.ap h2{font-size:24px;font-weight:800;letter-spacing:-.025em;color:var(--navy)}
.ap .apc{border:0!important;border-radius:18px;box-shadow:var(--sh);background:var(--card)}
.ap .apb{background:var(--navy);color:#fff;border-radius:14px;font-weight:700;border:0}
.ap .apb.g{background:#fff;color:var(--navy);border:1px solid #e4e6ec}
.ap .apback{display:inline-flex;align-items:center;gap:4px;background:#fff;border-radius:99px;padding:7px 12px;box-shadow:var(--sh);color:#475069;font-weight:600;font-size:13px}
.ap .apd-hero{background:radial-gradient(120% 140% at 100% 0%,rgba(201,162,75,.30) 0%,rgba(201,162,75,0) 46%),linear-gradient(160deg,#0b1220 0%,#141b2e 55%,#1f2948 100%)!important;border-radius:24px!important;padding:22px!important;box-shadow:0 18px 40px rgba(11,18,32,.28)!important;color:#fff}
.ap .apd-hero .v{font-size:31px!important;font-weight:800;letter-spacing:-.035em;line-height:1.15;margin-top:12px}
.ap .apd-hero .k{color:rgba(255,255,255,.62)!important}
.ap .apd-hero .s{color:rgba(255,255,255,.72)!important}
.ap .apd-hero div[style*="a78bfa"]{background:linear-gradient(90deg,var(--gold2),var(--gold))!important;color:#1a1405!important}
.ap .apd-hero .chips span{background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.10);color:#e9ecf5!important}
.ap .apd-next{display:flex;align-items:center;gap:10px;margin-top:14px;padding:12px 14px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.10);border-radius:14px;font-size:14px}
.ap .apd-next span{color:rgba(255,255,255,.6);font-size:12.5px;white-space:nowrap}
.ap .apd-next b{flex:1;color:#fff;font-weight:700;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ap .apd-next em{font-style:normal;font-weight:800;font-size:12.5px;color:#1a1405;background:linear-gradient(90deg,var(--gold2),var(--gold));border-radius:99px;padding:3px 9px}
.ap .apd-next em.hot{background:#fecaca;color:#991b1b}
.ap .apdue{display:block;cursor:pointer;background:#fff7ed;border:1px solid #fed7aa;color:#9a3412;border-radius:16px;padding:12px 14px;margin:2px 0 12px}
.ap .apdue b{display:block;font-size:15px}.ap .apdue span{display:block;font-size:13px;margin-top:2px;color:#b45309}
.ap .apd-sec{display:flex;justify-content:space-between;align-items:baseline;margin:26px 2px 10px}
.ap .apd-sec b{font-size:18px;font-weight:800;letter-spacing:-.02em;color:var(--navy)}
.ap .apd-sec a{font-size:13px;color:#6b7280;cursor:pointer}
.ap .apd-list{background:var(--card);border:0!important;border-radius:20px!important;box-shadow:var(--sh);padding:2px 16px!important}
.ap .apd-li{padding:14px 0!important;border-bottom:1px solid #f0f1f4!important}
.ap .apd-li:last-child{border-bottom:0!important}
.ap .apd-li i{font-style:normal;font-weight:800;color:var(--navy);min-width:22px}
.ap #apdpop .apd-li:nth-child(-n+3) i{color:var(--gold)}
.ap .apd-card{background:var(--card)!important;border:0!important;border-radius:20px!important;box-shadow:var(--sh)}
.ap .apd-search{background:var(--card)!important;border:0!important;border-radius:16px!important;box-shadow:var(--sh);min-height:52px}
.ap .apd-search svg{color:var(--gold)}
.ap .amrq{border:0!important;border-radius:16px!important;box-shadow:var(--sh);padding:12px 14px!important;background:#fff!important}
.ap #ammine>div[style*="#312e81"]{background:radial-gradient(120% 140% at 100% 0%,rgba(201,162,75,.30) 0%,rgba(201,162,75,0) 46%),linear-gradient(160deg,#0b1220 0%,#141b2e 55%,#1f2948 100%)!important;border-radius:22px!important;box-shadow:0 18px 40px rgba(11,18,32,.25)}
.ap .amup{border:0!important;box-shadow:var(--sh);border-radius:18px!important}
.aptab{background:rgba(255,255,255,.92)!important;backdrop-filter:saturate(180%) blur(18px);-webkit-backdrop-filter:saturate(180%) blur(18px);border-top:1px solid rgba(11,18,32,.06)!important}
.aptab button.on{color:#0b1220!important;font-weight:800}
.aptab button.on svg{stroke:#0b1220}
.apbar{display:none}
html.apmode body{background:#f3f4f7}
html.apmode header.top,html.apmode footer,html.apmode .nlb,html.apmode p.crumb,html.apmode nav.crumb{display:none!important}
html.apmode main>.wrap{padding:66px 14px 104px!important;max-width:680px}
html.apmode article.what{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;margin:0!important}
html.apmode #aph1,html.apmode span:has(+#aph1){display:none!important}
html.apmode .apbar{display:flex;position:fixed;top:0;left:0;right:0;z-index:60;height:56px;align-items:center;gap:10px;padding:0 14px calc(0px);padding-top:env(safe-area-inset-top);background:rgba(243,244,247,.86);backdrop-filter:saturate(180%) blur(18px);-webkit-backdrop-filter:saturate(180%) blur(18px);border-bottom:1px solid rgba(11,18,32,.05)}
.apbar .lg{display:flex;align-items:center;gap:8px;font-weight:800;font-size:19px;letter-spacing:-.03em;color:#0b1220;flex:1}
.apbar .lg img{width:28px;height:28px;border-radius:8px}
.apbar .lg small{font-size:12px;font-weight:700;color:#c9a24b;margin-left:2px}
.apbar button{position:relative;border:0;background:#fff;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;box-shadow:0 1px 2px rgba(11,18,32,.06);cursor:pointer;color:#0b1220}
.apbar button i{position:absolute;top:7px;right:8px;width:8px;height:8px;border-radius:50%;background:#ef4444;box-shadow:0 0 0 2px #fff;display:none}
.apbar button i.on{display:block}
html.apmode #v-home>p:first-child{display:none}.ap .apd-quick{background:#fff;border-radius:20px;box-shadow:var(--sh);padding:16px;margin:0 0 12px}.ap .apd-quick b{display:block;font-size:16px;color:var(--navy)}.ap .apd-quick span{display:block;font-size:13px;color:#6b7280;margin:4px 0 10px}.ap .apd-quick button{border:1px solid #e4e6ec;background:#fff;border-radius:99px;padding:9px 13px;margin:0 6px 8px 0;font-weight:700;font-size:14px;color:var(--navy);cursor:pointer;min-height:40px}.ap .apd-quick button:disabled{background:#0b1220;color:#f1d48b;border-color:#0b1220}.ap .aps input{border:1px solid #e9eaef!important;border-radius:16px!important;box-shadow:var(--sh);min-height:52px;font-size:16px!important;padding:12px 16px!important;background:#fff}.ap .apchips button{background:#fff;border:1px solid #e9eaef;border-radius:99px;font-weight:600;color:var(--navy)}.apqx h3{font-size:18px;font-weight:800;color:#0b1220;margin:26px 2px 10px;letter-spacing:-.02em}.apqx .tg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.apqx .tg button{text-align:left;background:#fff;border:0;border-radius:16px;box-shadow:0 1px 2px rgba(11,18,32,.04),0 10px 28px rgba(11,18,32,.07);padding:14px;cursor:pointer;min-height:72px;color:#0b1220;font-weight:700;font-size:14.5px;line-height:1.35}.apqx .tg button small{display:block;margin-top:6px;font-size:12px;font-weight:800;color:#c9a24b}.ap .aptq{display:block;cursor:pointer;background:linear-gradient(135deg,#fffaf0,#fff);border:1px solid #f1e3bf;border-radius:18px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 2px rgba(11,18,32,.04),0 10px 28px rgba(11,18,32,.06)}.ap .aptq span{display:block;font-size:12px;font-weight:800;color:#a8812f;letter-spacing:.01em}.ap .aptq b{display:block;font-size:17px;color:#0b1220;margin:6px 0 8px;line-height:1.4;letter-spacing:-.02em}.ap .aptq em{font-style:normal;font-size:13.5px;font-weight:700;color:#0b1220}.ap .amcc{background:#fff!important;border:0!important;border-radius:18px!important;padding:16px!important;box-shadow:0 1px 2px rgba(11,18,32,.04),0 10px 28px rgba(11,18,32,.07)}.ap .amcc:hover{box-shadow:0 1px 2px rgba(11,18,32,.06),0 14px 34px rgba(11,18,32,.12)}.ap .amcc b{color:#0b1220;font-size:16.5px;letter-spacing:-.02em}.ap .amcc .k{opacity:1;color:#a8812f;font-weight:700}.ap .amcc .p{color:#475069;opacity:1}html.apmode body:has(#v-onb.on) .aptab{display:none!important}.ap .aponb{border-radius:24px;padding:22px;margin:4px 0 18px;color:#fff;background:radial-gradient(120% 140% at 100% 0%,rgba(201,162,75,.32) 0%,rgba(201,162,75,0) 46%),linear-gradient(160deg,#0b1220 0%,#141b2e 55%,#1f2948 100%);box-shadow:0 18px 40px rgba(11,18,32,.28)}.ap .aponb small{display:block;color:#f1d48b;font-weight:800;font-size:12.5px;letter-spacing:.02em}.ap .aponb b{display:block;font-size:25px;line-height:1.3;letter-spacing:-.03em;margin:8px 0 14px}.ap .aponb ul{list-style:none;margin:0;padding:0}.ap .aponb li{font-size:14.5px;color:rgba(255,255,255,.82);margin:7px 0;padding-left:24px;position:relative}.ap .aponb li:before{content:"✓";position:absolute;left:0;color:#f1d48b;font-weight:900}.ap #apoc{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ap #apoc button{display:flex;align-items:center;gap:10px;text-align:left;background:#fff;border:1px solid #eef0f4;border-radius:16px;padding:12px;min-height:60px;font-weight:700;font-size:14.5px;color:#0b1220;box-shadow:0 1px 2px rgba(11,18,32,.04),0 8px 20px rgba(11,18,32,.06);margin:0;cursor:pointer;line-height:1.3}.ap #apoc button i{font-style:normal;font-size:22px;flex:none}.ap #apskip{margin-top:10px}#apinfo{margin-top:22px}#apinfo h2{font-size:18px}

/* ===== 다크 테마 (앱 모드) — 회장님 12/9 11:08 「더리치처럼 어두운 게 가시성 좋다」 ===== */
html.apmode,html.apmode body{background:#0b0d12!important;color:#e7e9ee;color-scheme:dark}
html.apmode .ap{--card:#151821;--line2:rgba(255,255,255,.07);--sh:0 1px 0 rgba(255,255,255,.03) inset,0 10px 30px rgba(0,0,0,.35);color:#e7e9ee}
html.apmode .ap h1,html.apmode .ap h2,html.apmode .ap h3,html.apmode .ap b,html.apmode .ap strong{color:#f4f5f8}
html.apmode .ap p,html.apmode .ap li,html.apmode .ap .small,html.apmode .ap .m,html.apmode .ap small{color:#a7aebc}
html.apmode .ap a{color:#f1d48b}
html.apmode .ap [style*="color:#666"],html.apmode .ap [style*="color:#6b7280"],html.apmode .ap [style*="color:#9ca3af"],html.apmode .ap [style*="color: #666"]{color:#9aa3b2!important}
html.apmode .ap [style*="color:#111827"],html.apmode .ap [style*="color:#0b1220"],html.apmode .ap [style*="color:#1f2937"]{color:#f4f5f8!important}
html.apmode .ap .apc,html.apmode .ap .apd-list,html.apmode .ap .apd-card,html.apmode .ap .apd-search,html.apmode .ap .apd-quick,html.apmode .ap .amrq,html.apmode .ap .amup,html.apmode .ap .amcc,html.apmode .apqx .tg button,html.apmode .ap #apoc button{background:#151821!important;border:1px solid rgba(255,255,255,.06)!important;box-shadow:none!important;color:#e7e9ee!important}
html.apmode .ap .apd-li{border-bottom-color:rgba(255,255,255,.06)!important}
html.apmode .ap .apd-li span,html.apmode .ap .apd-card .n,html.apmode .apqx .tg button{color:#f4f5f8}
html.apmode .ap .apd-card .m,html.apmode .ap .apd-card .t{color:#a7aebc}
html.apmode .ap .apd-sec b{color:#f4f5f8}html.apmode .ap .apd-sec a{color:#8b93a3}
html.apmode .ap .apd-hero{border:1px solid rgba(241,212,139,.16)!important;box-shadow:0 18px 44px rgba(0,0,0,.45)!important}
html.apmode .ap .apb{background:linear-gradient(90deg,#f1d48b,#c9a24b)!important;color:#15110a!important;border:0!important}
html.apmode .ap .apb.g,html.apmode .ap .amrb.g{background:#1d212b!important;color:#f4f5f8!important;border:1px solid rgba(255,255,255,.08)!important}
html.apmode .ap .amrb:not(.g){background:linear-gradient(90deg,#f1d48b,#c9a24b)!important;color:#15110a!important}
html.apmode .ap .apback{background:#151821;color:#c9ced8;box-shadow:none;border:1px solid rgba(255,255,255,.06)}
html.apmode .ap input,html.apmode .ap select,html.apmode .ap textarea,html.apmode .ap .aps input,html.apmode .ap .amrs,html.apmode .ap .amrd input,html.apmode .ap .amrd select{background:#151821!important;color:#f4f5f8!important;border:1px solid rgba(255,255,255,.10)!important;box-shadow:none!important}
html.apmode .ap input::placeholder,html.apmode .ap textarea::placeholder{color:#6f7787}
html.apmode .ap .apchips button,html.apmode .ap .aptabs button{background:#151821!important;color:#e7e9ee!important;border:1px solid rgba(255,255,255,.08)!important}
html.apmode .ap .aptabs button.on{background:#f1d48b!important;color:#15110a!important}
html.apmode .ap .apd-quick button{background:#1d212b;color:#f4f5f8;border-color:rgba(255,255,255,.08)}
html.apmode .ap .apd-quick button:disabled{background:#f1d48b;color:#15110a}
html.apmode .ap [style*="#fffbeb"]{background:rgba(201,162,75,.10)!important;border-color:rgba(201,162,75,.30)!important}
html.apmode .ap [style*="#fffbeb"] b,html.apmode .ap [style*="color:#92400e"]{color:#f1d48b!important}
html.apmode .ap [style*="color:#78350f"]{color:#d9c48f!important}
html.apmode .ap .apdue{background:rgba(234,88,12,.12);border-color:rgba(251,146,60,.35)}html.apmode .ap .apdue b{color:#fdba74}html.apmode .ap .apdue span{color:#fbbf77}
html.apmode .ap .aptq{background:linear-gradient(135deg,rgba(201,162,75,.14),rgba(201,162,75,.04));border:1px solid rgba(201,162,75,.30);box-shadow:none}
html.apmode .ap .aptq b,html.apmode .ap .aptq em{color:#f4f5f8}html.apmode .ap .aptq span{color:#f1d48b}
html.apmode .ap .amrn{color:#c9ced8}html.apmode .ap .amrn b{color:#f4f5f8}html.apmode .ap .amrn a{color:#f1d48b}
html.apmode .ap .amrn .dd{background:rgba(241,212,139,.14);color:#f1d48b}html.apmode .ap .amrn .dd.hot{background:rgba(248,113,113,.16);color:#fca5a5}
html.apmode .ap .amup .r{border-bottom-color:rgba(255,255,255,.06)}html.apmode .ap .amup .r .n,html.apmode .ap .amup .r .w b{color:#f4f5f8}html.apmode .ap .amup .r .w{color:#a7aebc}
html.apmode .ap .amr{background:rgba(255,255,255,.03)!important;border-color:rgba(255,255,255,.07)!important}
html.apmode .ap .apnew{background:#f1d48b;color:#15110a}
html.apmode .aptab{background:rgba(11,13,18,.94)!important;border-top:1px solid rgba(255,255,255,.06)!important}
html.apmode .aptab button{color:#6f7787!important}html.apmode .aptab button.on{color:#f1d48b!important}html.apmode .aptab button.on svg{stroke:#f1d48b}
html.apmode .apbar{background:rgba(11,13,18,.88);border-bottom:1px solid rgba(255,255,255,.05)}
html.apmode .apbar .lg{color:#f4f5f8}html.apmode .apbar button{background:#151821;color:#f4f5f8;box-shadow:none;border:1px solid rgba(255,255,255,.06)}
html.apmode .apbar button i{box-shadow:0 0 0 2px #151821}
html.apmode .ap details,html.apmode .ap summary{color:#c9ced8}
</style>'''

_ap_v3_html = ('<div class="apbar" role="banner"><div class="lg"><img src="/assets/logo.svg" alt="" width="28" height="28">AI만렙<small>앱</small></div>'
               '<button type="button" data-go="find" aria-label="AI 검색"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>'
               '<button type="button" data-go="box" aria-label="결제 알림 · 내 AI"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg><i id="apbell"></i></button></div>')

_ap_v3_js = r'''<script>(function(){
function G(i){return document.getElementById(i)}
function info(){var more=G("v-more");if(!more||G("apinfo"))return;var box=document.createElement("div");box.id="apinfo";
[].forEach.call(document.querySelectorAll(".ap>h2,article.what>h2"),function(h){var t=h.textContent.trim();if(t!="이 앱은 이렇게 만들어요"&&t!="자주 묻는 질문")return;var n=h.nextElementSibling;box.appendChild(h);while(n&&n.tagName!="H2"&&n.tagName!="SECTION"&&n.tagName!="SCRIPT"&&!(n.classList&&n.classList.contains("apv"))){var nx=n.nextElementSibling;box.appendChild(n);n=nx}});
if(box.children.length)more.appendChild(box)}
function findx(){var A=window.AP,D=A&&A.D,R=G("apqr"),q=G("apq");if(!D||!R||!q)return;var X=G("apqx");if(!X){X=document.createElement("div");X.className="apqx";X.id="apqx";R.parentNode.insertBefore(X,R.nextSibling);var PF=["PPT 만드는 AI","그림·이미지 만드는 AI","영상 만드는 AI","자막 달아 주는 AI","회의록 써 주는 AI","엑셀·데이터 AI","코딩 도와주는 AI","웹사이트·앱 만드는 AI","사진 편집·배경 바꾸는 AI","쇼츠·릴스 편집 AI","노래 만드는 AI","일을 대신 해 주는 AI 에이전트"],NM={};Object.keys(D.tasks).forEach(function(k){NM[D.tasks[k][0]]=k});var T=PF.map(function(n){return NM[n]}).filter(function(k){return k&&D.tt[k]});var h="<h3>많이 찾는 일</h3><div class=\"tg\">"+T.map(function(k){return"<button type=\"button\" data-tq=\""+k+"\"><span style=\"font-size:22px;display:block;margin-bottom:6px\">"+A.E(D.tasks[k][1]||"")+"</span>"+A.E(D.tasks[k][0])+"<small>추천 AI 보기 →</small></button>"}).join("")+"</div>";if(D.nw&&D.nw.length)h+="<h3>방금 들어온 AI</h3><div class=\"apd-list\">"+D.nw.slice(0,8).map(function(x){return"<div class=\"apd-li\" data-room=\""+x[0]+"\"><span>"+A.E(x[1])+"<br><small style=\"font-weight:400;color:#6b7280\">"+A.E(x[4])+"</small></span><em style=\"font-style:normal;font-size:12px;color:#c9a24b;font-weight:800;white-space:nowrap\">"+A.E(String(x[2]).slice(5).replace("-","."))+" 등록</em></div>"}).join("")+"</div>";X.innerHTML=h;X.addEventListener("click",function(e){var b=e.target.closest("[data-tq]");if(!b)return;q.value=D.tasks[b.dataset.tq][0];q.dispatchEvent(new Event("input"));X.style.display="none";try{window.scrollTo(0,0)}catch(e){}});q.addEventListener("input",function(){X.style.display=q.value.trim()?"none":""})}X.style.display=q.value.trim()?"none":""}
var TQ=[["chatgpt", "챗GPT 무료로 쓰면서 제일 아쉬운 점은 뭐예요?"], ["claude", "클로드는 어떤 일에 제일 잘 맞던가요?"], ["gemini", "제미나이 무료랑 유료, 써 보니 차이가 느껴지나요?"], ["perplexity", "검색할 때 퍼플렉시티랑 챗GPT 중 뭘 더 쓰세요?"], ["midjourney", "미드저니 요금제 뭐 쓰세요? 그 값어치 하나요?"], ["capcut", "캡컷 AI 기능 중에 제일 자주 쓰는 건 뭐예요?"], ["wrtn", "뤼튼은 요즘 어떤 일에 쓰세요?"], ["notebooklm", "노트북LM으로 공부·업무 자료 정리 어떻게 하세요?"], ["gamma", "감마로 PPT 만들 때 꿀팁 하나만 알려 주세요"], ["deepseek", "딥시크 써 본 느낌, 솔직하게 어땠어요?"], ["grok", "그록 써 본 분, 다른 AI랑 뭐가 달랐어요?"], ["copilot", "회사에서 코파일럿 쓰시나요? 어디에 써요?"], ["canva", "캔바 AI로 주로 뭘 만드세요?"], ["suno", "수노로 만든 노래, 어디에 써 보셨어요?"], ["claude-code", "클로드 코드로 처음 만든 건 뭐였어요?"], ["codex", "코덱스 써 보신 분, 어떤 작업에 맡기세요?"], ["typecast", "타입캐스트 목소리 중 추천하는 거 있어요?"], ["kling", "클링으로 영상 만들 때 잘 나오는 요청문 있나요?"], ["runway", "런웨이 써 보니 어떤 영상에 좋던가요?"], ["elevenlabs", "일레븐랩스 한국어 목소리, 쓸 만한가요?"], ["genspark", "젠스파크로 해 본 일 중 제일 놀라웠던 건?"], ["manus", "마누스한테 맡겨 본 일, 결과 괜찮았어요?"], ["napkin", "냅킨 AI로 도표 만들 때 팁 있어요?"], ["liner", "라이너로 논문·자료 찾을 때 어떻게 쓰세요?"], ["chatgpt", "챗GPT 유료로 바꾼 이유가 뭐였어요?"], ["gemini", "제미나이를 구글 앱(지메일·드라이브)이랑 같이 쓰세요?"], ["claude", "클로드 무료 한도, 하루에 충분하세요?"], ["perplexity", "퍼플렉시티 답에 붙는 출처, 실제로 눌러 보세요?"]];function tqH(){var A=window.AP,D=A&&A.D;if(!D)return"";var now=new Date(),day=Math.floor((Date.UTC(now.getFullYear(),now.getMonth(),now.getDate()))/864e5),L=TQ.filter(function(q){return D.ai[q[0]]});if(!L.length)return"";var q=L[day%L.length];return"<div class=\"aptq\" data-room=\""+q[0]+"\"><span>AI만렙이 묻는 오늘의 질문 · "+(now.getMonth()+1)+"월 "+now.getDate()+"일</span><b>"+A.E(q[1])+"</b><em>"+A.E(D.ai[q[0]][0].split(" (")[0])+" 채팅방에서 답하기 →</em></div>"}
function tq(where){try{var h=tqH();if(!h)return;if(where=="com"){var c=G("amcom");if(c&&!G("v-com").querySelector(".aptq"))c.insertAdjacentHTML("beforebegin",h)}else{var s=document.querySelector("#apdash .apd-search");if(s&&!document.querySelector("#apdash .aptq"))s.insertAdjacentHTML("afterend",h)}}catch(e){}}
function onb(){var A=window.AP,D=A&&A.D,V=G("v-onb"),C=G("apoc");if(!D||!V||!C)return;if(!V.querySelector(".aponb")){var h2=V.querySelector("h2");if(h2)h2.insertAdjacentHTML("beforebegin","<div class=\"aponb\"><small>AI만렙에 오신 걸 환영해요</small><b>나한테 맞는 AI,<br>30초면 찾아요</b><ul><li>내 일에 맞는 AI와 바로 쓰는 요청문</li><li>쓰는 AI 구독료 · 결제일을 한눈에</li><li>써 본 사람들과 AI별 채팅방</li></ul></div>")}var dec=function(){[].forEach.call(C.querySelectorAll("button[data-i]"),function(b){if(b.querySelector("i"))return;var r=D.roles[+b.dataset.i];if(r&&r[2])b.insertAdjacentHTML("afterbegin","<i>"+A.E(r[2])+"</i>")})};dec();if(!C.__mo&&window.MutationObserver){C.__mo=new MutationObserver(dec);C.__mo.observe(C,{childList:true})}}
function bell(){var A=window.AP,R=window.AMROOM,dot=G("apbell");if(!A||!R||!R.nextPay||!dot)return;var b=A.box(),hot=Object.keys(b).some(function(s){var x=b[s];if(!x.u||!x.p||/^무료/.test(x.p)||!x.d)return false;var np=R.nextPay(x.d,x.c);return np&&np.dd<=3});dot.classList.toggle("on",hot)}
var iv=setInterval(function(){if(window.AP&&window.AP.D){clearInterval(iv);try{info()}catch(e){}bell();var on=document.querySelector(".apv.on");if(on&&on.id=="v-onb")try{onb()}catch(e){}if(on&&on.id=="v-com")tq("com");var ad=G("apdash");if(ad&&window.MutationObserver){new MutationObserver(function(){if(!ad.querySelector(".aptq"))tq("home")}).observe(ad,{childList:true})}tq("home");if(on&&on.id=="v-find")try{findx()}catch(e){}var v=(location.search.match(/[?&]v=([a-z]+)/)||[])[1];if(v&&G("v-"+v)&&window.AP.view)window.AP.view(v);
var old=window.APV;window.APV=function(x){if(old)old(x);bell();if(x=="onb")try{onb()}catch(e){}if(x=="home"||x=="com")tq(x);if(x=="find")try{findx()}catch(e){}try{window.scrollTo(0,0)}catch(e){}}}},200);
document.addEventListener("change",function(e){if(e.target.closest("[data-d],[data-c],[data-p]"))setTimeout(bell,50)});
})();</script>'''

_ap_v3 = _ap_v3_css + _ap_v3_html + _ap_v3_js
