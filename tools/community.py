# AI 커뮤니티 (회장님 지시 2026-12-08: 더리치처럼 AI마다 채팅방 · 후기, 홈페이지와 앱 똑같이)
# app_page.py 안에서 exec (ROLES, LIVE, page, E, TODAY 등 같은 전역 사용).
# - /assets/room.js : AI 상세(/tool/<slug>/)의 채팅방, /community/ 목록, 앱 「AI 커뮤니티」가 함께 쓰는 스크립트
# - 저장 위치: rtdb ch/<slug>/<push id> = {t 글(1~200자), d 서버 시각, u 익명 번호 4자, j 고른 직업}
#   링크 · 전화번호 · 욕설은 규칙에서 거부, 화면에서도 한 번 더 거른다. 15초에 한 번만 보낼 수 있다.
_cm_T = {t['s']: t for t in LIVE}
_CM_DEF = [s for s in ['chatgpt', 'gemini', 'claude', 'perplexity', 'wrtn', 'grok', 'copilot', 'deepseek', 'claude-code', 'notebooklm', 'midjourney', 'canva',
                       'capcut', 'vrew', 'gamma', 'suno', 'kling', 'typecast', 'elevenlabs', 'deepl', 'papago', 'rayban-meta', 'plaud', 'galaxy-ai'] if s in _cm_T]
