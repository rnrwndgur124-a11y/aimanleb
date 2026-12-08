"""첫 화면 손질 (2026-12-06, 회장님 지시 — 「AI로 대충 만든 쓸모없는 사이트」로 보이지 않게).

처음 온 사람이 첫 화면에서 바로 쓸모를 느끼게 한다.
1) 검색창 바로 아래에 「가입 없이 바로 써 보는 도구」 6개와 「처음이라면 이 5개」를 넣는다.
2) 종류별 칩에 붙은 개수 숫자(824·885·766 …)를 뺀다. 큰 숫자 나열은 자동으로 찍어 낸 목록처럼 보인다.
3) 첫 문장을 개수 대신 「무엇을 확인해 주는지」로 바꾼다.
taaft.py 마지막(dir·og·search 다음)에 실행된다. 표시 <!--USEFUL--> … <!--/USEFUL--> 로 여러 번 돌려도 한 번만 들어간다.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'index.html')

TOOLS = [
    ('💰', '유튜브 수익 창출 계산기', '구독자 · 시청 시간을 넣으면 조건까지 남은 숫자와 한 달 예상 수익', '/youtube-monetization-check/'),
    ('⏱️', '대본 길이 계산기', '대본을 붙여 넣으면 내 말하기 속도로 몇 분짜리 영상인지', '/script-length/'),
    ('🖼️', '썸네일 미리보기', '휴대폰 목록 크기로 줄여도 글자가 읽히는지 바로 확인', '/thumbnail-preview/'),
    ('🎣', '쇼츠 첫 문장 만들기', '주제만 넣으면 시작 멘트 16개, 복사해서 고쳐 쓰기', '/hook-maker/'),
    ('💬', '리뷰 답글 예시 30개', '칭찬 · 불만 리뷰별 사장님 답글, 가게 이름 넣고 복사', '/review-reply/'),
    ('🧮', 'AI 구독료 계산기', '쓰고 있는 AI 요금을 원화로 더해 한 달에 얼마인지', '/calc/'),
]

FIRST = [
    ('챗GPT', '/tool/chatgpt/', '뭐든 처음 물어볼 때. 무료로 시작하고, 글 · 요약 · 사진 설명까지 두루 돼요.'),
    ('제미나이', '/tool/gemini/', '구글 계정만 있으면 바로. 지메일 · 드라이브 · 유튜브와 이어져요.'),
    ('클로드', '/tool/claude/', '긴 글 정리와 글쓰기. 보고서 · 자기소개서 다듬기에 많이 써요.'),
    ('퍼플렉시티', '/tool/perplexity/', '출처가 달린 검색. 답 아래 원문 링크로 바로 확인해요.'),
    ('뤼튼', '/tool/wrtn/', '한국 회사가 만든 무료 AI. 한국어 화면이라 처음 쓰기 편해요.'),
]

CSS = ('<style>.usef{max-width:1000px;margin:8px auto 22px;padding:0 2px}.usef h2{font-size:21px;letter-spacing:-.02em;margin:26px 0 4px;color:#fafafa}'
       '.usef .sub{margin:0 0 12px;color:#a1a1aa;font-size:14px}.usef .ug{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:10px}'
       '.usef a.uc{display:flex;gap:14px;align-items:flex-start;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.09);border-radius:16px;padding:16px;text-decoration:none;color:#f4f4f5;transition:border-color .15s,background .15s}'
       '.usef a.uc:hover{border-color:rgba(167,139,250,.55);background:rgba(255,255,255,.06)}.usef .ui{font-size:20px;line-height:1;flex:0 0 40px;height:40px;border-radius:11px;background:rgba(139,92,246,.14);display:flex;align-items:center;justify-content:center}.usef .ut{font-weight:700;font-size:16px;display:block;margin-bottom:3px;letter-spacing:-.01em}'
       '.usef .ud{font-size:13.5px;color:#a1a1aa;line-height:1.5}.usef ol.u5{list-style:none;margin:0;padding:0;display:grid;gap:8px;counter-reset:u5}'
       '.usef ol.u5 li{background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.09);border-radius:14px;padding:13px 16px;color:#d4d4d8;font-size:15px;line-height:1.55;counter-increment:u5}.usef ol.u5 li:before{content:counter(u5);display:inline-block;width:22px;color:#a78bfa;font-weight:800}'
       '.usef ol.u5 b a{color:#fff;text-decoration:none;border-bottom:1px solid rgba(167,139,250,.6)}.usef .un{margin:10px 0 0;font-size:13px;color:#a1a1aa}.usef .un a{color:#c4b5fd}'
       '.hub{margin:4px 0 6px}.hubh{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:18px 0 10px}.hubh h2{margin:0!important}.hubh a{color:#c4b5fd;font-size:14px;text-decoration:none;white-space:nowrap}'
       '.hubg{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}@media(max-width:900px){.hubg{grid-template-columns:1fr 1fr}}@media(max-width:380px){.hubg{grid-template-columns:1fr}}'
       '.hubc{display:flex;flex-direction:column;gap:6px;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.09);border-radius:18px;padding:16px;text-decoration:none;color:#f4f4f5;min-height:150px;transition:border-color .15s,transform .15s}'
       '.hubc:hover{border-color:rgba(167,139,250,.55);transform:translateY(-2px)}.hubk{font-size:11.5px;font-weight:700;letter-spacing:.02em;color:#a78bfa}.hubk.hot{color:#fb923c}.hubc b{font-size:17px;letter-spacing:-.02em;color:#fff}'
       '.hubc p{margin:0;color:#a1a1aa;font-size:13.5px;line-height:1.5}.hubc ol{margin:2px 0 0;padding:0;list-style:none;font-size:14px;color:#e4e4e7}.hubc ol li{display:flex;gap:8px;padding:3px 0}.hubc ol li i{font-style:normal;color:#a78bfa;font-weight:800;width:14px}.hubc ol li span{margin-left:auto;color:#71717a;font-size:12.5px}'
       '.hubc .hubm{margin-top:auto;font-size:12.5px;color:#c4b5fd}.hubapp{display:flex;align-items:center;gap:14px;margin:10px 0 0;padding:14px 16px;border-radius:16px;text-decoration:none;color:#e4e4e7;background:linear-gradient(135deg,rgba(91,76,240,.22),rgba(91,76,240,.06));border:1px solid rgba(139,92,246,.35)}'
       '.hubapp img{width:40px;height:40px;border-radius:10px}.hubapp span{flex:1;font-size:14px;line-height:1.45;color:#c4c4cc}.hubapp span b{display:block;color:#fff;font-size:16px}.hubapp em{font-style:normal;background:#fff;color:#111827;font-weight:700;border-radius:10px;padding:8px 14px;font-size:14px;white-space:nowrap}</style>')


def hub():
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from devices import DEVICES
    from pros import PROS
    d0 = DEVICES[0]
    h = '<div class="hub"><div class="hubh"><h2>요즘 사람들은 이 AI를 써요</h2><a href="/app/">앱에서 전부 보기 →</a></div><div class="hubg">'
    h += ('<a class="hubc" href="/app/#pop"><span class="hubk hot">● 실시간 순위</span><b>많이 쓰는 AI</b><ol id="hubpop"><li style="color:#71717a">불러오는 중…</li></ol>'
          '<span class="hubm" id="hubpopn">내가 쓰는 AI 보태기 →</span></a>')
    h += ('<a class="hubc" href="/pros/"><span class="hubk">출처 있는 정리</span><b>AI 대가들은 뭘 쓸까</b><p>%s가 직접 밝힌 AI 조합</p><span class="hubm">%d명 보기 →</span></a>'
          % (' · '.join(p['n'] for p in PROS[:3]), len(PROS)))
    h += ('<a class="hubc" href="/devices/"><span class="hubk hot">NEW · AI 기기</span><b>AI 안경 · 시계 · 반지</b><p>삼성 AI 안경 %s · 레이밴 메타 69만원부터 · 녹음기까지</p><span class="hubm">%d개 보기 →</span></a>'
          % (d0['p'].split(' (')[0].split('~')[0] + '원부터', len(DEVICES)))
    h += ('<a class="hubc" href="/community/"><span class="hubk">AI 커뮤니티</span><b>AI별 채팅방 · 후기</b><p>써 본 사람한테 바로 물어보세요</p><span class="hubm">채팅방 들어가기 →</span></a>')
    h += ('</div><a class="hubapp" href="/app/"><img src="/assets/icon-192.png" alt="" width="40" height="40" loading="lazy"><span><b>AI만렙 앱</b>직업 고르면 맞는 AI 5개 · 내 AI 포트폴리오와 한 달 구독료 · 오늘의 AI 뉴스</span><em>앱 열기</em></a><a class="hubapp" href="/my-ai/" style="background:rgba(255,255,255,.035);border-color:rgba(255,255,255,.09)"><span style="font-size:24px;width:40px;text-align:center">✅</span><span><b>내가 쓰는 AI · 요금제 체크</b>쓰는 AI와 요금제를 고르면 한 달에 AI에 얼마 쓰는지 바로 계산돼요</span><em>체크하기</em></a></div>')
    h += r"""<script>(function(){var el=document.getElementById("hubpop");if(!el)return;fetch("https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/pf.json").then(function(r){return r.ok?r.json():null}).then(function(P){P=P||{};var C={},n=0;Object.keys(P).forEach(function(k){var a=P[k]&&P[k].a;if(!a)return;n++;a.split(",").forEach(function(s){if(s)C[s]=(C[s]||0)+1})});var L=Object.keys(C).sort(function(a,b){return C[b]-C[a]}).slice(0,3);
if(!L.length){el.innerHTML='<li style="color:#a1a1aa">아직 집계 전이에요. 첫 순위를 만들어 주세요.</li>';return}document.getElementById("hubpopn").textContent="참여 "+n+"명 · 전체 순위 →";
fetch("/assets/app.json").then(function(r){return r.json()}).then(function(D){el.innerHTML=L.map(function(s,i){var nm=(D.ai[s]&&D.ai[s][0]||s).replace(/[<>&"]/g,"");return"<li><i>"+(i+1)+"</i>"+nm+"<span>"+C[s]+"명</span></li>"}).join("")})}).catch(function(){el.innerHTML='<li style="color:#a1a1aa">순위 보러 가기</li>'})})();</script>"""
    return h


def block():
    h = '<!--USEFUL--><section class="usef" aria-label="바로 써 보기">' + CSS + hub()
    h += '<h2>가입 없이 지금 바로 써 보세요</h2><p class="sub">이 사이트 안에서 바로 돌아가는 무료 도구예요. 넣은 내용은 서버로 보내지 않아요.</p><div class="ug">'
    h += ''.join('<a class="uc" href="%s"><span class="ui">%s</span><span><span class="ut">%s</span><span class="ud">%s</span></span></a>' % (u, i, t, d) for i, t, d, u in TOOLS)
    h += '</div><h2>AI가 처음이라면 이 5개면 충분해요</h2><p class="sub">수백 개를 다 볼 필요 없어요. 대부분의 일은 아래 다섯 개로 시작하면 돼요.</p><ol class="u5">'
    h += ''.join('<li><b><a href="%s">%s</a></b> — %s</li>' % (u, n, d) for n, u, d in FIRST)
    h += ('</ol><p class="un">둘 중 고민되면 <a href="/vs/chatgpt-vs-gemini/">챗GPT vs 제미나이</a> · <a href="/vs/chatgpt-vs-claude/">챗GPT vs 클로드</a> 비교부터 보세요. '
          'AI만렙은 각 서비스의 공식 사이트 · 요금표로 확인한 내용만 싣고, 바뀌면 고쳐요.</p></section><!--/USEFUL-->')
    return h


def main():
    s = open(F, encoding='utf-8').read()
    s = re.sub(r'<!--USEFUL-->.*?<!--/USEFUL-->', '', s, flags=re.S)
    if '<!--ETABS-->' in s:
        s = s.replace('<!--ETABS-->', block() + '<!--ETABS-->', 1)
    # 종류별 칩의 개수 숫자 빼기
    m = re.search(r'<!--ETABS-->.*?<!--/ETABS-->', s, re.S)
    if m:
        blk = re.sub(r' ?<i>\d[\d,]*</i>', '', m.group(0))
        # 12/6 많이 쓰는 메뉴만 남기고 나머지는 「전체 메뉴」로(1등 사이트처럼 가볍게)
        KEEP = ('/popular/', '/new/', '/free/', '/tasks/', '/for/', '/news/', '/prompts/', '/deals/', '/youtube/')
        blk = re.sub(r'<a href="([^"]+)">[^<]*</a>', lambda a: a.group(0) if a.group(1) in KEEP else '', blk)
        blk = blk.replace('</nav><!--/ETABS-->', '<a href="/menu/">☰ 전체 메뉴</a></nav><!--/ETABS-->', 1) if '/menu/">☰ 전체 메뉴</a></nav>' not in blk else blk
        s = s[:m.start()] + blk + s[m.end():]
    s = re.sub(r'<p class="hsub">AI \d+개 · 할 일 \d+가지 — [^<]*</p>',
               '<p class="hsub">무료로 어디까지 되는지, 한국어가 되는지, 수익 영상에 써도 되는지 — 공식 안내로 확인해서 하고 싶은 일별로 정리했어요</p>', s, 1)
    open(F, 'w', encoding='utf-8').write(s)
    print('home_useful ok', s.count('<!--USEFUL-->'))


if __name__ == '__main__':
    main()
