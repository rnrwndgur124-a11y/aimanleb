#!/usr/bin/env python3
"""AI만렙 「AI 도구 모음」(/tools/<분야>/ 8쪽)과 「한국 AI 순위·통계」(/stats/) 생성.
python3 tools/dir.py"""
import os, json, types, html
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'grow.py')).read()
_g = {'__file__': os.path.join(HERE, 'grow.py')}
exec(_src[:_src.find('def prompt_box')], _g)
page, TODAY, E = _g['page'], _g['TODAY'], _g['E']
os.chdir(os.path.dirname(HERE))

# free: 'Y' 무료로 시작 / 'L' 무료는 맛보기(크레딧·횟수 제한) / 'N' 유료만
# ko: 한국어로 묻고 답하기·한국어 화면 가능 여부(대략)
CATS = [
 ('chat', '💬', 'AI 채팅·글쓰기', '질문에 답하고 글을 써 주는 대화형 AI', 'AI 채팅 사이트 추천 무료 챗봇 비교'),
 ('search', '🔎', 'AI 검색·공부', '출처를 달아 찾아 주고 자료를 정리해 주는 AI', 'AI 검색 엔진 논문 공부 AI 추천'),
 ('image', '🖼️', 'AI 이미지 만들기', '글로 설명하면 그림·사진을 만들어 주는 AI', '무료 AI 그림 이미지 생성 사이트'),
 ('video', '🎬', 'AI 영상 만들기', '글이나 사진으로 짧은 영상을 만들어 주는 AI', 'AI 영상 만들기 사이트 무료'),
 ('voice', '🎵', 'AI 목소리·음악', '글을 읽어 주거나 노래·배경음악을 만들어 주는 AI', 'AI 음성 TTS 노래 만들기'),
 ('work', '📄', 'AI 문서·PPT·회의', 'PPT, 회의록, 번역, 문서 정리를 도와주는 AI', 'AI PPT 만들기 회의록 번역 AI'),
 ('code', '💻', 'AI 코딩·앱 만들기', '코드를 짜 주거나 말로 앱·웹사이트를 만들어 주는 AI', 'AI 코딩 도구 앱 만들기 AI'),
 ('kr', '🇰🇷', '한국 AI 서비스', '한국 회사가 만든 AI 서비스', '국산 AI 서비스 한국 AI 앱'),
]
# (이름, 분야, 만든 곳, 나라, 무료, 한국어, 공식 주소, 한 줄 설명, 이럴 때, AI만렙 안내 주소)
T = [
 ('챗GPT', 'chat', 'OpenAI', '미국', 'Y', 'Y', 'https://chatgpt.com', '가장 많이 쓰는 대화형 AI. 글쓰기·요약·번역·이미지까지 한곳에서', '처음 AI를 써 볼 때, 메일·자기소개서 초안', '/what/chatgpt/'),
 ('클로드', 'chat', 'Anthropic', '미국', 'Y', 'Y', 'https://claude.ai', '긴 문서를 읽고 정리하거나 자연스러운 글을 쓰는 데 강한 AI', '긴 보고서·계약서 정리, 업무 글쓰기, 코딩', '/what/claude/'),
 ('제미나이', 'chat', 'Google', '미국', 'Y', 'Y', 'https://gemini.google.com', '구글 계정만 있으면 바로 쓰는 AI. 지메일·드라이브·유튜브와 연결', '구글 서비스와 함께 쓸 때, 이미지 만들기', '/what/gemini/'),
 ('그록', 'chat', 'xAI', '미국', 'Y', 'Y', 'https://grok.com', 'X(트위터)와 연결돼 지금 화제인 이야기를 잘 찾는 AI', 'X에서 도는 반응·실시간 이야기 찾기', '/what/grok/'),
 ('딥시크', 'chat', 'DeepSeek', '중국', 'Y', 'Y', 'https://chat.deepseek.com', '무료로 쓰는 중국 AI. 수학·논리 풀이 과정을 길게 보여 줌', '돈 안 들이고 수학·논리 문제 풀이 (개인정보는 넣지 않기)', '/what/deepseek/'),
 ('마이크로소프트 코파일럿', 'chat', 'Microsoft', '미국', 'Y', 'Y', 'https://copilot.com', '윈도우·엣지·오피스에 들어 있는 마이크로소프트 AI', '윈도우 PC·오피스 문서와 함께 쓸 때', '/what/copilot/'),
 ('르 샤 (Mistral)', 'chat', 'Mistral AI', '프랑스', 'Y', 'L', 'https://chat.mistral.ai', '유럽 AI 회사 미스트랄의 채팅 AI. 빠른 답이 특징', '빠른 답, 유럽 서비스를 쓰고 싶을 때', ''),
 ('퍼플렉시티', 'search', 'Perplexity', '미국', 'Y', 'Y', 'https://www.perplexity.ai', '검색하고 출처 링크를 달아 답해 주는 AI 검색 엔진', '출처가 필요한 조사, 최신 정보 찾기', '/what/perplexity/'),
 ('제미나이 노트북(옛 노트북LM)', 'search', 'Google', '미국', 'Y', 'Y', 'https://notebook.google.com', '내가 올린 PDF·문서·영상만 바탕으로 답하고 요약·음성 해설을 만듦', '교재·회의자료 공부, 자료 여러 개 한 번에 정리', '/what/notebooklm/'),
 ('라이너', 'search', '라이너', '한국', 'Y', 'Y', 'https://liner.com/ko', '논문·웹 자료를 출처와 함께 찾아 주는 한국 회사의 AI 검색', '과제·논문 자료 조사', ''),
 ('컨센서스', 'search', 'Consensus', '미국', 'Y', 'L', 'https://consensus.app', '학술 논문만 골라 찾아 근거를 요약해 주는 AI', '“연구로 확인된 사실인가?” 확인할 때', ''),
 ('젠스파크', 'search', 'Genspark', '미국', 'Y', 'Y', 'https://www.genspark.ai', '검색 결과를 한 페이지 보고서로 정리하고 문서·슬라이드까지 만드는 AI', '조사 결과를 바로 문서로 받고 싶을 때', ''),
 ('미드저니', 'image', 'Midjourney', '미국', 'N', 'L', 'https://www.midjourney.com', '그림 분위기·색감이 뛰어난 대표 이미지 AI', '포스터·일러스트처럼 감성 있는 그림', '/what/midjourney/'),
 ('챗GPT 이미지', 'image', 'OpenAI', '미국', 'L', 'Y', 'https://chatgpt.com', '챗GPT 대화창에서 말로 그림을 만들고 고치는 기능. 글자 넣기에 강함', '글자가 들어간 이미지, 말로 조금씩 고치기', '/what/chatgpt/'),
 ('나노바나나 (제미나이 이미지)', 'image', 'Google', '미국', 'L', 'Y', 'https://gemini.google.com', '제미나이에서 쓰는 구글 이미지 AI. 사진 속 인물·물건을 유지한 채 편집', '내 사진 배경 바꾸기, 같은 캐릭터 여러 장', '/what/gemini/'),
 ('아이디어그램', 'image', 'Ideogram', '미국', 'L', 'L', 'https://ideogram.ai', '이미지 안에 글자(로고·문구)를 정확히 넣는 데 강한 AI', '로고·간판·포스터 문구', ''),
 ('어도비 파이어플라이', 'image', 'Adobe', '미국', 'L', 'Y', 'https://firefly.adobe.com', '어도비가 만든 이미지 AI. 포토샵과 함께 쓰기 좋음', '디자인 작업, 포토샵 생성형 채우기', ''),
 ('캔바 AI', 'image', 'Canva', '호주', 'L', 'Y', 'https://www.canva.com', '디자인 도구 캔바 안의 AI. 템플릿에 이미지·글을 바로 만들어 넣음', 'SNS 카드뉴스·썸네일·포스터', ''),
 ('레오나르도', 'image', 'Leonardo.Ai', '호주', 'L', 'L', 'https://leonardo.ai', '게임·캐릭터 그림 스타일을 고르기 쉬운 이미지 AI', '게임 캐릭터·컨셉 아트', ''),
 ('클링', 'video', 'Kuaishou', '중국', 'L', 'L', 'https://kling.ai', '사진 한 장이나 글로 사람 움직임이 자연스러운 영상을 만드는 AI', '사진 움직이게 하기, 짧은 광고 영상', ''),
 ('비오 (구글 Flow)', 'video', 'Google', '미국', 'L', 'Y', 'https://labs.google/flow', '구글 영상 AI. 소리까지 함께 만든 영상을 뽑음', '대사·효과음이 있는 짧은 영상', ''),
 ('런웨이', 'video', 'Runway', '미국', 'L', 'L', 'https://runwayml.com', '영상 편집 기능이 많은 영상 AI. 크리에이터·영상 제작자가 많이 씀', '영상 편집·특수효과, 뮤직비디오', ''),
 ('하이루오', 'video', 'MiniMax', '중국', 'L', 'L', 'https://hailuoai.video', '움직임이 큰 장면을 잘 만드는 영상 AI', '액션·역동적인 장면', ''),
 ('힉스필드', 'video', 'Higgsfield', '미국', 'L', 'L', 'https://higgsfield.ai', '여러 회사 영상·이미지 AI를 한곳에서 쓰는 서비스. 카메라 움직임 효과가 많음', '여러 영상 AI를 비교해 쓰고 싶을 때', ''),
 ('캡컷 AI', 'video', 'ByteDance', '중국', 'L', 'Y', 'https://www.capcut.com', '영상 편집 앱 캡컷의 자동 자막·AI 효과', '쇼츠·릴스 편집, 자동 자막', ''),
 ('브루', 'video', '보이저엑스', '한국', 'L', 'Y', 'https://vrew.ai', '말소리를 받아써 자막을 달고 문서처럼 영상을 편집하는 한국 AI', '유튜브 자막, 말 실수 잘라내기', ''),
 ('일레븐랩스', 'voice', 'ElevenLabs', '미국', 'L', 'Y', 'https://elevenlabs.io', '사람 같은 목소리로 글을 읽어 주는 음성 AI. 더빙·효과음도', '영상 내레이션, 오디오북', ''),
 ('타입캐스트', 'voice', '네오사피엔스', '한국', 'L', 'Y', 'https://typecast.ai', '한국어 성우 목소리가 많은 한국 음성 AI', '유튜브 한국어 내레이션', ''),
 ('수노', 'voice', 'Suno', '미국', 'L', 'Y', 'https://suno.com', '가사·장르만 적으면 보컬까지 있는 노래를 만드는 AI', '노래 만들기, 생일 축하곡', '/what/suno/'),
 ('클로바노트', 'work', '네이버', '한국', 'Y', 'Y', 'https://clovanote.naver.com', '회의·강의 녹음을 한국어로 받아쓰고 요약해 주는 네이버 서비스', '회의록, 강의 정리', ''),
 ('다글로', 'work', '액션파워', '한국', 'L', 'Y', 'https://daglo.ai', '녹음·영상을 받아쓰고 요약하는 한국 AI', '인터뷰·강의 받아쓰기', ''),
 ('감마', 'work', 'Gamma', '미국', 'L', 'Y', 'https://gamma.app', '주제만 적으면 PPT·문서·웹페이지를 디자인까지 만들어 주는 AI', '발표 자료 초안 빨리 만들기', ''),
 ('딥엘', 'work', 'DeepL', '독일', 'Y', 'Y', 'https://www.deepl.com', '자연스러운 번역으로 유명한 번역 AI. 문서 통째 번역도', '영어·일본어 문서·메일 번역', ''),
 ('파파고', 'work', '네이버', '한국', 'Y', 'Y', 'https://papago.naver.com', '네이버 번역. 한국어 말투·존댓말 번역에 익숙함', '일상 번역, 이미지 속 글자 번역', ''),
 ('노션 AI', 'work', 'Notion', '미국', 'L', 'Y', 'https://www.notion.com', '메모·업무 도구 노션 안에서 요약·글쓰기·검색을 해 주는 AI', '노션에 쌓인 자료 정리', ''),
 ('깃허브 코파일럿', 'code', 'GitHub', '미국', 'L', 'Y', 'https://github.com/features/copilot', '코드를 쓰는 동안 다음 줄을 추천하고 고쳐 주는 AI', '개발자 코딩 보조', ''),
 ('커서', 'code', 'Anysphere', '미국', 'L', 'Y', 'https://cursor.com', 'AI가 프로젝트 전체를 보고 코드를 고쳐 주는 코드 편집기', '개발자, 큰 프로젝트 수정', ''),
 ('클로드 코드', 'code', 'Anthropic', '미국', 'N', 'Y', 'https://claude.com/product/claude-code', '말로 시키면 파일을 읽고 코드를 고치고 실행까지 하는 코딩 AI', '개발 작업 자동화, 웹사이트 만들기', ''),
 ('코덱스', 'code', 'OpenAI', '미국', 'L', 'Y', 'https://openai.com/codex', 'OpenAI의 코딩 AI. 작업을 맡기면 코드를 쓰고 고쳐 줌', '개발 작업 맡기기', ''),
 ('러버블', 'code', 'Lovable', '스웨덴', 'L', 'Y', 'https://lovable.dev', '말로 설명하면 웹 앱을 만들어 주는 서비스. 코딩 몰라도 됨', '쇼핑몰·예약 페이지 같은 웹 앱 시제품', ''),
 ('리플릿', 'code', 'Replit', '미국', 'L', 'L', 'https://replit.com', '브라우저에서 AI가 앱을 만들고 바로 배포까지 해 주는 서비스', '간단한 앱·봇 만들어 공개하기', ''),
 ('뤼튼', 'kr', '뤼튼테크놀로지스', '한국', 'Y', 'Y', 'https://wrtn.ai', '여러 AI 모델을 한국어 화면에서 무료로 쓰는 한국 AI 서비스', '한국어 화면이 편할 때, 무료로 여러 AI', '/what/wrtn/'),
 ('에이닷', 'kr', 'SK텔레콤', '한국', 'Y', 'Y', 'https://adot.ai', 'SK텔레콤 AI 비서. 통화 요약·일정 관리 같은 생활 기능', '통화 녹음 요약, 생활 비서', ''),
 ('네이버 AI탭', 'kr', '네이버', '한국', 'Y', 'Y', 'https://search.naver.com', '네이버 검색창에서 대화하듯 묻고 쇼핑·예약까지 이어지는 AI 검색 (2026년 6월 정식 출시, 기존 클로바X는 2026년 4월 종료)', '맛집·쇼핑·생활 정보를 네이버에서 바로', ''),
]
T += [
 # 한국 회사 서비스를 한국 AI 쪽에도 보여 주기 (중복 표시용)
]
KR_ALSO = ['라이너', '브루', '타입캐스트', '클로바노트', '다글로', '파파고']
# aidb.py(AI만렙 전체 AI 목록)에서 여기에 없는 AI를 분야별로 더한다
_adb = {}
exec(open(os.path.join(HERE, 'aidb.py'), encoding='utf-8').read(), _adb)
TCAT = {}
for _c, _ks in [('chat', 'chat writing email blog resume grammar translate character'), ('search', 'search research summary study english homework ai-detect'),
                ('image', 'image logo photo-edit design diagram 3d interior'), ('video', 'video photo-to-video subtitle shorts avatar ad-video'),
                ('voice', 'tts song transcribe dubbing'), ('work', 'ppt meeting excel notes automation agent ocr browser'), ('code', 'coding web-app learn-code')]:
    for _k in _ks.split():
        TCAT[_k] = _c
