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

CSS = ('<style>.usef{max-width:980px;margin:6px auto 18px;padding:0 2px}.usef h2{font-size:20px;margin:18px 0 4px;color:#fff}'
       '.usef .sub{margin:0 0 10px;color:#c9c9de;font-size:14px}.usef .ug{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:10px}'
       '.usef a.uc{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #e6e8f2;border-radius:16px;padding:14px;text-decoration:none;color:#1d1d2b}'
       '.usef a.uc:hover{border-color:#5b4cf0}.usef .ui{font-size:28px;line-height:1}.usef .ut{font-weight:800;font-size:16px;display:block;margin-bottom:3px}'
       '.usef .ud{font-size:14px;color:#555;line-height:1.45}.usef ol.u5{list-style:none;margin:0;padding:0;display:grid;gap:8px}'
       '.usef ol.u5 li{background:#fff;border:1px solid #e6e8f2;border-radius:14px;padding:12px 14px;color:#1d1d2b;font-size:15px;line-height:1.5}'
       '.usef ol.u5 b a{color:#3d2fd6}.usef .un{margin:10px 0 0;font-size:13px;color:#c9c9de}.usef .un a{color:#cfc8ff}</style>')


def block():
    h = '<!--USEFUL--><section class="usef" aria-label="바로 써 보기">' + CSS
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
