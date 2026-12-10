#!/usr/bin/env python3
"""AI만렙 페이지 늘리기: 새 AI 소개 6종 · 비교 쌍 · 상황별 사용법 30 · 프롬프트 모음.
python3 tools/grow.py  (저장소 루트 기준으로 파일을 쓰고 sitemap.xml 갱신)"""
import json, os, re, html, itertools, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
T = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_tpl.html')).read()
HEAD = T[:T.find('<main>')]; FOOT = T[T.find('</main>'):]
HEAD = HEAD.replace('<a href="/learn/" class=on>AI 강의</a>', '<a href="/learn/">AI 강의</a>')
E = lambda s: html.escape(s, quote=True)
AT = '2026년 12월'
TODAY = datetime.date.today().isoformat()
CSS = ('<style>.what table{width:100%;border-collapse:collapse;font-size:15px;margin:8px 0 16px}.what td,.what th{border-bottom:1px solid #e6e8f0;padding:9px 10px;text-align:left;vertical-align:top}'
       '.what th{background:#f5f6fb}.what .cta{display:inline-block;background:var(--brand,#5b4cf0);color:#fff!important;padding:12px 18px;border-radius:12px;font-weight:800;text-decoration:none;margin:6px 6px 6px 0}'
       '.what .cta.g{background:#fff;color:#333!important;border:1px solid #ccd}.what .tw{overflow-x:auto}.what .chips a{display:inline-block;border:1px solid #e1e3ee;border-radius:99px;padding:6px 12px;margin:4px 4px 0 0;text-decoration:none;font-size:14px}'
       '.pr{position:relative;background:#f6f7fc;border:1px solid #e3e5f0;border-radius:12px;padding:12px 14px 12px;margin:10px 0;white-space:pre-wrap;font-size:15px;line-height:1.6}'
       '.pr b.t{display:block;font-size:13px;color:#5b4cf0;margin-bottom:4px}.pr button{position:absolute;top:8px;right:8px;border:1px solid #ccd;background:#fff;border-radius:8px;padding:4px 10px;font-size:13px;cursor:pointer}'
       '.box{background:#fff8e6;border:1px solid #f1dca4;border-radius:12px;padding:12px 14px;margin:12px 0}</style>')
COPYJS = ('<script>document.addEventListener("click",function(e){var b=e.target.closest(".pr button");if(!b)return;var t=b.parentNode.querySelector(".tx").innerText;'
          'try{navigator.clipboard.writeText(t);b.textContent="복사됨 ✓";setTimeout(function(){b.textContent="복사"},1500)}catch(x){}});</script>')

import hashlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from howlong import LONG, PRIV_COMMON, SRC_COMMON, CHECKED, HOW_TASKS
from kits import KITS
import aidb as _aidb
_TK = _aidb.TASKS
_TL = [t for t in _aidb.TOOLS if not str(t[-1]).startswith('서비스 종료')]
import json as _json, os as _os
import howex as HOWEX
HOWVIDEO = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'howvideo.json')))
PDF = os.path.join(R, 'tools', 'pagedates.json')
try:
    PD = json.load(open(PDF))
except Exception:
    PD = {}
def pdates(path, content, pub=None):
    """처음 올린 날(pub)은 고정, 고친 날(mod)은 본문이 실제로 바뀐 날만 바꾼다."""
    hsh = hashlib.md5(content.encode('utf-8')).hexdigest()[:12]
    d = PD.get(path) or {}
    if pub and (not d.get('pub') or pub < d['pub']):
        d['pub'] = pub
    d.setdefault('pub', TODAY)
    if d.get('h') != hsh:
        d['h'] = hsh; d['mod'] = TODAY
    d.setdefault('mod', TODAY)
    PD[path] = d
    return d

def page(path, title, desc, crumb, body, faq, headline, pub=None, noindex=False):
    url = 'https://aimanleb.com' + path
    dd = pdates(path, body + json.dumps(faq, ensure_ascii=False), pub)
    body = body.replace('%%DATES%%', '<p class="pdate">작성 %s · 수정 %s · 글 AI만렙</p>' % (dd['pub'], dd['mod']))
    h = HEAD
    h = re.sub(r'<title>.*?</title>', '<title>' + E(title) + '</title>', h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + E(desc) + '">', h, 1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + url + '">', h, 1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + E(title) + '">', h, 1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + E(desc) + '">', h, 1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + url + '">', h, 1)
    h = re.sub(r'<meta name="robots" content="[^"]*">\s*', '', h)
    if noindex:
        h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,follow">', 1)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': headline, 'description': desc, 'datePublished': dd['pub'], 'dateModified': dd['mod'],
         'author': {'@type': 'Organization', 'name': 'AI만렙'}, 'publisher': {'@type': 'Organization', 'name': 'AI만렙'}, 'mainEntityOfPage': url},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]}
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', h, 1, flags=re.S)
    fq = ('<h2>자주 묻는 질문</h2>' + ''.join('<details><summary>%s</summary><p>%s</p></details>' % (E(q), E(a)) for q, a in faq)) if faq else ''
    m = '<main><div class="wrap"><p class="crumb"><a href="/">홈</a> › ' + crumb + '</p><article class="lesson what">' + CSS + body + fq + '</article></div>' + COPYJS
    f = R + path + 'index.html'; os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(h + m + FOOT)
    return path

def prompt_box(t, p):
    return '<div class="pr"><b class="t">%s</b><span class="tx">%s</span><button type="button">복사</button></div>' % (E(t), E(p))