_have = {x[0] for x in T} | {x[6].rstrip('/') for x in T}
for _x in _adb['TOOLS']:
    _s, _n, _co, _nat, _fr, _ko, _url, _d, _use, _tk = _x[:10]
    _st = _x[12] if len(_x) > 12 else ''
    if _st.startswith('서비스 종료') or _n in _have or _url.rstrip('/') in _have:
        continue
    _cat = next((TCAT[k] for k in _tk if k in TCAT), 'kr' if _nat == '한국' else 'work')
    T.append((_n, _cat, _co, _nat, _fr, _ko, _url, _d, _use, '/tool/%s/' % _s))
    if _nat == '한국':
        KR_ALSO.append(_n)
CN = {k: n + ' ' + kw for k, ic, n, sub, kw in CATS}
FREE = {'Y': '✅ 무료로 시작', 'L': '🟡 무료 맛보기', 'N': '💳 유료'}
KO = {'Y': '잘 됨', 'L': '일부'}

CSS2 = ('<style>.dl{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:12px 0 18px}'
        '.dl .c{border:1px solid #e3e5f0;border-radius:14px;padding:14px;background:#fff}.dl .c h3{margin:0 0 4px;font-size:17px}'
        '.dl .c .m{font-size:12.5px;color:#777;margin-bottom:6px}.dl .c p{margin:4px 0;font-size:14.5px;line-height:1.55}'
        '.dl .c .t{display:inline-block;font-size:12px;border-radius:99px;padding:2px 8px;margin:2px 4px 2px 0;background:#f2f3f9}'
        '.dl .c a.go{display:inline-block;margin-top:6px;font-weight:700;font-size:14px}'
        '.dfil{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}.dfil input{flex:1;min-width:200px;padding:10px 12px;border:1px solid #ccd;border-radius:10px;font-size:16px}'
        '.dfil label{font-size:14px;display:flex;align-items:center;gap:6px;white-space:nowrap}.dfil label input{width:auto;min-width:0;flex:none;margin:0}.what .tw table{min-width:520px}.what .tw th{white-space:nowrap}</style>')