_cm_roles = {r[0]: r[1] for r in ROLES}
_cm_js = r'''(function(){
var FB="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/";
var ROLES=%ROLES%,DEF=%DEF%;
var BAD=/(https?:|www\.|\.com|\.co\.kr|\.kr\b|\.net|\.io\b|01[016789][- .]?\d{3,4}|카톡|카카오톡\s*아이디|텔레그램|오픈채팅|씨발|시발|ㅅㅂ|ㅆㅂ|병신|ㅂㅅ|좆|개새|썅|지랄|미친놈|미친년)/i;
function E(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})}
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){}}
function uid(){var u;try{u=localStorage.getItem("tw_uid");if(!u){u="u"+Math.random().toString(36).slice(2,12)+Date.now().toString(36);localStorage.setItem("tw_uid",u)}}catch(e){u="u"+Math.random().toString(36).slice(2,14)}return u}
function ago(t){var s=(Date.now()-t)/1000;return s<60?"방금":s<3600?Math.floor(s/60)+"분 전":s<86400?Math.floor(s/3600)+"시간 전":Math.floor(s/86400)+"일 전"}
function fol(){try{return JSON.parse(ls("am_follow")||"[]")}catch(e){return[]}}
function setFol(a){ls("am_follow",JSON.stringify(a.slice(0,50)))}
var CSS='.amrd{display:flex;gap:8px;align-items:center;margin:8px 0 2px;flex-wrap:wrap}.amrd label{display:flex;align-items:center;gap:6px;font-size:13px;color:#6b7280;flex:1;min-width:170px}.amrd input{flex:1;font-size:14px;padding:8px 10px;border-radius:9px;border:1px solid rgba(127,127,160,.4);background:#fff;color:#111827;min-height:40px}.amrd select{font-size:14px;padding:8px 10px;border-radius:9px;border:1px solid rgba(127,127,160,.4);background:#fff;color:#111827;min-height:40px}.amrn{font-size:13.5px;margin:6px 0 2px;color:#374151}.amrn b{color:#111827}.amrn a{margin-left:6px;font-weight:700;color:#4f46e5;white-space:nowrap}.amrn .dd{display:inline-block;border-radius:99px;padding:1px 8px;font-size:12px;font-weight:800;background:#eef2ff;color:#3730a3;margin-left:4px}.amrn .dd.hot{background:#fee2e2;color:#b91c1c}.amup{background:#fff;color:#111827;border:1px solid rgba(0,0,0,.07);border-radius:14px;padding:4px 12px;margin:0 0 14px}.amup .r{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid #f1f2f5}.amup .r:last-child{border-bottom:0}.amup .r .n{flex:1;font-weight:700;font-size:14.5px}.amup .r .n small{display:block;font-weight:400;color:#6b7280;font-size:12.5px}.amup .r .w{text-align:right;font-size:13px;color:#374151;white-space:nowrap}.amup .r .w b{display:block;font-size:14px;color:#111827}'+'.amr{border:1px solid rgba(127,127,160,.28);border-radius:16px;padding:16px;margin:18px 0;background:rgba(127,127,160,.06)}.amr h2{margin:0 0 4px;font-size:20px}.amr .amrm{font-size:13px;opacity:.75;margin:0 0 10px}'
+'.amrl{max-height:420px;overflow:auto;border-radius:12px;padding:6px 8px;background:rgba(127,127,160,.08)}.amrq{background:rgba(255,255,255,.92);color:#111827;border:1px solid rgba(0,0,0,.06);border-radius:11px;padding:8px 11px;margin:7px 0;font-size:14.5px;line-height:1.5;word-break:break-all}.amrq .w{font-size:11.5px;color:#6b7280;margin-bottom:2px}.amrq.me{background:#eef0ff}'
+'.amrf{display:flex;gap:6px;margin-top:10px}.amrf input{flex:1;min-width:0;font-size:15px;padding:11px 12px;border-radius:10px;border:1px solid rgba(127,127,160,.4);background:#fff;color:#111827}.amrb{border:0;border-radius:10px;padding:11px 14px;min-height:44px;font-weight:700;cursor:pointer;background:#5b4cf0;color:#fff;white-space:nowrap}.amrb.g{background:rgba(127,127,160,.16);color:inherit}.amrb.on{background:#16a34a;color:#fff}'
+'.amrq .x{float:right;border:0;background:none;color:#9ca3af;font-size:12.5px;cursor:pointer;padding:10px 8px;margin:-10px -6px -10px 2px;min-width:44px;min-height:40px}.amrq .x:hover{color:#e11d48}.amag{font-size:13px;margin:8px 0 0;display:flex;gap:6px;align-items:flex-start}'
+'.amre{font-size:13px;color:#e11d48;min-height:1em;margin:6px 0 0}.amrs{font-size:13px;padding:8px;border-radius:9px;border:1px solid rgba(127,127,160,.4);margin-top:8px;background:#fff;color:#111827}'
+'.amc{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:10px;margin:10px 0}.amcc{display:block;text-decoration:none;color:inherit;border:1px solid rgba(127,127,160,.28);border-radius:16px;padding:14px;background:rgba(127,127,160,.06)}.amcc:hover{border-color:#8b5cf6}.amcc b{font-size:16px}.amcc .p{font-size:13.5px;opacity:.85;margin:6px 0 0;line-height:1.45;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}.amcc .k{font-size:12px;opacity:.65;margin-top:6px}.amcc .n{float:right;background:#e11d48;color:#fff;border-radius:99px;font-size:11px;padding:1px 7px;font-weight:700}';
function css(){if(document.getElementById("amrcss"))return;var s=document.createElement("style");s.id="amrcss";s.textContent=CSS;document.head.appendChild(s)}
function room(el){css();var s=el.dataset.s,nm=el.dataset.n||s,me=uid().slice(-4),timer=null;
var f=fol().indexOf(s)>=0,myj=ls("am_app_role")||"";
el.className+=" amr";el.innerHTML='<h2>💬 '+E(nm)+' 채팅방</h2><p class="amrm">이 AI 써 본 사람들끼리 묻고 답해요. 가입 없이 익명으로, 모두에게 보여요. 링크 · 연락처 · 욕설은 올라가지 않아요.</p>'
+'<div class="amrl" id="amrl-'+s+'"><p class="amrm">불러오는 중…</p></div>'
+(myj?'':'<select class="amrs" aria-label="내 직업(선택)"><option value="">내 직업(선택) — 이름 대신 보여요</option>'+Object.keys(ROLES).map(function(k){return'<option value="'+k+'">'+E(ROLES[k])+'</option>'}).join("")+'</select>')
+(ls("am_ch_agree")?'':'<label class="amag"><input type="checkbox" data-ag> <span><a href="/community/#rules" target="_blank">채팅방 이용 규칙</a>(광고 · 욕설 · 개인정보 금지, 신고된 글은 운영자가 확인해 삭제)에 동의해요</span></label>')
+'<div class="amrf"><input maxlength="200" placeholder="200자까지 · 예: 무료로도 PDF 요약 되나요?" autocomplete="off" aria-label="채팅 입력"><button class="amrb" type="button">보내기</button></div><p class="amre"></p>'
+'<p style="margin:8px 0 0"><button class="amrb g'+(f?" on":"")+'" type="button" data-f>'+(f?"✓ 관심 채팅방":"☆ 관심 채팅방에 추가")+'</button> <a href="/community/" style="font-size:13.5px;margin-left:6px">다른 AI 채팅방 →</a></p><p class="amrm" style="margin:8px 0 0;font-size:12px">글 옆 「신고」를 누르면 운영자가 확인해 지워요 · 「숨기기」를 누르면 그 사람 글이 내 화면에서 안 보여요 · <a href="/privacy/">개인정보처리방침</a></p>';
var L=el.querySelector(".amrl"),I=el.querySelector("input"),B=el.querySelector(".amrf button"),M=el.querySelector(".amre"),S=el.querySelector("select");
function blk(){try{return JSON.parse(ls("am_block")||"[]")}catch(e){return[]}}
function load(){if(!el.isConnected){clearInterval(timer);return}Promise.all([fetch(FB+"ch/"+s+'.json?orderBy="$key"&limitToLast=50').then(function(r){return r.json()}),fetch(FB+"rp/"+s+".json?shallow=true").then(function(r){return r.ok?r.json():null}).catch(function(){return null})]).then(function(x){var d=x[0],RP=x[1]||{},BL=blk(),MR=(function(){try{return JSON.parse(ls("am_rp_"+s)||"[]")}catch(e){return[]}})();
var A=Object.keys(d||{}).map(function(k){var m=d[k];if(m)m.k=k;return m}).filter(function(m){return m&&m.t&&!BAD.test(m.t)&&BL.indexOf(m.u)<0&&MR.indexOf(m.k)<0}).sort(function(a,b){return a.d-b.d});var bt=L.scrollHeight-L.scrollTop-L.clientHeight<40;
L.innerHTML=A.length?A.map(function(m){return'<div class="amrq'+(m.u==me?" me":"")+'"><div class="w">'+(m.u==me?"":'<button class="x" type="button" data-bk="'+E(m.u)+'">숨기기</button><button class="x" type="button" data-rp="'+E(m.k)+'">신고</button>')+E((ROLES[m.j]||"익명")+" · "+m.u)+" · "+ago(m.d)+'</div>'+E(m.t)+'</div>'}).join(""):'<p class="amrm" style="margin:8px 2px">아직 글이 없어요. 써 본 느낌이나 궁금한 점을 처음으로 남겨 보세요.</p>';if(bt)L.scrollTop=L.scrollHeight;if(A.length)ls("am_seen_"+s,String(A[A.length-1].d))}).catch(function(){L.innerHTML='<p class="amrm">채팅을 불러오지 못했어요. 잠시 뒤 다시 열어 주세요.</p>'})}
L.addEventListener("click",function(e){var b=e.target.closest("[data-rp]"),h=e.target.closest("[data-bk]");if(b){var why=prompt("신고 이유를 골라 주세요: 1 광고 · 2 욕설 · 비방 · 3 개인정보 · 4 기타","1");if(why===null)return;var r={"1":"spam","2":"abuse","3":"personal"}[String(why).trim()]||"other";fetch(FB+"rp/"+s+"/"+b.dataset.rp+"/"+uid()+".json",{method:"PUT",body:JSON.stringify({r:r,d:{".sv":"timestamp"}})}).catch(function(){});var a=[];try{a=JSON.parse(ls("am_rp_"+s)||"[]")}catch(e){}a.push(b.dataset.rp);ls("am_rp_"+s,JSON.stringify(a.slice(-200)));M.textContent="신고됐어요. 운영자가 확인해 지울게요. 이 글은 내 화면에서 숨겼어요.";load()}
if(h){var bl=blk();if(bl.indexOf(h.dataset.bk)<0)bl.push(h.dataset.bk);ls("am_block",JSON.stringify(bl.slice(-300)));M.textContent="이 사람 글을 내 화면에서 숨겼어요.";load()}});
function send(){var t=I.value.trim();if(!t)return;var ag=el.querySelector("[data-ag]");if(ag&&!ag.checked){M.textContent="채팅방 이용 규칙에 먼저 동의해 주세요";return}if(ag)ls("am_ch_agree","1");if(BAD.test(t)){M.textContent="링크 · 연락처 · 욕설은 올릴 수 없어요";return}var last=+(ls("am_ch_last")||0);if(Date.now()-last<15000){M.textContent="조금 뒤에 다시 보내 주세요(15초)";return}
if(S&&S.value){ls("am_app_role",S.value);ls("am_app_role_n",ROLES[S.value]);myj=S.value}ls("am_ch_last",String(Date.now()));B.disabled=true;
fetch(FB+"ch/"+s+".json",{method:"POST",body:JSON.stringify({t:t,d:{".sv":"timestamp"},u:me,j:myj})}).then(function(r){B.disabled=false;if(r.ok){I.value="";M.textContent="";if(fol().indexOf(s)<0){var a=fol();a.unshift(s);setFol(a)}load()}else M.textContent=(r.status==401||r.status==403)&&!BAD.test(t)&&t.length<=200?"채팅방을 여는 중이에요. 조금 뒤에 다시 보내 주세요":"올리지 못했어요. 링크 · 연락처 · 욕설이 있거나 너무 길어요"}).catch(function(){B.disabled=false;M.textContent="보내지 못했어요. 잠시 뒤 다시 해 주세요"})}
B.onclick=send;I.onkeydown=function(e){if(e.key=="Enter"&&!e.isComposing){e.preventDefault();send()}};
el.querySelector("[data-f]").onclick=function(){var a=fol(),i=a.indexOf(s);if(i>=0)a.splice(i,1);else a.unshift(s);setFol(a);var on=i<0;this.classList.toggle("on",on);this.textContent=on?"✓ 관심 채팅방":"☆ 관심 채팅방에 추가"};
var started=false;function start(){if(started)return;started=true;load();timer=setInterval(function(){if(document.visibilityState=="visible")load()},10000)}
if("IntersectionObserver"in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){start();io.disconnect()}},{rootMargin:"300px"});io.observe(el)}else start()}
var IDX=null;function idx(cb){if(IDX)return cb(IDX);fetch("/assets/ai-index.json").then(function(r){return r.json()}).then(function(d){IDX=d;cb(d)}).catch(function(){IDX={};cb(IDX)})}
function com(el,href){css();href=href||function(s){return"/tool/"+s+"/#room"};el.innerHTML='<p class="amrm">채팅방을 불러오는 중…</p>';
fetch(FB+"ch.json?shallow=true").then(function(r){return r.json()}).catch(function(){return null}).then(function(sh){var act=Object.keys(sh||{}).filter(function(k){return /^[a-z0-9-]{1,40}$/.test(k)});
Promise.all(act.slice(0,60).map(function(s){return fetch(FB+"ch/"+s+'.json?orderBy="$key"&limitToLast=1').then(function(r){return r.json()}).then(function(d){var k=Object.keys(d||{})[0];return k?[s,d[k]]:null}).catch(function(){return null})})).then(function(R){idx(function(X){
var last={};R.forEach(function(x){if(x&&x[1]&&x[1].t&&!BAD.test(x[1].t))last[x[0]]=x[1]});var F=fol();
function name(s){return X[s]?X[s][0]:(DEF.filter(function(d){return d[0]==s})[0]||[s,s])[1]}
function card(s){var m=last[s],seen=+(ls("am_seen_"+s)||0),nw=m&&m.d>seen&&F.indexOf(s)>=0;return'<a class="amcc" href="'+href(s)+'" data-room="'+s+'">'+(nw?'<span class="n">새 글</span>':"")+'<b>'+E(name(s))+'</b><div class="p">'+(m?E(m.t):'<span style="opacity:.7">첫 글을 남겨 보세요</span>')+'</div><div class="k">'+(m?E((ROLES[m.j]||"익명"))+" · "+ago(m.d):"아직 조용해요")+'</div></a>'}
var hot=Object.keys(last).sort(function(a,b){return last[b].d-last[a].d}),fl=F.filter(function(s){return X[s]||last[s]}),base=DEF.map(function(d){return d[0]}).filter(function(s){return hot.indexOf(s)<0});
el.innerHTML=(fl.length?'<h2>⭐ 내 관심 채팅방</h2><div class="amc">'+fl.map(card).join("")+'</div>':"")+(hot.length?'<h2>🔥 지금 대화 중인 채팅방</h2><div class="amc">'+hot.slice(0,24).map(card).join("")+'</div>':"")+'<h2>💬 많이 쓰는 AI 채팅방</h2><div class="amc">'+base.map(card).join("")+'</div>'})})})}

function box(){try{return JSON.parse(ls("am_app_box")||"{}")}catch(e){return{}}}function sbox(b){ls("am_app_box",JSON.stringify(b))}
function pfSync(){if(ls("am_app_pfon")!="1")return;var b=box(),a=Object.keys(b).filter(function(s){return b[s].u}).join(",").slice(0,800);fetch(FB+"pf/"+uid()+".json",{method:"PUT",body:JSON.stringify({a:a,j:ls("am_app_role")||"",d:{".sv":"timestamp"}})}).catch(function(){})}
function money(p){p=p||"";var m=p.match(/([\d,]+)\s*원\s*\/\s*월/),m2=p.match(/([\d.]+)\s*달러\s*\/\s*월/);if(/^0\s*원/.test(p)||/^무료/.test(p))return[0,0];if(m)return[+m[1].replace(/,/g,""),0];if(m2)return[0,+m2[1]];return null}
function nextPay(d,c){if(!/^\d{4}-\d{2}-\d{2}$/.test(d||""))return null;var p=d.split("-").map(Number),t=new Date();t.setHours(0,0,0,0);var day=p[2],idx=p[0]*12+p[1]-1,st=c=="y"?12:1;function mk(k){var Y=Math.floor(k/12),M=k%12,L=new Date(Y,M+1,0).getDate();return new Date(Y,M,Math.min(day,L))}var n=mk(idx),g=0;while(n<t&&g++<1200){idx+=st;n=mk(idx)}var dd=Math.round((n-t)/864e5);return{n:n,dd:dd,f:(n.getMonth()+1)+"월 "+n.getDate()+"일 ("+"일월화수목금토".charAt(n.getDay())+")",t:dd==0?"오늘":dd==1?"내일":"D-"+dd}}
function gcal(nm,plan,n,c){var z=function(x){return(x<10?"0":"")+x},a=n.getFullYear()+z(n.getMonth()+1)+z(n.getDate()),e=new Date(n.getTime()+864e5),b=e.getFullYear()+z(e.getMonth()+1)+z(e.getDate());return"https://calendar.google.com/calendar/render?action=TEMPLATE&text="+encodeURIComponent(nm+" 결제일 ("+plan+")")+"&dates="+a+"/"+b+"&recur="+encodeURIComponent("RRULE:FREQ="+(c=="y"?"YEARLY":"MONTHLY"))+"&details="+encodeURIComponent("AI만렙 「내 AI · 요금제」에서 넣은 결제일이에요. https://aimanleb.com/my-ai/")}
function use(el){css();var s=el.dataset.s,nm=el.dataset.n||s,pl=[];try{pl=JSON.parse(el.dataset.pl||"[]")}catch(e){}
function draw(){var b=box(),on=!!(b[s]&&b[s].u),cur=on&&b[s].p||"";el.className="amuse amr";el.innerHTML='<b style="font-size:16px">'+(on?"✅ "+E(nm)+" 쓰는 중":"이 AI 쓰고 있나요?")+'</b><p class="amrm" style="margin:4px 0 8px">체크하면 「내 AI · 요금제」에 담겨 한 달에 AI에 얼마 쓰는지 바로 계산돼요. 이 기기에만 저장돼요.</p>'
+'<button class="amrb'+(on?" on":"")+'" type="button" data-u>'+(on?"✓ 쓰는 중 (누르면 빼기)":"✅ 나도 써요")+'</button>'
+(on?' <select class="amrs" data-p style="margin:0 0 0 6px"><option value="">요금제 고르기</option><option value="무료"'+(cur=="무료"?" selected":"")+'>무료로 써요</option>'+pl.map(function(x){var v=x[0]+" · "+x[1];return'<option value="'+E(v)+'"'+(cur==v?" selected":"")+'>'+E(x[0]+" — "+x[1])+'</option>'}).join("")+'<option value="기타"'+(cur=="기타"?" selected":"")+'>기타 · 잘 모름</option></select>':"")
+(on?'<p style="margin:10px 0 0;font-size:14px"><a href="/my-ai/">내 AI · 요금제 전체 보기 →</a></p>':"");
el.querySelector("[data-u]").onclick=function(){var b=box();if(b[s]&&b[s].u){delete b[s].u;if(!b[s].l)delete b[s]}else{b[s]=b[s]||{};b[s].u=true}sbox(b);pfSync();draw()};
var sel=el.querySelector("[data-p]");if(sel)sel.onchange=function(){var b=box();b[s]=b[s]||{u:true};b[s].p=sel.value;sbox(b)}}draw()}
var APPD=null;function appd(cb){if(APPD)return cb(APPD);fetch("/assets/app.json").then(function(r){return r.json()}).then(function(d){APPD=d;cb(d)}).catch(function(){APPD={ai:{},pl:{}};cb(APPD)})}
function saveTip(D,b,nm){var paid=Object.keys(b).filter(function(s){return b[s].u&&b[s].p&&b[s].p!="무료"&&b[s].p!="기타"});if(paid.length<2||!D.tt)return null;
var mon=function(s){var q=b[s].p.split(" · ").slice(1).join(" · "),m=q.match(/([\d,]+)\s*원\s*\/\s*월/),m2=q.match(/([\d.]+)\s*달러\s*\/\s*월/);return m?[+m[1].replace(/,/g,""),"원"]:(m2?[+m2[1],"달러"]:null)};
var tasksOf=function(s){return Object.keys(D.tt).filter(function(k){return D.tt[k].indexOf(s)>=0})};var best=null;
for(var i=0;i<paid.length;i++)for(var j=i+1;j<paid.length;j++){var a=paid[i],c=paid[j],ta=tasksOf(a),tc=tasksOf(c),sh=ta.filter(function(k){return tc.indexOf(k)>=0});if(!sh.length)continue;var ma=mon(a),mc=mon(c);if(!ma||!mc)continue;var amt=ma[0]+mc[0];if(!best||(ma[1]==mc[1]&&(best.ma[1]!=best.mc[1]||Math.max(ma[0],mc[0])>best.k)))best={a:a,c:c,task:(D.tasks[sh[0]]||[sh[0]])[0],ma:ma,mc:mc,k:Math.max(ma[0],mc[0])}}
if(!best)return null;var f=function(m){return m[1]=="원"?m[0].toLocaleString("ko-KR")+"원":m[0]+"달러"};var cut=best.ma[1]==best.mc[1]?(best.ma[0]>=best.mc[0]?[best.a,best.ma]:[best.c,best.mc]):null;return{t:nm(best.a)+" · "+nm(best.c)+" 둘 다 유료예요",d:"둘 다 「"+best.task+"」 쪽이라 겹칠 수 있어요. "+(cut?nm(cut[0])+"를 끊으면 한 달 약 "+f(cut[1])+" 아껴요.":"하나만 남기면 한 달 약 "+f(best.ma)+" 또는 "+f(best.mc)+" 아껴요.")+" 쓰는 용도가 다르면 그대로 두세요."}}
function mine(el,href){css();href=href||function(s){return"/tool/"+s+"/"};appd(function(D){idx(function(X){
function nm(s){return(D.ai[s]&&D.ai[s][0])||(X[s]&&X[s][0])||s}
function draw(){var b=box(),u=Object.keys(b).filter(function(s){return b[s].u}),krw=0,usd=0,paid=0,unk=0;
var payRow=function(s,cur){if(!cur||/^무료/.test(cur))return"";var x=b[s]||{},np=nextPay(x.d,x.c);return'<div class="amrd"><label>결제일 <input type="date" data-d="'+s+'" value="'+E(x.d||"")+'" aria-label="'+E(nm(s))+' 결제일"></label><select data-c="'+s+'" aria-label="결제 주기"><option value="m"'+(x.c!="y"?" selected":"")+'>매월</option><option value="y"'+(x.c=="y"?" selected":"")+'>매년</option></select></div>'+(np?'<div class="amrn">다음 결제 <b>'+np.f+'</b><span class="dd'+(np.dd<=3?" hot":"")+'">'+np.t+'</span><a href="'+gcal(nm(s),cur.split(" · ")[0],np.n,x.c)+'" target="_blank" rel="noopener">📅 캘린더에 넣기</a></div>':'<div class="amrm" style="margin:4px 0 0">처음 결제한 날이나 다음 결제일을 넣으면 갱신일과 D-day를 알려 드려요.</div>')};
var UP=u.filter(function(s){return b[s].p&&!/^무료/.test(b[s].p)&&b[s].d}).map(function(s){var np=nextPay(b[s].d,b[s].c);if(!np)return null;var pp=b[s].p,m=pp=="기타"?null:money(pp.split(" · ").slice(1).join(" · "));return{s:s,np:np,pl:pp.split(" · ")[0],m:b[s].c=="y"?null:m}}).filter(Boolean).sort(function(a,c){return a.np.n-c.np.n});
u.forEach(function(s){var p=b[s].p||"";if(!p||p=="기타"){unk++;return}var m=money(p=="무료"?"0원":p.split(" · ").slice(1).join(" · "));if(!m){unk++;return}krw+=m[0];usd+=m[1];if(m[0]||m[1])paid++});
var cost=(krw?krw.toLocaleString("ko-KR")+"원":"")+(krw&&usd?" + ":"")+(usd?(Math.round(usd*100)/100)+"달러":"");
var h='<div style="background:linear-gradient(135deg,#111827,#312e81);color:#fff;border-radius:16px;padding:18px;margin:6px 0 14px"><div style="font-size:13px;color:#c7d2fe">내 AI · 요금제</div><div style="font-size:26px;font-weight:800;letter-spacing:-.02em;margin:4px 0">'+(u.length?"쓰는 AI "+u.length+"개 · 유료 "+paid+"개":"아직 비어 있어요")+'</div><div style="font-size:14px;color:#c7d2fe">'+(u.length?(cost?"한 달 약 "+cost:"유료 요금제를 고르면 한 달 합계가 나와요")+(unk?" · 요금제 안 고른 AI "+unk+"개":""):"아래에서 쓰는 AI를 추가하고 요금제를 골라 보세요.")+'</div>'+(UP.length?'<div style="font-size:14px;color:#fde68a;margin-top:6px;font-weight:700">다음 결제 · '+E(nm(UP[0].s))+' '+UP[0].np.f+' ('+UP[0].np.t+')</div>':(paid?'<div style="font-size:13px;color:#c7d2fe;margin-top:6px">유료 AI에 결제일을 넣으면 다음 결제일을 알려 드려요</div>':''))
+(u.length?'<button class="amrb" type="button" data-sh style="background:#fff;color:#111827;margin-top:12px">내 AI 조합 공유하기</button>':"")+'</div>';
var sv=saveTip(D,b,nm);if(sv)h+='<div class="amrq" style="background:#fffbeb;border-color:#fde68a"><b style="color:#92400e">💡 '+E(sv.t)+'</b><div style="font-size:13.5px;color:#78350f;margin-top:4px">'+E(sv.d)+'</div></div>';
if(UP.length)h+='<h3 style="margin:4px 0 8px">다가오는 결제</h3><div class="amup">'+UP.map(function(x){var amt=x.m?(x.m[0]?x.m[0].toLocaleString("ko-KR")+"원":x.m[1]+"달러"):(b[x.s].c=="y"?"1년 치":"");return'<div class="r"><div class="n">'+E(nm(x.s))+'<small>'+E(x.pl)+(b[x.s].c=="y"?" · 매년":" · 매월")+'</small></div><div class="w"><b>'+x.np.f+'</b><span class="dd'+(x.np.dd<=3?" hot":"")+'" style="font-weight:800;color:'+(x.np.dd<=3?"#b91c1c":"#3730a3")+'">'+x.np.t+'</span>'+(amt?' · '+amt:'')+'</div></div>'}).join("")+'</div>';
h+=u.map(function(s){var pl=(D.pl&&D.pl[s])||[],cur=b[s].p||"";return'<div class="amrq"><div style="display:flex;align-items:center;gap:8px"><a href="'+href(s)+'" data-room="'+s+'" style="font-weight:700;color:#111827;flex:1">'+E(nm(s))+'</a><button class="amrb g" type="button" data-x="'+s+'" style="padding:6px 10px;font-size:12.5px">빼기</button></div><select class="amrs" data-p="'+s+'" style="margin:8px 0 2px;width:100%"><option value="">요금제 고르기</option><option value="무료"'+(cur=="무료"?" selected":"")+'>무료로 써요</option>'+pl.map(function(x){var v=x[0]+" · "+x[1];return'<option value="'+E(v)+'"'+(cur==v?" selected":"")+'>'+E(x[0]+" — "+x[1])+'</option>'}).join("")+'<option value="기타"'+(cur=="기타"?" selected":"")+'>기타 · 잘 모름</option></select>'+payRow(s,cur)+'</div>'}).join("");
h+='<h3 style="margin:18px 0 6px">쓰는 AI 추가하기</h3><input class="amrs" data-q placeholder="AI 이름 검색 (예: 챗GPT, 미드저니, 캡컷)" style="width:100%;box-sizing:border-box;font-size:15px;padding:11px 12px" autocomplete="off"><div data-sug></div><p class="amrm" style="margin:10px 0 4px">많이 쓰는 AI</p><div>'+DEF.filter(function(d){return u.indexOf(d[0])<0}).map(function(d){return'<button class="amrb g" type="button" data-a="'+d[0]+'" style="margin:0 6px 6px 0;font-weight:600">+ '+E(d[1])+'</button>'}).join("")+'</div>'
+'<p class="amrm" style="margin:12px 0 0">요금은 AI만렙이 공식 요금표로 확인한 것만 보여 줘요. 달러 요금은 환율 · 세금에 따라 달라져요. 목록은 이 기기에만 저장돼요.</p>'
+'<div style="margin-top:12px">'+(ls("am_app_pfon")=="1"?'<p class="amrm">✓ 내 AI 이름 목록이 익명으로 「사람들이 많이 쓰는 AI」 순위에 보태지고 있어요. <button class="amrb g" type="button" data-pf="0">그만 보태기</button></p>':'<button class="amrb g" type="button" data-pf="1">익명으로 「많이 쓰는 AI」 순위에 보태기</button><p class="amrm" style="margin-top:6px">AI 이름과 고른 직업만, 익명 번호로 저장돼요. 요금제는 보내지 않아요.</p>')+'</div>';
el.innerHTML=h;
[].forEach.call(el.querySelectorAll("[data-p]"),function(x){x.onchange=function(){var b=box(),s=x.dataset.p;b[s]=b[s]||{u:true};b[s].p=x.value;sbox(b);draw()}});
[].forEach.call(el.querySelectorAll("[data-d]"),function(x){x.onchange=function(){var b=box(),s=x.dataset.d;if(!b[s])return;b[s].d=x.value;sbox(b);draw()}});[].forEach.call(el.querySelectorAll("[data-c]"),function(x){x.onchange=function(){var b=box(),s=x.dataset.c;if(!b[s])return;b[s].c=x.value;sbox(b);draw()}});
[].forEach.call(el.querySelectorAll("[data-x]"),function(x){x.onclick=function(){var b=box(),s=x.dataset.x;if(b[s]){delete b[s].u;delete b[s].p;if(!b[s].l)delete b[s]}sbox(b);pfSync();draw()}});
var add=function(s){var b=box();b[s]=b[s]||{};b[s].u=true;if(D.ai[s])b[s].g=D.ai[s][6];sbox(b);pfSync();draw()};
[].forEach.call(el.querySelectorAll("[data-a]"),function(x){x.onclick=function(){add(x.dataset.a)}});
var q=el.querySelector("[data-q]"),sg=el.querySelector("[data-sug]");q.oninput=function(){var v=q.value.trim().toLowerCase().replace(/\s/g,"");if(!v){sg.innerHTML="";return}var L=Object.keys(X).filter(function(s){return u.indexOf(s)<0&&(X[s][0].toLowerCase().replace(/\s/g,"").indexOf(v)>=0||s.indexOf(v)>=0)}).slice(0,8);sg.innerHTML=L.length?L.map(function(s){return'<button class="amrb g" type="button" data-a2="'+s+'" style="margin:6px 6px 0 0;font-weight:600">+ '+E(X[s][0])+'</button>'}).join(""):'<p class="amrm" style="margin:6px 0">못 찾았어요. 다른 이름으로 찾아 보세요.</p>';[].forEach.call(sg.querySelectorAll("[data-a2]"),function(x){x.onclick=function(){add(x.dataset.a2)}})};
var pfb=el.querySelector("[data-pf]");if(pfb)pfb.onclick=function(){if(pfb.dataset.pf=="1"){ls("am_app_pfon","1");pfSync()}else{ls("am_app_pfon","0");fetch(FB+"pf/"+uid()+".json",{method:"DELETE"}).catch(function(){})}draw()};
var sh=el.querySelector("[data-sh]");if(sh)sh.onclick=function(){var t="내가 쓰는 AI: "+u.map(nm).join(", ")+(cost?" (한 달 약 "+cost+")":"")+" — AI만렙에서 내 AI · 요금제 체크하기";var d={title:"내 AI · 요금제",text:t,url:location.origin+"/my-ai/"};if(navigator.share)navigator.share(d).catch(function(){});else{navigator.clipboard&&navigator.clipboard.writeText(t+" "+d.url);sh.textContent="복사됐어요 ✓"}}}
draw()})})}
window.AMROOM={room:room,com:com,use:use,mine:mine,nextPay:nextPay,gcal:gcal};

function auto(){[].forEach.call(document.querySelectorAll(".amuse[data-s]"),use);var mm=document.getElementById("ammine");if(mm&&!mm.dataset.app)mine(mm);[].forEach.call(document.querySelectorAll(".amroom[data-s]"),room);var c=document.getElementById("amcom");if(c&&!c.dataset.app)com(c)}
if(document.readyState=="loading")document.addEventListener("DOMContentLoaded",auto);else auto();
})();'''
_cm_js = _cm_js.replace('%ROLES%', json.dumps(_cm_roles, ensure_ascii=False)).replace('%DEF%', json.dumps([[s, _cm_T[s]['n']] for s in _CM_DEF], ensure_ascii=False))
open('assets/room.js', 'w', encoding='utf-8').write(_cm_js)