# ---------------- AI 목록 (기존 5 + 새 6) ----------------
# k: 슬러그, ko, en, co, kind(chat/search/image/music/note/office), free(한 줄), price(대표 유료), good(잘하는 것 3), who(이런 사람)
AI = {
 'chatgpt': dict(ko='챗GPT', en='ChatGPT', co='OpenAI', kind='대화', url='https://chatgpt.com', free='가입만 하면 무료. 짧은 시간에 쓸 수 있는 횟수가 정해져 있고, 넘으면 가벼운 모델로 바뀌어요.',
   price='Go 월 13,000원 · Plus 월 29,000원 · Pro 월 159,000원부터 (12/3 한국 요금표)', good=['글쓰기 · 요약 · 번역 두루두루', '이미지 만들기 · 사진 속 글자 읽기', '엑셀 · PDF 올려서 분석'], who='무엇이든 한 곳에서 해결하고 싶은 사람'),
 'claude': dict(ko='클로드', en='Claude', co='Anthropic', kind='대화', url='https://claude.ai', free='가입하면 무료. 몇 시간 단위로 쓸 수 있는 양이 정해져 있어요.',
   price='Pro 월 22달러(연 구독 월 19달러, 부가세 포함) · Max 월 110달러 · Ultra 월 220달러', good=['긴 문서 읽고 정리', '자연스러운 한국어 글', '코딩 · 문서 · 표 만들기'], who='보고서 · 긴 글을 많이 다루는 사람'),
 'gemini': dict(ko='제미나이', en='Gemini', co='Google', kind='대화', url='https://gemini.google.com', free='구글 계정만 있으면 무료. 무료 한도가 넉넉한 편이에요.',
   price='AI Plus 월 7,500원 · AI Pro 월 29,000원 · Ultra 월 119,000원부터', good=['지메일 · 드라이브 · 유튜브와 연결', '이미지 만들기 · 사진 편집(나노바나나)', '검색 섞인 최신 정보'], who='구글 서비스를 많이 쓰는 사람'),
 'grok': dict(ko='그록', en='Grok', co='SpaceXAI (옛 xAI, 미국)', kind='대화', url='https://grok.com', free='grok.com · 앱 · X 앱에서 무료. 몇 시간마다 횟수 제한이 있어요.',
   price='Plus 월 8달러 · Premium 월 30달러 (2026-12-03 grok.com)', good=['X(트위터)에서 지금 도는 이야기', '짧고 직설적인 답', '이미지 · 짧은 영상(유료)'], who='실시간 화제 · 반응이 궁금한 사람'),
 'deepseek': dict(ko='딥시크', en='DeepSeek', co='DeepSeek (중국)', kind='대화', url='https://chat.deepseek.com', free='웹 · 앱 채팅은 무료예요.',
   price='채팅 무료 · 개발자 API만 유료', good=['수학 · 논리 풀이 과정', '코딩 도움', '무료로 쓰는 추론 모델'], who='돈 안 들이고 풀이 과정을 보고 싶은 사람'),
 'perplexity': dict(ko='퍼플렉시티', en='Perplexity', co='Perplexity AI (미국)', kind='검색', url='https://www.perplexity.ai',
   free='가입 없이도 검색 가능, 가입하면 무료 계정. 깊게 찾아 주는 「Pro 검색」은 무료에서 하루 몇 번으로 제한돼요.',
   price='Pro 월 20달러(연 200달러) · 학생 월 10달러 · Max 월 200달러', good=['답마다 출처 링크를 달아 줌', '최신 뉴스 · 자료 찾기', '여러 회사 AI 모델을 골라 쓰기(Pro)'], who='출처가 있는 답이 필요한 학생 · 직장인',
   since='2022년 12월', plans=[('무료', '0원', '출처 달린 검색, Pro 검색 하루 몇 번'), ('Pro', '월 20달러 (연 200달러)', 'Pro 검색 거의 무제한 · 딥 리서치 · 모델 선택'), ('교육용 Pro', '월 10달러', '학생 인증 시'), ('Max', '월 200달러', '최고 한도 · 고급 기능')],
   warn=['출처가 달려 있어도 원문을 한 번 열어 확인하세요', 'Pro 검색 횟수는 자주 바뀌어요'], src=('Perplexity 요금', 'https://www.perplexity.ai/pro')),
 'copilot': dict(ko='코파일럿', en='Microsoft Copilot', co='Microsoft (미국)', kind='대화', url='https://copilot.com',
   free='윈도우 · 엣지 · 코파일럿 앱 · 웹에서 마이크로소프트 계정으로 무료. 워드 · 엑셀 안에서 쓰려면 Microsoft 365 구독이 필요해요.',
   price='Microsoft 365 Personal 월 12,500원 · Family 월 15,500원 · Premium 월 29,000원(한국 요금표, 2026-12-04 확인)', good=['윈도우 · 엣지에 기본으로 들어 있음', '워드 · 엑셀 · 파워포인트 안에서 바로(유료)', '이미지 만들기'], who='윈도우 · 오피스를 매일 쓰는 사람',
   since='2023년 2월 (빙 챗으로 시작)', plans=[('무료 코파일럿', '0원', '대화 · 검색 · 이미지'), ('Microsoft 365 Personal', '월 12,500원 (연 125,000원)', '오피스 앱 + 코파일럿, 1명'), ('Microsoft 365 Family', '월 15,500원 (연 155,000원)', '최대 6명, AI 기능은 구독자 본인'), ('Microsoft 365 Premium', '월 29,000원 (연 290,000원)', '한도 더 넉넉 · 고급 에이전트')],
   warn=['예전 「Copilot Pro」는 새로 팔지 않고 Microsoft 365 Premium으로 바뀌었어요', 'Microsoft 365 Basic에는 AI 기능이 없어요'], src=('Microsoft 365 한국 요금 비교', 'https://www.microsoft.com/ko-kr/microsoft-365/buy/compare-all-microsoft-365-products')),
 'wrtn': dict(ko='뤼튼', en='wrtn', co='뤼튼테크놀로지스 (한국)', kind='대화', url='https://wrtn.ai',
   free='카카오 · 네이버 · 구글 계정으로 가입하면 기본 기능은 무료예요. 일부 기능은 앱 안 유료 아이템(열쇠)을 써요.',
   price='기본 무료 (일부 기능 유료 아이템)', good=['한국어 메뉴 · 한국형 도구(자기소개서 · 블로그 등)', '여러 회사 AI 모델을 불러 쓰기', '유튜브 요약 · 녹음 정리'], who='영어 화면이 부담스러운 사람',
   since='2023년', plans=[('기본', '무료', '채팅 · 글쓰기 도구 · 검색'), ('유료 아이템', '앱 안 결제', '일부 기능 · 캐릭터 채팅 등')],
   warn=['어떤 회사 모델이 답했는지 화면에서 바로 안 보일 수 있어요', '무료 범위가 자주 바뀌니 이용약관 확인'], src=('뤼튼 공식', 'https://wrtn.ai')),
 'midjourney': dict(ko='미드저니', en='Midjourney', co='Midjourney (미국)', kind='이미지', url='https://www.midjourney.com',
   free='무료 체험이 없어요(2023년에 끝남). 갤러리 구경은 무료, 그림을 만들려면 구독해야 해요.',
   price='Basic 월 10달러 · Standard 월 30달러 · Pro 월 60달러 · Mega 월 120달러', good=['그림 같은 고퀄리티 이미지', '스타일 · 분위기 표현', '짧은 영상 만들기'], who='돈을 내더라도 그림 퀄리티가 제일 중요한 사람',
   since='2022년 7월', plans=[('Basic', '월 10달러 (연간 월 8달러)', '빠른 생성 시간 약 3.3시간, 느린 모드 없음'), ('Standard', '월 30달러 (연간 월 24달러)', '빠른 시간 15시간 + 느린 모드 무제한'), ('Pro', '월 60달러 (연간 월 48달러)', '빠른 시간 30시간 + 비공개(스텔스) 모드'), ('Mega', '월 120달러 (연간 월 96달러)', '빠른 시간 60시간')],
   warn=['무료로는 만들 수 없어요', '공개 갤러리에 그림이 올라가요(Pro 이상은 숨기기 가능)'], src=('Midjourney 요금 비교', 'https://docs.midjourney.com/hc/en-us/articles/27870484040333-Comparing-Midjourney-Plans')),
 'suno': dict(ko='수노', en='Suno', co='Suno (미국)', kind='음악', url='https://suno.com',
   free='가입하면 매일 50크레딧(노래 약 10곡) 무료. 무료로 만든 노래는 개인용으로만 써요.',
   price='Pro 월 10달러 · Premier 월 30달러 · Platinum 월 120달러 (연간 결제 할인, 2026-12-05 미국 요금표 확인)', good=['가사 · 장르만 쓰면 노래 완성', '한국어 가사도 가능', '보컬 · 반주 분리(유료)'], who='노래 · 배경음악을 직접 만들어 보고 싶은 사람',
   since='2023년 12월', plans=[('무료', '0원', '하루 50크레딧, 개인 용도만'), ('Pro', '월 10달러 (연간 월 8달러)', '월 2,500크레딧, 상업적 이용 가능'), ('Premier', '월 30달러 (연간 월 24달러)', '월 10,000크레딧 + 수노 스튜디오'), ('Platinum', '월 120달러 (연간 월 100달러)', '월 15,000크레딧 + 영상 크레딧 20,000 · 다운로드 월 120곡')],
   warn=['무료로 만든 곡은 나중에 유료로 바꿔도 상업 이용 권한이 생기지 않아요', '크레딧은 다음 달로 넘어가지 않아요'], src=('Suno 요금 안내', 'https://help.suno.com/en/articles/14617153')),
 'notebooklm': dict(ko='노트북LM (제미나이 노트북)', en='NotebookLM (Gemini Notebook)', co='Google (미국)', kind='노트', url='https://notebook.google.com',
   free='구글 계정으로 무료. 노트북 100개, 노트북마다 자료 50개, 하루 질문 50번 · 오디오 요약 3번까지(한도는 바뀔 수 있어요).',
   price='Google AI Plus · Pro 구독에 포함 (한도 2~5배 이상)', good=['내가 올린 자료(PDF · 유튜브 · 웹)만 보고 답함', '자료를 팟캐스트처럼 들려주는 오디오 요약', '퀴즈 · 카드 · 슬라이드 만들기'], who='시험 공부 · 회의 자료 정리하는 사람',
   since='2023년 7월 (2026년 7월 「제미나이 노트북」으로 이름 변경)', plans=[('무료', '0원', '노트북 100개 · 자료 50개 · 하루 질문 50번'), ('Google AI Plus', '월 7,500원', '노트북 200개 · 자료 100개'), ('Google AI Pro', '월 29,000원', '노트북 500개 · 자료 300개 · 한도 5배')],
   warn=['자료에 없는 내용은 잘 모른다고 해요(그게 장점이기도)', '회사 기밀 자료는 회사 규정 먼저 확인'], src=('NotebookLM 한도 안내', 'https://support.google.com/notebooklm/answer/16213268')),
 'gamma': dict(ko='감마', en='Gamma', co='Gamma (미국)', kind='발표', url='https://gamma.app',
   free='가입하면 400크레딧을 한 번 줘요. 한 번에 슬라이드 10장까지 만들 수 있어요.',
   price='Plus 월 10달러 · Pro 월 20달러 · Ultra 월 99달러', good=['주제만 넣으면 발표 자료 완성', 'PPT · PDF · 구글 슬라이드로 내보내기', '문서 · 웹페이지 · SNS 게시물도'], who='발표 자료를 빨리 만들어야 하는 사람',
   since='2020년 창업 · AI 발표 기능 2023년', plans=[('무료', '0원', '가입 시 400크레딧, 한 번에 10장까지'), ('Plus', '월 13달러 (연 결제 시 월 10달러)', '월 1,500크레딧 · 100장까지 · 감마 로고 제거'), ('Pro', '월 28달러 (연 결제 시 월 20달러)', '월 4,000크레딧 · 고급 이미지 모델 · 내 도메인'), ('Ultra', '월 110달러 (연 결제 시 월 99달러)', '월 20,000크레딧 · 최신 모델 · 2026-12-10 gamma.app 요금표 확인')],
   warn=['무료 크레딧은 한 번만 줘요. 아껴 쓰세요', '한국어 글꼴 · 문장은 내보낸 뒤 한 번 다듬으세요'], steps=['주제를 한 줄로 쓰고, 슬라이드 장 수(무료는 한 번에 10장까지)와 언어(한국어)를 고르세요.', '먼저 나오는 목차(개요)를 보고 빼거나 순서를 바꾼 뒤 만들면 크레딧이 덜 아까워요.', '테마를 고른 다음, 슬라이드마다 글을 직접 고치거나 AI에게 「더 짧게」 「표로 바꿔 줘」처럼 부탁해 다듬어요.', '다 되면 PPT·PDF로 내보내고, 파워포인트에서 한글 글꼴과 줄바꿈이 깨지지 않았는지 한 번 확인하세요.'], notfit='회사 양식(정해진 템플릿)에 꼭 맞춰야 하는 보고 자료라면, 감마로 내용 뼈대만 뽑고 실제 슬라이드는 회사 파워포인트 양식에 옮겨 붙이는 쪽이 빨라요.',
   src=('Gamma 요금', 'https://gamma.app/pricing')),
 'elevenlabs': dict(ko='일레븐랩스', en='ElevenLabs', co='ElevenLabs (미국)', kind='목소리', url='https://elevenlabs.io',
   free='무료로 매달 1만 크레딧. 상업 이용은 유료부터예요.',
   price='Starter 월 6달러 · Creator 월 22달러 · Pro 월 99달러', good=['사람 같은 AI 목소리(한국어 포함)', '내 목소리 복제', '영상 더빙 · 효과음 · 음악'], who='영상 내레이션 · 오디오북을 만드는 사람',
   since='2023년 1월 (베타)', plans=[('무료', '0원', '월 1만 크레딧, 상업 이용 불가'), ('Starter', '월 6달러', '상업 이용 · 목소리 복제 · 12월 15일까지 첫 달 1달러'), ('Creator', '월 22달러', '월 12만 1천 크레딧 · 전문 목소리 복제 · 첫 달 11달러'), ('Pro', '월 99달러', '월 60만 크레딧 · 고음질')],
   warn=['남의 목소리를 허락 없이 복제하면 안 돼요', '첫 달 할인 뒤에는 정상 요금이 자동 결제돼요'], src=('ElevenLabs 요금', 'https://elevenlabs.io/pricing')),
 'runway': dict(ko='런웨이', en='Runway', co='Runway (미국)', kind='영상', url='https://runwayml.com',
   free='처음 가입하면 125크레딧을 한 번 줘요.',
   price='Standard 월 15달러 · Pro 월 35달러', good=['글 · 사진으로 짧은 영상 만들기', '영상 속 물체 지우기 · 바꾸기', '여러 영상 모델(Gen-4.5 · Kling 등) 한 곳에서'], who='광고 · 뮤직비디오용 AI 영상을 만드는 사람',
   since='2018년 창업', plans=[('무료', '0원', '처음 한 번 125크레딧'), ('Standard', '월 15달러 (연 결제 월 12달러)', '월 625크레딧 · 워터마크 없음 · 4K 업스케일'), ('Pro', '월 35달러 (연 결제 월 28달러)', '월 2,250크레딧 · 목소리 복제')],
   warn=['크레딧이 빨리 닳아요. 짧게 시험해 보고 길게 만드세요', '실존 인물 얼굴로 영상을 만들지 마세요'], src=('Runway 요금', 'https://runwayml.com/pricing')),
 'heygen': dict(ko='헤이젠', en='HeyGen', co='HeyGen (미국)', kind='영상', url='https://www.heygen.com',
   free='무료로 매달 영상 3개(1분 이하, 워터마크).',
   price='Creator 월 29달러 · Pro 월 49달러', good=['촬영 없이 AI 아바타가 말하는 영상', '영상 번역 · 입 모양 맞춘 더빙', '내 얼굴 · 목소리 아바타'], who='얼굴 없이 설명 영상 · 교육 영상을 만드는 사람',
   since='2020년 창업', plans=[('무료', '0원', '월 3개, 1분 이하, 워터마크'), ('Creator', '월 29달러', '월 600크레딧 · 1080p · 워터마크 없음 · 내 아바타'), ('Pro', '월 49달러', '월 1,000크레딧 · 4K · 고급 아바타')],
   warn=['다른 사람 얼굴로 아바타를 만들려면 본인 동의가 필요해요', '연 결제는 할인되지만 환불 조건을 먼저 확인하세요'], src=('HeyGen 요금', 'https://www.heygen.com/pricing')),
 'ideogram': dict(ko='아이디오그램', en='Ideogram', co='Ideogram', kind='이미지', url='https://ideogram.ai',
   free='공식 요금표에는 유료 요금제만 보여요(2026-12-03 기준). 무료로 얼마나 쓸 수 있는지는 가입 화면에서 확인하세요.',
   price='Plus 월 20달러 · Pro 월 60달러', good=['그림 속 글자(영어)를 정확하게', '포스터 · 로고 · 티셔츠 디자인', '캐릭터 얼굴 유지'], who='글자가 들어간 디자인을 만드는 사람',
   since='2023년 8월', plans=[('Plus', '월 20달러 (연 180달러)', '월 2,400 우선 크레딧 · 비공개 생성'), ('Pro', '월 60달러 (연 504달러)', '월 7,500 우선 크레딧 · 묶음 생성'), ('Team', '1인 월 30달러', '팀 관리')],
   warn=['한국어 글자는 아직 불안정해요', '공개 갤러리에 올라가지 않게 하려면 비공개 설정을 확인하세요'], src=('Ideogram 요금', 'https://ideogram.ai/pricing')),
 'notion-ai': dict(ko='노션 AI', en='Notion AI', co='Notion (미국)', kind='노트', url='https://www.notion.com/ko/product/ai',
   free='무료 · 플러스 요금제는 AI를 체험판으로만 써요. 제대로 쓰려면 비즈니스 요금제예요.',
   price='플러스 1인 월 16,800원 · 비즈니스 1인 월 36,000원', good=['노션 문서 요약 · 글쓰기', '회의 기록(노트테이커)', '내 워크스페이스 검색 · 에이전트'], who='노션으로 업무 · 공부를 관리하는 사람',
   since='2023년 2월', plans=[('무료', '0원', 'AI 체험판'), ('플러스', '1인 월 16,800원 (연 결제 14,000원)', 'AI 체험판 · 협업 기능'), ('비즈니스', '1인 월 36,000원 (연 결제 30,000원)', '노션 에이전트 · 노트테이커 · AI 전체')],
   warn=['회사 문서를 넣기 전에 회사 보안 규정을 확인하세요', 'AI 크레딧이 모자라면 추가 구매가 필요할 수 있어요'], src=('Notion 요금', 'https://www.notion.com/ko/pricing')),
 'typecast': dict(ko='타입캐스트', en='Typecast', co='네오사피엔스 (한국)', kind='목소리', url='https://typecast.ai/kr',
   free='가입하면 처음 3,000크레딧(약 5분) 다운로드 무료. 무료로 받은 음성은 출처를 꼭 적어야 해요.',
   price='베이직 월 9,900원 · 플러스 월 29,000원 · 프로 월 39,000원', good=['자연스러운 한국어 AI 성우', '감정 · 끝음 조절(프로)', '내 목소리 복제'], who='한국어 내레이션 · 유튜브 더빙을 만드는 사람',
   since='네오사피엔스(2017년 창업)의 서비스', plans=[('무료', '0원', '처음 3,000크레딧(약 5분), 출처 표기 필수'), ('베이직', '월 9,900원', '월 약 60분 다운로드 · 상업 이용 · 퀵 클로닝'), ('플러스', '월 29,000원', '월 약 80분 · 속도 조절 · 4K 영상'), ('프로', '월 39,000원', '월 약 150분 · 감정 조절(스마트 이모션)'), ('비즈니스', '월 99,000원', '월 약 410분 · 기업용')],
   warn=['무료 음성은 출처 표기를 빼면 안 돼요', '앱스토어 결제 금액은 웹과 다를 수 있어요'], src=('타입캐스트 요금', 'https://typecast.ai/kr/pricing')),
 'udio': dict(ko='유디오', en='Udio', co='Udio (미국)', kind='음악', url='https://www.udio.com',
   free='매일 10크레딧 · 월 100크레딧 무료(하루 전체 길이 곡 3개까지).',
   price='Standard 월 10달러 · Pro 월 30달러', good=['가사 · 장르로 노래 만들기', '노래 일부 고치기 · 이어 붙이기', '올린 음원을 참고해 만들기(유료)'], who='노래를 세밀하게 다듬고 싶은 사람',
   since='2024년 4월', plans=[('무료', '0원', '하루 10크레딧 · 월 100크레딧'), ('Standard', '월 10달러 (연 결제 월 8달러)', '월 2,400크레딧 · 편집 기능'), ('Pro', '월 30달러 (연 결제 월 24달러)', '월 6,000크레딧 · 모든 기능')],
   warn=['상업 이용 조건은 요금제 약관을 확인하세요', '남의 노래를 그대로 흉내 내는 요청은 피하세요'], src=('Udio 요금', 'https://www.udio.com/pricing')),
 'synthesia': dict(ko='신세시아', en='Synthesia', co='Synthesia (영국)', kind='영상', url='https://www.synthesia.io',
   free='무료 Basic: 월 500크레딧, 워터마크, 짧은 영상.',
   price='Starter 월 29달러 · Pro 월 89달러', good=['AI 아바타 교육 · 사내 영상', '140개 넘는 언어 더빙', '회사 템플릿 · 브랜드'], who='회사 교육 · 안내 영상을 많이 만드는 사람',
   since='2017년 창업', plans=[('Basic', '0원', '월 500크레딧 · 워터마크'), ('Starter', '월 29달러 (연 결제 월 18달러)', '다운로드 · 로고 제거 · 연 15,000크레딧'), ('Pro', '월 89달러 (연 결제 월 48달러, 12월 할인)', '내 아바타 5개 · 연 72,000크레딧')],
   warn=['연 결제 할인은 기간 한정일 수 있어요', '실존 인물 얼굴은 본인 동의 없이 쓰면 안 돼요'], src=('Synthesia 요금', 'https://www.synthesia.io/pricing')),
 'vrew': dict(ko='브루', en='Vrew', co='보이저엑스 (한국)', kind='영상', url='https://vrew.ai/ko/',
   free='무료로 매월 200크레딧(음성 분석 최대 200분 등).',
   price='Light 월 15,900원 · Standard 월 36,000원 (연 구독 시 할인)', good=['말을 자동 자막으로', '문서 고치듯 영상 컷 편집', 'AI 목소리 · 이미지 · 영상'], who='말하는 영상 · 강의 영상에 자막을 넣는 사람',
   since='2019년', plans=[('Free', '0원', '월 200크레딧'), ('Light', '월 15,900원 (연 127,000원)', '월 2,000크레딧 · 워터마크 삭제'), ('Standard', '월 36,000원 (연 280,000원)', '월 10,000크레딧 · AI 내 목소리 5개'), ('Business', '월 75,900원 (연 605,000원)', '월 20,000크레딧 · 기업용')],
   warn=['크레딧은 다음 달로 넘어가지 않아요', '자동 자막은 고유명사를 한 번 확인하세요'], steps=['PC용 브루를 설치하고 새 프로젝트에서 내 영상 파일을 불러오세요.', '음성 분석을 돌리면 말한 내용이 자막 글로 나와요. 글줄을 지우면 그 부분 영상이 같이 잘려서, 문서 고치듯 컷 편집이 돼요.', '말 사이 빈 구간과 말 실수를 찾아 지우고, 사람 이름·제품명 같은 고유명사 자막은 한 번 훑어 고치세요.', '자막 글꼴·위치를 정하고 영상(MP4)이나 자막 파일(SRT)로 내보내세요.'], notfit='화려한 효과·템플릿으로 쇼츠를 꾸미는 게 중심이라면 브루로 자막·컷을 먼저 끝내고, 효과는 다른 편집 앱에서 입히는 조합이 편해요.',
   src=('Vrew 요금', 'https://vrew.ai/ko/payment/pricepolicy')),
 'descript': dict(ko='디스크립트', en='Descript', co='Descript (미국)', kind='영상', url='https://www.descript.com',
   free='무료로 시작할 수 있어요(기능 · 시간 제한).',
   price='Hobbyist 월 24달러 · Creator 월 35달러 · Business 월 65달러', good=['대본 글을 지우면 영상도 잘림', '「음」 「어」 자동 삭제 · 음질 보정', '팟캐스트 · 인터뷰 편집'], who='말 많은 영상 · 팟캐스트를 편집하는 사람',
   since='2017년 창업', plans=[('Hobbyist', '월 24달러 (연 결제 월 16달러)', '월 10시간 · 400 AI 크레딧'), ('Creator', '월 35달러 (연 결제 월 24달러)', '월 30시간 · 4K'), ('Business', '월 65달러 (연 결제 월 50달러)', '월 40시간 · 30개 언어 더빙')],
   warn=['한국어 받아쓰기 정확도는 한 번 시험해 보세요', '메뉴가 영어예요'], steps=['디스크립트에 영상 · 녹음 파일을 올리면 말한 내용이 글(대본)로 바뀌어요.', '대본에서 지우고 싶은 문장을 지우면 그 부분 영상 · 소리도 같이 잘려요.', '군말(「음」 「어」)과 말 사이 공백은 자동 정리 기능으로 한 번에 줄여요.', '자막을 얹어 영상으로 내보내거나, 소리만 팟캐스트 파일로 내보내요.'], notfit='한국어 받아쓰기 정확도는 영어보다 낮을 수 있고 메뉴도 영어예요. 한국어 영상이라면 짧은 클립으로 먼저 받아쓰기 품질을 확인해 보세요.',
   src=('Descript 요금', 'https://www.descript.com/pricing')),
 'liner': dict(ko='라이너', en='Liner', co='라이너 (한국)', kind='검색', url='https://liner.com/ko',
   free='무료로 월 100크레딧, 고급 검색은 무제한이에요(광고 있음). 딥 리서치·이미지는 하루 1번.',
   price='Pro 월 23,900원(연 결제 월 19,900원) · Max 월 47,900원(연 결제 월 39,900원)', good=['답마다 출처(논문 · 웹) 표시', '논문 찾기(라이너 스칼라) · 글쓰기(라이너 라이트)', '유료는 여러 회사 AI 모델을 한 곳에서'], who='과제 · 논문 · 보고서 자료를 찾는 학생 · 직장인',
   since='2015년 창업한 한국 회사 · 2026년 주소를 getliner.com에서 liner.com으로 옮김', plans=[('무료', '0원', '월 100크레딧 · 고급 검색 무제한 · 딥 리서치 하루 1번 · 광고'), ('Pro', '월 23,900원 (연 결제 월 19,900원)', '월 1,000 에이전트 크레딧 · 딥 리서치 하루 20번 · 광고 없음'), ('Max', '월 47,900원 (연 결제 월 39,900원)', '월 2,500 에이전트 크레딧 · 딥 리서치 무제한')],
   warn=['출처가 붙어도 원문을 한 번 열어 확인하세요', '예전 주소(getliner.com)는 더 이상 열리지 않아요'], src=('라이너 요금', 'https://liner.com/ko/pricing')),
 'manus': dict(ko='마누스', en='Manus', co='Manus (메타 인수)', kind='에이전트', url='https://manus.im',
   free='무료로 하루 300크레딧을 줘요. 조사 · 웹사이트 · 슬라이드 같은 간단한 일을 맡겨 볼 수 있어요.',
   price='Pro 월 20달러 · Max 월 200달러 (연 결제 17% 할인)', good=['목표만 주면 조사 · 정리 · 문서를 알아서', '웹사이트 · 발표 자료 · 이미지 · 영상까지', '여러 작업을 동시에 · 자동 반복 작업'], who='조사 · 보고서 같은 여러 단계 일을 통째로 맡기고 싶은 사람',
   since='2025년 3월 공개 · 2025년 12월 메타가 인수', plans=[('무료', '0원', '하루 300크레딧 · 동시 작업 3개'), ('Pro', '월 20달러', '월 4,000크레딧 · 동시 작업 20개 · 와이드 리서치'), ('Max', '월 200달러', '월 40,000크레딧 · 다 쓰면 사용량만큼 결제')],
   warn=['큰 작업은 크레딧이 빨리 닳아요. 작은 일로 먼저 시험하세요', '결과 속 숫자 · 출처는 직접 확인하세요'], src=('Manus 요금', 'https://manus.im/pricing')),
 'canva': dict(ko='캔바', en='Canva', co='Canva (호주)', kind='디자인', url='https://www.canva.com/ko_kr/',
   free='무료로 템플릿 160만 개 이상과 기본 AI 기능을 쓸 수 있어요.',
   price='Pro 월 9,900원 · Business 월 13,900원 (1인당)', good=['카드뉴스 · 썸네일 · 포스터 템플릿', '발표 자료 · 동영상 · 로고까지 한 곳에서', 'AI로 디자인 · 배경 지우기 · 글 쓰기'], who='디자인 프로그램 없이 SNS · 발표 자료를 만드는 사람',
   since='2013년 출시', plans=[('무료', '0원', '템플릿 160만 개 이상 · 스톡 자료 470만 개 이상'), ('Pro', '월 9,900원', '템플릿 360만 개 이상 · 스톡 1억 4,100만 개 이상 · 연 결제 16% 할인'), ('Business', '월 13,900원 (1인당)', '팀 · 브랜드 관리 · 고급 인사이트')],
   warn=['12월 4일까지 월간 구독 첫 3개월 반값, 이후 정상 요금 자동 결제', '초중고 교육 기관 · 비영리 단체는 프리미엄 기능 대부분을 무료로 쓸 수 있어요'], src=('캔바 요금', 'https://www.canva.com/ko_kr/pricing/')),
 'miricanvas': dict(ko='미리캔버스', en='MiriCanvas', co='미리디 (한국)', kind='디자인', url='https://www.miricanvas.com',
   free='평생 무료로 템플릿 5만 개 이상, 사진·그래픽 35만 개 이상을 쓸 수 있어요(저장 공간 1GB).',
   price='Pro 연 160,800원 (월 13,400원꼴, 부가세 포함)', good=['한국어 글꼴 · 한국형 템플릿이 많음', '카드뉴스 · 상세페이지 · 유튜브 썸네일', 'AI 프레젠테이션 · 이미지 · 배경 제거'], who='한국어 디자인을 빨리 만드는 소상공인 · 학생 · 직장인',
   since='한국 회사 미리디의 디자인 플랫폼', plans=[('무료', '0원', '템플릿 5만 개 이상 · 저장 1GB'), ('Pro', '연 160,800원 (월 13,400원꼴)', '프리미엄 템플릿 · 사진 무제한 · 배경 제거 무제한 · 저장 10GB'), ('기업 · 교육', '문의', '팀 협업 · 교육용 무료 버전')],
   warn=['무료 템플릿도 상업 이용 조건(라이선스 정책)을 한 번 보세요', '요금은 부가세 포함 가격이에요'], src=('미리캔버스 요금', 'https://www.miricanvas.com/ko/pricing')),
 'daglo': dict(ko='다글로', en='Daglo', co='액션파워 (한국)', kind='받아쓰기', url='https://daglo.ai',
   free='무료로 월 1,000크레딧, 녹음 받아쓰기 월 4시간까지 써요.',
   price='Pro 월 14,900원 (연 결제 월 11,900원) · Premium 월 24,900원 (연 결제 월 20,750원)', good=['한국어 회의 · 강의 받아쓰기', '말하는 사람 구분(보이스매칭) · 자동 요약', '유튜브 · 파일 받아쓰기, 슬라이드 · 퀴즈 만들기'], who='회의록 · 강의 노트를 한국어로 정리하는 직장인 · 학생',
   since='한국 회사 액션파워의 서비스', plans=[('무료', '0원', '월 1,000크레딧 · 녹음 받아쓰기 월 4시간'), ('Pro', '월 14,900원 (연 142,800원)', '녹음 받아쓰기 무제한 · 파일 · 유튜브 월 45시간 · 광고 없음'), ('Premium', '월 24,900원 (연 249,000원)', '파일 · 유튜브 받아쓰기 무제한 · 맞춤 템플릿 요약')],
   warn=['회사 회의 녹음은 참석자 동의를 먼저 받으세요', '사람 이름 · 숫자는 받아쓰기가 틀릴 수 있어요'], src=('다글로 요금', 'https://daglo.ai/d/ko/pricing')),
 'lilys': dict(ko='리드레이 (옛 릴리스AI)', en='Readray (LilysAI)', co='리드레이 (한국)', kind='요약', url='https://readray.ai/ko',
   free='가입하면 500크레딧, 매일 접속하면 출석 크레딧 100을 줘요. 유튜브 30분 요약에 20~60크레딧쯤 써요(공식 안내).',
   price='스타터 월 7,920원 · 베이직 월 15,920원 · 프로 월 51,120원 (요금표 표시가)', good=['유튜브 · PDF · 녹음 · 웹 글을 한국어 요약 노트로', '자료 여러 개 한 번에 분석 · 채팅', '한글(HWP) 문서도 읽음'], who='긴 강의 · 영상 · 자료를 빨리 훑어야 하는 학생 · 직장인',
   since='2026년 「릴리스AI」에서 「리드레이」로 이름 변경', plans=[('무료', '0원', '가입 500크레딧 + 매일 출석 100크레딧'), ('스타터', '월 7,920원', '월 5,000크레딧 · 여러 모델 선택'), ('베이직', '월 15,920원', '월 15,000크레딧 · 저장 60GB'), ('프로', '월 51,120원', '월 60,000크레딧 · 저장 200GB')],
   warn=['요금표 금액이 연 결제(20% 할인) 기준인지 결제 화면에서 확인하세요', '예전 주소 lilys.ai는 readray.ai로 넘어가요'], src=('리드레이 요금', 'https://readray.ai/ko/pricing')),
 'capcut': dict(ko='캡컷', en='CapCut', co='ByteDance (중국)', kind='영상 편집', url='https://www.capcut.com/ko-kr/',
   free='무료로 기본 편집과 무료 템플릿을 써요. 가입하면 AI 영상 생성 체험 크레딧을 줘요.',
   price='Pro 월 25,000원 · Ultra 월 112,000원 (요금표 참고 가격)', good=['쇼츠 · 릴스 편집과 자막 자동 생성', '템플릿 · 효과 · 음악이 많음', 'AI 영상 생성(시댄스) · 배경 제거'], who='폰·PC로 짧은 영상을 자주 만드는 크리에이터',
   since='틱톡을 만든 바이트댄스의 영상 편집 앱', plans=[('무료', '0원', '기본 편집 · 무료 템플릿'), ('Pro', '월 25,000원', '월 AI 크레딧 700 · 프리미엄 템플릿 · 저장 1TB'), ('Ultra', '월 112,000원', '월 AI 크레딧 8,645 · 전용 AI 기능'), ('Teams', '시트당 월 11,950원', '팀 공간 · 브랜드 키트')],
   warn=['요금표 금액은 참고용이에요. 로그인 후 결제 화면 금액이 정답이에요', '자동 갱신돼요. 필요 없으면 미리 해지하세요'], src=('캡컷 요금', 'https://www.capcut.com/ko-kr/pricing')),
}
OLD = {'chatgpt', 'claude', 'gemini', 'grok', 'deepseek'}
out = []

