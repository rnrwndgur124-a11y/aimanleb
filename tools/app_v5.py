# 앱 v5: 쉬운 홀로 (⑩). 첫 화면 = 큰 요금 카드(홀로그램) + 큰 버튼 4개 + 오늘의 소식 1개, 나머지는 아래로. 「가 글씨 크게」.
_ap_v5_css = ('<style>'
 '.x5-hi{font-size:27px;font-weight:900;letter-spacing:-.03em;line-height:1.3;margin:6px 0 14px;color:var(--x-ink)}'
 '.x5-card{position:relative;overflow:hidden;display:block;width:100%;text-align:left;border:0;cursor:pointer;border-radius:24px;padding:20px 20px 18px;color:#14110a;'
 'background:linear-gradient(120deg,#f6e2a8 0%,#d9c08a 20%,#cdbfff 45%,#a5f3fc 65%,#f5c6e8 85%,#f6e2a8 100%);background-size:180% 180%;animation:x5h 9s ease-in-out infinite;box-shadow:0 16px 40px rgba(165,243,252,.16),0 10px 30px rgba(201,162,75,.18)}'
 '.x5-card:after{content:"";position:absolute;inset:-40%;background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.5) 50%,transparent 58%);animation:x5s 6s ease-in-out infinite;pointer-events:none}'
 '@keyframes x5h{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}@keyframes x5s{0%{transform:translateX(-30%)}60%,100%{transform:translateX(30%)}}'
 '@media (prefers-reduced-motion:reduce){.x5-card,.x5-card:after{animation:none}}'
 '.x5-card .k{position:relative;z-index:1;display:block;font-size:17px;font-weight:700;color:#3b3222}'
 '.x5-card .v{position:relative;z-index:1;display:block;font-size:40px;font-weight:900;letter-spacing:-.03em;margin:4px 0 12px;color:#14110a}'
 '.x5-card .al{position:relative;z-index:1;display:flex;align-items:center;gap:8px;background:rgba(255,255,255,.62);border-radius:14px;padding:12px 14px;font-size:17px;font-weight:800;color:#14110a;line-height:1.35}'
 '.x5-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0}'
 '.x5-grid button{height:116px;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font-size:19px;font-weight:800;cursor:pointer;border:1.5px solid var(--x-line);background:var(--x-card);color:var(--x-ink)}'
 'html.apmode .x5-grid button{border-color:rgba(125,249,255,.22)}'
 '.x5-grid button i{font-style:normal;font-size:36px;line-height:1}'
 '.x5-grid button:first-child{background:linear-gradient(140deg,#a5f3fc,#cdbfff);color:#0b0d12;border:0}'
 '.x5-news{display:block;width:100%;text-align:left;border-radius:18px;padding:16px;border:1.5px solid var(--x-line);background:var(--x-card);cursor:pointer}'
 'html.apmode .x5-news{border-color:rgba(125,249,255,.22)}'
 '.x5-news small{display:block;font-size:15px;font-weight:800;color:#0891b2;margin-bottom:6px}html.apmode .x5-news small{color:#7df9ff}'
 '.x5-news b{display:block;font-size:18px;line-height:1.5;color:var(--x-ink);font-weight:700}'
 '.x5-down{text-align:center;font-size:15px;font-weight:700;color:var(--x-mute);margin:20px 0 4px}'
 'html.apmode #x4hi,html.apmode .x4-tick,html.apmode #apdash>.apd-hero,html.apmode #apdash>.apdue{display:none!important}'
 '.x5-big{width:auto!important;padding:0 12px!important;border-radius:99px!important;font-size:14px!important;font-weight:800!important;white-space:nowrap}'
 'html.apmode .x5-big{background:transparent!important;border:1.5px solid #7df9ff!important;color:#7df9ff!important;box-shadow:none!important}'
 'html.apmode .apbar .lg img{display:none}'
 'html.apmode .apbar .lg:before{content:"AI";display:grid;place-items:center;width:30px;height:30px;border-radius:9px;font-size:12px;font-weight:900;color:#14110a;background:conic-gradient(from 210deg,#7df9ff,#c4b5fd,#ffb4e6,#ffe48a,#7df9ff)}'
 'html.apmode .apbar .lg small{color:#7df9ff}'
 'html.x5big body{zoom:1.15}'
 'html.apmode .aptab button{font-size:12px!important}html.apmode .aptab svg{width:24px!important;height:24px!important}'
 '</style>')

