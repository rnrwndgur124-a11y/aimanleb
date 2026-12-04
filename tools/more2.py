#!/usr/bin/env python3
"""검색어 맞춤 페이지: /find/(나한테 맞는 AI 찾기), /chatgpt-free-vs-paid/, /chatgpt-not-working/.
python3 tools/more2.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'grow.py')).read()
_g = {'__file__': os.path.join(HERE, 'grow.py')}
exec(_src[:_src.find('def prompt_box')], _g)
page, TODAY = _g['page'], _g['TODAY']
os.chdir(os.path.dirname(HERE))
out = []

# 1) 나한테 맞는 AI 찾기
FIND = r'''<style>.qz{border:1px solid #e3e5f0;border-radius:16px;padding:16px;margin:14px 0;background:#fff}.qz h3{margin:0 0 10px;font-size:18px}
.qz button{display:block;width:100%;text-align:left;border:1px solid #d9dcea;background:#f8f9fd;border-radius:12px;padding:13px 14px;margin:8px 0;font-size:16px;cursor:pointer}
.qz button:hover{border-color:#5b4cf0}.qz .bar{height:6px;background:#eef;border-radius:9px;overflow:hidden;margin-bottom:12px}.qz .bar i{display:block;height:100%;background:#5b4cf0;transition:width .3s}
.res{border:2px solid #5b4cf0;border-radius:16px;padding:16px;margin:14px 0;background:#faf9ff}.res h3{margin:0 0 6px;font-size:20px}.res .alt{font-size:14.5px;color:#555}</style>
<span class="meta" style="color:var(--brand);font-weight:700">🧭 30초 테스트</span>
<h1>나한테 맞는 AI 찾기</h1>
<p><strong>질문 4개</strong>에 답하면 지금 나한테 맞는 AI를 골라 드려요. 가입·로그인 없이 바로 됩니다. 결과는 이 화면에만 보이고 어디에도 저장하지 않아요.</p>
<div class="qz" id="qz"></div>
<div id="qres"></div>
<p class="small" style="color:#777">추천은 AI만렙의 도구 정리(2026년 12월 기준)를 바탕으로 한 출발점이에요. 같은 질문을 <a href="/vs/">AI 비교</a>에서 직접 넣어 보면 가장 정확해요.</p>
<script>(function(){
var Q=[["AI로 제일 하고 싶은 일은?",[["글쓰기·질문·공부","chat"],["그림·사진 만들기","image"],["영상 만들기","video"],["목소리·노래 만들기","voice"],["회의록·번역·PPT 같은 업무","work"],["코딩·앱 만들기","code"]]],
["돈은 얼마나 쓸 생각이에요?",[["무조건 무료","free"],["필요하면 월 1~3만 원","mid"],["좋으면 더 써도 됨","high"]]],
["주로 어디서 써요?",[["휴대폰","phone"],["컴퓨터","pc"],["둘 다","both"]]],
["제일 중요한 건?",[["한국어가 자연스러운 것","ko"],["최신 정보·출처","src"],["결과물 품질","q"],["쉽고 빠른 것","easy"]]]];
var R={chat:{free:["챗GPT 무료","/what/chatgpt/","가장 많이 쓰는 AI라 자료·사용법이 제일 많아요.",["제미나이(구글 계정만 있으면 무료)","/what/gemini/"]],mid:["클로드","/what/claude/","긴 글 정리·자연스러운 업무 글쓰기에 강해요.",["챗GPT Plus","/what/chatgpt/"]],high:["챗GPT + 클로드 같이","/vs/chatgpt-vs-claude/","질문마다 둘 다 넣어 보고 좋은 답을 고르는 사람이 많아요.",["제미나이","/what/gemini/"]]},
image:{free:["제미나이 이미지(나노바나나)","/tools/image/","구글 계정만 있으면 무료로 그림을 만들고 내 사진도 고칠 수 있어요.",["챗GPT 이미지","/tools/image/"]],mid:["챗GPT 이미지","/tools/image/","말로 조금씩 고치기 쉽고 글자 넣기에 강해요.",["캔바 AI(카드뉴스·썸네일)","/tools/image/"]],high:["미드저니","/what/midjourney/","분위기 있는 그림 품질이 뛰어나요(유료만).",["어도비 파이어플라이","/tools/image/"]]},
video:{free:["캡컷 AI","/tools/video/","쇼츠 편집·자동 자막을 무료로 시작할 수 있어요.",["클링 무료 맛보기","/tools/video/"]],mid:["클링","/tools/video/","사진 한 장으로 자연스럽게 움직이는 영상을 만들어요.",["비오(구글 Flow)","/tools/video/"]],high:["런웨이 · 비오","/tools/video/","편집 기능과 소리까지 있는 영상이 필요할 때.",["힉스필드","/tools/video/"]]},
voice:{free:["수노 무료","/what/suno/","가사와 장르만 적으면 노래를 만들어요.",["타입캐스트 맛보기","/tools/voice/"]],mid:["타입캐스트","/tools/voice/","한국어 내레이션 목소리가 많아요.",["일레븐랩스","/tools/voice/"]],high:["일레븐랩스","/tools/voice/","사람 같은 목소리·더빙에 강해요.",["수노 유료","/what/suno/"]]},
work:{free:["클로바노트 · 파파고","/tools/work/","한국어 회의록·번역을 무료로 시작해요.",["노트북LM(자료 정리)","/what/notebooklm/"]],mid:["감마(PPT) · 딥엘(번역)","/tools/work/","발표 자료 초안과 자연스러운 번역.",["노션 AI","/tools/work/"]],high:["클로드 + 감마","/tools/work/","문서 정리는 클로드, 발표는 감마로.",["챗GPT Plus","/what/chatgpt/"]]},
code:{free:["클로드 · 챗GPT 무료로 배우기","/how/code-beginner/","코드를 설명해 달라고 하며 배우는 게 시작이에요.",["리플릿","/tools/code/"]],mid:["러버블 · 커서","/tools/code/","코딩 몰라도 웹 앱 시제품을 만들 수 있어요.",["깃허브 코파일럿","/tools/code/"]],high:["클로드 코드 · 코덱스","/tools/code/","말로 시키면 파일을 고치고 실행까지 해요.",["커서","/tools/code/"]]}};
var A=[],box=document.getElementById('qz'),res=document.getElementById('qres');
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function show(){var i=A.length;if(i>=Q.length)return done();var q=Q[i];box.innerHTML='<div class="bar"><i style="width:'+(i/Q.length*100)+'%"></i></div><h3>'+(i+1)+'. '+esc(q[0])+'</h3>'+q[1].map(function(o,j){return '<button data-j="'+j+'">'+esc(o[0])+'</button>'}).join('')}
box.addEventListener('click',function(e){var b=e.target.closest('button[data-j]');if(!b)return;A.push(Q[A.length][1][+b.dataset.j][1]);show()});
function done(){var r=R[A[0]][A[1]],tip=[];if(A[3]==='ko')tip.push('한국어가 중요하면 화면까지 한국어인 <a href="/what/wrtn/">뤼튼</a>도 편해요.');if(A[3]==='src')tip.push('출처가 중요하면 <a href="/what/perplexity/">퍼플렉시티</a>를 같이 쓰세요.');if(A[2]==='phone')tip.push('휴대폰이면 앱을 깔아 음성으로 물어보면 훨씬 편해요.');if(A[3]==='easy')tip.push('처음이면 <a href="/how/">AI 활용법</a>의 복사용 질문부터 써 보세요.');
box.innerHTML='<div class="bar"><i style="width:100%"></i></div><h3>결과가 나왔어요 👇</h3><button id="again">다시 하기</button>';
res.innerHTML='<div class="res"><div class="small" style="color:#5b4cf0;font-weight:700">회장님께 맞는 AI</div><h3>'+esc(r[0])+'</h3><p>'+esc(r[2])+'</p><p class="alt">함께 보면 좋은 것: <a href="'+r[3][1]+'">'+esc(r[3][0])+'</a></p>'+(tip.length?'<p class="alt">'+tip.join('<br>')+'</p>':'')+'<p><a class="cta" href="'+r[1]+'">자세히 보기 →</a><a class="cta g" href="/vs/">직접 비교해 보기</a></p><p class="small"><a href="#" id="shr">결과 링크 복사</a></p></div>';
document.getElementById('again').onclick=function(){A=[];res.innerHTML='';show()};
document.getElementById('shr').onclick=function(e){e.preventDefault();var t='나한테 맞는 AI는 「'+r[0]+'」래요. 30초 테스트 👉 https://aimanleb.com/find/';try{navigator.clipboard.writeText(t);this.textContent='복사했어요 ✓'}catch(x){}};
res.scrollIntoView({behavior:'smooth',block:'start'})}
show()})();</script>'''
FIND = FIND.replace('회장님께 맞는 AI', '나한테 맞는 AI')
out.append(page('/find/', '나한테 맞는 AI 찾기 - 30초 테스트로 무료 AI 추천 | AI만렙',
                '질문 4개에 답하면 글쓰기·그림·영상·목소리·업무·코딩 중 나한테 맞는 AI를 추천해 드려요. 가입 없이 무료, 결과 공유 가능.',
                'AI 찾기 테스트', FIND,
                [('어떤 AI를 써야 할지 모르겠어요', '하고 싶은 일, 쓸 수 있는 돈, 쓰는 기기, 중요한 점 4가지만 고르면 AI만렙이 정리한 도구 중에서 맞는 걸 추천해 드려요.'),
                 ('결과가 저장되나요?', '아니요. 결과는 화면에만 보이고 어디에도 저장하지 않아요.')], '나한테 맞는 AI 찾기'))

# 2) 챗GPT 무료 vs 유료
FP = '''<span class="meta" style="color:var(--brand);font-weight:700">💳 챗GPT 요금 · 2026년 12월 확인</span>
<h1>챗GPT 무료 vs 유료 차이: 무료로 어디까지 되고, 언제 결제할까?</h1>
<p><strong>한 줄 요약</strong>: 챗GPT는 <b>무료로도 글 대화는 사실상 무제한</b>이에요. 사진·파일 올리기, 이미지 만들기, 음성 대화, 심층 리서치는 무료에서 횟수가 적고, 유료로 갈수록 늘어나요. <b>추론(생각하는) 모델은 Plus부터</b>예요.</p>
<h2>요금제 한눈에</h2>
<div class="tw"><table><thead><tr><th>요금제</th><th>가격(참고)</th><th>무엇이 달라지나</th><th>이런 사람</th></tr></thead><tbody>
<tr><td><b>무료</b></td><td>0원</td><td>글 대화 무제한(악용 방지 제한은 있음). 업로드·이미지·음성·심층 리서치·메모리는 제한적</td><td>가끔 질문, 처음 써 보는 사람</td></tr>
<tr><td><b>Go</b></td><td>미국 월 8달러 · 한국 앱 결제 13,000원</td><td>무료보다 도구 사용·업로드·이미지·음성 횟수와 메모리가 늘어남. <b>광고가 붙을 수 있음</b>. 추론 모델 없음</td><td>무료 한도에 자주 걸리는 사람</td></tr>
<tr><td><b>Plus</b></td><td>월 20달러 · 한국 29,000원</td><td>추론 모델, 프로젝트, 예약 작업, 맞춤 GPT, 심층 리서치·코덱스 확대, 새 기능 먼저 사용</td><td>업무·공부에 매일 쓰는 사람</td></tr>
<tr><td><b>Pro</b></td><td>월 100·200·500달러 3단계</td><td>Plus 전부 + 더 강한 추론, 더 긴 작업, 이미지 무제한·더 빠름, 최대 심층 리서치</td><td>하루 종일 AI로 일하는 사람·개발자</td></tr>
</tbody></table></div>
<p class="small" style="color:#777">기능은 OpenAI 공식 요금제 페이지(2026년 12월 3일 확인) 기준이에요. 공식 페이지는 접속 지역에 따라 가격을 따로 보여 줘서, 원화 금액은 한국 앱스토어 표시(Go 13,000원, 2026년 10월 확인)와 국내 정리 글(Plus 29,000원, 2026년 9월 확인)을 참고로 적었어요. 웹 결제는 달러 기준이라 환율에 따라 달라지니 <b>결제 화면 금액이 정답</b>이에요.</p>
<h2>결제하기 전에 이렇게 판단하세요</h2>
<ol><li><b>일주일만 무료로 써 보기</b>: 한도에 걸린다는 안내가 몇 번 뜨는지 세어 보세요.</li>
<li><b>한도에 자주 걸린다</b> → Go. 단, 광고가 붙을 수 있어요.</li>
<li><b>어려운 문제·긴 문서·업무 자동화</b>가 필요하다 → Plus(추론 모델·프로젝트).</li>
<li><b>결제 전 다른 무료 AI도 써 보기</b>: <a href="/what/gemini/">제미나이</a>·<a href="/what/claude/">클로드</a>도 무료로 시작돼요. <a href="/vs/chatgpt-vs-gemini/">챗GPT vs 제미나이</a>, <a href="/vs/chatgpt-vs-claude/">챗GPT vs 클로드</a>에서 비교해 보세요.</li></ol>
<div class="box">⚠️ “챗GPT 플러스 반값 공유” 같은 계정 공유·대리 결제는 OpenAI 약관상 계정이 막힐 수 있어요. 내 대화 기록도 남에게 보일 수 있으니 추천하지 않아요.</div>
<p><a class="cta" href="/find/">🧭 나한테 맞는 AI 30초 테스트</a><a class="cta g" href="/what/chatgpt/">챗GPT 자세히</a><a class="cta g" href="/stats/">AI 순위 2026</a></p>'''
out.append(page('/chatgpt-free-vs-paid/', '챗GPT 무료 vs 유료 차이 2026 - Go·Plus·Pro 가격과 무료 한도 정리 | AI만렙',
                 '챗GPT 무료로 어디까지 되나? 무료·Go·Plus·Pro 차이와 가격(Go 13,000원, Plus 29,000원 참고), 결제 전 판단법을 2026년 12월 공식 페이지 기준으로 정리.',
                 '<a href="/what/chatgpt/">챗GPT</a> › 무료 vs 유료', FP,
                 [('챗GPT 무료로 어디까지 되나요?', '글 대화는 사실상 무제한이에요. 파일·사진 업로드, 이미지 만들기, 음성 대화, 심층 리서치, 메모리는 횟수가 제한돼요(2026년 12월 OpenAI 공식 요금제 페이지 기준).'),
                  ('챗GPT Go와 Plus 차이는?', 'Go는 무료보다 횟수와 메모리가 늘어나는 저가 요금제이고 광고가 붙을 수 있어요. 추론 모델, 프로젝트, 맞춤 GPT, 예약 작업은 Plus부터예요.'),
                  ('챗GPT 유료 가격은 얼마예요?', 'Go는 미국 월 8달러(한국 앱 결제 13,000원), Plus는 월 20달러(한국 29,000원 안팎), Pro는 월 100·200·500달러 3단계예요. 결제 화면 금액이 최종이에요.')],
                 '챗GPT 무료 vs 유료 차이'))

# 3) 챗GPT 안 될 때
NW = '''<span class="meta" style="color:var(--brand);font-weight:700">🛠 문제 해결</span>
<h1>챗GPT 안 될 때 해결법: 오류·먹통·답이 멈출 때 순서대로</h1>
<p><strong>한 줄 요약</strong>: 먼저 <b>챗GPT 서버 문제인지</b>(나만 안 되는지) 확인하고, 아니면 <b>새로고침 → 새 대화 → 로그아웃 후 다시 로그인 → 브라우저·앱 바꾸기</b> 순서로 해 보세요. 대부분 여기서 풀려요.</p>
<h2>1. 나만 안 되는 건지 확인 (10초)</h2>
<ul><li>OpenAI 공식 상태 페이지 <a href="https://status.openai.com" rel="nofollow noopener" target="_blank">status.openai.com</a>에서 장애 표시가 있는지 봐요.</li>
<li>장애 중이면 할 수 있는 게 없어요. 잠깐 <a href="/what/gemini/">제미나이</a>나 <a href="/what/claude/">클로드</a>를 쓰거나 <a href="/vs/" style="white-space:nowrap">AI 비교</a>에서 다른 AI로 바로 이어서 물어보세요.</li></ul>
<h2>2. 증상별 해결</h2>
<div class="tw"><table><thead><tr><th>증상</th><th>먼저 해 볼 것</th></tr></thead><tbody>
<tr><td>답이 중간에 멈춤</td><td>“이어서 써 줘”라고 보내기 → 안 되면 새로고침 후 마지막 질문을 다시 보내기</td></tr>
<tr><td>“오류가 발생했습니다” 반복</td><td>새 대화 열기 → 대화가 너무 길면 요약을 받아 새 대화에 붙여 넣기</td></tr>
<tr><td>로그인이 안 됨</td><td>로그아웃 → 브라우저 쿠키 삭제 또는 시크릿 창 → 가입할 때 쓴 방식(구글·애플·이메일) 그대로 로그인</td></tr>
<tr><td>“한도에 도달했습니다”</td><td>안내된 시간까지 기다리거나 가벼운 모델로 바꾸기. 자주 걸리면 <a href="/chatgpt-free-vs-paid/">요금제 차이</a> 확인</td></tr>
<tr><td>파일·사진이 안 올라감</td><td>파일 크기 줄이기, PDF는 글자가 있는 파일인지 확인(스캔본은 인식이 약함), 다른 브라우저로 시도</td></tr>
<tr><td>앱만 안 됨</td><td>앱 최신 버전으로 업데이트 → 앱 강제 종료 후 다시 열기 → 와이파이·데이터 바꿔 보기</td></tr>
<tr><td>회사·학교 인터넷에서만 안 됨</td><td>그 네트워크에서 막아 둔 경우가 많아요. 휴대폰 데이터로 확인</td></tr>
</tbody></table></div>
<h2>3. 그래도 안 되면</h2>
<ol><li>브라우저 확장 프로그램(광고 차단 등)을 끄고 다시 시도</li><li>VPN을 쓰고 있으면 끄기</li><li>OpenAI 도움말 센터(help.openai.com)에서 문의</li></ol>
<div class="box">💡 급할 때는 같은 질문을 다른 AI에 바로 넣는 게 제일 빨라요. <a href="/vs/">AI 비교</a>는 한 번에 여러 AI에 물어볼 수 있어요.</div>
<p><a class="cta" href="/find/">🧭 나한테 맞는 AI 찾기</a><a class="cta g" href="/tools/chat/">다른 AI 채팅 서비스</a></p>'''
out.append(page('/chatgpt-not-working/', '챗GPT 안 될 때 해결법 - 오류·먹통·로그인·한도 증상별 정리 | AI만렙',
                 '챗GPT가 안 되거나 답이 멈출 때: 서버 장애 확인법, 오류 반복·로그인 안 됨·한도 도달·파일 업로드 실패·앱 오류를 증상별로 순서대로 해결.',
                 '<a href="/what/chatgpt/">챗GPT</a> › 안 될 때', NW,
                 [('챗GPT가 갑자기 안 돼요', '먼저 status.openai.com에서 장애인지 확인하세요. 장애가 아니면 새로고침, 새 대화, 로그아웃 후 다시 로그인, 다른 브라우저·앱 순서로 해 보세요.'),
                  ('챗GPT 답이 중간에 멈춰요', '“이어서 써 줘”라고 보내 보고, 안 되면 새로고침 후 마지막 질문을 다시 보내세요. 대화가 너무 길면 새 대화에서 다시 시작하는 게 좋아요.')],
                 '챗GPT 안 될 때 해결법'))

sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n' % (p, TODAY) for p in out if 'https://aimanleb.com' + p + '<' not in sm)
open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
open('/tmp/newurls.txt', 'w').write('\n'.join('https://aimanleb.com' + p for p in out))
print(out)