# ---------------- 새 AI 소개 페이지 ----------------
for s, a in AI.items():
    if s in OLD: continue
    ko = a['ko']
    title = '%s 무료로 쓰는 법 · 요금 · 잘하는 일 총정리 (%s) | AI만렙' % (ko, AT)
    desc = '%s(%s) 무료로 어디까지 되는지, 유료 요금(%s), 잘하는 일과 주의할 점을 %s 기준으로 정리했어요.' % (ko, a['en'], a['price'], AT)
    b = '<span class="meta" style="color:var(--brand);font-weight:700">🤖 AI 종류 · %s 기준</span><h1>%s(%s) 무료로 쓰는 법과 요금 총정리</h1>' % (AT, ko, a['en'])
    b += '<div class="box"><b>한 줄 요약</b>: %s에 좋은 %s AI예요. 무료: %s</div>' % (a['who'], a['kind'], a['free'])
    b += '<table><tr><th>만든 곳</th><td>%s</td></tr><tr><th>처음 나온 때</th><td>%s</td></tr><tr><th>공식 주소</th><td><a href="%s" rel="nofollow noopener" target="_blank">%s</a></td></tr></table>' % (a['co'], a['since'], a['url'], a['url'].replace('https://', ''))
    b += '<h2>%s 무료로 쓰는 법</h2><p>%s</p>' % (ko, a['free'])
    b += '<h2>%s 요금제 (%s 기준)</h2><div class="tw"><table><thead><tr><th>요금제</th><th>가격</th><th>이런 사람에게</th></tr></thead><tbody>' % (ko, AT) + ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % p for p in a['plans']) + '</tbody></table></div><p style="font-size:14px;color:#777">요금은 자주 바뀌고 나라 · 결제 수단마다 달라요. 결제 직전 화면 금액이 정답이에요.</p>'
    if a.get('steps'):
        b += '<h2>%s 처음 써 보기</h2><ol>' % ko + ''.join('<li>%s</li>' % x for x in a['steps']) + '</ol>' + (('<p>%s</p>' % a['notfit']) if a.get('notfit') else '')
    b += '<h2>%s가 잘하는 일</h2><ul>' % ko + ''.join('<li>%s</li>' % x for x in a['good']) + '</ul>'
    b += '<h2>쓸 때 주의할 점</h2><ul>' + ''.join('<li>%s</li>' % x for x in a['warn']) + '</ul>'
    b += '<h2>다른 AI와 비교</h2><p class="chips" id="vsl-%s"></p>' % s
    b += '<h2>다른 AI 소개</h2><p class="chips">' + ''.join('<a href="/what/%s/">%s</a>' % (x, AI[x]['ko']) for x in AI if x != s) + '<a href="/what/">AI 종류 · 요금 한눈에</a></p>'
    b += '<p style="font-size:13px;color:#888">출처: <a href="%s" rel="nofollow noopener" target="_blank">%s</a> 및 %s 공개 자료. AI만렙은 각 회사와 관계없는 비교 사이트예요.</p>' % (a['src'][1], a['src'][0], AT)
    faq = [('%s 무료로 쓸 수 있나요?' % ko, a['free']), ('%s 유료 요금은 얼마예요?' % ko, a['price'] + ' (%s 기준, 결제 화면에서 다시 확인)' % AT), ('%s는 누구에게 좋아요?' % ko, a['who'] + '에게 좋아요. 잘하는 일: ' + ', '.join(a['good']))]
    out.append(page('/what/%s/' % s, title, desc, '<a href="/what/">AI 종류</a> › %s' % E(ko), b, faq, '%s 무료로 쓰는 법과 요금 총정리' % ko))

# ---------------- 비교 페이지 ----------------
CHAT = ['chatgpt', 'claude', 'gemini', 'grok', 'deepseek', 'perplexity', 'copilot', 'wrtn']
SHORT = {'chatgpt': 'chatgpt', 'claude': 'claude', 'gemini': 'gemini', 'grok': 'grok', 'deepseek': 'deepseek'}
existing = set(os.listdir('vs'))
pairs = []
for x, y in itertools.combinations(CHAT, 2):
    slug = '%s-vs-%s' % (x, y)
    if slug in existing or ('%s-vs-%s' % (y, x)) in existing: continue
    pairs.append((x, y, slug))
pairs += [(a_, b_, '%s-vs-%s' % (a_, b_)) for a_, b_ in [('elevenlabs', 'typecast'), ('suno', 'udio'), ('heygen', 'synthesia'), ('midjourney', 'ideogram'), ('notion-ai', 'notebooklm'), ('descript', 'vrew'), ('runway', 'heygen'), ('gamma', 'copilot'), ('liner', 'perplexity'), ('canva', 'gamma'), ('manus', 'chatgpt'), ('liner', 'notebooklm'), ('canva', 'miricanvas'), ('daglo', 'notebooklm'), ('lilys', 'notebooklm'), ('lilys', 'liner'), ('notion-ai', 'chatgpt'), ('gamma', 'miricanvas'), ('manus', 'perplexity'), ('wrtn', 'liner'), ('capcut', 'vrew'), ('capcut', 'descript'), ('canva', 'capcut'), ('typecast', 'vrew')] if '%s-vs-%s' % (a_, b_) not in existing]
pairs += [('notebooklm', 'chatgpt', 'notebooklm-vs-chatgpt'), ('notebooklm', 'claude', 'notebooklm-vs-claude'), ('perplexity', 'notebooklm', 'perplexity-vs-notebooklm'),
          ('midjourney', 'gemini', 'midjourney-vs-gemini'), ('midjourney', 'chatgpt', 'midjourney-vs-chatgpt'), ('suno', 'gemini', 'suno-vs-gemini')]