_ap_v5_js = r"""<script>(function(){
function A(){return window.AP}function G(i){return document.getElementById(i)}
function E(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
function L(k,v){var a=A();if(a&&a.ls)return v===undefined?a.ls(k):a.ls(k,v);try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
function nm(s){var D=A().D;return D.ai[s]?D.ai[s][0].split(" (")[0]:s}
function money(p){p=p||"";if(/^무료/.test(p)||/^0\s*원/.test(p))return[0,0];var q=p.split(" · ").slice(1).join(" · ")||p,m=q.match(/([\d,]+)\s*원\s*\/\s*월/),m2=q.match(/([\d.]+)\s*달러\s*\/\s*월/);if(m)return[+m[1].replace(/,/g,""),0];if(m2)return[0,+m2[1]];return null}
function won(n){return Math.round(n).toLocaleString("ko-KR")+"원"}
try{if(L("am_big")=="1")document.documentElement.classList.add("x5big")}catch(e){}
function easy(){var el=G("apdash");if(!el||!A()||!A().D||G("x5e"))return;if(!G("x4hi")){setTimeout(easy,60);return}
var D=A().D,b={};try{b=JSON.parse(L("am_app_box")||"{}")}catch(e){}var my=L("am_app_role")||"",R=(D.roles||[]).filter(function(r){return r[0]==my})[0];
var FX=null;try{FX=JSON.parse(L("am_fx")||"null")}catch(e){}var r=FX&&FX.r,k=0,d=0,n=0,up=[],NP=window.AMROOM&&AMROOM.nextPay;
Object.keys(b).forEach(function(s){if(!b[s].u)return;n++;var m=money(b[s].p);if(!m)return;k+=m[0];d+=m[1];if((m[0]||m[1])&&b[s].d&&NP){var np=NP(b[s].d,b[s].c);if(np)up.push({s:s,np:np,m:m})}});up.sort(function(a,c){return a.np.n-c.np.n});
var tot=!n?"0원":d&&r?won(k+d*r):d?(k?won(k)+" + ":"")+(Math.round(d*100)/100)+"달러":won(k);
var al;if(!n)al="👆 쓰는 AI를 담으면 바로 계산돼요";else if(up.length){var x=up[0],amt=x.m[0]?won(x.m[0]):x.m[1]+"달러",when=x.np.dd==0?"오늘":x.np.dd==1?"내일":x.np.dd==2?"모레":(x.np.n.getMonth()+1)+"월 "+x.np.n.getDate()+"일";al="🔔 "+when+" "+E(nm(x.s))+" 결제 ("+amt+")"}else al="📅 결제일을 넣으면 하루 전에 알려 드려요";
var nw=D.news&&D.news[0];
var h='<div id="x5e"><div class="x5-hi">반가워요'+(R?", "+E(R[1])+"님":"")+'</div>'
+'<button class="x5-card" type="button" data-go="box"><span class="k">이번 달 AI 요금</span><span class="v">'+tot+'</span><span class="al">'+al+'</span></button>'
+'<div class="x5-grid"><button type="button" data-go="find"><i>🔍</i>AI 찾기</button><button type="button" data-go="box"><i>💳</i>내 AI 요금</button><button type="button" data-go="news"><i>📰</i>오늘 AI 소식</button><button type="button" data-go="com"><i>💬</i>물어보기</button></div>'
+(nw?'<button class="x5-news" type="button" data-go="news"><small>오늘의 소식</small><b>'+E(nw.t)+'</b></button>':"")
+'<div class="x5-down">아래로 내리면 AI 지수 · 일정 · 혜택이 더 있어요 ↓</div></div>';
el.insertAdjacentHTML("afterbegin",h);
if(!n){var q=el.querySelector(".apd-quick");if(q)G("x5e").insertAdjacentElement("afterend",q)}}
function big(){var bar=document.querySelector(".apbar");if(!bar||G("x5big"))return;var on=L("am_big")=="1";var bt=document.createElement("button");bt.type="button";bt.id="x5big";bt.className="x5-big";bt.textContent=on?"가 원래 크기":"가 글씨 크게";bt.setAttribute("aria-label","글씨 크기 바꾸기");
var first=bar.querySelector("button");if(first)bar.insertBefore(bt,first);else bar.appendChild(bt);
bt.addEventListener("click",function(){var o=L("am_big")=="1";L("am_big",o?"0":"1");document.documentElement.classList.toggle("x5big",!o);bt.textContent=o?"가 글씨 크게":"가 원래 크기"})}
var old=window.APV;window.APV=function(v){if(old)old(v);if(v=="home")setTimeout(easy,30)};
var iv=setInterval(function(){if(!A()||!A().D)return;clearInterval(iv);big();easy();var d=G("apdash");if(d&&window.MutationObserver)new MutationObserver(function(){if(!G("x5e"))setTimeout(easy,30)}).observe(d,{childList:true})},150);
})();</script>"""

_ap_v5 = _ap_v5_css + _ap_v5_js