# /community/ 페이지
_cb = ('<h1>AI 커뮤니티 — AI마다 따로 있는 채팅방</h1><p>AI마다 채팅방이 따로 있어요. 써 본 사람한테 바로 묻고, 내가 써 본 느낌을 남겨 주세요. <b>가입 없이 익명</b>으로 쓸 수 있고, 관심 채팅방에 넣어 두면 새 글이 올라왔을 때 여기서 「새 글」로 보여요.</p>%%DATES%%'
       '<p><a class="btn" href="/app/#com">📱 앱에서 열기</a> <a class="btn" href="/rated/">⭐ 이용자 별점 순위</a> <a class="btn" href="/pros/">AI 대가들은 뭘 쓸까</a></p>'
       '<div id="amcom"><p>채팅방을 불러오는 중…</p></div>'
       '<h2 id="rules">채팅방 이용 규칙</h2><ul><li>링크 · 전화번호 · 메신저 아이디 · 욕설은 저장되지 않아요.</li><li>광고 · 도배 · 남을 깎아내리는 글은 운영자가 지워요. 같은 사람은 15초에 한 번만 보낼 수 있어요.</li><li>문제가 있는 글은 글 옆 「신고」를 눌러 주세요. 운영자가 24시간 안에 확인해 지워요. 「숨기기」를 누르면 그 사람 글이 내 화면에서 바로 사라져요.</li><li>신고 · 문의: rnrwndgur124@naver.com</li>'
       '<li>주민번호 · 주소 · 계좌번호 같은 개인정보는 쓰지 마세요.</li><li>한 줄 후기는 각 AI 페이지의 「이용자 후기」에 남기면 운영자가 확인한 뒤 올라가요.</li></ul>'
       '<script src="/assets/room.js" defer></script>')