SPECIAL = {
 ('deepseek', 'wrtn'): '둘 다 무료로 채팅할 수 있어요. 한국 회사가 만든 뤼튼은 한국어 화면과 자기소개서·블로그 같은 한국형 글쓰기 도구가 편하고, 중국 회사 딥시크는 수학·코딩처럼 단계를 밟아 푸는 질문에 많이 써요. 딥시크는 개인정보처리방침에 대화가 중국 서버에 저장된다고 적혀 있으니 회사 자료·개인정보는 넣지 마세요.',
 ('grok', 'deepseek'): '그록은 X(옛 트위터)와 이어져 X의 글을 찾아 요즘 화제를 빠르게 알려 주는 게 강점이고, 딥시크는 무료로 수학·코딩 같은 풀이형 질문에 많이 쓰여요. 최신 이슈·반응은 그록, 차근차근 풀어야 하는 문제는 딥시크로 나눠 써 보세요. 둘 다 해외 회사 서버라 민감한 자료는 넣지 마세요.',
 ('gemini', 'deepseek'): '제미나이는 구글 계정만 있으면 바로 쓰고 지메일·구글 드라이브·유튜브와 이어지며 사진·문서도 잘 읽어요. 딥시크는 글 대화 중심의 무료 AI라 수학·코딩 풀이에 많이 써요. 구글 서비스를 쓰고 있다면 제미나이부터, 풀이 과정을 길게 보고 싶을 땐 딥시크도 같이 넣어 비교해 보세요.',
 ('elevenlabs', 'typecast'): '한국어 성우 느낌과 원화 결제는 타입캐스트, 여러 나라 말 · 효과음 · 내 목소리 복제를 폭넓게 쓰려면 일레븐랩스가 편해요.',
 ('suno', 'udio'): '노래 한 곡을 빠르게 뽑기는 수노, 곡을 부분부분 고치며 다듬기는 유디오를 쓰는 사람이 많아요. 둘 다 무료로 먼저 들어 보세요.',
 ('heygen', 'synthesia'): '유튜브 · 마케팅 영상과 영상 번역은 헤이젠, 회사 교육 · 사내 안내 영상은 신세시아가 잘 맞아요.',
 ('midjourney', 'ideogram'): '분위기 있는 그림은 미드저니, 포스터 · 로고처럼 글자가 정확해야 하면 아이디오그램이 편해요.',
 ('notion-ai', 'notebooklm'): '업무 문서를 쓰고 관리하는 곳은 노션 AI, 내 자료를 넣고 묻고 공부하는 데는 노트북LM이 잘 맞아요(노트북LM은 무료).',
 ('descript', 'vrew'): '한국어 자막 · 원화 결제 · 쉬운 메뉴는 브루, 영어 팟캐스트 · 인터뷰 편집은 디스크립트가 편해요.',
 ('runway', 'heygen'): '장면을 새로 만드는 AI 영상은 런웨이, 사람이 나와서 말하는 설명 영상은 헤이젠이에요.',
 ('liner', 'perplexity'): '원화 결제 · 한국어 화면 · 논문 찾기(라이너 스칼라)는 라이너, 최신 뉴스 · 영어 웹 검색 폭은 퍼플렉시티가 편해요. 둘 다 무료로 같은 질문을 넣어 출처를 비교해 보세요.',
 ('canva', 'gamma'): '카드뉴스 · 썸네일 · 포스터처럼 한 장짜리 디자인은 캔바, 주제만 넣고 발표 자료 여러 장을 한 번에 뽑는 건 감마가 빨라요.',
 ('manus', 'chatgpt'): '대화하며 바로 답을 받는 건 챗GPT, 목표를 주고 조사 · 정리 · 결과물까지 여러 단계를 알아서 끝내게 하는 건 마누스예요. 마누스는 크레딧이 닳는 속도를 먼저 보세요.',
 ('liner', 'notebooklm'): '모르는 걸 새로 찾아오는 건 라이너, 내가 올린 자료 안에서만 답하게 하는 건 노트북LM이에요. 과제는 라이너로 찾고 노트북LM으로 정리하면 좋아요.',
 ('canva', 'miricanvas'): '해외 템플릿 · 영상 · 팀 협업 폭은 캔바, 한국어 글꼴 · 카드뉴스 · 상세페이지처럼 한국형 디자인은 미리캔버스가 편해요. 둘 다 무료로 시작해 같은 디자인을 만들어 보세요.',
 ('daglo', 'notebooklm'): '녹음을 한국어로 받아쓰고 말한 사람을 나누는 건 다글로, 받아쓴 글 · 자료를 여러 개 모아 묻고 공부하는 건 제미나이 노트북(노트북LM)이 잘 맞아요. 다글로로 받아쓰고 노트북LM에 넣어 정리하는 사람이 많아요.',
 ('lilys', 'notebooklm'): '유튜브 · 녹음 · 한글 문서를 넣고 한국어 요약 노트를 바로 받는 건 리드레이, 자료를 여러 개 모아 묻고 공부하는 건 제미나이 노트북(노트북LM)이 편해요. 노트북LM은 무료로 넉넉해요.',
 ('lilys', 'liner'): '내가 가진 영상 · 문서를 요약하는 건 리드레이, 모르는 걸 출처 달린 검색으로 찾아오는 건 라이너예요. 둘 다 한국 회사예요.',
 ('notion-ai', 'chatgpt'): '내 노션 문서 · 할 일 안에서 바로 쓰고 찾는 건 노션 AI, 아무 주제나 묻고 글 · 이미지 · 분석까지 두루 하는 건 챗GPT가 편해요. 노션을 이미 쓰면 노션 AI부터 시험해 보세요.',
 ('gamma', 'miricanvas'): '주제만 넣고 발표 자료 여러 장을 한 번에 뽑는 건 감마, 한국어 글꼴 · 한국형 템플릿으로 하나하나 손보는 건 미리캔버스가 편해요. 감마로 뼈대를 만들고 미리캔버스로 다듬는 사람도 있어요.',
 ('manus', 'perplexity'): '출처 달린 답을 빨리 받는 검색은 퍼플렉시티, 조사부터 표 · 보고서 · 슬라이드까지 결과물을 통째로 맡기는 건 마누스예요. 마누스는 크레딧이 닳는 속도를 먼저 보세요.',
 ('wrtn', 'liner'): '한국어 대화 · 글쓰기를 무료로 두루 쓰는 건 뤼튼, 논문 · 웹 자료를 출처와 함께 찾는 건 라이너예요. 둘 다 한국 회사예요.',
 ('capcut', 'vrew'): '쇼츠 · 릴스를 템플릿 · 효과로 화려하게 만드는 건 캡컷, 말 많은 영상의 자막 · 컷 편집을 한국어로 빠르게 하는 건 브루가 편해요. 브루로 자막을 다듬고 캡컷으로 효과를 넣는 사람도 많아요.',
 ('capcut', 'descript'): '폰으로 짧은 영상을 꾸미는 건 캡컷, 대본 글을 지우면 영상이 잘리는 방식으로 팟캐스트 · 인터뷰를 편집하는 건 디스크립트예요. 디스크립트는 메뉴가 영어예요.',
 ('canva', 'capcut'): '썸네일 · 카드뉴스 · 포스터처럼 한 장짜리 디자인이 중심이면 캔바, 쇼츠 · 릴스 영상 편집(자동 자막 · 효과)이 중심이면 캡컷이 편해요. 캔바로 썸네일을, 캡컷으로 영상을 만드는 조합도 많이 써요.',
 ('typecast', 'vrew'): '감정 · 말투를 고를 수 있는 AI 성우 목소리가 필요하면 타입캐스트, 내가 찍은 영상에 자막을 달고 말 실수를 잘라 내는 편집은 브루가 편해요. 타입캐스트로 내레이션을 만들고 브루로 자막 · 편집을 하는 사람도 많아요.',
 ('gamma', 'copilot'): '처음부터 예쁜 발표 자료를 빨리 뽑는 건 감마, 회사 파워포인트 안에서 바로 고치는 건 코파일럿(Microsoft 365)이 편해요.',
 ('midjourney', 'gemini'): '그림 퀄리티와 분위기는 미드저니가 앞선다는 평이 많고, 무료로 바로 만들고 사진을 고치는 건 제미나이(나노바나나)가 편해요.',
 ('midjourney', 'chatgpt'): '예술적인 그림은 미드저니, 글자가 들어간 포스터 · 설명대로 정확히 그리기는 챗GPT 이미지가 편하다는 평이 많아요.',
 ('suno', 'gemini'): '노래 한 곡을 통째로(가사 · 보컬 · 반주) 만드는 건 수노가 전문이고, 제미나이는 가사 쓰기와 아이디어 내기에 써요. 제미나이 쪽 음악 기능은 요금제 · 지역에 따라 달라요.',
}
def vs_page(x, y, slug):
    a, b2 = AI[x], AI[y]
    ka, kb = a['ko'], b2['ko']
    title = '%s vs %s 차이 비교 — 무료 · 요금 · 뭐가 더 좋을까? (%s) | AI만렙' % (ka, kb, AT)
    desc = '%s와 %s를 무료로 되는 것, 유료 요금, 잘하는 일로 비교했어요. 내 상황에 맞는 쪽을 1분 만에 골라 보세요.' % (ka, kb)
    h = '<span class="meta" style="color:var(--brand);font-weight:700">⚔️ AI 비교 · %s 기준</span><h1>%s vs %s, 뭐가 다를까?</h1>' % (AT, ka, kb)
    sp = SPECIAL.get((x, y))
    h += '<div class="box"><b>한 줄 결론</b>: %s</div>' % (sp or '%s는 <b>%s</b>, %s는 <b>%s</b>에게 잘 맞아요. 둘 다 무료로 써 볼 수 있으니 같은 질문을 넣어 보고 고르는 게 제일 정확해요.' % (ka, a['who'], kb, b2['who']))
    h += '<div class="tw"><table><thead><tr><th></th><th>%s</th><th>%s</th></tr></thead><tbody>' % (E(ka), E(kb))
    h += '<tr><th>만든 곳</th><td>%s</td><td>%s</td></tr>' % (a['co'], b2['co'])
    h += '<tr><th>종류</th><td>%s</td><td>%s</td></tr>' % (a['kind'], b2['kind'])
    h += '<tr><th>무료</th><td>%s</td><td>%s</td></tr>' % (a['free'], b2['free'])
    h += '<tr><th>대표 유료 요금</th><td>%s</td><td>%s</td></tr>' % (a['price'], b2['price'])
    h += '<tr><th>잘하는 일</th><td>%s</td><td>%s</td></tr>' % ('<br>'.join(a['good']), '<br>'.join(b2['good']))
    h += '<tr><th>이런 사람에게</th><td>%s</td><td>%s</td></tr></tbody></table></div>' % (a['who'], b2['who'])
    h += '<h2>이럴 땐 %s</h2><ul>' % ka + ''.join('<li>%s</li>' % g for g in a['good']) + '</ul>'
    h += '<h2>이럴 땐 %s</h2><ul>' % kb + ''.join('<li>%s</li>' % g for g in b2['good']) + '</ul>'
    # 플랜 표 (있는 쪽만)
    for k0, d0 in ((ka, a), (kb, b2)):
        if d0.get('plans'):
            h += '<h2>%s 요금제 한눈에</h2><div class="tw"><table><thead><tr><th>요금제</th><th>가격</th><th>내용</th></tr></thead><tbody>' % E(k0) + ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (E(p[0]), E(p[1]), E(p[2])) for p in d0['plans']) + '</tbody></table></div>'
    # 직접 비교해 볼 질문 (복사해서 둘 다에 넣기)
    TEST = {'대화': ['이번 주 회의 내용을 5줄로 요약하고, 누가 무엇을 할지 표로 정리해 줘: (회의 내용 붙여 넣기)', '부모님 생신 축하 메시지를 따뜻한 말투로 3가지 버전으로 써 줘', '엑셀에서 날짜별 매출 합계를 구하는 방법을 처음 쓰는 사람에게 설명해 줘'],
            '검색': ['2026년 청년 월세 지원 신청 조건과 신청 방법을 출처와 함께 정리해 줘', '전기차와 하이브리드 5년 유지비를 비교한 최근 자료를 찾아 줘', '오늘 나온 AI 관련 뉴스 3개를 요약해 줘'],
            '이미지': ['따뜻한 조명의 작은 동네 빵집 내부, 아침 햇살, 사진처럼', '「겨울 세일 30%」 글자가 들어간 깔끔한 인스타 포스터', '귀여운 고양이 캐릭터가 노트북으로 일하는 일러스트, 파스텔 톤'],
            '음악': ['비 오는 날 카페에 어울리는 잔잔한 한국어 발라드, 피아노 중심', '유튜브 브이로그 배경음악, 밝은 어쿠스틱 기타, 가사 없음', '친구 생일 축하 노래, 신나는 케이팝 스타일, 가사: (이름) 생일 축하해'],
            '노트': ['(내 PDF·자료를 올리고) 이 자료의 핵심 내용 5가지와 시험에 나올 만한 질문 3개를 만들어 줘', '(자료 여러 개) 서로 다른 주장을 비교해서 표로 정리해 줘', '(강의 녹음·자료) 10분짜리 복습 요약 만들어 줘']}
    tq = TEST.get(a['kind']) or TEST.get(b2['kind']) or TEST['대화']
    _PV = {re.sub(r'<[^>]+>', '', x.split('</b>')[0]): x.split('</b>:', 1)[1].strip() for x in PRIV_COMMON if '</b>:' in x}
    if a['ko'] in _PV and b2['ko'] in _PV:
        h += ('<h2>내 대화가 학습에 쓰일까? (개인정보 설정)</h2><p class="small">각 회사 공식 도움말로 %s에 확인했어요. 자세한 끄는 법은 <a href="/ai-privacy/">AI 개인정보·학습 설정 비교</a>에 있어요.</p>' % CHECKED
              + '<div class="tw"><table><tbody><tr><th>%s</th><td>%s</td></tr><tr><th>%s</th><td>%s</td></tr></tbody></table></div>' % (E(ka), _PV[a['ko']], E(kb), _PV[b2['ko']]))
    _CM = {'elevenlabs': '무료 플랜에는 상업 라이선스가 없어요(비상업 공유 시 출처 표기). 유료 구독 중에 만든 음성은 상업적으로 계속 쓸 수 있어요.',
           'typecast': '무료 플랜은 비상업 용도만 되고 출처 표기가 필수예요. 상업적 이용은 유료(베이직)부터 돼요.'}
    if x in _CM and y in _CM:
        h += ('<h2>수익 영상에 써도 될까? (상업적 이용)</h2><p class="small">각 회사 공식 안내로 %s에 확인했어요(<a href="/commercial/">AI 상업적 이용 정리</a>).</p>' % CHECKED
              + '<div class="tw"><table><tbody><tr><th>%s</th><td>%s</td></tr><tr><th>%s</th><td>%s</td></tr></tbody></table></div>' % (E(ka), _CM[x], E(kb), _CM[y]))
    h += '<h2>직접 비교해 보기: 둘 다에 이 질문을 넣어 보세요</h2><p>광고나 순위보다 <b>내 일에 넣어 본 결과</b>가 가장 정확해요. 아래 질문을 복사해 %s와 %s에 똑같이 넣고 답을 비교해 보세요.</p>' % (E(ka), E(kb)) + ''.join(prompt_box('질문 %d' % (i + 1), q) for i, q in enumerate(tq))
    h += '<h2>둘 다 쓰는 사람이 많아요</h2><p>하나만 고를 필요는 없어요. 무료 범위에서 <b>%s</b>는 「%s」에, <b>%s</b>는 「%s」에 쓰는 식으로 나눠 쓰면 유료 결제 없이도 꽤 많은 일을 할 수 있어요. 한쪽을 많이 쓰게 되면 그쪽만 유료로 올리면 돼요.</p>' % (E(ka), E(a['good'][0]), E(kb), E(b2['good'][0]))
    h += '<h2>고르기 전에 확인할 것</h2><ul><li><b>한국어</b>: 둘 다 한국어로 물어볼 수 있어요. 답의 말투가 자연스러운지는 위 질문으로 직접 비교해 보세요.</li><li><b>개인정보</b>: 회사 자료·주민번호·계좌 같은 민감한 정보는 넣지 마세요. 무료 요금제는 대화가 서비스 개선에 쓰일 수 있어요(설정에서 끌 수 있는 곳이 많아요).</li><li><b>결제</b>: 앱스토어로 결제하면 웹보다 비쌀 수 있어요. 월 구독료를 원화로 비교하려면 <a href="/calc/">AI 구독료 계산기</a>를 쓰세요.</li></ul>'
    others = [(p, q, sl) for p, q, sl in pairs if sl != slug and (x in (p, q) or y in (p, q))][:6]
    if others:
        h += '<h2>다른 비교도 보기</h2><p class="chips">' + ''.join('<a href="/vs/%s/">%s vs %s</a>' % (sl, AI[p]['ko'], AI[q]['ko']) for p, q, sl in others) + '</p>'
    if x in SHORT or y in SHORT or a['kind'] == '대화':
        h += '<p><a class="cta" href="/vs/">⚔️ 같은 질문을 여러 AI에 한 번에 물어보기</a></p>'
    h += '<h2>각 AI 자세히</h2><p class="chips"><a href="/what/%s/">%s 무료 사용법 · 요금</a><a href="/what/%s/">%s 무료 사용법 · 요금</a><a href="/what/">AI 종류 전체</a></p>' % (x, ka, y, kb)
    h += '<p style="font-size:13px;color:#888">요금 · 무료 범위는 %s 공개 자료 기준이고 자주 바뀌어요. AI만렙은 각 회사와 관계없는 비교 사이트예요.</p>' % AT
    faq = [('%s랑 %s 중 뭐가 더 좋아요?' % (ka, kb), '%s는 %s, %s는 %s에게 맞아요. 같은 질문을 둘 다에 넣어 비교해 보는 게 가장 정확해요.' % (ka, a['who'], kb, b2['who'])),
           ('%s랑 %s 둘 다 무료예요?' % (ka, kb), '%s: %s / %s: %s' % (ka, a['free'], kb, b2['free'])),
           ('유료 요금은 얼마예요?' , '%s: %s / %s: %s (%s 기준)' % (ka, a['price'], kb, b2['price'], AT))]
    return page('/vs/%s/' % slug, title, desc, '<a href="/vs/">AI 비교</a> › %s vs %s' % (E(ka), E(kb)), h, faq, '%s vs %s 차이 비교' % (ka, kb))
VSLINKS = {}
_have = {sl for _, _, sl in pairs}
for _sl in sorted(existing):
    _m = re.match(r'([a-z]+)-vs-([a-z]+)$', _sl)
    if _m and _sl not in _have and _m.group(1) in AI and _m.group(2) in AI:
        pairs.append((_m.group(1), _m.group(2), _sl))
for x, y, slug in pairs:
    out.append(vs_page(x, y, slug))
for slug in sorted(set(os.listdir('vs'))):
    m = re.match(r'([a-z]+)-vs-([a-z]+)$', slug)
    if m:
        for z in m.groups(): VSLINKS.setdefault(z, []).append(slug)
for s in AI:
    if s in OLD: continue
    f = 'what/%s/index.html' % s; t = open(f).read()
    links = ''.join('<a href="/vs/%s/">⚔️ %s</a>' % (v, ' vs '.join(AI[p]['ko'] for p in v.split('-vs-'))) for v in VSLINKS.get(s, []))
    open(f, 'w').write(t.replace('<p class="chips" id="vsl-%s"></p>' % s, '<p class="chips">%s</p>' % links))

