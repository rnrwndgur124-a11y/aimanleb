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
var CSS='.amr{border:1px solid rgba(127,127,160,.28);border-radius:16px;padding:16px;margin:18px 0;background:rgba(127,127,160,.06)}.amr h2{margin:0 0 4px;font-size:20px}.amr .amrm{font-size:13px;opacity:.75;margin:0 0 10px}'
+'.amrl{max-height:420px;overflow:auto;border-radius:12px;padding:6px 8px;background:rgba(127,127,160,.08)}.amrq{background:rgba(255,255,255,.92);color:#111827;border:1px solid rgba(0,0,0,.06);border-radius:11px;padding:8px 11px;margin:7px 0;font-size:14.5px;line-height:1.5;word-break:break-all}.amrq .w{font-size:11.5px;color:#6b7280;margin-bottom:2px}.amrq.me{background:#eef0ff}'
+'.amrf{display:flex;gap:6px;margin-top:10px}.amrf input{flex:1;min-width:0;font-size:15px;padding:11px 12px;border-radius:10px;border:1px solid rgba(127,127,160,.4);background:#fff;color:#111827}.amrb{border:0;border-radius:10px;padding:10px 14px;font-weight:700;cursor:pointer;background:#5b4cf0;color:#fff;white-space:nowrap}.amrb.g{background:rgba(127,127,160,.16);color:inherit}.amrb.on{background:#16a34a;color:#fff}'
+'.amre{font-size:13px;color:#e11d48;min-height:1em;margin:6px 0 0}.amrs{font-size:13px;padding:8px;border-radius:9px;border:1px solid rgba(127,127,160,.4);margin-top:8px;background:#fff;color:#111827}'
+'.amc{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:10px;margin:10px 0}.amcc{display:block;text-decoration:none;color:inherit;border:1px solid rgba(127,127,160,.28);border-radius:16px;padding:14px;background:rgba(127,127,160,.06)}.amcc:hover{border-color:#8b5cf6}.amcc b{font-size:16px}.amcc .p{font-size:13.5px;opacity:.85;margin:6px 0 0;line-height:1.45;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}.amcc .k{font-size:12px;opacity:.65;margin-top:6px}.amcc .n{float:right;background:#e11d48;color:#fff;border-radius:99px;font-size:11px;padding:1px 7px;font-weight:700}';
function css(){if(document.getElementById("amrcss"))return;var s=document.createElement("style");s.id="amrcss";s.textContent=CSS;document.head.appendChild(s)}
function room(el){css();var s=el.dataset.s,nm=el.dataset.n||s,me=uid().slice(-4),timer=null;
var f=fol().indexOf(s)>=0,myj=ls("am_app_role")||"";
el.className+=" amr";el.innerHTML='<h2>💬 '+E(nm)+' 채팅방</h2><p class="amrm">이 AI 써 본 사람들끼리 묻고 답해요. 가입 없이 익명으로, 모두에게 보여요. 링크 · 연락처 · 욕설은 올라가지 않아요.</p>'
+'<div class="amrl" id="amrl-'+s+'"><p class="amrm">불러오는 중…</p></div>'
+(myj?'':'<select class="amrs" aria-label="내 직업(선택)"><option value="">내 직업(선택) — 이름 대신 보여요</option>'+Object.keys(ROLES).map(function(k){return'<option value="'+k+'">'+E(ROLES[k])+'</option>'}).join("")+'</select>')
+'<div class="amrf"><input maxlength="200" placeholder="200자까지 · 예: 무료로도 PDF 요약 되나요?" autocomplete="off" aria-label="채팅 입력"><button class="amrb" type="button">보내기</button></div><p class="amre"></p>'
+'<p style="margin:8px 0 0"><button class="amrb g'+(f?" on":"")+'" type="button" data-f>'+(f?"✓ 관심 채팅방":"☆ 관심 채팅방에 추가")+'</button> <a href="/community/" style="font-size:13.5px;margin-left:6px">다른 AI 채팅방 →</a></p>';
var L=el.querySelector(".amrl"),I=el.querySelector("input"),B=el.querySelector(".amrf button"),M=el.querySelector(".amre"),S=el.querySelector("select");
function load(){fetch(FB+"ch/"+s+'.json?orderBy="$key"&limitToLast=50').then(function(r){return r.json()}).then(function(d){var A=Object.keys(d||{}).map(function(k){return d[k]}).filter(function(m){return m&&m.t&&!BAD.test(m.t)}).sort(function(a,b){return a.d-b.d});var bt=L.scrollHeight-L.scrollTop-L.clientHeight<40;
L.innerHTML=A.length?A.map(function(m){return'<div class="amrq'+(m.u==me?" me":"")+'"><div class="w">'+E((ROLES[m.j]||"익명")+" · "+m.u)+" · "+ago(m.d)+'</div>'+E(m.t)+'</div>'}).join(""):'<p class="amrm" style="margin:8px 2px">아직 글이 없어요. 써 본 느낌이나 궁금한 점을 처음으로 남겨 보세요.</p>';if(bt)L.scrollTop=L.scrollHeight;if(A.length)ls("am_seen_"+s,String(A[A.length-1].d))}).catch(function(){L.innerHTML='<p class="amrm">채팅을 불러오지 못했어요. 잠시 뒤 다시 열어 주세요.</p>'})}
function send(){var t=I.value.trim();if(!t)return;if(BAD.test(t)){M.textContent="링크 · 연락처 · 욕설은 올릴 수 없어요";return}var last=+(ls("am_ch_last")||0);if(Date.now()-last<15000){M.textContent="조금 뒤에 다시 보내 주세요(15초)";return}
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
window.AMROOM={room:room,com:com};
function auto(){[].forEach.call(document.querySelectorAll(".amroom[data-s]"),room);var c=document.getElementById("amcom");if(c&&!c.dataset.app)com(c)}
if(document.readyState=="loading")document.addEventListener("DOMContentLoaded",auto);else auto();
})();'''
_cm_js = _cm_js.replace('%ROLES%', json.dumps(_cm_roles, ensure_ascii=False)).replace('%DEF%', json.dumps([[s, _cm_T[s]['n']] for s in _CM_DEF], ensure_ascii=False))
open('assets/room.js', 'w', encoding='utf-8').write(_cm_js)

# /community/ 페이지
_cb = ('<h1>AI 커뮤니티 — AI마다 따로 있는 채팅방</h1><p>AI마다 채팅방이 따로 있어요. 써 본 사람한테 바로 묻고, 내가 써 본 느낌을 남겨 주세요. <b>가입 없이 익명</b>으로 쓸 수 있고, 관심 채팅방에 넣어 두면 새 글이 올라왔을 때 여기서 「새 글」로 보여요.</p>%%DATES%%'
       '<p><a class="btn" href="/app/#com">📱 앱에서 열기</a> <a class="btn" href="/rated/">⭐ 이용자 별점 순위</a> <a class="btn" href="/pros/">AI 대가들은 뭘 쓸까</a></p>'
       '<div id="amcom"><p>채팅방을 불러오는 중…</p></div>'
       '<h2>이용 규칙</h2><ul><li>링크 · 전화번호 · 메신저 아이디 · 욕설은 저장되지 않아요.</li><li>광고 · 도배 · 남을 깎아내리는 글은 운영자가 지워요. 같은 사람은 15초에 한 번만 보낼 수 있어요.</li>'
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