NOTE = '<p class="small" style="color:#777">2026년 12월 기준. 무료 범위와 요금은 자주 바뀌니 가입·결제 전에 공식 사이트에서 꼭 확인하세요. AI만렙은 어떤 회사에서도 돈을 받지 않고 소개합니다.</p>'


def card(x):
    n, c, co, nat, fr, ko, url, d, use, ours = x
    tags = '<span class="t">%s</span><span class="t">한국어 %s</span><span class="t">%s</span>' % (FREE[fr], KO.get(ko, '?'), E(nat))
    more = ('<a class="go" href="%s">AI만렙 설명 보기 →</a> · ' % ours) if ours else ''
    return ('<div class="c" data-n="%s" data-f="%s"><h3>%s</h3><div class="m">%s · %s</div>%s<p>%s</p><p><b>이럴 때</b> %s</p>%s<a class="go" href="%s" rel="nofollow noopener" target="_blank">공식 사이트 ↗</a></div>'
            % (E((n + ' ' + co + ' ' + nat + ' ' + d + ' ' + use + ' ' + FREE[fr] + ' ' + CN[c] + (' 한국어' if ko == 'Y' else '')).lower()), fr, E(n), E(co), E(nat), tags, E(d), E(use), more, url))


def in_cat(k):
    return [x for x in T if x[1] == k] + ([x for x in T if x[0] in KR_ALSO] if k == 'kr' else [])