# ---------------- 상황별 사용법 + 프롬프트 ----------------
HOW = [
 ('excel-formula', '엑셀 수식 만들기', '직장인', ['chatgpt', 'copilot', 'gemini'], '하고 싶은 걸 말로 설명하면 수식을 만들어 줘요. 열 이름과 예시 몇 줄을 같이 주면 정확해져요.',
  [('수식 만들기', 'A열은 날짜, B열은 거래처, C열은 금액이야. 거래처가 "가나상사"인 것만 이번 달 금액을 더하는 엑셀 수식을 만들어 줘. 수식이 어떻게 돌아가는지도 한 줄로 설명해 줘.'),
   ('오류 고치기', '이 엑셀 수식이 #N/A 오류가 나. 왜 그런지 쉽게 설명하고 고친 수식을 줘.\n수식: (여기에 붙여넣기)')], ['회사 실제 데이터는 이름 · 금액을 가짜로 바꿔서 넣으세요']),
 ('self-intro', '자기소개서 쓰기', '취업', ['claude', 'chatgpt', 'wrtn'], '경험을 대충 적어 주면 지원 회사에 맞게 다듬어 줘요. 그대로 내지 말고 내 말투로 고치세요.',
  [('초안 만들기', '나는 (경험 3줄)을 했어. (회사/직무)에 지원하는 자기소개서 「지원 동기」를 700자로 써 줘. 과장하지 말고 구체적인 숫자를 살려 줘.'),
   ('첨삭', '아래 자기소개서를 면접관 입장에서 아쉬운 점 3가지를 짚고 고친 문장을 보여 줘.\n(자기소개서 붙여넣기)')], ['AI가 쓴 티가 나는 표현(「~하는 데 기여하고자」 등)은 줄이세요', '사실이 아닌 경험을 지어내지 않게 확인']),
 ('ppt', '발표 PPT 만들기', '직장인', ['copilot', 'gemini', 'claude'], '주제와 듣는 사람, 시간을 알려 주면 슬라이드 목차와 문구를 짜 줘요.',
  [('목차 짜기', '(주제)로 10분 발표를 해. 듣는 사람은 (대상)이야. 슬라이드 8장 목차와 장마다 핵심 문장 1개, 넣을 그림 아이디어를 표로 정리해 줘.'),
   ('발표 대본', '아래 슬라이드 내용으로 1장당 40초 분량 발표 대본을 써 줘. 말하듯 자연스럽게.\n(슬라이드 내용)')], []),
 ('email', '업무 메일 쓰기', '직장인', ['chatgpt', 'claude', 'copilot'], '상황과 원하는 결과만 말하면 예의 바른 메일로 바꿔 줘요.',
  [('부탁 메일', '거래처 담당자에게 납품 일정을 3일 미뤄 달라고 부탁하는 메일을 써 줘. 이유는 (이유). 정중하지만 짧게.'),
   ('답장 다듬기', '아래 메일 답장을 더 부드럽고 분명하게 고쳐 줘.\n(내 초안)')], ['받는 사람 이름 · 회사명은 보내기 전에 꼭 다시 확인']),
 ('meeting-notes', '회의록 정리', '직장인', ['notebooklm', 'claude', 'chatgpt'], '녹음 받아쓰기나 메모를 붙여 넣으면 결정 사항과 할 일로 정리해 줘요.',
  [('회의록', '아래 회의 메모를 「결정된 것 / 할 일(담당자 · 기한) / 다음 회의 안건」으로 정리해 줘.\n(메모 붙여넣기)')], ['회사 내부 회의는 회사 AI 사용 규정부터 확인']),
 ('summary-pdf', '긴 PDF · 논문 요약', '학생 · 직장인', ['notebooklm', 'claude', 'chatgpt'], 'PDF를 올리고 무엇이 궁금한지 콕 집어 물으면 훨씬 정확해요.',
  [('3줄 요약', '이 문서를 3줄로 요약하고, 가장 중요한 숫자 3개를 표로 뽑아 줘. 본문 어디에 있는지 쪽수도 적어 줘.'),
   ('쉽게 설명', '이 논문의 핵심 주장을 중학생도 이해하게 설명하고, 한계점 2가지를 알려 줘.')], ['요약에 나온 숫자는 원문과 한 번 맞춰 보세요']),
 ('study-quiz', '시험 공부 · 문제 만들기', '학생', ['notebooklm', 'gemini', 'chatgpt'], '교재나 필기를 주고 문제를 내 달라고 하면 스스로 점검할 수 있어요.',
  [('문제 만들기', '아래 내용으로 객관식 5문제, 서술형 2문제를 만들어 줘. 정답과 해설은 맨 아래에 따로.\n(공부한 내용)'),
   ('오답 설명', '이 문제를 내가 틀렸어. 내 풀이에서 어디가 틀렸는지 단계별로 짚어 줘.\n문제: ...\n내 풀이: ...')], ['과제를 그대로 베껴 내면 표절이 될 수 있어요']),
 ('english', '영어 공부 · 회화 연습', '학생 · 직장인', ['chatgpt', 'gemini', 'claude'], '역할을 정해 주고 대화하면 회화 연습 상대가 돼요. 틀린 문장을 고쳐 달라고 하세요.',
  [('회화 연습', '너는 카페 점원이야. 나는 영어로 주문하는 손님이야. 영어로만 대화하고, 내 문장이 틀리면 대화 끝에 고친 문장을 한국어 설명과 함께 알려 줘.'),
   ('문장 첨삭', '아래 영어 문장을 자연스럽게 고치고, 왜 고쳤는지 한국어로 짧게 설명해 줘.\n(내 영어)')], []),
 ('translate', '번역 자연스럽게 하기', '누구나', ['claude', 'chatgpt', 'gemini'], '누가 읽는 글인지 알려 주면 말투까지 맞춰 번역해 줘요.',
  [('번역', '아래 글을 (언어)로 번역해 줘. 읽는 사람은 (대상)이고, 존댓말 · 격식 수준은 (원하는 정도)로.\n(원문)')], ['계약서 · 법률 문서는 전문가 검토가 필요해요']),
 ('blog', '블로그 글 쓰기', '부업', ['claude', 'chatgpt', 'wrtn'], '주제 · 독자 · 꼭 넣을 내용을 알려 주면 글 뼈대를 잡아 줘요. 내 경험을 넣어야 검색에서 살아남아요.',
  [('글 뼈대', '(주제)로 블로그 글을 쓰려고 해. 검색하는 사람이 궁금해할 질문 5개를 뽑고, 소제목 구성과 각 소제목에 들어갈 내용을 정리해 줘.'),
   ('제목 짓기', '이 글 제목을 사람들이 실제로 검색할 만한 말로 10개 지어 줘. 30자 이내.\n(글 요약)')], ['AI 글을 그대로 복사하면 검색 순위가 떨어질 수 있어요. 내 사진 · 경험을 꼭 넣으세요']),
 ('youtube-script', '유튜브 대본 쓰기', '부업', ['claude', 'chatgpt', 'gemini'], '영상 길이와 첫 10초에 무엇을 보여 줄지 정하면 대본이 살아나요.',
  [('대본', '(주제)로 5분짜리 유튜브 대본을 써 줘. 첫 10초는 결론을 숨기는 질문으로 시작하고, 중간에 숫자 근거 2개, 끝은 댓글 질문으로 마무리.'),
   ('썸네일 문구', '이 영상의 썸네일 문구를 7글자 이내로 10개 만들어 줘.\n(영상 내용)')], ['숫자 · 사실은 원문 출처로 확인 후 쓰기']),
 ('image-make', '그림 · 이미지 만들기', '누구나', ['gemini', 'chatgpt', 'midjourney'], '무엇을 · 어떤 분위기로 · 어떤 구도로 그릴지 순서대로 쓰면 원하는 그림에 가까워져요.',
  [('그림 프롬프트', '밤의 바닷가 마을, 따뜻한 가로등 불빛, 수채화 느낌, 위에서 내려다보는 구도, 사람은 작게 한 명.'),
   ('사진 고치기', '이 사진에서 배경의 전깃줄만 지워 주고 나머지는 그대로 둬.')], ['실존 인물 · 유명 캐릭터 · 로고 그림은 저작권 · 초상권 문제가 생길 수 있어요']),
 ('song', '노래 만들기', '누구나', ['suno', 'chatgpt', 'claude'], '가사는 대화형 AI로 쓰고, 노래는 수노로 만드는 조합이 많이 쓰여요.',
  [('가사 쓰기', '(주제)로 노래 가사를 써 줘. 1절 · 후렴 · 2절 · 후렴 구조, 후렴은 따라 부르기 쉬운 한 줄 반복.'),
   ('수노 스타일', 'k-pop, bright synth, female vocal, 120bpm, catchy chorus')], ['무료로 만든 곡은 상업적으로 쓸 수 없어요(수노 기준)']),
 ('code-beginner', '코딩 처음 배우기', '학생 · 직장인', ['claude', 'chatgpt', 'deepseek'], '만들고 싶은 걸 말하면 코드와 함께 한 줄씩 설명해 달라고 하세요.',
  [('따라 하며 배우기', '파이썬으로 (만들고 싶은 것)을 만들고 싶어. 나는 완전 초보야. 단계를 5개로 나눠서, 단계마다 코드와 설명을 주고 내가 실행해 볼 방법을 알려 줘.'),
   ('오류 해결', '이 오류가 나. 무슨 뜻인지 쉽게 설명하고 고쳐 줘.\n(오류 메시지와 코드)')], ['비밀번호 · API 키는 코드에 넣어서 붙여넣지 마세요']),
 ('travel', '여행 계획 짜기', '누구나', ['gemini', 'chatgpt', 'perplexity'], '날짜 · 인원 · 예산 · 취향을 알려 주면 일정표를 짜 줘요. 영업시간은 꼭 다시 확인하세요.',
  [('일정 짜기', '(도시)로 2박 3일 여행을 가. 어른 2명, 예산 (금액), 맛집과 걷기를 좋아해. 하루씩 시간표로 짜고 이동 시간도 적어 줘.')], ['가게 영업시간 · 가격은 바뀌었을 수 있어요. 지도 앱으로 확인']),
 ('recipe', '냉장고 재료로 요리', '누구나', ['chatgpt', 'gemini', 'claude'], '있는 재료만 말하면 만들 수 있는 요리를 추천해 줘요.',
  [('요리 추천', '냉장고에 (재료 나열)이 있어. 30분 안에 만들 수 있는 저녁 메뉴 3개를 추천하고, 그중 하나의 레시피를 순서대로 알려 줘.')], ['알레르기가 있으면 먼저 말해 주세요']),
 ('news-check', '뉴스 · 정보 사실 확인', '누구나', ['perplexity', 'gemini', 'chatgpt'], '출처를 달아 달라고 하고, 링크를 직접 열어 확인하는 게 핵심이에요.',
  [('사실 확인', '이 이야기가 사실인지 확인해 줘. 근거가 된 기사 · 공식 자료 링크를 3개 달고, 확인 안 되는 부분은 확인 안 된다고 말해 줘.\n(내용)')], ['AI도 틀릴 수 있어요. 공식 출처를 직접 열어 보세요']),
 ('resume', '이력서 · 경력기술서', '취업', ['claude', 'chatgpt', 'copilot'], '한 일을 「무엇을 · 어떻게 · 결과(숫자)」로 바꿔 달라고 하면 이력서가 단단해져요.',
  [('경력 한 줄', '아래 내가 한 일을 이력서 경력 문장으로 바꿔 줘. 「무엇을 · 어떻게 · 결과(숫자)」 형식으로 한 줄씩.\n(한 일 메모)')], ['숫자는 실제 기록과 맞는지 확인']),
 ('interview', '면접 준비', '취업', ['chatgpt', 'claude', 'gemini'], 'AI에게 면접관 역할을 맡기면 예상 질문과 꼬리 질문까지 연습할 수 있어요.',
  [('모의 면접', '너는 (회사/직무) 면접관이야. 나에게 질문을 하나씩 하고, 내 답을 들은 뒤 꼬리 질문을 해 줘. 5문제가 끝나면 잘한 점과 고칠 점을 정리해 줘.')], []),
 ('contract-read', '계약서 · 약관 쉽게 읽기', '누구나', ['claude', 'chatgpt', 'notebooklm'], '어려운 문장을 쉬운 말로 풀고, 나에게 불리할 수 있는 조항을 짚어 달라고 하세요.',
  [('쉽게 풀기', '아래 계약서 조항을 쉬운 말로 풀어 주고, 내가 손해 볼 수 있는 부분을 표시해 줘. 확실하지 않은 건 전문가에게 물어보라고 알려 줘.\n(조항)')], ['AI는 법률 자문이 아니에요. 큰 계약은 전문가 확인']),
 ('shopping', '물건 비교해서 사기', '누구나', ['perplexity', 'gemini', 'chatgpt'], '예산과 꼭 필요한 기능을 정해 주면 후보를 표로 비교해 줘요.',
  [('비교표', '(물건)을 사려고 해. 예산 (금액), 꼭 필요한 건 (조건). 후보 3개를 가격 · 장점 · 단점 표로 비교하고, 가격은 확인한 날짜와 출처를 적어 줘.')], ['가격 · 재고는 쇼핑몰에서 다시 확인']),
 ('kids-homework', '아이 숙제 도와주기', '부모', ['gemini', 'chatgpt', 'claude'], '답을 바로 주지 말고 힌트부터 달라고 하면 아이 공부가 돼요.',
  [('힌트 먼저', '초등학교 4학년 수학 문제야. 답은 바로 말하지 말고, 아이가 스스로 풀 수 있게 힌트를 3단계로 줘.\n(문제)')], ['아이 이름 · 학교 등 개인정보는 넣지 마세요']),
 ('sns-post', 'SNS 홍보 글 쓰기', '부업 · 사장님', ['chatgpt', 'claude', 'wrtn'], '가게 · 상품 특징과 이벤트를 주면 플랫폼별 길이에 맞춰 써 줘요.',
  [('인스타 글', '(가게/상품) 홍보 글을 인스타그램용으로 써 줘. 첫 줄에 눈길 끄는 문장, 본문 5줄, 해시태그 10개. 과장 표현은 빼 줘.')], ['효능 · 효과를 과장하면 광고 규정에 걸릴 수 있어요']),
 ('customer-reply', '리뷰 · 문의 답글', '사장님', ['chatgpt', 'claude', 'wrtn'], '화난 손님 리뷰도 사과 · 해결책 · 감사 순서로 정중하게 답할 수 있어요.',
  [('리뷰 답글', '아래 손님 리뷰에 사장님 답글을 써 줘. 변명 없이 사과하고, 고칠 점과 다음 방문 혜택을 짧게.\n(리뷰)')], []),
 ('data-chart', '데이터 정리 · 그래프', '직장인', ['chatgpt', 'claude', 'gemini'], '엑셀 · CSV 파일을 올리고 무엇을 보고 싶은지 말하면 표와 그래프로 정리해 줘요.',
  [('분석', '이 파일에서 월별 매출 추이를 그래프로 그리고, 가장 많이 오른 달과 떨어진 달의 이유를 데이터에서 찾아 3줄로 정리해 줘.')], ['회사 데이터는 규정 확인 후 · 개인정보는 지우고']),
 ('health-info', '건강 정보 찾기 (주의해서)', '누구나', ['perplexity', 'gemini', 'chatgpt'], '증상을 정리하고 병원에서 물어볼 질문을 만드는 데 쓰세요. 진단은 의사가 해요.',
  [('진료 준비', '나는 (증상)이 (기간)째 있어. 병원에 가서 의사에게 설명할 내용을 정리하고, 물어볼 질문 5개를 만들어 줘.')], ['AI는 진단 · 처방을 대신할 수 없어요. 급하면 바로 병원 · 119']),
 ('money-plan', '가계부 · 예산 짜기', '누구나', ['chatgpt', 'gemini', 'claude'], '한 달 수입과 지출 항목을 주면 예산표와 줄일 곳을 제안해 줘요.',
  [('예산표', '한 달 수입 (금액), 고정 지출은 (항목과 금액)이야. 저축 (금액)을 목표로 생활비 예산표를 만들고, 줄일 수 있는 항목 3개를 제안해 줘.')], ['투자 판단은 스스로 · 전문가와. AI는 재무 상담사가 아니에요']),
 ('naming', '이름 · 상호 짓기', '사장님 · 부업', ['claude', 'chatgpt', 'gemini'], '분위기 · 글자 수 · 피하고 싶은 느낌을 주면 후보를 많이 뽑아 줘요.',
  [('이름 후보', '(업종) 가게 이름 후보 20개를 지어 줘. 2~4글자, 부르기 쉽고, (분위기) 느낌. 이미 유명한 브랜드와 겹치지 않게.')], ['상표 등록 여부는 특허청(키프리스)에서 확인']),
 ('study-plan', '공부 계획표 짜기', '학생 · 수험생', ['chatgpt', 'gemini', 'claude'], '시험 날짜 · 과목 · 하루 공부 시간을 주면 주간 계획표를 짜 줘요.',
  [('계획표', '(시험) D-30이야. 과목은 (과목), 하루 공부 가능 시간은 (시간). 주차별 목표와 하루 시간표를 표로 짜고, 복습 날도 넣어 줘.')], []),
 ('presentation-voice', '말하기 · 발표 연습', '누구나', ['chatgpt', 'gemini', 'copilot'], '음성 대화 기능으로 발표를 들려주고 피드백을 받으면 혼자서도 연습돼요.',
  [('발표 피드백', '지금부터 내가 발표를 할게. 다 들은 뒤 말이 빨랐던 부분, 군말(음 · 어), 핵심이 흐려진 부분을 짚어 주고 더 짧게 말하는 법을 알려 줘.')], []),
 ('card-news', '카드뉴스 만들기', '사장님 · 부업', ['chatgpt', 'gemini', 'wrtn'], 'AI에게 장별 문구를 먼저 받고, 미리캔버스·캔바 같은 디자인 도구에 붙여 넣으면 30분 안에 카드뉴스가 나와요.',
  [('장별 문구', '(주제)로 인스타그램 카드뉴스 6장 문구를 써 줘. 1장은 눈길 끄는 제목 한 줄, 2~5장은 장마다 제목 1줄+설명 2줄, 6장은 행동 유도 한 줄. 20대가 읽기 쉬운 말투로.'),
   ('제목 후보', '(주제) 카드뉴스 첫 장 제목을 10개 써 줘. 15자 이내, 숫자나 질문형을 섞어서.'),
   ('해시태그', '(주제)에 맞는 인스타그램 해시태그 15개. 많이 쓰는 것 7개, 작은 것 8개로 나눠 줘.')],
  ['남의 사진·글꼴은 상업 이용 가능한지 확인하세요.', '효능·가격 같은 사실은 AI 문구를 그대로 쓰지 말고 확인하세요.']),
 ('thumbnail', '유튜브 썸네일 만들기', '부업', ['chatgpt', 'gemini', 'midjourney'], '썸네일 문구는 AI에게 여러 개 받아 고르고, 배경 그림은 이미지 AI로 만든 뒤 글자는 디자인 도구에서 올리는 게 깔끔해요.',
  [('썸네일 문구', '영상 제목: (제목). 썸네일에 크게 넣을 문구를 10개 써 줘. 8자 이내, 궁금하게 만드는 말로.'),
   ('배경 그림', '유튜브 썸네일 배경 그림: (영상 주제)를 떠올리게 하는 장면, 오른쪽은 비워 두고 글자 넣을 자리, 밝고 대비가 강한 색, 16:9'),
   ('클릭률 점검', '썸네일 문구 3개를 줄게. 휴대폰 작은 화면에서 잘 읽히는지, 영상 내용과 맞는지 기준으로 순위를 매기고 이유를 한 줄씩: (문구 3개)')],
  ['실존 인물 얼굴·다른 채널 썸네일을 그대로 흉내 내지 마세요.', '내용과 다른 낚시 문구는 시청 지속 시간을 떨어뜨려요.']),
 ('report-write', '보고서 초안 쓰기', '직장인', ['claude', 'chatgpt', 'gemini'], '자료와 목적을 같이 주면 AI가 목차와 초안을 잡아 줘요. 숫자는 내가 넣고, 문장 다듬기를 맡기세요.',
  [('목차 잡기', '(보고 대상)에게 올릴 (주제) 보고서의 목차를 짜 줘. 1쪽 요약 → 현황 → 문제 → 대안 비교 → 제안 순서로, 각 항목에 들어갈 내용을 한 줄씩.'),
   ('1쪽 요약', '아래 내용을 바쁜 임원이 1분 안에 읽을 수 있게 결론부터 5줄로 요약해 줘. 숫자는 그대로 두고: (내용)'),
   ('문장 다듬기', '아래 보고서 문장을 짧고 단정한 보고서체(~함, ~임)로 바꿔 줘. 뜻은 바꾸지 말고: (문장)')],
  ['회사 기밀·고객 정보는 회사가 허락한 AI에만 넣으세요.', '숫자·날짜는 반드시 원자료와 맞춰 보세요.']),
 ('detail-page', '상세페이지 글 쓰기', '사장님', ['chatgpt', 'claude', 'wrtn'], '상품 특징을 적어 주면 손님 눈높이의 상세페이지 문구와 자주 묻는 질문까지 만들어 줘요.',
  [('상세 문구', '(상품명) 상세페이지 문구를 써 줘. 특징: (특징 3~5개). 구성: 한 줄 카피 → 이런 분께 추천 3줄 → 특징별 설명 → 사용법 → 자주 묻는 질문 5개.'),
   ('후킹 문구', '(상품) 상세페이지 맨 위에 넣을 한 줄 카피 10개. 과장 없이, 30대 직장인이 공감할 말로.'),
   ('리뷰 요약', '아래 손님 리뷰들을 좋은 점 3개, 아쉬운 점 2개로 묶어 정리해 줘: (리뷰)')],
  ['효능·인증·최저가 같은 표현은 광고 규정을 지켜야 해요.', '리뷰를 지어내면 안 돼요.']),
 ('notice-message', '단톡방 공지·안내문 쓰기', '누구나', ['chatgpt', 'claude', 'wrtn'], '날짜·장소·준비물만 알려 주면 읽기 쉬운 공지를 만들어 줘요.',
  [('모임 공지', '단톡방 공지를 써 줘. 모임: (모임 이름), 날짜: (날짜), 장소: (장소), 회비: (금액), 준비물: (준비물). 이모지 조금, 5줄 이내, 참석 여부 답장 부탁 한 줄 포함.'),
   ('정중한 안내', '아파트 주민들에게 (공사·주차 등) 안내문을 정중하게 써 줘. 언제·무엇을·왜·문의처 순서로.'),
   ('부드럽게 고치기', '아래 메시지가 딱딱하거나 기분 나쁘게 들리지 않게 부드럽게 고쳐 줘. 뜻은 그대로: (메시지)')], []),
 ('wedding-speech', '축사·건배사 쓰기', '누구나', ['chatgpt', 'claude', 'gemini'], '주인공과의 추억 몇 가지만 알려 주면 1~2분짜리 축사나 짧은 건배사를 만들어 줘요.',
  [('결혼식 축사', '친구 결혼식 축사를 1분 30초 분량으로 써 줘. 신랑/신부: (이름), 나와의 관계: (관계), 기억나는 일: (일화 2개). 웃음 한 번, 마지막은 따뜻하게.'),
   ('건배사', '(모임 종류) 회식 건배사 5개. 선창-후창 형식, 짧고 재치 있게.'),
   ('말로 다듬기', '아래 축사를 소리 내어 읽기 편하게 문장을 짧게 끊고, 쉬어 갈 곳에 / 표시를 넣어 줘: (원고)')], []),
 ('job-match', '채용 공고 맞춤 지원', '취업', ['chatgpt', 'claude', 'gemini'], '채용 공고와 내 경험을 같이 넣으면 공고가 원하는 것과 내 강점을 짝지어 줘요.',
  [('공고 분석', '아래 채용 공고에서 회사가 가장 원하는 역량 5개를 뽑고, 공고에 숨은 키워드도 정리해 줘: (공고)'),
   ('경험 짝짓기', '공고 역량: (역량 5개). 내 경험: (경험 목록). 역량마다 어떤 경험을 내세우면 좋을지 짝지어 주고, 부족한 건 솔직하게 알려 줘.'),
   ('예상 질문', '이 공고와 내 이력서로 면접에서 나올 질문 10개와 답변 방향을 한 줄씩: (공고 요약) / (이력 요약)')],
  ['없는 경험을 지어내면 면접에서 바로 드러나요.']),
 ('paper-find', '논문·자료 찾기', '학생', ['perplexity', 'notebooklm', 'chatgpt'], '찾기는 출처를 달아 주는 AI 검색으로, 읽기·정리는 자료를 올려서 하는 AI로 나눠 쓰면 정확해요.',
  [('자료 찾기', '(주제)에 대한 최근 5년 연구를 찾아 줘. 저자·연도·핵심 결과를 표로, 출처 링크 포함.'),
   ('검색어 만들기', '(주제)를 학술 검색에서 찾을 때 쓸 한국어·영어 검색어 조합 10개를 만들어 줘.'),
   ('논문 정리', '(논문을 올린 뒤) 연구 질문, 방법, 결과, 한계를 각각 3줄로 정리하고 내 과제 주제 (주제)와 어떻게 연결되는지 알려 줘.')],
  ['AI가 만든 참고문헌은 실제로 있는지 꼭 원문을 열어 확인하세요.', '학교의 AI 사용 규칙을 지키세요.']),
 ('lecture-notes', '강의 녹음 정리', '학생', ['notebooklm', 'claude', 'gemini'], '녹음을 받아쓴 글이나 강의 자료를 올리면 노트·요약·예상 문제로 바꿔 줘요.',
  [('강의 노트', '아래 강의 받아쓰기를 소제목·핵심 개념·예시로 나눠 공부 노트로 만들어 줘. 교수님이 강조한 부분은 ⭐ 표시: (받아쓰기)'),
   ('빈칸 문제', '이 강의 노트로 빈칸 채우기 문제 10개와 정답을 만들어 줘.'),
   ('한 장 요약', '이 강의 내용을 시험 전날 볼 한 장 요약으로: 꼭 외울 것 5개, 헷갈리는 것 3개.')],
  ['강의 녹음은 교수님 허락을 받고 하세요.']),
 ('excel-macro', '엑셀 반복 작업 자동화', '직장인', ['chatgpt', 'claude', 'copilot'], '매일 하는 엑셀 작업을 말로 설명하면 매크로(VBA)나 함수 조합을 만들어 줘요. 먼저 복사본에서 시험하세요.',
  [('매크로 만들기', '엑셀에서 매일 하는 일: (예: 시트1의 A~F열을 날짜별로 정렬하고, 금액 합계 행을 추가하고, 새 시트로 복사). 이걸 한 번에 하는 VBA 매크로를 만들고 넣는 방법을 단계별로 알려 줘.'),
   ('함수로 해결', '이 작업을 매크로 없이 함수(FILTER, XLOOKUP 등)로 할 수 있으면 그 방법을 알려 줘: (작업)'),
   ('오류 고치기', '이 매크로를 돌리면 (오류 메시지)가 떠. 원인과 고친 코드를 알려 줘: (코드)')],
  ['원본 파일은 꼭 백업한 뒤 매크로를 돌리세요.', '모르는 사람이 준 매크로 파일은 열지 마세요.']),
 ('parent-letter', '가정통신문·안내문 쓰기', '선생님', ['chatgpt', 'claude', 'wrtn'], '행사 정보만 주면 학부모가 읽기 쉬운 가정통신문 초안을 만들어 줘요.',
  [('가정통신문', '가정통신문을 써 줘. 행사: (행사), 날짜: (날짜), 준비물: (준비물), 회신: (회신 방법). 인사말 → 안내 → 협조 부탁 → 맺음말, 정중하고 쉬운 말로.'),
   ('알림장 요약', '아래 가정통신문을 학부모 단톡방용 5줄 요약으로 바꿔 줘: (내용)'),
   ('다국어 안내', '이 안내문을 다문화 가정 학부모를 위해 쉬운 한국어로 다시 쓰고, (언어) 번역도 붙여 줘: (내용)')],
  ['학생 이름·개인정보는 AI에 넣지 마세요.']),
 ('gift-pick', '선물 고르기', '누구나', ['chatgpt', 'perplexity', 'gemini'], '받는 사람 정보와 예산을 주면 후보를 좁혀 줘요. 가격·재고는 쇼핑몰에서 직접 확인하세요.',
  [('선물 후보', '(관계, 나이, 성별, 취미)에게 줄 (예산)원 이하 선물 10개를 추천해 줘. 실용적인 것 5개, 기억에 남는 것 5개로 나누고 이유 한 줄씩.'),
   ('카드 문구', '(받는 사람)에게 줄 선물 카드 문구 5개. 짧고 따뜻하게, 하나는 재치 있게.'),
   ('비교', '선물 후보 (A, B, C)를 가격대·실용성·받는 사람 취향 기준으로 표로 비교해 줘.')], []),
 ('moving', '이사 준비 체크리스트', '누구나', ['chatgpt', 'claude', 'gemini'], '이사 날짜와 상황을 주면 주별 할 일 목록을 만들어 줘요.',
  [('체크리스트', '(날짜)에 (지역)으로 이사해. (가족 수, 집 크기). 4주 전부터 당일까지 주별 할 일 체크리스트를 만들어 줘. 전입신고·인터넷 이전·관리비 정산 같은 행정 일도 포함.'),
   ('짐 정리', '방별로 버릴 것·팔 것·가져갈 것을 나누는 기준과 순서를 알려 줘.'),
   ('견적 비교', '이사 업체 견적 3개를 줄게. 포함 항목과 빠진 항목을 표로 비교하고 더 물어볼 질문을 알려 줘: (견적 내용)')],
  ['전입신고 기한 같은 행정 규정은 정부 누리집(정부24)에서 확인하세요.']),
 ('shorts-script', '쇼츠·릴스 대본 쓰기', '부업', ['chatgpt', 'claude', 'gemini'], '첫 3초 훅 → 내용 → 마무리 순서로 대본을 받고, 자막용으로 짧게 끊어 달라고 하면 편집이 쉬워요.',
  [('쇼츠 대본', '(주제)로 40초 쇼츠 대본을 써 줘. 첫 3초 훅 한 줄, 본문 3포인트, 마지막 한 줄은 댓글 유도. 문장은 자막으로 쓰기 좋게 짧게.'),
   ('훅 10개', '(주제) 쇼츠 첫 문장 후보 10개. 질문형·숫자형·반전형 섞어서.'),
   ('시리즈 기획', '(주제)로 쇼츠 10편 시리즈 제목과 각 편 핵심 한 줄을 짜 줘.')],
  ['남의 영상·음악을 그대로 쓰면 수익 창출이 막힐 수 있어요.']),
 ('customer-cs', '고객 문의 자동 답변 만들기', '사장님', ['chatgpt', 'claude', 'wrtn'], '자주 오는 문의를 모아 답변 틀을 만들어 두면 매번 새로 쓸 필요가 없어요.',
  [('FAQ 만들기', '우리 가게(업종: (업종))에 자주 오는 문의를 줄게. 질문별 답변 틀을 정중하고 짧게 만들어 줘: (문의 목록)'),
   ('화난 손님 답장', '아래 불만 문의에 사과 → 원인 설명 → 해결 방법 → 재발 방지 순서로 답장을 써 줘. 변명처럼 들리지 않게: (문의)'),
   ('톡 상담 말투', '이 답변들을 카카오톡 상담에 맞게 더 짧고 친근하게 바꿔 줘: (답변)')],
  ['환불·보상 약속은 실제 정책과 맞는지 확인하고 보내세요.']),
 ('mindmap-idea', '아이디어 마인드맵으로 정리하기', '직장인', ['chatgpt', 'claude', 'gemini'], '주제 하나만 던지면 가지를 쳐서 펼쳐 줘요. 결과를 마인드맵 앱에 붙여 넣으면 바로 그림이 돼요.',
  [('가지 펼치기', '(주제)를 마인드맵으로 정리해 줘. 큰 가지 5개, 가지마다 작은 가지 3개씩, 들여쓰기 목록으로 써 줘.'),
   ('빠진 것 찾기', '아래 내 마인드맵에서 빠진 관점 3가지와 겹치는 가지를 알려 줘.\n(내 목록 붙여넣기)')], ['회사 기밀 기획은 회사가 허락한 AI에만 넣으세요']),
 ('math-solve', '수학 풀이 이해하기', '학생·학부모', ['chatgpt', 'gemini', 'deepseek'], '문제 사진을 올리고 「답 말고 풀이 순서를 힌트부터」라고 하면 스스로 푸는 연습이 돼요.',
  [('힌트부터', '(문제 사진 올리고) 답은 아직 말하지 말고, 첫 단계 힌트만 줘. 내가 막히면 다음 힌트를 줘.'),
   ('틀린 곳 찾기', '(내 풀이 사진 올리고) 어디서부터 틀렸는지 찾아서 그 줄만 다시 설명해 줘.')], ['AI 풀이도 틀릴 수 있어요. 답지나 선생님과 꼭 맞춰 보세요', '숙제를 그대로 베끼면 실력이 안 늘어요']),
 ('cs-reply', '고객 문의 답변 쓰기', '자영업자·상담원', ['chatgpt', 'claude', 'wrtn'], '문의 내용과 우리 규정을 같이 주면 친절하고 정확한 답변 초안을 써 줘요.',
  [('답변 초안', '고객 문의: (문의 내용)\n우리 규정: (환불·교환 규정)\n이 규정대로, 사과는 한 번만 하고 해결 방법이 먼저 보이게 답변을 써 줘.'),
   ('화난 고객', '아래 항의 글에 감정은 달래되 약속할 수 없는 건 약속하지 않는 답장을 써 줘.\n(항의 글)')], ['환불·보상처럼 돈이 걸린 답은 사람이 확인하고 보내세요', '고객 이름·연락처는 지우고 넣으세요']),
 ('seo-blog', '검색 잘 되는 블로그 글 구성', '블로거', ['chatgpt', 'claude', 'perplexity'], '사람들이 실제로 검색할 말을 제목·소제목에 넣으면 검색에 잘 걸려요. AI에게 구성부터 맡겨 보세요.',
  [('제목·소제목', '(주제)로 블로그 글을 써. 사람들이 검색창에 칠 만한 표현 10개를 먼저 뽑고, 그걸 넣은 제목 5개와 소제목 6개를 제안해 줘.'),
   ('빠진 내용', '(내 글 붙여넣기) 이 글을 읽은 사람이 더 궁금해할 질문 5개를 뽑고, 글에 추가할 문단을 짧게 써 줘.')], ['AI 글을 그대로 올리지 말고 내 경험·사진을 꼭 넣으세요', '숫자·가격은 출처를 확인하세요']),
 ('teacher-worksheet', '수업 학습지 만들기', '선생님·강사', ['chatgpt', 'gemini', 'claude'], '학년·단원·수준을 알려 주면 문제와 정답·해설까지 한 번에 만들어 줘요.',
  [('학습지', '(학년) (과목) (단원) 학습지를 만들어 줘. 쉬움 4문제, 보통 4문제, 어려움 2문제. 마지막에 정답과 짧은 해설을 따로 붙여 줘.'),
   ('수준별 바꾸기', '아래 지문을 초등 4학년이 읽을 수 있게 쉬운 말로 바꾸고, 내용 확인 문제 3개를 만들어 줘.\n(지문)')], ['AI가 만든 정답은 꼭 직접 풀어 확인하세요', '학생 이름·성적은 넣지 마세요']),
 ('flashcard-make', '암기 카드 만들기', '학생', ['notebooklm', 'chatgpt', 'gemini'], '교과서·필기를 넣고 「앞면 질문, 뒷면 답」 형식으로 달라고 하면 암기 앱에 바로 옮길 수 있어요.',
  [('카드 만들기', '(필기·교과서 내용 붙여넣기) 시험에 나올 만한 개념 20개를 「질문 | 답」 형식 한 줄씩으로 만들어 줘. 답은 15자 안으로.'),
   ('헷갈리는 것만', '아래 단어들 중 서로 헷갈리기 쉬운 짝을 찾아 차이를 한 줄씩 정리해 줘.\n(단어 목록)')], ['카드 내용이 교과서와 맞는지 한 번 훑어보세요']),
 ('job-posting', '채용 공고 쓰기', '사장님·인사 담당', ['chatgpt', 'claude', 'copilot'], '하는 일·조건만 적어 주면 지원자가 궁금해할 내용까지 정리한 공고를 써 줘요.',
  [('공고 초안', '(업종) (직무) 채용 공고를 써 줘. 하는 일: (내용) / 근무 시간·급여: (조건). 지원자가 궁금해할 질문 3개에 미리 답하는 칸도 넣어 줘.'),
   ('차별 표현 점검', '아래 채용 공고에 나이·성별 등 차별로 보일 수 있는 표현이 있는지 찾아서 고쳐 줘.\n(공고)')], ['급여·근무 조건은 최저임금 등 법 기준을 직접 확인하세요']),
 ('podcast-plan', '팟캐스트 구성·대본 짜기', '크리에이터', ['chatgpt', 'claude', 'notebooklm'], '주제와 길이를 주면 코너 구성과 대본, 제목까지 만들어 줘요. 노트북LM은 내 자료로 대화형 오디오도 만들어요.',
  [('구성표', '(주제)로 20분짜리 팟캐스트 1회 구성을 짜 줘. 오프닝·코너 3개·마무리, 코너마다 시간과 핵심 질문을 표로.'),
   ('제목·설명', '아래 대본 요약으로 클릭하고 싶은 에피소드 제목 5개와 설명란 3줄을 써 줘.\n(대본 요약)')], ['게스트 녹음은 미리 동의를 받으세요']),
 ('photo-restore', '옛날 사진 복원하기', '누구나', ['gemini', 'chatgpt', 'copilot'], '흐리거나 찢어진 옛날 사진을 올리고 「복원해 줘」라고 하면 선명하게 다듬어 줘요. 얼굴이 바뀌지 않게 조건을 꼭 붙이세요.',
  [('복원', '(사진 올리고) 이 옛날 사진을 복원해 줘. 긁힌 자국과 얼룩만 지우고, 얼굴 생김새와 옷은 바꾸지 마. 흑백은 그대로 둬.'),
   ('색 입히기', '(흑백 사진 올리고) 자연스러운 색을 입혀 줘. 1970년대 한국 사진 느낌으로, 과하지 않게.')], ['복원된 얼굴은 원본과 조금 다를 수 있어요. 기록용 원본은 따로 보관하세요', '다른 사람이 나온 사진은 공유 전에 동의를 받으세요']),
 ('youtube-summary', '유튜브 영상 요약하기', '누구나', ['gemini', 'notebooklm', 'wrtn'], '긴 영상 주소를 넣으면 핵심만 정리해 줘요. 제미나이는 유튜브 주소를 바로 읽을 수 있어요.',
  [('핵심 요약', '(유튜브 주소) 이 영상 핵심 내용을 5줄로 요약하고, 중요한 장면의 시간도 같이 적어 줘.'),
   ('실천 목록', '(유튜브 주소) 이 강의에서 내가 바로 해 볼 수 있는 행동만 체크리스트로 뽑아 줘.')], ['자막이 없는 영상은 요약이 부정확할 수 있어요', '요약만 보고 판단하지 말고 중요한 부분은 영상으로 확인하세요']),
 ('pdf-translate', 'PDF 문서 번역하기', '직장인·학생', ['chatgpt', 'gemini', 'claude'], 'PDF를 올리고 용도(공부·업무)와 말투를 알려 주면 표·목차를 살려 번역해 줘요.',
  [('번역', '(PDF 올리고) 이 문서를 한국어로 번역해 줘. 전문 용어는 처음 한 번만 (영어) 괄호로 같이 적고, 표는 표로 유지해 줘.'),
   ('요약 번역', '(PDF) 전체 번역 말고, 장마다 핵심 3줄씩 한국어로 정리해 줘.')], ['계약서·공문은 기계 번역만 믿지 말고 전문가 확인', '회사 기밀 문서는 회사가 허락한 AI에만']),
 ('logo-make', '로고 만들기', '사장님·창업', ['chatgpt', 'gemini', 'midjourney'], '가게 이름·업종·느낌을 알려 주면 로고 시안을 여러 개 만들어 줘요. 마음에 드는 걸 골라 디자이너나 디자인 도구로 다듬으세요.',
  [('시안 만들기', '「(가게 이름)」 로고 시안 4개를 만들어 줘. 업종은 (업종), 느낌은 (따뜻한/깔끔한), 색은 2가지 이하, 흰 배경.'),
   ('이름 짓기부터', '(업종) 가게 이름 후보 10개를 짓고, 각각 어울리는 로고 아이디어를 한 줄씩 써 줘.')], ['상표 등록 전에 비슷한 상표가 있는지 특허정보검색(KIPRIS)에서 확인하세요', 'AI 이미지의 상업 이용 조건은 서비스 약관을 확인하세요']),
 ('hard-message', '말하기 어려운 메시지 쓰기', '누구나', ['claude', 'chatgpt', 'wrtn'], '거절·사과·부탁처럼 말 꺼내기 어려운 메시지를 상황에 맞는 말투로 다듬어 줘요.',
  [('거절', '(상황)을 정중하게 거절하는 메시지를 써 줘. 관계는 유지하고 싶고, 핑계는 짧게. 카톡용으로 3문장 안.'),
   ('사과', '(내 실수)에 대해 사과하는 메시지를 써 줘. 변명 없이, 앞으로 어떻게 할지 한 줄 포함.')], ['AI 문장을 그대로 보내지 말고 내 말투로 한 번 고치세요']),
 ('proposal', '기획서·제안서 쓰기', '직장인', ['claude', 'chatgpt', 'copilot'], '목적·대상·예산을 알려 주면 목차와 문단 초안을 짜 줘요. 숫자는 꼭 내가 채우세요.',
  [('목차', '(주제) 기획서 목차를 짜 줘. 읽는 사람은 (대상), 목적은 (목적). 장마다 넣을 내용 2줄씩.'),
   ('설득 포인트', '아래 기획서 초안을 결재자 입장에서 읽고, 반대할 만한 이유 3개와 미리 넣을 답을 써 줘.\n(초안)')], ['예산·일정 숫자는 AI가 지어낼 수 있어요. 직접 확인한 숫자만 넣으세요']),
 ('gov-support', '정부 지원사업 신청서 쓰기', '창업·사장님', ['claude', 'chatgpt', 'perplexity'], '공고문과 내 사업 내용을 같이 주면 평가 항목에 맞춰 사업계획서 문단을 정리해 줘요.',
  [('항목 맞추기', '(공고문의 평가 항목 붙여넣기) 이 평가 항목별로 내 사업(아래)을 어떻게 써야 점수를 받을지 항목마다 3줄씩 정리해 줘.\n(내 사업 설명)'),
   ('문장 다듬기', '아래 사업계획서 문단을 심사위원이 빨리 읽게 짧고 구체적으로 고쳐 줘. 숫자는 그대로 둬.\n(문단)')], ['공고문·지원 자격은 기업마당·K-스타트업 등 공식 공고 원문으로 확인하세요', '사실이 아닌 실적을 쓰면 선정 취소될 수 있어요']),
 ('kids-story', '아이 동화 만들기', '학부모', ['chatgpt', 'claude', 'gemini'], '아이 이름·좋아하는 것·전하고 싶은 교훈을 넣으면 세상에 하나뿐인 동화를 만들어 줘요.',
  [('동화', '5살 아이에게 읽어 줄 동화를 써 줘. 주인공은 (이름), 좋아하는 건 (공룡), 교훈은 「양치질 잘하기」. 5분 분량, 쉬운 말로.'),
   ('그림책', '위 동화를 8장짜리 그림책으로 나눠서, 장마다 문장 2줄과 그림 설명을 써 줘.')], ['아이 실명·사진을 공개 서비스에 올릴 때는 개인정보에 주의하세요']),
 ('instagram-caption', '인스타 글·해시태그 쓰기', '사장님·크리에이터', ['chatgpt', 'gemini', 'wrtn'], '사진 설명과 말투만 주면 캡션과 해시태그를 여러 버전으로 써 줘요.',
  [('캡션', '(사진 설명) 인스타 캡션을 3가지 말투(친근·감성·정보)로 써 줘. 각각 3줄 이내, 마지막에 질문 한 줄.'),
   ('해시태그', '(업종·지역) 가게 인스타에 쓸 해시태그 20개를 큰 것·중간·작은 것으로 나눠 줘.')], ['남의 사진·음악을 허락 없이 쓰지 마세요']),
 ('menu-description', '메뉴판·가게 소개 문구 쓰기', '사장님', ['chatgpt', 'claude', 'wrtn'], '메뉴 재료와 특징을 적어 주면 먹고 싶어지는 짧은 설명을 써 줘요.',
  [('메뉴 설명', '아래 메뉴마다 15자 이내 한 줄 설명을 써 줘. 재료·맛이 떠오르게.\n(메뉴 목록)'),
   ('가게 소개', '(가게 특징 3가지) 네이버 플레이스 소개 글을 300자로 써 줘. 과장 없이 따뜻하게.')], ['알레르기 성분·원산지 표시는 법 기준대로 직접 확인하세요']),
 ('english-email', '영어 메일 쓰기', '직장인', ['chatgpt', 'claude', 'copilot'], '한국어로 하고 싶은 말을 쓰면 상황에 맞는 영어 메일로 바꿔 줘요.',
  [('메일 쓰기', '아래 내용을 해외 거래처에 보내는 정중한 영어 메일로 써 줘. 제목도 3개 제안해 줘.\n(한국어로 할 말)'),
   ('답장 이해', '(받은 영어 메일) 이 메일의 요점과 내가 답해야 할 것을 한국어로 정리하고, 답장 초안도 써 줘.')], ['숫자·날짜·이름은 보내기 전에 원문과 대조하세요']),
 ('certificate-study', '자격증 공부 계획 세우기', '학생·직장인', ['chatgpt', 'notebooklm', 'gemini'], '시험 날짜와 하루 공부 시간을 알려 주면 남은 기간에 맞춘 계획표와 복습 문제를 만들어 줘요.',
  [('계획표', '(자격증 이름) 시험이 (날짜)야. 평일 1시간, 주말 3시간 공부할 수 있어. 주차별 공부 계획표를 표로 짜 줘.'),
   ('기출 정리', '(내 필기·기출 자료 붙여넣기) 자주 나오는 개념 10개와 헷갈리는 짝을 정리해 줘.')], ['시험 일정·출제 기준은 한국산업인력공단(큐넷) 등 공식 공지로 확인하세요']),
 ('resignation', '퇴사 인사·사직서 쓰기', '직장인', ['claude', 'chatgpt', 'copilot'], '퇴사 이유를 어디까지 밝힐지 정해 주면 깔끔한 사직서와 인사 메시지를 써 줘요.',
  [('사직서', '사직서를 써 줘. 퇴사 예정일 (날짜), 사유는 「개인 사정」으로 짧게. 인수인계 협조 문장 포함.'),
   ('인사 메시지', '팀원들에게 보낼 퇴사 인사 메시지를 써 줘. 감사한 일 2가지를 넣고, 연락처 공유 한 줄.')], ['회사 규정(사직 통보 기간 등)은 취업규칙을 확인하세요']),
 ('meeting-agenda', '회의 안건 짜기', '직장인', ['chatgpt', 'claude', 'copilot'], '회의 목적과 시간만 알려 주면 시간 배분된 안건표를 만들어 줘요.',
  [('안건표', '(목적)으로 30분 회의를 해. 참석자는 (5명). 안건 4개를 시간 배분과 함께 표로, 결정해야 할 질문도 하나씩 적어 줘.'),
   ('사전 공지', '위 안건으로 참석자에게 보낼 회의 공지 메시지를 써 줘. 미리 볼 자료 안내 포함.')], []),
 ('sql-query', 'SQL 쿼리 짜기', '직장인·개발자', ['chatgpt', 'claude', 'deepseek'], '표 구조와 알고 싶은 것을 말하면 SQL을 짜 주고 설명해 줘요.',
  [('쿼리 만들기', '테이블: orders(id, user_id, amount, created_at), users(id, name, city). 지난달 도시별 매출 합계와 주문 수를 구하는 SQL을 써 주고 한 줄씩 설명해 줘.'),
   ('오류 고치기', '이 SQL이 오류가 나. 이유와 고친 쿼리를 알려 줘.\n(쿼리와 오류 메시지)')], ['실제 운영 DB에서는 SELECT로 먼저 확인하고, 수정·삭제 쿼리는 백업 후 실행하세요']),
 ('event-plan', '행사·모임 기획하기', '누구나', ['chatgpt', 'gemini', 'claude'], '인원·예산·날짜를 알려 주면 진행 순서, 준비물, 할 일 일정을 짜 줘요.',
  [('진행표', '(행사: 돌잔치/워크숍) 인원 (30명), 예산 (100만 원), 시간 (2시간). 진행 순서표와 준비물 체크리스트를 만들어 줘.'),
   ('할 일 일정', '행사 날짜가 (날짜)야. 지금부터 주차별로 할 일을 나눠 줘.')], ['장소·업체 가격은 직접 확인하세요']),
 ('novel-idea', '소설·웹소설 아이디어 짜기', '작가 지망생', ['claude', 'chatgpt', 'grok'], '장르와 좋아하는 설정을 주면 줄거리·인물·회차 구성을 같이 짜 줘요. 문장은 내가 쓰는 게 실력이 늘어요.',
  [('줄거리', '(장르) 웹소설 아이디어 5개를 로그라인 한 줄씩 줘. 그중 가장 독특한 걸로 주인공·악역·1~10화 줄거리를 짜 줘.'),
   ('막힐 때', '(지금까지 줄거리) 다음 화에 넣을 반전 아이디어 3개를 줘. 앞 설정과 모순 없게.')], ['다른 작품을 그대로 베끼는 설정은 피하세요', '공모전마다 AI 사용 규정이 달라요']),
 ('profile-photo', '프로필 사진 만들기', '누구나', ['gemini', 'chatgpt', 'canva'], '내 사진 한두 장을 올리고 원하는 분위기를 말하면 증명사진·SNS 프로필 느낌으로 바꿔 줘요. 얼굴이 달라 보이면 다시 요청하세요.',
  [('SNS 프로필', '이 사진 속 사람 얼굴은 그대로 두고, 밝은 자연광 카페 배경의 SNS 프로필 사진으로 바꿔 줘. 옷은 (흰 셔츠), 정사각형.'),
   ('증명사진 느낌', '이 사진을 흰 배경 반명함 증명사진 느낌으로 정리해 줘. 얼굴 모양·피부는 바꾸지 말고 조명과 배경만 정리.')], ['공공기관 제출용 증명사진은 AI 합성을 받지 않는 곳이 많아요. 제출처 규정을 먼저 보세요', '다른 사람 사진은 허락 없이 올리지 마세요']),
 ('voice-narration', '내레이션 목소리 만들기', '크리에이터', ['typecast', 'elevenlabs', 'vrew'], '대본을 넣고 목소리를 고르면 유튜브·강의용 내레이션 음성 파일을 만들어 줘요. 대본은 챗GPT·클로드로 먼저 다듬으면 훨씬 자연스러워요.',
  [('대본 다듬기', '아래 글을 소리 내 읽기 좋은 내레이션 대본으로 바꿔 줘. 문장은 짧게, 숫자는 한글로 풀어서, 쉼표로 숨 쉴 곳 표시.\n(글)'),
   ('톤 정하기', '(주제) 유튜브 영상 내레이션이야. 차분한 다큐 톤 / 밝은 예능 톤 두 가지 버전으로 첫 30초 대본을 써 줘.')], ['무료 목소리는 상업 이용·출처 표기 조건이 있어요. 수익 영상이면 요금제 조건을 확인하세요', '실존 인물 목소리를 흉내 내면 안 돼요']),
 ('video-make', '짧은 영상 만들기', '크리에이터', ['runway', 'gemini', 'heygen'], '장면을 글로 설명하거나 사진 한 장을 넣으면 몇 초짜리 영상을 만들어 줘요. 장면을 짧게 여러 개 만들어 이어 붙이는 게 요령이에요.',
  [('장면 설명', '비 오는 밤 서울 골목, 우산 쓴 사람이 천천히 걸어가고 카메라는 뒤에서 따라감. 네온사인 반사, 영화 느낌, 5초.'),
   ('콘티 먼저', '(주제) 30초 광고 영상 콘티를 6장면으로 나눠 줘. 장면마다 영상 AI에 넣을 영어·한국어 설명 한 줄씩.')], ['실존 인물·유명 캐릭터·브랜드 로고는 넣지 마세요', '영상 AI는 크레딧이 빨리 닳아요. 무료 크레딧으로 짧게 먼저 시험하세요']),
 ('bg-remove', '사진 배경 지우기(누끼)', '사장님·누구나', ['canva', 'gemini', 'chatgpt'], '상품·인물 사진 배경을 지우거나 원하는 배경으로 바꿔 줘요. remove.bg가 2026년 12월 1일 문을 닫아 지금은 캔바 배경 제거를 가장 많이 써요.',
  [('배경 바꾸기', '이 상품 사진의 배경을 지우고 밝은 회색 스튜디오 배경에 부드러운 그림자를 넣어 줘. 상품 모양·글자는 그대로.'),
   ('여러 장 한 번에', '쇼핑몰 상품 사진 10장을 같은 흰 배경·같은 크기(1000×1000)로 맞추려면 캔바에서 어떤 순서로 하면 돼? 단계별로.')], ['상품 글자·로고가 뭉개지지 않았는지 꼭 확대해서 보세요', '남이 찍은 사진은 허락 없이 쓰지 마세요']),
 ('website-make', '홈페이지 만들기', '사장님·창업', ['chatgpt', 'claude', 'gemini'], '가게·회사 소개를 말하면 홈페이지 문구와 화면 구성을 짜 주고, 코딩 AI나 홈페이지 빌더로 바로 만들 수 있어요.',
  [('구성 짜기', '(가게 이름) 홈페이지를 만들 거야. 업종 (업종), 손님 (주 고객). 첫 화면·메뉴·소개·오시는 길 페이지 구성과 각 페이지 문구 초안을 써 줘.'),
   ('한 페이지 만들기', '위 내용으로 휴대폰에서 보기 좋은 한 페이지짜리 HTML을 만들어 줘. 전화 걸기·지도 버튼 포함, 색은 (색) 계열.')], ['영업시간·가격·주소는 AI가 지어낼 수 있어요. 직접 확인한 정보만 넣으세요', '도메인·호스팅 비용은 따로 들 수 있어요']),
 ('subtitle-make', '영상 자막 자동으로 달기', '크리에이터', ['vrew', 'descript', 'gemini'], '영상을 올리면 말소리를 받아써 자막을 자동으로 달아 줘요. 고유명사·숫자만 고치면 끝이에요.',
  [('맞춤법 검수', '아래 자막 파일(SRT) 내용에서 맞춤법·띄어쓰기만 고쳐 줘. 시간 줄은 그대로 두고, 바꾼 곳은 따로 목록으로.\n(자막)'),
   ('번역 자막', '아래 한국어 자막을 자연스러운 영어 자막으로 번역해 줘. 한 줄은 42자 이내, 시간 줄은 그대로.\n(자막)')], ['사람 이름·지명·숫자는 받아쓰기가 자주 틀려요. 꼭 직접 보세요', '남의 영상에 자막을 달아 다시 올리면 저작권 문제가 될 수 있어요']),
 ('business-plan', '사업계획서 쓰기', '사장님·창업', ['claude', 'chatgpt', 'gemini'], '아이템·고객·돈 버는 방법을 알려 주면 사업계획서 목차와 문단 초안을 짜 줘요. 정부 지원사업 양식에 맞춰 달라고 하면 더 좋아요.',
  [('목차', '(아이템) 사업계획서 목차를 짜 줘. 정부 창업 지원사업 양식(문제 인식·실현 가능성·성장 전략·팀 구성) 순서로, 장마다 넣을 내용 3줄씩.'),
   ('심사위원 눈', '아래 사업계획서 초안을 심사위원 입장에서 읽고 점수가 깎일 부분 5곳과 고칠 방법을 써 줘.\n(초안)')], ['시장 규모·매출 숫자는 AI가 지어낼 수 있어요. 통계청·보고서 등 출처를 확인한 숫자만 쓰세요', '지원사업마다 양식과 분량 제한이 달라요']),
 ('spell-check', '맞춤법·띄어쓰기 고치기', '누구나', ['claude', 'chatgpt', 'wrtn'], '글을 붙여 넣으면 맞춤법·띄어쓰기·어색한 문장을 고쳐 주고, 왜 고쳤는지도 알려 줘요.',
  [('고치고 이유까지', '아래 글의 맞춤법과 띄어쓰기를 고쳐 줘. 내용과 말투는 바꾸지 말고, 고친 곳은 표로 (원래 → 고친 것 → 이유) 보여 줘.\n(글)'),
   ('공문 말투', '아래 글을 회사 공문에 맞는 말투로 다듬어 줘. 맞춤법도 같이 고쳐 줘.\n(글)')], ['AI도 띄어쓰기를 틀릴 때가 있어요. 중요한 문서는 국립국어원 표준국어대사전으로 한 번 더 확인하세요']),]
