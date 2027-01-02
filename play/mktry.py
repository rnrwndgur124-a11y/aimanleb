# 회장님만 눌러 보는 시험판: /try/ (자료는 /play/ 것을 같이 쓰고, 기록은 따로 둔다)
import os,shutil,re
V='/home/claude/v3/';T='/home/claude/aimanleb/try/';shutil.rmtree(T,ignore_errors=True);os.makedirs(T)
s=open(V+'index.html',encoding='utf-8').read()
SH="""<script>(()=>{const P='t3_',L=localStorage,S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem;try{if(!g.call(L,P+'__i')){const K=[];for(let i=0;i<L.length;i++)K.push(L.key(i));for(const k of K)if(!k.startsWith(P))s.call(L,P+k,g.call(L,k));s.call(L,P+'__i','1')}}catch(e){}
S.getItem=function(k){return g.call(this,this===L?P+k:k)};S.setItem=function(k,v){return s.call(this,this===L?P+k:k,v)};S.removeItem=function(k){return r.call(this,this===L?P+k:k)};const wipe=()=>{const K=[];for(let i=0;i<L.length;i++)K.push(L.key(i));for(const k of K)if(k.startsWith(P))r.call(L,k);s.call(L,P+'__i','1')};S.clear=function(){if(this===L)wipe()};
try{const F=IDBFactory.prototype,o=F.open,d=F.deleteDatabase;F.open=function(n,...a){return o.call(this,P+n,...a)};F.deleteDatabase=function(n){return d.call(this,P+n)}}catch(e){}
const NO=/firebase|googleapis|identitytoolkit|securetoken/i,f=window.fetch;window.fetch=function(u,o){return NO.test(String(u&&u.url||u))?Promise.reject(new Error('시험판')):f.apply(this,arguments)};const xo=XMLHttpRequest.prototype.open;XMLHttpRequest.prototype.open=function(m,u,...a){return xo.call(this,m,NO.test(String(u))?'about:blank':u,...a)};navigator.sendBeacon=()=>false;
addEventListener('load',()=>{const b=document.createElement('div');b.setAttribute('data-noi18n','1');b.style.cssText='position:fixed;right:4px;top:52%;z-index:99990;display:flex;flex-direction:row-reverse;gap:5px;font:13px Jua,sans-serif';b.innerHTML='<i data-k="o">시험판</i><i data-k="g">곡옥 +1만</i><i data-k="n">처음부터</i>';const sh=v=>{for(const q of b.querySelectorAll('[data-k=g],[data-k=n]'))q.style.display=v?'':'none'};for(const i of b.children)i.style.cssText='font-style:normal;padding:6px 9px 5px;border-radius:8px;background:rgba(20,16,26,.86);color:#ffe08a;border:1px solid rgba(255,224,138,.5);cursor:pointer;text-align:center';for(const k of['pointerdown','touchstart','mousedown'])b.addEventListener(k,e=>e.stopPropagation());let c=0,op=0;sh(0);b.onclick=e=>{e.stopPropagation();const k=e.target.dataset.k;if(k==='o'){op=!op;sh(op);return}if(k==='g'){SV.gem=(SV.gem||0)+10000;try{save()}catch(x){}const w=window.__msw;if(document.querySelector('#pdMs.on .pdAc'))w.show();e.target.textContent='곡옥 '+Math.floor(SV.gem).toLocaleString()}else if(k==='n'){if(!c){c=1;e.target.textContent='정말? 한 번 더';setTimeout(()=>{c=0;e.target.textContent='처음부터'},3000)}else{window.save=()=>{};wipe();location.reload()}}};document.body.appendChild(b)})})();</script>"""
i=s.lower().index('<script'); s=s[:i]+'<meta charset="utf-8"><base href="/play/"><meta name="robots" content="noindex,nofollow">'+SH+s[i:]
assert s.count('src="mysw.js"')==1; s=s.replace('src="mysw.js"','src="/try/mysw.js"'); assert s.count('src="myth.js"')==1; s=s.replace('src="myth.js"','src="/try/myth.js"'); shutil.copy(V+'myth.js',T)
import glob,filecmp
for q in sorted(glob.glob(V+'*.js')):
    f=os.path.basename(q); p='/home/claude/aimanleb/play/'+f
    if f in ('mysw.js','myth.js','onesw.js','hit.js','nick.js','one.js'): continue
    if os.path.exists(p) and filecmp.cmp(q,p,False): continue
    if s.count('src="%s"'%f)!=1: print('안 부름',f); continue
    print('바뀐 파일',f); s=s.replace('src="%s"'%f,'src="/try/%s"'%f); shutil.copy(q,T)
for f in ('onesw.js','hit.js','nick.js'):
    assert s.count('src="%s"'%f)==1,f; s=s.replace('src="%s"'%f,'src="/try/%s"'%f); shutil.copy(V+f,T)
b="SWK[k] + g + '.webp'";assert s.count(b)==1; s=s.replace(b,"(g >= 10 ? '/try/' + SWK[k].replace('skin/', '') : SWK[k]) + g + '.webp'")
b="MV.swP = (sk, r) => 'skin/swp_'";assert s.count(b)==1; s=s.replace(b,"MV.swP = (sk, r) => '/try/swp_'")
for q in glob.glob(V+'skin/swp_*.webp'): shutil.copy(q,T)
import time,re as _re; VV=str(int(time.time()))  # 옛 파일이 섞이지 않게 주소 끝에 판 번호
s=_re.sub(r'(/try/[a-z0-9]+\.js)"',lambda m:m.group(1)+'?v='+VV+'"',s)
open(T+'index.html','w',encoding='utf-8').write(s)
m=open(V+'mysw.js',encoding='utf-8').read();assert m.count('bgt/forge.webp')==1;open(T+'mysw.js','w',encoding='utf-8').write(m.replace('bgt/forge.webp','/try/forge.webp'))
shutil.copy(V+'bgt/forge.webp',T)
for n in('guk','guk2','guk3'):
    for g in(10,11,12):shutil.copy(V+f'skin/sw_{n}_{g}.webp',T)
print(sum(os.path.getsize(T+f) for f in os.listdir(T))//1024,'KB',len(os.listdir(T)))