out = []
for k, ic, name, sub, kw in CATS:
    L = in_cat(k)
    others = ''.join('<a href="/tools/%s/">%s %s</a>' % (k2, i2, n2) for k2, i2, n2, _, _ in CATS if k2 != k)
    free = [x[0] for x in L if x[4] == 'Y']
    body = (CSS2 + '<span class="meta" style="color:var(--brand);font-weight:700">%s AI 도구 모음 · 2026년 12월</span><h1>%s 추천 %d가지</h1>' % (ic, name, len(L))
            + '<p><strong>한 줄 요약</strong>: %s를 한눈에 모았어요. %s</p>' % (E(sub), ('무료로 바로 시작할 수 있는 건 <b>' + E(', '.join(free[:4])) + '</b>' + (' 등이에요.' if len(free) > 4 else '이에요.')) if free else '대부분 무료 맛보기 뒤 유료예요.')
            + '<div class="dl">' + ''.join(card(x) for x in L) + '</div>' + NOTE
            + '<h2>뭘 골라야 할지 모르겠다면</h2><ul><li><b>돈을 안 쓰고 싶다</b> → ✅ 표시된 것부터 써 보세요.</li><li><b>한국어로만 쓰고 싶다</b> → “한국어 잘 됨” 표시를 고르세요.</li><li><b>둘 중 고민된다</b> → <a href="/vs/">AI 비교</a>에서 같은 요청을 동시에 넣어 보고, 결과는 <a href="/rank/">한국인이 뽑은 AI 순위</a>에 남겨 주세요.</li></ul>'
            + '<h2>다른 분야 AI</h2><p class="chips">' + others + '<a href="/tools/">📚 전체 모음</a><a href="/stats/">📊 한국 AI 이용 통계</a></p>')
    faq = [('%s 중 무료는 뭐예요?' % name, ('무료로 시작할 수 있는 것: ' + ', '.join(free) + '. ') if free else '대부분 무료 맛보기(횟수·크레딧 제한) 뒤 유료예요. ' + '무료 범위는 자주 바뀌니 공식 사이트에서 확인하세요.'),
           ('한국어로 쓸 수 있나요?', '한국어 지원 정도를 카드마다 “한국어 잘 됨/일부”로 표시했어요. 대부분 한국어로 질문해도 알아듣지만 화면 메뉴는 영어인 곳도 있어요.')]
    p = page('/tools/%s/' % k, '%s 추천 %d가지 - 무료·한국어 지원 비교 (2026) | AI만렙' % (name, len(L)),
             '%s %d가지를 무료 여부, 한국어 지원, 이럴 때 쓰면 좋은지로 한눈에 비교. %s' % (name, len(L), kw), '<a href="/tools/">AI 도구 모음</a> › ' + name,
             body, faq, '%s 추천 %d가지' % (name, len(L)))
    out.append(p)