how_paths = []
ALLP = []
for slug, name, who, ais, intro, prompts, warns in HOW:
    L = LONG.get(slug)
    if L: prompts = list(prompts) + L.get('prompts', [])
    title = L['title'] if L else 'AI로 %s — 따라 하는 방법 · 복사해서 쓰는 프롬프트 (%s) | AI만렙' % (name, AT)
    desc = L['desc'] if L else 'AI로 %s 하는 법을 순서대로 정리하고, 바로 복사해서 쓰는 프롬프트를 담았어요. 추천 AI: %s.' % (name, ', '.join(AI[a]['ko'] for a in ais))
    b = '<span class="meta" style="color:var(--brand);font-weight:700">🛠 AI 활용 · %s</span><h1>AI로 %s</h1>%%%%DATES%%%%' % (who, name)
    b += '<div class="box"><b>요점</b>: %s</div>' % intro
    if L: b += ''.join('<p>%s</p>' % x for x in L['lead'])
    b += '<h2>추천 AI</h2><p class="chips">' + ''.join('<a href="/what/%s/">%s</a>' % (a, AI[a]['ko']) for a in ais) + '</p>'
    if L:
        b += '<h2>따라 하기</h2><ol class="steps">' + ''.join('<li><b>%s</b><div class="sd">%s</div></li>' % (E(t), x) for t, x in L['steps']) + '</ol>'
    else:
        b += '<h2>따라 하기</h2><ol><li>추천 AI 중 하나에 들어가 로그인해요(대부분 무료).</li><li>아래 프롬프트의 「복사」를 눌러 붙여 넣고, (괄호) 부분을 내 상황으로 바꿔요.</li><li>마음에 안 들면 「더 짧게」, 「예시를 넣어서」, 「표로」처럼 한 줄로 다시 부탁해요.</li><li>결과는 그대로 쓰지 말고 사실 · 숫자 · 말투를 내가 한 번 확인해요.</li></ol>'
    K = KITS.get(slug)
    if K:  # 바로 쓰는 실전 키트: 입력칸 → 맞춤 요청문, 완성 결과물(복사)
        fh = ''
        for fid, lab, ex in K['fields']:
            if isinstance(ex, list):
                fh += '<label class="kf"><span>%s</span><select data-k="%s">%s</select></label>' % (E(lab), fid, ''.join('<option>%s</option>' % E(o) for o in ex))
            else:
                fh += '<label class="kf"><span>%s</span><input data-k="%s" placeholder="예: %s"></label>' % (E(lab), fid, E(ex))
        b += ('<h2 id="kit">바로 쓰는 실전 키트</h2><div class="box kit" data-tpl="%s" data-lab="%s"><p class="small">칸을 채우면 아래 요청문이 바로 완성돼요. 챗GPT · 제미나이 · 클로드에 붙여 넣으세요. 빈칸은 예시 값으로 들어가요.</p>%s'
              '<div class="kout" style="white-space:pre-wrap;background:var(--bg2,#f6f6f8);padding:10px;border-radius:8px;margin:8px 0"></div>'
              '<button class="cta" onclick="navigator.clipboard.writeText(this.previousElementSibling.innerText);this.textContent=\'복사됐어요 ✓\'">요청문 복사</button> <a class="cta g kvs" href="/vs/">⚔️ AI 여러 개에 바로 물어보기</a></div>'
              % (E(K['tpl']), E('|'.join('%s=%s' % (f[0], (f[2][0] if isinstance(f[2], list) else f[2])) for f in K['fields'])), fh))
        b += '<h3>%s</h3>' % E(K['ready_title'])
        for t, txt, note in K['ready']:
            b += ('<div class="box" style="margin:8px 0"><b>%s</b>%s<div class="ext kr" style="white-space:pre-wrap;margin:6px 0">%s</div>'
                  '<button class="cta g" onclick="navigator.clipboard.writeText(this.previousElementSibling.innerText);this.textContent=\'복사됐어요 ✓\'">복사</button></div>') % (E(t), (' <span class="small">— %s</span>' % E(note)) if note else '', E(txt))
        b += ('<style>.kf{display:block;margin:6px 0}.kf span{display:block;font-size:13px;color:#666}.kf input,.kf select{width:100%;padding:8px;box-sizing:border-box}</style>'
              '<script>document.addEventListener("DOMContentLoaded",function(){document.querySelectorAll(".kit").forEach(function(k){var tpl=k.getAttribute("data-tpl"),D={};'
              'k.getAttribute("data-lab").split("|").forEach(function(x){var i=x.indexOf("=");D[x.slice(0,i)]=x.slice(i+1)});'
              'function f(){var t=tpl;k.querySelectorAll("[data-k]").forEach(function(e){var v=(e.value||"").trim()||D[e.getAttribute("data-k")];t=t.split("{"+e.getAttribute("data-k")+"}").join(v)});k.querySelector(".kout").textContent=t;var a=k.querySelector(".kvs");if(a)a.href="/vs/?q="+encodeURIComponent(t.slice(0,2900))}'
              'k.querySelectorAll("[data-k]").forEach(function(e){e.addEventListener("input",f);e.addEventListener("change",f)});f()})})</script>')
    V = HOWVIDEO.get(slug)
    if V:  # 유튜브 영상과 짝 페이지: 영상에서 쓴 프롬프트 (tools/howvideo.json에 영상 ID를 넣으면 생김)
        b += ('<h2 id="video">영상에서 쓴 실습 자료</h2><p class="small">%s · %s 공개</p>' % (E(V['title']), E(V['date']))
              + '<div style="position:relative;padding-top:56.25%%;border-radius:12px;overflow:hidden"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/%s" title="%s" style="position:absolute;inset:0;width:100%%;height:100%%;border:0" allowfullscreen></iframe></div>' % (E(V['id']), E(V['title']))
              + ''.join(prompt_box(t, p) for t, p in V.get('prompts', [])))
    b += ('<div id="ytin" class="box" style="display:none">▶️ 영상 보고 오셨군요! 영상에서 쓴 프롬프트는 바로 아래에서 「복사」를 누르면 돼요.</div>'
          '<script>try{if(/^(youtube|yt)/i.test(new URLSearchParams(location.search).get("utm_source")||""))document.getElementById("ytin").style.display="block"}catch(e){}</script>')
    b += '<h2 id="prompt">복사해서 쓰는 프롬프트</h2>' + ''.join(prompt_box(t, p) for t, p in prompts)
    if slug in HOWEX.EX:  # 「이렇게 나와요」 결과 예시(견본임을 밝힘)
        _i, _o = HOWEX.EX[slug]
        b += ('<h2 id="example">이렇게 나와요 — 결과 예시</h2><div class="box"><p class="small"><b>이렇게 물으면</b></p><div style="white-space:pre-wrap;margin:4px 0 10px">%s</div>'
              '<p class="small"><b>이런 모양의 답이 와요</b></p><div style="white-space:pre-wrap;background:var(--bg2,#f6f6f8);padding:10px;border-radius:8px">%s</div>'
              '<p class="small" style="color:#777;margin-top:8px">%s</p></div>') % (E(_i), E(_o), E(HOWEX.NOTE))
    for t, p in prompts: ALLP.append((name, slug, t, p))
    if L:
        X = L['example']
        b += ('<h2>실제 예시</h2><p class="small">%s</p><div class="exin"><b>넣은 요청</b><div class="ext">%s</div></div>'
              '<div class="exout"><b>받은 결과</b> <span class="small">AI만렙이 Claude로 만든 예시 · %s · 가상의 인물·회사</span><div class="ext">%s</div></div><p>%s</p>'
              % (E(X['title']), E(X['input']), CHECKED, E(X['output']), X['after']))
        if L.get('tips'): b += '<h2>더 잘 쓰는 요령</h2><ul>' + ''.join('<li>%s</li>' % x for x in L['tips']) + '</ul>'
    if warns: b += '<h2>주의할 점</h2><ul>' + ''.join('<li>%s</li>' % w for w in warns) + '</ul>'
    if L:
        b += '<h2>개인정보·보안 체크</h2><ul>' + ''.join('<li>%s</li>' % x for x in L['privacy']) + '</ul>'
        b += '<p class="small">챗GPT·제미나이·클로드에 넣은 대화가 학습에 쓰이는지와 끄는 법은 <a href="/ai-privacy/">AI 개인정보·학습 설정 비교</a>에 정리해 두었어요(%s 공식 도움말 확인).</p>' % CHECKED
        b += '<h2>출처</h2><ul class="src">' + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, E(t)) for t, u in L['sources'] + SRC_COMMON) + '</ul>'
        b += '<p class="small aiw">이 글은 AI만렙이 AI의 도움을 받아 쓰고, 설정·법·함수 설명은 위 공식 출처로 %s에 확인했어요. 예시는 가상의 인물·회사로 만들었어요. 틀린 내용을 발견하면 <a href="/contact/">문의하기</a>로 알려 주세요.</p>' % CHECKED
    if L and slug in HOW_TASKS:
        _rel = []
        for k in HOW_TASKS[slug]:
            if k not in _TK: continue
            ts = [t for t in _TL if k in t[9]]
            ts = sorted(ts, key=lambda t: {'Y': 0, 'L': 1, 'N': 2}.get(t[4], 3))[:5]
            _rel.append('<li><a href="/task/%s/"><b>%s</b></a> — %s</li>' % (k, E(_TK[k][0]), ', '.join('<a href="/tool/%s/">%s</a>' % (t[0], E(t[1])) for t in ts)))
        if _rel: b += '<h2>이 일에 쓰는 AI 더 보기</h2><ul>' + ''.join(_rel) + '</ul>'
    b += '<p><a class="cta" href="/vs/">⚔️ 같은 질문을 여러 AI에 넣고 비교하기</a><a class="cta g" href="/prompts/">프롬프트 모음 전체 보기</a></p>'
    faq = [('AI로 %s, 어떤 AI가 좋아요?' % name, '%s 많이 써요. 대부분 무료로 시작할 수 있어요.' % (lambda w: w + ('을' if ('가' <= w[-1] <= '힣' and (ord(w[-1]) - 0xAC00) % 28) else '를'))(', '.join(AI[a]['ko'] for a in ais))), ('AI가 만든 결과를 그대로 써도 되나요?', '초안으로만 쓰고 사실 · 숫자 · 말투는 직접 확인하세요. ' + (' '.join(warns) if warns else ''))]
    if L and L.get('faq'): faq = [faq[0]] + L['faq']
    how_paths.append(page('/how/%s/' % slug, title, desc, '<a href="/how/">AI 활용법</a> › %s' % E(name), b, faq, 'AI로 %s' % name, L['pub'] if L else None, noindex=not L))