page('/community/', 'AI 커뮤니티 — AI별 채팅방 · 써 본 사람 후기', '챗GPT, 클로드, 제미나이, 퍼플렉시티 등 AI마다 따로 있는 채팅방에서 써 본 사람에게 바로 묻고 후기를 나눠요. 가입 없이 익명으로 참여할 수 있어요.',
     'AI 커뮤니티', _cb,
     [('채팅방에 글을 쓰려면 가입해야 해요?', '아니요. 가입 없이 익명으로 쓸 수 있어요. 이름 대신 고른 직업과 무작위 4자리 번호가 보여요.'),
      ('후기와 채팅은 뭐가 달라요?', '채팅은 바로 올라가는 대화예요. 후기는 AI 페이지에 남기는 한 줄 평가로, 운영자가 확인한 뒤 올라가 다른 사람이 AI를 고를 때 참고해요.')],
     'AI 커뮤니티')
_sm = open('sitemap.xml').read()
if '/community/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/community/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('community ok', len(_CM_DEF), len(_cm_js))

_mb = ('<h1>내 AI · 요금제 체크</h1><p>지금 쓰고 있는 AI와 요금제를 체크하면 <b>한 달에 AI에 얼마 쓰는지</b> 바로 계산돼요. 겹치는 AI가 있는지, 무료로 바꿔도 될지 한눈에 보세요. 가입 없이 이 기기에만 저장되고, 앱과 같이 쓰여요.</p>%%DATES%%'
       '<div id="ammine"><p>불러오는 중…</p></div>'
       '<h2>이렇게 쓰세요</h2><ol><li>쓰는 AI를 추가하고, 각 AI 옆에서 지금 쓰는 요금제를 고르세요.</li><li>요금제를 고른 AI만 한 달 합계에 들어가요. 무료로 쓰면 「무료로 써요」를 고르세요.</li>'
       '<li>같은 일을 하는 AI에 둘 다 돈을 내고 있다면 <a href="/compare/">AI 나란히 비교</a>로 하나만 남길지 정해 보세요.</li><li>각 AI 페이지의 채팅방에서 그 요금제 쓰는 사람에게 바로 물어볼 수 있어요. <a href="/community/">AI 커뮤니티 →</a></li></ol>'
       '<script src="/assets/room.js" defer></script>')
page('/my-ai/', '내 AI · 요금제 체크 — 한 달에 AI에 얼마 쓰는지 계산', '쓰고 있는 AI와 요금제를 체크하면 한 달 AI 구독료 합계가 바로 나와요. 공식 요금표로 확인한 요금만 쓰고, 가입 없이 이 기기에만 저장돼요.',
     '내 AI · 요금제', _mb,
     [('내 AI 목록은 어디에 저장돼요?', '이 기기의 브라우저에만 저장돼요. 「익명으로 순위에 보태기」를 켠 경우에만 AI 이름 목록과 고른 직업이 익명 번호로 저장되고, 요금제는 보내지 않아요.'),
      ('요금은 정확해요?', 'AI만렙이 공식 요금표로 확인한 요금만 보여 줘요. 달러 요금은 환율과 세금에 따라 실제 결제 금액이 달라질 수 있어요.')],
     '내 AI · 요금제')
_sm = open('sitemap.xml').read()
if '/my-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/my-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