# 한국 AI 이용 통계
ST = CSS2 + '''<span class="meta" style="color:var(--brand);font-weight:700">📊 한국 AI 통계 · 2026년 12월 업데이트</span>
<h1>AI 순위 2026: 한국인이 가장 많이 쓰는 AI는?</h1>
<p><strong>한 줄 요약</strong>: 한국에서 가장 많이 쓰는 AI 앱은 <b>챗GPT</b>(2026년 10월 2,551만 명)이고, <b>제미나이</b>(914만 명), <b>클로드</b>(500만 명)가 뒤를 이어요. 클로드는 1년 새 약 10배로 늘어 가장 빨리 크고 있어요.</p>
<h2>AI 앱 월간 사용자 순위 (스마트폰)</h2>
<div class="tw"><table><thead><tr><th>순위</th><th>AI</th><th>2026년 10월</th><th>2026년 9월</th><th>2026년 4월</th></tr></thead><tbody>
<tr><td>🥇</td><td><a href="/what/chatgpt/">챗GPT</a></td><td><b>2,551만 명</b></td><td>2,470만 명</td><td>2,345만 명</td></tr>
<tr><td>🥈</td><td><a href="/what/gemini/">제미나이</a></td><td><b>914만 명</b></td><td>987만 명</td><td>845만 명</td></tr>
<tr><td>🥉</td><td><a href="/what/claude/">클로드</a></td><td><b>500만 명</b></td><td>404만 명</td><td>241만 명</td></tr>
<tr><td>4</td><td><a href="/what/copilot/">마이크로소프트 코파일럿</a></td><td>-</td><td>196만 명</td><td>-</td></tr>
<tr><td>5</td><td><a href="/what/grok/">그록</a></td><td>-</td><td>129만 명</td><td>-</td></tr>
<tr><td>5</td><td><a href="/what/perplexity/">퍼플렉시티</a></td><td>-</td><td>129만 명</td><td>-</td></tr>
<tr><td>7</td><td><a href="/tool/adot/">에이닷</a></td><td>-</td><td>110만 명</td><td>-</td></tr>
<tr><td>8</td><td><a href="/what/notebooklm/">제미나이 노트북 (노트북LM)</a></td><td>-</td><td>54만 명</td><td>-</td></tr>
<tr><td>9</td><td><a href="/what/wrtn/">뤼튼</a></td><td>-</td><td>38만 명</td><td>-</td></tr>
<tr><td>10</td><td><a href="/tool/genspark/">젠스파크</a></td><td>-</td><td>32만 명</td><td>-</td></tr>
</tbody></table></div>
<p class="small" style="color:#777">출처: 와이즈앱·리테일 한국 스마트폰 사용자 표본조사(월 1회 이상 앱을 켠 사람 수). 4월 수치는 2026년 5월 발표, 9월 수치는 2026년 10월 13일 발표, 10월 수치는 2026년 11월 10일 발표(연합뉴스 보도). “-”는 그 달 발표에서 확인하지 못한 값이에요. 9월 순위 4~10위는 9월 발표 기준이에요.</p>
<h2>숫자로 보는 한국 AI</h2>
<ul>
<li><b>40.6%</b>: 한국 근로연령 인구 중 생성형 AI를 쓰는 사람 비율(2026년 6월). 세계 <b>12위</b>로 3개월 전 16위에서 네 계단 올랐고, 같은 기간 주요국 중 가장 많이 올랐어요. 세계 평균은 18.8%예요. <span class="small" style="color:#777">(마이크로소프트 AI 이코노미 인스티튜트, 2026년 2분기 AI 확산 보고서, 2026년 9월 발표)</span></li>
<li><b>66.5%</b>: 한국 직장인 중 업무에 생성형 AI를 쓰는 비율(2026년). 1년 전 51.8%에서 14.7%포인트 올랐고, 미국·유럽 6개국 평균(33.7%)의 약 2배예요. 쓰는 사람은 일주일에 평균 <b>3.7시간</b>을 아낀다고 답했어요. <span class="small" style="color:#777">(한국은행 「AI 확산과 생산성 효과」, 2026년 11월 17일)</span></li>
<li><b>3,075만 명</b>: 2026년 9월 상위 10개 생성형 AI 앱을 쓴 사람(중복 제외). 총 사용시간은 1년 새 28억 분에서 46억 분으로 64% 늘었어요. <span class="small" style="color:#777">(와이즈앱·리테일, 2026년 10월)</span></li>
</ul>
<h2>그래서 나는 뭘 쓰면 될까?</h2>
<p>많이 쓰는 AI가 나한테 맞는 AI는 아니에요. 사용자 수는 챗GPT가 압도적이지만, 업무용으로는 클로드가 가장 빨리 늘고 있어요. 제일 확실한 방법은 같은 질문을 직접 던져 보는 거예요.</p>
<p><a class="cta" href="/vs/">⚔️ 같은 질문, AI 여러 개에 동시에</a><a class="cta g" href="/rank/">🇰🇷 AI만렙 이용자가 뽑은 순위</a><a class="cta g" href="/tools/">📚 분야별 AI 도구 모음</a><a class="cta g" href="/report/">📊 AI 도구 533개 분석 리포트</a></p>
<p class="chips"><a href="/vs/chatgpt-vs-gemini/">챗GPT vs 제미나이</a><a href="/vs/chatgpt-vs-claude/">챗GPT vs 클로드</a><a href="/vs/gemini-vs-claude/">제미나이 vs 클로드</a><a href="/what/">AI 종류 총정리</a></p>
<p class="small" style="color:#777">새 조사가 나오면 이 페이지를 고쳐요. 숫자는 각 기관 발표를 그대로 옮겼고, 기관마다 조사 방법이 달라 서로 직접 비교하지는 않아요.</p>'''
SFAQ = [('한국에서 가장 많이 쓰는 AI는?', '챗GPT예요. 와이즈앱·리테일 조사에서 2026년 10월 한국 스마트폰 월간 사용자 2,551만 명으로 1위였고, 제미나이 914만 명, 클로드 500만 명이 뒤를 이었어요.'),
        ('한국 AI 사용률은 몇 %예요?', '마이크로소프트 AI 이코노미 인스티튜트 보고서 기준 2026년 6월 40.6%로 세계 12위예요. 한국은행 조사로는 직장인 66.5%가 업무에 생성형 AI를 써요.'),
        ('가장 빨리 크는 AI는?', '클로드예요. 2026년 10월 국내 월간 사용자 500만 명으로 1년 전(46만 명)보다 약 10배가 됐어요.')]