out += how_paths

# how 허브
b = '<span class="meta" style="color:var(--brand);font-weight:700">🛠 AI 활용법 · %d가지</span><h1>AI로 이것까지 된다 — 상황별 사용법 %d가지</h1>' % (len(HOW), len(HOW))
b += '<p>엑셀 수식, 자기소개서, 회의록, 시험 공부, 노래 만들기까지. 상황을 고르면 추천 AI와 바로 복사해 쓰는 프롬프트가 나와요.</p>'
_kn = {x[0]: x[1] for x in HOW}
b += '<div class="box"><b>🧰 실전 키트가 있는 활용법</b> <span class="small">— 칸만 채우면 요청문 완성 + 바로 쓰는 결과물</span><p class="chips">' + ''.join('<a href="/how/%s/#kit">%s</a>' % (k, _kn.get(k, k)) for k in KITS if k in _kn) + '</p></div>'
groups = {}
for slug, name, who, *_ in HOW: groups.setdefault(who.split(' · ')[0], []).append((slug, name))
for g, L in groups.items():
    b += '<h2>%s</h2><p class="chips">' % g + ''.join('<a href="/how/%s/">%s</a>' % (s, n) for s, n in L) + '</p>'
out.append(page('/how/', 'AI 활용법 %d가지 — 엑셀 · 자소서 · 회의록 · 공부 · 노래 만들기 (%s) | AI만렙' % (len(HOW), AT),
                'AI로 할 수 있는 일 %d가지를 상황별로 정리했어요. 추천 AI와 복사해서 바로 쓰는 프롬프트까지.' % len(HOW), 'AI 활용법', b, [], 'AI 활용법 %d가지' % len(HOW)))

# 프롬프트 모음 + 오늘의 프롬프트
b = '<span class="meta" style="color:var(--brand);font-weight:700">📋 프롬프트 모음 · %d개</span><h1>복사해서 바로 쓰는 AI 프롬프트 %d개</h1>' % (len(ALLP), len(ALLP))
b += '<div class="box" id="todayp"><b>📌 오늘의 프롬프트</b><div id="tp"></div></div>'
b += '<p>(괄호)만 내 상황으로 바꿔서 챗GPT · 클로드 · 제미나이 등 아무 AI에 붙여 넣으세요.</p>'
cur = None
for name, slug, t, p in ALLP:
    if name != cur:
        b += '<h2><a href="/how/%s/">%s</a></h2>' % (slug, name); cur = name
    b += prompt_box(t, p)
b += ('<script>(function(){var L=%s;var d=new Date();var k=Math.floor((d.getTime()+9*3600e3)/864e5)%%L.length;var p=L[k];'
      'var el=document.getElementById("tp");el.innerHTML=\'<div class="pr"><b class="t"></b><span class="tx"></span><button type="button">복사</button></div><a></a>\';'
      'el.querySelector(".t").textContent=p[0]+" · "+p[2];el.querySelector(".tx").textContent=p[3];var a=el.querySelector("a");a.href="/how/"+p[1]+"/";a.textContent="이 활용법 자세히 →";})();</script>') % json.dumps(ALLP, ensure_ascii=False)
out.append(page('/prompts/', 'AI 프롬프트 모음 %d개 — 복사해서 바로 쓰는 챗GPT · 클로드 · 제미나이 프롬프트 (%s) | AI만렙' % (len(ALLP), AT),
                '엑셀 · 메일 · 자소서 · 공부 · 그림 · 노래까지 복사해서 바로 쓰는 AI 프롬프트 %d개. 매일 바뀌는 오늘의 프롬프트도 있어요.' % len(ALLP), '프롬프트 모음', b, [], 'AI 프롬프트 모음'))
json.dump(ALLP, open('assets/prompts.json', 'w'), ensure_ascii=False)

# what 허브에 새 AI 링크 추가
w = open('what/index.html').read()
_more = [s for s in AI if s not in OLD]
add = ('<h2 id="moreai">다른 AI도 많이 써요 (%d종)</h2><p class="chips">' % len(_more)) + ''.join('<a href="/what/%s/">%s — %s</a>' % (s, AI[s]['ko'], AI[s]['kind']) for s in _more) + '</p>'
if 'id="moreai"' in w:
    a_ = w.find('<h2 id="moreai">'); b_ = w.find('</p>', a_) + 4
    w = w[:a_] + add + w[b_:]
else:
    w = w.replace('<h2>자주 묻는 질문</h2>', add + '<h2>자주 묻는 질문</h2>', 1)
_wd = '많이 쓰는 AI 5개(챗GPT·클로드·제미나이·그록·딥시크)의 무료 범위와 유료 요금, 잘하는 일을 표로 비교하고, 다른 AI %d종도 하나씩 정리했어요. 같은 질문을 여러 AI에 한 번에 물어볼 수도 있어요.' % len(_more)
w = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + _wd + m.group(2), w, count=1)
w = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + _wd + m.group(2), w, count=1)
w = re.sub(r'("headline": "AI 종류 총정리: 뭐가 다르고 얼마일까\?", "description": ")[^"]*(")', lambda m: m.group(1) + _wd + m.group(2), w, count=1)
w = w.replace('🤖 AI 종류 · 2026년 11월 기준', '🤖 AI 종류 · 요금 2026년 12월 3일 확인').replace('<h2>한눈에 비교 (2026년 11월 기준)</h2>', '<h2>한눈에 비교 (2026년 12월 3일 요금 확인)</h2>')
w = w.replace('유료는 대부분 <b>월 20달러(약 2만 9천 원) 안팎</b>부터고, 그록만 월 30달러로 비싼 편이에요.', '유료는 대부분 <b>월 20달러(약 2만 9천 원) 안팎</b>부터예요. 그록은 월 8달러짜리 요금제도 있지만 상위 요금제는 월 30달러예요.')
open('what/index.html', 'w').write(w)
# vs 허브에 새 비교 링크
v = open('vs/index.html').read()
if 'id="morevs"' not in v:
    add = '<section class="wrap" id="morevs" style="margin:24px auto"><h2>AI 1:1 비교 더 보기</h2><p class="chips" style="line-height:2.2">' + ''.join('<a href="/vs/%s/" style="display:inline-block;border:1px solid #e1e3ee;border-radius:99px;padding:6px 12px;margin:4px;text-decoration:none">%s vs %s</a>' % (s, AI[x]['ko'], AI[y]['ko']) for x, y, s in pairs) + '</p></section>'
    v = v.replace('</main>', add + '</main>', 1)
    open('vs/index.html', 'w').write(v)

# sitemap
sm = open('sitemap.xml').read()
have = set(re.findall(r'<loc>([^<]+)</loc>', sm))
new = ['https://aimanleb.com' + p for p in out if 'https://aimanleb.com' + p not in have]
sm = sm.replace('</urlset>', ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (u, TODAY) for u in new) + '</urlset>')
open('sitemap.xml', 'w').write(sm)
json.dump(PD, open(PDF, 'w'), ensure_ascii=False, sort_keys=True, indent=0)
print('pages', len(out), 'new in sitemap', len(new), 'vs new', len(pairs), 'how', len(HOW), 'prompts', len(ALLP))
open('/tmp/newurls.txt', 'w').write('\n'.join('https://aimanleb.com' + p for p in out))