# 12/9 회장님: 1~10위 아래에는 「순위 변동 · 분야별 1등 · 급상승·신규」만 (앱에서는 나머지 숨김)
try:
    _AJ = json.load(open('assets/app.json', encoding='utf-8'))
except Exception:
    _AJ = {}
def _anm(s):
    a = (_AJ.get('ai') or {}).get(s)
    return a[0].split(' (')[0] if a else s
_MV = [('chatgpt', '챗GPT', 1, 2470, 2551), ('gemini', '제미나이', 2, 987, 914), ('claude', '클로드', 3, 404, 500)]
def _mvrow(x):
    s, n, r, a, b = x; d = b - a; pc = d / a * 100
    up = d >= 0
    return ('<div class="mv"><span class="rk">%d위</span><a href="/tool/%s/"><b>%s</b></a><span class="kp">순위 그대로</span>'
            '<span class="ch %s">%s%s만 명 (%s%.1f%%)</span></div>' % (r, s, n, 'up' if up else 'dn', '▲' if up else '▼', '{:,}'.format(abs(d)), '+' if up else '−', abs(pc)))
_GEN = {'chatgpt', 'gemini', 'claude', 'copilot', 'grok', 'adot', 'wrtn', 'deepseek', 'meta-ai', 'genspark'}
_CATS = [('chat', '💬 대화'), ('search', '🔎 검색'), ('writing', '✍️ 글쓰기'), ('image', '🖼️ 그림'), ('video', '🎬 영상'), ('coding', '💻 코딩'), ('tts', '🔊 목소리'), ('song', '🎵 노래'), ('ppt', '📊 PPT'), ('subtitle', '🎞️ 자막'), ('translate', '🌐 번역'), ('summary', '📄 요약'), ('meeting', '🗒️ 회의록'), ('excel', '📈 엑셀'), ('transcribe', '🎙️ 받아쓰기'), ('photo-edit', '🪄 사진 편집'), ('bg-remove', '✂️ 배경 지우기'), ('logo', '🔷 로고'), ('study', '📚 공부'), ('english', '🇺🇸 영어'), ('agent', '🤖 일 대신 해 주기'), ('web-app', '🌐 웹사이트 만들기'), ('shorts', '📱 쇼츠'), ('avatar', '🧑‍💼 AI 아바타')]
_USED = set()
def _top(k):
    L = (_AJ.get('tt') or {}).get(k) or []
    _OV = {'coding': 'cursor'}
    if _OV.get(k) in (_AJ.get('ai') or {}):
        return _OV[k]
    if k == 'chat':
        return L[0] if L else ''
    for x in L:
        if x not in _GEN and x not in _USED:
            _USED.add(x)
            return x
    return L[0] if L else ''
_cat = ''.join('<a class="c1" href="/tool/%s/"><small>%s</small><b>%s</b></a>' % (t, lab, html.escape(_anm(t))) for k, lab in _CATS for t in [_top(k)] if t)
_TK = (_AJ.get('tasks') or {})
_catall = ''.join('<a class="c1" href="/task/%s/"><small>%s %s</small><b>%s</b></a>' % (k, html.escape((_TK.get(k) or ['',''])[1]), html.escape((_TK.get(k) or [k])[0]), html.escape(_anm(t))) for k in (_AJ.get('tt') or {}) if k not in [c[0] for c in _CATS] for t in [_top(k)] if t)
_nw = (_AJ.get('nw') or [])[:3]
_STX = ('<style>.stx .mv{display:flex;align-items:center;gap:10px;padding:12px 0;border-bottom:1px solid var(--ln)}.stx .mv .rk{flex:0 0 38px;font-weight:800;color:var(--sub)}.stx .mv a{flex:1;min-width:0;text-decoration:none;color:var(--tx);white-space:nowrap}@media(max-width:420px){.stx .mv .kp{display:none}}.stx .mv .kp{font-size:13px;color:var(--mut)}'
        '.stx .ch{font-weight:800;font-size:14.5px;white-space:nowrap}.stx .ch.up{color:#16a34a}.stx .ch.dn{color:#dc2626}html.amapp .stx .ch.up{color:#4ade80}html.amapp .stx .ch.dn{color:#f87171}'
        '.stx .cg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.stx .c1{display:block;border:1px solid var(--ln);border-radius:14px;padding:12px 14px;text-decoration:none;background:var(--card)}.stx .c1 small{display:block;font-size:13px;color:var(--sub)}.stx .c1 b{font-size:16.5px;color:var(--tx)}'
        '.stx details.cm summary{cursor:pointer;margin:12px 0 4px;padding:13px;border:1px solid var(--ln);border-radius:14px;text-align:center;font-weight:800;color:var(--brand);list-style:none}.stx details.cm summary::-webkit-details-marker{display:none}.stx .hot{border:1px solid var(--ln);border-radius:14px;padding:13px 15px;margin-bottom:10px;background:var(--card)}.stx .hot b{color:var(--tx)}.stx .hot p{margin:4px 0 0;font-size:14px;color:var(--sub)}'
        'html.amapp .stx-more,html.amapp .stx-src{display:none!important}</style>'
        '<div class="stx"><h2>순위 변동 (9월 → 10월)</h2>' + ''.join(_mvrow(x) for x in _MV) +
        '<p class="small" style="color:var(--mut)">4~10위는 10월 숫자가 아직 발표되지 않았어요. 발표되면 바로 반영해요.</p>'
        '<h2>급상승 · 새로 들어온 AI</h2><div class="hot"><b>🚀 급상승: <a href="/tool/claude/">클로드</a> ▲23.8%</b><p>9월 404만 → 10월 500만 명, 상위 3개 중 가장 빨리 늘었어요.</p></div>' +
        ''.join('<div class="hot"><b>🆕 <a href="/tool/%s/">%s</a></b> <span class="small" style="color:var(--mut)">%s 등록</span><p>%s</p></div>' % (x[0], html.escape(x[1]), html.escape(str(x[2])[5:].replace('-', '.')), html.escape(x[4])) for x in _nw) + '</div>')
_i1 = ST.index('<p class="small" style="color:#777">출처: 와이즈앱')
_i2 = ST.index('<h2>숫자로 보는 한국 AI</h2>')
ST = ST[:_i1] + ST[_i1:_i2].replace('<p class="small" style="color:#777">', '<p class="small stx-src" style="color:#777">', 1) + _STX + '<div class="stx-more">' + ST[_i2:] + '</div>'
out.append(page('/stats/', 'AI 순위 2026 - 한국인이 가장 많이 쓰는 AI 앱 사용자 수·사용률 통계 | AI만렙',
                '2026년 10월 한국 AI 앱 순위: 챗GPT 2,551만 명, 제미나이 914만 명, 클로드 500만 명. 한국 AI 사용률 40.6% 세계 12위, 직장인 66.5% 업무 활용까지 출처와 함께 정리.',
                'AI 통계', ST, SFAQ, 'AI 순위 2026: 한국인이 가장 많이 쓰는 AI'))

sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n' % (p, TODAY) for p in out if 'https://aimanleb.com' + p + '<' not in sm)
open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
open('/tmp/newurls.txt', 'w').write('\n'.join('https://aimanleb.com' + p for p in out))
print(len(out), 'pages', len(T), 'tools')
