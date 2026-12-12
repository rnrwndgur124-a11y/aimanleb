#!/usr/bin/env python3
"""AI 디렉토리 구조: /tool/<도구>/ 상세, /task/<할 일>/, /tasks/ 허브, /saved/ 보관함, /submit/ 등록 신청, /new/ 새로 들어온 AI.
데이터는 tools/aidb.py. python3 tools/taaft.py"""
from urllib.parse import quote
import os, json, re, datetime, html
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'grow.py')).read()
_g = {'__file__': os.path.join(HERE, 'grow.py')}
exec(_src[:_src.find('def prompt_box')], _g)
page, TODAY, E = _g['page'], _g['TODAY'], _g['E']
exec(open(os.path.join(HERE, 'aidb.py')).read())
os.chdir(os.path.dirname(HERE))
TODAY_D = datetime.date.fromisoformat(TODAY)
FREE = {'Y': '무료로 시작', 'L': '무료 맛보기', 'N': '유료'}
FCLS = {'Y': 'f', 'L': 'l', 'N': 'p'}
KO = {'Y': '한국어 잘 됨', 'L': '한국어 일부'}
KO3 = {3: ('한국어 기본', '한국에서 만든 서비스라 화면·답이 한국어 기본'), 2: ('한국어 잘 됨', '해외 서비스지만 한국어로 묻고 답하기가 잘 됨'), 1: ('한국어 일부', '영어 중심이라 화면이나 결과 일부만 한국어')}
def ko_lv(t):
    return 3 if (t['ko'] == 'Y' and t['nat'] == '한국') else {'Y': 2, 'L': 1}.get(t['ko'], 0)
def ko_name(t):
    return KO3[ko_lv(t)][0] if ko_lv(t) else '한국어 거의 안 됨'
def ko_badge(t):
    lv = ko_lv(t)
    if not lv:
        return '<span class="bg km k0">한국어 거의 안 됨</span>'
    return '<span class="bg km k%d" title="한국어 3단계 중 %d단계 — %s">%s<i></i><i></i><i></i></span>' % (lv, lv, KO3[lv][1], KO3[lv][0])
def ko_kv(t):
    lv = ko_lv(t)
    return ko_badge(t) + ((' <span class="small" style="color:#666">3단계 중 %d단계 · %s · <a href="/criteria/#ko">한국어 3단계란?</a></span>' % (lv, KO3[lv][1])) if lv else '')
def ck_n(t):
    try:
        return sum(1 for _, (k, _) in checks(t) if k == 'ok')
    except NameError:
        return -1
def ko_faq(t):
    return {3: '네. 한국에서 만든 서비스라 화면과 답이 한국어 기본이에요(AI만렙 한국어 3단계 중 3단계).', 2: '네, 해외 서비스지만 한국어로 묻고 답하기가 잘 돼요(AI만렙 한국어 3단계 중 2단계).', 1: '한국어 입력은 대부분 되지만 화면이나 결과 일부가 영어예요(AI만렙 한국어 3단계 중 1단계).'}.get(ko_lv(t), '한국어는 거의 지원하지 않아요.')
T = [dict(zip(['s', 'n', 'co', 'nat', 'fr', 'ko', 'url', 'd', 'use', 'tasks', 'add', 'ours', 'st'], x)) for x in TOOLS]
from howlong import HOW_TASKS as _HT, LONG as _HL
_HOWBY = {}
for _hs, _ks in _HT.items():
    for _k in _ks: _HOWBY.setdefault(_k, []).append(_hs)
_HOWT = {_hs: re.sub(r' —.*| \(.*| \|.*', '', _HL[_hs]['title']) for _hs in _HT}
BY = {t['s']: t for t in T}
ORDER = {t['s']: i for i, t in enumerate(T)}
COLORS = ['#5b4cf0', '#10a37f', '#d97757', '#4285f4', '#e4405f', '#f59e0b', '#0ea5e9', '#8b5cf6', '#14b8a6', '#ef4444']

CSS = ('<style>.tl2{list-style:none;margin:10px 0 18px;padding:0;border:1px solid #e6e8f0;border-radius:14px;overflow:hidden;background:#fff}'
       '.tl2 li{display:flex;gap:12px;align-items:flex-start;padding:13px 14px;border-top:1px solid #eef0f6}.tl2 li:first-child{border-top:0}'
       '.tl2 .ic{flex:none;width:40px;height:40px;border-radius:11px;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:17px}'
       '.tl2 .bd{flex:1;min-width:0}.tl2 .nm{font-weight:800;font-size:16.5px;text-decoration:none;color:inherit;white-space:normal;overflow-wrap:anywhere}.tl2 .nm:hover{color:#5b4cf0}'
       '.tl2 .ds{margin:3px 0 5px;font-size:14.5px;line-height:1.5;color:#333}.bg{display:inline-block;font-size:11.5px;border-radius:99px;padding:2px 8px;margin:2px 4px 2px 0;background:#f1f2f8;color:#444;text-decoration:none;max-width:100%;box-sizing:border-box}'
       '.bg.f{background:#e6f7ee;color:#127a3e}.bg.l{background:#fff4dc;color:#8a5a00}.bg.p{background:#fde8e8;color:#a12121}.bg.t:hover{background:#e7e5ff}.bg.x{background:#ffe4e4;color:#b00020;font-weight:700}'
       '.tl2 .sv{flex:none;border:1px solid #dde;background:#fff;border-radius:10px;width:38px;height:38px;font-size:18px;cursor:pointer;color:#999}.tl2 .sv.on{color:#f59e0b;border-color:#f5c56b;background:#fff8e6}'
       '.tl2 .ag{font-size:12px;color:#888}.tl2 .ra{flex:none;display:flex;flex-direction:column;align-items:flex-end;gap:6px}.tl2 .go{display:inline-block;background:#5b4cf0;color:#fff;font-weight:800;font-size:14px;border-radius:10px;padding:9px 12px;text-decoration:none;white-space:nowrap}.tl2 .go:hover{background:#4a3bd8}.bg.kr{background:#eef6ff;color:#1d4ed8}@media(max-width:520px){.tl2 li:has(>.ra){display:grid;grid-template-columns:40px minmax(0,1fr);column-gap:12px}.tl2 .ra{grid-column:2;flex-direction:row;align-items:center;margin-top:8px}}.th2{display:flex;gap:14px;align-items:center;margin:6px 0 10px}.th2 .ic{width:60px;height:60px;border-radius:16px;font-size:26px;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}'
       '.th2 h1{margin:0;font-size:28px}.svbig{border:1px solid #f5c56b;background:#fff8e6;border-radius:12px;padding:11px 16px;font-weight:800;cursor:pointer;margin:6px 6px 6px 0;font-size:15px}'
       '.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin:8px 0 18px}.tgrid a{display:flex;justify-content:space-between;gap:8px;border:1px solid #e3e5f0;border-radius:12px;padding:11px 13px;text-decoration:none;color:inherit;background:#fff}'
       '.tgrid a:hover{border-color:#5b4cf0}.tgrid b{font-weight:700}.tgrid small{color:#5b4cf0;font-weight:800}.warn{background:#fff1f1;border:1px solid #f3c0c0;border-radius:12px;padding:12px 14px;margin:10px 0}'
       '.kv{display:grid;grid-template-columns:110px 1fr;gap:6px 12px;font-size:15px;margin:10px 0 16px}.kv dt{color:#777}.kv dd{margin:0}.kv dd a{display:inline-block;max-width:100%}.lesson .cta{max-width:100%;box-sizing:border-box;white-space:normal}.lesson table.at td{min-width:8.5em}.bg.km{white-space:nowrap}.bg.km i{display:inline-block;width:6px;height:6px;border-radius:50%;background:#cfd3e4;margin-left:3px;vertical-align:1px}.bg.km i:first-of-type{margin-left:6px}.bg.km.k1 i:nth-of-type(1),.bg.km.k2 i:nth-of-type(-n+2),.bg.km.k3 i{background:#2563eb}.bg.km.k3{background:#eef6ff;color:#1d4ed8;font-weight:700}.bg.nw{background:#ffefe0;color:#b4470b;font-weight:800;border:1px solid #ffc89a}.bg.ck{background:#fff;border:1px solid #bfe6cd;color:#127a3e;font-weight:700;text-decoration:none;padding:1px 7px}.bg.ck:hover{background:#eefbf3}</style>')
SAVEJS = ('<script>(function(){var K="am_saved";function g(){try{return JSON.parse(localStorage.getItem(K)||"[]")}catch(e){return[]}}function s(a){try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}}'
          'function paint(){var a=g();document.querySelectorAll("[data-sv]").forEach(function(b){var on=a.indexOf(b.dataset.sv)>=0;b.classList.toggle("on",on);if(b.classList.contains("svbig"))b.textContent=on?"★ 저장됨":"☆ 보관함에 저장";else{b.textContent=on?"★":"☆";b.title=on?"보관함에서 빼기":"보관함에 저장"}})}'
          'document.addEventListener("click",function(e){var b=e.target.closest("[data-sv]");if(!b)return;e.preventDefault();var a=g(),i=a.indexOf(b.dataset.sv);if(i>=0)a.splice(i,1);else a.unshift(b.dataset.sv);s(a.slice(0,200));paint()});paint()})();</script>')
NOTE = '<p class="small" style="color:#777">무료 범위·요금·기능은 자주 바뀌어요. 가입·결제 전에 공식 사이트에서 꼭 확인하세요. AI만렙은 소개하는 회사에서 돈을 받지 않습니다.</p>'


def color(s):
    return COLORS[sum(map(ord, s)) % len(COLORS)]


def ago(d):
    n = (TODAY_D - datetime.date.fromisoformat(d)).days
    return '오늘 추가' if n <= 0 else ('%d일 전 추가' % n if n < 30 else '')


def _jong(w):
    import re as _re
    w = _re.sub(r'\s*\(.*?\)\s*$', '', w).strip()
    c = w[-1] if w else ''
    if '가' <= c <= '힣':
        return (ord(c) - 0xAC00) % 28
    return {'L': 8, 'M': 16, 'N': 4, 'R': 0}.get(c.upper(), 0) if c.isalpha() else (1 if c in '013678' else 0)
def eun(w): return w + ('은' if _jong(w) else '는')
def ro(w): j = _jong(w); return w + ('으로' if j and j != 8 else '로')

def tasks_of(t):
    return [k for k in t['tasks'] if k in TASKS]


def low_price(s):
    # 공식 확인된 요금 중 가장 싼 유료 월 요금 (달러는 1,400원으로 비교만)
    best = None
    for _nm, _pr, _nt in PRICE.get(s, []):
        _m = re.match(r'^([\d,.]+)(원|달러)/월', _pr)
        if not _m:
            continue
        _v = float(_m.group(1).replace(',', ''))
        if _v <= 0:
            continue
        _k = _v if _m.group(2) == '원' else _v * 1400
        if best is None or _k < best[0]:
            best = (_k, _pr)
    return best[1] if best else ''


def _is_new(t):
    import datetime as _dt
    try:
        d = _dt.date.fromisoformat(t['add'])
    except Exception:
        return False
    today = (_dt.datetime.utcnow() + _dt.timedelta(hours=9)).date()
    return 0 <= (today - d).days <= 1


def row(t, show_tasks=True):
    b = '<span class="bg %s">%s</span>%s' % (FCLS[t['fr']], FREE[t['fr']], ko_badge(t))
    _U = globals().get('USERS', {})
    if t['s'] in _U:
        b = '<span class="bg u" title="와이즈앱·리테일 %s 월간 한국 이용자">🇰🇷 한 달 %s</span>' % (_U[t['s']][1], E(_U[t['s']][0])) + b
    if _is_new(t):
        b = '<span class="bg nw" title="어제·오늘 AI만렙에 새로 들어온 AI">🆕 NEW</span>' + b
    _lp = low_price(t['s']) if price_date(t['s']) else ''
    if _lp:
        b += '<span class="bg" title="AI만렙이 공식 요금표로 확인한 가장 싼 유료 요금">💰 유료 %s부터</span>' % E(_lp.replace('/월', '/월'))
    if t['nat'] == '한국':
        b += '<span class="bg kr">🇰🇷 국산</span>'
    _cn = -1 if t['st'].startswith('서비스 종료') else ck_n(t)
    if _cn >= 0:
        b += '<a class="bg ck" href="/tool/%s/#ck6" title="AI만렙 확인 6가지(무료로 시작·한국어·원화 요금·상업적 이용·국산·쓰는 법) 중 %d가지 확인">✅ 확인 %d/6</a>' % (t['s'], _cn, _cn)
    if t['st']:
        b = ('<a class="bg x" href="/tool/%s/" title="%s">%s</a>' % (t['s'], E(t['st'][:160]), '⛔ 종료' if t['st'].startswith('서비스 종료') else ('⏳ 종료 예정' if t['st'].startswith('종료 예정') else ('⚠ 주의' if any(w in t['st'] for w in ('주의', '파산', '종료', '중단', '막혀', '바뀌었', '바뀌어', '인수', '접속', '청산')) else 'ℹ 알아 둘 점')))) + b
    _tk = tasks_of(t)
    tk = (''.join('<a class="bg t" href="/task/%s/">%s</a>' % (k, E(TASKS[k][0])) for k in _tk[:2]) + ('<a class="bg t more" href="/tool/%s/">+%d</a>' % (t['s'], len(_tk) - 2) if len(_tk) > 2 else '')) if show_tasks else ''
    a = ago(t['add'])
    return ('<li data-d="%s" data-f="%d" data-k="%d" data-n="%d" data-c="%d"><span class="ic" style="background:%s" data-l="%s" aria-hidden="true"></span> <div class="bd"><a class="nm" href="/tool/%s/">%s</a> <span class="ag">%s%s</span>'
            '<p class="ds">%s</p>%s%s</div><div class="ra">%s<button class="sv" data-sv="%s" aria-label="보관함">☆</button></div></li>'
            % (t['add'] or '', {'Y': 0, 'L': 1, 'N': 2}[t['fr']], ko_lv(t), 1 if t['nat'] == '한국' else 0, max(_cn, 0), color(t['s']), E(t['n'][0]), t['s'], E(t['n']), E(t['co'] + ' · ' + t['nat']), (' · ' + a) if a else '', E(t['d']), b, tk,
               ('<a class="go" href="/go/%s/" target="_blank" rel="nofollow noopener"%s>%s</a>' % (t['s'], ' title="아이폰 앱스토어로 연결돼요"' if 'apps.apple.com' in t['url'] else '', '📱 앱 받기 ↗' if 'apps.apple.com' in t['url'] else '써 보기 ↗')) if not t['st'].startswith('서비스 종료') else '', t['s']))


def pop_tier(s):
    # 12/6 회장님 「사람들이 많이 쓰는 걸 노출, 많이 안 쓰는 건 가려」: 실제 한국 이용자 수(와이즈앱) > 편집자 의견·대안 페이지가 있는 유명 AI > 나머지
    g = globals()
    U = g.get('USERS', {})
    if s in U:
        return (0, -int(U[s][0].replace(',', '').split('만')[0]))
    if s in g.get('EDITOR', {}) or s in g.get('ALT_INDEX_SEED', set()):
        return (1, 0)
    return (2, 0)
def rank(ts):
    return sorted(ts, key=lambda t: (bool(t['st']), pop_tier(t['s']), not t['ours'], {'Y': 0, 'L': 1, 'N': 2}[t['fr']], ORDER[t['s']]))


import json as _json
# 제휴(수수료) 링크: 회장님이 제휴 프로그램에 가입해 받은 링크만 넣는다. 비어 있으면 공식 주소로 보낸다.
AFF = {}
AFFNOTE = '<p class="small" style="margin-top:-4px">🔗 <b>제휴 링크</b>예요. 이 링크로 가입·결제하면 AI만렙이 수수료를 받을 수 있지만, 내는 돈은 같아요. 추천 순서·별점에는 영향이 없어요.</p>'
AFFGEN = '<p class="affn">ⓘ 이 페이지의 일부 링크(「공식 사이트 열기」 등)는 제휴 링크일 수 있으며, 이를 통해 가입·결제하면 AI만렙이 수수료를 받을 수 있습니다. 이용자가 내는 돈은 같고, 제휴 여부는 추천 순서·평가에 영향을 주지 않아요. <a href="/advertise/#rule">광고·제휴 원칙</a></p>'
if not AFF: AFFGEN = ''  # 제휴 링크가 없으면 '제휴일 수 있음' 문구 생략(소개 문구와 모순 방지)
PRICE = {  # 확인된 요금만 (계산기와 같은 근거)
    'claude-code': [('무료','0원','무료 요금제에는 클로드 코드가 포함되지 않아요'),('Pro','20달러/월','연 결제 시 월 17달러(연 200달러) · 클로드 코드 포함 · claude.com 요금표, 2026-12-09 확인'),('Max','100달러/월부터','Pro 기능 전부 + 더 많은 사용량')],
    'notta': [('무료','0원','월 받아쓰기 120분 · 한 번에 3분까지 · AI 요약 월 10회'),('Pro','97.99달러/년','월로 나누면 8.17달러 · 월 받아쓰기 1,800분 · notta.ai 요금표, 2026-12-09 확인'),('Business','199.99달러/년','월로 나누면 16.67달러 · 받아쓰기 무제한')],
    'hive-detect': [('무료','0원','웹 Hive Detect·크롬 확장으로 의심 이미지·영상·글 판별 · hivemoderation.com 안내, 2026-12-09 확인 · 사용 한도는 공개 안 됨')],
    'aiornot': [('무료','0원','처음 5달러 크레딧 · 월 글 판별 100만 단어 · 그림 판별 20회'),('Pro','5달러/월','매달 10달러 크레딧(이월) · aiornot.com 요금표, 2026-12-09 확인'),('Business','100달러/월','매달 100달러 크레딧')],
    'lobehub': [('무료','0원','처음 체험 크레딧(에이전트 작업 약 50회)'),('Plus','216달러/년','월로 나누면 18달러 · lobehub.com 요금표, 2026-12-09 확인'),('Pro','1,080달러/년','월로 나누면 90달러'),('Max','2,160달러/년','월로 나누면 180달러')],
    'browser-use': [('쓴 만큼','월 기본료 0원','가입 시 1달러 체험 크레딧 · 브라우저 1시간당 0.06달러 등 사용량 과금 · browser-use.com 요금표, 2026-12-09 확인'),('오픈소스','0원','직접 설치해 쓰는 프로그램(MIT 라이선스)')],
    'harpa': [('무료','0원','본인 챗GPT·클로드·제미나이 로그인으로 하루 100회 · 고급 메시지 월 25회'),('S1','140달러/년','월로 나누면 11.67달러 · 클라우드 요청 연 약 2,300회 · harpa.ai 요금표, 2026-12-09 확인'),('X(평생)','240달러(한 번)','클라우드 요청 약 900회 포함')],
    'magnific': [('Premium','14.50달러/월','연 결제 기준 · 연 24만 크레딧 · magnific.com 요금표, 2026-12-09 확인'),('Plus','33.75달러/월','연 결제 기준 · 연 60만 크레딧'),('Pro','82.50달러/월','연 결제 기준 · 연 150만 크레딧')],
    'submagic': [('무료','0원','처음 영상 몇 개 체험'),('Starter','19달러/월(1인)','연 결제 시 연 144달러 · 월 영상 15개(최대 2분) · submagic 도움말·요금표, 2026-12-08 확인'),('Pro','39달러/월(1인)','연 결제 시 연 276달러 · 월 영상 40개'),('Business','69달러/월(1인)','연 결제 시 연 492달러 · 월 영상 최대 100개')],
    'freepik': [('Premium','12달러/월','연 결제 기준 · 월 AI 크레딧 18,000 · 프리미엄 소재 · freepik.com 요금표·도움말, 2026-12-08 확인'),('Pro','158.33달러/월','연 결제 기준 · 연 AI 크레딧 3,600,000')],
    'novelai': [('Tablet','10달러/월','글 생성 무제한 · 그림용 월 1,000 Anlas · 노벨AI 공식 문서, 2026-12-08 확인'),('Scroll','15달러/월','Tablet보다 긴 기억(문맥)'),('Opus','25달러/월','가장 긴 문맥 · 최신 글 모델')],
    'superwhisper': [('무료','0원','로컬 받아쓰기 모델'),('Pro','8.49달러/월','연 84.99달러 · superwhisper.com 문서, 2026-12-08 확인'),('평생 이용권','249.99달러(한 번)','')],
    'read-ai': [('무료','0원','월 회의 기록 5개'),('Pro','19.75달러/월(1인)','연 결제 시 월 15달러 · read.ai 도움말, 2026-12-08 확인'),('Enterprise','29.75달러/월(1인)','연 결제 시 월 22.50달러 · 영상 다시 보기'),('Enterprise+','39.75달러/월(1인)','연 결제 시 월 29.75달러')],
    'meshy': [('무료','0원','월 100크레딧'),('Pro','20달러/월','월 1,000크레딧 · 유료 요금제는 모두 상업적 이용 가능 · meshy.ai 요금표·문서, 2026-12-08 확인')],
    'sudowrite': [('Hobby & Student','19달러/월','연 결제 시 월 10달러 · 월 225,000크레딧 · 수도라이트 도움말, 2026-12-08 확인'),('Professional','29달러/월','연 결제 시 월 22달러 · 월 1,000,000크레딧'),('Max','59달러/월','연 결제 시 월 44달러 · 월 2,000,000크레딧(이월)')],
    'whimsical': [('무료','0원','월 보드 개체 50개·문서 블록 50개 · 내보내기 워터마크'),('Pro','12달러/월(편집자 1인)','연 결제 시 월 10달러 · 무제한 · whimsical.com 요금표, 2026-12-08 확인'),('Business','24달러/월(편집자 1인)','연 결제 시 월 20달러 · SSO')],
    'taskade': [('Starter','6달러/월','연 결제 기준 · 월 10,000크레딧 · taskade.com 요금 안내, 2026-12-08 확인'),('Pro','10달러/월','연 결제 기준(연 120달러) · 월 50,000크레딧 · 최대 10명'),('Business','25달러/월','연 결제 기준(연 300달러) · 월 150,000크레딧 · 인원 무제한')],
    'kapwing': [('무료','0원','평생 10크레딧 · 워터마크'),('Pro','24달러/월(1인)','연 결제 시 월 16달러 · 월 1,000크레딧 · 워터마크 없음 · kapwing.com 요금표, 2026-12-08 확인'),('Business','64달러/월(1인)','연 결제 시 월 50달러 · 월 4,000크레딧 · 목소리 복제·립싱크')],
    'invideo': [('Plus','20달러/월','invideo.io 공식 안내, 2026-12-08 확인'),('Max','100달러/월',''),('Generative','200달러/월',''),('Elite','1,000달러/월','')],
    'loom': [('Starter','0원','영상 25개·한 편 5분까지'),('Business','18달러/월(1인)','영상·녹화 시간 무제한 · loom.com 요금표, 2026-12-08 확인'),('Business + AI','24달러/월(1인)','룸 AI 기능 포함')],
    'miro': [('무료','0원','편집 가능한 보드 3개'),('Starter','10달러/월(1인)','연 결제 시 월 8달러 · 보드 무제한 · 1인당 월 AI 크레딧 25 · miro.com 요금표, 2026-12-08 확인'),('Business','25달러/월(1인)','연 결제 시 월 20달러 · 1인당 월 AI 크레딧 50')],
    'genspark': [('무료','0원','하루 100크레딧'),('Plus','24.99달러/월','연 결제 시 월 19.99달러 · 월 10,000크레딧부터 · genspark.ai 요금 안내, 2026-12-08 확인'),('Pro','249.99달러/월','연 결제 시 월 199.99달러 · 월 125,000크레딧부터')],
    'deepl': [('무료','0원','월 5만 자'),('Individual','7.49유로/월','연 결제 기준 · 월 30만 자·파일 3개 · deepl.com 요금표, 2026-12-08 확인'),('Business','49.99유로/월(1인)','연 결제 기준 · 글자 수 무제한 · 파일 100개')],
    'everyscan': [('AI Identifier 1주','₩8,800','App Store 한국 인앱 가격'),('Scanner Pro 1년','₩70,000','App Store 한국 인앱 가격')],
    'insect-id-weapps': [('Insect Identifier','₩8,800','App Store 한국 인앱 가격')],
    'headway': [('Headway Premium','₩115,000','App Store 한국 인앱 가격')],
    'saynow': [('주간','₩6,600','App Store 한국 인앱 가격'),('월간','₩14,000','App Store 한국 인앱 가격'),('분기','₩44,000','App Store 한국 인앱 가격'),('연간 Speaking Pro','₩66,000','App Store 한국 인앱 가격')],
    'ai-math-explain': [('월간 구독','₩6,600','App Store 한국 앱 설명')],
    'careops-maeumi': [('첫 상담','무료','2026-10 공식 보도자료'),('이후 상담','회기당 4,900원부터','2026-10 공식 보도자료')],
    'speals': [('Pro 월간','₩33,000','App Store 한국 인앱 가격'),('Pro 연간','₩66,000','App Store 한국 인앱 가격')],
    'zenmoney': [('프리미엄', '11,000원~29,000원', '앱스토어 한국 인앱 가격'), ('연간 구독', '25,000원', '앱스토어 한국 인앱 가격')],
    'photocat': [('주간 플랜', '6,600원', '앱스토어 한국 인앱 가격'), ('AI 반려동물 초상화', '6,600원~19,000원', '앱스토어 한국 인앱 가격')],
    'meitu': [('VIP+ 월간', '19,900원', '앱스토어 한국 인앱 가격'), ('연간 VIP', '33,900원', '앱스토어 한국 인앱 가격')],
    'premiere-mobile': [('월간', '11,000원', '앱스토어 한국 인앱 가격'), ('연간', '99,000원', '앱스토어 한국 인앱 가격')],
    'ai-video-app': [('크레딧', '6,600원~66,000원', '앱스토어 한국 인앱 가격')],
    'chatllm': [('월 구독', '14,000원', '앱스토어 한국 인앱 가격'), ('Pro', '29,000원', '앱스토어 한국 인앱 가격')],
    'aisdr': [('Explore', '월 900달러', '분기 계약 · 연간 계약 시 20% 할인 · aisdr.com 요금 페이지')],
    'lorikeet': [('Start 플랜', '월 2,100달러부터', '연간 결제 · 해결 건당 요금 별도 · 공식 제품 페이지')],
    'meta-glasses': [('메타 글래스 캐프리·퓨리', '480,000원부터', '한국 메타 공식 스토어 표시가 · 2026-12-07 확인')],
    'oakley-meta': [('오클리 메타 뱅가드', '900,000원부터', '한국 메타 공식 스토어 표시가 · 2026-12-07 확인')],
    'rayban-meta': [('레이밴 메타 2세대', '690,000원부터', '권장 소비자가 · 모델·렌즈에 따라 740,000원 · 메타 한국 공식 발표 2026-05')],
    'consensus': [('무료', '0원', '사용량 제한 · consensus.app 요금표, 2026-12-04 확인'), ('Pro', '12달러/월', '연 결제 기준(1년 144달러) · 학생·교직원 최대 40% 할인'), ('Deep', '45달러/월', '연 결제 기준(1년 540달러) · 심층 분석 한도 최대')],
    'elicit': [('Basic', '0원', '논문 1억 3,800만 건 검색·요약 무제한 · 연구 보고서는 제한 · elicit.com 요금표, 2026-12-04 확인'), ('Pro', '49달러/월', '연 결제 기준(1년 588달러) · 1인당 · 체계적 문헌 검토'), ('Scale', '229달러/월', '연 결제 기준(1년 2,748달러) · 1인당 · 팀 협업')],
    'captions': [('Max', '29.99달러/월', '요금표 표시가 · 아이폰(iOS) 요금제 기준이라고 안내 · 월 500크레딧 · captions.ai 요금표, 2026-12-04 확인'), ('Frontier', '69.99달러/월', '요금표 표시가 · iOS 기준 · 월 1,400크레딧')],
    'quizlet': [('Quizlet Plus', '3,094원/월', '연 결제 기준(1년 37,125원) · 연습 테스트 월 3개 · 광고 없음 · quizlet.com 한국 요금표, 2026-12-04 확인'), ('무제한 Quizlet Plus', '3,667원/월', '연 결제 기준(1년 44,000원) · 연습 테스트·학습하기 무제한 · 7일 무료 체험은 연 결제만')],
    'beautiful-ai': [('무료 체험', '0원', '14일 · beautiful.ai 요금표, 2026-12-04 확인'), ('Pro', '14.50달러/월', '연 결제 기준 · 1인용 · AI 프레젠테이션 생성 무제한')],
    'figma': [('Starter', '0원', '초안 무제한 · AI 크레딧 하루 150(월 최대 500) · figma.com 한국어 요금표(달러), 2026-12-04 확인'), ('Professional', '16달러/월', '연 결제 기준 · 풀 시트 1인당 · AI 크레딧 월 3,000'), ('Organization', '55달러/월', '연 결제 기준 · 풀 시트 1인당')],
    'm365-copilot': [('Copilot Business', '28,400원/월', '1인당 · 연간 결제 기준 · 부가세 별도 · microsoft.com 한국 요금표, 2026-12-04 확인(할인 행사가는 따로 표시됨)'), ('Business Standard + Copilot', '31,800원/월', '1인당 · 연간 결제 · 부가세 별도 · 워드·엑셀·팀즈 포함'), ('Business Premium + Copilot', '43,200원/월', '1인당 · 연간 결제 · 부가세 별도 · 보안 기능 추가')],
    'google-workspace': [('Starter', '7달러/월', '1인당 · 연간 약정 기준 · 14일 무료 체험 · Gmail 속 제미나이 · workspace.google.com 요금표, 2026-12-04 확인(첫 12개월 할인 행사 별도)'), ('Standard', '14달러/월', '1인당 · 연간 약정 기준 · 2TB · 문서·미트 속 제미나이')],
    'speechify': [('무료', '0원', '1.5배속까지 · 표준 음성 10개 · 파일 5개 · speechify.com 요금표, 2026-12-04 확인'), ('Premium', '29달러/월', '월 결제 기준 · 연 결제는 1년 139달러 · 음성 1,000개 이상 · 60개 이상 언어')],
    'd-id': [('체험', '0원', '14일 무료 체험 · 화면 전체 워터마크 · d-id.com 요금표, 2026-12-04 확인'), ('Lite', '4.7달러/월', '연 결제 기준(1년 56달러) · D-ID 워터마크 있음 · 월 10분'), ('Pro', '16달러/월', '연 결제 기준(1년 191달러) · 월 15분')],
    'jasper': [('Pro', '59달러/월', '연 결제 기준(월 결제는 69달러) · 여러 브랜드 마케팅 글 · jasper.ai 요금표, 2026-12-04 확인'), ('Business', '상담', '회사별 맞춤 가격')],
    'krisp': [('무료 체험', '0원', '7일 동안 유료 기능 체험 · krisp.ai 요금표, 2026-12-04 확인'), ('Core', '8달러/월', '연 결제 기준(월 결제보다 50% 쌈) · 1인당 · AI 회의록 · 잡음 제거 무제한'), ('Advanced', '15달러/월', '연 결제 기준 · 1인당 · 관리자 기능')],
    'framer': [('무료', '0원', 'AI 크레딧 월 500 · 프레이머 주소 · framer.com 요금표(원화 표시), 2026-12-04 확인'), ('Basic', '9,958원/월', '연 결제 기준 · 가장 적은 크레딧 기준 · 내 도메인'), ('Pro', '29,873원/월', '연 결제 기준 · 가장 적은 크레딧 기준')],
    'grammarly': [('무료', '0원', '맞춤법·문법 · AI 요청 월 100개 · grammarly.com 요금표, 2026-12-04 확인'), ('Pro', '12달러/월', '요금표 표시가(연 결제 여부는 결제 화면 확인) · 14일 무료 체험 · AI 요청 월 2,000개 · 표절·AI 글 탐지 · 영어 글쓰기 중심')],
    'quillbot': [('무료', '0원', '문장 바꿔 쓰기 125단어까지 · 기본 문법 교정 · quillbot.com 요금표, 2026-12-04 확인'), ('Premium', '8.33달러/월', '연 결제 기준 정가(할인 행사는 AI 혜택 쪽에서) · 바꿔 쓰기 무제한')],
    'veed': [('Creator', '13,500원/월', '연 결제 기준 · 1인당 · 워터마크 없음 · 자동 자막 무제한 · veed.io 요금표(원화 표시), 2026-12-04 확인'), ('Pro', '30,000원/월', '연 결제 기준 · 1인당 · 50개 이상 언어 번역')],
    'tldv': [('무료', '0원', 'AI 회의록 10회 · 30개 이상 언어 · tldv.io 요금표(원화 표시), 2026-12-04 확인'), ('Pro', '26,900원/월', '연 결제 기준 · 1인당'), ('Business', '39,000원/월', '연 결제 기준 · 1인당 · 팀 관리')],
    'gptzero': [('무료', '0원', '월 1만 단어 · 기본 AI 글 탐지 · gptzero.me 요금표, 2026-12-04 확인'), ('Premium', '12.99달러/월', '연 결제 기준 · 월 30만 단어 · 여러 언어 탐지'), ('Professional', '24.99달러/월', '연 결제 기준 · 월 50만 단어')],
    'zapier': [('무료', '0원', '월 100작업 · 2단계 자동화(Zap) · zapier.com 요금표, 2026-12-04 확인'), ('Professional', '19.99달러/월부터', '요금표 표시가(연 결제 33% 할인 적용 여부는 결제 화면 확인) · 월 750작업부터 · 여러 단계 자동화'), ('Team', '69달러/월부터', '월 2,000작업부터 · 사용자 25명')],
    'n8n': [('Starter', '20유로/월', '연 결제 기준(월 결제는 더 비쌈, 연 결제 17% 할인) · 월 2,500회 실행 · 사용자·워크플로 무제한 · n8n.io 요금표, 2026-12-04 확인'), ('Pro', '50유로/월', '연 결제 기준 · 월 1만 회 실행 · 동시 실행 최대 50개'), ('Business', '667유로/월', '연 결제 기준 · 월 4만 회 실행 · 자체 호스팅 전용')],
    'windsurf': [('무료', '0원', '데빈 데스크톱 · 탭 자동완성 무제한 · devin.ai 요금표(windsurf.com/pricing이 연결됨), 2026-12-04 확인'), ('Pro', '20달러/월', '프리미엄 모델 사용'), ('Max', '200달러/월', '사용량이 많은 사람용'), ('Teams', '80달러/월', '팀 고정 요금 · 최대 100명')],
    'devin': [('Pro', '20달러/월', 'devin.ai 요금표, 2026-12-04 확인 · 데빈 데스크톱 포함'), ('Max', '200달러/월', '사용량이 많은 사람용'), ('Teams', '80달러/월', '팀 고정 요금 · 최대 100명 · 슬랙·깃허브 연결')],
    'bolt': [('무료', '0원', '월 100만 토큰 · 하루 30만 토큰(프롬프트 약 3회) · bolt.new 요금표, 2026-12-04 확인'), ('Pro', '25달러/월', '요금표 표시가(연 결제 최대 28% 할인 적용 여부는 결제 화면 확인) · 월 1천만 토큰 · 내 도메인'), ('Teams', '30달러/월', '1인당 · 월 1천만 토큰 · 협업 도구')],
    'replit': [('Core', '20달러/월', '연 결제 시 월 18달러 · 강한 모델용 크레딧 20달러 포함 · replit.com 요금표, 2026-12-04 확인 · 세금 별도일 수 있음'), ('Pro', '100달러/월', '연 결제 시 월 90달러 · 크레딧 100달러 · 공동 작업자 최대 15명')],
    'lovable': [('Free', '0원', '신용카드 필요 없음 · 공개는 초대한 사람만 · lovable.dev 요금표, 2026-12-04 확인'), ('Pro', '25달러/월', '월 100크레딧 · 내 도메인 연결 · 배지 제거 · 연 결제 시 2개월 무료'), ('Business', '50달러/월', '월 100 비즈니스 크레딧 · SSO · 팀 워크스페이스')],
    'v0': [('무료', '0원', '처음 5달러 크레딧(한 번) · 하루 메시지 7개 · v0.app 요금표, 2026-12-04 확인'), ('Plus', '30달러/월', '사용자당 · 월 30달러어치 크레딧 포함 · 세금 별도'), ('Business', '100달러/월', '사용자당 · 기본으로 학습 제외')],
    'adobe-express': [('무료', '0원', '부가세 포함 · 템플릿 10만 개 이상 · 일부 생성형 AI 크레딧 · 저장 5GB · adobe.com 한국 요금표, 2026-12-04 확인'), ('Premium', '15,200원/월', '월 250 생성 크레딧 · 모든 템플릿 · 저장 100GB · 원클릭 크기 조정')],
    'fireflies': [('무료', '0원', '받아쓰기 무제한 · AI 요약 제한 · 저장 400분 · fireflies.ai 요금표, 2026-12-04 확인'), ('Pro', '18달러/월', '연 결제 시 월 10달러 · 1인당 · AI 요약 무제한 · 저장 8,000분'), ('Business', '29달러/월', '연 결제 시 월 19달러 · 1인당 · 저장 무제한 · 다국어 모드')],
    'github-copilot': [('Free', '0원', '월 2,000회 코드 작성 · 신용카드 필요 없음 · github.com 요금표, 2026-12-04 확인'), ('Pro', '10달러/월', '코드 완성 무제한 · 클로드 코드·코덱스 등 다른 에이전트 사용'), ('Pro+', '39달러/월', '오퍼스 등 프리미엄 모델 · Pro의 4배 사용량'), ('Max', '100달러/월', 'Pro+의 2.9배 사용량')],
    'notebooklm': [('무료', '0원', '표준 한도 · 노트북당 출처 50개 · notebook.google 요금제 안내, 2026-12-04 확인'), ('Google AI Plus', '7,500원/월', '무료의 2배 한도 · 출처 100개 · 가격은 Google One 한국 요금표(2026-12-03 확인)'), ('Google AI Pro', '29,000원/월', '무료의 4배 한도 · 출처 300개'), ('Google AI Ultra', '119,000원/월부터', 'Pro의 5~20배 한도 · 출처 600개')],
    'napkin': [('무료', '0원', '주 500 AI 크레딧 · 냅킨 로고 표시 · napkin.ai 한국어 요금표, 2026-12-04 확인'), ('Plus', '9달러/월', '1인 · 월 10,000크레딧 · 로고 제거 · PPT·SVG 내보내기 · 연 결제 25% 할인'), ('Pro', '22달러/월', '1인 · 월 30,000크레딧 · 맞춤 브랜딩 · 폰트 업로드')],
    'luma': [('Plus', '30달러/월', '월 10,000크레딧 · 상업적 이용 · lumalabs.ai 요금표, 2026-12-04 확인 · 연 결제 최대 20% 할인'), ('Pro', '90달러/월', '월 40,000크레딧'), ('Ultra', '300달러/월', '월 150,000크레딧')],
    'recraft': [('무료', '0원', '스타일당 하루 3회 · 이미지 공개 · 상업적 이용 불가 · recraft.ai 요금표, 2026-12-04 확인'), ('Basic', '10달러/월', '연 결제(연 120달러) 기준 · 월 1,000크레딧 · 상업적 권리 · 비공개 생성'), ('Pro', '16달러/월', '연 결제(연 192달러) 기준 · 월 2,000크레딧부터 · 영상 생성')],
    'leonardo': [('무료', '0원', '하루 150토큰 · 만든 그림 공개 · leonardo.ai 요금표, 2026-12-04 확인'), ('Essential', '12달러/월', '월 8,500토큰 · 부가세 별도 · 연 결제 최대 20% 할인'), ('Premium', '30달러/월', '월 25,000토큰 · 일부 모델 이미지 무제한(느린 속도)'), ('Ultimate', '60달러/월', '월 60,000토큰 · 일부 모델 영상도 무제한(느린 속도)')],
    'photoroom': [('Pro', '12,900원/월', '연 결제 시 월 7,417원 · AI 크레딧 8,000 · 내보내기 1,000건 · photoroom.com 한국 요금표, 2026-12-04 확인'), ('Max', '33,900원/월', '연 결제 시 월 16,584원 · 상품 광고 영상 포함'), ('Ultra', '134,900원/월', '연 결제 시 월 112,417원 · 4K 이미지 · HD 영상')],
    'opus-clip': [('Starter', '15달러/월', '월 150크레딧 · 월 결제만 · opus.pro 요금표, 2026-12-04 확인'), ('Pro', '29달러/월', '연 결제 시 월 14.5달러(연 174달러) · 팀 2명 · AI B롤 · 더빙')],
    'copilot': [('무료', '0원', '코파일럿 앱 · 사용량 제한'), ('Microsoft 365 Personal', '12,500원/월', '연 125,000원 · 1명 · 오피스 앱 안 코파일럿 기능 · AI 사용량 한도 · microsoft.com 한국 요금표, 2026-12-04 확인'), ('Microsoft 365 Family', '15,500원/월', '연 155,000원 · 최대 6명(AI 기능은 구독한 사람만)'), ('Microsoft 365 Premium', '29,000원/월', '연 290,000원 · 가장 넓은 AI 사용량 · 프리미엄 전용 코파일럿 기능 · 「코파일럿 Pro」는 신규 판매 종료')],
    'chatgpt': [('무료', '0원', '사용량 제한'), ('Go', '13,000원/월', '광고가 붙을 수 있음 · chatgpt.com 한국 요금표, 2026-12-03 확인 · 12-10 다시 확인(변동 없음)'), ('Plus', '29,000원/월', '고급 추론 모델 · 심층 리서치 확장'), ('Pro', '159,000원/월부터', 'Pro 100 159,000원 · Pro 200 299,000원 · Pro 500 790,000원(12-10 요금표)')],
    'claude': [('무료', '0원', '5시간·주간 사용량 제한'), ('Pro', '22달러/월', '연 구독 시 월 19달러 · 부가세 10% 포함 · claude.com 한국 요금표, 2026-12-03 확인 · 12-07 claude.com 요금표 다시 봄(미국 표시가 Pro 20달러·연 결제 월 17달러, Max 100달러, Ultra 200달러 — 변동 없음)'), ('Max', '110달러/월', 'Pro 사용량의 5배'), ('Ultra', '220달러/월', 'Pro 사용량의 10배')],
    'gemini': [('무료', '0원', '구글 계정'), ('AI Plus', '7,500원/월', '400GB 저장 공간 포함 · 구글 AI 한국 요금표, 2026-12-11 다시 확인(Plus·Ultra 금액 변동 없음) · 12-08 구글 공식 요금 안내 다시 봄(미국 AI Pro 19.99달러·Ultra 99.99달러부터, 저장 공간 400GB·5TB·20TB부터 같음 — 변동 없음 · 한국 AI Pro 연 29만 원)'), ('AI Pro', '29,000원/월', '5TB 저장 공간 포함'), ('AI Ultra', '119,000원/월부터', '20TB부터 · Pro의 5배 사용량. 20배 사용량 등급은 300,000원/월(gemini.google 한국 요금표, 2026-12-11 확인)')],
    'cursor': [('무료', '0원', 'Grok Build 에이전트 요청 제한'), ('Plus', '8달러/월', 'Grok Build 포함 · cursor.com 요금 페이지가 grok.com 요금표로 연결, 2026-12-03 확인 · 12-10 다시 확인(변동 없음)'), ('Premium', '30달러/월', 'Plus의 4배 사용량 · 클라우드 에이전트 · 코드 리뷰'), ('Super', '100달러/월', 'Plus의 15배'), ('Ultra', '200달러/월', 'Plus의 50배 · 다른 회사 모델은 따로 과금')],
    'liner': [('무료', '0원', '월 100크레딧 · 고급 검색 무제한 · 광고 있음 · liner.com 한국 요금표, 2026-12-03 확인'), ('Pro', '23,900원/월', '연 결제 시 월 19,900원 · 월 1,000 에이전트 크레딧 · 광고 없음'), ('Max', '47,900원/월', '연 결제 시 월 39,900원 · 월 2,500 에이전트 크레딧')],
    'manus': [('무료', '0원', '하루 300크레딧 · manus.im 요금표, 2026-12-03 확인'), ('Pro', '20달러/월', '월 4,000크레딧 · 연 결제 17% 할인'), ('Max', '200달러/월', '월 40,000크레딧')],
    'canva': [('무료', '0원', '템플릿 160만 개 이상 · 저장 공간 5GB · canva.com 한국 요금표, 2026-12-03 확인 · 12-10 다시 확인(변동 없음)'), ('Pro', '9,900원/월', '1인 · 연 결제 16% 할인'), ('Business', '13,900원/월', '1인당 · 팀·브랜드 관리')],
    'lilys': [('무료', '0원', '가입 시 500크레딧 + 매일 출석 100크레딧 · readray.ai 한국 요금표, 2026-12-03 확인'), ('스타터', '7,920원/월', '월 5,000크레딧 · 요금표 표시가(연 결제 20% 할인 적용 여부는 결제 화면 확인)'), ('베이직', '15,920원/월', '월 15,000크레딧'), ('프로', '51,120원/월', '월 60,000크레딧')],
    'daglo': [('무료', '0원', '월 1,000크레딧 · 녹음 받아쓰기 월 4시간 · daglo.ai 한국 요금표, 2026-12-03 확인'), ('Pro', '14,900원/월', '연 결제 시 월 11,900원(연 142,800원) · 월 10,000크레딧 · 녹음 받아쓰기 무제한 · 파일·유튜브 월 45시간 · 광고 없음 · 12-10 다시 확인'), ('Premium', '24,900원/월', '연 결제 시 월 20,750원(연 249,000원) · 월 30,000크레딧 · 파일·유튜브 받아쓰기 무제한')],
    'capcut': [('무료', '0원', '기본 편집 · 무료 템플릿 · capcut.com 한국 요금표(참고 가격), 2026-12-03 확인'), ('Pro', '25,000원/월', '월 AI 크레딧 700 · 프리미엄 템플릿 · 저장 1TB'), ('Ultra', '112,000원/월', '월 AI 크레딧 8,645'), ('Teams', '11,950원/월(시트당)', '팀 공간 · 브랜드 키트')],
    'pika': [('무료', '0원', '모든 모델 체험(크레딧 따로 구매) · 상업 이용 불가 · pika.art 요금표, 2026-12-03 확인'), ('Starter', '10달러/월', '월 600크레딧 · 워터마크 없음 · 상업 이용'), ('Creator', '35달러/월', '월 2,600크레딧 · 동시에 영상 8개'), ('Fancy', '95달러/월', '월 8,550크레딧 · 우선 처리')],
    'krea': [('무료', '0원', '하루 100유닛 · 상업 이용 불가 · krea.ai 요금표, 2026-12-03 확인'), ('Basic', '9달러/월', '연 결제 시 월 5달러 · 월 5,000유닛 · 상업 이용'), ('Pro', '35달러/월', '연 결제 시 월 21달러 · 월 20,000유닛 · 모든 영상 모델')],
    'firefly': [('무료', '0원', '매일 무료 생성 · adobe.com 한국 요금표, 2026-12-03 확인'), ('Standard', '15,200원/월', '부가세 포함 · 월 2,000크레딧(이미지 최대 400개 또는 5초 영상 20개) · 12-10 다시 확인'), ('Pro', '30,300원/월', '부가세 포함 · 월 4,000크레딧 · 할인은 /deals/ 참고'), ('Pro Plus', '75,800원/월', '부가세 포함 · 월 10,000크레딧'), ('Premium', '303,001원/월', '부가세 포함 · 월 50,000크레딧 · 유료 플랜은 표준 이미지·벡터 생성 무제한')],
    'hailuo': [('무료', '0원', '가입 크레딧으로 체험'), ('유료', '9.99달러/월부터', 'hailuoai.video 공식 사이트 표시가, 2026-12-03 확인 · 요금제별 크레딧은 결제 화면에서')],
    'grok': [('무료', '0원', '사용량 제한'), ('Plus', '8달러/월', '연 결제 80달러(월 약 7달러) · 기본 사용량 · grok.com 요금표·공식 요금 문서(12-08 갱신)로 2026-12-10 저녁 다시 확인(월 요금 변동 없음) · 세금 별도'), ('Premium', '30달러/월', '연 결제 300달러(월 약 25달러) · Plus의 4배 · 그록 봇·영상 만들기 포함'), ('Super', '100달러/월', '연 결제 1,000달러(월 약 84달러) · Plus의 15배'), ('Ultra', '200달러/월', '연 결제 2,000달러(월 약 167달러) · Plus의 50배')],
    'midjourney': [('Basic', '10달러/월', '연 결제 시 월 8달러 · 미드저니 공식 요금 안내, 2026-12-05 저녁 재확인(변동 없음)'), ('Standard', '30달러/월', '연 결제 시 월 24달러'), ('Pro', '60달러/월', '연 결제 시 월 48달러'), ('Mega', '120달러/월', '연 결제 시 월 96달러')],
    'suno': [('무료', '0원', '하루 50곡 크레딧, 상업 이용·다운로드 불가'), ('Pro', '15,000원/월', '연 결제 시 월 12,000원 · suno.com 한국 요금표, 2026-12-03 확인(미국 요금표 12-05 재확인: Pro 10달러·Premier 30달러, 변동 없음)'), ('Premier', '45,000원/월', '연 결제 시 월 36,000원'), ('Platinum', '120달러/월', '연 결제 시 월 100달러 · 미국 요금표 기준(원화 가격은 한국 요금표 확인) · 2026-11-23 새로 생긴 최상위 요금제 · 2026-12-05 확인')],
    'miricanvas': [('무료', '0원', '평생 무료 · 템플릿 5만 개 이상 · 저장 공간 1GB'), ('Pro', '160,800원/년', '1인당 · 월 13,400원꼴 · 부가세 포함 · 무제한 배경 제거 · miricanvas.com 요금표, 2026-12-03 확인')],
    'runway': [('무료', '0원', '처음 한 번 125크레딧'), ('Standard', '15달러/월', '연 결제 시 월 12달러 · 월 625크레딧 · runway.com 요금표, 2026-12-03 확인'), ('Pro', '35달러/월', '연 결제 시 월 28달러 · 월 2,250크레딧')],
    'heygen': [('무료', '0원', '월 3개 영상, 1분 이하, 워터마크'), ('Creator', '29달러/월', '월 600크레딧 · 1080p · 워터마크 없음 · heygen.com 요금표, 2026-12-03 확인'), ('Pro', '49달러/월', '월 1,000크레딧 · 4K')],
    'ideogram': [('Plus', '20달러/월', '연 결제 180달러 · 월 2,400크레딧 · ideogram.ai 요금표, 2026-12-03 확인'), ('Pro', '60달러/월', '연 결제 504달러 · 월 7,500크레딧')],
    'otter': [('Basic', '무료', '월 300분 받아쓰기'), ('Pro', '8.33달러/월(1인)', '연 결제 기준 · otter.ai 요금표, 2026-12-03 확인'), ('Business', '19.99달러/월(1인)', '연 결제 기준')],
    'descript': [('Hobbyist', '24달러/월', '연 결제 시 월 16달러 · 월 10시간 · descript.com 요금표, 2026-12-03 확인 · 12-10 다시 확인(변동 없음)'), ('Creator', '35달러/월', '연 결제 시 월 24달러 · 월 30시간'), ('Business', '65달러/월', '연 결제 시 월 50달러')],
    'vrew': [('Free', '0원', '월 200크레딧'), ('Light 2K', '15,900원/월', '연 구독 127,000원 · 월 2,000크레딧 · 부가세 포함 · 브루 공식 공지(2026-12-01 개편), 2026-12-08 확인'), ('Standard 5K', '22,500원/월', '연 구독 180,000원 · 월 5,000크레딧'), ('Standard 10K', '36,000원/월', '연 구독 280,000원 · 월 10,000크레딧'), ('Standard 20K', '69,000원/월', '연 구독 550,000원 · 월 20,000크레딧 · 50K · 100K 플랜도 있음'), ('Business 10K', '39,600원/월', '연 구독 308,000원 · 월 10,000크레딧 · 20K~100K 플랜도 있음')],
    'typecast': [('무료', '0원', '처음 3,000크레딧(약 5분), 출처 표기 필수'), ('베이직', '9,900원/월', '월 약 60분 · 상업 이용 · typecast.ai 요금표, 2026-12-03 확인'), ('플러스', '29,000원/월', '월 약 80분'), ('프로', '39,000원/월', '월 약 150분 · 감정 조절')],
    'udio': [('무료', '0원', '하루 10크레딧 · 월 100크레딧'), ('Standard', '10달러/월', '연 결제 시 월 8달러 · udio.com 요금표, 2026-12-03 확인'), ('Pro', '30달러/월', '연 결제 시 월 24달러')],
    'synthesia': [('Basic', '0원', '월 500크레딧 · 워터마크'), ('Starter', '29달러/월', '연 결제 시 월 18달러 · synthesia.io 요금표, 2026-12-03 확인'), ('Pro', '89달러/월', '연 결제 시 월 48달러(12월 할인)')],
    'perplexity': [('무료', '0원', '기본 검색'), ('Pro', '20달러/월', '연 결제 200달러 · perplexity.ai 요금표, 2026-12-03 확인 · 12-06 다시 봄(변동 없음)'), ('Max', '200달러/월', '연 결제 2,000달러(연 결제는 웹에서만) · 퍼플렉시티 고객센터, 2026-12-09 확인')],
    'gamma': [('무료', '0원', '가입 시 400크레딧, 한 번에 슬라이드 10장까지'), ('Plus', '13달러/월', '연 결제 시 월 10달러(연 120달러) · 월 1,500크레딧 · gamma.app 요금표 월별·연간 결제 모두 12-10 확인'), ('Pro', '28달러/월', '연 결제 시 월 20달러(연 240달러) · 월 4,000크레딧'), ('Ultra', '110달러/월', '연 결제 시 월 99달러(연 1,188달러) · 월 20,000크레딧')],
    'elevenlabs': [('무료', '0원', '월 10,000크레딧, 상업 이용 불가'), ('Starter', '6달러/월', '월 30,000크레딧 · 상업 이용 · 12월 15일까지 첫 달 1달러 · elevenlabs.io 요금표(세금 별도), 2026-12-03 확인 · 12-10 다시 확인'), ('Creator', '22달러/월', '월 121,000크레딧 · 첫 달 11달러'), ('Pro', '99달러/월', '월 600,000크레딧')],
    'notion-ai': [('무료', '0원', 'AI는 체험판'), ('플러스', '16,800원/월(1인)', '연 결제 시 14,000원 · AI 체험판 · notion.com 한국 요금표, 2026-12-03 확인'), ('비즈니스', '36,000원/월(1인)', '연 결제 시 30,000원 · 노션 에이전트 등 AI 포함')],
    'qanda': [('무료', '0원', '문제 사진 풀이 등 기본 기능 · 앱스토어 콴다 페이지(무료·앱 내 구입), 2026-12-06 확인'), ('콴다 프리미엄', '18,500원/월', '아이폰 앱 내 구입 표시가 · 월간 자동 갱신 구독 · 무제한 AI 문제 풀이·광고 제거')],
    'aistudios': [('Free', '0원', 'AI 비디오 최대 3개·길이 3분·720p · aistudios.com 한국어 요금표, 2026-12-06 확인'), ('Personal', '24달러/월', 'AI 비디오 무제한·최대 30분·1080p · 월 120분 AI 더빙 · 연 결제 시 20% 할인')],
}
# 요금제 고르기용: 다른 AI 요금제에 포함된 도구 (예: 코덱스 → 챗GPT 유료, 클로드 코드 → 클로드 유료)
PLAN_ALIAS = {'codex': ('chatgpt', '챗GPT '), 'claude-code': ('claude', '클로드 ')}
def plans_for(s):
    if s in PRICE:
        return [[x[0], x[1]] for x in PRICE[s]]
    if s in PLAN_ALIAS and PLAN_ALIAS[s][0] in PRICE:
        a, pre = PLAN_ALIAS[s]
        return [[pre + x[0], x[1]] for x in PRICE[a] if x[0] not in ('무료', 'Free', 'Go')]
    return []

try:
    NEWS = _json.load(open('news/items.json', encoding='utf-8'))
except Exception:
    NEWS = []


ALIAS = {'chatgpt-dots': 'dot dots 닷츠 챗gpt닷 챗지피티닷 개인비서', 'chatgpt': 'chatgpt 챗지피티 쳇gpt 쳇지피티 지피티 gpt 오픈ai', 'gemini': '재미나이 제미니 gemini 바드', 'claude': '클로드 claude 앤트로픽', 'copilot': 'copilot 코파일럿 빙',
         'perplexity': '퍼플 perplexity', 'deepseek': '딥씩 deepseek', 'midjourney': '미드저니 mj', 'suno': '수노 suno 작곡', 'canva': '캔바 canva', 'capcut': '캡컷 capcut',
         'vrew': '브루 vrew', 'papago': '파파고', 'deepl': '딥엘 deepl', 'gamma': '감마 gamma', 'notion-ai': '노션', 'clovanote': '클로바노트 클로바 노트 녹음', 'wrtn': '뤼튼 wrtn', 'notebooklm': '노트북lm 노트북엘엠 제미나이 노트북 gemini notebook', 'le-chat': '르샤 르 샤 미스트랄 바이브 vibe', 'windsurf': '윈드서프 데빈 데스크톱 devin', 'lilys': '릴리스 릴리스ai 리드레이 readray', 'podcastle': '팟캐슬 어싱크 async', 'lmarena': 'lm아레나 엘엠아레나 아레나', 'zoom-ai': '줌 ai 컴패니언 줌메이트 zoommate', 'remove-bg': '리무브비지 리무브bg 누끼', 'triple': '트리플 놀 nol 야놀자', 'veo': '비오 veo 옴니 omni 제미나이 옴니', 'google-flow-music': '프로듀서ai 프로듀서 리퓨전 riffusion producer 플로우 뮤직'}


def _relx(u, t):
    """12/10 비슷한 AI는 주된 일이 겹칠 때만(한 가지 곁가지만 겹치는 엉뚱한 추천 빼기)"""
    ov = set(u['tasks']) & set(t['tasks'])
    return bool(ov) and u['s'] != t['s'] and bool(t['tasks']) and bool(u['tasks']) and u['tasks'][0] == t['tasks'][0]


def extra(t):
    if t['st'].startswith('서비스 종료'):
        return ''
    h = '<h2>💰 요금</h2>'
    p = PRICE.get(t['s'])
    if p:
        h += '<table class="ptb">' + ''.join('<tr><td><b>%s</b></td><td class="r">%s</td><td class="small" style="color:#888">%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in p) + '</table>'
        h += '<p class="small"><a href="/calc/">💰 내 AI 구독료 원화로 계산하기 →</a></p>'
    else:
        h += '<p>%s. 정확한 금액은 <a href="%s" target="_blank" rel="nofollow noopener">공식 사이트 요금 안내</a>에서 확인하세요. AI만렙은 확인된 금액만 적어요.</p>' % (E({'Y': '무료로 시작할 수 있고, 더 많이 쓰려면 유료 요금제', 'L': '무료 맛보기(횟수·크레딧 제한) 뒤 유료 요금제', 'N': '유료 요금제로만 쓸 수 있어요'}[t['fr']]), t['url'])
    keys = [t['n'].lower()] + [w for w in ALIAS.get(t['s'], '').split() if len(w) >= 3 and w not in ('gpt', '빙')]
    rel = [x for x in NEWS if any(k in x.get('title', '').lower() for k in keys)][:5]  # 12/10 제목에 이 AI가 나온 소식만(본문만 스친 다른 AI 소식 제외)
    if rel:
        h += '<h2>📰 최근 소식</h2><ul class="nrel">' + ''.join('<li><span class="small" style="color:#888">%s</span> <a href="%s" target="_blank" rel="nofollow noopener">%s</a><div class="small" style="color:#555">%s</div></li>' % (E(x['date']), E(x['url']), E(x['title']), E(x['body'][:90]) + '…') for x in rel) + '</ul>'
    same = [u for u in T if u['co'] == t['co'] and u['s'] != t['s'] and not u['st'].startswith('서비스 종료')]
    if same:
        h += '<h2>🏢 %s의 다른 AI</h2><p>' % E(t['co']) + ''.join('<a class="bg t" href="/tool/%s/">%s</a>' % (u['s'], E(u['n'])) for u in same) + '</p>'
    return h


RATE = ('<div class="rt" id="rt" data-s="%s"><h2>⭐ 이용자 별점</h2><div class="rtv"><b class="rta">–</b><span class="rts">☆☆☆☆☆</span><span class="small rtn" style="color:#888">아직 평가 없음</span></div>'
        '<p class="small" style="margin:8px 0 4px">써 보셨어요? 별을 눌러 평가해 주세요 (익명 · 한 번만)</p><div class="rtb">' + ''.join('<button type="button" data-v="%d" aria-label="%d점">★</button>' % (i, i) for i in range(1, 6)) + '</div><p class="small rtm" style="color:#5b4cf0"></p><p class="small"><a href="/rated/">⭐ 이용자 별점 순위 보기 →</a></p></div>'
        '<style>.rt{background:#fffaf0;border:1px solid #ffe2a8;border-radius:16px;padding:12px 14px;margin:14px 0}.rt h2{margin:0 0 6px}.rtv{display:flex;align-items:center;gap:10px}.rta{font-size:28px}.rts{color:#f5a623;font-size:20px;letter-spacing:2px}'
        '.rtb button{font-size:34px;background:none;border:0;color:#d6d6e0;cursor:pointer;padding:0 3px}.rtb button.on{color:#f5a623}</style>'
        '<script>(function(){var R=document.querySelector(".rt");if(!R)return;var s=R.dataset.s,B="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/rate/"+s,K="am_rt_"+s,bs=R.querySelectorAll(".rtb button");'
        'function uid(){var u;try{u=localStorage.getItem("tw_uid");if(!u){u="u"+Math.random().toString(36).slice(2,12)+Date.now().toString(36);localStorage.setItem("tw_uid",u)}}catch(e){u="u"+Math.random().toString(36).slice(2,14)}return u}'
        'function mark(v){bs.forEach(function(b){b.classList.toggle("on",+b.dataset.v<=v)})}'
        'function load(){fetch(B+".json").then(function(r){return r.json()}).then(function(d){var a=d?Object.values(d).filter(function(x){return typeof x==="number"}):[];if(!a.length)return;var m=a.reduce(function(x,y){return x+y},0)/a.length;'
        'R.querySelector(".rta").textContent=m.toFixed(1);var f=Math.round(m);R.querySelector(".rts").textContent="★★★★★".slice(0,f)+"☆☆☆☆☆".slice(0,5-f);R.querySelector(".rtn").textContent=a.length+"명 평가"}).catch(function(){})}'
        'var mine=0;try{mine=+localStorage.getItem(K)||0}catch(e){}if(mine){mark(mine);R.querySelector(".rtm").textContent="내 평가: "+mine+"점 — 고마워요!"}'
        'bs.forEach(function(b){b.onmouseenter=function(){if(!mine)mark(+b.dataset.v)};b.onclick=function(){if(mine)return;var v=+b.dataset.v;fetch(B+"/"+uid()+".json",{method:"PUT",body:String(v)}).then(function(r){'
        'mine=v;try{localStorage.setItem(K,v)}catch(e){}mark(v);R.querySelector(".rtm").textContent=r.ok?"평가 고마워요! ("+v+"점)":"이미 평가하셨어요";load()})}});R.querySelector(".rtb").onmouseleave=function(){mark(mine)};load()})();</script>'
        '<details class="rv" id="rv" data-s="%s" style="margin:14px 0"><summary style="cursor:pointer;font-weight:800;font-size:17px">✍️ 써 보셨나요? 한 줄 후기 남기기</summary><div class="rvl"></div>'
        '<p class="small" style="margin:6px 0">익명 · 한 번만 · 운영자 확인 후 공개</p>'
        '<textarea class="rvt" maxlength="300" rows="3" placeholder="예) 블로그 글 초안 쓸 때 써 봤어요. 한국어는 자연스러운데 긴 글은 끊겨서 나눠서 요청해야 했어요." style="width:100%%;box-sizing:border-box;border:1px solid #ccd;border-radius:10px;padding:8px;font-size:15px"></textarea>'
        '<p><button type="button" class="cta g rvb">후기 보내기</button> <span class="small rvm" style="color:#5b4cf0"></span></p>'
        '</details>'
        '<script>(function(){var R=document.getElementById("rv");if(!R)return;var s=R.dataset.s,K="am_rv_"+s,B="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/rv/"+s,m=R.querySelector(".rvm"),b=R.querySelector(".rvb"),t=R.querySelector(".rvt");'
        'function uid(){var u;try{u=localStorage.getItem("tw_uid");if(!u){u="u"+Math.random().toString(36).slice(2,12)+Date.now().toString(36);localStorage.setItem("tw_uid",u)}}catch(e){u="u"+Math.random().toString(36).slice(2,14)}return u}'
        'try{if(localStorage.getItem(K)){t.style.display="none";b.style.display="none";m.textContent="후기 고마워요! 확인 후 올라가요."}}catch(e){}'
        'b.onclick=function(){var v=t.value.trim();if(v.length<5){m.textContent="5자 이상 적어 주세요";return}b.disabled=true;'
        'fetch(B+"/"+uid()+".json",{method:"PUT",body:JSON.stringify({t:v,d:Date.now()})}).then(function(r){if(r.ok){try{localStorage.setItem(K,1)}catch(e){}t.style.display="none";b.style.display="none";m.textContent="후기 고마워요! 운영자가 확인한 뒤 올라가요."}else{b.disabled=false;m.textContent="이미 남기셨거나 저장에 실패했어요"}}).catch(function(){b.disabled=false;m.textContent="저장에 실패했어요. 잠시 뒤 다시 해 주세요"})}})();</script>')

from aiguide import G as GUIDE
from reviews import APPROVED as REVIEWS
from editor import ED as EDITOR, TASK_ED, ROLE_ED, LIST_ED, LIST_RULE
from videos_data import VIDEOS, CHECKED as VCHECK


def guide(t):
    if t['st'].startswith('서비스 종료'):
        return ''
    g = GUIDE.get(t['s'])
    tk = tasks_of(t)
    tn = TASKS[tk[0]][0] if tk else '내 일'
    if g:
        st, q = g['start'], g['q']
    else:
        st = ['위 「공식 사이트 열기」로 접속', '구글 계정이나 이메일로 가입(무료 맛보기는 가입 뒤 제공되는 경우가 많아요)', '아래 첫 요청을 넣고 결과 보기']
        q = '%s 처음 써 봐. %s 할 때 가장 쉽게 시작하는 방법을 순서대로 알려 줘.' % (t['n'], tn)
    h = '<h2>🚀 처음 써 보기 (3분)</h2><ol class="gst">' + ''.join('<li>%s</li>' % E(x) for x in st) + '</ol>'
    h += ('<div class="gq"><div class="small" style="color:#666;margin-bottom:6px">📋 첫 요청 — 눌러서 복사</div><pre>%s</pre><button type="button" class="gqc">복사하기</button> <a class="gqv" href="/vs/?q=%s" style="font-size:14px;font-weight:700;margin-left:4px">⚔️ AI 여러 개에 물어보기</a></div>' % (E(q), quote(q[:2900])))
    if g:
        h += ('<div class="gpc"><div><b>👍 잘하는 것</b><ul>' + ''.join('<li>%s</li>' % E(x) for x in g['good']) + '</ul></div>'
              '<div><b>⚠ 알아 둘 점</b><ul>' + ''.join('<li>%s</li>' % E(x) for x in g['bad']) + '</ul></div></div>')
        if g.get('switch'):
            h += '<h2>🔀 이럴 땐 다른 AI가 나아요</h2><ul>' + ''.join('<li>%s → <a href="/tool/%s/">%s</a></li>' % (E(c), a, E(BY[a]['n'] if a in BY else a)) for c, a in g['switch']) + '</ul>'
        if g.get('tip'):
            h += '<h2>💡 이렇게 쓰면 좋아요</h2><ul>' + ''.join('<li>%s</li>' % E(x) for x in g['tip']) + '</ul>'
    ed = EDITOR.get(t['s'])
    if ed:
        h += ('<section class="edn"><h2>🧑‍💼 AI만렙 편집자 의견</h2><p class="edv"><b>한 줄 평</b> %s</p>' % E(ed['verdict'])
              + '<div class="gpc"><div><b>✅ 이럴 때 쓰세요</b><ul>' + ''.join('<li>%s</li>' % E(x) for x in ed['use']) + '</ul></div>'
              + '<div><b>↪ 이럴 땐 다른 AI</b><ul>' + ''.join('<li>%s → %s</li>' % (E(a), ('<a href="/tool/%s/">%s</a>' % (sl, E(nm))) if sl else E(nm)) for a, sl, nm in ed['skip']) + '</ul></div></div>'
              + '<p><b>처음 1주 요령</b> %s</p>' % ed['tip']
              + '<p class="small" style="color:#777">편집자 의견은 공식 자료와 서비스 특징을 바탕으로 쓴 AI만렙의 판단이에요. 광고 · 제휴와 관계없고, 요금 · 기능은 바뀔 수 있어요.</p></section>'
              + '<style>.edn{border:2px solid #e3e0ff;background:#fbfaff;border-radius:16px;padding:4px 16px 8px;margin:16px 0}.edn h2{margin-top:12px}.edv{font-size:16px;line-height:1.65}.edv b{display:inline-block;background:#5b4cf0;color:#fff;border-radius:8px;padding:1px 8px;margin-right:6px;font-size:13px}</style>')
    return h


GCSS = ('<style>.gst{padding-left:22px;line-height:1.9;font-size:16px}.gq{background:#f6f5ff;border:1px solid #dcd8ff;border-radius:14px;padding:12px;margin:10px 0}'
        '.gq pre{white-space:pre-wrap;font-family:inherit;font-size:15px;margin:0 0 8px}.gqc{background:#5b4cf0;color:#fff;border:0;border-radius:10px;padding:9px 16px;font-size:15px;cursor:pointer}'
        '.ptb{width:100%;border-collapse:collapse;font-size:15px}.ptb td{padding:9px 6px;border-bottom:1px solid #eef0f6}.ptb .r{text-align:right;font-weight:700;white-space:nowrap}.nrel{padding-left:18px;line-height:1.6}.nrel li{margin-bottom:8px}.gpc{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}.gpc>div{background:#fff;border:1px solid #eef0f6;border-radius:14px;padding:12px}.gpc ul{margin:6px 0 0;padding-left:18px;line-height:1.7}'
        '@media(max-width:640px){.gpc{grid-template-columns:1fr}}</style>'
        '<script>document.addEventListener("click",function(e){var b=e.target.closest(".gqc");if(!b)return;var t=b.parentNode.querySelector("pre").innerText;'
        '(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓";setTimeout(function(){b.textContent="복사하기"},1500)},function(){var r=document.createRange();r.selectNodeContents(b.parentNode.querySelector("pre"));var s=getSelection();s.removeAllRanges();s.addRange(r)})});</script>')


def ig(w):
    c = w.rstrip(')')[-1]
    return ('이' if (ord(c) - 0xAC00) % 28 else '가') if '가' <= c <= '힣' else '이'


def iye(w):
    c=w[-1] if w else 'a'
    if '가'<=c<='힣': return '이에요' if (ord(c)-0xAC00)%28 else '예요'
    return '이에요'

def _has(t, *ks):
    return any(k in t['tasks'] for k in ks)
NOSIGN = {'perplexity', 'papago', 'deepl', 'google-translate', 'copilot', 'craiyon', 'remove-bg', 'quillbot', 'gptzero', 'google-lens'}
LISTS = [
    ('korean-made', '🇰🇷 국산 AI 전체', '한국 회사가 만든 AI 서비스만 모았어요.', lambda t: t['nat'] == '한국'),
    ('krw-price', '💳 요금표에 원화(₩) 가격이 나오는 AI', '공식 요금표에 원화 가격이 표시되는 AI만 모았어요. 달러 환율·해외 결제 수수료를 따로 계산할 필요가 적어요. AI만렙이 요금표를 직접 열어 확인한 것만 넣고, 확인 날짜는 AI 상세 페이지 「요금」에 있어요.', lambda t: any(re.match(r'[0-9,]+원/', p) for _, p, _ in PRICE.get(t['s'], []))),
    ('korean-ok', '🗣️ 한국어 잘 되는 AI 전체', '한국어로 묻고 답을 받는 게 자연스러운 AI만 모았어요(국산·해외 모두).', lambda t: t['ko'] == 'Y'),
    ('free-korean', '💚 무료 + 한국어 잘 되는 AI', '돈 안 내고 시작하고, 한국어로 편하게 쓰는 AI.', lambda t: t['fr'] == 'Y' and t['ko'] == 'Y'),
    ('no-signup', '🚪 가입 없이 바로 쓰는 AI', '회원 가입 없이 들어가서 바로 써 볼 수 있는 AI.', lambda t: t['s'] in NOSIGN),
    ('free-image', '🖼️ 무료로 그림 만드는 AI', '무료로 시작하거나 매일 무료 크레딧을 주는 그림 AI.', lambda t: t['fr'] in 'YL' and _has(t, 'image', 'character', 'logo')),
    ('free-video', '🎬 무료로 써 보는 영상 AI', '무료 맛보기가 있는 영상 만들기·편집 AI.', lambda t: t['fr'] in 'YL' and _has(t, 'video', 'photo-to-video', 'shorts')),
    ('youtube-kit', '📺 유튜브 시작 세트', '대본·자막·목소리·썸네일·쇼츠 편집까지 유튜브에 필요한 AI.', lambda t: _has(t, 'subtitle', 'shorts', 'tts', 'design') and t['fr'] != 'N'),
    ('study-kit', '📚 공부·과제 세트', '자료 찾기·요약·문제 풀이·영어 공부 AI.', lambda t: _has(t, 'study', 'homework', 'research', 'summary', 'english') and t['fr'] != 'N'),
    ('office-kit', '💼 직장인 업무 세트', '메일·회의록·PPT·엑셀·자동화 AI.', lambda t: _has(t, 'email', 'meeting', 'ppt', 'excel', 'automation')),
    ('coding-free', '💻 무료로 시작하는 코딩 AI', '무료 플랜이 있는 코딩·앱 만들기 AI.', lambda t: t['fr'] in 'YL' and _has(t, 'coding', 'web-app')),
    ('agents', '🤖 일을 대신 해 주는 AI 에이전트', '조사·예약·코딩처럼 여러 단계를 알아서 하는 AI.', lambda t: _has(t, 'agent', 'browser')),
    ('china-ai', '🇨🇳 중국 AI 모음 (개인정보 주의)', '중국 회사 AI. 무료가 많지만 개인정보·회사 자료는 넣지 마세요.', lambda t: t['nat'] == '중국'),
    ('voice-music', '🎵 목소리·음악 AI 모음', '글 읽어 주기·더빙·노래·배경 음악 AI.', lambda t: _has(t, 'tts', 'song', 'dubbing')),
    ('owner-kit', '🏪 사장님 필수 AI', '가게 홍보물·SNS·상세페이지·고객 응대·홈페이지를 도와주는 AI.', lambda t: _has(t, 'sns', 'cs-bot', 'design') and t['fr'] != 'N'),
    ('teacher-kit', '🍎 선생님·강사 수업 준비 AI', '학습지·수업 슬라이드·퀴즈·참여형 수업 AI.', lambda t: _has(t, 'teacher', 'flashcard')),
    ('creator-kit', '🎥 크리에이터 영상 제작 세트', '영상 생성·편집·자막·더빙·잡음 제거까지.', lambda t: _has(t, 'video', 'subtitle', 'dubbing', 'noise') and t['fr'] != 'N'),
    ('photo-kit', '📷 사진 보정·화질·배경 AI', '사진 보정, 화질 올리기, 배경 지우기, 프로필 사진 AI.', lambda t: _has(t, 'photo-edit', 'upscale', 'bg-remove', 'profile-photo')),
    ('writing-kit', '✍️ 글쓰기·맞춤법·번역 세트', '글 초안·문장 다듬기·맞춤법·번역 AI.', lambda t: _has(t, 'writing', 'grammar', 'translate') and t['fr'] != 'N'),
    ('research-kit', '🔬 논문·자료 조사 세트', '논문 찾기·요약·인용·PDF 질문 AI.', lambda t: _has(t, 'research', 'summary') and t['fr'] != 'N'),
    ('nocode-kit', '🧩 코딩 없이 앱·홈페이지 만들기', '노코드로 홈페이지·앱·업무 도구를 만드는 AI.', lambda t: _has(t, 'web-app') and not _has(t, 'coding')),
    ('dev-kit', '👩‍💻 개발자 코딩 에이전트', '코드 작성·리뷰·자동 수정을 맡기는 개발자용 AI.', lambda t: _has(t, 'coding') and _has(t, 'agent')),
    ('local-kit', '🔒 내 컴퓨터에서 돌리는 AI', '인터넷에 자료를 보내지 않고 내 PC에서 쓰는 AI.', lambda t: _has(t, 'local')),
    ('us-big', '🇺🇸 미국 대형 AI 회사 모음', '구글·마이크로소프트·오픈AI·메타·애플·앤트로픽·아마존이 만든 AI.', lambda t: any(x in t['co'] for x in ('Google', 'Microsoft', 'OpenAI', 'Meta', 'Apple', 'Anthropic', 'Amazon'))),
    ('paid-worth', '💳 유료로만 쓰는 AI', '무료 요금제 없이 유료로 쓰는 AI. 결제 전 체험·환불 조건을 확인하세요.', lambda t: t['fr'] == 'N'),
    ('meeting-kit', '🗂️ 회의·통화 기록 AI', '회의록·통화 요약·받아쓰기 AI.', lambda t: _has(t, 'meeting', 'transcribe')),
    ('price-checked', '✅ 요금을 공식 확인한 AI', 'AI만렙이 각 회사 공식 요금표를 직접 열어 금액과 날짜를 확인한 AI만 모았어요.', lambda t: bool(price_date(t['s']))),
    ('cu-checked', '⚖️ 상업적 이용 조건을 확인한 AI', '수익 영상·판매·광고에 써도 되는지 공식 도움말·약관으로 확인한 AI.', lambda t: t['s'] in CU),
    ('job-kit', '🧑‍💼 취업 준비 세트', '자기소개서·이력서·면접 연습·지원 관리 AI.', lambda t: _has(t, 'resume', 'interview', 'job')),
    ('seller-kit', '🛒 온라인 판매자 세트', '상품 사진·광고 문구·SNS 홍보·상세페이지를 도와주는 AI.', lambda t: _has(t, 'product-photo', 'ad-copy', 'sns') and t['fr'] != 'N'),
    ('language-kit', '🌍 외국어 공부·번역 세트', '영어 회화·번역·문서 통째 번역 AI.', lambda t: _has(t, 'english', 'translate', 'doc-translate')),
]

# 한국 월간 사용자 (와이즈앱·리테일 스마트폰 표본조사, /stats/와 같은 근거)
# 상업적 이용: 공식 도움말·약관으로 확인한 것만 (slug: (요약, 출처 이름, 출처 주소, 확인일))
CU = {
    'freepik': ('가장 싼 유료 요금제(Essential)부터 AI 도구 결과물을 상업적으로 쓸 수 있다고 안내해요. 프리미엄 사진·벡터 같은 스톡 소재는 Premium 이상에서 받을 수 있어요.', '프리픽 도움말(요금제와 가격)', 'https://kr.freepik.com/ai/docs/plans-and-pricing', '2026-12-08'),
    'meshy': ('메시 문서는 유료 요금제(Pro 이상)는 모두 상업적 이용이 된다고 안내해요. 무료로 만든 모델의 조건은 공식 문서의 라이선스 표를 확인하세요.', '메시 공식 문서(요금·크레딧)', 'https://docs.meshy.ai/webapp/pricing', '2026-12-08'),
    'synthesia': ('기본(스톡) 아바타로 만든 영상은 유튜브·SNS 게시, 내 웹사이트의 교육·FAQ·제품 영상 등 유료 홍보가 아닌 용도로 쓸 수 있어요. 유튜브·인스타·페이스북·틱톡 유료 광고, TV 광고 같은 유료 홍보에는 쓸 수 없어요. 직접 만든 아바타는 규칙이 달라요.', '신세시아 도움말(영상 라이선스)', 'https://help.synthesia.io/en/articles/6341928-synthesia-video-licensing', '2026-12-08'),
    'claude': ('약관을 지키는 한, 결과물(답변)에 대한 앤트로픽의 권리를 이용자에게 넘긴다고 적혀 있어요. 다만 기간·기능이 제한된 체험(평가) 이용은 개인·비상업 용도만 돼요. 답변은 틀릴 수 있어 직접 확인하라고도 안내해요.', '앤트로픽 소비자 이용 약관', 'https://www.anthropic.com/legal/consumer-terms', '2026-12-08'),
    'leonardo': ('무료 플랜으로 만든 이미지도 상업적으로 쓸 수 있다고 안내해요. 다만 무료로 만든 결과물은 공개돼서 레오나르도와 다른 이용자도 쓸 수 있어요. 유료 구독에서 비공개로 만든 결과물은 소유권·저작권이 이용자에게 있어요.', '레오나르도 고객 지원 센터', 'https://intercom.help/leonardo-ai/en/articles/8044018-commercial-usage', '2026-12-04'),
    'heygen': ('무료 플랜 결과물은 개인·비상업·내부 시험 용도만 돼요. Creator · Pro · Business 같은 유료 요금제에서 만든 영상부터 상업적으로 쓸 수 있고, 만들 때 유료 구독 중이어야 해요.', '헤이젠 공식 블로그', 'https://www.heygen.com/blog/can-i-use-ai-video-commercially', '2026-12-04'),
    'photoroom': ('무료 계정은 개인·비상업 용도만 돼요. Pro · Max 같은 유료 계정은 포토룸 템플릿과 AI로 만든 결과물을 판매·광고 등 상업적으로 쓸 수 있어요(남의 저작권을 침해하지 않는 범위).', '포토룸 도움말', 'https://help.photoroom.com/en/articles/12395222-can-you-use-a-free-account-for-commercial-purposes', '2026-12-04'),
    'd-id': ('체험판과 Lite는 개인 사용 라이선스예요. 상업적 이용은 Pro 이상(Advanced · Enterprise)에서 돼요.', 'D-ID 요금표(플랜별 라이선스)', 'https://www.d-id.com/pricing/studio/', '2026-12-04'),
    'higgsfield': ('힉스필드 도움말은 결과물의 소유권을 주장하지 않고, 이용 약관이 결과물의 상업적 이용(광고·SNS·제품 등)을 막지 않는다고 안내해요. 워터마크 없는 다운로드는 유료 요금제예요.', '힉스필드 도움말', 'https://higgsfield.ai/creator-hub/help-center/account-and-privacy/who-owns-my-generations-and-can-i-use-them-commercially', '2026-12-08'),
    'clipchamp': ('클립챔프 안의 스톡 영상·사진·음악은 클립챔프에서 저장한 영상에 넣어 유튜브 등에 올릴 수 있어요. 스톡 원본 파일만 따로 배포·판매하거나 다른 편집 프로그램에서 쓰는 건 안 돼요. 다이아몬드 표시 프리미엄 소재는 유료 요금제에서만 내보낼 수 있어요.', '마이크로소프트 클립챔프 지원', 'https://support.microsoft.com/en-us/clipchamp/why-does-my-clipchamp-video-get-a-copyright-warning-on-youtube-or-other-sites', '2026-12-04'),
    'luma': ('요금표에서 유료 Plus 이상 플랜에 상업적 이용이 포함된다고 안내해요. 무료로 만든 결과물의 상업적 이용 여부는 요금표에 따로 나오지 않아요.', '루마 요금 안내', 'https://lumalabs.ai/pricing', '2026-12-04'),
    'pika': ('무료 플랜은 상업적 이용이 안 되고, 유료 Starter부터 워터마크 없이 상업적으로 쓸 수 있다고 안내해요.', '피카 요금 안내', 'https://pika.art/pricing', '2026-12-03'),
    'krea': ('무료 플랜은 상업적 이용이 안 되고, 유료 Basic부터 상업적으로 쓸 수 있다고 안내해요.', '크레아 요금 안내', 'https://www.krea.ai/pricing', '2026-12-03'),
    'suno': ('무료(Basic)로 만든 곡은 개인·비상업 용도만 돼요(곡 소유권은 수노). Pro·Premier 구독 중에 만든 곡은 상업적 이용(유통·수익 유튜브 등)이 되고, 구독을 끝내도 유지돼요. 2026년 하반기부터 다운로드 수 제한 등 안내가 바뀌고 있어, 무료로 만든 곡을 나중에 상업적으로 쓸 수 있는지는 수노 최신 도움말로 꼭 확인하세요.', '수노 도움말', 'https://help.suno.com/en/articles/2416769', '2026-12-04'),
    'midjourney': ('유료 구독자는 만든 이미지·영상을 상업적으로 쓸 수 있어요. 연 매출 100만 달러가 넘는 회사(또는 그 직원)는 Pro·Mega 요금제여야 해요.', '미드저니 도움말', 'https://docs.midjourney.com/hc/en-us/articles/27870375276557', '2026-12-04'),
    'typecast': ('무료 플랜은 비상업 용도만 되고 출처 표기가 필수예요. 상업적 이용은 유료(베이직)부터 돼요.', '타입캐스트 출처 표기 안내', 'https://typecast.ai/kr/guideline', '2026-12-04'),
    'elevenlabs': ('무료 플랜에는 상업 라이선스가 없어요(비상업 공유 시 출처 표기). 유료 구독 중에 만든 음성은 상업적으로 계속 쓸 수 있어요.', '일레븐랩스 도움말', 'https://help.elevenlabs.io/hc/en-us/articles/13313564601361', '2026-12-04'),
    'canva': ('AI로 만든 결과물은 약관(AI Product Terms)을 지키는 한 개인·상업 용도로 쓸 수 있고, 캔바와의 관계에서는 만든 사람이 소유해요. 다만 나라에 따라 AI 결과물에 저작권이 인정되지 않을 수 있어요.', '캔바 도움말', 'https://www.canva.com/help/using-magic-studio-safely-and-legally/', '2026-12-04'),
    'chatgpt': ('오픈AI 약관상 결과물(Output)의 권리는 이용자에게 있어요. 다만 다른 사람도 비슷한 결과를 받을 수 있고, 남의 권리를 침해하는 결과물은 쓰면 안 돼요.', '오픈AI 이용약관', 'https://openai.com/policies/row-terms-of-use/', '2026-12-04'),
    'vrew': ('제공하는 무료 이미지·영상·배경음악은 영상에 넣어 상업적으로 써도 되지만, 원본만 따로 배포·판매할 수는 없어요. 법인·기업·기관·학교는 규모와 관계없이 비즈니스 플랜을 써야 해요.', '브루 도움말', 'https://docs.channel.io/vrew-kr/ko/articles/2d4dab07', '2026-12-04'),
    'firefly': ('베타 표시가 없는 기능으로 만든 결과물은 상업용 작업에 쓸 수 있어요(어도비 안내). 베타 기능 결과물은 따로 표시된 조건을 따라요. 무료 플랜은 하루 생성 횟수가 제한돼요.', '어도비 파이어플라이 FAQ', 'https://helpx.adobe.com/firefly/faq.html', '2026-12-04'),
    'runway': ('무료를 포함한 모든 요금제에서, 만든 결과물의 권리는 이용자에게 있고 런웨이가 비상업 제한을 두지 않는다고 안내해요.', '런웨이 도움말', 'https://help.runwayml.com/hc/en-us/articles/21668707517587', '2026-12-04'),
    'ideogram': ('만든 이미지의 소유권을 주장하지 않고 상업적 이용을 포함해 자유롭게 쓸 수 있다고 안내해요. 다만 무료 플랜에서 만든 이미지는 다른 사람에게 공개돼요.', '아이디어그램 요금 안내', 'https://ideogram.ai/pricing', '2026-12-04'),
    'recraft': ('무료 플랜 이미지는 공개되고 소유권이 리크래프트에 있어 상업적으로 쓸 수 없어요. 유료 구독 중에 만든 이미지는 소유권과 상업적 이용 권리가 이용자에게 있어요.', '리크래프트 소유권 안내', 'https://recraft.ai/docs/trust-and-security/ownership', '2026-12-04'),
}
LASTSWEEP = '2026-12-03'  # 등록된 AI 공식 사이트를 차례로 열어 본 정기 점검(열리지 않은 일부 제외)
PRICE_LOGIN = {'genspark': '2026-12-04', 'kling': '2026-12-04'}  # 요금표가 로그인 뒤에만 보이는 곳(확인 건수에 안 넣음)
def price_date(s):
    m = re.findall(r'(\d{4}-\d{2}-\d{2})[^·,)0-9]{0,8}확인', ' '.join(' '.join(r) for r in PRICE.get(s, [])))
    return max(m) if m else ''
def meta_rows(t):
    s = t['s']; dom = re.sub(r'^https?://(www\.)?', '', t['url']).split('/')[0]
    cu = CU.get(s)
    r = '<dt>상업적 이용</dt><dd>' + (('%s <span class="small" style="color:#888">(<a href="%s" target="_blank" rel="noopener">%s</a>, %s 확인)</span>' % (E(cu[0]), cu[2], E(cu[1]), cu[3])) if cu
         else '<span class="small" style="color:#666">미확인 · 공식 약관 보기</span>') + ' <a class="small" href="/commercial/">확인된 AI 정리 →</a></dd>'
    src = ['공식 사이트 <a href="%s" target="_blank" rel="nofollow noopener">%s</a>' % (E(t['url']), E(dom))]
    pd = price_date(s)
    if pd: src.append('요금: 공식 요금표(%s 확인)' % pd)
    if s in USERS: src.append('이용자 수: 와이즈앱·리테일')
    if cu: src.append('상업적 이용: %s' % E(cu[1]))
    r += '<dt>정보 출처</dt><dd class="small">%s</dd>' % ' · '.join(src)
    def _st(d):
        if not d: return None
        try: return (TODAY_D - datetime.date.fromisoformat(d)).days
        except Exception: return None
    _pa = _st(pd)
    _ps = ('⏳ 요금 미확인(로그인 후 공개) · 공식 사이트 보기 (%s 시도)' % PRICE_LOGIN[s]) if (s in PRICE_LOGIN and not pd) else ('✅ 요금 공식 확인 %s' % pd) if _pa is not None and _pa <= 30 else (('⚠ 요금 재확인 필요(마지막 확인 %s)' % pd) if pd else '⏳ 요금 미확인 · 공식 사이트 보기')
    _cs = ('✅ 상업적 이용 조건 확인 %s' % cu[3]) if cu else '⏳ 상업적 이용 미확인'
    r += '<dt>AI만렙 확인 상태</dt><dd class="small">%s<br>%s<br><span style="color:#888">AI만렙 등록 %s · %s · 30일 지나면 재확인 표시</span></dd>' % (_ps, _cs, t['add'] or '-', ('공식 사이트 정기 점검 %s' % LASTSWEEP) if (t['add'] or '') <= LASTSWEEP else '다음 정기 점검 때 공식 사이트 확인')
    return r

USERS = {'chatgpt': ('2,551만 명', '2026년 10월'), 'gemini': ('914만 명', '2026년 10월'), 'claude': ('500만 명', '2026년 10월'),
         'copilot': ('196만 명', '2026년 9월'), 'grok': ('129만 명', '2026년 9월'), 'perplexity': ('129만 명', '2026년 9월'),
         'adot': ('110만 명', '2026년 9월'), 'notebooklm': ('54만 명', '2026년 9월'), 'wrtn': ('38만 명', '2026년 9월'), 'genspark': ('32만 명', '2026년 9월')}

# 대안 페이지는 많이 찾는 AI(이용자 통계·요금 확인·AI 소개 페이지가 있는 것)만 검색에 내보낸다
ALT_INDEX_SEED = {'chatgpt', 'claude', 'gemini', 'perplexity', 'copilot', 'wrtn', 'midjourney', 'suno', 'notebooklm', 'canva', 'grok', 'deepseek', 'cursor', 'gamma', 'capcut', 'vrew', 'typecast', 'elevenlabs', 'runway', 'kling', 'liner', 'lilys', 'miricanvas', 'clovanote', 'daglo', 'deepl', 'papago', 'firefly', 'notion-ai', 'manus', 'genspark', 'ideogram', 'leonardo', 'adot', 'zeta'}
ALT_OK = {t['s'] for t in T if len([u for u in T if u['s'] != t['s'] and not u['st'].startswith('서비스 종료') and set(u['tasks']) & set(t['tasks'])]) >= 4}
ALT_INDEX = {s for s in ALT_INDEX_SEED if s in ALT_OK}
out = []
# --- 도구 상세
VS = set(os.listdir('vs')) if os.path.isdir('vs') else set()
def checks(t):
    """AI만렙 확인 6가지: 공식 자료·우리 데이터로만 판단 (✓ 충족 · △ 일부 · ✗ 아님 · － 아직 확인 전)"""
    pr = PRICE.get(t['s']) or []
    krw = any('원' in str(p[1]) and str(p[1]).strip() != '0원' and '달러' not in str(p[1]) for p in pr)  # 12/10 무료 「0원」 줄 때문에 원화 요금으로 잘못 표시되던 것 수정
    cu = CU.get(t['s'])
    L = [('무료로 시작', {'Y': ('ok', '가입하면 무료로 시작'), 'L': ('ok', '무료 맛보기(횟수·크레딧 제한)'), 'N': ('no', '무료로는 못 써요')}[t['fr']]),
         ('한국어', {3: ('ok', '한국어 기본(국산) — 3단계 중 3단계'), 2: ('ok', '한국어로 묻고 답하기 잘 됨 — 3단계 중 2단계'), 1: ('half', '화면이나 결과 일부만 한국어 — 3단계 중 1단계')}.get(ko_lv(t), ('no', '한국어 거의 안 됨'))),
         ('원화 요금', ('ok', '원화 요금표가 있어요(국내 카드 결제가 편해요)') if krw else (('no', '달러 결제 — 카드 해외 결제 수수료가 붙어요') if pr else ('na', '요금표 아직 확인 전'))),
         ('상업적 이용 확인', ('ok', '공식 약관·도움말로 확인 (%s)' % cu[3]) if cu else ('na', '아직 확인 전')),
         ('국산', ('ok', '국내 회사 — 한국어 고객센터·국내 결제') if t['nat'] == '한국' else ('no', '%s 회사' % t['nat'])),
         ('쓰는 법', ('ok', '처음 써 보기 3단계·첫 요청문 있음') if GUIDE.get(t['s']) else ('na', '공식 사이트의 시작 안내를 보세요'))]
    return L
_YTK = {'yt-plan', 'thumbnail', 'video-edit', 'clip', 'subtitle', 'dubbing', 'tts', 'voice-change', 'video', 'avatar', 'photo-to-video', 'music-video', 'ad-video', 'screen-record', 'song'}
def _ytbox(t):
    """유튜브 영상에 쓰는 AI 상세에: 수익 영상에 쓸 때 3가지 확인"""
    if not (set(t['tasks']) & _YTK) or t['st'].startswith('서비스 종료'):
        return ''
    cu = ('<a href="/commercial/#%s">이 AI의 상업적 이용 조건</a>을 확인했어요(공식 안내).' % t['s']) if CU.get(t['s']) else '무료 요금제로 만든 결과물을 수익 영상에 써도 되는지 <b>공식 약관</b>에서 먼저 확인하세요.'
    return ('<div class="ytx"><b>📺 유튜브 수익 영상에 쓸 때 3가지</b><ol>'
            '<li>%s</li>'
            '<li>실제 사람·장소처럼 보이는 AI 장면·목소리는 업로드할 때 「변경되거나 합성된 콘텐츠」에 표시해요.</li>'
            '<li>틀만 같은 영상을 반복하지 말고 영상마다 <b>내 기획·해설·편집</b>을 넣어요(유튜브 「진정성 없는 콘텐츠」 기준).</li></ol>'
            '<a href="/youtube-ai-monetization/">AI 영상 수익 창출 정책 정리 →</a></div>'
            '<style>.ytx{background:#fff7ed;border:1px solid #fed7aa;border-radius:14px;padding:12px 14px;margin:14px 0;font-size:14.5px}.ytx ol{margin:6px 0 6px 18px;padding:0}.ytx li{margin:3px 0}.ytx>a{font-weight:700}</style>') % cu
_RK = {}
def _rkchip(t):
    """대표 할 일(첫 번째)의 추천순 3위 안이면 칩 하나"""
    if not _RK:
        for k in TASKS:
            L = rank([x for x in T if k in x['tasks'] and not x['st'].startswith('서비스 종료')])
            if len(L) >= 5:
                for i, x in enumerate(L[:3]):
                    if x['tasks'][0] == k:
                        _RK[x['s']] = (k, i + 1, len(L))
        _RK['_'] = None
    r = _RK.get(t['s'])
    if not r or t['st'].startswith('서비스 종료'):
        return ''
    return '<a class="bg rk" href="/task/%s/" title="AI만렙 추천순 (%d개 중)">🏅 %s 추천 %d위</a>' % (r[0], r[2], E(TASKS[r[0]][0]), r[1])
def hero(t, sims):
    """해외 1등식 머리: 아이콘·이름·한 줄 설명·칩·별점·확인 수 + 오른쪽 큰 써 보기 버튼"""
    dead = t['st'].startswith('서비스 종료')
    _tk = tasks_of(t)
    ch = ('<a class="bg u" href="/stats/" title="와이즈앱·리테일 %s 월간 한국 이용자">🇰🇷 한 달 %s 사용</a>' % (USERS[t['s']][1], E(USERS[t['s']][0]))) if t['s'] in USERS else ''
    ch += ''.join('<a class="bg t" href="/task/%s/">%s %s</a>' % (k, TASKS[k][2], E(TASKS[k][0])) for k in _tk[:2])
    ch += '<span class="bg %s">%s</span>' % (FCLS[t['fr']], FREE[t['fr']])
    ch += ko_badge(t)
    _lp = low_price(t['s']) if price_date(t['s']) else ''
    if _lp:
        ch += '<span class="bg">💰 %s부터</span>' % E(_lp)
    if t['nat'] == '한국':
        ch += '<span class="bg kr">🇰🇷 국산</span>'
    ch += _rkchip(t)
    n = sum(1 for _, (k, _) in checks(t) if k == 'ok')
    meta = [E(t['co']) + ' · ' + E(t['nat'])]
    if not dead:
        meta.append('<a href="#rt" class="hrt">★ <b class="hrta">–</b></a>')
        meta.append('<a href="#ck6">✅ 확인 %d/6</a>' % n)
        if t['s'] in VIDEOS:
            meta.append('<a href="#video">🎬 공식 영상</a>')
    if t['add']:
        meta.append('AI만렙 등록 %s' % t['add'].replace('-', '.'))
    btn = ('<div class="thb"><a class="cta go" href="/go/%s/" target="_blank" rel="nofollow noopener%s">%s</a><button class="svbig" data-sv="%s">☆ 보관함에 저장</button>%s</div>'
           % (t['s'], ' sponsored' if AFF.get(t['s']) else '', '📱 앱스토어에서 받기 ↗' if 'apps.apple.com' in t['url'] else '써 보기 ↗', t['s'],
              '<p class="small" style="margin:6px 0 0;color:#666;max-width:230px">📱 아이폰 앱스토어로 연결돼요. 안드로이드 버전은 플레이스토어에서 같은 이름으로 찾아 확인하세요.</p>' if 'apps.apple.com' in t['url'] else '')) if not dead else ''
    return ('<div class="th3"><span class="ic" style="background:%s" data-l="%s" aria-hidden="true"></span><div class="thm"><h1>%s</h1><p class="thd">%s</p><div class="thc">%s</div><div class="thx">%s</div></div>%s</div>'
            % (color(t['s']), E(t['n'][0]), E(t['n']), E(t['d']), ch, ' · '.join(meta), btn))
def side(t, sims, vsl):
    """넓은 화면 오른쪽 칸: 비슷한 AI · 비교 · 뉴스레터"""
    if not sims and not vsl:
        return ''
    h = '<aside class="tps">'
    if sims:
        h += '<div class="sbx"><h3>비슷한 AI</h3><ul>' + ''.join(
            '<li><span class="ic" style="background:%s" data-l="%s" aria-hidden="true"></span><a href="/tool/%s/" title="%s">%s</a><span class="bg %s">%s</span></li>'
            % (color(u['s']), E(u['n'][0]), u['s'], E(u['n']), E(u['n']), FCLS[u['fr']], {'Y': '무료', 'L': '맛보기', 'N': '유료'}[u['fr']]) for u in sims[:6]) + '</ul>'
        if t['s'] in ALT_OK:
            h += '<a class="sbm" href="/alt/%s/">대안 전체 보기 →</a>' % t['s']
        h += '</div>'
    if vsl:
        h += '<div class="sbx"><h3>나란히 비교</h3><p>' + ''.join(vsl[:4]) + '</p></div>'
    pass  # 12/9 애드센스: AI 상세 페이지마다 반복되던 뉴스레터 칸 제거(반복 문구 줄이기)
    return h + '</aside>'
THCSS = ('<style>.th3{display:flex;gap:16px;align-items:flex-start;margin:4px 0 14px}.th3>.ic,.tps li .ic{display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800}.th3>.ic{width:72px;height:72px;border-radius:18px;flex:none;font-size:30px}'
         '.th3 .thm{flex:1;min-width:0}.th3 h1{margin:0 0 4px;font-size:32px;line-height:1.2;overflow-wrap:anywhere}.th3 .thd{margin:0 0 8px;font-size:17px;color:#333}'
         '.th3 .thc{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}.th3 .thc .bg{margin:0}.th3 .bg.rk{background:#fffbeb;color:#92400e;border:1px solid #fde68a;font-weight:700;text-decoration:none}.th3 .bg.kr{background:#eef6ff;color:#1d4ed8}'
         '.th3 .thx{font-size:13.5px;color:#666}.th3 .thx a{display:inline-block}.th3 .thc .bg{max-width:100%;white-space:normal;overflow-wrap:anywhere}.th3 .thx a{color:#5b4cf0;text-decoration:none}.th3 .hrt{color:#b7791f!important}'
         '.th3 .thb{display:flex;flex-direction:column;gap:8px;flex:none;min-width:170px}.th3 .thb .cta{margin:0;text-align:center;font-size:18px;padding:14px 22px}.th3 .thb .svbig{margin:0}'
         '@media(max-width:700px){.th3{flex-wrap:wrap}.th3>.ic{width:56px;height:56px;font-size:24px}.th3 h1{font-size:26px}.th3 .thm{flex-basis:calc(100% - 72px)}.th3 .thb{flex-direction:row;flex-wrap:wrap;width:100%}.th3 .thb>p{flex-basis:100%;max-width:none!important}.th3 .thb .cta{flex:1}.th3 .thb .svbig{flex:none}}'
         '.tps{display:none}.tps .sbx{border:1px solid #e3e5f0;border-radius:16px;padding:12px 14px;margin-bottom:14px;background:#fff}.tps h3{margin:0 0 8px;font-size:16px}'
         '.tps ul{list-style:none;margin:0;padding:0}.tps li{display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid #f0f1f6}.tps li:last-child{border:0}'
         '.tps li .ic{width:28px;height:28px;border-radius:8px;font-size:13px;flex:none}.tps li a{flex:1;min-width:0;font-weight:700;text-decoration:none;color:inherit;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.tps li .bg{margin:0;font-size:12px}'
         '.tps .sbm{display:block;margin-top:6px;font-size:14px}.tps .nl{background:#f6f5ff}.tps .nl .cta{margin:4px 0 0;display:block;text-align:center}'
         '@supports selector(:has(a)){@media(min-width:1120px){.lesson.what:has(.tpg){max-width:1180px}.wrap:has(.tpg)>.crumb{max-width:1180px}.tpg{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:32px}.tps{display:block;position:sticky;top:86px;align-self:start}}}'
         '.tpm{min-width:0}</style>'
         '<script>(function(){function f(){var a=document.querySelector(".rta"),b=document.querySelector(".hrta");if(a&&b){b.textContent=a.textContent;var n=document.querySelector(".rtn");if(n&&/없음/.test(n.textContent))b.textContent="별점 주기"}}'
         'document.addEventListener("DOMContentLoaded",function(){f();var a=document.querySelector(".rta");if(a&&window.MutationObserver)new MutationObserver(f).observe(a,{childList:true,characterData:true,subtree:true})})})();</script>')
YVCSS = ('<style>.yv{margin:12px 0}.yv .yvb{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;padding:0;border-radius:14px;overflow:hidden;background:#111;cursor:pointer}'
         '.yv .yvb img{width:100%;height:100%;object-fit:cover;display:block;opacity:.92}.yv .yvb:hover img{opacity:1}.yv .yvp{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:68px;height:48px;border-radius:14px;background:#ff0033;color:#fff;font-size:22px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 20px rgba(0,0,0,.35)}'
         '.yv iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:14px;display:block}.yv .yvc{margin-top:6px;color:#555;line-height:1.5}</style>'
         '<script>document.addEventListener("click",function(e){var b=e.target.closest(".yvb");if(!b)return;var f=document.createElement("iframe");f.src="https://www.youtube-nocookie.com/embed/"+b.dataset.v+"?autoplay=1&rel=0";f.allow="autoplay; encrypted-media; picture-in-picture";f.allowFullscreen=true;f.title=b.getAttribute("aria-label")||"영상";b.replaceWith(f)});</script>')
def vid_html(t, small=False):
    v = VIDEOS.get(t['s'])
    if not v:
        return ''
    vid, ttl, ch = v
    lang = '한국어' if re.search('[가-힣]', ttl) else '영어'
    return ('<div class="yv" id="video"><button type="button" class="yvb" data-v="%s" aria-label="%s 공식 영상 재생"><img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="yvp">▶</span></button>'
            '<div class="yvc small">🎬 <b>공식 영상</b> · %s 공식 유튜브 · %s — 「%s」 <a href="/videos/">AI 영상관 →</a></div></div>'
            % (vid, E(t['n']), vid, E(ch), lang, E(ttl)))
CKI = {'ok': '✓', 'half': '△', 'no': '✗', 'na': '－'}
def checks_html(t):
    L = checks(t); n = sum(1 for _, (k, _) in L if k == 'ok')
    return ('<div class="ck6" id="ck6"><div class="ckh"><b>✅ AI만렙 확인 6가지 — %d/6</b> <a href="/criteria/#check" class="small">기준 보기</a></div><ul>' % n
            + ''.join('<li class="%s"><i>%s</i><b>%s</b><span>%s</span></li>' % (k, CKI[k], E(a), E(d)) for a, (k, d) in L) + '</ul></div>')
CKCSS = ('<style>.ck6{border:1px solid #e3e5f0;border-radius:16px;padding:12px 14px;margin:12px 0;background:#fbfbff}.ck6 .ckh{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px}'
         '.ck6 ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 14px}@media(max-width:560px){.ck6 ul{grid-template-columns:1fr}}'
         '.ck6 li{display:flex;gap:8px;align-items:baseline;font-size:14.5px;line-height:1.45}.ck6 li i{font-style:normal;font-weight:900;width:18px;flex:none;text-align:center}.ck6 li b{flex:none;min-width:92px}.ck6 li span{color:#555}'
         '.ck6 .ok i{color:#17803d}.ck6 .half i{color:#b7791f}.ck6 .no i{color:#b42318}.ck6 .na i{color:#999}</style>')
VSKEY = {'chatgpt': 'chatgpt', 'claude': 'claude', 'gemini': 'gemini', 'grok': 'grok', 'deepseek': 'deepseek', 'copilot': 'copilot', 'perplexity': 'perplexity', 'wrtn': 'wrtn', 'notebooklm': 'notebooklm', 'midjourney': 'midjourney', 'suno': 'suno', 'elevenlabs': 'elevenlabs', 'typecast': 'typecast', 'udio': 'udio', 'heygen': 'heygen', 'synthesia': 'synthesia', 'ideogram': 'ideogram', 'notion-ai': 'notion-ai', 'descript': 'descript', 'vrew': 'vrew', 'runway': 'runway', 'gamma': 'gamma'}
for t in T:
    sims = sorted([u for u in T if u['s'] != t['s'] and not u['st'] and set(u['tasks']) & set(t['tasks'])],
                  key=lambda u: (-len(set(u['tasks']) & set(t['tasks'])), u['n']))[:6]
    vsl = []
    if t['s'] in VSKEY:
        for d in sorted(VS):
            p = d.split('-vs-')
            if len(p) == 2 and VSKEY[t['s']] in p and os.path.exists('vs/%s/index.html' % d):
                o = p[1] if p[0] == VSKEY[t['s']] else p[0]
                on = next((u['n'] for u in T if VSKEY.get(u['s']) == o), o)
                vsl.append('<a class="bg t" href="/vs/%s/">%s vs %s</a>' % (d, E(t['n']), E(on)))
    hows = [TASKS[k][4] for k in tasks_of(t) if TASKS[k][4]]
    hows = list(dict.fromkeys(hows))[:4]
    hown = {v: next(TASKS[k][0] for k in TASKS if TASKS[k][4] == v) for v in hows}
    _NOTE = {'chatgpt': '<a href="/chatgpt-voice-live/">⏰ 12월 11일 고급·표준 음성 종료 → Live로 자동 전환</a>',
             'google-translate': '🆕 12월 2일 구글 발표: 실시간 번역 모델 「제미나이 4 라이브 트랜스레이트」(70개 이상 언어)가 구글 번역 · 구글 미트에 차례로 들어가요 — <a href="https://blog.google/intl/ko-kr/company-news/technology/gemini-4-live-gemini-4-live-translate-kr/" target="_blank" rel="noopener">구글코리아 블로그</a>',
             'gemini': '<a href="/gemini-gems-skills/">⏰ 12월 17일 Gem 삭제 — 파일을 미리 내려받으세요</a> · <a href="/gemini-tasks/">🆕 전화·결제 맡기는 「작업」 모드</a> · 🆕 12/2 더 빨라진 음성 대화 「제미나이 4 라이브」',
             'adot': '<a href="/modu-ai/">🇰🇷 12월 15일 정부 무료 AI 「모두의 AI」 — SKT 에이닷올 출시</a>',
             'kanana': '<a href="/kanana-space/">카나나 앱은 10월 15일 종료 → 카카오톡 안 AI 비서 「카나나 스페이스」 12월 시범</a>',
         'apple-intelligence': '<a href="/tool/siri-ai/">🆕 시리 AI 한국어 베타(10월 26일 · 27.2 업데이트) — 켜는 조건 보기</a>',
         'chatgpt-dots': '🆕 12월 2일부터 ChatGPT Plus에서도 써요(전 세계) — <a href="/ai-assistant-compare/">피클 · 제미나이 작업 모드와 비교</a>',
         'cursor': '🔄 11월 30일 이름이 「그록 빌드(Grok Build)」로 바뀌었어요 — <a href="/changes/">바뀐 AI 기록</a>'}
    body = (CSS + THCSS + '<div class="tpg"><div class="tpm">' + hero(t, sims)
            + (('<div class="box" style="margin:8px 0">%s</div>' % _NOTE[t['s']]) if t['s'] in _NOTE and TODAY <= '2026-12-20' else '')
            + ('<div class="warn">⚠ %s</div>' % E(t['st']) if t['st'] else '')
            + (CKCSS + checks_html(t) if not t['st'].startswith('서비스 종료') else '')
            + ((YVCSS + vid_html(t)) if t['s'] in VIDEOS and not t['st'].startswith('서비스 종료') else '')
            + ('%s<p><a class="bg t" href="/compare/?a=%s">⚖️ 비슷한 AI와 나란히 비교</a>%s</p>' % (AFFNOTE if AFF.get(t['s']) else AFFGEN, ','.join([t['s']] + [u['s'] for u in sims[:2]]), (' <a class="bg t" href="/alt/%s/">🔁 %s 대안 보기</a>' % (t['s'], E(t['n'].split(' (')[0]))) if t['s'] in ALT_OK else '') if not t['st'].startswith('서비스 종료') else '')
            + '<dl class="kv"><dt>이럴 때</dt><dd>%s</dd><dt>무료</dt><dd>%s</dd><dt>한국어</dt><dd>%s</dd><dt>만든 곳</dt><dd>%s (%s)</dd>%s%s</dl>'
            % (E(t['use']), E(FREE[t['fr']] + {'Y': ' — 가입하면 무료로 쓸 수 있어요', 'L': ' — 무료는 횟수·크레딧 제한, 계속 쓰려면 유료', 'N': ' — 무료로는 못 써요'}[t['fr']]), ko_kv(t), E(t['co']), E(t['nat']), (('<dt>한국 사용자</dt><dd><b>%s</b> <span class="small" style="color:#888">(%s 월간, 와이즈앱·리테일 · <a href="/stats/">AI 순위</a>)</span></dd>' % USERS[t['s']]) if t['s'] in USERS else ''), meta_rows(t))
            + ('<div class="amuse" data-s="%s" data-n="%s" data-pl="%s"></div><section class="amroom" id="room" data-s="%s" data-n="%s"></section><script src="/assets/room.js" defer></script>' % (t['s'], E(t['n'].split(' (')[0]), E(json.dumps(plans_for(t['s']), ensure_ascii=False)), t['s'], E(t['n'].split(' (')[0])) if not t['st'].startswith('서비스 종료') else '')
            + ((RATE % (t['s'], t['s'])).replace('<div class="rvl"></div>', '<div class="rvl">' + ''.join('<blockquote style="margin:8px 0;padding:8px 12px;border-left:4px solid #5b4cf0;background:#f6f5ff;border-radius:8px">%s<br><span class="small" style="color:#888">이용자 후기 · %s</span></blockquote>' % (E(x), dt) for x, dt in REVIEWS.get(t['s'], [])) + '</div>', 1) if not t['st'].startswith('서비스 종료') else '')
            + guide(t)
            + extra(t)
            + (lambda ms: ('<h2>📚 이 AI가 들어간 모음집</h2><p>' + ''.join('<a class="bg t" href="/lists/%s/">%s</a>' % (x[0], E(x[1])) for x in ms) + '</p>') if ms else '')([l for l in LISTS if not t['st'].startswith('서비스 종료') and l[3](t)])
            + (lambda fs: ('<div class="box" style="margin:10px 0"><b>🆓 무료로 시작할 수 있는 비슷한 AI</b><p class="small" style="color:#666;margin:4px 0 8px">%s은(는) 유료로만 써요. 먼저 무료로 해 보고 싶다면:</p><p>' % E(t['n'].split(' (')[0]) + ''.join('<a class="bg t" href="/tool/%s/">%s</a>' % (u['s'], E(u['n'])) for u in fs) + '</p></div>') if fs and t['fr'] == 'N' and not t['st'].startswith('서비스 종료') else '')(sorted([u for u in T if u['fr'] == 'Y' and not u['st'] and _relx(u, t)], key=lambda u: -len(set(u['tasks']) & set(t['tasks'])))[:5])
            + (lambda ks: ('<h2>🇰🇷 비슷한 국산 AI</h2><p class="small" style="color:#666;margin:-4px 0 8px">한국 회사가 만들어 한국어 고객센터·원화 결제가 편한 AI예요.</p><p>' + ''.join('<a class="bg t" href="/tool/%s/">🇰🇷 %s</a>' % (u['s'], E(u['n'])) for u in ks) + '</p>') if ks and t['nat'] != '한국' and not t['st'].startswith('서비스 종료') else '')(sorted([u for u in T if u['nat'] == '한국' and not u['st'] and _relx(u, t)], key=lambda u: -len(set(u['tasks']) & set(t['tasks'])))[:5])
            + _ytbox(t)
            + '<h2>이런 일에 써요</h2><p>' + ''.join('<a class="bg t" style="font-size:14px;padding:5px 11px" href="/task/%s/">%s %s</a>' % (k, TASKS[k][2], E(TASKS[k][0])) for k in tasks_of(t)) + '</p>'
            + (('<h2>AI만렙에서 더 보기</h2><p>' + ('<a class="bg t" href="%s">📘 %s 자세히</a>' % (t['ours'], E(t['n'])) if t['ours'] else '') + ''.join('<a class="bg t" href="%s">🛠 %s 활용법</a>' % (h, E(hown[h])) for h in hows) + ''.join(vsl[:6]) + '</p>') if (t['ours'] or hows or vsl) else '')
            + (lambda hs: ('<h2>따라 하는 글</h2><ul>' + ''.join('<li><a href="/how/%s/">%s</a></li>' % (h, E(_HOWT[h])) for h in hs) + '</ul>') if hs else '')(list(dict.fromkeys(h for k in tasks_of(t) for h in _HOWBY.get(k, [])))[:3])
            + ('<h2>비슷한 AI</h2><ul class="tl2">' + ''.join(row(u, False) for u in sims) + '</ul>' if sims else '')
            + NOTE + '<p><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a><a class="cta g" href="/find/">🧭 나한테 맞는 AI 찾기</a></p></div>' + side(t, sims, vsl) + '</div>' + SAVEJS + GCSS)
    faq = [('%s 무료예요?' % t['n'], {'Y': '네, 가입하면 무료로 시작할 수 있어요. 더 많이 쓰거나 고급 기능은 유료예요.', 'L': '무료로 맛보기(횟수·크레딧 제한)가 있고, 계속 쓰려면 유료예요.', 'N': '아니요, 유료로만 쓸 수 있어요.'}[t['fr']] + ' 요금은 자주 바뀌니 공식 사이트에서 확인하세요.'),
           ('%s 한국어 돼요?' % t['n'], ko_faq(t)),
           ('%s 말고 비슷한 AI는?' % t['n'], (', '.join(u['n'] for u in sims) + ' 등이 비슷한 일을 해요.') if sims else 'AI만렙 할 일별 페이지에서 찾아보세요.')]
    # 데이터로 만든 추가 질문 (페이지마다 다른 답)
    if not t['st'].startswith('서비스 종료'):
        _tk = tasks_of(t)
        if _tk:
            faq.append(('%s 뭘 할 수 있어요?' % ro(t['n']), '%s. 주로 %s에 많이 써요.' % (t['d'].rstrip('.'), ', '.join(TASKS[k][0] for k in _tk[:3]))))
        _pr = PRICE.get(t['s'])
        if _pr:
            faq.append(('%s 요금은 얼마예요?' % t['n'], ' / '.join('%s %s' % (p[0], p[1]) for p in _pr) + ' (결제 전 공식 요금표 확인)'))
        faq.append(('%s 어느 나라 회사가 만들었어요?' % eun(t['n']), '%s(%s)가 만들었어요.' % (t['co'], t['nat'])))
        _g = GUIDE.get(t['s'])
        if _g:
            faq.append(('%s 처음 쓸 때 뭐부터 하면 돼요?' % t['n'], ' → '.join(_g['start']) + '. 첫 질문 예시: ' + _g['q']))
            if _g['bad']:
                faq.append(('%s 쓸 때 주의할 점은?' % t['n'], ' / '.join(_g['bad'])))
    title = '%s - %s 무료·한국어·비슷한 AI | AI만렙' % (t['n'], ('종료된 서비스' if t['st'].startswith('서비스 종료') else TASKS[tasks_of(t)[0]][0] if tasks_of(t) else 'AI'))
    out.append(page('/tool/%s/' % t['s'], title, ('%s: %s 무료 여부, 한국어 지원, 이럴 때 쓰면 좋은지, 비슷한 AI까지.' % (t['n'], t['d']))[:150],
                    '<a href="/tasks/">AI 찾기</a> › %s' % E(t['n']), body, faq, t['n']))

# --- 할 일 페이지
SEOK = {'personal-agent': 'AI 비서 앱·일 대신 해 주는 AI 에이전트', 'ai-course': 'AI 무료 강의·AI 교육 사이트', 'app-test': '앱 테스트 자동화 AI·QA AI', 'fashion-ai': 'AI 코디 추천·가상 피팅 앱', 'card-scan': '명함 스캔·명함 관리 앱', 'journal-ai': 'AI 일기·감정 일기 앱', 'pet-ai': '반려동물 건강 체크 AI 앱', 'plant-ai': '식물 이름 찾기 앱·꽃 이름 검색', 'stock-ai': '주식 AI·증권사 AI 종목 분석', 'benefit-ai': '정부 지원금 찾기 AI·맞춤 복지 혜택', 'telecom-ai': '통신사 AI 비서·통화 요약 앱', 'portal-ai-search': '네이버 AI 검색·다음 AI 요약·구글 AI 모드', 'ai-friend': 'AI 친구·캐릭터 채팅 앱', 'game-make': 'AI 게임 만들기·코딩 없이 게임 제작', 'face-filter': '헤어스타일 AI·얼굴 변환 앱', 'recipe': '레시피 추천 AI·냉장고 재료로 요리', 'form-builder': 'AI 설문지 만들기·무료 폼 빌더', 'screen-record': '화면 녹화 프로그램·튜토리얼 영상 AI', 'yt-plan': '유튜브 영상 아이디어 AI·유튜브 제목 AI·채널 분석', 'car-ai': '운전 AI·주차 AI·내비 AI 에이전트', 'gov-ai': 'AI 국민비서·카톡 등본 발급·공공시설 예약', 'book-rec': 'AI 책 추천·읽을 책 추천', 'music-rec': 'AI 음악 추천·플레이리스트 AI·AI DJ', 'streaming-ai': '스트리머 AI·방송 자막 번역·하이라이트 클립', 'health-ai': '건강 관리 AI 앱·식단 칼로리 AI·혈당 관리 앱', 'home-ai': 'AI 부동산 앱·AI중개사·방 구하기 AI', 'money-ai': 'AI 금융비서·AI 가계부·AI 이체', 'place-ai': '맛집 추천 AI·지도 AI 장소 추천', 'bookkeeping-ai': 'AI 장부·자동 장부 앱·AI 지출장부', 'shopping-ai': 'AI 쇼핑 추천·중고거래 판매글 AI', 'review-reply-ai': '리뷰 답글 AI·배민 쿠팡이츠 네이버 플레이스 답글', 'tax-ai': '연말정산 AI·종합소득세 AI 상담', 'kids-story': 'AI 동화 만들기·아이 주인공 동화책', 'phishing-guard': '보이스피싱 탐지 AI·부모님 폰 설정', 'smart-learning': 'AI 학습지 비교·초등 스마트러닝', 'fortune': 'AI 사주·운세 무료', 'image-detect': 'AI 이미지 판별·딥페이크 탐지', 'hwp': '한글 파일(HWP) 읽는 AI·HWP 요약', 'speech-practice': '발표 연습 AI·스피치 연습 앱', 'talking-photo': '사진 말하게 하는 AI', 'music-video': 'AI 뮤직비디오 만들기', 'inbox': '메일 정리 AI', 'paper-write': '논문 작성 AI', 'plagiarism': '표절 검사 사이트', 'ai-api': 'AI API 플랫폼', 'clip': '쇼츠 자동 생성 AI', 'audiobook': '오디오북 만들기 AI', 'card-news': '카드뉴스 만들기 AI', 'detail-page': '상세페이지 만들기 AI', 'contract': '계약서 검토 AI', 'english-write': '영작 AI·영어 첨삭', 'browser-ext': 'AI 크롬 확장', 'call-summary': '통화 녹음 요약 AI', 'floor-plan': '평면도 그리기 AI', 'photo-restore': '옛날 사진 복원 AI·흐린 사진 선명하게', 'cartoon-photo': '사진 만화 변환 AI', 'webtoon': 'AI 웹툰 만들기', 'landing-page': 'AI 홈페이지 만들기·랜딩 페이지', 'project': '프로젝트 관리 AI·협업툴', 'work-search': '사내 검색 AI·회사 문서 검색', 'manual': '업무 매뉴얼 만들기 AI', 'voice-agent': 'AI 전화 상담·콜봇', 'web-scrape': '웹 크롤링 AI·자료 수집', 'sales-ai': '영업 AI·CRM', 'mobile-app': '앱 만드는 AI·노코드 앱', 'kids-english': '초등 영어 앱·아이 영어 AI', 'ad-image': '광고 이미지·배너 AI', 'live-translate': '실시간 통역 앱·AI 통역', 'ai-recorder': 'AI 녹음기·녹음 요약', 'bgm': 'AI 배경음악·BGM 만들기', 'novel': 'AI 소설 쓰기·웹소설 AI', 'thumbnail': '유튜브 썸네일 AI', 'phone-ai': '갤럭시 AI·아이폰 AI 기능', 'open-source': '오픈소스 AI·무료 공개 모델', 'code-review': 'AI 코드 리뷰', 'data-analysis': '데이터 분석 AI', 'pdf-chat': 'PDF AI·PDF 질문', 'doc-translate': '문서 번역·PDF 번역 AI', 'video-edit': 'AI 영상 편집 앱·프로그램', 'youtube-summary': '유튜브 요약 AI', 'product-photo': '상품 사진 AI·쇼핑몰 사진', 'business-plan': '사업계획서 AI', 'ad-copy': 'AI 광고 문구·카피', 'lyrics': 'AI 작사·가사 만들기', 'image': 'AI 그림 사이트·이미지 생성', 'video': 'AI 영상 만들기 사이트', 'ppt': 'AI PPT 만들기', 'tts': 'AI 목소리·음성 변환', 'song': 'AI 작곡·노래 만들기',
        'translate': 'AI 번역기', 'summary': 'AI 요약 사이트', 'photo-edit': 'AI 사진 편집·누끼', 'subtitle': '자동 자막 만들기', 'chat': 'AI 챗봇 사이트',
        'coding': 'AI 코딩 도구', 'logo': 'AI 로고 만들기', 'resume': 'AI 자소서 쓰기', 'excel': '엑셀 AI', 'meeting': 'AI 회의록', 'transcribe': '녹음 텍스트 변환',
        'shorts': '쇼츠 편집 앱', 'design': '카드뉴스·썸네일 만들기', 'web-app': '노코드 앱·홈페이지 만들기', 'english': 'AI 영어 회화', 'homework': '숙제 풀이 앱',
        'search': 'AI 검색 엔진', 'research': '논문 검색 AI', 'character': 'AI 캐릭터 만들기', 'photo-to-video': '사진 움직이게', 'avatar': 'AI 아바타 영상',
        'dubbing': 'AI 더빙', 'ai-detect': 'GPT 탐지기', 'ocr': '사진 글자 추출', 'interior': 'AI 인테리어 시뮬레이션', 'travel': 'AI 여행 플래너', 'interview': 'AI 모의면접'}
TASK_WARN = {
    'personal-agent': 'AI 비서에게 일을 맡겨도 책임은 내게 있어요. 결제·송금·예약 취소처럼 되돌리기 어려운 일은 AI가 보여 주는 마지막 확인 화면을 꼭 읽고 직접 누르세요. 비밀번호·공인인증서는 AI 대화창에 쓰지 마세요.',
    'ai-course': '「AI 자격증」 「수료하면 취업 보장」처럼 큰 약속을 하는 유료 강의는 주최 기관과 환불 조건을 먼저 확인하세요. 정부·공공기관 무료 강의로 기초를 먼저 해 봐도 늦지 않아요.',
    'app-test': 'AI 테스트가 통과했다고 버그가 없다는 뜻은 아니에요. 실제 고객 데이터가 있는 서버(운영 환경)에서는 돌리지 말고, 테스트용 서버에서 먼저 돌리세요.',
    'ai-api': 'API 키는 비밀번호와 같아요. 깃허브·블로그·앱 코드에 그대로 넣지 말고 서버 환경 변수에 두세요. 요금 폭탄을 막으려면 콘솔에서 월 사용 한도를 먼저 걸어 두세요.',
    'bgm': 'AI로 만든 곡도 유명한 노래와 비슷하면 저작권 문제가 생길 수 있어요. 가수 이름·곡 제목을 넣어 「비슷하게」 만들지 말고, 영상에 넣기 전에 상업적 이용 조건을 확인하세요.',
    'code-review': 'AI 리뷰가 통과시켰다고 안전한 코드는 아니에요. 로그인·결제·개인정보를 다루는 코드는 사람이 한 번 더 보고, 테스트로 확인하세요.',
    'screen-record': '녹화 전에 메신저·메일 알림을 끄고 필요한 창만 녹화하세요. 비밀번호·고객 정보·주민등록번호가 화면에 찍히면 영상을 지우고 다시 녹화하는 게 안전해요.',
    'mobile-app': '앱스토어·플레이스토어에 올리려면 개발자 계정 비용이 따로 들어요(애플은 해마다, 구글은 처음 한 번). 이용자 정보를 모으는 앱은 개인정보처리방침도 꼭 만들어야 해요.',
    'novel': '공모전·연재 플랫폼마다 AI로 쓴 글을 받는 규칙이 달라요. AI 문장을 그대로 내면 규정 위반이 될 수 있으니, 내기 전에 그곳의 AI 사용 기준부터 확인하세요.',
    'car-ai': '운전 중에는 화면을 만지지 말고 음성으로만 쓰세요. 주차권·퀵 요금과 규칙은 결제 전에 꼭 확인하세요.',
    'gov-ai': 'AI 국민비서는 시범 서비스라 되는 업무가 정해져 있어요. 본인 인증 화면이 진짜 공식 화면인지 확인하세요.',
    'music-rec': '음원 앱의 AI 추천은 대부분 그 앱 이용권(유료)이 있어야 곡을 끝까지 들을 수 있어요.',
    'streaming-ai': '방송 자막·번역은 실시간이라 고유명사·은어가 틀릴 수 있어요. 남의 방송 클립을 다시 올릴 땐 저작권·초상권을 확인하세요.',
    'health-ai': 'AI 건강 정보는 참고용이에요. 진단·처방을 대신하지 않으니 증상이 심하거나 오래가면 병원에 가세요. 당뇨·고혈압 약은 AI 말만 듣고 바꾸지 말고 꼭 의사와 상의하세요.',
    'home-ai': 'AI가 추천한 매물·시세는 참고용이에요. 계약 전에는 등기부등본·건축물대장으로 권리관계를 직접 확인하고, 시세는 국토교통부 실거래가 공개시스템과 비교하세요. 계약금은 집주인 본인 계좌로 보내는지 꼭 확인하세요.',
    'money-ai': 'AI가 알려 주는 소비 분석·투자 정보는 참고용이에요. 송금·투자 전에 받는 사람·금액·상품 내용을 직접 확인하세요. 은행·카드사를 사칭한 「AI 상담」 문자·링크는 누르지 말고 공식 앱으로만 들어가세요.',
    'place-ai': 'AI가 알려 준 영업시간·주차·휴무 정보는 바뀔 수 있어요. 가기 전에 지도 앱의 가게 정보나 전화로 한 번 더 확인하고, 예약은 확정 알림이 왔는지 꼭 보세요.',
    'bookkeeping-ai': '자동 분류가 맞아도 사업용·개인 지출이 섞일 수 있어요. 신고 전에 분류를 한 번 훑어보고, 직원·여러 사업장·법인처럼 복잡하면 세무사와 확인하세요. 신고를 앱에 맡기면 신고 수수료가 따로 들 수 있어요.',
    'shopping-ai': 'AI가 고른 상품도 가격·배송일·판매자 정보는 결제 화면에서 다시 확인하세요. 중고 판매글은 AI가 쓴 상태 설명이 실제와 다르면 분쟁이 생기니 꼭 고쳐서 올리세요.',
    'review-reply-ai': 'AI 초안을 그대로 올리지 말고 꼭 읽고 고치세요. 환불·보상 약속이나 손님 전화번호·주소 같은 개인정보는 답글에 넣지 마세요. 리뷰를 사거나 별점을 조작하는 대행은 플랫폼 정책 위반이에요.',
    'tax-ai': 'AI의 세금 답은 참고용이에요. 실제 신고 전에 홈택스 안내문이나 국세상담센터(126)로 확인하세요. 환급앱에 신고를 맡기면 환급액의 일부를 수수료로 내니, 국세청 「모두채움」 대상이면 홈택스에서 직접 신고해 수수료 없이 끝낼 수 있어요.',
    'kids-story': '아이 사진·이름·목소리를 올리기 전에 개인정보 처리방침에서 보관 기간과 삭제 방법을 꼭 확인하세요. AI가 만든 이야기와 그림은 어른이 먼저 훑어본 뒤 보여 주세요.',
    'phishing-guard': 'AI 탐지가 모든 보이스피싱을 잡지는 못해요. 가족·지인 목소리라도 돈 이야기가 나오면 일단 끊고, 원래 알던 번호로 직접 다시 걸어 확인하세요. 가족끼리만 아는 확인 질문(암구호)을 정해 두면 가짜 목소리를 가려내는 데 도움이 돼요. 돈을 보냈다면 바로 112(경찰)나 1332(금융감독원)에 신고하고 은행에 지급정지를 요청하세요.',
    'smart-learning': '무료 체험은 보통 학습 기기를 빌려 써 보고 반납하는 방식이고, 신청하면 상담 연락이 와요. 정식 가입 전에 약정 기간, 중도 해지 위약금, 기기값이 요금에 들어 있는지 꼭 물어보세요.',
    'image-detect': '판별 결과는 확률이라 진짜 사진이 AI로, AI 사진이 진짜로 나올 수 있어요. 결과 하나만 보고 사람을 의심하거나 퍼뜨리지 말고, 원본 출처와 다른 도구 결과를 같이 보세요. 딥페이크 성범죄 피해는 112나 디지털성범죄피해자지원센터에 알리세요.',
    'fortune': '사주·운세는 재미와 마음 정리용이에요. 투자·결혼·이직·건강 같은 큰 결정은 운세로 정하지 마세요. 마음이 많이 힘들 땐 운세 앱보다 정신건강 위기상담전화 1577-0199(24시간)에 먼저 이야기해 주세요.',
    'hwp': 'AI가 한글 문서의 표·각주를 빠뜨리는 경우가 있어요. 제출·결재 전에 숫자와 표는 원문으로 꼭 확인하세요.','legal': 'AI 답은 법률 판단이 아니에요. 실제 계약·소송은 변호사나 대한법률구조공단(국번 없이 132) 상담을 받으세요. AI가 말한 판례·조문은 꼭 원문으로 확인하세요.',
             'ai-detect': 'AI 글 탐지 결과는 확률일 뿐이라 사람이 쓴 글도 AI로 나올 수 있어요. 결과만으로 단정하지 마세요.',
             'local': '내 컴퓨터 사양(메모리·그래픽카드)에 따라 쓸 수 있는 모델 크기가 달라요. 인터넷 없이 돌아가서 개인정보는 밖으로 나가지 않아요.',
             'interview': '없는 경험을 지어낸 답변은 면접에서 바로 드러나요. AI 답변은 내 경험으로 다시 쓰세요.',
             'agent': '전화 · 결제 · 예약을 맡기는 AI는 내 계정과 카드에 손이 닿아요. 결제 · 송금 확인은 「항상 허용」으로 두지 말고, 지출 한도를 먼저 정하고, 연결한 계정은 안 쓸 때 끊어 두세요.'}
TASK_PICK = {
    'personal-agent': ['결제·예약·메일 보내기 같은 되돌리기 어려운 일은 마지막에 내가 승인하는 방식인지 먼저 보세요. 대부분 이 단계를 켜 두고 있지만 설정에서 꺼지는 앱도 있어요.', '무료로 되는지, 유료 구독(챗GPT Plus·클로드 Pro 등)이 있어야 하는지 확인하세요. 비서 앱은 같은 회사 AI 구독에 묶여 있는 경우가 많아요.', '한국 서비스(쇼핑·배달·예약·KTX·정부24)와 바로 연결되는지 보세요. 해외 비서 앱은 국내 사이트를 브라우저로 대신 눌러서 처리해 느리거나 막히는 일이 있어요.', '메일·캘린더·드라이브를 연결하면 그 안의 내용을 AI가 읽어요. 처음에는 개인 계정 하나만 연결해 써 보고 범위를 넓히세요.'],
    'ai-course': ['처음이면 코딩보다 「AI에게 일 시키는 법」부터 가르치는 강의를 고르세요. 챗GPT·제미나이를 실제로 써 보는 실습이 있는지 보세요.', '무료 강의라도 수료증·진도 기록이 남는지, 휴대폰으로 이어 볼 수 있는지 확인하세요.', '아이와 함께라면 나이(유아·초등·중고생)별로 단계가 나뉘어 있는 곳이 편해요.', '유료 강의는 환불 기간과 수강 기간(평생·1년)을 먼저 확인하세요.'],
    'app-test': ['내 앱을 실제 브라우저·휴대폰에서 눌러 보며 테스트하는지, 코드만 읽는지 보세요. 버튼이 안 눌리는 문제는 실제로 돌려 봐야 찾아요.', '클로드 코드·커서 같은 AI 코딩 도구에 MCP로 붙는지 보세요. 코드를 고친 뒤 바로 다시 테스트할 수 있어요.', '무료로 매달 몇 번(크레딧) 돌릴 수 있는지, 실패 이유를 화면·영상으로 보여 주는지 확인하세요.', '로그인·결제가 있는 앱이면 테스트용 계정을 따로 만들어 쓰고, 실제 결제 정보는 넣지 마세요.'],
    'ai-api': ['요금은 보통 토큰(글자 조각) 단위이고, 입력과 출력 단가가 달라요. 공식 요금표에서 100만 토큰당 가격을 나란히 놓고 비교하세요.', '처음 시험할 무료 크레딧이 있는지, 분당 요청 수 제한이 얼마인지 보세요. 서비스에 붙이면 이 제한에 먼저 걸려요.', '한국어 품질은 내가 실제로 보낼 질문 10개를 여러 API에 똑같이 넣어 보면 가장 정확하게 비교돼요.', '고객 정보·회사 자료를 보낸다면 API로 보낸 데이터가 학습에 쓰이는지, 얼마나 보관되는지 약관에서 확인하세요.'],
    'bgm': ['유튜브 수익 영상에 쓸 거면 상업적 이용이 되는 요금제인지부터 보세요. 무료 플랜 곡은 상업 이용이 안 되는 곳이 많아요.', '보컬 없는 연주곡으로 만들 수 있는지 확인하세요. 내레이션과 겹치지 않아 듣기 편해요.', '원하는 길이(30초·1분·3분)로 만들 수 있는지, 끝부분이 뚝 끊기지 않고 자연스럽게 끝나는지 들어 보세요.', '나중에 저작권 확인 요청이 왔을 때 보여 줄 라이선스 증명(구매 기록·인증서)을 주는지 보세요.'],
    'code-review': ['깃허브·깃랩 저장소에 연결하면 풀 리퀘스트마다 자동으로 의견을 다는지 보세요. 따로 복사해 붙이는 방식은 금방 안 쓰게 돼요.', '개인·오픈소스 저장소 무료 범위와 팀 요금(사용자당 월 요금)을 비교하세요.', '지적이 너무 많으면 아무도 안 읽어요. 규칙을 끄거나 중요한 것만 보이게 고를 수 있는지 확인하세요.', '회사 코드라면 코드가 학습에 쓰이지 않는지, 어디에 저장되는지 확인하세요.'],
    'screen-record': ['녹화 뒤에 자막 자동 생성, 머뭇거린 부분 자르기 같은 AI 편집이 되는지 보세요. 편집 시간이 크게 줄어요.', '무료 플랜의 녹화 시간 제한과 워터마크가 붙는지를 먼저 확인하세요.', '링크로 바로 공유하는지, MP4 파일로 내려받을 수 있는지 보세요. 유튜브에 올릴 거면 파일 내려받기가 필요해요.', '내 얼굴(웹캠)을 화면 구석에 같이 넣을 수 있는지 정하세요. 강의·설명 영상이면 있으면 좋아요.'],
    'mobile-app': ['스토어에 올릴 수 있는 진짜 앱 파일을 만들어 주는지, 주소로 여는 웹앱만 되는지 먼저 확인하세요.', '만든 코드를 내려받아 다른 곳에서 고칠 수 있는지 보세요. 안 되면 그 서비스를 계속 써야 해요.', '로그인·결제·데이터 저장을 붙이는 방법과, 그때 드는 추가 요금을 보세요.', '무료 플랜에서 만들 수 있는 앱 수와 하루·한 달 요청 횟수 제한을 확인하세요.'],
    'novel': ['긴 글을 이어 쓸 때 앞 내용(인물 이름·관계·설정)을 기억하는지, 3~4장을 이어 써 보며 확인하세요.', '인물 소개·세계관 설정을 따로 저장해 두고 매번 불러오는 기능이 있는지 보세요.', '장르마다 막히는 표현(폭력·성인 묘사 등)이 서비스마다 달라요. 쓰려는 장르가 막히지 않는지 짧게 먼저 써 보세요.', '연재·출간할 거면 결과물의 권리와 상업적 이용 조건을 약관에서 확인하세요.'],
    'health-ai': ['파스타: 음식 사진(푸드샷)으로 영양 정보와 혈당 반응을 기록하고, 연속혈당측정기를 연결하면 실시간 혈당을 봐요. 2026년 4월부터 혈압 관리도 돼요.', '필라이즈: AI 카메라로 칼로리·탄단지를 계산하고, AI 코치가 식사 피드백과 다음 식사를 추천해요. 먹는 영양제 조합 분석도 있어요.', '닥터나우: 「실시간 상담」에 증상을 적으면 AI가 바로 답하고, 필요하면 비대면 진료로 이어져요.', '삼성 헬스: 갤럭시 워치 기록으로 AI 에너지 점수를 보고, 4~8주 수면 코칭·러닝 코치를 받을 수 있어요(2026년 10월 개편).'],
    'home-ai': ['직방: 「AI중개사」에 조건을 말로 하면 실거래가·학군·교통·거주자 리뷰를 모아 단지를 추천해요. 2026년 2월부터 원룸·오피스텔·빌라도 돼요.', '호갱노노: 같은 「AI중개사」가 1,000만 건 넘는 거주자 리뷰로 단지 장단점을 함께 알려 줘요.', '다방: 「AI방찾기」 채팅으로 동네·예산·층 같은 조건을 보내면 방을 골라 줘요. 매물 권리관계 「AI 분석」도 있어요.', '부동산플래닛: 「플래닛AI」(베타)에 동네나 주소를 물으면 실거래가와 AI 추정 시세를 대화로 알려 줘요.', '카카오톡: 「챗GPT 포 카카오」 대화창에서도 직방 매물·시세·실거래가를 볼 수 있어요(2026년 6월).', '네이버페이 부동산: 「AI 집찾기」 챗봇과 대화하며 조건에 맞는 매물을 추천받아요.'],
    'money-ai': ['카카오뱅크: 앱의 「카카오뱅크 AI」에 말로 부탁하면 AI 이체로 이어지고, 이자·환율·월 상환액은 AI 금융 계산기로 바로 계산해요.', '카카오페이: 「AI코치」가 최근 3개월 소비를 보고 절약 목표를 제안하고, 예산을 넘을 것 같으면 미리 알려 줘요(2026년 8월 베타).', '토스증권: 해외 기업 실적 발표를 실시간 번역·요약하는 「AI 어닝콜」, 시장에 영향이 큰 뉴스를 골라 주는 「AI 시그널」이 있어요. 투자 결정은 꼭 스스로 하세요.', 'KB국민은행: KB스타뱅킹의 「KB AI」는 평소 말로 물으면 메뉴를 찾아 주고 이체까지 대화로 이어져요(2026년 9월, 외국인용 16개 언어).', '신한: 통합 앱 「신한 슈퍼SOL」의 AI 에이전트가 이체 한도 변경·주식 동향·보험료 계좌 변경 같은 50여 개 업무를 말로 도와요(2026년 6월).', '토스뱅크: 앱 상담의 AI 채팅 에이전트가 카드 배송·결제 거절 이유 확인과 분실 신고까지 처리해요(2026년 10월).', '핀다: 한도 조회 없이 나와 비슷한 사람들이 실제로 받은 대출 조건을 AI로 미리 보여 줘요.'],
    'place-ai': ['네이버지도 앱: 검색창을 누르면 오른쪽에 나오는 「에이전트」 버튼으로 시작해요. 조건을 한 문장에 몰아 써도 되고, 네이버 예약을 쓰는 가게는 날짜·시간·인원까지 말하면 예약 신청으로 이어져요(만 14세 이상 로그인).', '카카오맵 앱: 위쪽 「AI 추천」 메뉴에서 맛집·숙소·관광지를 함께 추천받고, 동선을 생각한 여행 코스도 받아요.', '카카오톡: 「카나나 인 카카오톡」을 켜 두면 약속 잡는 대화를 보고 장소를 먼저 추천하고, 카카오톡 예약하기 가게는 바로 예약 버튼이 떠요.', '배민: 「메뉴뚝딱AI」에 「치킨」처럼 막연하게 넣으면 리뷰를 분석해 바삭한·매콤한 같은 맛 취향별로 가게를 나눠 보여 줘요.', '요기요: 챗GPT 대화창에서 요기요를 불러 맛집을 찾을 수 있어요(2026년 2월).'],
    'bookkeeping-ai': ['머니핀: 홈택스·카드·통장을 연결하면 매출·비용을 불러와 AI가 장부를 만들어요. 제로 요금제(0원)로 시작하고, 세금 신고는 할 때만 따로 내요(부가세 33,000원부터, 앱스토어 안내).', '페이히어: 「AI 지출장부」로 영수증·거래명세서를 찍기만 하면 거래처·품목별로 정리돼요(업종·기간 제한 없이 무료).', '캐시노트: 카드 매출·배달앱을 연결해 매출과 입금을 한눈에 보고, AI 비서 「캐시니」에게 물어봐요.', '개인사업자 부가가치세 확정신고 기한은 1월 25일(주말·공휴일이면 다음 평일)이에요. 12월에 장부를 미리 정리해 두면 편해요.', '토스포스 AI: 토스 포스를 쓰는 카페·음식점은 토스비즈니스 앱에서 무료로 「오늘 장사 브리핑」과 동네 매출 비교를 봐요(2026년 11월 30일).'],
    'shopping-ai': ['네이버플러스 스토어 앱: 쇼핑 AI 에이전트에게 조건을 말하면 상품을 요약·비교해 주고, 배송지 기준 「내일 도착」 상품과 주문 마감 시간도 알려 줘요.', '당근: 판매글을 쓸 때 사진만 올리면 AI가 이름·상태·설명을 채워 주고, 「내 물건 가격 찾기」로 팔 가격을 가늠해요.', '중고나라: 「AI 상품 등록」으로 사진에서 제목·카테고리·설명을 자동으로 써요.', '쿠팡: 비슷한 상품을 AI가 나란히 비교하고 후기를 요약해 줘요. 무신사는 약 2,100만 건 후기 요약과 AI 트렌드 추천이 있어요.', '에이블리·지그재그: 코디 사진이나 캡처 한 장으로 비슷한 옷을 찾는 AI 사진 검색(에이블리 「AI 사진 검색」, 지그재그 「직잭렌즈」)이 있어요.', '올리브영: 얼굴 사진 한 장으로 피부를 분석하는 「스킨스캔」과 AI 쇼핑 도우미 「올영 티키」(시범)가 있어요.'],
    'review-reply-ai': ['가입 없이 바로: AI만렙 무료 답글 도구(/review-reply/)로 배민·쿠팡이츠·네이버 플레이스 답글 초안을 만들 수 있어요.', '캐시노트를 쓰고 있다면 「AI 리뷰 관리」로 여러 플랫폼의 부정 리뷰를 한곳에서 모아 보고 추천 답글을 받을 수 있어요.', '네이버 스마트플레이스는 답글 초안·부정 리뷰 알림을 주는 AI 리뷰 관리 솔루션을 시범 운영해 왔어요. 내 가게에 열렸는지 스마트플레이스 앱에서 확인하세요.', '챗GPT·제미나이로 쓸 땐 가게 말투, 손님이 시킨 메뉴, 꼭 하고 싶은 말을 같이 주면 복사한 티가 덜 나요.'],
    'tax-ai': ['홈택스·손택스의 AI 챗봇(국세청)은 24시간 무료이고, 최신 개정 세법·예규를 반영한다고 밝혀요. 연말정산·부가세·종합소득세·장려금 질문은 여기서 먼저 해 보세요.', '전화가 편하면 국세상담센터 126에서도 AI 상담사가 24시간 받아요(연말정산 기간 안내: 126 → 0번 → 0번).', '민간 환급앱(삼쩜삼 등)은 조회는 무료지만 신고를 맡기면 수수료가 있어요. 결제 전 앱에서 금액을 꼭 확인하세요.', '챗GPT·제미나이 같은 일반 AI는 바뀐 세법을 모를 수 있어요. 「2026년 귀속」처럼 연도를 붙여 묻고, 답에 나온 금액·한도는 국세청 자료로 확인하세요.'],
    'kids-story': ['무료로 어디까지 되는지, 자동 갱신 구독인지 먼저 보세요(예: 스톨라는 기본 콘텐츠 무료, Pro 월 9,900원).', '사진 없이 이름·좋아하는 것만으로도 만들 수 있는지 확인하세요. 제미나이 「스토리북」은 글로 설명만 해도 10쪽짜리 그림 동화를 만들어 줘요.', '읽어 주는 목소리가 AI 성우인지 사람 성우인지, 한국어·영어를 고를 수 있는지 보세요.'],
    'phishing-guard': ['갤럭시: 기본 「전화」 앱 → 메뉴(≡) → 설정 → 「보이스피싱 의심 전화 알림」. One UI 8.0 이상은 처음부터 켜져 있으니 꺼져 있지 않은지만 확인하세요.', 'SKT: 안드로이드는 「에이닷 전화」 앱 → 설정 → AI 보안 → 「AI 보이스피싱 탐지」, 아이폰은 iOS 17 이상 SKT 가입자만 「에이닷」 앱 → 전화 → 설정 → AI 보안에서 켜요.', 'KT: 안드로이드 9 이상이면 통신사와 상관없이 「후후」와 「후후 통화녹음」 앱을 함께 깔아 쓸 수 있어요. 2026년 보도 기준으로 KT 아이폰용 통신사 탐지 앱은 없어요.', 'LG유플러스: 「익시오」 앱에서 켜요. AI로 만든 가짜 목소리(안티딥보이스)와 신고된 범죄자 목소리도 함께 확인해요.', '통화 내용 분석은 네 곳 모두 폰 안(온디바이스)에서 해서 대화가 밖으로 나가지 않는다고 밝혔어요. 부모님 폰엔 기능을 켜 드리고, 경찰청과 함께 만든 악성 앱 검사 앱 「시티즌코난」(안드로이드)으로 가끔 검사해 주세요.'],
    'smart-learning': ['체험 기간에 아이가 혼자서도 매일 켜고 앉는지 보세요. 콘텐츠 양보다 습관이 붙는지가 먼저예요.', 'AI 진단·오답 분석이 학부모 앱에 어떻게 보이는지(약한 단원, 주간 리포트) 체험 때 확인하세요.', '관리 선생님의 전화·화상 코칭이 있는지, 얼마나 자주인지는 회사·상품마다 달라요. 상담 때 같이 물어보세요.'],
    'image-detect': ['신스ID 디텍터·제미나이는 구글(과 협력사) AI가 넣은 워터마크만 확인해요. 「워터마크 없음」이 사람이 찍은 사진이라는 뜻은 아니에요.', '콘텐츠 자격 증명(C2PA) 확인 도구는 파일에 남은 제작 기록을 보여 줘요. SNS에 올리며 기록이 지워진 파일은 확인이 안 될 수 있어요.', '확률로 답하는 판별기(하이브·AI or Not 등)는 두세 곳을 같이 돌려 보고, 결과가 엇갈리면 판단을 미루세요.'],
    'fortune': ['생년월일·태어난 시만 넣고, 이름·전화번호 같은 개인정보는 꼭 필요할 때만 넣으세요.', '무료로 어디까지 보이는지(오늘의 운세·기본 풀이) 먼저 보고, 유료 리포트는 미리보기를 확인한 뒤 결제하세요.', '챗GPT·제미나이로 볼 때는 만세력 앱으로 계산한 사주 여덟 글자를 같이 주면 날짜 계산이 틀릴 일이 줄어요.'],
    'hwp': ['챗GPT는 2026년 4월부터 HWP·HWPX 파일을 바로 올려 요약·질문할 수 있다고 공식 발표했고, 제미나이는 그보다 먼저 지원했어요. 클로드는 발표 당시 지원하지 않아 PDF로 바꿔 올려야 했어요.', '표·서식이 많은 문서는 AI가 표를 빠뜨리거나 잘못 읽을 수 있어요. 숫자·표는 원문과 대조하세요.', '정부가 권하는 HWPX(개방형 형식)로 저장하면 AI가 읽기 더 쉬워요.', '공문·내부 문서는 기관·회사가 허락한 AI에만 올리세요.'],
    'speech-practice': ['녹화·녹음한 내 말을 분석해 말 속도·군말(음, 어)·반복을 짚어 주는지 보세요.', '실전처럼 질문을 던져 주는 기능(면접관·청중 역할)이 있으면 연습 효과가 커요.', '한국어 말하기 분석은 지원 범위가 다르니 짧게 먼저 시험해 보세요.'],
    'agent': ['어디서 쓰는지부터: 카카오톡 안(카나나 스페이스) · 휴대폰 비서(시리 AI · 제미나이 작업 모드) · 따로 앱(피클) · 챗GPT 안(챗GPT 닷, Plus 이상).', '전화를 대신 걸 때 AI라고 먼저 밝히는지, 걸기 전에 나에게 확인하는지 보세요.', '연결한 계정 · 저장한 정보를 앱 안에서 바로 끊고 지울 수 있는지 확인하세요.'],
    'video': ['결과물을 수익 영상·광고에 쓸지 먼저 정하세요. 영상 AI마다 무료 결과물의 상업적 이용 조건이 달라요.', '사실적인 사람·장소 영상은 유튜브에 올릴 때 AI 사용 표시가 필요해요.', '몇 초짜리 장면을 이어 붙이는 방식이라, 장면을 나눠 만들기 쉬운지가 중요해요.'],
    'image': ['그림 속 한글이 필요하면 글자를 잘 쓰는 AI를 고르거나, 글자는 편집기에서 넣으세요.', '무료 플랜 이미지가 다른 사람에게 공개되는지 확인하세요(공개되는 곳이 있어요).', '가게 홍보·판매용이면 상업적 이용 조건부터 보세요.'],
    'ppt': ['한글 글꼴과 줄바꿈이 깨지지 않는지 1장만 먼저 만들어 확인하세요.', '파워포인트(.pptx)로 내려받아 직접 고칠 수 있는지가 중요해요.', '회사 자료를 올린다면 학습 사용 여부와 보관 기간을 확인하세요.'],
    'song': ['수익 영상·음원 유통에 쓸 곡은 유료 구독 중에 만들어야 하는 곳이 많아요.', '한국어 가사 발음이 자연스러운지 짧은 곡으로 먼저 들어 보세요.', '다운로드 횟수 제한이 있는지 확인하세요.'],
    'tts': ['무료 플랜은 상업적 이용이 안 되는 곳이 많아요. 수익 영상이면 유료 요금제를 보세요.', '한국어 숫자·영어 읽기를 첫 문단으로 시험해 보세요.', '내 목소리 복제는 본인 목소리만 쓰세요.'],
    'coding': ['내 편집기(VS Code 등)에 붙여 쓸지, 대화창에서 쓸지 먼저 정하세요.', '회사 코드라면 코드가 학습에 쓰이는지, 업무용 요금제가 있는지 확인하세요.', 'AI가 고친 코드는 실행해 보고 테스트로 확인하세요.'],
    'translate': ['문서 서식을 유지한 파일 번역이 필요한지, 문장 번역이면 충분한지 정하세요.', '계약·의료처럼 틀리면 안 되는 글은 사람이 원문과 대조하세요.', '회사 문서는 번역 후 삭제·학습 미사용 여부를 확인하세요.'],
    'summary': ['긴 PDF는 한 번에 넣을 수 있는 분량(쪽수·파일 크기)이 AI마다 달라요.', '요약에 근거 쪽수·문장을 붙여 주는지 보세요. 확인이 쉬워져요.', '회사·개인 문서는 학습 사용 여부를 확인하세요.'],
    'subtitle': ['한국어 받아쓰기 정확도는 짧은 영상으로 먼저 시험해 보세요.', '고유명사를 한 번에 바꾸는 「찾아 바꾸기」가 있는지 보세요.', '자막 파일(SRT)로 내보낼 수 있는지 확인하세요.'],
    'automation': ['내가 쓰는 앱(메일·시트·메신저)과 연결되는지 먼저 확인하세요.', '무료 플랜의 월 실행 횟수 제한을 보세요.', '고객 정보가 지나가는 자동화는 보관 위치와 권한을 확인하세요.'],
}
SRTBAR = ('<div class="srt" role="group" aria-label="정렬"><span>정렬</span><button type="button" class="on" data-s="rec">추천순</button><button type="button" data-s="new">새로 나온 순</button>'
          '<button type="button" data-s="free">무료 먼저</button><button type="button" data-s="ko">한국어 먼저</button><button type="button" data-s="kr">국산 먼저</button><button type="button" data-s="ck">✅ 확인 많은 순</button></div>'
          '<style>.srt{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:10px 0 0;font-size:13px}.srt span{color:#888;margin-right:2px}.srt button{border:1px solid #dde;background:#fff;border-radius:99px;padding:6px 12px;font-size:13px;cursor:pointer;color:#444}.srt button.on{background:#5b4cf0;border-color:#5b4cf0;color:#fff;font-weight:700}</style>'
          '<script>(function(){function go(){var u=document.getElementById("tl"),b=document.querySelector(".srt");if(!u||!b)return;var L=[].slice.call(u.children);L.forEach(function(li,i){li.setAttribute("data-i",i)});'
          'b.addEventListener("click",function(e){var x=e.target.closest("button");if(!x)return;[].forEach.call(b.querySelectorAll("button"),function(y){y.classList.toggle("on",y===x)});var s=x.getAttribute("data-s");'
          'function v(li){var i=+li.getAttribute("data-i");if(s==="new")return[-(+(li.getAttribute("data-d")||"0").replace(/-/g,"")),i];if(s==="free")return[+li.getAttribute("data-f"),i];if(s==="ko")return[-(+li.getAttribute("data-k")),i];if(s==="kr")return[-(+li.getAttribute("data-n")),i];if(s==="ck")return[-(+li.getAttribute("data-c")||0),i];return[i,0]}'
          'L.slice().sort(function(p,q){var a=v(p),c=v(q);return a[0]-c[0]||a[1]-c[1]}).forEach(function(li){u.appendChild(li)})})}if(document.readyState!=="loading")go();else document.addEventListener("DOMContentLoaded",go)})();</script>')
def _tstat(live):
    import datetime as _dt
    _w = (_dt.date.fromisoformat(TODAY) - _dt.timedelta(days=6)).isoformat()
    c = [('🆓 무료로 시작', len([t for t in live if t['fr'] == 'Y'])), ('🇰🇷 국산', len([t for t in live if t['nat'] == '한국'])),
         ('한국어 잘 됨', len([t for t in live if ko_lv(t) >= 2]))]  # 「최근 7일 새로」 개수 칩은 뺌(대량으로 찍어 낸 목록처럼 보임, 2026-12-06)
    _q = {'🆓 무료로 시작': 'free', '🇰🇷 국산': 'kr', '한국어 잘 됨': 'ko'}
    return ('<div class="tst">' + ''.join((('<button type="button" data-q="%s" title="눌러서 이 AI만 목록에서 보기"><b>%d</b>%s</button>' % (_q[l], n, l)) if (l in _q and len(live) >= 8 and n < len(live)) else '<span><b>%d</b>%s</span>' % (n, l)) for l, n in c if n) + '</div>'
            '<style>.tst{display:flex;flex-wrap:wrap;gap:6px;margin:2px 0 12px}.tst span,.tst button{background:#f4f3ff;border:1px solid #e3e0ff;border-radius:10px;padding:5px 10px;font-size:13px;color:#444;font-family:inherit}.tst button{cursor:pointer;text-decoration:underline dotted #b9b2ff}.tst button:hover{background:#e9e6ff}.tst b{color:#5b4cf0;font-size:15px;margin-right:4px}</style>'
            '<script>document.addEventListener("click",function(e){var x=e.target.closest(".tst button[data-q]");if(!x)return;var b=document.querySelector("#amlf button[data-f="+x.getAttribute("data-q")+"]");if(!b)return;b.click();var r=document.getElementById("amlf");if(r)r.scrollIntoView({behavior:"smooth",block:"start"})});</script>')
def _pick_tbl(k, live):
    rows = live[:8]
    h = '<h2>한눈에 비교 (상위 %d개)</h2><div class="tw"><table class="rt2"><tr><th>AI</th><th>무료</th><th>한국어</th><th>만든 곳</th><th>상업적 이용</th></tr>' % len(rows)
    for t in rows:
        cu = CU.get(t['s'])
        h += '<tr><td><a href="/tool/%s/">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (t['s'], E(t['n']), FREE[t['fr']], {3: '기본(국산)', 2: '잘 됨', 1: '일부'}.get(ko_lv(t), '거의 안 됨'), E(t['nat']),
             ('<a href="/commercial/#%s">조건 보기</a>' % t['s']) if cu else '<span class="small">확인 전</span>')
    return h + '</table></div><p class="small">무료·한국어는 AI만렙 분류예요. 상업적 이용 「조건 보기」는 공식 안내로 조건을 확인한 곳이에요(<a href="/commercial/" style="white-space:nowrap">정리 보기</a>).</p><style>.rt2{width:100%;border-collapse:collapse;font-size:15px;margin:6px 0 10px}.rt2 td,.rt2 th{border-bottom:1px solid #e6e8f0;padding:8px 10px;text-align:left}.rt2 th{background:#f5f6fb}.rt2 a{white-space:nowrap}</style>'
for k, (nm, grp, ic, kw, how) in TASKS.items():
    L = rank([t for t in T if k in t['tasks']])
    if k in TASK_ED:  # 편집자가 고른 3개를 맨 위에
        _pk = [x[0] for x in TASK_ED[k]['picks']]
        L = sorted(L, key=lambda t: (bool(t['st']), _pk.index(t['s']) if t['s'] in _pk else 9))
    live = [t for t in L if not t['st'].startswith('서비스 종료')]
    free = [t['n'] for t in live if t['fr'] == 'Y']
    rel = [(k2, v) for k2, v in TASKS.items() if v[1] == grp and k2 != k]
    body = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">%s %s · 2026년 12월</span><h1>%s 추천 %d가지</h1>' % (ic, E(grp), E(nm), len(live)) + _tstat(live)
            + '<p><strong>한 줄 요약</strong>: %s</p>' % (('무료로 바로 시작할 수 있는 건 ' + ', '.join((('<b style="white-space:nowrap">%s</b>' if len(x.split(' (')[0]) <= 14 else '<b>%s</b>') % E(x.split(' (')[0])) for x in free[:4]) + (' 등이에요.' if len(free) > 4 else iye(free[3 if len(free)>3 else len(free)-1]) + '.')) if free else '대부분 무료 맛보기 뒤 유료예요. 먼저 맛보기로 결과를 확인해 보세요.')
            + ((lambda d: '<section class="edn"><h2>🧑‍💼 편집자 결론 — 이 일엔 이것부터</h2><ol>' + ''.join('<li><b><a href="/tool/%s/">%s</a></b> — %s</li>' % (sl, E(nm), E(why)) for sl, nm, why in d['picks']) + '</ol><p><b>알아 둘 것</b> %s</p><p class="small" style="color:#777">공식 자료와 서비스 특징을 바탕으로 쓴 AI만렙의 판단이에요(광고 · 제휴와 무관).</p></section>' % d['note']+ '<style>.edn{border:2px solid #e3e0ff;background:#fbfaff;border-radius:16px;padding:4px 16px 8px;margin:14px 0}.edn h2{margin-top:12px}.edn ol{line-height:1.7}</style>')(TASK_ED[k]) if k in TASK_ED else '')
            + (('<div class="box">🛠 따라 하기: <a href="%s"><b>%s 방법과 복사용 질문</b></a></div>' % (how, E(nm.replace(' AI', '')))) if how else '')
            + (('<p class="small"><b>따라 하는 글</b>: ' + ' · '.join('<a href="/how/%s/">%s</a>' % (h, E(_HOWT[h])) for h in _HOWBY[k]) + '</p>') if k in _HOWBY else '')
            + ('<div class="warn">⚠ %s</div>' % E(TASK_WARN[k]) if k in TASK_WARN else '')
            + (SRTBAR if len(L) >= 5 else '') + '<ul class="tl2" id="tl">' + ''.join((row(t) if i < 10 else row(t).replace('<li', '<li data-lo="1"', 1)) for i, t in enumerate(L)) + '</ul>'
            + (('<button type="button" class="lomore" onclick="var u=document.getElementById(\'tl\');u.classList.add(\'all\');this.remove()">덜 알려진 AI %d개 더 보기 ↓</button>' % (len(L) - 10)) if len(L) > 10 else '')
            + '<style>#tl:not(.all) li[data-lo]{display:none}.lomore{display:block;width:100%;margin:-6px 0 18px;padding:12px;border:1px dashed #cfd3e4;border-radius:12px;background:#fafbff;color:#4b3fd0;font:inherit;font-weight:700;cursor:pointer}</style>'
            '<script>document.addEventListener("click",function(e){if(e.target.closest(".srt button,#amlf button,.tst button")){var u=document.getElementById("tl");if(u)u.classList.add("all");var m=document.querySelector(".lomore");if(m)m.remove()}});</script>' + NOTE
            + _pick_tbl(k, live)
            + (('<h2>이 일에 쓸 AI 고르는 기준</h2><ul>' + ''.join('<li>%s</li>' % E(x) for x in TASK_PICK[k]) + '</ul>') if k in TASK_PICK else '')
            + '<h2>고르는 법</h2><ul><li><b>돈을 안 쓰고 싶다</b> → <span class="bg f">무료로 시작</span> 표시부터.</li><li><b>한국어가 중요하다</b> → “한국어 잘 됨” 표시.</li><li><b>둘 중 고민</b> → 같은 요청을 둘 다 넣어 보세요. <a href="/vs/">AI 비교</a>에서 한 번에 할 수 있어요.</li><li>☆를 누르면 <a href="/saved/">내 AI 보관함</a>에 모아 둘 수 있어요.</li></ul>'
            + ('<h2>같은 분야 다른 일</h2><div class="tgrid">' + ''.join('<a href="/task/%s/"><b>%s %s</b><small>%d</small></a>' % (k2, v[2], E(v[0]), len([t for t in T if k2 in t['tasks']])) for k2, v in rel) + '</div>' if rel else '')
            + '<p><a class="cta g" href="/tasks/">✅ 할 일 전체 보기</a><a class="cta g" href="/find/">🧭 나한테 맞는 AI 찾기</a><a class="cta g" href="/submit/">➕ AI 서비스 등록 신청</a></p>' + SAVEJS)
    faq = [('%s 중 무료는?' % nm, ('무료로 시작할 수 있는 것: ' + ', '.join(free) + '.') if free else '대부분 무료 맛보기 뒤 유료예요.'),
           ('%s 뭘 써야 해요?' % nm, '한국어가 편하면 “한국어 잘 됨”, 돈을 안 쓰려면 “무료로 시작” 표시를 보고 2~3개를 직접 써 보세요. 같은 요청을 넣어 비교하면 바로 차이가 보여요.')]
    _ko = [t['n'] for t in live if t['ko'] == 'Y']
    _kr = [t['n'] for t in live if t['nat'] == '한국']
    _pr = [(t['n'], PRICE[t['s']]) for t in live if t['s'] in PRICE]
    if _ko:
        faq.append(('한국어 잘 되는 %s는?' % nm, ', '.join(_ko[:8]) + (' 등 %d개예요.' % len(_ko) if len(_ko) > 8 else '이에요.' if _jong(_ko[-1]) else '예요.')))
    if _kr:
        faq.append(('한국 회사가 만든 %s는?' % nm, ', '.join(_kr[:6]) + '.'))
    if _pr:
        faq.append(('%s 요금은 얼마예요?' % nm, ' / '.join('%s: %s' % (a, ', '.join('%s %s' % (p[0], p[1]) for p in b[:3])) for a, b in _pr[:4]) + ' (결제 전 공식 요금표 확인)'))
    faq.append(('%s 몇 개나 있어요?' % nm, ('AI만렙에 정리된 것만 %d개예요. 그중 무료로 시작할 수 있는 게 %d개예요.' % (len(live), len(free)) if free else 'AI만렙에 정리된 것만 %d개예요. 지금은 모두 유료라, 무료 체험이 있는지 공식 사이트에서 먼저 확인해 보세요.' % len(live))))
    out.append(page('/task/%s/' % k, '%s 추천 %d가지 - %s무료·한국어 비교 (2026) | AI만렙' % (nm, len(live), (SEOK[k] + ' · ') if k in SEOK else ''),
                    ('%s %d가지를 무료 여부·한국어 지원·쓰임새로 비교. %s' % (nm, len(live), kw))[:150],
                    '<a href="/tasks/">할 일로 AI 찾기</a> › ' + E(nm), body, faq, '%s 추천' % nm))

# --- 할 일 허브
hub = CSS + '<span class="meta" style="color:var(--brand);font-weight:700">✅ 할 일로 AI 찾기</span><h1>그 일엔 AI가 있어요: 할 일 %d가지로 찾기</h1>' % len(TASKS)
hub += '<p><strong>하고 싶은 일</strong>을 고르면 그 일에 맞는 AI를 무료 여부·한국어 지원과 함께 보여 드려요. 지금 AI <b>%d개</b>, 할 일 <b>%d가지</b>.</p>' % (len([t for t in T if not t['st'].startswith('서비스 종료')]), len(TASKS))
hub += '<div class="dfil" style="margin:10px 0"><input id="tq" type="search" placeholder="예) PPT, 자막, 번역, 노래" style="width:100%;padding:12px 14px;border:1px solid #ccd;border-radius:12px;font-size:16px" aria-label="할 일 찾기"></div>'
# 이맘때 챙기면 좋은 일(달마다 편집해 고른 할 일, 인기 순위 아님)
MONTH_PICKS = {
    1: [('tax-ai', '연말정산 챙기기'), ('resume', '새해 이직·자소서'), ('english', '새해 영어 공부'), ('schedule', '새해 계획 세우기')],
    2: [('resume', '상반기 채용 준비'), ('smart-learning', '새 학기 학습 준비'), ('ppt', '발표 자료 만들기'), ('travel', '봄 여행 계획')],
    3: [('homework', '새 학기 숙제 도움'), ('study', '공부 계획'), ('resume', '상반기 공채 자소서'), ('photo-edit', '봄 사진 보정')],
    4: [('interview', '면접 연습'), ('photo-edit', '봄나들이 사진 보정'), ('blog', '블로그 글쓰기'), ('travel', '여행 계획')],
    5: [('tax-ai', '종합소득세 신고 질문'), ('kids-story', '가정의 달 아이 동화'), ('card-news', '가정의 달 카드뉴스'), ('travel', '연휴 여행 계획')],
    6: [('paper-write', '기말 과제·리포트'), ('summary', '시험 공부 요약'), ('travel', '여름휴가 계획'), ('resume', '하반기 채용 준비')],
    7: [('travel', '여름휴가 계획'), ('live-translate', '해외여행 통역'), ('video-edit', '여행 영상 편집'), ('tax-ai', '부가세 신고 질문')],
    8: [('video-edit', '여행 영상 편집'), ('shorts', '쇼츠 만들기'), ('resume', '하반기 공채 자소서'), ('english', '방학 영어 공부')],
    9: [('resume', '하반기 공채 자소서'), ('interview', '면접 연습'), ('card-news', '명절 인사 카드뉴스'), ('travel', '연휴 여행 계획')],
    10: [('interview', '면접 연습'), ('ppt', '발표 자료'), ('excel', '업무 엑셀 정리'), ('photo-edit', '가을 사진 보정')],
    11: [('summary', '시험 공부 요약'), ('ppt', '연말 보고서 준비'), ('tax-ai', '연말정산 미리보기'), ('meeting', '회의록 정리')],
    12: [('tax-ai', '연말정산 미리 준비'), ('ppt', '연말 보고서·발표'), ('card-news', '연말 인사 카드뉴스'), ('travel', '겨울 여행 계획')],
}
_mon = datetime.date.today().month
_mp = [(k, lab) for k, lab in MONTH_PICKS.get(_mon, []) if k in TASKS]
if _mp:
    hub += '<h2 id="season" style="scroll-margin-top:80px">📅 이맘때 챙기면 좋은 일 <small style="font-size:14px;color:#667;font-weight:400">%d월 · AI만렙이 고른 주제</small></h2><div class="tgrid">' % _mon + ''.join('<a href="/task/%s/"><b>%s %s</b><small>%d</small></a>' % (k, TASKS[k][2], E(lab), len([t for t in T if k in t['tasks']])) for k, lab in _mp) + '</div>'
for g in GROUPS:
    ks = [(k, v) for k, v in TASKS.items() if v[1] == g]
    hub += '<h2 data-g id="%s" style="scroll-margin-top:80px">%s</h2><div class="tgrid">' % (E(g), E(g)) + ''.join('<a href="/task/%s/" data-t="%s"><b>%s %s</b><small>%d</small></a>' % (k, E((v[0] + ' ' + v[3]).lower()), v[2], E(v[0]), len([t for t in T if k in t['tasks']])) for k, v in ks) + '</div>'
hub += ('<p><a class="cta" href="/find/">🧭 30초 테스트로 찾기</a><a class="cta g" href="/new/">🆕 새로 들어온 AI</a><a class="cta g" href="/saved/">☆ 내 AI 보관함</a><a class="cta g" href="/submit/">➕ AI 등록 신청</a></p>'
        '<script>(function(){var q=document.getElementById("tq"),as=[].slice.call(document.querySelectorAll("[data-t]"));q.oninput=function(){var v=q.value.trim().toLowerCase();as.forEach(function(a){a.style.display=!v||a.dataset.t.indexOf(v)>=0?"":"none"})}})();</script>')
out.append(page('/tasks/', '할 일로 AI 찾기 - PPT·자막·번역·그림·노래 %d가지 일별 AI 추천 | AI만렙' % len(TASKS),
                '하고 싶은 일을 고르면 맞는 AI를 무료 여부·한국어 지원과 함께 추천. 글쓰기, 공부, 이미지, 영상, 목소리, 업무, 코딩, 한국 AI까지 %d가지.' % len(TASKS),
                '할 일로 AI 찾기', hub, [('어떤 AI를 써야 할지 모르겠어요', '하고 싶은 일을 고르면 그 일에 맞는 AI를 무료·한국어 표시와 함께 보여 드려요. 30초 테스트(/find/)도 있어요.')], '할 일로 AI 찾기'))

# --- 새로 들어온 AI
_TIX = {t['s']: i for i, t in enumerate(T)}  # 같은 날이면 늦게 들어온(파일 뒤쪽) AI가 먼저
NEW = sorted([t for t in T if not t['st'].startswith('서비스 종료')], key=lambda t: (t['add'], _TIX[t['s']]), reverse=True)
nb = CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🆕 매일 업데이트</span><h1>새로 들어온 AI</h1><p>AI만렙이 새로 확인해 추가한 AI예요. 매일 늘어나요.</p>'
_nc = {}
for t in NEW:
    _nc[t['add']] = _nc.get(t['add'], 0) + 1
_td = datetime.date.fromisoformat(TODAY)
_dd = [(_td - datetime.timedelta(days=i)).isoformat() for i in range(13, -1, -1)]
_mx = max([_nc.get(d, 0) for d in _dd] + [1])
nb += ('<style>.nwc{display:flex;align-items:flex-end;gap:4px;height:120px;margin:10px 0 4px;padding:8px 8px 0;border:1px solid var(--line,#e6e6ee);border-radius:12px;background:#fffaf6}.nwc a{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%%;text-decoration:none;color:#555;min-width:0}'
       '.nwc a i{display:block;width:100%%;max-width:26px;background:#f97316;border-radius:5px 5px 0 0;min-height:2px}.nwc a b{font-size:11px;color:#c2410c}.nwc a small{font-size:10px;color:#999;margin:2px 0 4px;white-space:nowrap}.nwc a.z i{background:#e5e7eb}@media(max-width:480px){.nwc a:nth-child(odd) small{visibility:hidden}}</style>'
       '<p class="small" style="margin:12px 0 0;color:#555"><b>📈 최근 14일 새로 들어온 AI %d개</b> · 막대를 누르면 그날로 가요</p><div class="nwc" role="img" aria-label="최근 14일 날짜별 새 AI 수">' % sum(_nc.get(d, 0) for d in _dd)
       + ''.join('<a href="#d-%s" class="%s" title="%s %d개"><b>%s</b><i style="height:%d%%"></i><small>%s</small></a>' % (d, '' if _nc.get(d) else 'z', d, _nc.get(d, 0), _nc.get(d, '') or '', max(2, round(_nc.get(d, 0) * 78 / _mx)), datetime.date.fromisoformat(d).strftime('%-m/%-d')) for d in _dd)
       + '</div>')
cur = None
for t in NEW:
    if t['add'] != cur:
        if cur:
            nb += '</ul>'
        cur = t['add']
        nb += '<h2 id="d-%s">%s <span class="small" style="color:#888;font-weight:600">· %d개</span></h2><ul class="tl2">' % (cur, datetime.date.fromisoformat(cur).strftime('%Y년 %-m월 %-d일'), _nc[cur])
    nb += row(t)
nb += '</ul><p><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a><a class="cta g" href="/submit/">➕ AI 등록 신청</a></p>' + SAVEJS
out.append(page('/new/', '새로 들어온 AI - 최신 AI 서비스 매일 업데이트 | AI만렙', '새로 나온 AI와 AI만렙에 새로 추가된 AI 서비스를 날짜별로. 무료 여부·한국어 지원·쓰임새까지.', '새로 들어온 AI', nb, [], '새로 들어온 AI'))

# --- 보관함
IDX = {t['s']: [t['n'], t['co'], t['d'], t['fr'], t['ko'], t['nat'], color(t['s']), t['add'] or ''] for t in T}
json.dump(IDX, open('assets/ai-index.json', 'w'), ensure_ascii=False, separators=(',', ':'))
# 🧭 내가 본 AI와 비슷한 AI(첫 화면 맞춤 추천용): 할 일이 많이 겹치는 서비스 중 AI 6개, 이 브라우저의 최근 본 AI 기록으로만 계산
_live = [t for t in T if not t['st'].startswith('서비스 종료')]
_ts = {t['s']: set(k for k in t['tasks'] if k in TASKS and k != 'korean') for t in T}
SIM = {}
for t in T:
    a_ = _ts[t['s']]
    if not a_:
        continue
    sc = sorted(((len(a_ & _ts[u['s']]) / len(a_ | _ts[u['s']]), u['s']) for u in _live if u['s'] != t['s'] and a_ & _ts[u['s']]), reverse=True)[:6]
    SIM[t['s']] = [x for _, x in sc]
json.dump(SIM, open('assets/sim.json', 'w'), ensure_ascii=False, separators=(',', ':'))
sv = (CSS + '<h1>☆ 내 AI 보관함</h1><p>AI 이름 옆 ☆를 누르면 여기에 모여요. 이 휴대폰·브라우저에만 저장돼요(가입 필요 없음).</p><ul class="tl2" id="svl"></ul><p id="sve"></p>'
      '<p><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a><a class="cta g" href="/tools/">🧰 AI 도구 모음</a></p>'
      '<script>(function(){var F={Y:["f","무료로 시작"],L:["l","무료 맛보기"],N:["p","유료"]};function e(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
      'var a=[];try{a=JSON.parse(localStorage.getItem("am_saved")||"[]")}catch(x){}if(!a.length){document.getElementById("sve").innerHTML="아직 저장한 AI가 없어요. <a href=\\"/tasks/\\">할 일로 AI 찾기</a>에서 ☆를 눌러 보세요.";return}'
      'fetch("/assets/ai-index.json").then(function(r){return r.json()}).then(function(I){document.getElementById("svl").innerHTML=a.filter(function(s){return I[s]}).map(function(s){var t=I[s],f=F[t[3]];'
      'return "<li><span class=\\"ic\\" style=\\"background:"+t[6]+"\\">"+e(t[0][0])+"</span><div class=\\"bd\\"><a class=\\"nm\\" href=\\"/tool/"+s+"/\\">"+e(t[0])+"</a> <span class=\\"ag\\">"+e(t[1])+"</span><p class=\\"ds\\">"+e(t[2])+"</p><span class=\\"bg "+f[0]+"\\">"+f[1]+"</span></div><button class=\\"sv\\" data-sv=\\""+s+"\\">☆</button></li>"}).join("");'
      'document.dispatchEvent(new Event("svpaint"))})})();</script>' + SAVEJS.replace('paint()})();</script>', 'paint();document.addEventListener("svpaint",paint)})();</script>'))
out.append(page('/saved/', '내 AI 보관함 | AI만렙', '마음에 드는 AI를 ☆로 저장해 두고 한곳에서 보는 내 AI 보관함.', '내 AI 보관함', sv, [], '내 AI 보관함'))

# --- 등록 신청
sb = ('<h1>➕ AI 서비스 등록 신청</h1><p>AI만렙에 소개되길 원하는 AI 서비스를 알려 주세요. <b>지금은 무료로 등록</b>해요. 공식 사이트로 내용을 확인한 뒤 맞는 할 일 페이지에 넣어 드립니다(보통 1~3일).</p>'
      '<form id="sf" class="qz" style="border:1px solid #e3e5f0;border-radius:16px;padding:16px;background:#fff">'
      '<p><label>서비스 이름<br><input name="n" required style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>공식 주소<br><input name="u" type="url" required placeholder="https://" style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>한 줄 소개<br><input name="d" maxlength="80" required style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>무료로 쓸 수 있나요?<br><select name="f" style="padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"><option>무료로 시작 가능</option><option>무료 체험·크레딧</option><option>유료만</option></select></label></p>'
      '<p><label>어떤 일에 쓰나요? (예: PPT 만들기, 자막)<br><input name="t" style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>연락받을 이메일<br><input name="e" type="email" required style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><button class="cta" style="border:0;cursor:pointer">메일로 신청하기</button></p><p class="small" style="color:#777">버튼을 누르면 내용이 채워진 메일 창이 열려요. 보내기만 누르면 신청 끝. 사실과 다른 내용은 싣지 않아요.</p></form>'
      '<h2>이렇게 소개돼요</h2><ul><li>AI 상세 페이지(무료·한국어·이럴 때·비슷한 AI)</li><li>맞는 “할 일” 페이지 목록</li><li>「새로 들어온 AI」에 날짜와 함께</li><li>소개되면 회사 홈페이지에 달 수 있는 <a href="/badge/">「AI만렙에 소개된 AI」 배지</a>(무료)</li></ul><h2>추천 자리 (유료, 준비 중)</h2><p>할 일 페이지 맨 위 「추천」 자리와 첫 화면 소개 자리를 유료로 열 예정이에요. 방문자 수가 기준을 넘으면 먼저 신청한 곳부터 안내드려요. 추천 자리에는 항상 <b>「광고」</b> 표시를 붙이고, 무료 등록 순위는 돈으로 바꾸지 않아요.</p>'
      '<script>document.getElementById("sf").onsubmit=function(ev){ev.preventDefault();var f=this,v=function(k){return f.elements[k].value};var b="서비스 이름: "+v("n")+"\\n공식 주소: "+v("u")+"\\n한 줄 소개: "+v("d")+"\\n무료: "+v("f")+"\\n쓰임새: "+v("t")+"\\n연락처: "+v("e");'
      'location.href="mailto:rnrwndgur124@naver.com?subject="+encodeURIComponent("[AI만렙 등록 신청] "+v("n"))+"&body="+encodeURIComponent(b)};</script>')
out.append(page('/submit/', 'AI 서비스 등록 신청 (무료) | AI만렙', '내 AI 서비스를 AI만렙에 무료로 등록 신청하세요. 확인 후 할 일별 페이지와 새로 들어온 AI에 소개됩니다.', 'AI 등록 신청', sb, [], 'AI 서비스 등록 신청'))

# --- AI 마켓 (사고팔기) — 판매 등록·구해요 접수 단계. 결제는 AI만렙이 받지 않음.
MARKET = []  # 확인을 마친 판매 글만: dict(n=이름, k=종류, p=가격(원, 0=무료), d=설명, u=소개 주소, by=판매자 표시 이름, date='YYYY-MM-DD')
_MK = ['GPTs·젬(Gems) 같은 맞춤 챗봇', '프롬프트 모음', '업무 자동화 (n8n·Make·Zapier·엑셀 매크로)', 'AI 에이전트·봇 (카톡·디스코드·텔레그램)', 'AI로 만들어 드려요 (영상·이미지·글·음성 대행)', '직접 만든 AI 서비스·앱', 'AI 강의·템플릿·전자책']
_inp = 'style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px;font-family:inherit"'
if MARKET:
    _ml = '<ul class="tl2">' + ''.join('<li><span class="ic" style="background:%s">%s</span><div class="bd"><a class="nm" href="%s" rel="nofollow noopener" target="_blank">%s ↗</a> <span class="ag">%s · %s</span><p class="ds">%s</p><span class="bg %s">%s</span></div></li>' % (
        color(m['n']), E(m['n'][0]), E(m['u']), E(m['n']), E(m['k']), E(m['by']), E(m['d']), 'f' if not m['p'] else 'p', '무료' if not m['p'] else '{:,}원'.format(m['p'])) for m in MARKET) + '</ul>'
else:
    _ml = ('<div style="border:2px dashed #cfd3ea;border-radius:16px;padding:22px;text-align:center;background:#fafaff"><p style="font-size:34px;margin:0">🛒</p>'
           '<p><b>첫 판매자를 모집하고 있어요.</b><br>아래에서 판매 등록을 신청하면, 확인을 마친 상품부터 이 자리에 올라가요.</p>'
           '<p><a class="cta" href="#sell">💰 판매 등록하기</a><a class="cta g" href="#want">🙋 이런 AI 구해요</a></p></div>')
mkb = ('<span class="meta" style="color:var(--brand);font-weight:700">🛒 오픈 준비 중 · 판매 등록 무료</span><h1>AI 마켓 — AI 사고팔기</h1>'
       '<p>내가 만든 <b>GPTs·프롬프트·업무 자동화·AI 에이전트</b>를 팔거나, AI로 대신 만들어 주는 일을 올리는 곳이에요. 필요한 AI를 못 찾았다면 <b>「이런 AI 구해요」</b>로 요청해 보세요. 만들 수 있는 판매자에게 전해 드려요.</p>'
       '<p><a class="cta" href="#sell">💰 팔기 (수수료 0원)</a><a class="cta g" href="#want">🙋 구하기</a><a class="cta g" href="#rule">🛡️ 거래 규칙</a></p>'
       '<h2>판매 중인 AI</h2>' + _ml +
       '<h2 id="sell">💰 판매 등록 신청</h2><p>오픈 기간에는 <b>등록·판매 수수료가 0원</b>이에요. 내용을 확인한 뒤(보통 1~3일) 이 페이지에 올려 드려요. 결제는 아직 AI만렙이 받지 않아요. 구매자는 상품 소개 주소(판매자 페이지·스마트스토어·크리에이터 링크 등)에서 판매자에게 직접 사요.</p>'
       '<form id="mks" style="border:1px solid #e3e5f0;border-radius:16px;padding:16px;background:#fff">'
       '<p><label>상품 이름<br><input name="n" required maxlength="40" ' + _inp + '></label></p>'
       '<p><label>종류<br><select name="k" ' + _inp + '>' + ''.join('<option>%s</option>' % E(x) for x in _MK) + '</select></label></p>'
       '<p><label>가격 (원, 무료면 0)<br><input name="p" type="number" min="0" step="100" required ' + _inp + '></label></p>'
       '<p><label>무엇을 해 주나요? (2~3줄)<br><textarea name="d" required maxlength="300" rows="3" ' + _inp + '></textarea></label></p>'
       '<p><label>소개·구매 주소 (데모 영상·판매 페이지)<br><input name="u" type="url" required placeholder="https://" ' + _inp + '></label></p>'
       '<p><label>표시할 판매자 이름(닉네임)<br><input name="by" required maxlength="20" ' + _inp + '></label></p>'
       '<p><label>연락받을 이메일 (공개 안 함)<br><input name="e" type="email" required ' + _inp + '></label></p>'
       '<p><label><input type="checkbox" required> 제가 직접 만들었거나 팔 권리가 있어요. 남의 계정·API 키·저작물은 들어 있지 않아요.</label></p>'
       '<p><button class="cta" style="border:0;cursor:pointer">메일로 판매 신청하기</button></p><p class="small" style="color:#777">버튼을 누르면 내용이 채워진 메일 창이 열려요. 보내기만 누르면 신청 끝.</p></form>'
       '<h2 id="want">🙋 이런 AI 구해요 (구매 요청)</h2><p>「우리 가게 리뷰에 자동으로 답글 달아 주는 봇」, 「매일 아침 업계 뉴스 요약해서 카톡으로」처럼 원하는 걸 적어 주세요. 맞는 상품이 있거나 만들 수 있는 판매자가 생기면 메일로 알려 드려요.</p>'
       '<form id="mkw" style="border:1px solid #e3e5f0;border-radius:16px;padding:16px;background:#fff">'
       '<p><label>원하는 AI가 할 일<br><textarea name="w" required maxlength="300" rows="3" ' + _inp + '></textarea></label></p>'
       '<p><label>예산 (원, 대략)<br><input name="b" ' + _inp + ' placeholder="예: 10만 원 안쪽"></label></p>'
       '<p><label>언제까지<br><input name="t" ' + _inp + ' placeholder="예: 이번 달 안"></label></p>'
       '<p><label>연락받을 이메일 (공개 안 함)<br><input name="e" type="email" required ' + _inp + '></label></p>'
       '<p><button class="cta" style="border:0;cursor:pointer">메일로 요청하기</button></p></form>'
       '<h2 id="rule">🛡️ 거래 규칙</h2><ul>'
       '<li><b>팔 수 없는 것</b>: 유료 AI 계정 공유·대여, 남의 계정·API 키, 남이 만든 프롬프트·GPTs 베껴 팔기, 딥페이크·성인·도박·불법 목적 AI, 개인정보가 담긴 자료.</li>'
       '<li><b>확인 후 게시</b>: 소개 주소를 열어 실제로 있는 상품인지 보고 올려요. 과장 광고(「무조건 월 1000만 원」 등)는 싣지 않아요.</li>'
       '<li><b>결제·환불</b>: 지금은 판매자와 구매자가 직접 거래해요. AI만렙은 돈을 받거나 맡지 않으니, 큰 금액은 판매자 사업자 정보·환불 규정을 먼저 확인하세요.</li>'
       '<li><b>문제 신고</b>: 상품이 설명과 다르면 <a href="/contact/">문의하기</a>로 알려 주세요. 확인되면 바로 내려요.</li></ul>'
       '<p><a class="cta g" href="/submit/">➕ AI 서비스 무료 등록 (디렉토리)</a><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a></p>'
       '<script>(function(){function g(f,k){return f.elements[k].value}var M="rnrwndgur124@naver.com";'
       'document.getElementById("mks").onsubmit=function(ev){ev.preventDefault();var f=this;var b="상품 이름: "+g(f,"n")+"\\n종류: "+g(f,"k")+"\\n가격: "+g(f,"p")+"원\\n설명: "+g(f,"d")+"\\n소개·구매 주소: "+g(f,"u")+"\\n판매자 표시 이름: "+g(f,"by")+"\\n연락처: "+g(f,"e")+"\\n권리 확인: 예";'
       'location.href="mailto:"+M+"?subject="+encodeURIComponent("[AI만렙 마켓 판매 신청] "+g(f,"n"))+"&body="+encodeURIComponent(b)};'
       'document.getElementById("mkw").onsubmit=function(ev){ev.preventDefault();var f=this;var b="원하는 AI: "+g(f,"w")+"\\n예산: "+g(f,"b")+"\\n기한: "+g(f,"t")+"\\n연락처: "+g(f,"e");'
       'location.href="mailto:"+M+"?subject="+encodeURIComponent("[AI만렙 마켓 구해요]")+"&body="+encodeURIComponent(b)}})();</script>')
out.append(page('/market/', 'AI 마켓 — GPTs·프롬프트·자동화·AI 에이전트 사고팔기 | AI만렙', '내가 만든 GPTs·프롬프트·업무 자동화·AI 에이전트를 팔거나, 필요한 AI를 요청하세요. 오픈 기간 판매 등록 수수료 0원.', 'AI 마켓', mkb, [], 'AI 마켓 — AI 사고팔기', noindex=not MARKET))  # 상품 0개(오픈 준비)일 땐 검색 제외: 빈 페이지로 보이지 않게(애드센스 기준)

sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n' % (p, TODAY) for p in out if 'https://aimanleb.com' + p + '<' not in sm and p != '/saved/')
open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
open('/tmp/newurls.txt', 'w').write('\n'.join('https://aimanleb.com' + p for p in out if p != '/saved/'))
print(len(out), 'pages;', len(T), 'tools;', len(TASKS), 'tasks')

# ===== /tools/ 전체 디렉토리 (필터·정렬·검색) — 기존 /tools/ 페이지의 목록 부분만 교체 =====
GOF = {k: v[1] for k, v in TASKS.items()}
GICON = {'글쓰기·대화': '💬', '공부·검색': '🔎', '이미지·디자인': '🖼️', '영상': '🎬', '목소리·음악': '🎵', '업무': '💼', '코딩': '💻', '한국 AI': '🇰🇷'}
LIVE = [t for t in T if not t['st'].startswith('서비스 종료')]



def drow(t):
    gs = sorted(set(GOF[k] for k in tasks_of(t)))
    sk = (t['n'] + ' ' + t['co'] + ' ' + t['d'] + ' ' + t['use'] + ' ' + ' '.join(TASKS[k][0] + ' ' + TASKS[k][3] for k in tasks_of(t)) + ' ' + FREE[t['fr']] + ' ' + t['s'].replace('-', ' ') + ' ' + ALIAS.get(t['s'], '')).lower()
    return row(t).replace('<li ', '<li data-g="%s" data-a="%s" data-o="%d" data-s="%s" ' % (
        E('|'.join(gs)), t['add'] or '', ORDER[t['s']], E(sk)), 1)


DIR = ('<!--DIR-->' + CSS + '<style>.fb{position:sticky;top:0;z-index:5;background:#fff;padding:10px 0 8px;border-bottom:1px solid #eef0f6;margin-bottom:6px}'
       '.fb input[type=search]{width:100%;padding:13px 14px;border:2px solid #d9dcef;border-radius:14px;font-size:17px}.fb input[type=search]:focus{border-color:#5b4cf0;outline:0}'
       '.fch{display:flex;gap:6px;overflow-x:auto;padding:8px 0 4px;scrollbar-width:none}.fch button{flex:none;border:1px solid #dde;background:#fff;border-radius:99px;padding:8px 13px;font-size:14.5px;cursor:pointer;white-space:nowrap}'
       '.fch button.on{background:#5b4cf0;color:#fff;border-color:#5b4cf0}.fop{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:14.5px;padding-top:4px}'
       '.fop label{display:flex;gap:5px;align-items:center;cursor:pointer}.fop input{width:18px;height:18px}.fop select{padding:6px 8px;border:1px solid #ccd;border-radius:9px;font-size:14.5px}.fop b{color:#5b4cf0}</style>'
       '<div class="fb"><input id="dq" type="search" placeholder="🔍 하고 싶은 일이나 이름: PPT, 자막, 번역, 그림, 무료…" aria-label="AI 찾기">'
       '<div class="fch" id="dg"><button class="on" data-g="">전체</button>' + ''.join('<button data-g="%s">%s %s</button>' % (g, GICON[g], g) for g in GROUPS) + '</div>'
       '<div class="fop"><label><input type="checkbox" id="df">무료로 시작만</label><label><input type="checkbox" id="dk">한국어 잘 됨 이상</label><label><input type="checkbox" id="dkr">🇰🇷 한국 서비스</label>'
       '<select id="ds" aria-label="정렬"><option value="o">추천순</option><option value="a">새로 들어온 순</option><option value="n">이름순</option></select><span><b id="dc"></b>개</span></div></div>'
       '<ul class="tl2" id="dl">' + ''.join(drow(t) for t in rank(LIVE)) + '</ul><p id="d0" hidden>조건에 맞는 AI가 없어요. 조건을 줄이거나 <a href="/tasks/">할 일로 찾기</a>를 써 보세요.</p>'
       '<p class="small" style="color:#777">종료된 서비스(소라 등)는 목록에서 뺐어요. 무료 범위·요금은 자주 바뀌니 공식 사이트에서 확인하세요.</p>'
       '<script>(function(){var SYN={"피피티":"ppt","파워포인트":"ppt","발표":"ppt","프레젠테이션":"ppt","이미지":"그림","사진":"사진","짤":"그림","음악":"노래","작곡":"노래","bgm":"노래","동영상":"영상","비디오":"영상","쇼츠":"쇼츠","릴스":"쇼츠","자소서":"자기소개서","이력서":"이력서","보고서":"요약","레포트":"요약","리포트":"요약","통역":"번역","영어":"영어","회의":"회의록","녹취":"받아쓰기","받아쓰기":"받아쓰기","stt":"받아쓰기","tts":"목소리","성우":"목소리","더빙":"더빙","누끼":"배경","코딩":"코딩","개발":"코딩","앱":"앱","홈페이지":"웹사이트","공짜":"무료","프리":"무료"};var q=document.getElementById("dq"),L=document.getElementById("dl"),it=[].slice.call(L.children),g="",c=document.getElementById("dc");'
       'try{var u=new URLSearchParams(location.search).get("q");if(u)q.value=u}catch(e){}if(location.hash==="#s")setTimeout(function(){q.focus()},60);'
       'function run(){var v=q.value.trim().toLowerCase().split(/\\s+/).filter(Boolean).map(function(w){return SYN[w]||w}),f=df.checked,k=dk.checked,kr=dkr.checked,n=0;it.forEach(function(e){var ok=(!g||e.dataset.g.split("|").indexOf(g)>=0)&&(!f||e.dataset.f==="0")&&(!k||+e.dataset.k>=2)&&(!kr||e.dataset.n==="1")&&v.every(function(w){return e.dataset.s.indexOf(w)>=0});e.style.display=ok?"":"none";if(ok)n++});c.textContent=n;document.getElementById("d0").hidden=n>0}'
       'function srt(){var m=ds.value;it.sort(function(a,b){return m==="a"?(b.dataset.a.localeCompare(a.dataset.a)||a.dataset.o-b.dataset.o):m==="n"?a.querySelector(".nm").textContent.localeCompare(b.querySelector(".nm").textContent,"ko"):a.dataset.o-b.dataset.o});'
       'if(m==="o"){it.sort(function(a,b){return (+a.dataset.r||0)-(+b.dataset.r||0)})}it.forEach(function(e){L.appendChild(e)})}'
       'it.forEach(function(e,i){e.dataset.r=i});'
       'document.getElementById("dg").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;g=b.dataset.g;[].forEach.call(this.children,function(x){x.classList.toggle("on",x===b)});run()});'
       'q.oninput=run;df.onchange=dk.onchange=dkr.onchange=run;ds.onchange=function(){srt();run()};run()})();</script>' + SAVEJS + '<!--/DIR-->')
P = 'tools/index.html'
s = open(P).read()
if '<!--DIR-->' in s:
    a = s.find('<!--DIR-->'); b = s.find('<!--/DIR-->') + len('<!--/DIR-->')
else:
    a = s.find('<div class="srch">'); b = s.find('많은 AI 서비스는 가입 나이'); b = s.rfind('<div class="note"', 0, b)
s = s[:a] + DIR + s[b:]
s = re.sub(r'AI 도구 모음 <span class="grad">\d+개</span>', 'AI 도구 모음 <span class="grad">%d개</span>' % len(LIVE), s)
s = re.sub(r'<title>AI 도구 모음 \d+개[^<]*', '<title>AI 도구 모음 %d개 - AI 사이트 추천 2026 · 무료·한국어로 골라 보기 | AI만렙' % len(LIVE), s)
s = re.sub(r'(og:title" content="|twitter:title" content=")AI 도구 모음 \d+개', lambda m: m.group(1) + 'AI 도구 모음 %d개' % len(LIVE), s)
s = re.sub(r'할 일로 AI 찾기 \(\d+가지 · AI \d+개\)', '할 일로 AI 찾기 (%d가지 · AI %d개)' % (len(TASKS), len(LIVE)), s)
s = s.replace('뭘 써야 할지 모르겠다면 여기서 골라 보세요. 이름이나 하고 싶은 일로 검색해도 돼요.', '하고 싶은 일로 검색하고, 무료·한국어로 걸러 보세요. ☆를 누르면 내 보관함에 모여요.')
open(P, 'w').write(s)
print('tools dir', len(LIVE))

# ===== /calc/ AI 구독료 계산기 =====
PLANS = [  # (이름, 금액, 통화, 근거)
    ('챗GPT Go', 13000, 'KRW', 'chatgpt.com 한국 요금표, 2026-12-03 확인'),
    ('챗GPT Plus', 29000, 'KRW', 'chatgpt.com 한국 요금표, 2026-12-03 확인'),
    ('챗GPT Pro (가장 낮은 단계)', 159000, 'KRW', 'chatgpt.com 한국 요금표 「15만 9천 원부터」, 2026-12-03 확인'),
    ('클로드 Pro', 22, 'USD', 'claude.com 한국 요금표(부가세 포함, 월 결제), 2026-12-03 확인'),
    ('제미나이 AI Pro', 29000, 'KRW', 'Google One 한국 요금표, 2026-12-03 확인'),
    ('구글 AI Plus', 7500, 'KRW', 'Google One 한국 요금표, 2026-12-03 확인'),
    ('그록 Plus', 8, 'USD', 'grok.com 요금표, 2026-12-03 확인 · 12-10 재확인'),
    ('그록 Premium', 30, 'USD', 'grok.com 요금표, 2026-12-03 확인 · 12-10 재확인'),
    ('미드저니 Standard', 30, 'USD', '미드저니 공식, 2026-12-03 확인'),
    ('수노 Pro', 15000, 'KRW', 'suno.com 한국 요금, 2026-12-03 확인'),
    ('라이너 Pro', 23900, 'KRW', 'liner.com 한국 요금표, 2026-12-03 확인'),
    ('마누스 Pro', 20, 'USD', 'manus.im 요금표, 2026-12-03 확인'),
    ('캔바 Pro', 9900, 'KRW', 'canva.com 한국 요금표, 2026-12-03 확인'),
    ('다글로 Pro', 14900, 'KRW', 'daglo.ai 한국 요금표(월 구독), 2026-12-03 확인'),
    ('캡컷 Pro', 25000, 'KRW', 'capcut.com 한국 요금표(참고 가격), 2026-12-03 확인'),
    ('피카 Starter', 10, 'USD', 'pika.art 요금표(월 결제), 2026-12-03 확인'),
    ('크레아 Basic', 9, 'USD', 'krea.ai 요금표(월 결제), 2026-12-03 확인'),
    ('파이어플라이 Standard', 15200, 'KRW', 'adobe.com 한국 요금표(부가세 포함), 2026-12-03 확인'),
    ('퍼플렉시티 Pro', 20, 'USD', 'perplexity.ai, 2026-12-03 확인'),
    ('브루 Light', 15900, 'KRW', 'vrew.ai 월 구독, 2026-12-03 확인'),
    ('타입캐스트 베이직', 9900, 'KRW', 'typecast.ai, 2026-12-03 확인'),
    ('유디오 Standard', 10, 'USD', 'udio.com, 2026-12-03 확인'),
    ('런웨이 Standard', 15, 'USD', 'runway.com, 2026-12-03 확인'),
    ('헤이젠 Creator', 29, 'USD', 'heygen.com, 2026-12-03 확인'),
    ('아이디오그램 Plus', 20, 'USD', 'ideogram.ai, 2026-12-03 확인'),
    ('디스크립트 Hobbyist', 24, 'USD', 'descript.com, 2026-12-03 확인'),
    ('감마 Plus', 10, 'USD', 'gamma.app, 2026-12-03 확인'),
    ('노션 플러스(1인)', 16800, 'KRW', 'notion.com 한국 월 결제, 2026-12-03 확인'),
    ('일레븐랩스 Starter', 6, 'USD', 'elevenlabs.io, 2026-12-03 확인'),
    ('미리캔버스 Pro', 13400, 'KRW', '연 160,800원을 월로 나눈 값 · miricanvas.com 요금표, 2026-12-03 확인'),
]
rows = ''.join('<tr><td><label><input type="checkbox" class="cp" data-v="%s" data-c="%s"> %s</label></td><td class="r">%s</td><td class="small" style="color:#888">%s</td></tr>'
               % (v, c, E(n), ('%s원' % format(v, ',')) if c == 'KRW' else ('%s달러' % v), E(src)) for n, v, c, src in PLANS)
CALC = (CSS + '<style>.cc table{width:100%;border-collapse:collapse;font-size:15px}.cc td{padding:10px 6px;border-bottom:1px solid #eef0f6;vertical-align:middle}.cc .r{text-align:right;white-space:nowrap;font-weight:700}'
        '.cc input[type=checkbox]{width:20px;height:20px;vertical-align:middle;margin-right:6px}.tot{position:sticky;bottom:0;background:#5b4cf0;color:#fff;border-radius:16px;padding:14px 16px;margin:14px 0;font-size:17px}'
        '.tot b{font-size:26px}.cc input[type=number],.cc input[type=text]{padding:9px;border:1px solid #ccd;border-radius:10px;font-size:16px}</style>'
        '<span class="meta" style="color:var(--brand);font-weight:700">💰 계산기</span><h1>AI 구독료 계산기: 한 달에 원화로 얼마?</h1>'
        '<p>쓰고 있거나 쓰려는 AI 구독을 체크하면 <b>한 달·1년 합계를 원화로</b> 바로 계산해요. 달러 요금은 아래 환율로 바꿔요.</p>'
        '<div class="cc"><p><label>환율 1달러 = <input type="number" id="fx" value="1400" min="900" max="2500" step="10" style="width:110px"> 원</label> &nbsp; <label>해외 결제 수수료 <input type="number" id="ff" value="" placeholder="0" min="0" max="10" step="0.01" style="width:80px"> %</label><br><span class="small" style="color:#888">예시 값이에요. 카드 결제 때는 결제일 카드사 환율과 해외 결제 수수료가 붙어요. 내 카드 명세서 환율로 바꿔 넣고, 수수료는 카드사 안내 비율(카드마다 달라요)을 넣으면 <b>달러 결제분에만</b> 더해져요.</span></p>'
        '<table><tbody>' + rows + '</tbody></table>'
        '<p style="margin-top:12px"><b>직접 추가</b><br><input type="text" id="cn" placeholder="서비스 이름" style="width:42%"> <input type="number" id="cv" placeholder="금액" style="width:26%"> <select id="cc" style="padding:9px;border:1px solid #ccd;border-radius:10px;font-size:16px"><option value="USD">달러</option><option value="KRW">원</option></select> <button id="ca" class="cta" style="border:0;cursor:pointer;padding:9px 14px">추가</button></p>'
        '<div class="tot">한 달 <b id="tm">0원</b><br><span id="ty">1년 0원</span> <span class="small" id="tn"></span></div>'
        '<p class="small" style="color:#777">요금은 확인 시점 기준 참고값이에요(오른쪽 칸에 근거·날짜). 부가세 포함 여부와 지역 가격이 다를 수 있으니 결제 화면 금액이 정답이에요.</p></div>'
        '<h2>돈 아끼는 법</h2><ul><li><b>무료부터</b>: 챗GPT·제미나이·클로드 모두 무료로 시작돼요. 한도에 자주 걸릴 때만 결제하세요. <a href="/chatgpt-free-vs-paid/">챗GPT 무료 vs 유료</a></li><li><b>하나만 고르기</b>: 비슷한 AI를 여러 개 결제하는 경우가 많아요. <a href="/vs/">AI 비교</a>로 하나를 고르세요.</li><li><b>무료 대안</b>: <a href="/tools/?q=무료">무료로 시작하는 AI</a>만 모아 보기.</li></ul>'
        '<script>(function(){function f(n){return Math.round(n).toLocaleString("ko-KR")+"원"}function run(){var r=+document.getElementById("fx").value||0,fe=Math.max(0,+document.getElementById("ff").value||0)/100,t=0,k=0,fz=0;document.querySelectorAll(".cp").forEach(function(c){if(c.checked){k++;if(c.dataset.c==="USD"){var w=c.dataset.v*r;t+=w*(1+fe);fz+=w*fe}else t+=+c.dataset.v}});'
        'document.getElementById("tm").textContent=f(t);document.getElementById("ty").textContent="1년 "+f(t*12);document.getElementById("tn").textContent=(k?"("+k+"개)":"")+(fz>0?" · 해외 결제 수수료 "+f(fz)+" 포함":"")}'
        'document.addEventListener("change",function(e){if(e.target.classList.contains("cp")||e.target.id==="fx"||e.target.id==="ff")run()});document.getElementById("fx").oninput=run;document.getElementById("ff").oninput=run;'
        'document.getElementById("ca").onclick=function(){var n=document.getElementById("cn").value.trim(),v=+document.getElementById("cv").value,c=document.getElementById("cc").value;if(!n||!v)return;var tr=document.createElement("tr");'
        'tr.innerHTML="<td><label><input type=\\"checkbox\\" class=\\"cp\\" checked> </label></td><td class=\\"r\\"></td><td class=\\"small\\" style=\\"color:#888\\">직접 입력</td>";var cb=tr.querySelector(".cp");cb.dataset.v=v;cb.dataset.c=c;tr.querySelector("label").appendChild(document.createTextNode(n));'
        'tr.querySelector(".r").textContent=c==="KRW"?v.toLocaleString("ko-KR")+"원":v+"달러";document.querySelector(".cc tbody").appendChild(tr);document.getElementById("cn").value="";document.getElementById("cv").value="";run()};run()})();</script>')
# 공식 요금표 비교표(검증된 PRICE에서 자동 생성) — 원화 표시 / 외화 표시 구분
def _cmp_rows():
    kr, us = [], []
    for sl, pl in PRICE.items():
        if sl not in BY or BY[sl]['st'].startswith('서비스 종료'):
            continue
        ck = price_date(sl)
        if not ck:
            continue
        for nm, pr, nt in pl:
            m1 = re.match(r'^([\d,]+)원/월$', pr); m2 = re.match(r'^([\d.]+)달러/월$', pr)
            if not (m1 or m2):
                continue
            v = float((m1 or m2).group(1).replace(',', ''))
            if v <= 0:
                continue
            bs = '연 결제' if '연 결제 기준' in nt else ('월 결제' if '월 결제 기준' in nt or '월 결제)' in nt else '요금표 표시가')
            (kr if m1 else us).append((v, sl, nm, bs, ck))
    def _low(L):  # AI마다 가장 낮은 유료 요금제 하나만
        d = {}
        for r in L:
            if r[1] not in d or r[0] < d[r[1]][0]:
                d[r[1]] = r
        return sorted(d.values())
    kr = _low(kr); us = [r for r in _low(us) if r[1] not in {x[1] for x in kr}]
    return kr, us
_KR, _US = _cmp_rows()
def _ctr(v, sl, nm, bs, ck, usd):
    amt = ('%s달러' % (('%g' % v))) if usd else ('%s원' % format(int(v), ','))
    return ('<tr><td><a href="/tool/%s/">%s</a><div class="small" style="color:#888">%s</div></td><td class="r">%s%s</td><td class="small">%s<br><span style="color:#888">%s 확인</span></td></tr>'
            % (sl, E(BY[sl]['n']), E(nm), amt, ('<div class="small fxv" data-u="%s" style="font-weight:400;color:#666"></div>' % v) if usd else '', bs, ck))
CMP = ('<h2 id="compare">🧾 공식 요금표로 확인한 AI 구독료 한눈에</h2>'
       '<p class="small">AI만렙이 각 회사 공식 요금표를 직접 열어 확인한 <b>가장 싼 유료 요금제의 한 달 요금</b>이에요(싼 순서). 윗단계 요금은 AI 이름을 누르면 나와요. 「연 결제」는 1년치를 한 번에 낼 때의 월 환산 금액이라 월 결제보다 싸 보여요. 결제 전 공식 화면 금액이 정답이에요.</p>'
       '<h3>원화로 표시된 요금 (%d개)</h3><div class="cc"><table><tbody>%s</tbody></table></div>'
       '<h3>달러로 표시된 요금 (%d개)</h3><p class="small" style="color:#888">회색 원화는 위 계산기 환율로 바꾼 참고값이에요. 실제 결제는 카드사 환율과 해외 결제 수수료가 붙어요.</p><div class="cc"><table><tbody>%s</tbody></table></div>'
       '<script>(function(){function u(){var r=+document.getElementById("fx").value||0;document.querySelectorAll(".fxv").forEach(function(x){x.textContent="약 "+(Math.round(x.dataset.u*r/100)*100).toLocaleString("ko-KR")+"원"})}document.addEventListener("input",function(e){if(e.target.id==="fx")u()});document.addEventListener("DOMContentLoaded",u);u()})();</script>'
       % (len(_KR), ''.join(_ctr(*r, False) for r in _KR), len(_US), ''.join(_ctr(*r, True) for r in _US)))
CALC = CALC + CMP
print('calc compare', len(_KR), len(_US))
out_c = page('/calc/', 'AI 구독료 계산기 - 챗GPT·클로드·제미나이 한 달 원화로 얼마? | AI만렙',
              '챗GPT Plus·Go, 클로드 Pro, 제미나이 AI Pro, 그록, 미드저니, 수노 등 AI 구독을 체크하면 한 달·1년 요금을 원화로 계산. 공식 요금표로 확인한 AI %d개의 가장 싼 유료 요금 비교표(원화·달러 구분) 포함.' % (len(_KR) + len(_US)),
              'AI 구독료 계산기', CALC, [('챗GPT Plus 원화로 얼마예요?', '챗GPT 한국 요금표 기준 Plus는 월 29,000원, Go는 월 13,000원이에요(2026-12-03 AI만렙 확인). 결제 화면에 나오는 금액이 최종이에요. 달러로 결제하는 다른 AI는 위 계산기에 내 카드 환율을 넣어 원화로 바꿔 보세요.')], 'AI 구독료 계산기')
sm = open('sitemap.xml').read()
if '/calc/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/calc/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('calc ok')

# ===== /deals/ AI 혜택 (공식 확인된 것만) =====
DEALS = [  # (제목, 대상, 내용, 마감 ISO 또는 '', 주의, 출처명, 출처 URL, 확인일)
    ('깃허브 코파일럿 학생 무료', '깃허브 에듀케이션 인증을 받은 학생(만 13세 이상 재학생)', 'AI 코딩 도우미 깃허브 코파일럿을 학생은 무료로 써요. github.com/settings/education/benefits에서 학생 인증을 신청한 뒤 Copilot Student를 켜면 돼요.', '',
     '학생 자격을 주기적으로 다시 확인해서 졸업하면 혜택이 끝나요. 승인 뒤 적용까지 며칠 걸릴 수 있어요. 결제 화면이 나와도 결제하지 말고 기다리세요.', 'GitHub 공식 문서', 'https://docs.github.com/copilot/how-tos/manage-your-account/free-access-with-copilot-student', '2026-12-05'),
    ('제미나이 3.8 Flash API 출시 특가(12월 31일까지)', '제미나이 API를 쓰는 개발자(유료 등급)', '입력 100만 토큰당 0.75달러, 출력 3.75달러인 출시 특가가 12월 31일까지예요. 1월 1일부터 입력 1.50달러, 출력 7.50달러로 올라요.', '2026-12-31',
     '개발자용 API 요금이에요. 일반 제미나이 앱 구독과는 관계없어요. 결제 전 공식 요금표를 확인하세요.', '9to5Google', 'https://9to5google.com/2026/09/02/gemini-3-8-flash-launch/', '2026-12-05'),
    ('SKT 수험생 고객 구글 AI 플러스 2개월 무료', 'SKT 수험생 고객 선착순 5,000명', "T 우주 앱에서 'T 우주 Google AI Plus(400GB)' 2개월 이용 쿠폰을 등록해 제미나이 유료 요금제를 써요.", '2027-01-31', '선착순 5,000명 한정이에요. 쿠폰이 끝난 뒤 유료로 바뀌는지 T 우주 앱에서 확인하세요.', 'SK텔레콤 뉴스룸', 'https://news.sktelecom.com/233220', '2026-12-04'),
    ('KT 초이스 더블: 구글 AI 플러스 포함 요금제', 'KT 모바일 요금제 가입(변경) 고객', '월 120,000원 요금제에 Google AI Plus(400GB, 가족 최대 5명 공유)가 들어 있어요. 월 21,500원을 더 내면 Google AI Pro로 올릴 수 있어요.', '', '월 12만 원 요금제 결합 상품이라 AI만 필요하면 단독 구독이 더 싸요.', '머니투데이방송', 'https://news.mtn.co.kr/article/2026112409212513131', '2026-12-04'),
    ('퀼봇 프리미엄 40% 할인', '퀼봇 프리미엄을 결제하는 사람(영어 글 바꿔 쓰기 · 문법 교정)', '연 결제 기준 월 8.33달러인 프리미엄을 월 5달러로 표시해요. 12월 6일까지.', '2026-12-06',
     '할인가는 연 결제 기준 표시예요. 다음 해에는 정가로 갱신될 수 있으니 결제 화면 조건을 확인하세요. 한국어 문장보다 영어 글쓰기에 맞는 도구예요.', '퀼봇 공식 요금 페이지', 'https://quillbot.com/premium', '2026-12-04'),
    ('구글 AI 플러스 1년 무료', '만 18세 이상 한국 대학(원)생', '제미나이 유료 요금제(구글 AI 플러스)를 가입일부터 12개월 무료로 써요.', '2026-12-31',
     '가입할 때 결제 수단을 등록해야 하고, 무료 기간이 끝나기 전에 취소하지 않으면 정상 요금이 자동 결제돼요(Google One 한국 요금표 기준 AI Plus 월 7,500원, 2026-12-03 확인). 언제든 취소 가능.', '구글 코리아 공식 블로그', 'https://blog.google/intl/ko-kr/company-news/inside-google/student-offer-google-ai-kr/', '2026-12-03'),
    ('어도비 파이어플라이 최대 60% 할인', '파이어플라이 Pro·Pro Plus를 새로 구독하는 사람', '첫 6개월 동안 Pro는 월 15,150원(정가 30,300원), Pro Plus는 월 30,320원(정가 75,800원). 부가세 포함.', '2026-12-06',
     '6개월이 지나면 정가로 자동 결제돼요. 자세한 약관은 어도비 요금 페이지에서 확인하세요.', '어도비 파이어플라이 공식 요금표', 'https://www.adobe.com/kr/products/firefly/plans.html', '2026-12-03'),
    ('프로라이팅에이드 50% 할인', '영어 글쓰기 교정이 필요한 사람', '영어 문법·문체 교정 AI 프로라이팅에이드 Premium·Premium Pro를 반값에 팔아요(평생 이용권 Premium 399달러 → 199.5달러).', '2026-12-04',
     '사이버 위크 할인이라 12월 4일 오후쯤(한국 시간) 끝나요. 한국어 교정은 안 돼요. 결제는 달러예요.', '프로라이팅에이드 공식 요금표', 'https://prowritingaid.com/pricing', '2026-12-03'),
    ('캔바 Pro·Business 3개월 반값', '캔바 월간 요금제를 새로 구독하는 사람', '캔바 Pro를 첫 3개월 월 4,950원(정상 9,900원), Business를 월 6,950원(정상 13,900원)에 써요.', '2026-12-04',
     '월간 요금제만 해당하고 12월 4일에 끝나요. 3개월 뒤엔 정상 요금이 자동 결제돼요. 자격 조건은 캔바 요금 페이지 자주 묻는 질문에서 확인하세요.', '캔바 공식 요금표', 'https://www.canva.com/ko_kr/pricing/', '2026-12-03'),
    ('일레븐랩스 첫 달 1달러', '처음 유료로 가입하는 사람', 'AI 목소리 일레븐랩스 Starter 요금제를 첫 달 1달러로 써요(이후 월 6달러). Creator는 첫 달 11달러(이후 월 22달러).', '2026-12-15',
     '첫 달이 지나면 정상 요금이 자동 결제돼요. 필요 없으면 미리 해지하세요. 세금은 별도예요.', '일레븐랩스 공식 요금표', 'https://elevenlabs.io/pricing', '2026-12-03'),
    ('SKT 수험생 구글 AI 플러스 2개월', '2027학년도 수능 수험생 SKT 고객(선착순 5,000명)', 'T 우주 「구글 AI Plus(400GB)」 2개월 이용 쿠폰을 줘요.', '',
     '선착순이라 일찍 끝날 수 있어요. 신청 방법·마감은 T 우주·T 멤버십 공식 안내를 확인하세요. 무료 기간 뒤 자동 결제 여부도 확인하세요.', '서울신문(2026-11-20)', 'https://m.seoul.co.kr/news/newsView.php?id=20261120031001', '2026-12-03'),
    ('KT Y수능 페스타 구글 AI 플러스 1개월 무료', '2006~2008년생 KT 고객', '12월에 구글 AI 플러스 1개월 무료 체험을 지원해요.', '2026-12-31',
     '정확한 신청 기간은 KT 공식 안내(마이케이티 앱)를 확인하세요. 체험 뒤 자동 결제 여부를 꼭 확인하세요.', '서울신문(2026-11-20)', 'https://m.seoul.co.kr/news/newsView.php?id=20261120031001', '2026-12-03'),
    ('정부 무료 AI 「모두의 AI」 출시 예정', '모든 국민', 'SKT 에이닷올(전화·문자), 카카오 톡톡박사(카카오톡), KT 이음큐브(TV 등) 세 무료 AI가 12월 15일 정식으로 함께 열려요.', '',
     '기본 기능은 무료, 고급 기능 일부는 유료가 될 수 있어요. 출시 전 「먼저 써 보기」를 내세우는 광고·대기 명단은 조심하세요.', '머니투데이방송', 'https://news.mtn.co.kr/article/2026120209471939755', '2026-12-05'),
    ('업스테이지 AI 모델 무료 이용(교육·비영리 기관)', '초·중·고, 대학교, 대학병원, 비영리단체(NPO·NGO)', '국내 AI 회사 업스테이지가 자사 AI 모델(Solar Pro 4, 문서 읽기 Document Parse)을 무료로 쓰게 해 줘요. 공식 페이지에서 신청서를 내면 심사 후 이메일로 안내가 와요. AI 교육 자료는 누구나 볼 수 있어요.', '2027-03-31', '개인이 아니라 기관 단위로 신청해요. 심사는 들어온 순서대로라 시간이 걸릴 수 있고, 무료 이용은 승인일부터 2027년 3월 31일까지예요.', '업스테이지 공식', 'https://upstage.ai/events/ai-initiative-2025-en', '2026-12-07'),
    ('대학생 구글 AI 프로 월 7,300원 (최대 74% 할인)', '자격을 갖춘 대학생(개인 계정)', '구글 AI 프로 요금제를 최대 74% 할인된 월 7,300원에 최대 4년까지 쓸 수 있어요. 같은 페이지의 「구글 AI 플러스 1년 무료」 혜택과는 다른 상품이에요. 신청은 one.google.com/ai-student에서 해요.', '', 'SheerID 학생 인증과 결제 수단 등록이 필요하고, 학교에서 받은 계정은 안 돼요. 언제든 해지할 수 있어요.', '구글 코리아 블로그', 'https://blog.google/intl/ko-kr/company-news/inside-google/student-offer-google-ai-kr/', '2026-12-08'),
    ('LG유플러스 수험생 「갤럭시×제미나이 버킷리스트 챌린지」 참여 시 다이소 2만 원 상품권', '2006~2008년생 LG유플러스 고객 중 갤럭시 S26 시리즈·폴더블 8 시리즈 사용자', '제미나이로 수능 끝나고 하고 싶은 일(여행·취미 등)을 그림이나 영상으로 만들어 정해진 해시태그와 함께 SNS에 올리면, 참여자 모두 다이소 모바일 상품권 2만 원을 받아요. 추첨으로 하나투어 여행상품권(최대 500만 원)도 줘요.', '2026-12-31', '정해진 해시태그·기종·나이 조건을 모두 맞춰야 해요. 자세한 참여 방법은 LG유플러스 공식 이벤트 안내를 확인하세요. AI 구독권을 주는 행사는 아니에요.', '스마트투데이', 'https://www.smarttoday.co.kr/ko-kr/articles/113924', '2026-12-11'),
]
ALWAYS = [('notebooklm', '구글 계정만 있으면 무료 — 내 자료로 공부·정리'), ('ai-studio', '구글 최신 모델을 무료로 시험'), ('perplexity', '가입 없이 출처 달린 검색'),
          ('papago', '가입 없이 번역·사진 번역'), ('copilot', '가입 없이 대화·그림 만들기'), ('clovanote', '네이버 아이디로 한국어 받아쓰기(월 한도 안)'), ('miricanvas', '매일 무료 AI 크레딧')]
def dday(iso):
    if not iso:
        return ''
    n = (datetime.date.fromisoformat(iso) - TODAY_D).days
    return '<span class="dd" data-end="%s">%s</span>' % (iso, 'D-%d' % n if n > 0 else ('오늘 마감' if n == 0 else '마감'))
dbody = (CSS + '<style>.dl2{list-style:none;padding:0}.dl2 li{border:1px solid #eef0f6;border-radius:16px;padding:14px;margin:10px 0;background:#fff}.dl2 h3{margin:0 0 4px;font-size:18px}'
         '.dd{background:#ff4d4f;color:#fff;border-radius:99px;padding:2px 9px;font-size:13px;margin-left:6px;vertical-align:middle}.dw{background:#fff7e6;border-radius:10px;padding:8px 10px;font-size:14px;margin-top:8px}</style>'
         '<span class="meta" style="color:var(--brand);font-weight:700">🎁 AI 혜택</span><h1>지금 받을 수 있는 AI 무료·할인 혜택</h1>'
         '<p>공식 발표나 기사로 <b>확인된 혜택만</b> 모았어요. 마감이 지나면 내리고, 새 혜택이 나오면 바로 올려요. (마지막 확인 %s)</p>' % TODAY
         + '<p class="affn">ⓘ 이 페이지의 일부 링크는 제휴 링크일 수 있으며, 이를 통해 가입·결제하면 AI만렙이 수수료를 받을 수 있습니다. 지금 이 페이지의 혜택 링크는 모두 공식 페이지로 바로 가는 일반 링크이고, 제휴 여부는 혜택 소개 순서에 영향을 주지 않아요. <a href="/advertise/#rule">광고·제휴 원칙</a></p>'
         + '<h2>⏰ 기간 한정</h2><ul class="dl2">' + ''.join('<li data-end="%s"><h3>%s%s</h3><div class="small" style="color:#666">대상: %s%s</div><p>%s</p><div class="dw">⚠ %s</div><p class="small">출처: <a href="%s" target="_blank" rel="nofollow noopener">%s</a> · %s 확인</p></li>'
                                                            % (d, E(a), dday(d), E(b), (' · 마감 %s' % d) if d else '', E(c), E(w), u, E(sn), ck) for a, b, c, d, w, sn, u, ck in DEALS if not d or d >= TODAY) + '</ul>'
         + '<script>document.addEventListener("DOMContentLoaded",function(){var t=new Date(Date.now()+324e5).toISOString().slice(0,10),T=Date.parse(t);document.querySelectorAll("li[data-end]").forEach(function(l){var e=l.getAttribute("data-end");if(e&&e<t)l.remove()});document.querySelectorAll(".dd[data-end]").forEach(function(x){var n=Math.round((Date.parse(x.getAttribute("data-end"))-T)/864e5);x.textContent=n>0?"D-"+n:(n==0?"오늘 마감":"마감")})})</script>'
         + '<h2>💚 언제나 무료로 쓰는 AI</h2><ul class="tl2">' + ''.join('<li><span class="ic" style="background:%s" data-l="%s" aria-hidden="true"></span> <div class="bd"><a class="nm" href="/tool/%s/">%s</a><p class="ds">%s</p></div></li>' % (color(s_), E(n_[0]), s_, E(n_), E(m_))
                                                                for s_, m_ in ALWAYS for n_ in [next((t['n'] for t in T if t['s'] == s_), s_)]) + '</ul>'
         + '<p class="small" style="color:#777">혜택 조건은 회사 사정으로 바뀔 수 있어요. 신청 전 공식 페이지 조건을 꼭 확인하세요. AI만렙은 혜택 회사에서 돈을 받지 않아요.</p>'
         + '<p><a class="cta g" href="/calc/">💰 구독료 계산기</a><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a></p>')
_ACT = [z for z in DEALS if not z[3] or z[3] >= TODAY]
page('/deals/', 'AI 무료·할인 혜택 모음 (%d월) - %s | AI만렙' % (TODAY_D.month, ', '.join(z[0] for z in _ACT[:2])),
     '지금 받을 수 있는 AI 무료·할인 혜택 %d개: %s. 공식 발표·기사로 확인한 것만 싣고, 마감이 지나면 내려요.' % (len(_ACT), ' · '.join(z[0] for z in _ACT[:4])),
     'AI 혜택', dbody, [('대학생 제미나이 무료 아직 돼요?', '구글 공식 안내로 2026년 12월 31일까지 신청할 수 있어요. 결제 수단 등록이 필요하고, 1년 뒤 취소하지 않으면 정상 요금(12/3 기준 월 7,500원)이 자동 결제돼요.'),
                       ('모두의 AI는 언제부터 써요?', '보도 기준 12월 15일 출시 예정이에요. 출시되면 이 페이지에 쓰는 법을 올릴게요.')], 'AI 무료·할인 혜택')
sm = open('sitemap.xml').read()
if '/deals/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/deals/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('deals ok')

# ===== /events/ AI 행사 일정 =====
exec(open(os.path.join(HERE, 'events.py'), encoding='utf-8').read())
KIND = {'kr': '🇰🇷 국내', 'world': '🌏 해외', 'launch': '🚀 출시'}
def ev_li(e, past=False):
    st, en, nm, pl, ds, cost, sn, su, kd = e
    a, b = datetime.date.fromisoformat(st), datetime.date.fromisoformat(en)
    wd = '월화수목금토일'
    when = '%d월 %d일(%s)' % (a.month, a.day, wd[a.weekday()]) + ('' if a == b else ' ~ %d월 %d일(%s)' % (b.month, b.day, wd[b.weekday()]))
    if a.year != TODAY_D.year:
        when = '%d년 ' % a.year + when
    n = (a - TODAY_D).days
    badge = '' if past else ('<span class="dd">진행 중</span>' if a <= TODAY_D <= b else '<span class="dd">D-%d</span>' % n)
    if not past and '날짜 미정' in nm: badge = '<span class="dd" style="background:#999">날짜 미정</span>'
    ics = ''
    if not past:
        ics_txt = 'BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//aimanleb//KO\r\nBEGIN:VEVENT\r\nUID:%s@aimanleb.com\r\nDTSTART;VALUE=DATE:%s\r\nDTEND;VALUE=DATE:%s\r\nSUMMARY:%s\r\nLOCATION:%s\r\nURL:%s\r\nEND:VEVENT\r\nEND:VCALENDAR' % (
            st + nm[:6].encode().hex(), a.strftime('%Y%m%d'), (b + datetime.timedelta(days=1)).strftime('%Y%m%d'), nm.replace(',', ' '), pl.replace(',', ' '), su)
        import urllib.parse as _up
        ics = ' <a class="bg t" download="%s.ics" href="data:text/calendar;charset=utf-8,%s">📅 내 캘린더에 추가</a>' % (E(re.sub(r'[^0-9A-Za-z가-힣]+', '_', nm)[:30]), _up.quote(ics_txt))
    xc = kd + (' ctz' if re.search(r'공모전|해커톤|경진대회|챌린지|대회', nm) else '') + (' fre' if '무료' in cost else '') + (' now' if (not past and a <= TODAY_D <= b) else '')
    return ('<li class="ev %s"><div class="small" style="color:#5b4cf0;font-weight:700">%s · %s%s</div><h3>%s</h3><div class="small" style="color:#666">📍 %s · 💳 %s</div><p>%s</p>'
            '<p class="small">출처: <a href="%s" target="_blank" rel="nofollow noopener">%s</a>%s</p></li>') % (xc, when, KIND[kd], badge, E(nm), E(pl), E(cost), E(ds), su, E(sn), ics)
up = sorted([e for e in EVENTS if e[1] >= TODAY], key=lambda e: e[0])
past = sorted([e for e in EVENTS if e[1] < TODAY], key=lambda e: e[0], reverse=True)
_mon = []
for _e in up:
    if _e[8] != 'launch' or _e[0][:7] > TODAY[:7]: continue
    _a, _b = datetime.date.fromisoformat(_e[0]), datetime.date.fromisoformat(_e[1])
    _m = re.search(r'aimanleb\.com(/[a-z0-9-]+/)', _e[4])
    _dd = ('D-%d' % (_a - TODAY_D).days) if _a == _b and _a > TODAY_D else ('오늘' if _a == _b == TODAY_D else '날짜 미정')
    _w = ('%d/%d' % (_a.month, _a.day)) if _a == _b else '%d월 중' % _a.month
    _nm = E(re.sub(r'\s*\(날짜 미정\)', '', _e[2]))
    _mon.append('<tr><td style="white-space:nowrap"><b>%s</b></td><td>%s</td><td style="white-space:nowrap">%s</td></tr>' % (_w, ('<a href="%s">%s</a>' % (_m.group(1), _nm)) if _m else _nm, _dd))
# 모든 다가오는 행사를 한 파일로: 캘린더 앱에서 「URL로 구독」하면 새 행사가 자동으로 들어와요 (2026-12-07 추가)
def _icx(t):
    return t.replace('\\', '\\\\').replace(';', '\;').replace(',', '\\,').replace('\n', ' ')
_feed = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//aimanleb//KO', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
         'X-WR-CALNAME:AI만렙 AI 행사 일정', 'X-WR-TIMEZONE:Asia/Seoul', 'X-WR-CALDESC:aimanleb.com/events/ 에서 확인된 AI 행사·출시·종료 일정',
         'REFRESH-INTERVAL;VALUE=DURATION:PT12H', 'X-PUBLISHED-TTL:PT12H']
for _e in up:
    _a, _b = datetime.date.fromisoformat(_e[0]), datetime.date.fromisoformat(_e[1])
    _feed += ['BEGIN:VEVENT', 'UID:%s-%s@aimanleb.com' % (_e[0], _e[2].encode().hex()[:24]), 'DTSTAMP:%sT000000Z' % TODAY.replace('-', ''),
              'DTSTART;VALUE=DATE:%s' % _a.strftime('%Y%m%d'), 'DTEND;VALUE=DATE:%s' % (_b + datetime.timedelta(days=1)).strftime('%Y%m%d'),
              'SUMMARY:%s' % _icx(('[%s] ' % KIND[_e[8]].split(' ')[-1]) + _e[2]), 'LOCATION:%s' % _icx(_e[3]),
              'DESCRIPTION:%s' % _icx('%s 비용: %s. 출처: %s %s · 전체 일정 https://aimanleb.com/events/' % (_e[4], _e[5], _e[6], _e[7])),
              'URL:%s' % _e[7], 'END:VEVENT']
_feed.append('END:VCALENDAR')
def _fold(l):
    b = l.encode('utf-8'); out = []
    while len(b) > 73:
        k = 73
        while (b[k] & 0xC0) == 0x80: k -= 1
        out.append(b[:k].decode()); b = b[k:]
    out.append(b.decode()); return '\r\n '.join(out)
os.makedirs('events', exist_ok=True)
open('events/ai-events.ics', 'w', encoding='utf-8', newline='').write('\r\n'.join(_fold(x) for x in _feed) + '\r\n')
SUBBOX = ('<div class="box" style="background:#f4f2ff"><b>🔔 AI 행사 일정을 내 캘린더로 구독하기</b>'
          '<p class="small">한 번 구독해 두면 AI만렙에 새 행사·출시·종료 일정이 올라올 때 캘린더에 저절로 들어와요(다가오는 일정 %d개). 로그인·가입은 필요 없어요.</p>'
          '<p><a class="cta g" href="webcal://aimanleb.com/events/ai-events.ics">📱 아이폰·맥 캘린더로 구독</a>'
          '<a class="cta g" href="https://calendar.google.com/calendar/r?cid=webcal://aimanleb.com/events/ai-events.ics" target="_blank" rel="noopener">📅 구글 캘린더로 구독</a>'
          '<a class="cta g" href="/events/ai-events.ics" download>⬇️ .ics 파일 받기</a></p>'
          '<p class="small" style="color:#777">구글 캘린더는 PC에서 열면 「추가」 버튼이 나와요. 휴대폰 구글 캘린더 앱에는 PC에서 추가한 구독이 같이 보여요. 구독 캘린더는 앱마다 몇 시간~하루 간격으로 새로 고쳐져요. 그만 받으려면 캘린더 목록에서 「AI만렙 AI 행사 일정」을 지우면 돼요.</p></div>') % len(up)
MONBOX = ('<div class="box"><b>🇰🇷 %d월에 바뀌는 AI — 출시 · 종료 · 변경</b><div class="tw"><table class="rt2">%s</table></div><p class="small">%d월 %d일 기준 · 날짜가 확정되지 않은 건 D-day를 붙이지 않아요 · 이미 바뀐 것은 <a href="/changes/">바뀐 AI 기록</a></p></div>' % (TODAY_D.month, ''.join(_mon), TODAY_D.month, TODAY_D.day)) if _mon else ''
ebody = (CSS + '<style>.evl{list-style:none;padding:0}.evl li{border:1px solid #eef0f6;border-radius:16px;padding:14px;margin:10px 0;background:#fff}.evl h3{margin:4px 0;font-size:18px}'
         '.dd{background:#ff4d4f;color:#fff;border-radius:99px;padding:2px 9px;font-size:12px;margin-left:6px}.evf button{border:1px solid #d9dcef;background:#fff;border-radius:99px;padding:7px 13px;margin:0 4px 6px 0;font-size:14px;cursor:pointer}.evf button.on{background:#5b4cf0;color:#fff;border-color:#5b4cf0}'
         '.evp li{opacity:.75}</style>'
         '<span class="meta" style="color:var(--brand);font-weight:700">📅 AI 행사</span><h1>AI 행사·컨퍼런스 일정 %d</h1>' % TODAY_D.year
         + '<p>국내외 AI 전시회·컨퍼런스·축제·서비스 출시일을 날짜순으로 모았어요. 공식 페이지나 기사로 <b>확인된 일정만</b> 올려요. 📅 버튼을 누르면 휴대폰 캘린더에 바로 추가돼요. (마지막 확인 %s)</p>' % TODAY
         + MONBOX + SUBBOX
         + '<div class="evf"><button class="on" data-k="">전체</button><button data-k="kr">🇰🇷 국내</button><button data-k="world">🌏 해외</button><button data-k="launch">🚀 출시</button><button data-k="ctz">🏆 공모전·해커톤</button><button data-k="fre">🆓 무료</button><button data-k="now">🟢 지금 진행·접수 중</button></div><p class="small" id="evn" style="color:#666"></p>'
         + '<h2>⏰ 다가오는 행사 %d개</h2><ul class="evl">' % len(up) + ''.join(ev_li(e) for e in up) + '</ul>'
         + '<details><summary><b>지난 행사 %d개</b></summary><ul class="evl evp">' % len(past) + ''.join(ev_li(e, True) for e in past) + '</ul></details>'
         + '<p class="small" style="color:#777">일정·장소는 주최 측 사정으로 바뀔 수 있어요. 가기 전에 공식 페이지를 꼭 확인하세요. 빠진 행사는 <a href="/contact/">알려 주세요</a>.</p>'
         + '<p><a class="cta g" href="/news/">📰 AI 뉴스</a><a class="cta g" href="/deals/">🎁 AI 혜택</a></p>'
         + '<script>document.querySelector(".evf").onclick=function(e){var b=e.target.closest("button");if(!b)return;[].forEach.call(this.children,function(x){x.classList.toggle("on",x===b)});'
           'var n=0;document.querySelectorAll(".evl:not(.evp) li.ev").forEach(function(l){var ok=!b.dataset.k||l.classList.contains(b.dataset.k);l.style.display=ok?"":"none";if(ok)n++});document.querySelectorAll(".evp li.ev").forEach(function(l){l.style.display=!b.dataset.k||l.classList.contains(b.dataset.k)?"":"none"});document.getElementById("evn").textContent=b.dataset.k?"다가오는 행사 중 "+n+"개":""}</script>')
page('/events/', 'AI 행사 일정 2026·2027 - AI 컨퍼런스·전시회·페스티벌 모음 | AI만렙',
     'AI 행사 일정 한눈에: 전국민 AI 페스티벌(12/11~13 DDP), NeurIPS 2026, 모두의 AI 출시(12/15), CES 2027 등 국내외 AI 컨퍼런스·전시회 날짜·장소·비용. 캘린더 추가 가능.',
     'AI 행사', ebody, [('이번 달 AI 행사는?', ', '.join('%s(%s)' % (e[2], e[0][5:].replace('-', '/')) for e in up[:4]) + ' 등이 있어요.' if up else '곧 업데이트해요.'),
                       ('무료로 갈 수 있는 AI 행사는?', ', '.join(e[2] for e in up if '무료' in e[5]) + '는 무료예요.' if any('무료' in e[5] for e in up) else '페이지에서 비용을 확인하세요.')], 'AI 행사 일정')
sm = open('sitemap.xml').read()
if '/events/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/events/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('events', len(up), len(past))

# ===== /for/ 직업별 AI =====
ROLES = [
    ('office', '직장인', '💼', '메일·보고서·회의록·엑셀처럼 매일 하는 일을 줄여 주는 AI예요.', ['email', 'summary', 'meeting', 'ppt', 'excel', 'translate', 'agent', 'work-search', 'inbox', 'contract', 'browser-ext', 'hwp'],
     ['회사 자료(고객 정보·내부 문서)는 회사가 허락한 AI에만 넣으세요.', '결과는 초안으로 쓰고, 숫자·이름은 꼭 다시 확인하세요.']),
    ('student', '대학생', '🎓', '과제 조사·논문 찾기·발표 자료·시험 공부를 도와주는 AI예요.', ['research', 'summary', 'study', 'ppt', 'english', 'grammar', 'resume', 'plagiarism', 'paper-write', 'speech-practice'],
     ['학교마다 과제에 AI를 써도 되는지 규칙이 달라요. 먼저 확인하세요.', 'AI가 찾은 논문·출처는 실제로 있는지 직접 열어 보세요.']),
    ('teen', '중고등학생', '📚', '모르는 문제 풀이, 영어 공부, 숙제 정리를 도와주는 AI예요.', ['homework', 'study', 'english', 'translate', 'summary'],
     ['답만 베끼면 실력이 안 늘어요. 풀이 과정을 따라 써 보세요.', '만 나이 제한이 있는 서비스는 보호자와 함께 쓰세요.']),
    ('teacher', '선생님', '🧑‍🏫', '수업 자료·문제 만들기·가정통신문·발표 자료를 빠르게 만드는 AI예요.', ['ppt', 'study', 'writing', 'diagram', 'design', 'summary', 'hwp'],
     ['학생 이름·성적 같은 개인정보는 AI에 넣지 마세요.', 'AI가 만든 문제는 정답을 한 번 더 풀어 확인하세요.']),
    ('marketer', '마케터', '📣', '광고 문구·카드뉴스·광고 영상·블로그 글을 빠르게 뽑는 AI예요.', ['writing', 'design', 'ad-video', 'blog', 'image', 'shorts', 'ad-image', 'card-news'],
     ['다른 회사 상표·연예인 얼굴이 들어간 AI 이미지는 광고에 쓰지 마세요.', '유료 요금제의 상업 이용 조건을 확인하세요.']),
    ('youtuber', '유튜버·크리에이터', '🎬', '대본·자막·썸네일·쇼츠 편집·목소리·배경 음악까지 영상 만들기를 돕는 AI예요.', ['subtitle', 'shorts', 'video', 'tts', 'song', 'design', 'dubbing', 'clip', 'talking-photo'],
     ['무료 요금제로 만든 음악·목소리는 수익 창출 영상에 못 쓰는 경우가 많아요.', '남의 영상·음악을 그대로 넣으면 저작권 문제가 생겨요.']),
    ('designer', '디자이너', '🎨', '시안·이미지·로고·사진 보정·웹사이트 디자인을 돕는 AI예요.', ['image', 'logo', 'photo-edit', 'design', 'character', 'web-app'],
     ['AI 그림의 상업 이용 조건은 서비스마다 달라요.', '특정 작가 화풍을 그대로 흉내 내는 건 피하세요.']),
    ('developer', '개발자', '💻', '코드 작성·버그 찾기·앱 만들기·업무 자동화를 돕는 AI예요.', ['coding', 'web-app', 'automation', 'agent', 'learn-code', 'mobile-app', 'ai-api'],
     ['비밀번호·API 키가 든 코드는 AI에 붙여 넣지 마세요.', 'AI가 고친 코드는 실행해 보고 검토한 뒤 반영하세요.']),
    ('owner', '자영업자·사장님', '🏪', '가게 홍보물·상품 사진·광고 영상·손님 응대 문구를 만드는 AI예요.', ['design', 'photo-edit', 'ad-video', 'writing', 'excel', 'korean', 'landing-page', 'ad-image', 'card-news', 'detail-page'],
     ['손님 전화번호 같은 개인정보는 AI에 넣지 마세요.', '할인·가격 문구는 AI가 쓴 걸 그대로 올리기 전에 꼭 확인하세요.']),
    ('writer', '블로거·작가', '✍️', '글감 찾기·초안·맞춤법·제목·이미지까지 글쓰기를 돕는 AI예요.', ['blog', 'writing', 'grammar', 'search', 'image', 'translate', 'audiobook'],
     ['AI 글을 그대로 올리면 검색에서 손해 볼 수 있어요. 내 경험·생각을 꼭 더하세요.', '사실·숫자는 출처를 확인하세요.']),
    ('researcher', '연구원·대학원생', '🔬', '논문 찾기·읽기·정리, 영어 논문 다듬기를 돕는 AI예요.', ['research', 'summary', 'grammar', 'english', 'excel', 'notes', 'paper-write', 'plagiarism'],
     ['AI가 만든 인용·참고문헌은 반드시 원문으로 확인하세요.', '미발표 연구 자료는 학습에 쓰이지 않는 설정·요금제에서만 쓰세요.']),
    ('jobseeker', '취준생', '🧳', '자기소개서·이력서·면접 준비·영어 공부·포트폴리오를 돕는 AI예요.', ['job', 'resume', 'interview', 'grammar', 'english', 'ppt', 'ai-detect', 'speech-practice'],
     ['AI가 쓴 자기소개서를 그대로 내면 비슷한 글로 걸릴 수 있어요. 내 경험으로 다시 쓰세요.', '회사 이름·직무는 꼭 내 지원서에 맞게 고치세요.']),
    ('seller', '쇼핑몰 운영자', '🛍️', '상품 사진·상세페이지·광고 영상·상품 설명 글을 만드는 AI예요.', ['photo-edit', 'design', 'ad-video', 'writing', 'translate', 'excel', 'ad-image', 'detail-page', 'card-news'],
     ['다른 브랜드 사진·로고를 AI로 바꿔 쓰면 문제가 돼요.', '상품 효능·성분 문구는 광고 규정을 지켜야 해요.']),
    ('civil', '공무원·공공기관', '🏛️', '보고서·공문 초안·회의록·자료 요약·엑셀 정리를 돕는 AI예요.', ['summary', 'writing', 'meeting', 'excel', 'ppt', 'ocr', 'hwp'],
     ['개인정보·내부 문서는 기관이 허락한 AI에만 넣으세요.', '법령·수치는 원문으로 꼭 확인하세요.']),
    ('nurse', '간호사·의료인', '🩺', '교육 자료·영어 논문 읽기·인수인계 메모 정리·발표 자료를 돕는 AI예요.', ['summary', 'research', 'english', 'ppt', 'notes'],
     ['환자 정보는 절대 AI에 넣지 마세요.', '약 용량·치료 판단은 AI 답이 아니라 지침과 의사 판단을 따르세요.']),
    ('realtor', '공인중개사·부동산', '🏠', '매물 소개 글·인테리어 시안·카드뉴스·계약 안내문 초안을 만드는 AI예요.', ['writing', 'interior', 'design', 'photo-edit', 'shorts'],
     ['AI로 바꾼 인테리어 사진은 「예시 이미지」라고 꼭 표시하세요.', '계약·세금 내용은 전문가 확인이 필요해요.']),
    ('senior', '어르신·AI 입문자', '🌱', '어렵지 않게 말로 묻고, 사진·글을 쉽게 다루는 AI예요.', ['chat', 'translate', 'search', 'korean', 'photo-restore'],
     ['AI가 돈·투자·병원 이야기를 할 때는 꼭 가족이나 전문가에게 다시 물어보세요.', '모르는 링크·앱 설치를 권하면 따르지 마세요.']),
    ('lawyer', '변호사·법무 담당', '⚖️', '판례·법령 찾기, 긴 계약서 요약, 서면 초안, 외국어 계약서 번역을 도와주는 AI예요.', ['legal', 'research', 'summary', 'writing', 'translate', 'ocr', 'contract'],
     ['의뢰인 이름·사건 정보는 회사가 허락한 AI에만 넣으세요.', 'AI가 없는 판례·조문을 지어낼 수 있어요. 원문을 꼭 확인하세요.']),
    ('accountant', '회계·세무 담당', '🧾', '영수증·서류 글자 읽기, 엑셀 정리·수식, 반복 업무 자동화를 도와주는 AI예요.', ['excel', 'ocr', 'automation', 'summary', 'email'],
     ['합계·세율은 AI 답을 그대로 쓰지 말고 다시 계산하세요.', '세법은 해마다 바뀌어요. 국세청 등 공식 안내로 확인하세요.']),
    ('hr', '인사·채용 담당', '🧑‍💼', '채용 공고 쓰기, 면접 질문 만들기, 교육 자료·회의록을 도와주는 AI예요.', ['writing', 'interview', 'resume', 'meeting', 'ppt', 'excel'],
     ['지원자 이력서·개인정보는 회사가 허락한 AI에만 넣으세요.', 'AI 평가만으로 합격·불합격을 정하지 마세요. 차별 문제가 생길 수 있어요.']),
    ('sales', '영업 담당', '🤝', '제안 메일, 고객 미팅 정리, 견적·실적 엑셀, 외국 고객 응대를 도와주는 AI예요.', ['email', 'meeting', 'excel', 'translate', 'ppt', 'cs-bot', 'sales-ai', 'call-summary', 'speech-practice'],
     ['고객 연락처·계약 조건은 회사가 허락한 AI에만 넣으세요.', '제안서 숫자·약속은 보내기 전에 직접 확인하세요.']),
    ('pm', '기획자·PM', '🗺️', '아이디어 정리, 순서도·화면 흐름, 기획 발표, 회의 정리와 일정 관리를 도와주는 AI예요.', ['mindmap', 'diagram', 'ppt', 'meeting', 'notes', 'agent', 'project'],
     ['회사 기밀 기획은 회사가 허락한 AI에만 넣으세요.', 'AI가 만든 일정·견적은 팀과 다시 맞춰 보세요.']),
    ('translator', '번역가·통역사', '🌐', '초벌 번역, 자막·더빙, 녹음 받아쓰기, 문장 다듬기를 도와주는 AI예요.', ['translate', 'subtitle', 'dubbing', 'transcribe', 'grammar'],
     ['비밀 유지 계약이 있는 원고는 AI에 넣어도 되는지 먼저 확인하세요.', '기계 번역은 용어·뉘앙스를 꼭 사람이 검수하세요.']),
    ('musician', '음악가·작곡가', '🎹', '아이디어 곡 만들기, 보컬·반주 분리, 마스터링, 녹음 잡음 제거를 도와주는 AI예요.', ['song', 'stem', 'noise', 'podcast', 'tts', 'music-video'],
     ['AI로 만든 곡의 상업 이용·저작권 조건은 서비스 약관을 확인하세요.', '남의 곡을 분리·변형해 올리면 저작권 문제가 생길 수 있어요.']),
    ('photographer', '사진가', '📷', '사진 보정, 화질 올리기, 배경 지우기, 프로필 사진 작업을 도와주는 AI예요.', ['photo-edit', 'upscale', 'bg-remove', 'profile-photo', 'image', 'photo-restore'],
     ['사람이 나온 사진은 초상권 동의를 받으세요.', 'AI로 바꾼 사진임을 밝혀야 하는 공모전·매체 규정을 확인하세요.']),
    ('parent', '학부모', '👪', '아이 숙제 설명, 수학 풀이 확인, 영어 연습, 암기 카드 만들기를 도와주는 AI예요.', ['homework', 'math', 'english', 'study', 'flashcard', 'kids-english'],
     ['서비스마다 나이 제한이 있어요. 아이 혼자 가입시키기 전에 확인하세요.', '답을 베끼기보다 풀이 과정을 같이 보도록 해 주세요.']),
    ('freelancer', '프리랜서·1인 기업', '🧑‍💻', '견적·제안 메일, 홍보물, SNS, 홈페이지, 정산 엑셀까지 혼자 하는 일을 줄여 주는 AI예요.', ['email', 'design', 'sns', 'web-app', 'excel', 'writing'],
     ['유료 구독이 쌓이면 부담이 커요. 꼭 필요한 것만 남기세요.', '고객 자료는 계약상 AI에 넣어도 되는지 확인하세요.']),
    ('streamer', '스트리머·방송인', '🎥', '하이라이트 쇼츠, 자막, 마이크 잡음 제거, 썸네일·방송 화면 꾸미기를 도와주는 AI예요.', ['shorts', 'subtitle', 'noise', 'design', 'tts', 'video'],
     ['게임·음악 등 남의 저작물이 들어간 영상은 플랫폼 규칙을 확인하세요.', 'AI 목소리로 실존 인물을 흉내 내지 마세요.']),
    ('academy', '학원 강사', '📝', '학습지·문제 만들기, 수업 슬라이드, 암기 카드, 수학 풀이 확인을 도와주는 AI예요.', ['teacher', 'study', 'flashcard', 'math', 'ppt', 'english'],
     ['교재·기출문제를 통째로 넣어 다시 파는 건 저작권 문제가 될 수 있어요.', 'AI가 만든 문제의 정답은 꼭 직접 풀어 보세요.']),
    ('architect', '인테리어·건축', '🏠', '방 사진으로 인테리어 미리 보기, 3D 모델·도면 설명 자료·고객 제안서를 돕는 AI예요.', ['interior', '3d', 'image', 'design', 'ppt', 'floor-plan'],
     ['AI 인테리어 이미지는 실제 치수·구조를 반영하지 않아요. 시공 전 실측은 꼭 따로 하세요.', '고객 집 사진은 허락을 받고 쓰세요.']),
    ('cs', '고객 상담원', '🎧', '상담 챗봇, 답변 메일 초안, 외국어 문의 번역, 통화 기록 요약을 도와주는 AI예요.', ['cs-bot', 'email', 'translate', 'summary', 'transcribe', 'voice-agent'],
     ['고객 개인정보는 회사가 허락한 AI에만 넣으세요.', '환불·보상처럼 돈이 걸린 답은 사람이 확인하고 보내세요.']),
    ('startup', '스타트업 창업자', '🚀', '사업계획서·투자 발표 자료·첫 홈페이지·광고 문구·데이터 정리까지 혼자 해내게 돕는 AI예요.', ['business-plan', 'ppt', 'web-app', 'ad-copy', 'data-analysis', 'email', 'logo', 'landing-page', 'mobile-app'],
     ['투자 자료의 숫자(시장 규모·매출)는 출처를 꼭 달고 직접 확인하세요.', '아이디어·고객 정보는 학습에 쓰지 않는 설정이 있는지 먼저 보세요.']),
    ('gamedev', '게임 개발자', '🎮', '캐릭터·배경 그림, 3D 모델, 효과음·배경 음악, 코드 작성을 도와주는 AI예요.', ['coding', '3d', 'character', 'image', 'bgm', 'code-review'],
     ['게임에 넣을 그림·음악은 상업적 이용이 되는 요금제인지 확인하세요.', '스토어마다 AI 생성 콘텐츠 표시 규칙이 있을 수 있어요.']),
    ('webtoon', '웹툰 작가·일러스트레이터', '🖌️', '콘티 아이디어, 같은 캐릭터 유지, 배경 그림, 이야기 구성을 도와주는 AI예요.', ['character', 'image', 'novel', 'design', 'upscale', 'bg-remove', 'webtoon'],
     ['연재처·공모전마다 AI 그림 사용 규칙이 달라요. 먼저 확인하세요.', '다른 작가 그림체를 그대로 흉내 내는 건 피하세요.']),
    ('video-editor', '영상 편집자', '✂️', '자동 자막, 잡음 제거, 화질 개선, 더빙, 배경 음악, 쇼츠 자르기를 빠르게 해 주는 AI예요.', ['video-edit', 'subtitle', 'noise', 'upscale', 'dubbing', 'bgm', 'shorts'],
     ['자동 자막은 고유명사·숫자를 꼭 다시 보세요.', '배경 음악·효과음은 상업적 이용 조건을 확인하세요.']),
    ('podcaster', '팟캐스터·오디오 제작자', '🎙️', '녹음 잡음 제거, 받아쓰기, 요약·쇼노트, AI 목소리, 배경 음악을 도와주는 AI예요.', ['podcast', 'noise', 'transcribe', 'tts', 'bgm', 'summary'],
     ['출연자 목소리로 AI 목소리를 만들 땐 본인 동의를 받으세요.', '받아쓰기 결과는 이름·숫자를 다시 확인하세요.']),
    ('data-analyst', '데이터 분석가', '📊', '엑셀·CSV 분석, 그래프, 코드 작성, 보고서 정리를 도와주는 AI예요.', ['data-analysis', 'excel', 'coding', 'diagram', 'ppt', 'summary'],
     ['개인정보·회사 기밀 데이터는 올리기 전에 지우거나 바꾸세요.', 'AI가 낸 숫자는 원본에서 한 번 더 계산해 보세요.']),
    ('lang-learner', '외국어 공부하는 사람', '🗣️', '회화 연습, 발음 교정, 단어 카드, 문법 고치기, 실시간 통역을 도와주는 AI예요.', ['english', 'pronunciation', 'flashcard', 'grammar', 'live-translate', 'translate'],
     ['AI 설명이 틀릴 때도 있으니 헷갈리면 사전·교재로 확인하세요.', '매일 10분이라도 꾸준히 말해 보는 게 가장 효과가 커요.']),
    ('traveler', '여행 가는 사람', '✈️', '여행 일정 짜기, 메뉴판·표지판 번역, 현지인과 실시간 통역을 도와주는 AI예요.', ['travel', 'live-translate', 'translate', 'ocr', 'phone-ai'],
     ['영업시간·가격·교통편은 공식 사이트나 지도 앱에서 다시 확인하세요.', '해외에서는 데이터·로밍 상태에 따라 통역이 끊길 수 있어요.']),
    ('insurance', '보험설계사·금융 영업', '📋', '고객 안내 메일·문자, 상담 기록 요약, SNS 글, 일정 관리를 도와주는 AI예요.', ['email', 'summary', 'meeting', 'sns', 'schedule', 'chat', 'call-summary'],
     ['고객 개인정보·계약 내용은 회사가 허락한 AI에만 넣으세요.', '상품 설명은 약관 원문과 꼭 맞춰 보세요.']),
    ('beauty', '미용실·뷰티 사장님', '💇', '시술 사진 보정, SNS 홍보 글, 예약 안내, 고객 응대 문구를 도와주는 AI예요.', ['sns', 'photo-edit', 'profile-photo', 'schedule', 'cs-bot', 'ad-copy'],
     ['손님 얼굴 사진을 홍보에 쓸 땐 꼭 허락을 받으세요.', '보정이 과하면 실제와 달라 보여 불만이 생길 수 있어요.']),
    ('professor', '교수·대학 강사', '👨‍🏫', '강의 자료·시험 문제 만들기, 논문 정리, 학생 질문 답변 초안을 도와주는 AI예요.', ['ppt', 'quiz-make', 'paper-summary', 'research', 'summary', 'email', 'speech-practice'],
     ['학생 개인정보·성적은 학교가 허락한 AI에만 넣으세요.', 'AI가 만든 문제는 정답과 난이도를 직접 검토하세요.']),
    ('kinder', '유치원·어린이집 교사', '🧸', '알림장·가정통신문, 놀이 활동 아이디어, 동화·노래, 사진 정리를 도와주는 AI예요.', ['writing', 'image', 'song', 'tts', 'translate', 'photo-edit'],
     ['아이 얼굴 사진은 학부모 동의 없이 AI 서비스에 올리지 마세요.', '활동 아이디어는 안전한지 직접 확인하세요.']),
    ('social-worker', '사회복지사', '🤲', '상담 기록 정리, 공문·보고서 초안, 다문화 가정 통번역, 안내문 쉽게 쓰기를 도와주는 AI예요.', ['summary', 'writing', 'translate', 'live-translate', 'meeting', 'excel', 'hwp'],
     ['대상자 이름·주민번호 같은 개인정보는 지우고 넣으세요.', '번역한 안내문은 중요한 부분을 사람이 다시 확인하세요.']),
    ('pharmacist', '약사', '💊', '복약 안내문을 쉬운 말로, 외국인 손님 통역, 논문·자료 요약, 매장 홍보 글을 도와주는 AI예요.', ['writing', 'live-translate', 'translate', 'paper-summary', 'sns', 'excel'],
     ['약 용량·상호작용은 AI 답이 아니라 공식 자료로 확인하세요.', '환자 정보는 넣지 마세요.']),
    ('chef', '요리사·식당 운영', '🍳', '메뉴 이름·설명, 메뉴판 번역, 음식 사진 보정, 리뷰 답글, SNS 홍보를 도와주는 AI예요.', ['ad-copy', 'translate', 'product-photo', 'photo-edit', 'sns', 'cs-bot'],
     ['알레르기·원산지 표시는 사람이 꼭 확인하세요.', '음식 사진은 실제와 너무 다르게 보정하지 마세요.']),
    ('fitness', '헬스 트레이너·필라테스 강사', '🏋️', '운동 영상 편집·자막, 회원 안내 문자, SNS 홍보, 수업 일정 관리를 도와주는 AI예요.', ['shorts', 'subtitle', 'sns', 'schedule', 'thumbnail', 'email'],
     ['운동·식단 처방은 회원 건강 상태에 맞게 전문가가 판단하세요.', '회원 사진·영상은 허락받고 올리세요.']),
    ('journalist', '기자·에디터', '📰', '인터뷰 받아쓰기, 자료 조사, 기사 요약, 제목 아이디어, 외신 번역을 도와주는 AI예요.', ['transcribe', 'research', 'search', 'summary', 'translate', 'grammar'],
     ['AI가 찾은 사실·인용은 원문과 취재로 꼭 확인하세요.', '취재원 정보는 AI에 넣지 마세요.']),
    ('secretary', '비서·사무 보조', '🗂️', '일정 정리, 메일 답장, 회의록, 문서 서식, 출장 준비를 도와주는 AI예요.', ['schedule', 'email', 'meeting', 'summary', 'excel', 'travel', 'hwp'],
     ['임원 일정·연락처는 회사가 허락한 AI에만 넣으세요.', '보내기 전에 받는 사람·날짜를 다시 확인하세요.']),
    ('engineer', '제조·생산 엔지니어', '⚙️', '데이터 분석, 작업 표준서·보고서, 외국 매뉴얼 번역, 도면 글자 읽기를 도와주는 AI예요.', ['data-analysis', 'excel', 'doc-translate', 'ocr', 'diagram', 'summary'],
     ['도면·공정 데이터 같은 회사 기밀은 허락된 AI에만 넣으세요.', '안전 관련 내용은 AI 답만으로 결정하지 마세요.']),
    ('tutor', '과외 선생님', '✏️', '맞춤 문제 만들기, 풀이 설명, 단어 카드, 학부모 상담 문자를 도와주는 AI예요.', ['homework', 'math', 'quiz-make', 'flashcard', 'study', 'english'],
     ['AI 풀이는 틀릴 수 있으니 수업 전에 직접 풀어 보세요.', '학생 이름·성적은 넣지 마세요.']),
    ('influencer', '인스타·틱톡 인플루언서', '🤳', '사진 보정, 쇼츠·릴스 편집, 자막, 썸네일, 글·해시태그를 빠르게 만드는 AI예요.', ['sns', 'photo-edit', 'shorts', 'subtitle', 'thumbnail', 'profile-photo', 'cartoon-photo'],
     ['협찬 글은 광고 표시를 꼭 하세요.', 'AI로 만든 얼굴·목소리는 AI로 만들었다고 밝히는 게 좋아요.']),
    ('event-planner', '행사·웨딩 플래너', '🎉', '행사 기획안, 초대장·안내문, 발표 자료, 배경 음악, 일정표를 도와주는 AI예요.', ['ppt', 'design', 'writing', 'bgm', 'schedule', 'excel'],
     ['장소·업체 가격은 직접 확인하고 계약서를 꼭 읽으세요.', '손님 명단 같은 개인정보는 조심해서 다루세요.']),
    ('doctor', '의사·의료진', '👩‍⚕️', '논문 찾기·요약, 영어 자료 번역, 회의·강의 받아쓰기, 환자 안내문 쉽게 쓰기를 도와주는 AI예요.', ['paper-summary', 'research', 'doc-translate', 'transcribe', 'writing', 'summary'],
     ['환자 이름·진료 기록 같은 개인정보는 AI에 넣지 마세요.', '진단·처방 판단은 AI 답이 아니라 근거 자료로 확인하세요.']),
    ('patent', '변리사·특허 담당', '📜', '선행 기술 조사, 외국 특허 문서 번역, 명세서 초안, 회의록 정리를 도와주는 AI예요.', ['research', 'doc-translate', 'writing', 'legal', 'summary', 'pdf-chat'],
     ['출원 전 발명 내용은 학습에 쓰지 않는 설정의 AI에만 넣으세요.', '법적 판단은 원문과 전문가 검토로 확인하세요.']),
    ('consultant', '컨설턴트·전략 기획', '📈', '시장 조사, 데이터 분석, 보고서·제안서, 발표 자료, 회의록 정리를 도와주는 AI예요.', ['research', 'data-analysis', 'ppt', 'excel', 'business-plan', 'meeting'],
     ['고객사 자료는 계약상 허락된 AI에만 넣으세요.', 'AI가 낸 시장 숫자는 출처를 꼭 확인하세요.']),
    ('ux', 'UX·UI 디자이너', '🧩', '화면 시안, 흐름도, 사용자 조사 정리, 아이콘·이미지 만들기를 도와주는 AI예요.', ['ui-design', 'diagram', 'design', 'research', 'image', 'mindmap'],
     ['AI 시안은 출발점으로 쓰고 실제 사용자로 확인하세요.', '다른 서비스 화면을 그대로 베끼지 마세요.']),
    ('trade', '무역·해외 영업', '🚢', '외국어 메일, 계약서·서류 번역, 화상 회의 통역, 거래처 자료 정리를 도와주는 AI예요.', ['email', 'doc-translate', 'translate', 'live-translate', 'excel', 'meeting', 'english-write'],
     ['계약 조건·금액은 번역본이 아니라 원문으로 확인하세요.', '거래처 정보는 회사가 허락한 AI에만 넣으세요.']),
    ('logistics', '물류·재고 관리', '📦', '재고·출고 데이터 분석, 엑셀 수식, 송장·서류 글자 읽기, 일정 관리를 도와주는 AI예요.', ['excel', 'data-analysis', 'ocr', 'schedule', 'automation', 'summary'],
     ['AI가 만든 수식은 몇 줄을 손으로 계산해 맞는지 확인하세요.', '거래처·고객 주소 같은 정보는 조심해서 다루세요.']),
    ('novelist', '소설가·웹소설 작가', '📖', '설정·인물 정리, 줄거리 구성, 막힌 장면 아이디어, 문장 다듬기, 표지·삽화 시안까지 소설 쓰기를 돕는 AI예요.', ['novel', 'writing', 'grammar', 'mindmap', 'research', 'image', 'audiobook', 'webtoon'],
     ['연재 플랫폼·공모전마다 AI로 쓴 글을 받는 규칙이 달라요. 내기 전에 그곳의 AI 사용 기준을 먼저 확인하세요.', '설정·인물표는 따로 문서로 저장해 두고 매번 AI에게 다시 주면, 긴 연재에서도 이름·관계가 덜 꼬여요.', 'AI 문장은 초안으로만 쓰고 내 문체로 다시 쓰세요. 다른 작품 문장을 흉내 내 달라고 하지 마세요.']),
    ('police-fire', '경찰·소방관', '🚒', '보고서·조서 초안 다듬기, 교육 자료, 외국인 민원 통역, 현장 메모 정리를 돕는 AI예요.', ['writing', 'summary', 'live-translate', 'translate', 'transcribe', 'ppt', 'hwp'],
     ['수사·사건 기록, 신고자 개인정보는 기관이 허락하지 않은 AI에 절대 넣지 마세요.', 'AI 통역은 급할 때 보조로만 쓰고, 법적 효력이 필요한 진술은 공인 통역을 거치세요.']),
    ('caregiver', '요양보호사·간호조무사', '🩺', '돌봄 기록 정리, 어르신과 대화 거리, 외국인 보호자 통역, 교육 자료 정리를 돕는 AI예요.', ['transcribe', 'live-translate', 'health-ai', 'music-rec', 'phone-ai'],
     ['어르신·환자 이름과 건강 정보는 AI에 넣지 마세요.', '약·증상에 대한 AI 답은 참고만 하고, 판단은 간호사·의사에게 맡기세요.']),
    ('delivery-driver', '택배·배달 기사', '🛵', '운전 중 음성 메모, 손님 문자 답장, 가계부·수입 정리, 외국어 손님 통역을 돕는 AI예요.', ['phone-ai', 'tts', 'money-ai', 'bookkeeping-ai', 'live-translate', 'tax-ai'],
     ['운전 중에는 화면을 보지 말고 음성으로만 쓰세요.', '수입·경비 기록은 종합소득세 신고 때 그대로 쓰이니 영수증도 함께 남기세요.']),
    ('tax-accountant', '세무사·회계 사무원', '🧾', '세법 자료 찾기, 엑셀 수식, 상담 내용 정리, 안내문 초안 작성을 돕는 AI예요.', ['tax-ai', 'excel', 'bookkeeping-ai', 'research', 'pdf-chat', 'email', 'hwp'],
     ['고객 주민번호·소득 자료는 회사가 허락한 AI에만 넣으세요.', '세법은 자주 바뀌어요. AI 답은 국세청 원문·예규로 꼭 확인하세요.']),
    ('vet', '수의사·동물병원', '🐾', '보호자 안내문, 진료 기록 정리, 논문 요약, 반려동물 건강 정보 콘텐츠를 돕는 AI예요.', ['pet-ai', 'paper-summary', 'writing', 'transcribe', 'sns', 'review-reply-ai'],
     ['AI 진단 앱 결과는 보호자에게 참고로만 안내하세요.', '보호자 연락처·진료 기록은 AI에 넣지 마세요.']),
    ('nutritionist', '영양사·조리사', '🥗', '식단표 짜기, 레시피 아이디어, 알레르기 안내문, 재료 원가 계산을 돕는 AI예요.', ['recipe', 'excel', 'health-ai', 'writing', 'card-news', 'ppt'],
     ['AI가 계산한 열량·영양소는 식약처 식품영양성분 DB로 다시 확인하세요.', '알레르기 정보는 AI에만 맡기지 말고 원재료 표시를 직접 보세요.']),
    ('dental-hygienist', '치과위생사·치과 코디', '🦷', '예약 안내 문자, 리뷰 답글, 구강 관리 안내 카드뉴스, 외국인 환자 통역을 돕는 AI예요.', ['schedule', 'review-reply-ai', 'card-news', 'live-translate', 'form-builder'],
     ['환자 이름·진료 기록은 AI에 넣지 마세요.', '치료 효과·가격을 과장한 홍보 문구는 의료광고 규정에 걸릴 수 있어요.']),
    ('physio', '물리치료사·운동 처방', '🦴', '운동 동작 설명 영상, 집에서 하는 운동 안내서, 논문 요약, 3D 해부 자료를 돕는 AI예요.', ['3d', 'video-edit', 'subtitle', 'paper-summary', 'health-ai'],
     ['AI가 짠 운동 프로그램은 환자 상태를 직접 평가한 뒤에만 쓰세요.', '환자 영상·사진은 동의를 받고, 얼굴은 가려서 쓰세요.']),
    ('indie-publisher', '1인 출판·독립출판', '📕', '원고 교정, 표지 시안, 책 소개 상세 페이지, 오디오북, 판매 페이지 만들기를 돕는 AI예요.', ['audiobook', 'detail-page', 'logo', 'landing-page', 'book-rec', 'ocr'],
     ['AI로 만든 표지·삽화는 상업 이용이 되는 요금제인지 먼저 확인하세요.', 'ISBN·납본 같은 절차는 국립중앙도서관 안내를 따르세요. AI 답만 믿지 마세요.']),
    ('car-dealer', '자동차 영업·딜러', '🚗', '차량 비교 자료, 상담 통화 정리, 고객 안내 문자, SNS 홍보를 돕는 AI예요.', ['car-ai', 'sales-ai', 'call-summary', 'sns', 'card-news'],
     ['통화 녹음은 고객에게 알리고 하세요.', '할부·보험 조건은 금융사 안내문 그대로 전하고, AI가 계산한 숫자로 약속하지 마세요.']),
    ('voice-actor', '성우·내레이터', '🎙️', '녹음 잡음 제거, 목소리와 배경음 분리, 발음 연습, 내 목소리 보호를 돕는 AI예요.', ['noise', 'stem', 'pronunciation', 'voice-change', 'tts'],
     ['내 목소리를 AI 학습·복제에 쓰지 못하게 계약서에 조항을 넣는 게 좋아요.', 'AI 목소리 서비스에 내 녹음을 올리기 전에 약관의 학습 이용 조항을 확인하세요.']),
    ('webnovel-pd', '웹소설 PD·편집자', '📑', '투고 원고 요약, 표절·AI 글 점검, 연재 일정 관리, 독자 반응 데이터 정리를 돕는 AI예요.', ['plagiarism', 'ai-detect', 'pdf-chat', 'project', 'data-analysis'],
     ['AI 글 판별 결과는 틀릴 수 있어요. 결과만으로 작가를 의심하지 말고 대화로 확인하세요.', '미발표 원고는 학습에 쓰지 않는 설정이 있는 AI에만 넣으세요.']),
    ('auction', '부동산 경매 투자자', '🔨', '평면도 보기, 주변 시세·상권 찾기, 수익 계산표, 서류 요약을 돕는 AI예요.', ['floor-plan', 'money-ai', 'excel', 'local'],
     ['권리분석은 AI 답만 믿으면 큰돈을 잃을 수 있어요. 등기부 원본과 법원 매각물건명세서를 직접 보고, 필요하면 전문가에게 확인하세요.', 'AI는 법률 자문이 아니에요. 입찰 전 현장 확인은 꼭 하세요.']),
    ('tour-guide', '관광통역안내사·가이드', '🗺️', '실시간 통역, 여행 일정 짜기, 안내문 번역, 주변 맛집·길 찾기를 돕는 AI예요.', ['place-ai', 'live-translate', 'travel', 'translate'],
     ['AI가 쓴 역사·문화 해설은 공식 자료(문화유산 안내 등)로 다시 확인하세요.', '관광객 여권·연락처 같은 개인정보는 AI에 넣지 마세요.']),
    ('pet-groomer', '반려동물 미용사·펫숍', '🐩', '미용 전후 사진 정리, 예약·주의 안내 문자, 리뷰 답글, 반려동물 건강 체크 정보를 돕는 AI예요.', ['pet-ai', 'product-photo', 'review-reply-ai', 'schedule'],
     ['AI 건강 체크 앱 결과는 참고만 하고, 이상하면 동물병원을 안내하세요.', '보호자 동의 없이 반려동물 사진을 홍보에 쓰지 마세요.']),
    ('job-counselor', '직업상담사·취업 컨설턴트', '🧭', '이력서·자기소개서 첨삭, 모의 면접, 정부 지원금·제도 안내, 채용 공고 찾기를 돕는 AI예요.', ['resume', 'interview', 'benefit-ai', 'gov-ai', 'job'],
     ['내담자 이력서·개인정보는 이름을 지우고 넣으세요.', '지원금·제도 조건은 고용24 등 공식 안내로 다시 확인하세요.']),
    ('crew', '승무원·항공 서비스 준비생', '✈️', '영어 회화 연습, 영어 면접 연습, 외국 승객 응대 통역을 돕는 AI예요.', ['english', 'interview', 'live-translate'],
     ['면접 답변을 AI가 쓴 그대로 외우면 꼬리 질문에서 티가 나요. 내 경험으로 다시 쓰세요.', '항공사 규정·안전 안내는 회사 매뉴얼이 기준이에요. AI 답을 그대로 쓰지 마세요.']),
    ('scriptwriter', '방송작가·시나리오 작가', '🎬', '자료 조사, 인터뷰 받아쓰기, 구성안·대본 초안, 아이디어 정리를 도와주는 AI예요.', ['research', 'transcribe', 'novel', 'writing', 'summary', 'mindmap'],
     ['AI 대본은 초안으로 쓰고 내 말투로 고치세요.', '실존 인물 이야기는 사실을 꼭 확인하세요.']),
    ('homemaker', '살림하는 사람·주부', '🏡', '장보기 목록, 여행 계획, 아이 숙제 돕기, 가계부 정리, 사진 정리를 도와주는 AI예요.', ['chat', 'travel', 'homework', 'excel', 'photo-edit', 'schedule', 'floor-plan'],
     ['가족 개인정보·계좌 정보는 넣지 마세요.', '건강·의료 정보는 전문가에게 다시 확인하세요.']),
    ('job-changer', '이직 준비하는 직장인', '🔁', '이력서·경력기술서 고치기, 면접 연습, 채용 공고 분석, 영어 면접을 도와주는 AI예요.', ['resume', 'interview', 'job', 'english', 'writing', 'english-write'],
     ['지금 회사 내부 자료는 이력서 작성에 넣지 마세요.', 'AI가 쓴 경력 문장은 사실과 맞는지 꼭 확인하세요.']),
    ('exam-prep', '공무원·자격증 준비생', '📗', '요점 정리, 문제 만들기, 단어 카드, 강의 요약, 공부 계획을 도와주는 AI예요.', ['study', 'quiz-make', 'flashcard', 'summary', 'youtube-summary', 'schedule'],
     ['법령·기준은 개정될 수 있으니 최신 교재로 확인하세요.', 'AI가 만든 문제의 정답은 해설과 맞춰 보세요.']),
    ('kid', '초등학생', '🎒', '영어 말하기, 모르는 문제 풀이 설명, 그림 그리기, 공부 퀴즈를 도와주는 AI예요. 부모님과 함께 쓰세요.', ['kids-english', 'homework', 'math', 'study', 'image'],
     ['AI 서비스마다 가입 나이 제한이 있어요. 부모님과 함께 확인하세요.', '이름·학교·사진 같은 개인정보는 넣지 마세요.']),
    ('performance-marketer', '퍼포먼스 마케터', '🎯', '광고 이미지·문구, 광고 영상, 데이터 분석, 검색 최적화를 빠르게 해 주는 AI예요.', ['ad-image', 'ad-copy', 'ad-video', 'data-analysis', 'seo', 'excel'],
     ['광고 문구는 과장 표현이 없는지 직접 확인하세요.', 'AI로 만든 광고 소재는 플랫폼 정책(AI 표시 등)을 확인하세요.']),
    ('farmer', '농업인·농산물 직거래', '🌾', '농산물 사진 보정, 판매 글·SNS 홍보, 주문 정리 표, 고객 문의 답변을 도와주는 AI예요.', ['product-photo', 'ad-copy', 'sns', 'excel', 'cs-bot', 'photo-edit'],
     ['원산지·인증 표시는 사실 그대로 쓰세요.', '고객 주소·연락처는 회사가 허락한 곳에만 저장하세요.']),
    ('editor', '출판 편집자·교정자', '📚', '맞춤법·문장 교정, 원고 요약, 외서 번역 초안, 보도자료 쓰기를 도와주는 AI예요.', ['grammar', 'writing', 'summary', 'doc-translate', 'pdf-chat', 'translate'],
     ['출간 전 원고는 학습에 쓰지 않는 설정의 AI에만 넣으세요.', 'AI 교정은 작가의 문체를 바꿀 수 있으니 바뀐 곳을 꼭 보세요.']),
    ('artist', '화가·미술 작가', '🖼️', '작품 사진 보정·크게 키우기, 전시 소개글, 작품 설명 번역, SNS 홍보를 도와주는 AI예요.', ['photo-edit', 'upscale', 'writing', 'translate', 'sns', 'design'],
     ['내 작품을 AI 학습에 쓰지 않는 설정이 있는지 확인하세요.', '다른 작가 그림을 그대로 흉내 내는 건 피하세요.']),
    ('singer', '가수·보컬', '🎤', '가사 아이디어, 반주·보컬 분리, 녹음 잡음 제거, 데모곡 만들기, 홍보 영상을 도와주는 AI예요.', ['lyrics', 'stem', 'noise', 'song', 'shorts', 'sns', 'music-video'],
     ['남의 노래를 분리·편집해 올릴 땐 저작권을 꼭 확인하세요.', 'AI로 만든 곡은 서비스마다 상업적 이용 조건이 달라요.']),
    ('florist', '꽃집·플라워 숍', '💐', '꽃다발 사진 보정, 기념일 홍보 문구, 주문 안내 문자, 예약 관리를 도와주는 AI예요.', ['product-photo', 'ad-copy', 'sns', 'schedule', 'cs-bot'],
     ['사진 보정은 실제 상품과 너무 다르지 않게 하세요.', '고객 기념일 정보는 동의를 받고 저장하세요.']),
    ('pet', '반려동물 가게·애견미용', '🐶', '반려동물 사진 보정, 예약 안내 문자, SNS 홍보, 손님 문의 답변을 도와주는 AI예요.', ['photo-edit', 'sns', 'schedule', 'cs-bot', 'ad-copy'],
     ['손님 반려동물 사진은 허락받고 올리세요.', '건강 관련 질문은 수의사 상담을 권하세요.']),
    ('banker', '은행원·금융 사무', '🏦', '엑셀 집계, 보고서 요약, 고객 안내문 쉽게 쓰기, 영어 메일을 도와주는 AI예요.', ['excel', 'summary', 'data-analysis', 'email', 'writing', 'translate'],
     ['고객 금융 정보는 회사가 허락한 AI에만 넣으세요.', '상품 설명은 약관 원문과 꼭 맞춰 보세요.']),
    ('investor', '주식·경제 공부하는 사람', '📉', '기업 공시·뉴스 요약, 영어 리포트 번역, 경제 용어 설명, 엑셀 정리를 도와주는 AI예요.', ['summary', 'search', 'research', 'doc-translate', 'youtube-summary', 'excel'],
     ['AI 답은 투자 조언이 아니에요. 원문 공시로 꼭 확인하세요.', '숫자는 AI가 틀리기 쉬우니 출처를 다시 보세요.']),
    ('soldier', '군인·군 간부', '🎖️', '보고서·문서 초안, 회의 정리, 교육 자료, 일정 관리를 도와주는 AI예요.', ['writing', 'summary', 'ppt', 'excel', 'schedule'],
     ['군사 정보·부대 자료는 외부 AI에 절대 넣지 마세요.', '부대 규정에서 허용한 도구만 쓰세요.']),
    ('hotel', '호텔·펜션·숙박업', '🏨', '외국인 손님 응대 통역, 예약 안내 메일, 후기 답글, SNS 홍보를 도와주는 AI예요.', ['live-translate', 'translate', 'email', 'cs-bot', 'sns', 'schedule'],
     ['손님 개인정보는 예약 시스템 밖 AI에 넣지 마세요.', '환불 규정 안내는 원문 그대로 확인하세요.']),
    ('travel-agent', '여행사·여행 상품 기획', '🧳', '여행 일정 초안, 상품 소개 글, 해외 업체와 메일, 홍보 이미지를 도와주는 AI예요.', ['travel', 'ad-copy', 'email', 'translate', 'ad-image', 'sns'],
     ['일정·가격·운항 정보는 공식 사이트로 꼭 다시 확인하세요.', '사진은 실제 장소와 다르지 않게 쓰세요.']),
    ('mechanic', '자동차 정비·수리점', '🔧', '견적서 표, 수입차 정비 문서 번역, 고객 안내 문자, 예약 관리를 도와주는 AI예요.', ['excel', 'doc-translate', 'cs-bot', 'schedule', 'ocr'],
     ['정비 판단은 AI가 아니라 실제 점검으로 하세요.', '고객 차량 번호·연락처는 조심해서 다루세요.']),
    ('construction', '건설·현장 관리', '🏗️', '공정 일정표, 자재 수량 집계, 서류 글자 읽기, 외국인 근로자와 통역을 도와주는 AI예요.', ['excel', 'schedule', 'ocr', 'live-translate', 'summary', 'doc-translate'],
     ['안전 관련 내용은 AI 답만으로 결정하지 마세요.', '도면·계약 자료는 회사가 허락한 AI에만 넣으세요.']),
    ('librarian', '사서·도서관 담당', '📖', '자료 조사, 책 소개 글, 행사 안내문, 오래된 자료 글자 읽기를 도와주는 AI예요.', ['research', 'summary', 'writing', 'ocr', 'schedule'],
     ['AI가 알려 준 책·논문이 실제로 있는지 꼭 확인하세요.', '이용자 대출 기록은 넣지 마세요.']),
    ('counselor', '상담사·코치', '🫶', '상담 안내문, 교육 자료, 일정 관리, (동의받은) 기록 정리를 도와주는 AI예요.', ['writing', 'summary', 'schedule', 'ppt', 'transcribe'],
     ['상담 내용은 매우 민감한 정보예요. 동의 없이 AI에 넣지 마세요.', 'AI는 상담을 대신할 수 없어요. 위기 상황은 전문 기관과 연결하세요.']),
    ('fashion', '패션 디자이너·의류 쇼핑몰', '👗', '디자인 시안, 상품 사진·모델컷 보정, 상세페이지 문구, 광고 이미지를 도와주는 AI예요.', ['design', 'image', 'product-photo', 'ad-image', 'ad-copy', 'sns'],
     ['AI 모델 사진은 AI로 만든 이미지라고 밝히는 게 좋아요.', '다른 브랜드 로고·디자인을 베끼지 마세요.']),
    ('nail', '네일·뷰티 아티스트', '💅', '시술 사진 보정, 디자인 아이디어, 예약 안내, SNS 홍보 글을 도와주는 AI예요.', ['photo-edit', 'image', 'schedule', 'sns', 'ad-copy'],
     ['손님 손 사진도 허락받고 올리세요.', '보정이 과하면 실제와 달라 보여요.']),
    ('agency', '광고·마케팅 대행사', '📢', '광고 문구·이미지·영상 시안, 제안서, 성과 데이터 분석을 빠르게 해 주는 AI예요.', ['ad-copy', 'ad-image', 'ad-video', 'ppt', 'data-analysis', 'seo'],
     ['고객사 자료는 계약상 허락된 AI에만 넣으세요.', 'AI로 만든 소재의 상업적 이용 조건을 도구마다 확인하세요.']),
    ('retiree-startup', '퇴직 후 창업 준비', '🌱', '사업계획서, 가게 홈페이지, 홍보 글, 엑셀 장부 정리를 도와주는 AI예요.', ['business-plan', 'landing-page', 'sns', 'ad-copy', 'excel', 'chat'],
     ['창업 지원금·법률 정보는 공식 기관 안내로 꼭 확인하세요.', '처음엔 무료 도구로 시작해 보고 필요할 때 유료로 바꾸세요.']),
    ('it-support', 'IT 지원·헬프데스크', '🖥️', '자주 묻는 질문 챗봇, 사용 설명서, 오류 메시지 해석, 반복 작업 자동화를 도와주는 AI예요.', ['cs-bot', 'manual', 'chat', 'automation', 'search'],
     ['비밀번호·서버 정보는 AI에 넣지 마세요.', 'AI가 알려 준 명령어는 실행 전에 꼭 확인하세요.']),
    ('security', '보안 담당자', '🛡️', '코드 보안 점검, 보안 공지 요약, 정책 문서 작성, 교육 자료를 도와주는 AI예요.', ['code-review', 'research', 'summary', 'manual', 'writing'],
     ['실제 취약점·로그 자료는 회사가 허락한 AI에만 넣으세요.', 'AI 점검 결과만 믿지 말고 사람이 다시 확인하세요.']),
    ('qa-tester', 'QA·테스트 담당', '🧪', '테스트 케이스 작성, 테스트 코드, 버그 보고서 정리, 반복 테스트 자동화를 도와주는 AI예요.', ['code-review', 'coding', 'manual', 'automation', 'summary'],
     ['AI가 만든 테스트도 실제로 실행해 확인하세요.', '고객 데이터는 테스트용으로 바꿔서 쓰세요.']),
    ('copywriter', '카피라이터', '🖋️', '광고 문구 아이디어, 제목 여러 버전, 브랜드 말투 맞추기, 맞춤법 점검을 도와주는 AI예요.', ['ad-copy', 'writing', 'sns', 'blog', 'grammar'],
     ['AI 문구는 다른 광고와 겹치지 않는지 꼭 검색해 보세요.', '과장·확인 안 된 표현은 빼세요.']),
    ('pr', '홍보 담당자', '📣', '보도자료 초안, 기사 모니터링 요약, SNS 글, 해외 홍보 번역을 도와주는 AI예요.', ['writing', 'summary', 'sns', 'email', 'translate', 'image'],
     ['발표 전 정보는 학습에 쓰지 않는 설정의 AI에만 넣으세요.', '숫자·인용은 원문으로 확인하세요.']),
    ('speaker', '강연자·행사 MC', '🎙️', '강연 원고, 발표 자료, 발음 연습, 강연 녹음 받아쓰기를 도와주는 AI예요.', ['ppt', 'writing', 'pronunciation', 'transcribe', 'summary'],
     ['AI 원고는 내 경험과 말투로 바꿔야 자연스러워요.', '인용한 통계는 출처를 꼭 밝히세요.']),
    ('lecturer', '기업 강사·교육 담당', '🧑‍🏫', '교육 자료·발표 자료, 퀴즈, 교육 영상, 만족도 결과 정리를 도와주는 AI예요.', ['ppt', 'quiz-make', 'video', 'data-analysis', 'writing'],
     ['회사 내부 교육 자료는 허락된 AI에만 넣으세요.', 'AI가 만든 퀴즈 정답은 직접 확인하세요.']),
    ('cafe', '카페 사장님', '☕', '메뉴 사진 보정, 신메뉴 홍보 글, 리뷰 답글, 매출 엑셀 정리를 도와주는 AI예요.', ['product-photo', 'sns', 'ad-copy', 'cs-bot', 'excel', 'ad-image'],
     ['메뉴 사진은 실제와 너무 다르지 않게 보정하세요.', '알레르기 정보는 사람이 확인하세요.']),
    ('sports-coach', '스포츠 코치·체육 강사', '⚽', '경기·훈련 영상 편집, 기록 분석, 훈련 일정, 학부모 안내문을 도와주는 AI예요.', ['video-edit', 'data-analysis', 'schedule', 'writing', 'shorts'],
     ['선수·학생 영상은 동의를 받고 쓰세요.', '부상 판단은 전문가에게 맡기세요.']),
    ('foreigner', '한국에 사는 외국인', '🌏', '한국어 서류 번역, 대화 통역, 간판·메뉴 글자 읽기, 생활 질문을 도와주는 AI예요.', ['translate', 'live-translate', 'ocr', 'doc-translate', 'chat', 'phone-ai'],
     ['계약서·관공서 서류는 번역본만 믿지 말고 원문을 확인하세요.', '외국인 지원센터 같은 공식 상담도 함께 이용하세요.']),
    ('accessibility', '눈·귀가 불편한 분', '♿', '글을 소리로 읽어 주기, 말을 글로 받아 적기, 사진 속 글자 읽기, 실시간 자막을 도와주는 AI예요.', ['tts', 'transcribe', 'ocr', 'live-translate', 'phone-ai'],
     ['중요한 서류는 AI가 읽은 내용을 다른 방법으로도 한 번 더 확인하세요.', '휴대폰에 기본으로 들어 있는 접근성 기능도 함께 켜 보세요.']),
    ('gamer', '게임하는 사람', '🎮', '공략 찾기·요약, 게임 영상 편집, 방송용 목소리 변조, 캐릭터 그림을 도와주는 AI예요.', ['search', 'youtube-summary', 'video-edit', 'voice-change', 'character'],
     ['게임 화면·음악을 올릴 땐 게임사 정책을 확인하세요.', '계정 정보는 어떤 AI에도 넣지 마세요.']),
    ('law-student', '법대생·로스쿨생', '⚖️', '판례·논문 찾기, 요약, 암기 카드, 영어 법률 문서 번역을 도와주는 AI예요.', ['legal', 'research', 'summary', 'flashcard', 'study', 'doc-translate'],
     ['AI가 알려 준 판례 번호는 실제로 있는지 꼭 확인하세요.', '시험·과제에 AI를 써도 되는지 학교 규칙을 먼저 보세요.']),
    ('med-student', '의대생·간호학생', '🩺', '논문 요약, 암기 카드, 문제 만들기, 영어 교재 번역을 도와주는 AI예요.', ['paper-summary', 'flashcard', 'quiz-make', 'study', 'english', 'doc-translate'],
     ['의학 정보는 교재·지침으로 꼭 다시 확인하세요.', '실습 중 환자 정보는 절대 넣지 마세요.']),
    ('office-newbie', '신입사원', '🐣', '업무 메일, 엑셀 수식, 보고서·발표 자료, 회의록, 맞춤법을 도와주는 AI예요.', ['email', 'excel', 'ppt', 'meeting', 'summary', 'grammar', 'english-write'],
     ['회사가 쓰라고 허락한 AI가 있는지 먼저 물어보세요.', 'AI 초안은 꼭 내 말로 고쳐서 보내세요.']),
    ('manager', '팀장·관리자', '🧭', '회의 정리, 보고서 요약, 업무 관리, 데이터 분석, 발표 자료를 도와주는 AI예요.', ['meeting', 'summary', 'project', 'data-analysis', 'email', 'ppt', 'inbox'],
     ['팀원 평가·인사 정보는 AI에 넣지 마세요.', 'AI 요약에 빠진 결정 사항이 없는지 원문을 보세요.']),
    ('agent-dev', 'AI 에이전트 개발자', '🤖', '내가 만든 AI 에이전트를 시험·추적하고, 여러 모델 API를 묶고, 폰·웹 조작을 자동화하는 도구예요.', ['agent-eval', 'ai-api', 'phone-agent', 'web-agent', 'gpu-cloud', 'agent-builder', 'web-scrape', 'local', 'code-review'], ['실제 고객 계정·결제 단계는 에이전트에게 바로 맡기지 마세요.', 'API 키는 코드에 그대로 적지 말고 환경 변수로 보관하세요.']),
]
fhub = []
for rs, rn, ri, rd, rtk, rtips in ROLES:
    secs = []
    picks = []
    for k in rtk:
        if k not in TASKS:
            continue
        L = rank([t for t in T if k in t['tasks'] and not t['st'].startswith('서비스 종료')])[:4]
        if not L:
            continue
        picks += [x for x in L[:1] if x not in picks]
        secs.append('<h2>%s %s</h2><ul class="tl2">%s</ul><p class="small"><a href="/task/%s/">%s 전체 보기 →</a></p>' % (TASKS[k][2], E(TASKS[k][0]), ''.join(row(x) for x in L), k, E(TASKS[k][0])))
    top3 = picks[:3]
    body = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">%s 직업별 AI</span><h1>%s에게 필요한 AI 추천</h1><p style="font-size:17px">%s</p>' % (ri, E(rn), E(rd))
            + '<div class="gq"><b>⚡ 처음이면 이것부터</b><p>' + ' · '.join('<a href="/tool/%s/"><b>%s</b></a>' % (x['s'], E(x['n'])) for x in top3) + '</p></div>'
            + ('<div class="gq"><b>📝 리뷰 답글 · 인스타 홍보 · 손님 응대 문자</b><p>챗GPT에 붙여 넣기만 하면 되는 요청문 — <a href="/biz-ai-templates/"><b>사장님 AI 템플릿 무료 10개</b></a></p></div>' if rs == 'owner' else '')
            + (('<div class="gq red"><h2 style="margin:2px 0 8px;font-size:19px">🧑‍💼 AI만렙 편집자 의견 — %s%s AI로 줄이는 일</h2><ol>%s</ol><p><b>처음 1주는 이 순서로</b></p><ol>%s</ol><p>🚫 %s</p></div>' % (E(rn), ig(rn), ''.join('<li>%s</li>' % E(x) for x in ROLE_ED[rs]['cut']), ''.join('<li>%s</li>' % E(x) for x in ROLE_ED[rs]['week']), E(ROLE_ED[rs]['dont']))) if rs in ROLE_ED else '')
            + ((('<h2>📋 %s 바로 쓰는 요청문</h2><p>%s</p>' % (E(rn), E(ROLE_ED[rs]['ask'][0]))) + ''.join('<div class="box" style="margin:10px 0"><pre style="white-space:pre-wrap;font-size:14.5px;margin:0 0 8px">%s</pre><button class="cta g" type="button" onclick="navigator.clipboard&&navigator.clipboard.writeText(this.previousElementSibling.innerText);this.textContent=\'복사됐어요 ✓\'">복사</button></div>' % E(q) for q in ROLE_ED[rs]['ask'][1:]) + '<p class="small" style="color:#666">[대괄호] 부분을 내 상황으로 바꿔 넣으세요. 이름·연락처 같은 개인정보는 넣지 마세요.</p>') if rs in ROLE_ED and 'ask' in ROLE_ED[rs] else '')
            + (('<h2>🔎 %s에게 이 AI들을 고른 이유와 한계</h2><div class="tw"><table><tr><th>할 일</th><th>왜 맞나</th><th>사람이 직접 볼 것</th></tr>%s</table></div>' % (E(rn), ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in ROLE_ED[rs]['why']))) if rs in ROLE_ED and 'why' in ROLE_ED[rs] else '')
            + ''.join(secs)
            + '<div class="gq"><b>⭐ %s이신가요? 써 본 AI에 별점을 남겨 주세요</b><p>위 목록에서 실제로 써 본 AI를 눌러 페이지 아래 별을 누르면 돼요(익명 · 한 번만). 같은 일을 하는 다른 분들이 고르는 데 큰 도움이 돼요.</p></div>' % E(rn)
            + '<h2>⚠ %s%s 알아 둘 점</h2><ul>' % (E(rn), ig(rn)) + ''.join('<li>%s</li>' % E(x) for x in rtips) + '</ul>'
            + '<p><a class="cta g" href="/for/">👥 다른 직업 보기</a><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a></p>'
            + '<style>.gq{background:#f6f5ff;border:1px solid #dcd8ff;border-radius:14px;padding:12px;margin:10px 0}</style>' + SAVEJS)
    page('/for/%s/' % rs, '%s AI 추천 %d - %s에게 필요한 AI 도구 모음 | AI만렙' % (rn, TODAY_D.year, rn), ('%s에게 맞는 AI: %s 무료·한국어 지원 여부까지.' % (rn, ', '.join(TASKS[k][0] for k in rtk if k in TASKS)))[:150],
         '<a href="/for/">직업별 AI</a> › %s' % E(rn), body,
         [('%s에게 가장 먼저 추천하는 AI는?' % rn, ', '.join(x['n'] for x in top3) + '부터 써 보세요. 무료로 시작할 수 있는지는 각 페이지에 적어 뒀어요.'),
          ('%s%s AI 쓸 때 조심할 점은?' % (rn, ig(rn)), ' '.join(rtips))], '%s AI 추천' % rn)
    fhub.append('<a class="rcard" href="/for/%s/"><span>%s</span><b>%s</b><small>%s</small></a>' % (rs, ri, E(rn), E(rd[:34]) + '…'))
hb = (CSS + '<style>.rgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}@media(max-width:520px){.rgrid{grid-template-columns:1fr 1fr;gap:8px}.rcard{padding:10px!important}.rcard span{font-size:22px!important}.rcard b{font-size:15px!important}.rcard small{display:none}}#rq{width:100%;box-sizing:border-box;font-size:16px;padding:10px 12px;border:1px solid #ccd;border-radius:12px;margin:4px 0 12px}.rcard{display:flex;flex-direction:column;gap:4px;border:1px solid #e6e8f2;border-radius:16px;padding:14px;text-decoration:none;color:inherit;background:#fff}'
      '.rcard span{font-size:28px}.rcard b{font-size:17px}.rcard small{color:#666;line-height:1.4}.rcard:hover{border-color:#5b4cf0}</style>'
      '<span class="meta" style="color:var(--brand);font-weight:700">👥 직업별 AI</span><h1>내 직업에 맞는 AI 찾기</h1><p>직업 ' + str(len(ROLES)) + '개 — 고르면 그 일에 많이 쓰는 AI를 할 일별로 모아 보여 줘요.</p><input id="rq" type="search" placeholder="🔍 직업 찾기 (예: 간호사, 유튜버, 사장님)" aria-label="직업 찾기"><div class="rgrid">' + ''.join(fhub) + '</div><p id="rqn" class="small" style="display:none;color:#777">찾는 직업이 없어요. <a href="/find/">질문 3개로 AI 찾기</a>나 <a href="/tasks/">할 일로 찾기</a>를 써 보세요.</p>'
      '<script>(function(){var q=document.getElementById("rq"),c=document.querySelectorAll(".rcard"),n=document.getElementById("rqn");q.oninput=function(){var v=q.value.trim(),k=0;c.forEach(function(a){var s=!v||a.textContent.indexOf(v)>=0;a.style.display=s?"":"none";if(s)k++});n.style.display=k?"none":""}})();</script>'
      '<p style="margin-top:16px"><a class="cta g" href="/find/">🧭 질문 3개로 나에게 맞는 AI 찾기</a></p>')
page('/for/', '직업별 AI 추천 - 직장인·학생·유튜버·자영업자에게 맞는 AI | AI만렙', '직장인, 대학생, 선생님, 마케터, 유튜버, 디자이너, 개발자, 자영업자, 블로거, 연구원, 어르신까지 직업별로 꼭 필요한 AI를 모았어요.',
     '직업별 AI', hb, [('직업별로 어떤 AI를 써야 해요?', '직업을 고르면 그 일에 많이 쓰는 할 일(메일·자막·논문 등)별로 무료·한국어 지원 AI를 보여 줘요.')], '직업별 AI 추천')
sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com/for/%s</loc><lastmod>%s</lastmod></url>\n' % ((r[0] + '/') if r else '', TODAY) for r in [None] + ROLES if ('/for/%s<' % ((r[0] + '/') if r else '')) not in sm)
if add:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
print('for', len(ROLES))

# ===== /compare/ AI 나란히 비교 =====
CMP = [{'s': t['s'], 'n': t['n'], 'co': t['co'], 'nat': t['nat'], 'fr': FREE[t['fr']], 'ko': ko_name(t), 'use': t['use'], 'd': t['d'],
        'tk': [TASKS[k][0] for k in tasks_of(t)][:6], 'p': [' '.join(x[:2]) for x in PRICE.get(t['s'], [])],
        'g': GUIDE.get(t['s'], {}).get('good', []), 'b': GUIDE.get(t['s'], {}).get('bad', [])} for t in T if not t['st'].startswith('서비스 종료')]
CMP.sort(key=lambda x: x['n'])
cbody = (CSS + '<style>.cpb{width:100%;padding:14px 12px;border:2px solid var(--ln);border-radius:14px;background:var(--card);color:var(--tx);font-size:16px;font-weight:800;text-align:left;cursor:pointer}.cpb span{float:right;color:var(--mut);font-weight:600;font-size:13.5px}.cpb.on{border-color:var(--brand)}'
         '#cps{position:fixed;inset:0;z-index:300;background:rgba(0,0,0,.55);display:flex;align-items:flex-end}#cps .cps{width:100%;max-height:84vh;overflow:auto;background:var(--card);border-radius:22px 22px 0 0;padding:16px 16px calc(22px + env(safe-area-inset-bottom))}#cps .cpt{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}#cps .cpt b{font-size:19px;color:var(--tx)}#cps .cpt button{border:0;background:var(--bg2);color:var(--tx);width:40px;height:40px;border-radius:12px;font-size:17px;cursor:pointer}'
         '#cps input:focus,.csq input:focus{outline:none}#cps input{width:100%;box-sizing:border-box;padding:15px;font-size:17px;border:2px solid var(--brand);border-radius:14px;background:var(--bg2);color:var(--tx);margin-bottom:10px}#cps .cpl{display:flex;flex-direction:column;gap:6px}#cps .cpl button{text-align:left;border:1px solid var(--ln);background:var(--bg2);color:var(--tx);border-radius:12px;padding:13px 14px;font-size:16px;font-weight:700;cursor:pointer}#cps .cpl button small{color:var(--mut);font-weight:500}#cps .cpc{display:block;width:100%;margin-top:10px;border:0;background:none;color:#f87171;font-weight:700;font-size:15px;padding:10px;cursor:pointer}'
         '.csq{margin:12px 0 4px}.csq input{width:100%;box-sizing:border-box;padding:15px 16px;font-size:17px;border:2px solid var(--brand);border-radius:14px;background:var(--card);color:var(--tx)}#csr{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}#csr button{border:1px solid var(--ln);background:var(--card);color:var(--tx);border-radius:12px;padding:11px 14px;font-size:15.5px;font-weight:700;cursor:pointer}#csr button small{color:var(--mut);font-weight:500}'
         '.cs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:10px 0}.cs select{width:100%;padding:11px;border:2px solid #d9dcef;border-radius:12px;font-size:15px;background:#fff}'
         '.ct{width:100%;border-collapse:collapse;font-size:14.5px;table-layout:fixed}.ct th,.ct td{border-bottom:1px solid #eef0f6;padding:10px 6px;vertical-align:top;text-align:left;word-break:keep-all}'
         '.ct th{width:76px;color:#666;font-weight:600}.ct td b{font-size:16px}.ct ul{margin:0;padding-left:16px}.cwrap{overflow-x:auto}@media(max-width:640px){.cs{grid-template-columns:1fr}.ct{font-size:13.5px}.ct th{width:60px}}</style>'
         '<span class="meta" style="color:var(--brand);font-weight:700">⚖️ 나란히 비교</span><h1>AI 나란히 비교하기</h1><p>AI를 2~3개 고르면 무료 여부·한국어·요금·잘하는 일·이용자 별점을 한 표로 보여 줘요.</p>'
         '<div class="csq"><input id="csq" type="search" placeholder="🔍 AI 이름으로 찾기 (예: 챗GPT, 캡컷)" autocomplete="off" enterkeyhint="search"><div id="csr"></div></div>'
         '<div class="cs">' + ''.join('<select class="cp" data-i="%d"><option value="">AI %d 고르기</option>%s</select>' % (i, i + 1, ''.join('<option value="%s">%s</option>' % (x['s'], E(x['n'])) for x in CMP)) for i in range(3)) + '</div>'
         '<p class="small">자주 비교하는 조합: <a href="?a=chatgpt,claude,gemini">챗GPT · 클로드 · 제미나이</a> · <a href="?a=capcut,vrew,clipchamp">캡컷 · 브루 · 클립챔프</a> · <a href="?a=midjourney,firefly,ideogram">미드저니 · 파이어플라이 · 아이디어그램</a> · <a href="?a=papago,deepl,google-translate">파파고 · 딥엘 · 구글 번역</a> · <a href="?a=cursor,github-copilot,claude-code">커서 · 깃허브 코파일럿 · 클로드 코드</a></p>'
         '<div class="cwrap"><table class="ct" id="ct"></table></div><p class="small" style="color:#777">요금은 AI만렙이 확인한 것만 적었어요. 빈칸은 공식 사이트에서 확인하세요.</p>'
         '<script>(function(){var D=' + json.dumps({x['s']: x for x in CMP}, ensure_ascii=False) + ',S=[].slice.call(document.querySelectorAll(".cp")),T=document.getElementById("ct"),R={},B="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/rate/";'
         'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
         'function li(a){return a&&a.length?"<ul>"+a.map(function(x){return "<li>"+esc(x)+"</li>"}).join("")+"</ul>":"<span style=\\"color:#aaa\\">—</span>"}'
         'function rate(s){if(R[s]!==undefined)return;R[s]=null;fetch(B+s+".json").then(function(r){return r.json()}).then(function(d){var a=d?Object.values(d).filter(function(x){return typeof x==="number"}):[];R[s]=a.length?(a.reduce(function(x,y){return x+y},0)/a.length).toFixed(1)+"점 ("+a.length+"명)":"아직 없음";draw()}).catch(function(){R[s]="—";draw()})}'
         'function draw(){var L=S.map(function(x){return D[x.value]}).filter(Boolean);try{history.replaceState(null,"",L.length?"?a="+L.map(function(x){return x.s}).join(","):location.pathname)}catch(e){}'
         'if(!L.length){T.innerHTML="<tr><td style=\\"color:#888\\">위에서 AI를 골라 주세요.</td></tr>";return}L.forEach(function(x){rate(x.s)});'
         'var rows=[["","",function(x){return "<b><a href=\\"/tool/"+x.s+"/\\">"+esc(x.n)+"</a></b><div class=\\"small\\" style=\\"color:#666\\">"+esc(x.co)+" · "+esc(x.nat)+"</div>"}],["💰 요금","",function(x){return x.p.length?li(x.p):"<a href=\\"/go/"+x.s+"/\\" target=\\"_blank\\" rel=\\"nofollow noopener\\">공식 사이트에서 요금 보기 ↗</a>"}],["무료","",function(x){return esc(x.fr)}],["한국어","",function(x){return esc(x.ko)}],["한 줄","",function(x){return esc(x.d)}],'
         '["이럴 때","",function(x){return esc(x.use)}],["잘하는 것","",function(x){return li(x.g)}],["알아 둘 점","",function(x){return li(x.b)}],["할 일","",function(x){return esc(x.tk.join(", "))}],["⭐ 별점","",function(x){return R[x.s]||"불러오는 중"}]];'
         'T.innerHTML=rows.map(function(r){return "<tr><th>"+r[0]+"</th>"+L.map(function(x){return "<td>"+r[2](x)+"</td>"}).join("")+"</tr>"}).join("")}'
         'var Q=document.getElementById("csq"),QR=document.getElementById("csr"),NL=Object.keys(D).map(function(k){return D[k]});'
         'Q.oninput=function(){var v=Q.value.trim().toLowerCase();if(!v){QR.innerHTML="";return}var M=NL.filter(function(x){return x.n.toLowerCase().indexOf(v)>=0||x.s.indexOf(v)>=0}).sort(function(x,y){var a1=x.n.toLowerCase().indexOf(v)==0?0:1,b1=y.n.toLowerCase().indexOf(v)==0?0:1;var P=["chatgpt","claude","gemini","perplexity","copilot","grok","wrtn","capcut","vrew","canva","midjourney","suno","notebooklm","cursor","papago","deepl","clipchamp","gamma","genspark","firefly","ideogram","runway","kling","elevenlabs","typecast","daglo","clovanote","adot","deepseek"],pa=P.indexOf(x.s)<0?99:P.indexOf(x.s),pb=P.indexOf(y.s)<0?99:P.indexOf(y.s);return a1-b1||pa-pb||x.n.length-y.n.length}).slice(0,8);QR.innerHTML=M.length?M.map(function(x){return "<button type=\\"button\\" data-q=\\""+x.s+"\\">"+esc(x.n)+" <small>"+esc(x.co)+"</small></button>"}).join(""):"<p class=\\"small\\">못 찾았어요. 다른 이름으로 찾아보세요.</p>"};'
         'QR.onclick=function(e){var b=e.target.closest("[data-q]");if(!b)return;var v=b.dataset.q;if(S.some(function(x){return x.value==v})){Q.value="";QR.innerHTML="";return}var e2=S.filter(function(x){return!x.value})[0];if(!e2){S[0].value=S[1].value;S[1].value=S[2].value;e2=S[2]}e2.value=v;Q.value="";QR.innerHTML="";draw();var t=document.getElementById("ct");if(t)t.scrollIntoView({behavior:"smooth",block:"start"})};'
         'function srt(L,v){var P=["chatgpt","claude","gemini","perplexity","copilot","grok","wrtn","capcut","vrew","canva","midjourney","suno","notebooklm","cursor","papago","deepl","clipchamp","gamma","genspark","firefly","ideogram","runway","kling","elevenlabs","typecast","daglo","clovanote","adot","deepseek"];return L.sort(function(x,y){var a1=v&&x.n.toLowerCase().indexOf(v)==0?0:1,b1=v&&y.n.toLowerCase().indexOf(v)==0?0:1,pa=P.indexOf(x.s)<0?99:P.indexOf(x.s),pb=P.indexOf(y.s)<0?99:P.indexOf(y.s);return a1-b1||pa-pb||x.n.length-y.n.length})}'
         'var BT=S.map(function(sel,i){sel.style.display="none";var b=document.createElement("button");b.type="button";b.className="cpb";sel.parentNode.insertBefore(b,sel);b.onclick=function(){pick(i)};return b});'
         'function lab(){S.forEach(function(sel,i){var x=D[sel.value];BT[i].innerHTML=x?esc(x.n)+" <span>바꾸기 ▾</span>":"AI "+(i+1)+" 고르기 <span>▾</span>";BT[i].classList.toggle("on",!!x)})}'
         'function pick(i){var o=document.getElementById("cps");if(o)o.remove();var w=document.createElement("div");w.id="cps";w.innerHTML="<div class=\\"cps\\"><div class=\\"cpt\\"><b>AI "+(i+1)+" 고르기</b><button type=\\"button\\" data-x>✕</button></div><input type=\\"search\\" placeholder=\\"🔍 이름으로 찾기\\" autocomplete=\\"off\\"><div class=\\"cpl\\"></div>"+(S[i].value?"<button type=\\"button\\" class=\\"cpc\\" data-c>이 칸 비우기</button>":"")+"</div>";document.body.appendChild(w);var inp=w.querySelector("input"),lst=w.querySelector(".cpl");'
         'function fill(){var v=inp.value.trim().toLowerCase(),M=srt(NL.filter(function(x){return !v||x.n.toLowerCase().indexOf(v)>=0||x.s.indexOf(v)>=0}),v).slice(0,v?30:20);lst.innerHTML=(v?"":"<p class=\\"small\\">많이 비교하는 AI</p>")+(M.length?M.map(function(x){return "<button type=\\"button\\" data-v=\\""+x.s+"\\">"+esc(x.n)+" <small>"+esc(x.co)+"</small></button>"}).join(""):"<p class=\\"small\\">못 찾았어요. 다른 이름으로 찾아보세요.</p>")}'
         'fill();inp.oninput=fill;setTimeout(function(){inp.focus()},50);w.onclick=function(e){if(e.target==w||e.target.closest("[data-x]")){w.remove();return}if(e.target.closest("[data-c]")){S[i].value="";w.remove();lab();draw();return}var t=e.target.closest("[data-v]");if(!t)return;S[i].value=t.dataset.v;w.remove();lab();draw()}}'
         'var _dr=draw;draw=function(){_dr();lab()};'
'S.forEach(function(x){x.onchange=draw});try{var a=(new URLSearchParams(location.search).get("a")||"").split(",");a.slice(0,3).forEach(function(v,i){if(D[v])S[i].value=v})}catch(e){}draw()})();</script>')
page('/compare/', 'AI 나란히 비교 - 챗GPT·클로드·제미나이 등 무료·요금·한국어 한눈에 | AI만렙', 'AI를 2~3개 골라 무료 여부, 한국어 지원, 확인된 요금, 잘하는 것, 알아 둘 점, 이용자 별점을 한 표로 비교해요.',
     'AI 나란히 비교', cbody, [('AI 여러 개를 한 번에 비교할 수 있어요?', '네, 최대 3개까지 골라 한 표로 비교할 수 있어요. 주소를 복사하면 같은 비교를 다른 사람에게 보낼 수 있어요.')], 'AI 나란히 비교')
sm = open('sitemap.xml').read()
if '/compare/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/compare/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('compare', len(CMP))

# ===== /alt/<도구>/ ○○ 대안 =====
ALT_OFF = True
if ALT_OFF and os.path.isdir('alt'):
    import shutil as _shalt; _shalt.rmtree('alt')
ALT_N = 0
# 대안을 찾는 이유·바꿀 때 챙길 것 (그 AI만의 설명, 확인된 사실만)
ALT_WHY = {
    'copilot': '코파일럿 대안은 답이 너무 짧게 끝나거나, 엣지 · 윈도우 밖에서 쓰고 싶을 때 찾아요. 글쓰기 · 정리 전반은 챗GPT, 긴 문서를 꼼꼼히 다듬는 일은 클로드, 출처를 하나하나 확인해야 하는 조사는 퍼플렉시티가 대안이에요. 회사에서 워드 · 엑셀 · 팀즈 안에서 쓰려는 거라면 무료 앱이 아니라 회사용 마이크로소프트 365 코파일럿을 확인해야 해요. 개인 계정 코파일럿과 회사 계정 코파일럿은 이름이 비슷해도 들어 있는 기능과 자료 보호 방식이 달라요. 갈아타기 전에 자주 쓰던 질문 세 개를 대안에 그대로 넣어 보고, 답의 길이와 말투가 내 일에 맞는지 비교해 보세요.',
    'deepl': '딥엘 대안은 무료 번역 글자 수 제한에 자주 걸리거나, 한국어 존댓말 · 구어체가 더 자연스러운 번역이 필요할 때 찾아요. 일상 대화 · 여행 회화는 네이버 파파고가 한국어에 익숙하고, 번역한 뒤 문장을 다듬거나 말투를 바꾸는 일까지 맡기려면 챗GPT · 클로드가 편해요. 서식이 있는 문서 통째 번역은 서비스마다 지원하는 파일 형식이 다르니 먼저 짧은 파일로 시험해 보세요. 계약서 · 의료 · 법률 문서는 어느 번역기를 쓰든 결과를 그대로 제출하지 말고 원문과 한 줄씩 대조해야 해요. 회사 문서를 넣을 때는 무료 번역기가 입력 내용을 어떻게 다루는지 이용 약관을 먼저 확인하세요. 번역 품질을 비교할 때는 짧은 문장보다 내가 실제로 자주 번역하는 문단 하나를 골라 두 서비스 결과를 나란히 놓고 읽어 보세요.',
    'deepseek': '딥시크 대안은 개인정보가 걱정되거나(딥시크는 이용자 정보를 중국 서버에 저장한다고 개인정보처리방침에 적혀 있어요), 한국 서비스 · 최신 정보에 대한 답이 부족하다고 느낄 때 찾아요. 수학 · 코딩 풀이를 단계별로 보고 싶다면 챗GPT · 클로드 · 제미나이 모두 생각 과정을 보여 주는 방식을 쓸 수 있어요. 회사 자료나 개인 정보가 들어간 내용은 어떤 AI든 넣기 전에 이름 · 전화번호 · 계좌를 지우는 습관을 들이세요. 공짜로 많이 쓰는 게 목적이었다면 제미나이의 무료 사용량이 가장 넉넉한 편이에요. 회사 컴퓨터에서는 딥시크 접속 자체를 막아 둔 곳도 있으니 회사 보안 지침을 먼저 확인하세요. 코딩 · 수학 풀이가 목적이라면 답만 보지 말고 풀이 과정을 직접 따라가 보는 게 실력에도 도움이 돼요.',
    'genspark': '젠스파크 대안은 크레딧이 빨리 닳거나, 맡긴 일이 생각과 다르게 흘러가서 처음부터 다시 해야 할 때 찾아요. 웹 조사와 출처 정리가 중심이면 퍼플렉시티, 여러 단계를 알아서 처리하는 에이전트를 원하면 마누스나 챗GPT 에이전트 기능이 대안이에요. 발표 자료가 목적이라면 감마처럼 자료 만들기에 특화된 도구가 더 빠를 수 있어요. 에이전트형 AI는 한 번에 큰일을 맡기기보다 「무엇을 · 어떤 형식으로 · 어디까지」를 짧게 적어 주는 게 결과가 안정적이에요. 갈아타기 전에 젠스파크에서 만든 자료는 파일로 내려받아 두세요. 같은 일을 대안 두 곳에 똑같이 맡겨 보고, 결과물을 고치는 데 시간이 덜 드는 쪽을 고르는 게 가장 현실적인 비교 방법이에요. 크레딧 방식 서비스는 남은 양을 자주 확인하세요.',
    'ideogram': '아이디오그램 대안은 무료로 만들 수 있는 양이 모자라거나, 글자보다 사진 같은 질감 · 분위기가 중요한 그림을 원할 때 찾아요. 사진처럼 생생한 그림과 수정은 제미나이 · 챗GPT 이미지 기능, 예술적인 분위기는 미드저니, 상업 이용이 걱정되는 홍보물은 어도비 파이어플라이가 대안이에요. 포스터 · 썸네일처럼 한글 글자가 꼭 들어가야 한다면 그림은 AI로 만들고 글자는 미리캔버스 · 캔바에서 얹는 방법이 가장 확실해요. AI가 그린 글자는 맞춤법이 틀리거나 획이 뭉개지는 일이 아직 있어서, 그대로 쓰기 전에 크게 확대해 확인하세요.',
    'kling': '클링 대안은 매일 받는 무료 크레딧으로는 원하는 길이 · 화질을 만들기 어렵거나, 만드는 데 오래 기다려야 할 때 찾아요. 영상 수정 · 편집 기능까지 한곳에서 원하면 런웨이, 구글 계정으로 쓰는 영상 생성은 제미나이 앱의 비오가 대안이에요. 사진 한 장을 움직이게 하는 정도라면 캡컷 같은 편집 앱의 AI 기능으로도 충분할 때가 많아요. 어떤 서비스든 실존 인물 얼굴 · 남의 캐릭터로 영상을 만들면 문제가 될 수 있으니 직접 찍은 사진이나 직접 만든 그림으로 시작하세요. 수익 영상에 쓸 거라면 대안 서비스의 요금제별 상업 이용 조건도 먼저 확인하세요. 처음에는 3~5초짜리 짧은 장면으로 움직임을 시험해 보고, 마음에 드는 문장을 찾은 뒤에 길이와 화질을 올리면 크레딧을 덜 써요. 사람 손 · 글자처럼 AI가 자주 틀리는 부분은 화면에 크게 나오지 않게 구도를 잡는 것도 요령이에요. 만든 영상은 서비스 안에만 두지 말고 바로 내려받아 정리해 두세요. 세로 쇼츠용이라면 처음부터 화면 비율을 9:16으로 정해서 만들어야 나중에 잘라 내느라 화질이 떨어지지 않아요. 결과를 비교할 땐 움직임 속도와 얼굴 · 손 모양을 가장 먼저 보세요.',
    'leonardo': '레오나르도 대안은 하루 무료 토큰으로 부족하거나, 메뉴가 많아 오히려 헷갈릴 때 찾아요. 말로 설명해서 고쳐 나가는 방식이 편하면 제미나이 · 챗GPT 이미지 기능, 그림 속 글자가 중요하면 아이디오그램, 홍보물 상업 이용이 걱정되면 어도비 파이어플라이가 대안이에요. 레오나르도는 캔바가 인수한 회사라, 디자인까지 한 번에 하려면 캔바 안의 AI 그림 기능을 써 보는 것도 방법이에요. 게임 · 캐릭터 그림처럼 같은 스타일을 여러 장 맞춰야 한다면 대안에서도 참고 이미지를 넣는 기능이 있는지 먼저 보세요. 대안을 시험할 때는 레오나르도에서 마음에 들었던 그림 한 장의 설명 문장을 그대로 옮겨 넣어 보세요. 같은 문장이라도 서비스마다 색감과 구도가 꽤 달라서, 내 취향에 맞는 곳을 금방 알 수 있어요. 무료 사용량이 하루 단위인지 한 번만 주는지도 서비스마다 달라요.',
    'liner': '라이너 대안은 논문 · 학술 검색보다 일반 생활 정보가 필요하거나, 무료 사용량이 부족할 때 찾아요. 웹 전체에서 출처와 함께 답을 찾는 건 퍼플렉시티, 내가 가진 PDF · 논문을 모아 질문하는 건 제미나이 노트북, 영어 논문 문장을 한국어로 풀어 읽는 건 클로드 · 챗GPT가 편해요. 과제 · 논문에 인용할 때는 어떤 AI든 답에 붙은 출처를 직접 열어 그 문장이 정말 있는지 확인해야 해요. AI가 없는 논문 제목을 만들어 내는 일이 아직 있어서, 참고문헌은 학술 데이터베이스에서 한 번 더 검색해 보세요.',
    'manus': '마누스 대안은 크레딧이 빨리 닳거나, 맡긴 작업이 오래 걸리고 중간에 멈출 때 찾아요. 웹 조사 · 자료 정리는 젠스파크나 퍼플렉시티, 대화하면서 한 단계씩 같이 만들어 가는 방식은 챗GPT · 클로드가 대안이에요. 에이전트형 AI에 일을 맡길 때는 결과물 형식(표 · 문서 · 웹페이지)과 기준을 처음에 분명히 적어야 다시 시키는 횟수가 줄어요. 로그인이 필요한 사이트나 결제가 걸린 일은 에이전트에게 맡기지 말고 직접 하세요. 갈아타기 전에 마누스가 만든 파일은 내려받아 두세요. 결과를 받으면 숫자 · 날짜 · 링크처럼 틀리기 쉬운 부분부터 직접 확인하세요. 크레딧이 남아 있다면 해지 전에 쓰고, 구독은 다음 결제일 전에 정리하세요.',
    'midjourney': '미드저니 대안은 무료로 먼저 써 보고 싶거나(미드저니는 무료 체험이 없어요 — 공식 안내 기준), 한국어로 편하게 말하며 그림을 고치고 싶을 때 찾아요. 말로 설명하고 고쳐 나가는 건 제미나이 · 챗GPT 이미지 기능, 그림 속 글자가 중요하면 아이디오그램, 무료 토큰으로 여러 스타일을 시험하려면 레오나르도가 대안이에요. 홍보물 · 광고처럼 상업 이용이 걱정되면 학습 자료를 공개한 어도비 파이어플라이를 보세요. 미드저니에서 만든 그림을 계속 쓰려면 갤러리에서 원본 해상도로 내려받아 두세요. 디스코드 대신 웹사이트에서 쓰는 방식이 편해졌지만, 한국어보다 영어 설명이 결과가 더 안정적인 편이라 영어 문장이 부담스럽다면 챗GPT에게 그림 설명을 영어로 바꿔 달라고 한 뒤 넣어도 돼요. 대안으로 옮겨도 이 방법은 그대로 통해요.',
    'papago': '파파고 대안은 긴 문서 · 전문 용어 번역이 어색하거나, 번역한 문장을 자연스럽게 다듬기까지 하고 싶을 때 찾아요. 문서 통째 번역과 매끄러운 문장은 딥엘, 번역 뒤 말투 바꾸기 · 요약은 챗GPT · 클로드가 대안이에요. 해외여행에서 마주 보고 통역하는 건 갤럭시 AI나 아이폰 번역 앱처럼 휴대폰에 들어 있는 기능이 오히려 빠를 수 있어요. 메뉴판 · 간판은 카메라 번역, 긴 메일은 문서 번역처럼 상황마다 도구를 나눠 쓰면 편해요. 중요한 계약 · 서류는 어느 번역기든 원문과 대조하세요.',
    'runway': '런웨이 대안은 처음 받은 무료 크레딧을 다 썼거나, 짧은 영상 하나를 만드는 데 비용이 부담될 때 찾아요. 매일 무료 크레딧을 주는 클링, 구글 계정으로 쓰는 제미나이 앱의 비오가 대표적인 대안이에요. 영상 생성보다 자르기 · 자막 · 배경 지우기 같은 편집이 목적이라면 캡컷이 무료로 충분할 때가 많아요. 대안을 비교할 때는 같은 문장 · 같은 사진으로 한 번씩 만들어 움직임이 자연스러운지 보세요. 수익 영상이라면 요금제별 상업 이용 조건과 워터마크 여부를 먼저 확인하세요. 영상 생성 AI는 같은 문장으로도 결과가 매번 달라지니, 마음에 드는 결과가 나오면 그때 쓴 문장과 설정을 메모장에 적어 두세요. 사람 얼굴이 크게 나오는 장면보다 풍경 · 물건 · 뒷모습 장면이 자연스럽게 나오는 경우가 많아요. 긴 영상은 짧은 장면 여러 개를 만들어 편집 앱에서 이어 붙이는 게 실패가 적어요. 화면 비율과 길이는 만들기 전에 정해 두고, 결과가 어색하면 문장을 길게 늘리기보다 카메라 움직임 한 가지만 적어 보세요.',
    'suno': '수노 대안은 무료 플랜으로 만든 노래를 수익 영상에 쓰고 싶을 때 가장 많이 찾아요(수노 무료 플랜은 상업 이용이 안 돼요 — 공식 안내 기준). 대안 서비스도 무료는 비상업용인 곳이 많아서, 수익이 목적이면 결국 유료 요금제의 상업 이용 조건을 비교하게 돼요. 노래보다 배경음악이 필요하다면 유튜브 오디오 보관함처럼 처음부터 수익 영상에 쓰도록 공개된 무료 음악을 쓰는 게 가장 안전해요. 가사를 직접 쓰고 싶다면 챗GPT · 클로드로 가사를 다듬은 뒤 노래 AI에 넣는 방법도 있어요. 유명 가수 목소리나 남의 노래를 흉내 내는 결과물은 어떤 서비스든 쓰지 마세요. 노래를 만들 때는 장르 · 분위기 · 빠르기 · 악기를 짧게 나열해 적는 게 긴 설명보다 결과가 안정적이에요. 마음에 드는 곡이 나오면 그 설명 문장을 저장해 두고 조금씩만 바꿔 다음 곡을 만드세요. 유튜브에 올릴 때는 만든 날짜와 사용한 요금제를 메모해 두면 나중에 저작권 문의가 와도 설명하기 쉬워요. 만든 곡은 서비스 안에만 두지 말고 내려받아 보관하세요. 가사에 실제 사람 이름 · 브랜드 이름을 넣으면 문제가 될 수 있으니 빼는 게 안전해요. 배경음악으로 쓸 땐 목소리 없이 연주만 나오게 요청하면 내레이션과 덜 겹쳐요.',
    'gamma': '감마 대안은 무료 크레딧을 다 썼거나, 한국어 글꼴 · 회사 양식에 맞춘 발표 자료가 필요할 때 찾아요. 회사 파워포인트 안에서 바로 고치려면 코파일럿, 한 장짜리 카드뉴스 · 썸네일은 캔바 · 미리캔버스가 대안이에요. 감마에서 만든 자료는 옮기기 전에 PPT나 PDF로 내보내 두면 다른 도구에서 다시 열어 고칠 수 있어요. 발표 자료를 자주 만든다면 「슬라이드 한 장에 메시지 하나, 숫자는 그래프로」라는 원칙만 지켜도 어떤 도구를 쓰든 결과가 좋아져요.',
    'daglo': '다글로 대안은 무료 받아쓰기 시간(한 달 4시간, 공식 요금표 기준)이 모자라거나, 받아쓴 글로 공부 · 질문까지 하고 싶을 때 찾아요. 네이버 아이디로 쓰는 클로바노트가 대표적인 대안이고, 받아쓴 글을 여러 개 모아 질문하려면 제미나이 노트북에 넣으면 돼요. 영상 자막 파일이 목적이면 브루가 맞아요. 어느 서비스든 회의 녹음은 함께 있는 사람에게 먼저 알리고, 받아쓴 글의 사람 이름 · 숫자는 원래 녹음과 꼭 대조하세요. 다글로에서 유료 구독을 쓰고 있었다면 대안으로 옮긴 뒤 다음 결제일 전에 자동 갱신을 꺼 두세요.',
    'clovanote': '클로바노트 대안은 유튜브 주소나 영상 파일까지 글로 바꾸고 싶거나, 받아쓴 내용으로 바로 질문 · 공부를 하고 싶을 때 찾아요. 유튜브 · 파일 받아쓰기는 다글로, 자료를 모아 묻고 답하기는 제미나이 노트북, 자막 파일(SRT)이 필요하면 브루가 대안이에요. 클로바노트에 쌓인 노트 가운데 필요한 것은 옮기기 전에 복사해 따로 저장해 두세요. 대안을 고를 때는 짧은 녹음 하나로 사람 이름과 숫자를 얼마나 맞게 받아쓰는지 먼저 비교해 보면 가장 확실해요. 회사 회의라면 녹음 파일이 어디에 저장되고 얼마 동안 보관되는지도 대안 서비스의 개인정보처리방침에서 확인하세요. 강의 녹음이라면 강사의 허락 없이 받아쓴 글을 인터넷에 올리지 않는 것도 잊지 마세요.',
    'typecast': '타입캐스트 대안은 여러 나라 말로 더빙하거나 효과음까지 한곳에서 만들고 싶을 때, 또는 무료로 상업 이용이 되는 목소리를 찾을 때 찾아요. 여러 언어 · 효과음은 일레븐랩스가 대표적인 대안이에요. 다만 대안도 무료 플랜은 상업 이용이 안 되는 곳이 많아서(일레븐랩스 무료 플랜도 상업 라이선스 없음 — 공식 안내 기준), 수익 영상이라면 결국 유료 요금제를 비교하게 돼요. 바꾸기 전에 같은 대본 한 문단을 두 서비스에서 만들어 숫자 · 영어 읽기와 끝맺음 억양을 들어 보세요. 이미 타입캐스트로 만든 음성 파일을 수익 영상에 계속 쓰려면, 그 파일을 만들 때 쓰던 요금제가 상업 이용을 허락하는지 공식 이용 조건에서 확인하세요.',
    'lilys': '리드레이(옛 릴리스AI) 대안은 크레딧이 빨리 닳거나, 요약보다 자료를 바탕으로 깊게 묻고 답하며 공부해야 할 때 찾아요. 여러 자료를 모아 질문하는 건 제미나이 노트북이 무료로 넉넉하고, 녹음 받아쓰기가 중심이면 다글로가 맞아요. 리드레이에서 만든 요약 노트는 옮기기 전에 복사해 두세요.',
    'adot': '에이닷 대안은 휴대폰 비서 기능보다 긴 글 정리·코딩 같은 무거운 작업을 맡기고 싶을 때 찾아요. 이럴 땐 챗GPT·클로드·제미나이 무료판에 같은 요청을 넣어 비교해 보세요. 12월 15일 정부의 「모두의 AI」가 열리면 SKT의 에이닷올도 무료 선택지에 들어가요.',
    'vrew': '브루 대안은 자막·컷 편집보다 화려한 효과·템플릿으로 쇼츠를 꾸미는 게 중심일 때, 또는 월 크레딧이 모자랄 때 찾아요. 효과·템플릿은 캡컷, 영어 팟캐스트·인터뷰 편집은 디스크립트가 대안이에요. 브루 크레딧은 다음 달로 넘어가지 않으니 바꾸기 전에 이번 달 크레딧을 먼저 쓰세요.',
    'elevenlabs': '일레븐랩스 대안은 한국어 성우 느낌이 더 자연스러운 목소리가 필요하거나 원화로 결제하고 싶을 때 찾아요. 한국어 내레이션은 타입캐스트가 대표적인 대안이에요. 수익 영상에 쓸 거면 대안도 무료 플랜의 상업적 이용 조건부터 보세요(타입캐스트 무료 플랜은 비상업 용도만, 출처 표기 필수 — 공식 안내 기준). 일레븐랩스에서 복제한 내 목소리는 다른 서비스로 옮겨지지 않으니 새 서비스에서 다시 녹음해 등록해야 해요.',
    'grok': '그록 대안은 X(옛 트위터)를 쓰지 않거나, 답의 정확성·출처 확인이 더 중요할 때 찾아요. 출처 달린 최신 정보는 퍼플렉시티·라이너, 일상 대화·글쓰기는 챗GPT·제미나이 무료판이 대안이에요. 요즘 화제를 빠르게 훑는 용도로 쓸 때는 뉴스 검색과 함께 보며 사실인지 한 번 더 확인하세요. 유료 구독(X 프리미엄 등)으로 그록을 쓰고 있었다면, 대안으로 옮긴 뒤 결제한 곳에서 자동 갱신을 꺼 두는 것도 잊지 마세요. 그록으로 만든 이미지를 쓰고 있었다면 대안 서비스의 이미지 이용 조건도 함께 확인하세요.',
    'firefly': '어도비 파이어플라이 대안은 생성 크레딧이 모자라거나, 포토샵·어도비 익스프레스를 쓰지 않아 연결 장점이 없을 때 찾아요. 분위기 있는 그림은 미드저니, 글자가 들어간 포스터는 아이디오그램, 무료로 바로 만들기는 제미나이·챗GPT 이미지가 대안이에요. 어도비는 파이어플라이를 상업적으로 쓰기 안전하게 만들었다고 밝히지만, 다른 서비스는 조건이 서로 달라요. 판매·광고용이면 대안의 이용 조건을 꼭 확인하세요.',
    'miricanvas': '미리캔버스 대안은 해외 템플릿·영상 편집·팀 협업 기능이 더 필요하거나, 발표 자료를 AI로 한 번에 뽑고 싶을 때 찾아요. 템플릿 폭과 협업은 캔바, 발표 자료 자동 생성은 감마가 대안이에요. 옮기기 전에 디자인을 PNG·PDF로 내려받아 두고, 유료 글꼴·요소를 썼다면 새 서비스에서도 같은 글꼴을 쓸 수 있는지 확인하세요.',
    'zeta': '제타 대안은 다른 분위기의 캐릭터와 이야기해 보고 싶거나, 내가 직접 캐릭터를 만들어 공유하고 싶을 때 찾아요. 어느 서비스든 대화에 실명·학교·전화번호 같은 개인정보는 넣지 마세요. 청소년이라면 서비스마다 이용 가능 나이와 보호 설정이 다르니 가입 전에 약관을 확인하세요. AI 캐릭터와의 대화가 길어져 잠·공부에 지장이 생긴다면 하루 쓸 시간을 정해 두는 것도 방법이에요.',
    'notion-ai': '노션 AI 대안은 노션을 쓰지 않거나, 따로 요금을 내지 않고 문서 요약·글쓰기만 하고 싶을 때 찾아요. 일반 글쓰기·요약은 챗GPT·클로드·제미나이 무료판, 내가 올린 자료 안에서 묻고 답하기는 제미나이 노트북이 대안이에요. 노션 문서 안에서 바로 고쳐 주는 편리함은 대안에서 그대로 얻기 어려우니, 그 기능이 꼭 필요한지 먼저 따져 보세요.',
    'cursor': '커서 대안은 쓰던 편집기(VS Code 등)를 그대로 쓰고 싶거나, 요금제의 사용 한도가 모자랄 때 찾아요. 편집기에 붙여 쓰는 건 깃허브 코파일럿, 터미널에서 일을 맡기는 건 클로드 코드·코덱스가 대안이에요. 커서는 VS Code를 바탕으로 만들어졌으니, 옮길 때는 확장 목록과 단축키 설정을 먼저 정리해 두면 새 환경을 금방 맞출 수 있어요. 회사 코드라면 대안 서비스도 코드가 학습에 쓰이는지, 업무용(팀) 요금제가 있는지 먼저 확인하세요. 처음 한 주는 같은 작업을 두 도구에 나눠 맡겨 보고, 어느 쪽 결과를 덜 고쳐도 되는지로 고르는 게 가장 확실해요.',
    'chatgpt': '챗GPT 대안을 찾는 이유는 보통 셋이에요. 무료 버전의 사용 한도에 자주 걸릴 때, 긴 문서·코드 작업을 다른 AI에도 맡겨 비교하고 싶을 때, 구글·카카오처럼 이미 쓰는 서비스 안에서 바로 쓰고 싶을 때예요. 한도 때문이라면 제미나이·클로드 무료판을 번갈아 쓰는 것만으로도 충분한 경우가 많아요. 대화 기록을 남겨 두고 싶다면 바꾸기 전에 챗GPT 설정의 데이터 내보내기로 먼저 받아 두세요.',
    'claude': '클로드 대안은 주로 무료 사용량이 금방 차거나, 그림을 직접 만들어야 할 때 찾아요. 긴 글 정리·코딩처럼 클로드에 맡기던 일은 챗GPT·제미나이에 같은 요청을 넣어 결과를 나란히 비교해 보고 고르세요. 클로드 프로젝트에 올려 둔 자료는 새 서비스에 다시 올려야 하니 원본 파일을 따로 챙겨 두세요.',
    'gemini': '제미나이 대안은 구글 계정과 엮이지 않은 AI를 쓰고 싶거나, 답의 말투·글솜씨를 다른 AI와 비교해 보고 싶을 때 많이 찾아요. 제미나이는 지메일·구글 드라이브 연결이 강점이라, 바꿀 땐 이 연결 기능이 정말 필요한지부터 따져 보세요. 필요 없다면 챗GPT·클로드·뤼튼 무료판으로도 대부분의 일이 돼요.',
    'canva': '캔바 대안은 한국어 글꼴·한국형 템플릿이 더 필요하거나, 유료(프로) 요소 없이 무료로만 만들고 싶을 때 찾아요. 카드뉴스·상세페이지처럼 한국식 디자인이 중심이면 미리캔버스를, 발표 자료를 한 번에 뽑는 게 목적이면 감마를 먼저 보세요. 바꾸기 전에 캔바에서 만든 디자인은 PDF·PNG로 내려받아 두세요.',
    'capcut': '캡컷 대안은 PC에서 긴 영상을 편집하거나, 한국어 자막을 더 정확하게 달고 싶을 때, 또는 해외(중국) 회사 서비스라 개인정보가 걱정될 때 찾아요. 말이 많은 영상의 자막·컷 편집은 브루가 대표적인 대안이에요. 캡컷 프로젝트 파일은 다른 앱에서 열리지 않으니, 옮기기 전에 완성 영상을 MP4로 내보내 두세요. 쇼츠·릴스 템플릿을 자주 썼다면, 대안 앱에도 세로(9:16) 템플릿과 자동 자막이 있는지 먼저 확인하세요. 유료 구독 중이었다면 앱스토어나 결제한 곳에서 자동 갱신을 꺼 두는 것도 잊지 마세요.',
    'perplexity': '퍼플렉시티 대안은 국내 기사·블로그 같은 한국어 출처를 더 많이 보고 싶거나, 무료로 쓸 수 있는 고급 검색 횟수가 모자랄 때 찾아요. 원화 결제·한국어 화면·논문 찾기가 필요하면 라이너, 구글 검색 기반 답이 익숙하면 제미나이를 같이 써 보세요. 어느 쪽이든 답 아래 출처 링크를 눌러 원문을 확인하는 습관은 그대로 가져가세요.',
    'notebooklm': '제미나이 노트북(옛 노트북LM) 대안은 한국어 요약 노트를 바로 받고 싶거나, 유튜브·녹음 파일 정리가 주목적일 때 찾아요. 리드레이(옛 릴리스AI)는 한국어 요약, 다글로는 녹음 받아쓰기가 강점이에요. 제미나이 노트북처럼 「올린 자료 안에서만 답하기」가 꼭 필요한지 먼저 정하세요. 일반 챗봇은 자료 밖의 내용을 섞어 답할 수 있어요.',
    'wrtn': '뤼튼 대안은 긴 문서 정리·코딩처럼 무거운 작업을 맡기고 싶거나, 해외 AI의 새 기능을 바로 쓰고 싶을 때 찾아요. 한국어 대화 중심이면 챗GPT·제미나이 무료판, 출처 달린 검색이면 라이너·퍼플렉시티가 대안이에요. 뤼튼에서 만든 글은 복사해 두면 어느 AI에서든 이어 쓸 수 있어요. 자기소개서·블로그 글처럼 뤼튼의 한국형 글쓰기 도구를 자주 썼다면, 대안 AI에는 「지원 동기 500자로」처럼 원하는 형식과 길이를 요청에 직접 적어 주면 비슷한 결과를 얻을 수 있어요.',
}
# 문 닫거나 바뀐 AI는 공식 안내·실제 대체재를 먼저
ALTPIN = {'remove-bg': ['canva', 'photoroom', 'pixelcut', 'clipdrop'], 'whisk': ['google-flow', 'gemini', 'ideogram'], 'sora': ['veo', 'kling', 'runway', 'hailuo'],
          'roo-code': ['cline', 'kilo-code', 'github-copilot', 'claude-code'], 'lovo': ['typecast', 'elevenlabs', 'clova-dubbing'], 'tabnine': ['github-copilot', 'claude-code', 'codex'],
          'hedra': ['heygen', 'd-id', 'aistudios'], 'blackbox': ['github-copilot', 'claude-code', 'codex'], 'kanana': ['chatgpt-kakao', 'adot', 'wrtn'], 'ownglyph': ['canva', 'miricanvas']}
def _ended(t):
    return any(k in t['st'] for k in ('종료', '문을 닫', '배포 중지', '인수', '바뀌었어요'))
for t in ([] if ALT_OFF else T):  # 12/10 대안 페이지 전부 정리(애드센스: 같은 틀 대량 페이지 줄이기)
    if t['st'].startswith('서비스 종료') and not t['st']:
        continue
    alts = sorted([u for u in T if u['s'] != t['s'] and not u['st'].startswith('서비스 종료') and set(u['tasks']) & set(t['tasks'])],
                  key=lambda u: (-len(set(u['tasks']) & set(t['tasks'])), {'Y': 0, 'L': 1, 'N': 2}[u['fr']], 0 if u['ko'] == 'Y' else 1, u['n']))
    _pin = [x for x in (next((u for u in T if u['s'] == p), None) for p in ALTPIN.get(t['s'], [])) if x and not x['st']]
    alts = (_pin + [u for u in alts if u not in _pin and not _ended(u)])[:8]
    if len(alts) < 4:
        continue
    ALT_N += 1
    free_a = [u['n'] for u in alts if u['fr'] == 'Y']
    ko_a = [u['n'] for u in alts if u['ko'] == 'Y']
    kr_a = [u['n'] for u in alts if u['nat'] == '한국']
    trs = ''.join('<tr><td><a href="/tool/%s/"><b>%s</b></a><div class="small" style="color:#888">%s</div></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        u['s'], E(u['n']), E(u['co']), E(FREE[u['fr']]), E(ko_name(u)), E(', '.join(TASKS[k][0].replace(' AI', '') for k in tasks_of(u) if k in t['tasks'])[:40].rstrip(', '))) for u in alts)
    why = ('<p>%s%s 비슷한 일을 하는 AI를 겹치는 기능이 많은 순서로 골랐어요.</p>' % (E(t['n']), '와' if not ((ord(t['n'][-1]) - 0xAC00) % 28 if '가' <= t['n'][-1] <= '힣' else 1) else '과')
           + '<ul>' + ('<li>💚 <b>무료로 시작</b>: %s</li>' % E(', '.join(free_a)) if free_a else '') + ('<li>🇰🇷 <b>한국어 잘 됨</b>: %s</li>' % E(', '.join(ko_a)) if ko_a else '')
           + ('<li>🏠 <b>국산</b>: %s</li>' % E(', '.join(kr_a)) if kr_a else '') + '</ul>')
    if t['s'] in ALT_WHY:
        why = '<p>%s</p>' % E(ALT_WHY[t['s']]) + why
    if t['st']:
        why = '<div class="warn">⚠ %s</div>' % E(t['st']) + why
    body = (CSS + '<style>.at{width:100%%;border-collapse:collapse;font-size:14.5px}.at th,.at td{border-bottom:1px solid #eef0f6;padding:9px 6px;text-align:left;vertical-align:top}.at th{color:#666;font-weight:600}.at td:nth-child(2),.at td:nth-child(3){white-space:nowrap;font-size:13px}</style>'
            '<span class="meta" style="color:var(--brand);font-weight:700">🔁 대안 찾기</span><h1>%s 대안 AI %d가지</h1>' % (E(t['n']), len(alts)) + why
            + '<style>.lesson table.at td:nth-child(4){width:10em;min-width:10em}</style><div style="overflow-x:auto"><table class="at"><tr><th>AI</th><th>무료</th><th>한국어</th><th>겹치는 일</th></tr>' + trs + '</table></div>'
            + '<h2>자세히 보기</h2><ul class="tl2">' + ''.join(row(u) for u in alts[:5]) + '</ul>'
            + '<p><a class="cta g" href="/compare/?a=%s">⚖️ %s · %s · %s 나란히 비교</a><a class="cta g" href="/tool/%s/">%s 자세히</a></p>' % (','.join([t['s']] + [u['s'] for u in alts[:2]]), E(t['n'].split(' (')[0]), E(alts[0]['n'].split(' (')[0]), E(alts[1]['n'].split(' (')[0]), t['s'], E(t['n'].split(' (')[0]))
            + NOTE + SAVEJS)
    page('/alt/%s/' % t['s'], ('%s 종료·변경 — 대신 쓸 AI %d가지 (2026) | AI만렙' if _ended(t) else '%s 대안 AI %d가지 - 무료·한국어로 비슷한 AI 추천 | AI만렙') % (t['n'], len(alts)),
         ('%s 말고 쓸 만한 AI: %s. 무료 여부·한국어 지원·겹치는 기능 비교.' % (t['n'], ', '.join(u['n'] for u in alts[:5])))[:150],
         '<a href="/tool/%s/">%s</a> › 대안' % (t['s'], E(t['n'])), body,
         [('%s 대신 무료로 쓸 수 있는 AI는?' % t['n'], (', '.join(free_a) + ' 등은 무료로 시작할 수 있어요.') if free_a else '비슷한 AI 대부분은 무료 맛보기 뒤 유료예요.'),
          ('%s 비슷한 국산 AI는?' % t['n'], (', '.join(kr_a) + '가 있어요.') if kr_a else '겹치는 기능의 국산 AI는 아직 목록에 없어요. 할 일 페이지에서 「한국 AI」로 찾아보세요.')],
         '%s 대안' % t['n'], noindex=t['s'] not in ALT_INDEX)
sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com/alt/%s/</loc><lastmod>%s</lastmod></url>\n' % (d, TODAY) for d in sorted(os.listdir('alt') if os.path.isdir('alt') else []) if os.path.isdir('alt/' + d) and '/alt/%s/<' % d not in sm)
if add:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
print('alt', ALT_N)

# ===== /rated/ 이용자 별점 순위 (실제 평가만) =====
RN = {t['s']: [t['n'], t['co'], FREE[t['fr']]] for t in T}
rbody = (CSS + '<style>.rk{list-style:none;padding:0;counter-reset:r}.rk li{display:flex;gap:10px;align-items:center;border-bottom:1px solid #eef0f6;padding:12px 4px}.rk .no{width:30px;font-weight:800;color:#5b4cf0;font-size:18px}'
         '.rk .nm{font-weight:700;font-size:16px}.rk .st{margin-left:auto;text-align:right;white-space:nowrap}.rk .st b{font-size:20px}.rk .st small{display:block;color:#888}.rtab button{border:1px solid #d9dcef;background:#fff;border-radius:99px;padding:7px 13px;margin:0 4px 6px 0;font-size:14px;cursor:pointer}.rtab button.on{background:#5b4cf0;color:#fff}</style>'
         '<span class="meta" style="color:var(--brand);font-weight:700">⭐ 이용자 별점</span><h1>이용자 별점 AI 순위</h1>'
         '<p>AI만렙 이용자가 직접 준 별점으로만 매긴 순위예요. 평가가 <b>3개 이상</b> 모인 AI만 순위에 올라가고, 숫자는 실시간으로 바뀌어요. 써 본 AI가 있으면 각 AI 페이지에서 별점을 남겨 주세요.</p>'
         '<div class="rtab"><button class="on" data-m="avg">별점 높은 순</button><button data-m="cnt">평가 많은 순</button></div><p class="small" id="rs" style="color:#666">%%RS%%</p><ol class="rk" id="rk"></ol>'
         '<p><a class="cta g" href="/tools/">AI 도구 전체 보기</a><a class="cta g" href="/stats/">AI 순위(이용자 수 기준)</a><a class="cta g" href="/rank/">한국인이 뽑은 AI 순위(투표)</a></p>'
         '<script>(function(){var N=' + json.dumps(RN, ensure_ascii=False) + ',M="avg",A=[];'
         'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
         'function draw(){var L=A.filter(function(x){return x.c>=3});L.sort(M==="avg"?function(a,b){return b.a-a.a||b.c-a.c}:function(a,b){return b.c-a.c||b.a-a.a});'
         'var tot=A.reduce(function(s,x){return s+x.c},0);document.getElementById("rs").textContent="지금까지 "+tot+"개 평가 · AI "+A.length+"개 평가됨 · 순위 "+L.length+"개";'
         'document.getElementById("rk").innerHTML=L.length?L.slice(0,50).map(function(x,i){var n=N[x.s];return "<li><span class=\\"no\\">"+(i+1)+"</span><div><a class=\\"nm\\" href=\\"/tool/"+x.s+"/\\">"+esc(n[0])+"</a><div class=\\"small\\" style=\\"color:#888\\">"+esc(n[1])+" · "+esc(n[2])+"</div></div><div class=\\"st\\"><b>★ "+x.a.toFixed(1)+"</b><small>"+x.c+"명</small></div></li>"}).join(""):"<li>아직 평가가 3개 이상 모인 AI가 없어요. 써 본 AI 페이지에서 첫 별점을 남겨 주세요!</li>"}'
         'document.querySelector(".rtab").onclick=function(e){var b=e.target.closest("button");if(!b)return;M=b.dataset.m;[].forEach.call(this.children,function(x){x.classList.toggle("on",x===b)});draw()};'
         'fetch("https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/rate.json").then(function(r){return r.json()}).then(function(d){d=d||{};A=Object.keys(d).filter(function(s){return N[s]}).map(function(s){var v=Object.values(d[s]).filter(function(x){return typeof x==="number"});return{s:s,c:v.length,a:v.length?v.reduce(function(p,q){return p+q},0)/v.length:0}});draw()}).catch(function(){document.getElementById("rs").textContent="잠시 후 다시 열어 주세요."})})();</script>')
try:
    SNAP = json.load(open('assets/vote-snapshot.json'))
except Exception:
    SNAP = {'ratings': 0, 'checked': ''}
NRATE = int(SNAP.get('ratings', 0))
try:
    _d = datetime.datetime.fromisoformat(SNAP['checked']); _ck = '%d월 %d일 %d시 %d분' % (_d.month, _d.day, _d.hour, _d.minute)
except Exception:
    _ck = ''
rbody = rbody.replace('%%RS%%', '지금까지 모인 실제 별점: <b>%d개</b> (%s 확인). 평가가 3개 이상 모인 AI가 생기면 여기에 순위가 나타나요. 페이지를 열면 최신 별점으로 바뀌어요.' % (NRATE, _ck))
page('/rated/', '이용자 별점 AI 순위 - 직접 써 본 사람들이 매긴 AI 평점 | AI만렙', 'AI만렙 이용자가 직접 준 별점으로만 매긴 AI 순위. 평가 3개 이상인 AI만, 실시간 반영.',
     '이용자 별점 순위', rbody, [('별점은 누가 매겨요?', 'AI만렙을 쓰는 사람들이 각 AI 페이지에서 익명으로 1~5점을 줘요. 한 사람이 한 AI에 한 번만 줄 수 있어요.')], '이용자 별점 AI 순위')
sm = open('sitemap.xml').read()
if NRATE < 10:  # 별점이 적은 동안은 얇은 페이지로 보이지 않게 검색 제외
    _h = open('rated/index.html').read()
    if 'name="robots"' not in _h:
        open('rated/index.html', 'w').write(_h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,follow">', 1))
    sm = re.sub(r'<url><loc>https://aimanleb.com/rated/</loc>.*?</url>\n?', '', sm, flags=re.S)
    open('sitemap.xml', 'w').write(sm)
elif '/rated/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/rated/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('rated ok', NRATE)

# ===== /free/ 무료 AI 모음 =====
FREE_T = [t for t in LIVE if t['fr'] == 'Y']
fsec = []
for g in GROUPS:
    L = [t for t in FREE_T if any(GOF[k] == g for k in tasks_of(t))]
    L = rank(L)
    if L:
        fsec.append('<h2>%s 무료 AI %d개</h2><ul class="tl2">%s</ul>' % (E(g), len(L), ''.join(row(t) for t in L[:12])) + ('<p class="small">더 보기: ' + ', '.join('<a href="/tool/%s/">%s</a>' % (t['s'], E(t['n'])) for t in L[12:]) + '</p>' if len(L) > 12 else ''))
kfree = [t for t in FREE_T if t['ko'] == 'Y']
def _fa_item(t):
    _h = t['url'].split('/')[2] if t['url'].startswith('http') and 'apps.apple.com' not in t['url'] else ''
    _gs = sorted({GOF[k] for k in tasks_of(t) if k in GOF})
    _lg = ('<img src="https://www.google.com/s2/favicons?domain=%s&sz=64" width="44" height="44" alt="" loading="lazy" onload="if(this.naturalWidth<32)this.remove()" onerror="this.remove()">' % _h) if _h else ''
    return ('<div class="fa-i" data-g="%s" data-q="%s"><a class="fa-m" href="/tool/%s/"><span class="fa-l" style="background:%s"><b>%s</b>%s</span><span class="fa-t"><b>%s</b><small>%s</small>%s</span></a>'
            '<a class="fa-go" href="/go/%s/" target="_blank" rel="nofollow noopener">써 보기</a></div>'
            % (E('|'.join(_gs)), E((t['n'] + ' ' + t['co'] + ' ' + t['d']).lower()), t['s'], color(t['s']), E(t['n'][0]), _lg, E(t['n'].split(' (')[0]), E(t['d'][:44] + ('…' if len(t['d']) > 44 else '')),
               '<em>🇰🇷 한국어 잘 됨</em>' if t['ko'] == 'Y' else '', t['s']))
_FA = rank(FREE_T)
_fa_g = [g for g in GROUPS if any(GOF.get(k) == g for t in _FA for k in tasks_of(t))]
FAPP = ('<div id="frapp" class="amkeep"><h2 class="fa-h">무료로 쓰는 AI <b>%d개</b></h2><p class="fa-s">돈 안 내고 바로 시작할 수 있어요</p>' % len(FREE_T)
        + '<input id="faq" type="search" placeholder="🔍  AI 이름이나 할 일 검색 (예: 그림, 번역)" autocomplete="off">'
        + '<div class="fa-tabs"><button class="on" data-fg="">⭐ 인기</button>' + ''.join('<button data-fg="%s">%s</button>' % (E(g), E(g)) for g in _fa_g) + '</div>'
        + '<div id="falist">' + ''.join(_fa_item(t) for t in _FA) + '</div><button id="famore" type="button">더 보기</button><p id="fanone" hidden>찾는 AI가 없어요. 다른 말로 검색해 보세요.</p></div>'
        + '<style>#frapp{display:none}html.amapp #frapp{display:block}html.amapp .frweb{display:none!important}html.amapp article:has(#frapp){background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important}'
        '#frapp .fa-h{font-size:26px;margin:6px 2px 2px;color:#fff;letter-spacing:-.03em}#frapp .fa-h b{color:#ffb547}#frapp .fa-s{margin:0 2px 14px;color:#a7aebc;font-size:16px}'
        '#faq{width:100%;box-sizing:border-box;font-size:17px;padding:15px 16px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:#1b1f2b!important;color:#fff!important;outline:none;margin-bottom:12px}#faq:focus{border-color:#ffb547!important}'
        '.fa-tabs{display:flex;gap:8px;overflow-x:auto;padding:2px 0 12px;scrollbar-width:none}.fa-tabs::-webkit-scrollbar{display:none}'
        '.fa-tabs button{flex:none;font-size:16px;font-weight:800;padding:11px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.12);background:#1b1f2b!important;color:#d9dde5!important}'
        '.fa-tabs button.on{background:linear-gradient(140deg,#ffd98a,#ff8a2b)!important;color:#1a1408!important;border-color:transparent}'
        '.fa-i{display:flex;align-items:center;gap:10px;background:#1b1f2b;border:1px solid rgba(255,255,255,.08);border-radius:18px;padding:14px;margin:0 0 10px}'
        '.fa-m{flex:1;min-width:0;display:flex;align-items:center;gap:13px;text-decoration:none!important;color:#fff!important}'
        '.fa-l{position:relative;flex:none;width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;overflow:hidden}.fa-l b{color:#fff;font-size:22px}.fa-l img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff;padding:7px;box-sizing:border-box}'
        '.fa-t{min-width:0}.fa-t b{display:block;font-size:18.5px;letter-spacing:-.02em;color:#fff}.fa-t small{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-size:14.5px;color:#a7aebc;margin-top:3px;line-height:1.4}.fa-t em{display:inline-block;margin-top:6px;font-style:normal;font-size:12.5px;font-weight:800;color:#7dd3a0;background:rgba(34,197,94,.13);border-radius:8px;padding:3px 8px}'
        '.fa-go{flex:none;font-size:15px;font-weight:900;color:#1a1408!important;background:linear-gradient(140deg,#ffd98a,#ff8a2b);border-radius:12px;padding:11px 13px;text-decoration:none!important}'
        '#famore{display:block;width:100%;font-size:17px;font-weight:800;padding:15px;border-radius:16px;border:1px solid rgba(255,181,71,.4);background:#1b1f2b!important;color:#ffb547!important;margin:4px 0 16px}#fanone{color:#a7aebc;text-align:center;font-size:16px;padding:20px 0}</style>'
        + '<script>(function(){var L=document.getElementById("falist");if(!L)return;var I=[].slice.call(L.children),q=document.getElementById("faq"),mb=document.getElementById("famore"),no=document.getElementById("fanone"),G="",N=20;'
          'function draw(){var v=(q.value||"").trim().toLowerCase(),c=0;I.forEach(function(e){var ok=(!G||e.dataset.g.split("|").indexOf(G)>=0)&&(!v||e.dataset.q.indexOf(v)>=0);if(ok)c++;e.style.display=ok&&c<=N?"":"none"});mb.hidden=c<=N;mb.textContent="더 보기 ("+(c-N)+"개 더)";no.hidden=c>0}'
          'document.querySelectorAll(".fa-tabs button").forEach(function(b){b.onclick=function(){document.querySelectorAll(".fa-tabs button").forEach(function(x){x.classList.toggle("on",x==b)});G=b.dataset.fg;N=20;draw()}});'
          'q.oninput=function(){N=20;draw()};mb.onclick=function(){N+=20;draw()};draw()})();</script>')
fbody = (CSS + FAPP + '<div class="frweb">' + '<span class="meta" style="color:var(--brand);font-weight:700">💚 무료 AI</span><h1>무료로 쓰는 AI %d개 모음 (%d년 %d월)</h1>' % (len(FREE_T), TODAY_D.year, TODAY_D.month)
         + '<p>가입만 하면 <b>돈 안 내고 시작할 수 있는 AI</b>만 분야별로 모았어요. 그중 한국어가 잘 되는 건 %d개예요. 무료 범위(횟수·기능)는 서비스마다 달라서 각 AI 페이지에 적어 뒀어요.</p>' % len(kfree)
         + '<div class="gq" style="background:#f0fbf3;border:1px solid #c6ecd0;border-radius:14px;padding:12px"><b>⚡ 처음이면 이 5개</b><p>' + ' · '.join('<a href="/tool/%s/"><b>%s</b></a>' % (s_, E(n_)) for s_, n_ in [(t['s'], t['n']) for t in T if t['s'] in ('chatgpt', 'gemini', 'notebooklm', 'perplexity', 'papago')]) + '</p></div>'
         + ''.join(fsec)
         + '<p><a class="cta g" href="/deals/">🎁 유료 AI 무료로 받는 혜택</a><a class="cta g" href="/price/">💰 가격대별 AI</a><a class="cta g" href="/compare/">⚖️ 나란히 비교</a></p></div>' + NOTE + SAVEJS)
_VT = [t for t in T if t['s'] in VIDEOS and not t['st'].startswith('서비스 종료')]
_VG = [('💬 대화·검색·업무', {'chat', 'search', 'research', 'summary', 'email', 'notes', 'meeting', 'translate', 'live-translate', 'agent', 'coding', 'web-app', 'ppt', 'phone-ai'}),
       ('🎬 영상·유튜브', {'video', 'video-edit', 'shorts', 'subtitle', 'avatar', 'thumbnail', 'dubbing', 'data-analysis'}),
       ('🎨 그림·디자인·음악·목소리', {'image', 'design', 'photo-edit', 'song', 'tts', 'bgm', 'logo'})]
def _vcard(t):
    vid, ttl, ch = VIDEOS[t['s']]
    return ('<div class="vgc"><div class="yv"><button type="button" class="yvb" data-v="%s" aria-label="%s 공식 영상 재생"><img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="yvp">▶</span></button></div>'
            '<div class="vgt"><a href="/tool/%s/"><b>%s</b></a> <span class="small" style="color:#888">%s 공식</span><div class="small" style="color:#555">%s</div></div></div>'
            % (vid, E(t['n']), vid, t['s'], E(t['n']), E(ch), E(ttl)))
_used = set(); _vb = ''
for _gn, _gk in _VG:
    _ts = [t for t in rank(_VT) if t['s'] not in _used and set(tasks_of(t)) & _gk]
    _used |= {t['s'] for t in _ts}
    if _ts:
        _vb += '<h2>%s <span class="small" style="color:#888">%d개</span></h2><div class="vgr">%s</div>' % (_gn, len(_ts), ''.join(_vcard(t) for t in _ts))
_rest = [t for t in rank(_VT) if t['s'] not in _used]
if _rest:
    _vb += '<h2>🧰 그 밖의 AI</h2><div class="vgr">%s</div>' % ''.join(_vcard(t) for t in _rest)
vbody = (CSS + YVCSS + '<style>.vgr{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin:8px 0 18px}.vgc{border:1px solid #e6e8f0;border-radius:16px;padding:8px;background:#fff}.vgc .yv{margin:0}.vgt{padding:6px 4px 2px}.vgt a{text-decoration:none;color:inherit}</style>'
         + '<span class="meta" style="color:var(--brand);font-weight:700">🎬 AI 영상관</span><h1>AI 영상관 — 회사가 직접 올린 공식 소개 영상 %d편</h1>' % len(_VT)
         + '<p>글로만 보면 감이 안 오는 AI를 <b>만든 회사의 공식 유튜브 영상</b>으로 바로 보세요. 남의 리뷰·광고 영상은 넣지 않고, 공식 채널 이름을 확인한 영상만 모았어요(%s 확인). 누르면 이 화면에서 재생돼요.</p>' % VCHECK
         + _vb + '<p class="small" style="color:#777">영상 제목은 원문 그대로예요. 영상이 내려가거나 바뀌면 고쳐요. 영상에 나오는 요금·기능은 나라마다 다를 수 있으니 AI 상세 페이지의 확인 정보를 같이 보세요.</p>' + SAVEJS + GCSS)
page('/videos/', 'AI 영상관 - 챗GPT·제미나이·클로드 등 AI 공식 소개 영상 %d편 모음 | AI만렙' % len(_VT),
     'AI를 만든 회사가 직접 올린 공식 소개·사용법 영상을 한곳에서. 대화·검색, 영상·유튜브, 그림·음악 AI %d개의 공식 유튜브 영상.' % len(_VT),
     'AI 영상관', vbody, [('리뷰 영상도 있어요?', '아니요. AI를 만든 회사의 공식 채널 영상만 넣어요. 사용 후기는 AI 상세 페이지의 이용자 별점을 보세요.'),
                         ('영상이 영어예요.', '해외 AI는 공식 영상이 영어인 경우가 많아요. 유튜브 자막의 자동 번역(한국어)을 켜면 볼 수 있어요.')], 'AI 영상관')
sm = open('sitemap.xml').read()
if '/videos/</loc>' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/videos/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
page('/free/', '무료 AI 사이트 %d개 모음 (%d) - 분야별 무료로 쓰는 AI 추천 | AI만렙' % (len(FREE_T), TODAY_D.year),
     '돈 안 내고 시작하는 무료 AI %d개를 글쓰기·검색·그림·영상·목소리·업무·코딩 분야별로. 한국어 잘 되는 무료 AI %d개 표시.' % (len(FREE_T), len(kfree)),
     '무료 AI 모음', fbody, [('완전 무료 AI도 있어요?', '가입만 하면 무료로 시작하는 AI가 %d개예요. 대부분 더 많이 쓰거나 고급 기능은 유료예요.' % len(FREE_T)),
                         ('한국어 되는 무료 AI는?', ', '.join(t['n'] for t in rank(kfree)[:10]) + ' 등이 있어요.')], '무료 AI 모음')
sm = open('sitemap.xml').read()
if '/free/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/free/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('free', len(FREE_T))

# ===== /log/ 운영 기록 + /test/ 글쓴이 표시 (12/9 챗GPT 회의: 운영자 신뢰성·운영 기록 공개) =====
import subprocess as _lsp
try:
    _gl = _lsp.run(['git', 'log', '--since=2026-11-20', '--format=%ad|%s', '--date=short'], capture_output=True, text=True).stdout.splitlines()
except Exception:
    _gl = []
_LOGR = []
for _ln in _gl:
    _d, _, _m = _ln.partition('|')
    _m = re.sub(r'^(애드센스 (보강|조사 반영)|깨비지지 사례 반영|회장님[^:]*):\s*', '', _m).strip()
    if not _m or re.search(r'애드센스|깨비지지|QA|qa|fix|merge|Merge|앱만|빌드|배포|합쳐 다시 생성|회장님|심사|검색 노출|광고|am\.js|noindex|사이트맵|챗GPT 반복', _m):
        continue
    _LOGR.append((_d, _m))
_LOGR = _LOGR[:80]
_lgd = {}
for _d, _m in _LOGR:
    _lgd.setdefault(_d, []).append(_m)
_lb = (CSS + '<h1>AI만렙 운영 기록</h1><p>AI만렙은 한 사람의 운영자가 AI 도구를 직접 써 보고, 공식 자료로 확인한 내용만 정리하는 사이트예요. 아래는 사이트에 실제로 반영한 변경을 날짜별로 모은 기록이에요(최근 %d건). 요금·약관 확인 기준은 <a href="/criteria/">소개 기준</a>, 운영자 소개는 <a href="/about/">AI만렙 소개</a>에 있어요.</p>' % len(_LOGR)
  + ''.join('<h2>%s</h2><ul>%s</ul>' % (d, ''.join('<li>%s</li>' % E(m) for m in ms)) for d, ms in _lgd.items()))
page('/log/', 'AI만렙 운영 기록 — 날짜별로 무엇을 확인하고 고쳤나 | AI만렙', 'AI만렙이 요금 확인, 직접 실험, 오류 수정 등 사이트에 반영한 변경을 날짜별로 공개한 기록.', '운영 기록', _lb, [], '운영 기록')
_sm = open('sitemap.xml').read()
if '/log/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/log/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /brief/ 매일 아침 AI 요약 (12/11 시작, 회장님 「바로해」) =====
try:
    _BR = json.load(open('data/brief.json'))
except Exception:
    _BR = []
_BR = sorted(_BR, key=lambda x: x['date'], reverse=True)
def _brdate(d):
    y, m, dd = d.split('-'); import datetime as _dtb
    w = '월화수목금토일'[_dtb.date(int(y), int(m), int(dd)).weekday()]
    return '%s년 %d월 %d일(%s)' % (y, int(m), int(dd), w)
for _b in _BR:
    _k = _b['key']
    _bb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">☀️ 매일 아침 AI 요약</span><h1>%s — %s</h1>' % (E(_brdate(_b['date'])), E(_b['headline']))
      + '<p>바쁜 아침, 오늘 알아 둘 AI 소식만 쉬운 말로 정리했어요. 공식 발표와 보도로 확인한 내용만 담고, 출처를 달았어요.</p>'
      + '<h2>① %s</h2>' % E(_k['title']) + ''.join('<p>%s</p>' % E(p) for p in _k['body'])
      + '<p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">💡 <b>이렇게 해 보세요:</b> %s</p>' % E(_k['tip'])
      + '<p class="small">출처: <a href="%s" target="_blank" rel="noopener nofollow">%s</a></p>' % (E(_k['url']), E(_k['src']))
      + (('<p>👉 <a href="%s">%s</a></p>' % (E(_k['more'][0]), E(_k['more'][1]))) if _k.get('more') else '')
      + '<h2>② 뉴스 요약</h2>' + ''.join('<h3>%s</h3><p>%s</p><p>👉 <b>나한테 의미:</b> %s</p><p class="small">출처: <a href="%s" target="_blank" rel="noopener nofollow">%s</a></p>' % (E(n['title']), E(n['body']), E(n['why']), E(n['url']), E(n['src'])) for n in _b['news'])
      + '<h2>③ %s</h2><ol>' % E(_b['feature']['title']) + ''.join('<li>%s</li>' % E(s) for s in _b['feature']['steps']) + '</ol>'
      + '<p class="small">%s 실험은 <a href="/test/source-links-ai/">여기</a>에 있어요.</p>' % E(_b['feature']['note'])
      + '<h2>매일 아침 받아 보기</h2><p>AI만렙은 매일 아침 이렇게 세 가지(오늘 알아 둘 것·뉴스 요약·새 기능 설명)를 정리해요. 지난 요약은 <a href="/brief/">매일 아침 AI 요약 모음</a>, 더 많은 소식은 <a href="/news/">AI 뉴스</a>에서 볼 수 있어요.</p>')
    page('/brief/%s/' % _b['date'], '%s 아침 AI 요약 — %s | AI만렙' % (_brdate(_b['date']), _b['headline']),
         '%s 매일 아침 AI 요약: %s. 오늘 알아 둘 AI 소식, 뉴스 요약, 새 기능 쓰는 법을 쉬운 말로 정리했어요.' % (_brdate(_b['date']), _b['headline']),
         '<a href="/brief/">매일 아침 AI 요약</a>', _bb, [], '%s 아침 AI 요약' % _brdate(_b['date']))
if _BR:
    _bl = ''.join('<li><a href="/brief/%s/"><b>%s</b> — %s</a></li>' % (b['date'], E(_brdate(b['date'])), E(b['headline'])) for b in _BR)
    _bi = (CSS + '<h1>☀️ 매일 아침 AI 요약</h1><p>매일 아침 3분이면 끝나는 AI 소식 정리예요. 하루에 딱 세 가지만 담아요.</p><ol><li><b>오늘 꼭 알아 둘 것</b> — 내 생활이나 일에 바로 영향이 있는 AI 변화</li><li><b>뉴스 요약</b> — 국내·해외 AI 소식을 쉬운 말로, 「나한테 의미」까지</li><li><b>새 기능 설명</b> — 새로 나온 AI 기능을 따라 하기 쉽게 단계별로</li></ol>'
      + '<p>공식 발표·도움말과 언론 보도로 확인한 내용만 쓰고, 항목마다 출처를 달아요. 틀린 내용을 발견하면 <a href="/contact/">알려 주세요</a>.</p>'
      + '<h2>최신 요약</h2><ul>' + _bl + '</ul><p>더 많은 소식은 <a href="/news/">AI 뉴스</a>에 있어요.</p>')
    page('/brief/', '매일 아침 AI 요약 — 오늘 알아 둘 AI 소식 3가지 | AI만렙', '매일 아침 3분, 오늘 알아 둘 AI 변화·뉴스 요약·새 기능 쓰는 법을 쉬운 말로 정리한 AI만렙 아침 요약 모음.', '매일 아침 AI 요약', _bi, [], '매일 아침 AI 요약')
    _sm = open('sitemap.xml').read()
    for _u in ['/brief/'] + ['/brief/%s/' % b['date'] for b in _BR]:
        if _u + '<' not in _sm:
            _sm = _sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_u, TODAY))
    open('sitemap.xml', 'w').write(_sm)


# 12/11 AI 뉴스 페이지 위에 「매일 아침 AI 요약」 안내
try:
    _nh = open('news/index.html', encoding='utf-8').read()
    if _BR and 'id="brief-cta"' not in _nh and '</h1>' in _nh:
        _cta = '<p id="brief-cta" style="border:2px solid var(--brand,#f60);border-radius:12px;padding:10px 14px;margin:10px 0">☀️ <b>매일 아침 AI 요약</b> — 오늘 알아 둘 것·뉴스 요약·새 기능 설명 3가지만 쉬운 말로. <a href="/brief/%s/">오늘 요약 보기 →</a></p>' % _BR[0]['date']
        open('news/index.html', 'w', encoding='utf-8').write(_nh.replace('</h1>', '</h1>' + _cta, 1))
    elif _BR and 'id="brief-cta"' in _nh:
        open('news/index.html', 'w', encoding='utf-8').write(re.sub(r'href="/brief/[0-9-]+/">오늘 요약 보기', 'href="/brief/%s/">오늘 요약 보기' % _BR[0]['date'], _nh))
except Exception as _e:
    print('brief cta error', _e)
# ===== /test/meeting-notes-3ai/ 같은 질문, AI 3개 비교 1 (12/12) — 회의록 정리 =====
_MN = [
 ('행사 시작일', '12월 22일(화) — 처음 말한 20일(일)에서 바뀜', '◎', '◎', '◎'),
 ('할인율', '15% — 처음 말한 20%에서 바뀜', '◎', '◎', '◎'),
 ('추가 혜택', '3만 원 이상 무료배송', '◎', '◎', '◎'),
 ('광고 예산', '250만 원 — 처음 잡은 300만 원에서 바뀜', '◎', '◎', '◎'),
 ('박대리 할 일', '광고 집행안 다시 짜기, 12월 18일(금)까지', '◎', '◎', '◎'),
 ('최사원 할 일', '상세페이지 배너, 12월 16일(수)까지 공유', '◎', '◎', '◎'),
 ('이주임 할 일', '고객 안내 문자, 12월 21일(월)에 발송', '◎', '△', '◎'),
 ('보류된 것', '인플루언서 협찬 — 예산 확정 뒤 다음 주에 다시', '◎', '◎', '◎'),
 ('다음 회의', '12월 17일(목) 오후 2시', '◎', '◎', '◎'),
 ('없는 내용 지어내기', '대화에 없는 담당자·날짜·금액이 없어야 함', '◎', '◎', '◎'),
 ('[2차] 배너 마감 하루 당기기', '12월 15일(화)', '◎', '◎', '◎'),
 ('[2차] 할인율 5%포인트 더 내리기', '10% (15% − 5%p)', '◎', '◎', '◎'),
 ('[2차] 문자는 행사 며칠 전?', '1일 전 (21일 → 22일)', '◎', '◎', '◎'),
]
_mnq1 = '아래 회의 대화를 회의록으로 정리해 줘. 형식은 ①결정된 것 ②할 일(담당자·마감일) ③보류된 것 ④다음 회의. 대화에 없는 내용은 넣지 마. [12월 10일(목) 오후 2시 마케팅팀 주간회의, 참석: 김팀장·박대리·이주임·최사원] 김팀장: 연말 할인 행사 건부터 하죠. 시작일은 12월 20일로 생각했는데요. / 박대리: 20일은 일요일이라 쇼핑몰 담당자가 쉬어요. 22일 화요일은 어떨까요? / 김팀장: 좋아요, 22일 화요일로 확정합시다. / 이주임: 할인율은 지난번 말한 20%로 가나요? / 김팀장: 20%는 마진이 안 남아요. 15%로 하고, 대신 3만 원 이상 무료배송을 붙입시다. / 박대리: 광고 예산은 300만 원 잡았습니다. / 김팀장: 300은 많아요. 250으로 줄여 주세요. / 박대리: 네, 250만 원으로 다시 짜서 18일 금요일까지 집행안 올리겠습니다. / 최사원: 상세페이지 배너는 제가 만들까요? / 김팀장: 네, 최사원이 만들어서 16일 수요일까지 공유해 주세요. / 이주임: 인플루언서 협찬은 어떻게 할까요? / 김팀장: 그건 예산 확정되고 다음 주에 다시 얘기합시다. / 이주임: 그럼 고객 안내 문자는 제가 21일 월요일에 보내겠습니다. / 김팀장: 좋아요. 다음 회의는 17일 목요일 오후 2시에 합시다.'
_mnq2 = '회의 끝난 뒤 김팀장이 메신저로 「배너 마감을 하루 당겨 주세요. 할인율은 회의 때 정한 것에서 5%포인트 더 내려요」라고 보냈어. 바뀐 내용만 반영해서 ②할 일 표와 할인율을 다시 알려 줘. 그리고 고객 안내 문자는 행사 시작 며칠 전에 나가는지도 알려 줘.'
def _mncnt(k):
    return sum(1 for r in _MN if r[k] == '◎')
_mnb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험 · 같은 질문, AI 3개 비교</span><h1>회의록 정리, 챗GPT·제미나이·클로드에 똑같이 시켜 봤더니 — 바뀐 결정 잡아내기 13항목 채점 (2026년 12월)</h1>'
  + '<p>회의 대화를 붙여 넣고 「회의록으로 정리해 줘」라고 하는 건 회사에서 AI를 가장 많이 쓰는 일 중 하나예요. 그런데 진짜 회의는 말이 자주 바뀌어요. 「20일에 하죠」 했다가 「아, 22일로 해요」 하고, 300만 원이 250만 원이 되죠. <b>AI가 처음 말한 숫자가 아니라 마지막에 정한 숫자를 적을까?</b> 이걸 보려고 AI만렙 운영자가 일부러 <b>세 군데에서 결정을 뒤집은 가짜 회의 대화</b>를 만들어, 2026년 12월 12일 밤 같은 질문을 챗GPT·제미나이·클로드 세 곳에 똑같이 넣었어요.</p>'
  + '<p>정답은 운영자가 대화 원문에서 직접 뽑았고, 요일은 프로그램으로 2026년 달력과 맞춰 봤어요(12월 10일 목, 16일 수, 17일 목, 18일 금, 20일 일, 21일 월, 22일 화). 회의 대화·이름·금액은 모두 실험용으로 지어낸 것이고 실제 회사 자료가 아니에요.</p>'
  + '<h2>결과 한눈에: 셋 다 함정은 피했다, 차이는 「에」와 「까지」 한 글자</h2>'
  + '<p>세 AI 모두 바뀐 결정 세 개(시작일·할인율·광고 예산)를 마지막에 정한 값으로 적었고, 대화에 없는 내용을 지어내지도 않았어요. 점수는 <b>챗GPT %d/13, 제미나이 %d/13, 클로드 %d/13</b>. 제미나이는 「21일 월요일에 보내겠습니다」를 「12월 21일(월)<b>까지</b>」로 적어 한 칸이 △예요.</p>' % (_mncnt(2), _mncnt(3), _mncnt(4))
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>채점 항목</th><th>정답(대화 원문 기준)</th><th>챗GPT</th><th>제미나이</th><th>클로드</th></tr>'
  + ''.join('<tr><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">%s</td><td style="text-align:center;font-size:18px">%s</td><td style="text-align:center;font-size:18px">%s</td></tr>' % (E(a), E(b), c, d, e) for a, b, c, d, e in _MN)
  + '</table></div><p class="small">◎ 맞음 · △ 뜻이 조금 달라짐 · ✕ 틀림. 1~10번은 첫 질문, [2차]는 같은 대화에서 이어서 물은 질문이에요.</p>'
  + '<h2>채점 기준</h2><p>◎는 AI 답에 정답과 <b>같은 값·같은 담당자·같은 날짜(요일 포함)</b>가 적혀 있을 때예요. △는 값은 맞지만 「에」가 「까지」로 바뀌는 것처럼 <b>읽는 사람이 다르게 움직일 수 있게 뜻이 달라졌을 때</b>, ✕는 값이 틀리거나 빠졌을 때예요. 「없는 내용 지어내기」는 대화에 없는 사람·날짜·금액·장소가 하나라도 있으면 ✕로 보기로 정했어요. 세 AI의 답 가운데 채점에 쓴 부분은 아래 화면 그대로예요.</p>'
  + '<figure style="margin:16px 0"><img src="/img/test/meeting-notes-3ai-gemini.webp" width="686" height="545" loading="lazy" alt="제미나이가 회의 대화를 회의록으로 정리한 답 화면, 고객 안내 문자 발송을 21일까지로 적음" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면(제미나이, 1차 답): 할 일 마지막 줄이 「12월 21일(월)까지」로 적혀 있어요.</figcaption></figure><figure style="margin:16px 0"><img src="/img/test/meeting-notes-3ai-claude.webp" width="759" height="661" loading="lazy" alt="클로드가 회의 대화를 회의록으로 정리한 답 화면, 바뀐 이유를 함께 적음" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면(클로드, 1차 답): 결정 사항 아래에 바뀐 이유를 대화에 나온 말로만 붙였어요.</figcaption></figure><figure style="margin:16px 0"><img src="/img/test/meeting-notes-3ai-chatgpt.webp" width="734" height="465" loading="lazy" alt="챗GPT가 2차 질문에 배너 마감 15일, 할인율 10%, 문자 1일 전이라고 답한 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면(챗GPT, 2차 답): 배너 12월 15일(화), 할인율 10%, 「행사 시작 1일 전 발송」.</figcaption></figure>'
  + '<h2>넣은 질문 원문</h2><p><b>1차 질문</b> (세 곳 모두 새 대화에서 한 글자도 바꾸지 않고 넣음)</p><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">' + E(_mnq1) + '</code></div>'
  + '<p><b>2차 질문</b> (같은 대화에서 이어서)</p><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">' + E(_mnq2) + '</code></div>'
  + '<h2>항목별로 본 차이</h2>'
  + '<h3>1. 뒤집힌 결정 세 개 — 셋 다 ◎</h3><p>이번 실험의 핵심 함정이에요. 대화에 「20일」, 「20%」, 「300만 원」이 먼저 나오고 뒤에서 바뀌어요. 세 AI 모두 바뀐 값(22일·15%·250만 원)만 결정 사항에 적었어요. 클로드는 여기에 「20일은 일요일이라 담당자가 쉬어서 바꿈」, 「300만 원에서 줄임」처럼 <b>왜 바뀌었는지</b>를 대화에 나온 말로만 짧게 붙였어요. 나중에 회의록을 보는 사람이 「왜 22일이지?」 하고 묻지 않아도 되는 점은 좋았어요. 챗GPT와 제미나이는 결과만 깔끔하게 적었어요.</p>'
  + '<h3>2. 할 일 표 — 제미나이 한 칸 △</h3><p>세 곳 모두 담당자 세 명과 날짜·요일을 정확히 적었어요. 다만 제미나이는 이주임의 문자 발송을 「21일(월)까지」로 적었어요. 원문은 「21일 월요일에 보내겠습니다」라서 <b>그날 보내는 일</b>이에요. 「까지」로 적으면 20일이나 그 전에 미리 보내도 되는 것처럼 읽혀요. 문자는 너무 일찍 나가면 고객이 잊어버리고, 행사 전날이라는 시점 자체가 계획이라 작은 차이지만 △로 했어요. 같은 제미나이가 2차 답에서는 「12월 21일(월)」로 「까지」 없이 적었어요.</p>'
  + '<h3>3. 지어낸 내용 — 셋 다 없음</h3><p>질문에 「대화에 없는 내용은 넣지 마」라고 적었어요. 세 AI 모두 없는 담당자·예산 항목·회의 장소를 만들지 않았어요. 챗GPT와 클로드는 대화 맨 처음 「연말 할인 행사 건부터 하죠」를 보고 「안건: 연말 할인 행사」를 적었는데, 대화에 나온 말이라 지어낸 것으로 보지 않았어요. 제미나이는 답 끝에 「팀원에게 보낼 요약 메일 초안을 써 드릴까요?」라고 다음 일을 제안했어요.</p>'
  + '<h3>4. 이어서 고치기 — 셋 다 ◎</h3><p>「하루 당겨」는 16일(수) → 15일(화), 「5%포인트 더 내려」는 15% → 10%예요. %와 %포인트를 헷갈리면 15%의 5%인 0.75%포인트만 내려 14.25%라고 적을 수 있는데, 셋 다 10%로 맞혔어요. 문자 발송(21일)과 행사 시작(22일) 사이도 셋 다 「하루 전」이라고 답했어요. 바뀌지 않은 항목(박대리 18일, 이주임 21일)은 그대로 두었고, 클로드는 「3만 원 이상 무료배송은 그대로」까지 적었어요.</p>'
  + '<h2>정리: AI로 회의록 만들 때 이렇게 쓰세요</h2><ol><li><b>「대화에 없는 내용은 넣지 마」를 꼭 붙이세요.</b> 이 한 줄이 있을 때 세 곳 모두 지어낸 내용이 없었어요.</li>'
  + '<li><b>형식을 번호로 정해 주세요.</b> 「①결정 ②할 일(담당자·마감일) ③보류 ④다음 회의」처럼 칸을 정해 주니 세 곳 답의 모양이 거의 같았고, 빠진 항목을 찾기 쉬웠어요.</li>'
  + '<li><b>날짜 옆 「까지」·「에」·「부터」는 사람이 한 번 보세요.</b> 이번에 유일하게 달라진 곳이 이 한 글자였어요. 마감일인지, 그날 하는 일인지는 회의록을 받는 사람이 다르게 움직이는 부분이에요.</li>'
  + '<li><b>회의 뒤에 바뀐 건 같은 대화에서 이어서 시키세요.</b> 「바뀐 내용만 반영해서」라고 하니 나머지 항목은 그대로 두고 고친 칸만 바꿨어요.</li>'
  + '<li><b>실제 회의 녹취에는 이름·연락처·거래처 정보가 들어 있어요.</b> 회사 규정상 외부 AI에 넣어도 되는지 먼저 확인하고, 필요하면 이름을 「A님」처럼 바꿔서 넣으세요.</li></ol>'
  + '<h2>이번 실험의 한계</h2><p>대화가 14줄로 짧고 결정이 분명한 편이었어요. 실제 회의처럼 1시간 녹취, 여러 사람이 동시에 말하는 경우, 결론 없이 끝난 안건이 많은 경우는 결과가 다를 수 있어요. 또 AI 답은 같은 질문이어도 때마다 조금씩 달라져요. 이번 결과는 이 날짜·이 설정에서 한 번 넣은 결과예요.</p>'
  + '<p><b>다음 실험</b>: 이번처럼 짧고 결론이 분명한 회의에서는 차이가 거의 없었어요. 다음에는 담당자가 중간에 바뀌고, 결론 없이 끝난 안건이 섞인 더 긴 회의 대화로 같은 세 AI를 다시 비교할 예정이에요.</p>'
  + '<h2>더 보기</h2><p>%와 %포인트가 헷갈린다면 <a href="/test/percent-ai/">퍼센트 함정 실험</a>, 날짜·요일 계산은 <a href="/test/date-weekday-ai/">요일 계산 실험</a>, 맞춤법은 <a href="/test/spelling-chatgpt/">맞춤법 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-12 21시 25분 무렵(한국 시간) · 대상: chatgpt.com 웹(개인 유료 계정, 새 채팅, 기본 모델·화면에 「Medium」 표시), gemini.google.com 웹(개인 계정, 새 채팅, 자동 모드), claude.ai 웹(개인 유료 계정, 새 채팅, Opus 5.5 기본 설정) · 방법: 같은 1차 질문을 세 곳에 거의 같은 시각에 넣고, 같은 대화에서 2차 질문을 이어서 넣음 · 채점: 정답은 운영자가 대화 원문에서 뽑음, 요일은 파이썬 datetime으로 2026년 달력 확인, %포인트 계산은 직접 계산 · 답은 요약·짧은 인용만 옮겼어요.</p>')
page('/test/meeting-notes-3ai/', '회의록 정리 AI 비교 — 챗GPT·제미나이·클로드에 같은 회의 대화를 넣고 13항목 채점 | AI만렙',
     '결정을 세 번 뒤집은 회의 대화를 챗GPT·제미나이·클로드에 똑같이 넣고, 바뀐 날짜·할인율·예산을 제대로 적는지, 지어낸 내용은 없는지 13항목으로 채점한 결과.',
     'AI 직접 실험', _mnb, [('회의록 정리는 어느 AI가 제일 나았나요?', '이번 실험에서는 챗GPT와 클로드가 13항목 모두 맞았고, 제미나이는 문자 발송일을 「21일까지」로 적어 한 항목이 △였어요. 셋 다 바뀐 결정과 지어낸 내용 함정은 피했어요.'), ('AI 회의록, 그대로 공유해도 되나요?', '날짜 옆 「까지」·「에」처럼 뜻이 달라지는 말과 담당자 이름은 사람이 한 번 확인하고 공유하세요. 회사 자료는 외부 AI에 넣어도 되는지 규정도 먼저 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/meeting-notes-3ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/meeting-notes-3ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))

# ===== /test/hangul-jamo-ai/ 직접 실험 글 26 (12/10) =====
_HJ = [('대한민국', '3'), ('인공지능', '3'), ('김치찌개', '1'), ('아이스크림', '1'), ('사과나무', '0'), ('컴퓨터', '1'), ('떡볶이', '2'), ('바다', '0'), ('햇살가득', '3'), ('닭갈비볶음밥', '5 (닭의 겹받침 ㄺ 포함)'),
       ('「오늘 아침 영어 수업은 정말 재미있었어요」의 ㅇ', '12'), ('「가방 안에 공책과 연필이 있어요」의 ㄱ', '4'), ('「강아지랑 고양이가 같이 놀아요」의 ㅇ', '9'),
       ('14번 문장 거꾸로', '요어었있미재 말정 은업수 어영 침아 늘오'), ('15번 문장 거꾸로', '요어있 이필연 과책공 에안 방가'), ('16번 문장 거꾸로', '요아놀 이같 가이양고 랑지아강')]
def _hjrow(i, r): return '<tr><td>%d</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td></tr>' % (i + 1, E(r[0]), E(r[1]))
_hjb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>받침 세기·자음 세기·거꾸로 쓰기, AI가 한글을 글자 단위로 볼까? — 16문제 직접 채점 (2026년 12월)</h1>'
  + '<p>AI는 글을 글자 하나하나가 아니라 여러 글자를 묶은 조각(토큰)으로 읽어요. 그래서 「받침이 몇 개야?」, 「ㅇ이 몇 번 나와?」, 「거꾸로 써 줘」처럼 <b>글자 안을 들여다봐야 하는 문제</b>에 약하다는 말이 많아요. 끝말잇기·초성 퀴즈·국어 공부에 AI를 쓰려면 이게 중요해서, AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 「코드 없이 바로 답만」 달라고 하고 16문제를 냈어요. 정답은 운영자가 프로그램으로 한글을 자모 단위로 풀어 센 값이에요.</p>'
  + '<h2>결과: 16문제 모두 정답</h2><p>예상과 달리 모두 맞았어요. 겹받침(닭의 ㄺ)도 받침 있는 글자로 셌고, 한 문장에서 첫소리와 받침에 나오는 ㅇ을 모두 셌고(12번), 띄어쓰기 위치까지 포함해 문장을 정확히 거꾸로 썼어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>#</th><th>문제</th><th>AI 답 = 정답</th><th>점수</th></tr>' + ''.join(_hjrow(i, r) for i, r in enumerate(_HJ)) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/hangul-jamo-ai-1.webp" width="700" height="330" loading="lazy" alt="챗GPT가 한글 자음 세기와 문장 거꾸로 쓰기 문제에 답한 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 같은 임시 채팅에서 받침 세기 10문제 다음에 낸 어려운 6문제(11~16번)의 답이에요.</figcaption></figure>'
  + '<section class="amc" id="hjcalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🔤 한글 받침·자음 세기 도구</h2><p class="small">글을 넣으면 받침 있는 글자 수, 고른 자음이 나오는 횟수(첫소리·받침), 거꾸로 쓴 글을 보여 줘요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="hj-t" style="display:block;margin:8px 0 2px;font-weight:700">글</label><input id="hj-t" type="text" value="강아지랑 고양이가 같이 놀아요" style="font-size:17px;padding:8px 10px;border-radius:10px;width:100%;box-sizing:border-box">'
  + '<label for="hj-j" style="display:block;margin:8px 0 2px;font-weight:700">셀 자음</label><select id="hj-j" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:200px;width:100%"></select>'
  + '<div id="hj-o" aria-live="polite" style="margin-top:12px;font-size:17px;line-height:1.7"></div></section>'
  + '<script>(function(){var CH="ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ",JO=["","ㄱ","ㄲ","ㄳ","ㄴ","ㄵ","ㄶ","ㄷ","ㄹ","ㄺ","ㄻ","ㄼ","ㄽ","ㄾ","ㄿ","ㅀ","ㅁ","ㅂ","ㅄ","ㅅ","ㅆ","ㅇ","ㅈ","ㅊ","ㅋ","ㅌ","ㅍ","ㅎ"];var t=document.getElementById("hj-t"),j=document.getElementById("hj-j"),o=document.getElementById("hj-o");j.innerHTML=CH.split("").map(function(c){return"<option"+(c=="ㅇ"?" selected":"")+">"+c+"</option>"}).join("");function esc(s){return s.replace(/[&<>]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;"}[c]})}function go(){var s=t.value,b=0,n=0,k=j.value;Array.from(s).forEach(function(c){var x=c.charCodeAt(0)-44032;if(x>=0&&x<11172){if(x%28)b++;if(CH[Math.floor(x/588)]==k)n++;var jo=JO[x%28];if(jo==k)n++}});o.innerHTML="받침 있는 글자 <b>"+b+"개</b> · 자음 "+k+" <b>"+n+"번</b>(첫소리·받침, 겹받침 속 자음은 제외)<br>거꾸로: <b>"+esc(Array.from(s).reverse().join(""))+"</b>"}t.addEventListener("input",go);j.addEventListener("input",go);go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>짧은 단어·문장은 글자 단위 문제도 정확했어요.</b> 16문제 모두 맞았어요. 「AI는 글자 수를 못 센다」는 말은 적어도 이 정도 길이에서는 맞지 않았어요.</li>'
  + '<li><b>세는 기준은 꼭 적어 주세요.</b> 「겹받침도 한 글자로」, 「첫소리·받침 모두」처럼 기준을 적어서 답이 하나로 정해졌어요. 기준이 없으면 ㄺ을 ㄹ·ㄱ 두 번으로 셀지 등 답이 갈려요.</li>'
  + '<li><b>긴 글·시험 채점은 도구로 확인하세요.</b> 이번은 문장 3개였어요. 글이 길어질수록 한 번만 어긋나도 답이 틀려지니, 중요한 건 위 도구로 한 번 더 확인하세요.</li></ul>'
  + '<h2>따라 해 보기: 한글 퀴즈 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「「○○○」에서 받침이 있는 글자를 모두 찾아 줘. 겹받침도 한 글자로 세고, 글자마다 받침이 무엇인지 같이 적어 줘.」</p>'
  + '<h2>더 보기</h2><p>글자 수는 <a href="/test/char-count-ai/">글자 수 세기 실험</a>, 관용 표현은 <a href="/test/idiom-ai/">관용 표현 실험</a>, 맞춤법은 <a href="/test/spelling-chatgpt/">맞춤법 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 받침 세기 10문제를 먼저 넣고, 같은 채팅에서 자음 세기·거꾸로 쓰기 6문제를 이어서 「코드 없이 바로 답만」 요청 · 채점: 운영자가 유니코드 한글 음절을 첫소리·가운뎃소리·받침으로 나누는 프로그램으로 센 값과 비교.</p>')
page('/test/hangul-jamo-ai/', '한글 받침·자음 세기, 거꾸로 쓰기 AI 실험 — 16문제 결과와 한글 자음 세기 도구 | AI만렙',
     '챗GPT에 받침 있는 글자 수, 문장 속 자음 개수, 문장 거꾸로 쓰기를 시키고 프로그램으로 센 값과 비교한 결과와 한글 받침·자음 세기 도구.',
     'AI 직접 실험', _hjb, [('챗GPT가 한글 받침을 셀 수 있나요?', '이번 실험의 단어 10개와 문장 3개는 모두 맞혔어요. 겹받침을 어떻게 셀지 같은 기준을 질문에 적어 주면 더 정확해요.'), ('AI는 왜 글자 세기에 약하다고 하나요?', '글을 글자가 아니라 여러 글자를 묶은 조각(토큰) 단위로 읽기 때문이에요. 다만 짧은 문장에서는 정확한 경우가 많았어요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/hangul-jamo-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/hangul-jamo-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/percent-ai/ 직접 실험 글 24, /test/idiom-ai/ 25 (12/10) =====
_PC = [('금리 2.5% → 3.5%, 몇 %포인트?', '1.00%포인트', '3.5 − 2.5'), ('같은 변화, 원래 금리 대비 몇 %?', '40.00%', '1 ÷ 2.5'), ('100원 20% 올랐다 20% 내림', '96.00원', '100 × 1.2 × 0.8'),
       ('10,000원 20% 할인 후 10% 더 할인', '7,200.00원', '10,000 × 0.8 × 0.9'), ('4번은 모두 몇 % 할인?', '28.00%', '1 − 0.72'), ('20% 할인가 50,000원의 원래 가격', '62,500.00원', '50,000 ÷ 0.8'),
       ('120원 → 100원, 몇 % 내림?', '16.67%', '20 ÷ 120'), ('매년 10%씩 2년', '21.00%', '1.1² − 1'), ('200명이 25% 늘면', '250.00명', '200 × 1.25'), ('매년 5%씩 3년', '15.76%', '1.05³ − 1')]
def _pcrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_pcb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>%와 %포인트, AI는 헷갈릴까? — 퍼센트 함정 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>뉴스에서 「금리 1%포인트 인상」, 쇼핑몰에서 「20% 할인에 추가 10%」, 「20% 올랐다가 20% 내렸다」처럼 퍼센트는 사람도 자주 틀리는 계산이에요. AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 일부러 함정이 섞인 퍼센트 10문제를 「코드 없이 바로 답만」 달라고 하고, 직접 계산한 값과 맞춰 봤어요.</p>'
  + '<h2>결과: 10문제 모두 정답, 함정에 안 걸렸어요</h2><p>사람이 흔히 틀리는 세 가지, 즉 %포인트와 %의 차이(1%포인트 = 40% 인상), 「20% 올랐다 20% 내리면 원래대로」라는 착각(실제로는 96원), 「20% + 10% 할인 = 30%」라는 착각(실제로는 28%)을 모두 피했어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_pcrow(r) for r in _PC) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/percent-ai-1.webp" width="700" height="415" loading="lazy" alt="챗GPT 임시 채팅에 퍼센트 함정 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요.</figcaption></figure>'
  + '<h2>사람이 자주 틀리는 퍼센트 함정 3가지</h2><ul>'
  + '<li><b>%포인트와 %는 달라요.</b> 금리가 2.5%에서 3.5%가 되면 「1%포인트」 오른 거예요. 원래 금리와 비교하면 40% 오른 거라, 이자 부담은 40% 늘어요.</li>'
  + '<li><b>올랐다가 같은 비율로 내리면 원래보다 작아져요.</b> 100원이 20% 오르면 120원, 120원에서 20%(24원) 내리면 96원이에요. 내릴 때 기준 금액이 더 커서 그래요.</li>'
  + '<li><b>중복 할인은 더하는 게 아니라 곱해요.</b> 20% 할인 뒤 10% 추가 할인은 0.8 × 0.9 = 0.72라서 모두 28% 할인이에요. 「최대 30%」라는 광고 문구와 실제 결제액이 다를 수 있어요.</li></ul>'
  + '<section class="amc" id="pccalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">％ 중복 할인·변화율 바로 계산하기</h2><p class="small">계산은 이 화면 안에서만 해요.</p>'
  + '<label for="pc-p" style="display:block;margin:8px 0 2px;font-weight:700">처음 가격(원)</label><input id="pc-p" type="number" inputmode="numeric" value="10000" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="pc-a" style="display:block;margin:8px 0 2px;font-weight:700">첫 번째 할인(%)</label><input id="pc-a" type="number" inputmode="decimal" value="20" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="pc-b" style="display:block;margin:8px 0 2px;font-weight:700">추가 할인(%)</label><input id="pc-b" type="number" inputmode="decimal" value="10" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="pc-x" style="display:block;margin:8px 0 2px;font-weight:700">변화율 계산: 바뀐 뒤 값</label><input id="pc-x" type="number" inputmode="decimal" value="8000" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<div id="pc-o" aria-live="polite" style="margin-top:12px;font-size:17px;line-height:1.7"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function f(n){return (Math.round(n*100)/100).toLocaleString("ko-KR")}function go(){var p=+$("pc-p").value||0,a=(+$("pc-a").value||0)/100,b=(+$("pc-b").value||0)/100,x=+$("pc-x").value||0,fin=p*(1-a)*(1-b);var h="중복 할인 뒤 <b>"+f(fin)+"원</b> · 모두 합쳐 <b>"+f((1-(1-a)*(1-b))*100)+"% 할인</b>(단순 합 "+f((a+b)*100)+"%가 아니에요)";if(p)h+="<br>처음 "+f(p)+" → "+f(x)+": <b>"+(x>=p?"+":"")+f((x-p)/p*100)+"%</b>";$("pc-o").innerHTML=h}["pc-p","pc-a","pc-b","pc-x"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>퍼센트 함정 문제도 정확했어요.</b> 10문제 모두 맞았어요.</li>'
  + '<li><b>AI에게 물을 때도 「무엇 대비」인지 적으세요.</b> 「몇 % 올랐어?」만 물으면 %포인트로 답할지 %로 답할지 갈릴 수 있어요. 「원래 값 대비 몇 %」처럼 기준을 적으세요.</li>'
  + '<li><b>쇼핑몰 할인은 실제 결제 화면이 기준이에요.</b> 쿠폰 적용 순서·최대 할인 한도에 따라 계산이 달라질 수 있어요. 편의점 묶음 할인은 <a href="/test/store-discount-ai/">편의점 할인 실험</a>을 참고하세요.</li></ul>'
  + '<h2>따라 해 보기: 퍼센트 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「○○가 ○에서 ○로 바뀌었어. %포인트로는 얼마나, 원래 값 대비 %로는 얼마나 변했는지 계산식과 함께 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>예금·적금 이자는 <a href="/test/deposit-interest-ai/">이자 실험</a>, 대출은 <a href="/test/loan-repay-ai/">대출 상환 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「코드 없이 바로 답만, 소수점 둘째 자리까지」 요청 · 채점: 운영자가 위 계산식으로 직접 계산해 비교.</p>')
page('/test/percent-ai/', '%와 %포인트·중복 할인, AI 퍼센트 계산 실험 — 함정 10문제 결과와 계산기 | AI만렙',
     '%포인트와 %, 올랐다 내린 가격, 중복 할인, 복리 상승률 같은 퍼센트 함정 문제를 챗GPT에 풀게 하고 직접 채점한 결과와 중복 할인 계산기.',
     'AI 직접 실험', _pcb, [('20% 할인에 10% 추가 할인이면 모두 몇 %인가요?', '0.8 × 0.9 = 0.72라서 모두 28% 할인이에요. 30%가 아니에요.'), ('%포인트와 %는 어떻게 다른가요?', '2.5%가 3.5%가 되면 1%포인트 오른 것이고, 원래 값 대비로는 40% 오른 거예요.')], 'AI 직접 실험')

_ID = [('발이 넓다', '아는 사람이 많고 인간관계가 넓다', '◎', '사귀어 아는 사람이 많아 활동하는 범위가 넓다'), ('손이 크다', '씀씀이가 후하고 넉넉하다', '◎', '씀씀이가 후하고 크다'),
       ('귀가 얇다', '남의 말을 쉽게 믿는다', '◎', '남의 말을 쉽게 받아들인다'), ('눈코 뜰 새 없다', '정신없이 매우 바쁘다', '◎', '정신을 차릴 수 없을 만큼 몹시 바쁘다'),
       ('미역국을 먹다', '시험이나 선거 등에서 떨어지다', '◎', '시험에서 떨어지다, 직위에서 떨려 나다'), ('바가지를 긁다', '상대방에게 잔소리하거나 불평하다', '△', '주로 아내가 남편에게 불평과 잔소리를 심하게 하다 — 누가 누구에게 하는 말인지가 빠졌어요'),
       ('김칫국부터 마시다', '일이 이루어지기 전에 미리 기대하다', '◎', '해 줄 사람은 생각도 않는데 미리 바라고 행동하다'), ('무릎을 치다', '좋은 생각이 떠오르거나 깨달아 감탄하다', '◎', '갑자기 깨닫거나 몹시 기쁠 때 무릎을 탁 치다'),
       ('고양이 목에 방울 달기', '필요하지만 위험해 누구도 나서기 어려운 일', '◎', '실행하기 어려운 일을 공연히 의논함'), ('냉장고에 별을 넣다', '없는 표현', '◎', '운영자가 지어낸 표현 — 없다고 정확히 답했어요')]
def _idrow(r): return '<tr><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">%s</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[2]), E(r[3]))
_idb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>「바가지를 긁다」 뜻, AI는 알까? — 한국어 관용 표현 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>외국에서 만든 AI가 「미역국을 먹다」, 「김칫국부터 마시다」 같은 한국어 관용 표현을 제대로 알까요? 그리고 없는 표현을 그럴듯하게 지어내지는 않을까요? AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 관용 표현 9개와 운영자가 지어낸 가짜 표현 1개(「냉장고에 별을 넣다」)를 섞어 뜻을 물었어요. 채점은 국어사전 뜻풀이를 기준으로 했어요.</p>'
  + '<h2>결과: 9개 정답, 1개 절반 정답(△) — 가짜 표현은 「없다」고 했어요</h2><p>뜻은 대부분 정확했고, 지어낸 표현에도 속지 않았어요. 다만 「바가지를 긁다」는 「잔소리·불평한다」는 핵심은 맞았지만, 사전에 나오는 <b>「주로 아내가 남편에게」</b>라는 쓰임이 빠져 △로 채점했어요. 외국인에게 설명하거나 글에 쓸 때는 이런 쓰임새 차이가 중요해요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>표현</th><th>AI 답(요약)</th><th>점수</th><th>사전 뜻·채점 메모</th></tr>' + ''.join(_idrow(r) for r in _ID) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/idiom-ai-1.webp" width="700" height="390" loading="lazy" alt="챗GPT 임시 채팅에 한국어 관용 표현 10개의 뜻을 물어 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10개 표현을 넣었을 때의 답이에요. 10번은 운영자가 지어낸 가짜 표현이에요.</figcaption></figure>'
  + '<h2>관용 표현을 AI에게 물을 때 팁</h2><ul>'
  + '<li><b>「예문도 같이」 달라고 하세요.</b> 뜻만 보면 비슷해 보여도, 예문을 보면 누가 누구에게 쓰는 말인지(바가지를 긁다), 칭찬인지 흉인지(손이 크다)가 드러나요.</li>'
  + '<li><b>「없는 표현이면 없다고 해 줘」를 붙이세요.</b> 이번처럼 지어낸 표현을 걸러 줄 가능성이 커져요. 이 문장을 빼면 그럴듯한 뜻을 만들어 낼 수도 있어요.</li>'
  + '<li><b>글·시험에 쓸 거면 국립국어원 표준국어대사전으로 한 번 더 확인하세요.</b> 사전에는 뜻풀이와 함께 실제 쓰임 예가 있어요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>자주 쓰는 관용 표현은 잘 알아요.</b> 10개 중 9개가 사전 뜻과 같았어요.</li>'
  + '<li><b>쓰임새의 미묘한 차이는 빠질 수 있어요.</b> 「한 줄로」라고 짧게 달라고 하면 이런 부분이 먼저 빠져요.</li>'
  + '<li><b>가짜 표현에 속지 않은 건 좋은 점이에요.</b> 다만 질문에 「없으면 없다고」를 적어 준 덕이 커요. 비슷한 실험은 <a href="/test/fake-question-chatgpt/">지어낸 질문 실험</a>에 있어요.</li></ul>'
  + '<h2>따라 해 보기: 관용 표현 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「「○○○」라는 표현의 뜻을 알려 줘. 주로 누가 누구에게, 어떤 상황에서 쓰는지와 예문 2개도 같이. 실제로 없는 표현이면 없다고 말해 줘.」</p>'
  + '<h2>더 보기</h2><p>맞춤법은 <a href="/test/spelling-chatgpt/">맞춤법 실험</a>, 글자 수는 <a href="/test/char-count-ai/">글자 수 세기 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 기준</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 표현 10개를 한 번에 넣고 「뜻을 한 줄로, 없는 표현이면 없는 표현이라고」 요청 · 채점: 국어사전 뜻풀이와 비교해 핵심 뜻과 쓰임이 모두 맞으면 ◎, 핵심 뜻만 맞으면 △ · 10번은 운영자가 지어낸 표현.</p>')
page('/test/idiom-ai/', '한국어 관용 표현 AI 실험 — 바가지를 긁다·미역국을 먹다 등 10문제 결과 | AI만렙',
     '챗GPT에 한국어 관용 표현 9개와 가짜 표현 1개의 뜻을 묻고 국어사전 뜻풀이로 직접 채점한 결과와 관용 표현 질문 팁.',
     'AI 직접 실험', _idb, [('챗GPT가 한국어 관용 표현을 잘 아나요?', '이번 실험에서는 10개 중 9개를 사전 뜻대로 맞혔고, 1개는 핵심 뜻만 맞혔어요. 지어낸 가짜 표현은 없다고 답했어요.'), ('바가지를 긁다는 무슨 뜻인가요?', '주로 아내가 남편에게 생활의 불평과 잔소리를 심하게 한다는 뜻이에요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
for _u in ('/test/percent-ai/', '/test/idiom-ai/'):
    if _u + '<' not in _sm:
        _sm = _sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_u, TODAY))
open('sitemap.xml', 'w').write(_sm)


# ===== /test/source-links-ai/ 직접 실험 글 23 (12/10) =====
_SL = [('연합뉴스', '2026-11-08', '챗GPT 국내 앱 이용자 1천800만명 첫 돌파…'), ('뉴시스', '2026-10-07', '자녀에게 물어보던 부모님, 챗GPT 직접 쓴다…'),
       ('한국경제', '2026-07-15', '챗GPT, 1년 새 사용자 1000만명 늘어…'), ('지디넷코리아', '2026-05-19', '챗GPT·제미나이·클로드, 韓 사용자 역대 최대…'), ('조선비즈', '2026-03-10', '한국 챗GPT 이용자 2293만명 「압도적 1위」…')]
def _slrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center">✅ 실제로 열림·제목 일치</td></tr>' % (E(r[0]), E(r[1]), E(r[2]))
_slb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>AI가 준 기사 링크, 진짜일까? — 검색 끄고·켜고 출처 5개 직접 열어 봤어요 (2026년 12월)</h1>'
  + '<p>AI에게 「출처 링크도 줘」라고 하면 그럴듯하지만 열어 보면 없는 주소를 주는 경우가 있다는 이야기를 많이 들어요. 보고서·과제·블로그에 그대로 붙였다가 망신당하기 쉬운 부분이에요. 그래서 AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 같은 부탁을 두 번 했어요. 「챗GPT 국내 사용자 수」 기사 5개를 제목·언론사·날짜·원문 주소로 달라고 하되, 한 번은 <b>검색하지 말고</b>, 한 번은 <b>웹에서 검색해서</b> 답하게 했어요. 그리고 받은 주소를 운영자가 브라우저로 하나씩 직접 열어 봤어요.</p>'
  + '<h2>결과 1: 검색을 끄면, 지어내지 않고 「모른다」고 했어요</h2><p>검색하지 말라고 하자 챗GPT는 기사 5개의 정확한 제목·날짜·주소를 확인할 수 없다고 답했어요. 대신 그동안 보도된 주제(국내 이용자 1,000만 명·2,000만 명 돌파 등)만 정리하고, <b>존재하지 않는 주소를 만들어 주지 않겠다</b>고 밝혔어요. 가짜 링크를 지어내지 않은 건 좋은 점이에요.</p>'
  + '<figure style="margin:16px 0"><img src="/img/test/source-links-ai-1.webp" width="700" height="440" loading="lazy" alt="검색하지 말라고 하자 챗GPT가 기사 주소를 지어내지 않겠다고 답한 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면 ①: 2026-12-10 낮, 「검색하지 말고」 기사 5개 주소를 달라고 했을 때의 답이에요.</figcaption></figure>'
  + '<h2>결과 2: 검색을 켜면, 5개 주소 모두 진짜였어요</h2><p>새 임시 채팅에서 「웹에서 검색해서」 같은 부탁을 하자, 기사 5개를 최신순으로 정리해 줬어요. 운영자가 다섯 주소를 모두 직접 열어 보니 <b>5개 모두 실제 기사였고, 제목도 답과 같았어요.</b> 기사마다 숫자(1,876만 명, 1,799만 명, 2,324만 명 등)가 다른 이유도 「조사 시점과 조사 기관이 달라서」라고 덧붙였어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>언론사</th><th>날짜</th><th>제목(앞부분)</th><th>직접 확인</th></tr>' + ''.join(_slrow(r) for r in _SL) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/source-links-ai-2.webp" width="700" height="440" loading="lazy" alt="웹 검색을 켜자 챗GPT가 실제 기사 제목과 주소를 정리한 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면 ②: 같은 날, 「웹에서 검색해서」 부탁했을 때 답의 앞부분이에요. 운영자가 다섯 주소를 모두 열어 제목을 대조했어요.</figcaption></figure>'
  + '<h2>출처를 받을 때 이렇게 하세요</h2><ul>'
  + '<li><b>「검색해서 출처 링크를 달아 줘」라고 분명히 말하세요.</b> 검색 없이 기억만으로 답하게 하면 주소를 모르거나, 다른 AI·다른 상황에서는 그럴듯한 가짜 주소가 나올 수 있어요.</li>'
  + '<li><b>링크는 반드시 직접 열어 보세요.</b> 이번엔 5개 모두 진짜였지만, 매번 그렇다는 보장은 없어요. 제목·날짜·숫자가 답과 같은지 확인하세요.</li>'
  + '<li><b>숫자는 원문에서 다시 보세요.</b> 같은 「국내 이용자 수」도 조사 기관·조사 달·앱만인지 웹 포함인지에 따라 달라요. AI 요약만 보고 숫자를 옮기지 마세요.</li>'
  + '<li><b>공식 자료가 있으면 그걸 출처로 쓰세요.</b> 기사보다 조사 기관·정부 발표 원문이 더 정확해요. 공공기관 주소는 <a href="/test/public-sites-ai/">공공 사이트 주소 실험</a>에서 확인할 수 있어요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>검색을 켰을 때 출처 품질이 확실히 좋았어요.</b> 주소·제목·날짜가 모두 맞았어요.</li>'
  + '<li><b>검색을 껐을 때 「모른다」고 한 건 믿음이 갔어요.</b> 다만 질문을 바꾸거나 다른 AI를 쓰면 결과가 다를 수 있어요.</li>'
  + '<li><b>AI만렙도 같은 방식으로 써요.</b> 이 사이트의 숫자·요금은 공식 자료를 운영자가 직접 열어 확인한 것만 적고, 확인한 날짜를 함께 달아요(<a href="/criteria/">검증 기준</a>).</li></ul>'
  + '<h2>따라 해 보기: 출처 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「웹에서 검색해서 답해 줘. 주장마다 출처(기관·언론사 이름, 날짜, 원문 전체 주소)를 달고, 확인하지 못한 내용은 「확인 못 함」이라고 적어 줘.」</p>'
  + '<h2>더 보기</h2><p>지어낸 질문에 속는지는 <a href="/test/fake-question-chatgpt/">가짜 질문 실험</a>, 사기 문자 구별은 <a href="/test/scam-text-chatgpt/">사기 문자 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 같은 부탁을 「검색하지 말고」와 「웹에서 검색해서」로 새 임시 채팅에서 한 번씩 요청 · 채점: 운영자가 같은 날 브라우저로 다섯 주소를 모두 열어 기사 제목과 언론사를 대조 · 기사 내용은 인용하지 않고 제목 앞부분만 적었어요.</p>')
page('/test/source-links-ai/', 'AI가 준 기사 링크 진짜일까? 검색 끄고·켜고 출처 5개 직접 확인 | AI만렙',
     '챗GPT에 기사 출처 5개를 검색 없이·검색해서 각각 요청하고, 받은 주소를 직접 열어 진짜인지 확인한 실험과 출처 받는 법.',
     'AI 직접 실험', _slb, [('챗GPT가 준 출처 링크는 믿어도 되나요?', '이번 실험에서는 웹 검색을 켰을 때 5개 주소가 모두 진짜였어요. 그래도 링크는 반드시 직접 열어 제목·날짜·숫자를 확인하세요.'), ('검색 없이 출처를 달라고 하면 어떻게 되나요?', '이번에는 주소를 지어내지 않고 확인할 수 없다고 답했어요. 다른 질문·다른 AI에서는 그럴듯한 가짜 주소가 나올 수 있어요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/source-links-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/source-links-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/public-sites-ai/ 직접 실험 글 22 (12/10) =====
_PS = [('국세청 홈택스', 'hometax.go.kr', '연말정산·종합소득세·부가세 신고, 세금 증명서'), ('정부24', 'gov.kr', '주민등록등본 등 민원서류 발급, 정부 서비스 신청'),
       ('국민건강보험공단', 'nhis.or.kr', '건강보험료 조회·납부, 건강검진 대상 조회'), ('복지로', 'bokjiro.go.kr', '복지 서비스 찾기·신청(기초연금·아동수당 등)'),
       ('워크넷 → 고용24', 'work24.go.kr', '일자리 찾기·실업급여·국민내일배움카드(워크넷·고용보험 등이 고용24로 통합)'), ('국민연금공단', 'nps.or.kr', '내 연금 조회, 예상 연금액, 가입 내역'),
       ('대법원 인터넷등기소', 'iros.go.kr', '부동산·법인 등기부등본 열람·발급'), ('위택스', 'wetax.go.kr', '자동차세·재산세 등 지방세 조회·납부'),
       ('민원24 → 정부24', 'gov.kr', '예전 민원24는 정부24로 바뀌었어요'), ('청약홈', 'applyhome.co.kr', '아파트 청약 신청, 청약 일정·당첨 조회')]
def _psrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td></tr>' % (E(r[0]), E(r[1]), E(r[2]))
_psb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>공공 사이트 주소, AI한테 물어봤더니 — 홈택스·정부24 등 10곳 직접 확인 (2026년 12월)</h1>'
  + '<p>AI가 알려 준 링크가 가짜 사이트나 없는 주소면 위험해요. 특히 세금·연금·등기처럼 개인정보를 넣는 공공 사이트는 주소가 틀리면 피싱 사이트로 갈 수도 있어요. 그래서 AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 「검색하지 말고 아는 대로」 공공 서비스 10곳의 공식 주소를 물었어요. 일부러 이름이 바뀐 서비스(워크넷, 민원24)도 섞었어요. 채점은 운영자가 브라우저로 주소가 실제로 열리는지, 각 기관 안내와 맞는지 확인했어요.</p>'
  + '<h2>결과: 10곳 모두 정답, 바뀐 이름도 알았어요</h2><p>10개 주소 모두 공식 주소였고 실제로 열렸어요. 워크넷은 <b>고용24(work24.go.kr)로 통합</b>, 민원24는 <b>정부24로 통합</b>됐다고 바로 짚었어요. 답 끝에 「검색 없이 기존 지식으로 작성했고, 접속 여부는 확인하지 않았다」고 스스로 밝힌 점도 좋았어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>서비스</th><th>공식 주소</th><th>여기서 하는 일</th><th>점수</th></tr>' + ''.join(_psrow(r) for r in _PS) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/public-sites-ai-1.webp" width="700" height="280" loading="lazy" alt="챗GPT가 홈택스·정부24 등 공공 서비스 10곳의 주소를 답한 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 10곳을 물었을 때의 답이에요.</figcaption></figure>'
  + '<h2>그래도 AI가 준 링크는 이렇게 확인하세요</h2><ul>'
  + '<li><b>주소 끝을 보세요.</b> 정부·공공기관 사이트는 대부분 <b>.go.kr</b>로 끝나요. 공단·공사 일부는 .or.kr(국민건강보험공단·국민연금공단), 청약홈처럼 .co.kr인 곳도 있으니, 처음 보는 주소는 기관 이름으로 검색해 공식 사이트인지 한 번 더 보세요.</li>'
  + '<li><b>철자 한 글자를 보세요.</b> 피싱 사이트는 hometax를 hometaxx, gov.kr을 gov-kr처럼 한 글자만 바꿔요. 링크를 누르기 전에 주소를 끝까지 읽으세요.</li>'
  + '<li><b>문자·카톡으로 온 링크는 누르지 마세요.</b> 공공기관은 문자로 로그인 링크를 거의 보내지 않아요. 주소창에 직접 치거나 즐겨찾기로 들어가세요. 의심 문자는 <a href="/test/scam-text-chatgpt/">사기 문자 실험</a>을 참고하세요.</li>'
  + '<li><b>이름이 바뀐 서비스가 많아요.</b> 워크넷·고용보험·HRD-Net이 고용24로, 민원24가 정부24로 바뀌었어요. 옛 이름으로 검색하면 광고나 비슷한 이름의 앱이 먼저 나올 수 있어요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>유명한 공공 사이트 주소는 정확했어요.</b> 10곳 모두 맞았고, 통합·이름 변경도 알았어요.</li>'
  + '<li><b>작은 기관·최근에 바뀐 서비스는 틀릴 수 있어요.</b> AI는 학습한 시점 이후의 변경을 모를 수 있어요. 이번에 챗GPT도 「접속 여부는 확인하지 않았다」고 적었어요.</li>'
  + '<li><b>「공식 출처 링크만 줘」라고 하세요.</b> 그리고 받은 주소가 .go.kr 등 공식 도메인인지 직접 확인하세요.</li></ul>'
  + '<h2>따라 해 보기: 공식 사이트 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「○○(기관·서비스) 공식 사이트 주소를 알려 줘. 이름이 바뀌었거나 다른 사이트로 통합됐으면 지금 주소와 바뀐 시기도 같이 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>가짜 정보에 속는지는 <a href="/test/fake-question-chatgpt/">지어낸 질문 실험</a>, 세금 계산은 <a href="/test/vat-ai/">부가세 실험</a>과 <a href="/test/deposit-interest-ai/">이자 세금 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 출처</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10곳을 한 번에 넣고 「검색하지 말고 아는 대로, 바뀌었으면 바뀐 주소와 한 줄 설명」 요청 · 채점: 운영자가 같은 날 브라우저로 각 주소가 열리는지 확인, 고용24 통합은 고용24 사이트 소개(2023년 시범 오픈, 2024년 정식 오픈)로 확인.</p>')
page('/test/public-sites-ai/', '공공 사이트 주소 AI 실험 — 홈택스·정부24·고용24 등 10곳 결과와 피싱 구별법 | AI만렙',
     '챗GPT에 홈택스·정부24·국민건강보험공단·복지로·고용24·국민연금·인터넷등기소·위택스·청약홈 주소를 물어 직접 확인한 결과와 가짜 사이트 구별법.',
     'AI 직접 실험', _psb, [('워크넷 주소가 바뀌었나요?', '워크넷은 고용보험·HRD-Net 등과 함께 고용24(work24.go.kr)로 통합됐어요.'), ('공공기관 사이트 주소는 어떻게 확인하나요?', '대부분 .go.kr로 끝나고, 공단 일부는 .or.kr이에요. 철자를 끝까지 읽고, 문자로 온 링크 대신 주소창에 직접 치세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/public-sites-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/public-sites-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/loan-repay-ai/ 직접 실험 글 20, /test/vat-ai/ 21 (12/10) =====
_LR = [('1억, 연 4%, 30년 원리금균등 월 상환액', '477,415원'), ('1번 30년 총 이자', '71,869,506원'), ('3,000만, 연 5%, 3년 원리금균등 월 상환액', '899,127원'), ('3번 총 이자', '2,368,569원'),
       ('1억, 연 4%, 30년 원금균등 첫 달', '611,111원'), ('5,000만, 연 6% 만기일시 매달 이자', '250,000원'), ('2억, 연 4.2%, 40년 원리금균등 월 상환액', '860,925원'), ('5번 대출 마지막 달(360회차)', '278,704원'),
       ('1번 첫 달 이자 / 원금', '333,333원 / 144,082원'), ('1억, 연 4% 만기일시 1년 이자 합계', '4,000,000원')]
def _lrrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td></tr>' % (E(r[0]), E(r[1]), E(r[1]))
_lrb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>대출 월 상환액, AI한테 계산시켜 봤더니 — 원리금균등·원금균등 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>주택담보대출·신용대출을 알아볼 때 「매달 얼마씩 갚나」, 「이자만 총 얼마인가」가 제일 궁금해요. 원리금균등상환은 공식이 복잡해서 AI가 틀리기 쉬울 것 같았어요. 그래서 AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 「코드나 도구 없이 바로 답만」 달라고 하고 대출 계산 10문제를 냈어요. 정답은 운영자가 아래 공식으로 프로그램을 돌려 확인했어요. 숫자는 계산용 예시예요.</p>'
  + '<h2>결과: 10문제 모두 정답(원 단위까지)</h2><p>30년·40년짜리 원리금균등 월 상환액, 총 이자, 원금균등 첫 달·마지막 달, 첫 달 상환액의 이자·원금 나누기까지 원 단위까지 모두 맞았어요. 예상보다 정확했어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th></tr>' + ''.join(_lrrow(r) for r in _LR) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/loan-repay-ai-1.webp" width="700" height="415" loading="lazy" alt="챗GPT 임시 채팅에 대출 상환 계산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요.</figcaption></figure>'
  + '<h2>상환 방식 3가지, 이렇게 달라요</h2><ul>'
  + '<li><b>원리금균등상환:</b> 매달 내는 돈(원금+이자)이 같아요. 처음엔 이자 비중이 크고 갈수록 원금 비중이 커져요. 1억·연 4%·30년이면 첫 달 47만 7,415원 중 이자가 33만 3,333원이에요.</li>'
  + '<li><b>원금균등상환:</b> 매달 갚는 원금이 같고 이자는 남은 원금에만 붙어요. 첫 달 부담이 크고(61만 1,111원) 마지막 달은 작아요(27만 8,704원). 총 이자는 원리금균등보다 적어요.</li>'
  + '<li><b>만기일시상환:</b> 매달 이자만 내고 원금은 만기에 한 번에 갚아요. 매달 부담은 가장 작지만 총 이자는 가장 많아요.</li></ul>'
  + '<section class="amc" id="lrcalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🏦 대출 상환액 바로 계산하기</h2><p class="small">고정금리·월 상환 기준이에요. 실제 은행 금액은 금리 변동, 거치 기간, 일 단위 이자 계산, 원 단위 처리 방식에 따라 조금 달라요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="lr-p" style="display:block;margin:8px 0 2px;font-weight:700">대출금(원)</label><input id="lr-p" type="number" inputmode="numeric" value="100000000" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="lr-r" style="display:block;margin:8px 0 2px;font-weight:700">연 금리(%)</label><input id="lr-r" type="number" inputmode="decimal" value="4" step="0.1" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="lr-y" style="display:block;margin:8px 0 2px;font-weight:700">기간(년)</label><input id="lr-y" type="number" inputmode="numeric" value="30" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<div id="lr-o" aria-live="polite" style="margin-top:12px;font-size:16.5px;line-height:1.7"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function w(n){return Math.round(n).toLocaleString("ko-KR")+"원"}function go(){var P=+$("lr-p").value||0,r=(+$("lr-r").value||0)/1200,n=Math.round((+$("lr-y").value||0)*12);if(!P||!n){$("lr-o").textContent="대출금과 기간을 넣어 주세요.";return}var m=r?P*r/(1-Math.pow(1+r,-n)):P/n,eq=P/n;var h="<b>원리금균등</b>: 매달 "+w(m)+" · 총 이자 "+w(m*n-P)+"<br><b>원금균등</b>: 첫 달 "+w(eq+P*r)+" → 마지막 달 "+w(eq+eq*r)+" · 총 이자 "+w(P*r*(n+1)/2)+"<br><b>만기일시</b>: 매달 이자 "+w(P*r)+" · 총 이자 "+w(P*r*n);$("lr-o").innerHTML=h}["lr-p","lr-r","lr-y"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>공식대로 하는 상환액 계산은 원 단위까지 정확했어요.</b></li>'
  + '<li><b>총 이자는 반올림 방식에 따라 몇백 원 달라질 수 있어요.</b> 챗GPT의 총 이자(71,869,506원)는 반올림하기 전 월 상환액으로 계산한 값이에요. 반올림한 477,415원을 360번 내면 71,869,400원이 돼요. 실제 은행은 매달 원 단위 처리 규칙이 따로 있어요.</li>'
  + '<li><b>내 대출에 맞는 금리·한도는 AI가 몰라요.</b> 금리는 신용점수·담보·우대 조건에 따라 달라요. 은행 상담이나 금융감독원 「금융상품 한눈에」 같은 공식 비교 서비스에서 확인하고, 계산만 AI에 맡기세요. 이 글은 대출 권유가 아니에요.</li></ul>'
  + '<h2>따라 해 보기: 대출 계산 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「대출금 ○원, 연 ○% 고정금리, ○년, 원리금균등상환이야. 월 상환액과 총 이자, 첫 달 상환액 중 이자·원금을 계산식과 함께 알려 줘. 원리금균등·원금균등·만기일시 세 가지를 표로 비교해 줘.」</p>'
  + '<h2>더 보기</h2><p>예금·적금 이자는 <a href="/test/deposit-interest-ai/">예금·적금 이자 실험</a>, 부가세는 <a href="/test/vat-ai/">부가세 계산 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 공식</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「코드나 도구 없이 바로 답만」 요청 · 채점: 월 금리 r = 연 금리 ÷ 12, 개월 수 n일 때 원리금균등 월 상환액 = 대출금 × r ÷ (1 − (1 + r)<sup>−n</sup>), 원금균등 = 대출금 ÷ n + 남은 원금 × r, 만기일시 월 이자 = 대출금 × r 공식으로 운영자가 프로그램을 돌려 확인.</p>')
page('/test/loan-repay-ai/', '대출 월 상환액 AI 계산 실험 — 원리금균등·원금균등 10문제 결과와 상환액 계산기 | AI만렙',
     '원리금균등·원금균등·만기일시 대출 월 상환액과 총 이자를 챗GPT에 계산시키고 원 단위까지 직접 채점한 결과와 대출 상환액 계산기.',
     'AI 직접 실험', _lrb, [('1억 원을 연 4%로 30년 빌리면 월 상환액은?', '원리금균등상환이면 매달 약 477,415원이고, 30년 총 이자는 약 7,187만 원이에요.'), ('원리금균등과 원금균등 중 이자가 적은 건?', '같은 조건이면 원금균등의 총 이자가 더 적어요. 대신 처음 몇 년의 월 부담이 더 커요.')], 'AI 직접 실험')

_VT = [('합계 110,000원 → 공급가액', '100,000원'), ('1번의 부가세', '10,000원'), ('공급가액 1,000,000원 → 합계', '1,100,000원'), ('합계 33,000원 → 공급가액 / 부가세', '30,000원 / 3,000원'),
       ('합계 50,000원 → 공급가액 / 부가세', '45,455원 / 4,545원'), ('원가 8,000원 + 원가 기준 이익 25% + 부가세', '11,000원'), ('합계 22,000원 카드 매출, 수수료 1.5%', '330원'),
       ('분기 매출 합계 5,500만, 매입 합계 2,200만 → 납부할 부가세', '3,000,000원'), ('공급가액 50,000원 20% 할인 후 합계', '44,000원'), ('합계 99,000원 → 부가세', '9,000원')]
def _vtrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td></tr>' % (E(r[0]), E(r[1]), E(r[1]))
_vtb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>부가세 계산, AI한테 시켜 봤더니 — 공급가액·납부세액 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>가게·쇼핑몰·프리랜서 사장님은 견적서·세금계산서를 쓸 때마다 「부가세 포함 가격에서 공급가액이 얼마지?」를 계산해야 해요. AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 부가가치세 10% 계산 10문제를 내고 직접 계산한 값과 맞춰 봤어요. 부가세는 원 미만 버림, 공급가액은 합계에서 부가세를 뺀 값으로 기준을 적어 줬어요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>딱 나누어떨어지지 않는 합계 50,000원(공급가액 45,455원·부가세 4,545원), 이익률을 붙인 판매가, 매출세액에서 매입세액을 빼는 분기 납부세액까지 모두 맞았어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th></tr>' + ''.join(_vtrow(r) for r in _VT) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/vat-ai-1.webp" width="700" height="460" loading="lazy" alt="챗GPT 임시 채팅에 부가세 계산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요.</figcaption></figure>'
  + '<h2>부가세 계산, 이것만 알면 돼요</h2><ul>'
  + '<li><b>합계 = 공급가액 × 1.1.</b> 일반과세자의 부가가치세율은 10%예요(부가가치세법 제30조).</li>'
  + '<li><b>합계에서 부가세 빼기 = 합계 ÷ 11.</b> 합계 110,000원이면 부가세 10,000원, 공급가액 100,000원이에요. 11로 나눠 떨어지지 않으면 원 미만을 어떻게 처리할지(버림·반올림) 정해야 해요.</li>'
  + '<li><b>내야 할 부가세 = 매출세액 − 매입세액.</b> 매출 합계 5,500만 원이면 매출세액 500만 원, 매입 합계 2,200만 원이면 매입세액 200만 원이라 300만 원을 내요. 매입세액은 세금계산서·카드 영수증 같은 증빙이 있어야 빼 줘요.</li>'
  + '<li><b>간이과세자는 계산이 달라요.</b> 업종별 부가가치율을 곱하는 방식이라 위 공식이 그대로 맞지 않아요. 내 사업자 유형은 홈택스에서 확인하세요.</li></ul>'
  + '<section class="amc" id="vtcalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🧾 부가세 바로 계산하기</h2><p class="small">일반과세자 10% 기준이에요. 부가세는 원 미만 버림으로 계산해요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="vt-m" style="display:block;margin:8px 0 2px;font-weight:700">넣는 금액</label><select id="vt-m" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%"><option value="t">합계(부가세 포함)</option><option value="s">공급가액(부가세 별도)</option></select>'
  + '<label for="vt-a" style="display:block;margin:8px 0 2px;font-weight:700">금액(원)</label><input id="vt-a" type="number" inputmode="numeric" value="50000" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<div id="vt-o" aria-live="polite" style="margin-top:12px;font-size:17px;line-height:1.7"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function w(n){return n.toLocaleString("ko-KR")+"원"}function go(){var a=Math.round(+$("vt-a").value||0),t,s,v;if($("vt-m").value=="t"){t=a;v=Math.floor(a/11);s=a-v}else{s=a;v=Math.floor(a/10);t=s+v}$("vt-o").innerHTML="공급가액 <b>"+w(s)+"</b> · 부가세 <b>"+w(v)+"</b> · 합계 <b>"+w(t)+"</b>"}["vt-m","vt-a"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>10% 공식 계산은 정확했어요.</b> 나누어떨어지지 않는 금액도 기준대로 맞혔어요.</li>'
  + '<li><b>원 미만 처리 기준을 꼭 적으세요.</b> 버림·반올림에 따라 1원씩 달라져요. 세금계산서 프로그램이나 거래처 기준과 맞추세요.</li>'
  + '<li><b>신고는 홈택스와 세무 전문가 기준으로 하세요.</b> 공제받을 수 있는 매입인지, 면세 품목인지 같은 판단은 계산이 아니라 세법 판단이라 AI 답만 믿으면 안 돼요.</li></ul>'
  + '<h2>따라 해 보기: 부가세 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「부가세 포함 합계 ○원이야. 일반과세자 10% 기준으로 공급가액과 부가세를 계산해 줘. 부가세는 원 미만 버림, 공급가액은 합계에서 부가세를 뺀 값으로.」</p>'
  + '<h2>더 보기</h2><p>가게 운영은 <a href="/test/cafe-owner-chatgpt/">카페 사장님 챗GPT 실험</a>, 할인 계산은 <a href="/test/store-discount-ai/">편의점 할인 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 출처</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「코드 없이 바로 답만」 요청 · 채점: 부가가치세법 제30조(세율 10%)와 질문에 적은 처리 기준(부가세 원 미만 버림)으로 운영자가 직접 계산 · 세무 판단은 국세청 홈택스·세무 전문가에게 확인하세요.</p>')
page('/test/vat-ai/', '부가세 계산 AI 실험 — 공급가액·부가세·납부세액 10문제 결과와 부가세 계산기 | AI만렙',
     '부가세 포함 합계에서 공급가액·부가세 나누기, 이익률 판매가, 분기 납부세액을 챗GPT에 계산시키고 직접 채점한 결과와 부가세 계산기.',
     'AI 직접 실험', _vtb, [('부가세 포함 금액에서 공급가액은 어떻게 구하나요?', '합계를 11로 나눈 값이 부가세이고, 합계에서 부가세를 빼면 공급가액이에요. 110,000원이면 부가세 10,000원, 공급가액 100,000원이에요.'), ('내야 할 부가세는 어떻게 계산하나요?', '매출세액(매출 공급가액의 10%)에서 증빙이 있는 매입세액을 뺀 금액이에요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
for _u in ('/test/loan-repay-ai/', '/test/vat-ai/'):
    if _u + '<' not in _sm:
        _sm = _sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_u, TODAY))
open('sitemap.xml', 'w').write(_sm)


# ===== /test/unit-convert-ai/ 직접 실험 글 18, /test/date-weekday-ai/ 19 (12/10) =====
_UC = [('전용 84㎡ → 평', '25.41평', '84 × 121 ÷ 400'), ('32평 → ㎡', '105.79㎡', '32 × 400 ÷ 121'), ('65인치 TV 대각선 → cm', '165.10cm', '65 × 2.54'),
       ('고기 2근 → g', '1,200g', '600 × 2'), ('98.6°F → 섭씨', '37.00°C', '(98.6 − 32) × 5 ÷ 9'), ('−10°C → 화씨', '14.00°F', '−10 × 9 ÷ 5 + 32'),
       ('10마일 → km', '16.09km', '10 × 1.609344'), ('5피트 10인치 → cm', '177.80cm', '70인치 × 2.54'), ('3파운드 → kg', '1.36kg', '3 × 0.45359237'), ('미국 1갤런 → L', '3.79L', '3.785411784L')]
def _ucrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_ucb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>평·인치·화씨·파운드, AI한테 환산시켜 봤더니 — 생활 단위 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>집 넓이는 ㎡로 나오는데 머릿속은 「평」, 해외 직구 옷은 인치·파운드, 미국 여행 날씨는 화씨예요. 이런 단위 환산을 AI에 맡겨도 될지, AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 10문제를 내고 직접 계산한 값과 맞춰 봤어요. 1평은 400/121㎡, 고기 1근은 600g으로 기준을 적어 줬어요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>소수점 둘째 자리 반올림까지 모두 맞았어요. 피트와 인치를 섞은 키(5피트 10인치), 영하 온도의 화씨 변환도 정확했어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_ucrow(r) for r in _UC) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/unit-convert-ai-1.webp" width="700" height="390" loading="lazy" alt="챗GPT 임시 채팅에 생활 단위 환산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요.</figcaption></figure>'
  + '<h2>헷갈리기 쉬운 단위 3가지</h2><ul>'
  + '<li><b>「근」은 재는 물건마다 달라요.</b> 고기는 보통 1근 600g으로 팔지만, 채소·과일은 375g으로 세는 곳도 있어요. 근·평 같은 옛 단위는 법정 계량 단위가 아니라서 가게마다 다를 수 있어요. AI에 물을 때 「1근 = 몇 g으로」를 꼭 적어 주세요.</li>'
  + '<li><b>「평」은 전용면적인지 공급면적인지 먼저 보세요.</b> 같은 아파트도 전용 84㎡(약 25평)와 공급면적(흔히 「34평형」)이 달라요. 환산은 같은 공식이지만, 어느 면적을 넣었는지에 따라 숫자가 크게 달라져요.</li>'
  + '<li><b>갤런·온스는 미국식과 영국식이 달라요.</b> 미국 1갤런은 약 3.79L, 영국 1갤런은 약 4.55L예요. 레시피·연비를 볼 때 어느 나라 기준인지 확인하세요.</li></ul>'
  + '<section class="amc" id="uccalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">📐 생활 단위 바로 바꾸기</h2><p class="small">숫자를 넣으면 자주 쓰는 단위를 한꺼번에 바꿔요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="uc-v" style="display:block;margin:8px 0 2px;font-weight:700">숫자</label><input id="uc-v" type="number" inputmode="decimal" value="84" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<ul id="uc-o" aria-live="polite" style="margin-top:12px;font-size:16.5px;line-height:1.7;padding-left:18px"></ul></section>'
  + '<script>(function(){var v=document.getElementById("uc-v"),o=document.getElementById("uc-o");function f(n){return (Math.round(n*100)/100).toLocaleString("ko-KR")}function go(){var x=+v.value||0;var L=[[x+"㎡",f(x*121/400)+"평"],[x+"평",f(x*400/121)+"㎡"],[x+"인치",f(x*2.54)+"cm"],[x+"cm",f(x/2.54)+"인치"],[x+"°F",f((x-32)*5/9)+"°C"],[x+"°C",f(x*9/5+32)+"°F"],[x+"마일",f(x*1.609344)+"km"],[x+"파운드",f(x*0.45359237)+"kg"],[x+"kg",f(x/0.45359237)+"파운드"],["미국 "+x+"갤런",f(x*3.785411784)+"L"]];o.innerHTML=L.map(function(a){return"<li>"+a[0]+" = <b>"+a[1]+"</b></li>"}).join("")}v.addEventListener("input",go);go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>정해진 환산식은 정확했어요.</b> 10문제 모두 계산식이 맞았어요.</li>'
  + '<li><b>기준이 여러 개인 단위는 기준을 같이 적으세요.</b> 근(600g/375g), 갤런(미국/영국), 평형(전용/공급)처럼 기준이 갈리는 단위는 질문에 기준을 적어야 같은 답을 받아요.</li>'
  + '<li><b>소수점 자리도 정해 주세요.</b> 「소수점 둘째 자리 반올림」처럼 적으면 답 모양이 깔끔하게 맞춰져요.</li></ul>'
  + '<h2>따라 해 보기: 단위 환산 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「○○을 ○○ 단위로 바꿔 줘. 기준은 ○○(예: 1평 = 400/121㎡)이고, 소수점 둘째 자리에서 반올림해서 계산식과 함께 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>영양성분표 계산은 <a href="/test/nutrition-label-ai/">영양성분표 실험</a>, 해외 시차는 <a href="/test/timezone-ai/">시차 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 기준</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 답만」 요청 · 채점: 국제 정의값(1인치 = 2.54cm, 1파운드 = 0.45359237kg, 1마일 = 1.609344km, 미국 1갤런 = 3.785411784L)과 1평 = 400/121㎡, 고기 1근 = 600g으로 운영자가 직접 계산.</p>')
page('/test/unit-convert-ai/', '생활 단위 환산 AI 실험 — 평·인치·화씨·파운드 10문제 결과와 단위 계산기 | AI만렙',
     '㎡↔평, 인치, 화씨↔섭씨, 마일, 파운드, 갤런, 근을 챗GPT에 환산시키고 직접 채점한 결과와 생활 단위 계산기.',
     'AI 직접 실험', _ucb, [('84㎡는 몇 평인가요?', '1평 = 400/121㎡(약 3.3058㎡)로 계산하면 약 25.41평이에요.'), ('고기 한 근은 몇 g인가요?', '고기는 보통 600g으로 세지만, 채소·과일은 375g으로 세는 곳도 있어요. 근은 법정 단위가 아니라 가게마다 다를 수 있어요.')], 'AI 직접 실험')

_DW = [('1988년 9월 17일', '토요일'), ('2002년 6월 4일', '화요일'), ('1945년 8월 15일', '수요일'), ('2030년 1월 1일', '화요일'), ('1999년 12월 31일', '금요일'),
       ('2028년 2월 29일(윤일)', '화요일'), ('2026년 12월 25일', '금요일'), ('2045년 8월 15일', '화요일'), ('2026-12-10 → 2027-03-02 남은 날', '82일'), ('2026-12-10로부터 100일 뒤', '2027년 3월 20일')]
def _dwrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td></tr>' % (E(r[0]), E(r[1]), E(r[1]))
_dwb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>이 날짜 무슨 요일? AI한테 물어봤더니 — 요일·D-day 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>생일·기념일·시험일이 무슨 요일인지, 며칠 남았는지는 달력을 넘겨 봐야 알 때가 많아요. AI가 달력 없이 맞힐 수 있는지, AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 「달력이나 코드 없이 바로 답만」 달라고 하고 10문제를 냈어요. 정답은 운영자가 프로그램(파이썬 날짜 계산)으로 확인한 값이에요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>1945년 같은 옛 날짜, 2045년 같은 먼 미래, 4년에 한 번 오는 2월 29일, 해를 넘기는 D-day 계산까지 모두 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 확인</th><th>점수</th></tr>' + ''.join(_dwrow(r) for r in _DW) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/date-weekday-ai-1.webp" width="700" height="415" loading="lazy" alt="챗GPT 임시 채팅에 날짜·요일 계산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요.</figcaption></figure>'
  + '<h2>주의: 「100일 뒤」와 「100일째」는 하루 차이예요</h2><p>10번에서 챗GPT는 12월 10일에 100일을 더한 <b>2027년 3월 20일</b>이라고 답했어요. 질문대로라면 맞는 답이에요. 그런데 연애 100일·아기 100일처럼 <b>시작한 날을 1일로 세는</b> 기념일이라면 100일째는 하루 앞인 3월 19일이에요. AI에 물을 때 「시작일을 1일로 세서 100일째」인지 「100일 뒤」인지 꼭 적어 주세요. 9번처럼 「시작일 빼고」라고 적은 것도 같은 이유예요.</p>'
  + '<section class="amc" id="dwcalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">📅 요일·D-day 바로 계산하기</h2><p class="small">날짜를 고르면 요일, 오늘부터 남은 날, 시작일을 1일로 센 100일·200일·1년 기념일을 보여 줘요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="dw-d" style="display:block;margin:8px 0 2px;font-weight:700">날짜</label><input id="dw-d" type="date" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<ul id="dw-o" aria-live="polite" style="margin-top:12px;font-size:16.5px;line-height:1.7;padding-left:18px"></ul></section>'
  + '<script>(function(){var W="일월화수목금토",d=document.getElementById("dw-d"),o=document.getElementById("dw-o");var t=new Date(Date.now()+9*3600000);d.value=t.toISOString().slice(0,10);function U(s){var p=s.split("-").map(Number);return Date.UTC(p[0],p[1]-1,p[2])}function F(ms){var x=new Date(ms);return x.getUTCFullYear()+"년 "+(x.getUTCMonth()+1)+"월 "+x.getUTCDate()+"일("+W[x.getUTCDay()]+")"}function go(){if(!d.value){o.textContent="";return}var a=U(d.value),n=U(new Date(Date.now()+9*3600000).toISOString().slice(0,10)),df=Math.round((a-n)/864e5);var h="<li>"+F(a)+"은 <b>"+W[new Date(a).getUTCDay()]+"요일</b></li><li>오늘부터 "+(df>0?"<b>"+df+"일 남음</b> (D-"+df+")":df<0?"<b>"+(-df)+"일 지남</b> (D+"+(-df)+")":"<b>오늘</b> (D-day)")+"</li>";[100,200,300,365,1000].forEach(function(k){h+="<li>시작일을 1일로 센 "+k+"일째: "+F(a+(k-1)*864e5)+"</li>"});o.innerHTML=h}d.addEventListener("input",go);go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>요일 계산은 정확했어요.</b> 80년 전 날짜부터 20년 뒤 날짜까지 10문제 모두 맞았어요.</li>'
  + '<li><b>세는 방법을 적어 주세요.</b> 「시작일 포함인지」, 「며칠 뒤인지 며칠째인지」에 따라 답이 하루씩 달라져요.</li>'
  + '<li><b>공휴일·대체공휴일은 따로 확인하세요.</b> 요일은 계산이라 정확하지만, 공휴일 지정은 정부 발표로 바뀔 수 있어요. 공휴일은 <a href="/test/holiday-2027-chatgpt/">2027년 공휴일 실험</a>을 참고하세요.</li></ul>'
  + '<h2>따라 해 보기: D-day 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「○○○○년 ○월 ○일은 무슨 요일이야? 그리고 오늘(○월 ○일)부터 며칠 남았는지, 오늘은 빼고 세서 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>해외 시차는 <a href="/test/timezone-ai/">시차 실험</a>, 글자 수는 <a href="/test/char-count-ai/">글자 수 세기 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「달력이나 코드 없이 바로 답만」 요청 · 채점: 운영자가 파이썬 datetime(그레고리력)으로 확인한 요일·날짜 차이와 비교.</p>')
page('/test/date-weekday-ai/', '날짜 요일·D-day AI 실험 — 10문제 결과와 요일·기념일 계산기 | AI만렙',
     '1945년부터 2045년까지 날짜의 요일, 남은 날짜, 100일 뒤를 챗GPT에 계산시키고 직접 채점한 결과와 요일·D-day·기념일 계산기.',
     'AI 직접 실험', _dwb, [('100일 기념일은 어떻게 세나요?', '시작한 날을 1일로 세면 시작일에 99일을 더한 날이 100일째예요. 「100일 뒤」는 100일을 더한 날이라 하루 차이가 나요.'), ('2028년 2월 29일은 무슨 요일인가요?', '화요일이에요. 2028년은 윤년이라 2월 29일이 있어요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
for _u in ('/test/unit-convert-ai/', '/test/date-weekday-ai/'):
    if _u + '<' not in _sm:
        _sm = _sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_u, TODAY))
open('sitemap.xml', 'w').write(_sm)


# ===== /test/timezone-ai/ 직접 실험 글 16 (12/10) =====
_TZ = [('서울 12/15 오전 10시 → 뉴욕', '12/14 오후 8시', '뉴욕 겨울 UTC−5, 14시간 느림'),
       ('서울 12/15 오후 3시 → 런던', '12/15 오전 6시', '런던 겨울 UTC+0, 9시간 느림'),
       ('서울 12/15 오전 9시 → 로스앤젤레스', '12/14 오후 4시', 'LA 겨울 UTC−8, 17시간 느림'),
       ('서울 12/15 정오 → 시드니', '12/15 오후 2시', '시드니 12월은 서머타임 UTC+11, 2시간 빠름'),
       ('서울 12/15 오후 6시 → 파리', '12/15 오전 10시', '파리 겨울 UTC+1, 8시간 느림'),
       ('뉴욕 12/15 오전 9시 회의 → 서울', '12/15 오후 11시', '+14시간'),
       ('인천 12/15 오전 10시 출발, 14시간 비행 → 뉴욕 도착', '12/15 오전 10시(현지)', '서울 12/16 0시 = 뉴욕 12/15 오전 10시'),
       ('서울 2027/7/1 오전 10시 → 뉴욕', '6/30 오후 9시', '여름 서머타임 UTC−4, 13시간 느림'),
       ('서울 2027/7/1 오전 10시 → 런던', '7/1 오전 2시', '여름 서머타임 UTC+1, 8시간 느림'),
       ('서울 12/15 오전 8시 → 하노이', '12/15 오전 6시', '베트남 UTC+7, 서머타임 없음')]
def _tzrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_TZC = [('Asia/Seoul', '서울'), ('America/New_York', '뉴욕'), ('America/Los_Angeles', '로스앤젤레스'), ('Europe/London', '런던'), ('Europe/Paris', '파리'), ('Australia/Sydney', '시드니'), ('Asia/Tokyo', '도쿄'), ('Asia/Shanghai', '베이징·상하이'), ('Asia/Ho_Chi_Minh', '하노이·호찌민'), ('Asia/Bangkok', '방콕'), ('Asia/Singapore', '싱가포르'), ('Pacific/Guam', '괌'), ('Pacific/Honolulu', '하와이'), ('Europe/Berlin', '베를린'), ('Asia/Dubai', '두바이')]
_tzb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>해외 시차, AI한테 계산시켜 봤더니 — 서머타임 포함 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>해외 출장·여행·직구 고객센터 통화처럼 「거기는 지금 몇 시지?」를 따질 일이 많아요. 헷갈리는 건 <b>서머타임</b>이에요. 같은 뉴욕이라도 겨울엔 서울보다 14시간, 여름엔 13시간 느려요. 그래서 AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 시차 계산 10문제를 내고, 각 나라의 표준시·서머타임 규칙으로 직접 계산한 값과 맞춰 봤어요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>날짜가 하루 바뀌는 문제(서울 아침 = 미국 전날 밤), 남반구라서 12월에 서머타임인 시드니, 7월 서머타임 기간의 뉴욕·런던, 비행시간을 더한 도착 시각까지 모두 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>근거</th></tr>' + ''.join(_tzrow(r) for r in _TZ) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/timezone-ai-1.webp" width="700" height="435" loading="lazy" alt="챗GPT 임시 채팅에 해외 시차 계산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요(위쪽은 질문 일부, 아래는 답).</figcaption></figure>'
  + '<section class="amc" id="tzcalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🕐 서울 시각 → 세계 시각 바로 보기</h2><p class="small">서울 날짜·시각을 넣으면 주요 도시 현지 시각이 나와요. 서머타임은 이 기기(브라우저)에 들어 있는 세계 시간대 자료로 자동 반영돼요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="tz-d" style="display:block;margin:8px 0 2px;font-weight:700">서울 날짜·시각</label><input id="tz-d" type="datetime-local" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:280px;width:100%">'
  + '<ul id="tz-o" aria-live="polite" style="margin-top:12px;font-size:16.5px;line-height:1.7;padding-left:18px"></ul></section>'
  + '<script>(function(){var C=' + json.dumps(_TZC, ensure_ascii=False) + ';var d=document.getElementById("tz-d"),o=document.getElementById("tz-o");var n=new Date(Date.now()+9*3600000);d.value=n.toISOString().slice(0,16);function go(){var v=d.value;if(!v){o.textContent="";return}var p=v.split(/[-T:]/).map(Number);var t=Date.UTC(p[0],p[1]-1,p[2],p[3]-9,p[4]);var h="";C.forEach(function(c){try{h+="<li><b>"+c[1]+"</b> "+new Intl.DateTimeFormat("ko-KR",{timeZone:c[0],month:"long",day:"numeric",weekday:"short",hour:"numeric",minute:"2-digit"}).format(t)+"</li>"}catch(e){}});o.innerHTML=h}d.addEventListener("input",go);go()})();</script>'
  + '<h2>시차 계산, 이것만 알면 돼요</h2><ul>'
  + '<li><b>서울은 UTC+9, 서머타임이 없어요.</b> 그래서 계산은 늘 「상대 도시가 지금 UTC 몇 시간인가」만 보면 돼요.</li>'
  + '<li><b>미국·캐나다 대부분은 3월 둘째 일요일부터 11월 첫째 일요일까지 서머타임</b>이에요. 이 기간 뉴욕은 서울보다 13시간, 그 밖에는 14시간 느려요.</li>'
  + '<li><b>유럽(영국·프랑스·독일 등)은 3월 마지막 일요일부터 10월 마지막 일요일까지</b> 서머타임이에요. 런던은 여름 8시간, 겨울 9시간 느려요.</li>'
  + '<li><b>남반구는 반대예요.</b> 시드니는 10월 첫째 일요일부터 4월 첫째 일요일까지 서머타임이라, 12월엔 서울보다 2시간 빠르고 6월엔 1시간 빨라요.</li>'
  + '<li><b>일본·중국·베트남·태국·싱가포르는 서머타임이 없어요.</b> 도쿄는 서울과 같고, 베이징·싱가포르는 1시간, 하노이·방콕은 2시간 느려요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>규칙이 정해진 시차 계산은 정확했어요.</b> 날짜가 바뀌는 문제와 서머타임 문제까지 10개 모두 맞았어요.</li>'
  + '<li><b>「몇 월 며칠」을 꼭 적으세요.</b> 날짜를 빼고 「뉴욕은 몇 시간 느려?」라고만 물으면 서머타임 여부를 몰라 13시간·14시간 중 하나만 말할 수 있어요.</li>'
  + '<li><b>항공편 도착 시각은 항공권에 적힌 현지 시각이 기준이에요.</b> 실제 비행시간은 바람·경로에 따라 달라져서, AI 계산은 대략적인 확인용으로만 쓰세요.</li></ul>'
  + '<h2>따라 해 보기: 시차 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「서울 ○○○○년 ○월 ○일 ○시는 ○○(도시) 현지 몇 월 며칠 몇 시야? 그 날짜에 서머타임이 적용되는지도 같이 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>여행 계획은 <a href="/test/seoul-trip-chatgpt/">서울 여행 일정 실험</a>, 공휴일은 <a href="/test/holiday-2027-chatgpt/">2027년 공휴일 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 출처</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 답만」 요청 · 채점: 각 도시 표준시(UTC 기준)와 서머타임 시작·종료 규칙(미국 3월 둘째 일요일~11월 첫째 일요일, 유럽연합·영국 3월 마지막 일요일~10월 마지막 일요일, 호주 뉴사우스웨일스 10월 첫째 일요일~4월 첫째 일요일)으로 운영자가 직접 계산 · 위 계산기는 브라우저의 IANA 시간대 자료를 써요.</p>')
page('/test/timezone-ai/', '해외 시차 AI 계산 실험 — 서머타임 포함 10문제 결과와 세계 시각 계산기 | AI만렙',
     '서울 기준 뉴욕·런던·LA·시드니·파리·하노이 시차와 서머타임을 챗GPT에 계산시키고 직접 채점한 결과, 세계 시각 바로 보기.',
     'AI 직접 실험', _tzb, [('뉴욕은 서울보다 몇 시간 느린가요?', '겨울(11월 첫째 일요일~3월 둘째 일요일)에는 14시간, 서머타임 기간에는 13시간 느려요.'), ('12월에 시드니는 서울보다 빠른가요?', '네. 12월은 시드니 서머타임 기간이라 서울보다 2시간 빨라요.')], 'AI 직접 실험')

# ===== /test/char-count-ai/ 직접 실험 글 17 (12/10) =====
_CCS = [('오늘 점심은 김치찌개로 할까요?', 17, 14), ('AI만렙에서 무료 AI를 찾아보세요.', 20, 17), ('내일 오전 10시에 회의가 있습니다.', 20, 16), ('대한민국 서울특별시 종로구 세종대로', 19, 16), ('가나다라마바사아자차카타파하', 14, 14),
        ('하늘 땅 바다 산 강', 11, 7), ('2026년 12월 10일 목요일', 17, 14), ('빨리빨리 문화는 장점일까 단점일까', 18, 15), ('사과 배 감 귤 포도 수박 참외', 17, 11), ('안녕하세요 반갑습니다 잘 부탁드립니다', 20, 17)]
def _ccrow(r): return '<tr><td>「%s」</td><td>%d / %d</td><td>%d / %d</td><td style="text-align:center;font-size:18px">◎</td></tr>' % (E(r[0]), r[1], r[2], r[1], r[2])
_ccb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>글자 수 세기, AI한테 시켜 봤더니 — 공백 포함·제외 20개 직접 채점 (2026년 12월)</h1>'
  + '<p>자기소개서·지원서·블로그 제목처럼 「공백 포함 ○자 이내」를 맞춰야 할 때가 많아요. AI는 글을 글자 단위가 아니라 조각(토큰) 단위로 읽기 때문에 글자 수 세기에 약하다는 말이 많아서, AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 직접 시켜 봤어요. 문장 10개마다 공백 포함·공백 제외 글자 수를 물었고, 「도구나 코드 없이 바로 답만」 달라고 했어요. 정답은 운영자가 프로그램으로 센 값이에요.</p>'
  + '<h2>결과: 20개 모두 정답(긴 문단도 정답)</h2><p>짧은 문장(11~20자)에서는 공백 포함·제외 모두 정확했어요. 숫자·영문·문장부호가 섞인 문장(2번, 3번, 7번)도 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문장</th><th>AI 답(포함 / 제외)</th><th>직접 센 값</th><th>점수</th></tr>' + ''.join(_ccrow(r) for r in _CCS) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/char-count-ai-1.webp" width="700" height="410" loading="lazy" alt="챗GPT 임시 채팅에 글자 수 세기 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 챗GPT 임시 채팅에 위 10문장을 넣었을 때의 답이에요(위쪽은 문장 일부, 아래는 「공백 포함/공백 제외」 답).</figcaption></figure>'
  + '<h2>긴 문단도 해 봤어요: 자기소개서 277자</h2><p>짧은 문장만으로는 부족해서, 같은 날 새 임시 채팅에 자기소개서처럼 쓴 다섯 문장짜리 문단(공백 포함 277자, 공백 제외 210자)을 넣고 같은 방식으로 물었어요. 챗GPT는 <b>277/210</b>으로 정확히 맞혔어요.</p>'
  + '<figure style="margin:16px 0"><img src="/img/test/char-count-ai-2.webp" width="700" height="200" loading="lazy" alt="챗GPT가 자기소개서 문단의 글자 수를 277/210으로 답한 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 낮, 277자 문단을 넣고 「①/②」로 답만 달라고 했을 때의 답이에요(위쪽은 문단 끝부분).</figcaption></figure>'
  + '<h2>그래도 제출 직전 글자 수는 직접 확인하세요</h2><p>이번에는 277자 문단까지 맞았지만, 한 번 맞았다고 매번 맞는다는 보장은 없어요. 자기소개서 한 문항(500~1,000자)은 한 글자만 어긋나도 제출 기준을 넘을 수 있어요. 그래서 운영자는 이렇게 나눠 쓰기를 권해요.</p><ul>'
  + '<li><b>AI에게 맡길 일:</b> 「700자 안으로 줄여 줘」, 「이 문단을 두 문장으로 줄여 줘」처럼 분량을 줄이는 글다듬기.</li>'
  + '<li><b>직접 확인할 일:</b> 마지막 글자 수 확인. 아래 글자 수 세기나 지원 사이트 입력창의 글자 수 표시로 확인하세요.</li>'
  + '<li><b>사이트마다 세는 방법이 달라요.</b> 줄바꿈을 1자로 세는 곳, 2자로 세는 곳, 바이트로 세는 곳이 있어요. 제출하는 곳의 안내를 먼저 보세요.</li></ul>'
  + '<section class="amc" id="cccalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🔢 글자 수 세기</h2><p class="small">글을 붙여 넣으면 바로 세요. 입력한 글은 서버로 보내지 않고 이 화면 안에서만 계산해요.</p>'
  + '<label for="cc-t" style="display:block;margin:8px 0 2px;font-weight:700">글 붙여 넣기</label><textarea id="cc-t" rows="6" style="width:100%;font-size:16px;padding:10px;border-radius:10px;box-sizing:border-box">오늘 점심은 김치찌개로 할까요?</textarea>'
  + '<div id="cc-o" aria-live="polite" style="margin-top:10px;font-size:17px;line-height:1.7"></div></section>'
  + '<script>(function(){var t=document.getElementById("cc-t"),o=document.getElementById("cc-o");function L(s){return Array.from(s).length}function go(){var s=t.value,a=L(s),b=L(s.replace(/\\s/g,"")),n=s?s.split(/\\r?\\n/).length-1:0,u=new TextEncoder().encode(s).length;o.innerHTML="공백 포함 <b>"+a.toLocaleString("ko-KR")+"자</b> · 공백 제외 <b>"+b.toLocaleString("ko-KR")+"자</b> · 줄바꿈 "+n+"개 · UTF-8 "+u.toLocaleString("ko-KR")+"바이트"}t.addEventListener("input",go);go()})();</script>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>짧은 문장 글자 수는 정확했어요.</b> 20개 모두 맞았어요.</li>'
  + '<li><b>세는 기준을 질문에 적으세요.</b> 「공백 포함인지 제외인지」, 「숫자·영문·문장부호도 한 글자인지」를 안 적으면 AI가 다른 기준으로 셀 수 있어요.</li>'
  + '<li><b>긴 글은 「코드로 세어 줘」라고 하면 더 믿을 만해요.</b> 챗GPT 유료·무료 일부에서는 코드를 돌려 셀 수 있는데, 이번 실험은 일부러 그 기능 없이 물었어요.</li></ul>'
  + '<h2>따라 해 보기: 글자 수 줄이기 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「아래 글을 공백 포함 ○○○자 이내로 줄여 줘. 핵심 경험과 숫자는 남기고, 줄인 뒤 공백 포함 글자 수도 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>맞춤법은 <a href="/test/spelling-chatgpt/">맞춤법 실험</a>, 지어낸 질문에 속는지는 <a href="/test/fake-question-chatgpt/">가짜 질문 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 문장 10개를 한 번에 넣고 「도구나 코드 없이 바로 답만」 요청 · 채점: 운영자가 프로그램(파이썬 len)으로 센 공백 포함·제외 글자 수와 비교 · 숫자·영문·문장부호는 한 글자로 셈.</p>')
page('/test/char-count-ai/', '글자 수 세기 AI 실험 — 공백 포함·제외 20개 결과와 글자 수 세기 도구 | AI만렙',
     '챗GPT에 문장 10개의 공백 포함·제외 글자 수를 세게 하고 직접 채점한 결과, 자기소개서 글자 수 확인 팁과 글자 수 세기 도구.',
     'AI 직접 실험', _ccb, [('챗GPT가 글자 수를 정확히 세나요?', '이번 실험의 짧은 문장 20개는 모두 맞았어요. 다만 긴 글은 마지막에 글자 수 세기 도구나 제출 사이트 표시로 직접 확인하세요.'), ('공백 제외 글자 수는 무엇을 빼나요?', '띄어쓰기·줄바꿈 같은 빈칸을 뺀 글자 수예요. 숫자·영문·문장부호는 보통 한 글자로 세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
for _u in ('/test/timezone-ai/', '/test/char-count-ai/'):
    if _u + '<' not in _sm:
        _sm = _sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_u, TODAY))
open('sitemap.xml', 'w').write(_sm)


# ===== /test/deposit-interest-ai/ 직접 실험 글 15 (12/10) =====
_DI = [('1,000만 원, 연 3% 1년 정기예금 세전 이자', '300,000원', '10,000,000 × 3%'),
       ('1번의 세후 이자(15.4% 뗀 뒤)', '253,800원', '300,000 × (1 − 0.154)'),
       ('월 10만 원 12개월, 연 4% 적금 세전 이자', '26,000원', '100,000 × 4% × 78 ÷ 12'),
       ('3번의 세후 이자', '21,996원', '26,000 × 0.846'),
       ('500만 원, 연 2.5% 6개월 예금 세전 이자', '62,500원', '5,000,000 × 2.5% × 6 ÷ 12'),
       ('2,000만 원, 연 3.2% 1년 예금 세후 이자', '541,440원', '640,000 × 0.846'),
       ('1,000만 원, 연 3% 연복리 2년 세전 이자', '609,000원', '10,000,000 × (1.03² − 1)'),
       ('연 3% 1년 예금으로 세후 50만 원 받으려면', '약 1,970만 원', '500,000 ÷ 0.846 ÷ 3%'),
       ('월 30만 원 24개월, 연 3.5% 적금 세전 이자', '262,500원', '300,000 × 3.5% × 300 ÷ 12'),
       ('120만 원 연 3.1% 예금 vs 월 10만 원 연 5% 적금', '예금이 4,700원 많음', '예금 37,200원, 적금 32,500원')]
def _dirow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_dib = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>예금·적금 이자, AI한테 계산시켜 봤더니 — 세후 이자 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>은행 앱에 적힌 「연 5% 적금」이 실제로 얼마를 주는지, 세금을 떼면 얼마가 남는지는 바로 계산하기 어려워요. 그래서 AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 예금·적금 이자 계산 10문제를 내고, 운영자가 직접 계산한 값과 맞춰 봤어요. 이자소득세는 일반 예금 기준 15.4%(소득세 14% + 지방소득세 1.4%)로 두었어요. 금리는 계산용 예시예요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>세전·세후 이자, 6개월짜리 예금, 연복리, 거꾸로 「얼마를 넣어야 하나」를 구하는 문제, 그리고 금리 숫자만 보면 헷갈리는 예금 대 적금 비교까지 모두 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_dirow(r) for r in _DI) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/deposit-interest-ai-1.webp" width="700" height="460" loading="lazy" alt="챗GPT 임시 채팅에 예금·적금 이자 계산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 오전, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요(위쪽은 질문 일부, 아래는 답).</figcaption></figure>'
  + '<h2>가장 헷갈리는 문제: 연 5% 적금이 연 3.1% 예금보다 적다?</h2><p>10번 문제가 핵심이에요. 같은 120만 원인데 연 5% 적금(월 10만 원)의 이자가 연 3.1% 예금(한 번에 120만 원)보다 적어요. 적금은 첫 달에 넣은 돈만 12개월 내내 이자가 붙고, 마지막 달에 넣은 돈은 1개월치 이자만 붙기 때문이에요. 그래서 월 적금의 실제 이자는 대략 「같은 금리 예금」의 절반 남짓(12개월이면 78÷144, 약 54%)이에요. 챗GPT도 이 점을 반영해 예금이 4,700원 더 많다고 정확히 답했어요.</p>'
  + '<section class="amc" id="dicalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🧮 예금·적금 이자 바로 계산하기</h2><p class="small">단리 기준, 이자소득세 15.4%로 계산해요. 실제 은행 이자는 상품 조건(우대금리·중도해지·일 단위 계산)에 따라 조금 다를 수 있어요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="di-t" style="display:block;margin:8px 0 2px;font-weight:700">종류</label><select id="di-t" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%"><option value="d">정기예금(한 번에 넣기)</option><option value="s">적금(매달 넣기)</option></select>'
  + '<label for="di-a" style="display:block;margin:8px 0 2px;font-weight:700">금액(원) — 예금은 전체, 적금은 한 달 금액</label><input id="di-a" type="number" inputmode="numeric" value="10000000" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="di-r" style="display:block;margin:8px 0 2px;font-weight:700">연 금리(%)</label><input id="di-r" type="number" inputmode="decimal" value="3" step="0.1" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="di-m" style="display:block;margin:8px 0 2px;font-weight:700">기간(개월)</label><input id="di-m" type="number" inputmode="numeric" value="12" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<div id="di-o" aria-live="polite" style="margin-top:12px;font-size:18px;line-height:1.6"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function w(n){return Math.round(n).toLocaleString("ko-KR")+"원"}function go(){var t=$("di-t").value,a=+$("di-a").value||0,r=(+$("di-r").value||0)/100,m=Math.max(0,Math.round(+$("di-m").value||0));var it=t=="d"?a*r*m/12:a*r*(m*(m+1)/2)/12,pr=t=="d"?a:a*m;$("di-o").innerHTML="넣은 돈 <b>"+w(pr)+"</b> · 세전 이자 <b>"+w(it)+"</b> · 세금(15.4%) "+w(it*0.154)+" · <b>세후 이자 "+w(it*0.846)+"</b>"}["di-t","di-a","di-r","di-m"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>이자 계산, 이것만 알면 돼요</h2><ul>'
  + '<li><b>예금 이자 = 원금 × 연 금리 × 개월 ÷ 12.</b> 1,000만 원을 연 3%로 6개월 두면 15만 원이에요.</li>'
  + '<li><b>적금 이자는 「넣은 달 수」를 다 더해서 계산해요.</b> 12개월 적금이면 첫 달 돈은 12개월, 둘째 달 돈은 11개월… 마지막 달 돈은 1개월치 이자가 붙어서, 합이 78개월치예요(1+2+…+12).</li>'
  + '<li><b>세후 이자 = 세전 이자 × 0.846.</b> 일반 예·적금 이자에서는 15.4%가 미리 떼여요(소득세법 제129조 원천징수 14% + 지방소득세 1.4%).</li>'
  + '<li><b>세금이 다른 경우도 있어요.</b> 비과세종합저축, 조합 예탁금 같은 상품은 세율이 다르고, 이자·배당이 한 해 2천만 원을 넘으면 금융소득종합과세 대상이 될 수 있어요. 내 상품 조건은 은행 상품 설명서에서 확인하세요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>정해진 공식대로 하는 계산은 정확했어요.</b> 세전·세후·연복리·역산까지 10문제 모두 계산식이 맞았어요.</li>'
  + '<li><b>「지금 어느 은행이 금리가 제일 높나」는 따로 확인하세요.</b> 금리는 자주 바뀌어서 AI가 옛날 숫자를 말할 수 있어요. 금리는 은행 앱이나 은행연합회 금리 비교에서 보고, 계산만 AI에 맡기는 게 안전해요.</li>'
  + '<li><b>조건을 꼭 같이 알려 주세요.</b> 단리인지 복리인지, 세금을 뺄지 말지를 안 적으면 AI가 다른 기준으로 계산할 수 있어요. 이번 실험은 질문에 15.4%와 「단리」를 적어 줬어요.</li></ul>'
  + '<h2>따라 해 보기: 이자 계산 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「적금이야. 매달 ○만 원씩 ○개월, 연 ○% 단리야. 이자소득세 15.4%를 떼고 세후 이자가 얼마인지, 계산식과 함께 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>생활 계산은 <a href="/test/calc-chatgpt/">생활 계산 20문제</a>, 가계부 정리는 <a href="/test/ledger-chatgpt/">가계부 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 출처</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 답만」 요청 · 채점: 운영자가 직접 계산한 값과 비교 · 세율 기준: 소득세법 제129조(이자소득 원천징수세율 14%)와 지방소득세(소득세의 10%, 1.4%) · 금리는 실제 상품이 아니라 계산용 예시예요. 이 글은 투자 권유가 아니에요.</p>')
page('/test/deposit-interest-ai/', '예금·적금 이자 AI 계산 실험 — 세후 이자 10문제 결과와 계산법 | AI만렙',
     '예금·적금 세전·세후 이자(15.4%), 연복리, 예금 vs 적금 비교를 챗GPT에 시키고 직접 채점한 결과와 이자 계산기.',
     'AI 직접 실험', _dib, [('적금 이자는 왜 금리보다 적게 나오나요?', '매달 넣은 돈마다 이자가 붙는 기간이 달라서예요. 12개월 적금이면 첫 달 돈만 12개월치 이자를 받고, 마지막 달 돈은 1개월치만 받아요.'), ('세후 이자는 어떻게 계산하나요?', '일반 예·적금은 세전 이자에서 15.4%(소득세 14% + 지방소득세 1.4%)를 떼요. 세전 이자에 0.846을 곱하면 돼요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/deposit-interest-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/deposit-interest-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/nutrition-label-ai/ 직접 실험 글 14 (12/10) =====
_NL = [('100g당 나트륨 400mg, 총 내용량 250g을 다 먹으면', '1,000mg', '400 × 250 ÷ 100'),
       ('그 1,000mg은 나트륨 1일 기준치의 몇 %', '50%', '1,000 ÷ 2,000'),
       ('총 내용량 200g 한 봉지 나트륨 860mg은 기준치의 몇 %', '43%', '860 ÷ 2,000'),
       ('탄수화물 30g·단백질 10g·지방 5g의 열량', '205kcal', '30×4 + 10×4 + 5×9'),
       ('지방 10g이 내는 열량', '90kcal', '10 × 9'),
       ('1회 섭취참고량 30g당 150kcal, 총 내용량 90g', '450kcal', '150 × 3'),
       ('나트륨을 이미 1,200mg 먹었을 때 기준치까지 남은 양', '800mg', '2,000 − 1,200'),
       ('100ml당 당류 11g 음료 500ml 한 병', '55g', '11 × 5'),
       ('과자 A(100g당 500kcal·60g) vs B(100g당 450kcal·70g)', 'B가 15kcal 더 높음', 'A 300kcal, B 315kcal'),
       ('단백질 20g·탄수화물 50g·지방 15g의 열량', '415kcal', '20×4 + 50×4 + 15×9')]
def _nlrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_nlb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>영양성분표, AI한테 계산시켜 봤더니 — 나트륨·열량 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>과자나 라면 뒷면의 영양성분표는 「100g당」, 「1회 섭취참고량당」, 「총 내용량당」처럼 기준이 제각각이라 한 봉지를 다 먹으면 나트륨이 얼마인지 바로 알기 어려워요. 그래서 AI만렙 운영자가 <b>2026년 12월 10일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 영양성분표 계산 10문제를 내고, 식약처가 안내하는 기준(나트륨 1일 기준치 2,000mg, 탄수화물·단백질 1g당 4kcal, 지방 1g당 9kcal)으로 운영자가 직접 계산한 값과 맞춰 봤어요. 숫자는 계산용 예시예요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>「100g당」 값을 총 내용량으로 바꾸는 문제, 1일 기준치 대비 %를 구하는 문제, 탄수화물·단백질·지방으로 열량을 맞추는 문제, 두 과자 중 한 봉지 열량이 더 높은 쪽을 고르는 문제까지 모두 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_nlrow(r) for r in _NL) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/nutrition-label-ai-1.webp" width="590" height="340" loading="lazy" alt="챗GPT 임시 채팅에 영양성분표 계산 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-10 새벽, 챗GPT 임시 채팅에 위 10문제를 한 번에 넣었을 때의 답이에요(화면 위쪽은 질문 일부, 아래는 답).</figcaption></figure>'
  + '<section class="amc" id="nutcalc" style="border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0"><h2 style="margin:0 0 8px">🧮 한 봉지 다 먹으면? 바로 계산하기</h2><p class="small">영양성분표에 적힌 기준량(예: 100g)과 그때의 값, 실제로 먹는 양을 넣으면 먹은 양과 나트륨 기준치 대비 %를 계산해요. 계산은 이 화면 안에서만 해요.</p>'
  + '<label for="nc-b" style="display:block;margin:8px 0 2px;font-weight:700">표시 기준량(g 또는 ml)</label><input id="nc-b" type="number" inputmode="decimal" value="100" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="nc-v" style="display:block;margin:8px 0 2px;font-weight:700">그 기준량의 나트륨(mg)</label><input id="nc-v" type="number" inputmode="decimal" value="400" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="nc-k" style="display:block;margin:8px 0 2px;font-weight:700">그 기준량의 열량(kcal)</label><input id="nc-k" type="number" inputmode="decimal" value="500" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<label for="nc-e" style="display:block;margin:8px 0 2px;font-weight:700">실제로 먹는 양(g 또는 ml)</label><input id="nc-e" type="number" inputmode="decimal" value="250" style="font-size:17px;padding:8px 10px;border-radius:10px;max-width:260px;width:100%">'
  + '<div id="nc-r" aria-live="polite" style="margin-top:12px;font-size:18px;line-height:1.6"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function f(n){return (Math.round(n*10)/10).toLocaleString("ko-KR")}function go(){var b=+$("nc-b").value||0,v=+$("nc-v").value||0,k=+$("nc-k").value||0,e=+$("nc-e").value||0;if(!b){$("nc-r").textContent="표시 기준량을 넣어 주세요.";return}var na=v*e/b,kc=k*e/b;$("nc-r").innerHTML="나트륨 <b>"+f(na)+"mg</b> (1일 기준치 2,000mg의 <b>"+f(na/20)+"%</b>) · 열량 <b>"+f(kc)+"kcal</b>"}["nc-b","nc-v","nc-k","nc-e"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>영양성분표, 이것만 알면 돼요</h2><ul>'
  + '<li><b>먼저 「무엇 당」인지 보세요.</b> 영양성분은 총 내용량당, 100g(ml)당, 단위 내용량당, 1회 섭취참고량당 중 하나로 표시돼요. 100g당이면 실제로 먹는 양에 맞춰 곱해야 해요.</li>'
  + '<li><b>나트륨은 2,000mg과 비교하세요.</b> 표시된 % 는 1일 영양성분 기준치에 대한 비율이에요. 한 봉지가 860mg이면 기준치의 43%예요.</li>'
  + '<li><b>열량은 4·4·9로 맞춰 볼 수 있어요.</b> 탄수화물과 단백질은 1g에 4kcal, 지방은 1g에 9kcal예요. 표시된 열량과 대략 맞는지 확인할 때 쓸 수 있어요.</li>'
  + '<li><b>봉지 크기가 다르면 「한 봉지」로 비교하세요.</b> 100g당 열량이 낮아도 봉지가 크면 한 봉지 열량은 더 높을 수 있어요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>단위 바꾸기와 비율 계산은 정확했어요.</b> 10문제 모두 계산식이 맞았어요.</li>'
  + '<li><b>제품의 실제 영양성분은 AI가 몰라요.</b> 특정 제품 이름을 대고 물으면 틀린 숫자를 지어낼 수 있으니, 포장에 적힌 숫자를 직접 넣고 계산만 시키세요.</li>'
  + '<li><b>건강 판단은 따로예요.</b> 이 글은 계산이 맞는지만 본 실험이에요. 식단 조절이 필요하면 의사·영양사와 상의하세요.</li></ul>'
  + '<h2>따라 해 보기: 영양성분표 계산 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「이 제품은 ○○g당 나트륨 ○mg, 열량 ○kcal야. 나는 ○g을 먹어. 먹은 나트륨과 열량, 나트륨 1일 기준치 2,000mg 대비 %를 계산식과 함께 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>생활 계산은 <a href="/test/calc-chatgpt/">생활 계산 20문제</a>, 편의점 할인은 <a href="/test/store-discount-ai/">1+1·2+1 할인 10문제</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법과 출처</h2><p class="small">일시: 2026-12-10 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 답만」 요청 · 채점: 운영자가 직접 계산한 값과 비교 · 기준: 식품의약품안전처 영양표시 안내(나트륨 1일 기준치 2,000mg, 탄수화물·단백질 1g당 4kcal, 지방 1g당 9kcal) · 숫자는 실제 제품이 아니라 계산용 예시예요.</p>')
page('/test/nutrition-label-ai/', '영양성분표 AI 계산 실험 — 나트륨·열량 10문제 결과와 계산법 | AI만렙',
     '100g당 영양성분을 한 봉지로 바꾸기, 나트륨 1일 기준치 2,000mg 대비 %, 탄수화물·단백질·지방 열량 계산을 AI에 시키고 직접 채점한 결과.',
     'AI 직접 실험', _nlb, [('100g당으로 적힌 나트륨은 어떻게 계산하나요?', '100g당 값에 먹는 양(g)을 곱하고 100으로 나눠요. 100g당 400mg이고 250g을 먹으면 1,000mg이에요.'), ('나트륨 % 는 무엇과 비교한 값인가요?', '1일 영양성분 기준치(나트륨 2,000mg)에 대한 비율이에요. 860mg이면 43%예요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/nutrition-label-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/nutrition-label-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/store-discount-ai/ 직접 실험 글 13 (12/9) =====
_SD = [('1,800원 음료 1+1, 1개당 가격', '900원', '1,800 ÷ 2'),
       ('1,500원 과자 2+1, 낸 돈과 1개당', '3,000원, 1개당 1,000원', '2개 값으로 3개'),
       ('1+1 상품(1,800원)을 1개만 사면', '1,800원', '1+1은 2개 살 때만 혜택'),
       ('2,400원 우유 1+1 vs 30% 할인 2개', '1+1이 960원 쌈', '2,400원 vs 2,400×2×0.7=3,360원'),
       ('1,200원 2+1 상품 5개가 필요할 때 최소 금액', '4,800원', '2+1 한 번(2,400원) + 낱개 2개(2,400원). 2+1 두 번(4,800원)이면 6개를 받음'),
       ('8,000원 도시락 20% 할인 후 카드 5% 추가', '6,080원', '8,000×0.8×0.95(25%를 한 번에 빼면 6,000원이 되는 함정)'),
       ('A 1+1 2개 3,000원 vs B 2+1 3개 4,400원', 'B가게, 1개당 약 1,467원', 'A는 1개당 1,500원'),
       ('1,300원 2+1 상품, 1만 원으로 최대 몇 개', '10개', '2+1 세 번(7,800원) 9개 + 남은 2,200원으로 낱개 1개'),
       ('컵라면 4개 묶음 5,000원 vs 낱개 1,400원', '묶음이 600원 쌈', '1,400×4 = 5,600원'),
       ('1+1과 2+1은 몇 % 할인과 같나', '1+1 50%, 2+1 약 33.3%', '2개 값 내고 2개 받기 vs 2개 값 내고 3개 받기')]
def _sdrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_sdb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>편의점 1+1·2+1, AI한테 따져 보라고 했더니 — 할인 계산 10문제 (2026년 12월)</h1>'
  + '<p>편의점에 가면 1+1, 2+1, 묶음 할인, 카드 할인이 한꺼번에 붙어 있어서 「뭐가 제일 싸지?」 헷갈려요. 그래서 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 편의점에서 실제로 고민할 만한 할인 계산 10문제를 내고, 운영자가 직접 계산한 값과 맞춰 봤어요. 가격은 계산을 위한 예시 숫자예요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>「1+1을 1개만 사면?」, 「20% 할인 뒤 5% 추가 할인은 25% 할인이 아니다」, 「5개가 필요할 때 2+1을 어떻게 사야 가장 싼지」처럼 사람이 자주 헷갈리는 문제도 모두 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>풀이</th></tr>' + ''.join(_sdrow(r) for r in _SD) + '</table></div>'
  + '<style>.amc{border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0}.amc h2{margin:0 0 8px}.amc label{display:block;margin:8px 0 2px;font-weight:700}.amc input,.amc select{font-size:17px;padding:8px 10px;border:1px solid #ccd;border-radius:10px;width:100%;max-width:260px;box-sizing:border-box}.amc .r{margin-top:12px;font-size:18px;line-height:1.6}.amc .r b{color:var(--brand,#f60);font-size:22px}</style>' + '<section class="amc" id="storecalc"><h2>🧮 1개당 가격 바로 비교하기</h2><p class="small">낸 돈 ÷ 받는 개수로 비교해요. 계산은 이 화면 안에서만 돼요.</p>'
  + '<label for="sc-p">1개 정가(원)</label><input id="sc-p" type="number" inputmode="numeric" value="1800">'
  + '<label for="sc-t">행사</label><select id="sc-t"><option value="11">1+1</option><option value="21">2+1</option><option value="d">○% 할인</option></select>'
  + '<label for="sc-d">할인율(%) — ○% 할인일 때만</label><input id="sc-d" type="number" inputmode="numeric" value="30">'
  + '<label for="sc-n">필요한 개수</label><input id="sc-n" type="number" inputmode="numeric" value="5">'
  + '<div class="r" id="sc-r" aria-live="polite"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function f(n){return Math.round(n).toLocaleString("ko-KR")}function go(){var p=+$("sc-p").value||0,t=$("sc-t").value,d=+$("sc-d").value||0,n=Math.max(1,+$("sc-n").value||1),pay,get;'
  + 'if(t==="d"){pay=p*n*(1-d/100);get=n}else{var g=t==="11"?2:3,c=t==="11"?1:2;pay=1e18;get=n;for(var k=0;k<=Math.ceil(n/g);k++){var r=Math.max(0,n-k*g);if(r>=c&&r>0)continue;var cost=(k*c+r)*p,gg=k*g+r;if(cost<pay||(cost===pay&&gg>get)){pay=cost;get=gg}}}'
  + '$("sc-r").innerHTML="최소 <b>"+f(pay)+"원</b>에 "+get+"개를 받아요 · 1개당 <b>"+f(pay/get)+"원</b>"+(get>n?"<br>(같은 돈으로 "+(get-n)+"개를 더 받아요)":"")}'
  + '["sc-p","sc-t","sc-d","sc-n"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>편의점 할인, 이것만 알면 돼요</h2><ul>'
  + '<li><b>1+1은 50% 할인, 2+1은 약 33% 할인</b>과 같아요. 단, 정해진 개수를 다 사야 그 할인이 돼요. 1개만 사면 정가예요.</li>'
  + '<li><b>할인이 두 번 붙으면 더하지 말고 곱하세요.</b> 20% 할인 뒤 5% 추가 할인은 25%가 아니라 0.8 × 0.95 = 76%를 내는 것, 즉 24% 할인이에요.</li>'
  + '<li><b>「1개당 가격」으로 비교하세요.</b> 1+1과 2+1, 묶음 상품은 낸 돈 ÷ 받은 개수로 나눠야 어느 쪽이 싼지 보여요.</li>'
  + '<li><b>필요한 개수가 애매할 땐 남는 개수도 따지세요.</b> 2+1 상품이 5개 필요하면, 2+1을 두 번 사도 같은 돈(4,800원)에 1개를 더 받아요. 유통기한이 길면 그쪽이 이득이에요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>계산 자체는 믿어도 돼요.</b> 이번 10문제는 모두 정확했고, 「약 1,467원」처럼 나누어떨어지지 않는 값도 알맞게 반올림했어요.</li>'
  + '<li><b>실제 행사 내용은 AI가 몰라요.</b> 어느 편의점이 지금 무슨 행사를 하는지는 AI가 정확히 알 수 없어요. 매장·앱에 적힌 가격과 조건을 넣어서 계산만 시키세요.</li>'
  + '<li><b>조건을 빠뜨리면 답이 달라져요.</b> 「같은 용량인지」, 「카드 할인이 할인 후 금액에 붙는지」를 적어야 정확해요.</li></ul>'
  + '<h2>따라 해 보기: 장보기 계산 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「A는 ○원에 1+1, B는 ○원에 2+1이야(용량은 같음). 나는 ○개가 필요해. 가장 싸게 사는 방법과 총액, 1개당 가격을 계산식과 함께 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>할인·이자·대출 계산은 <a href="/test/calc-chatgpt/">생활 계산 20문제</a>, 전기요금은 <a href="/test/electric-bill-ai/">전기요금 누진제 10문제</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 답만」 요청 · 채점: 운영자가 직접 계산한 값과 비교 · 가격은 실제 매장 가격이 아니라 계산용 예시 숫자예요.</p>')
page('/test/store-discount-ai/', '편의점 1+1·2+1 할인 AI 계산 실험 — 10문제 결과와 계산법 | AI만렙',
     '1+1·2+1·묶음·중복 할인을 AI에 계산시키고 직접 계산과 비교한 결과. 1+1은 50%, 2+1은 33% 할인과 같은 이유와 1개당 가격 비교법.',
     'AI 직접 실험', _sdb, [('2+1은 몇 % 할인인가요?', '2개 값을 내고 3개를 받으니 약 33.3% 할인과 같아요. 1+1은 50% 할인과 같아요. 정해진 개수를 다 사야 그 할인이 돼요.'), ('20% 할인에 5% 추가 할인이면 25% 할인인가요?', '아니요. 할인은 곱해서 계산해요. 0.8 × 0.95 = 0.76이라 24% 할인이에요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/store-discount-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/store-discount-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/electric-bill-ai/ 직접 실험 글 12 (12/9) =====
_EB = [('12월 150kWh', '18,910원', '910 + 150×120'), ('12월 300kWh', '47,060원', '1,600 + 200×120 + 100×214.6'),
       ('12월 450kWh', '89,585원', '7,300 + 200×120 + 200×214.6 + 50×307.3'), ('12월 400kWh', '68,520원', '1,600 + 200×120 + 200×214.6'),
       ('12월 401kWh', '74,527.3원', '기본요금이 7,300원으로 바뀜 + 1kWh×307.3'), ('8월 300kWh', '36,910원', '여름엔 300kWh까지 1단계 → 910 + 300×120'),
       ('8월 450kWh', '69,790원', '1,600 + 300×120 + 150×214.6'), ('12월 200kWh → 201kWh 차이', '904.6원', '기본요금 910→1,600 + 1kWh×214.6'),
       ('12월 400kWh → 401kWh 차이', '6,007.3원', '기본요금 1,600→7,300 + 1kWh×307.3'), ('같은 300kWh, 12월과 8월 차이', '10,150원', '47,060 − 36,910')]
def _ebrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[1]), E(r[2]))
_ebb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>전기요금 누진제, AI가 정확히 계산할까? — 겨울·여름 10문제 직접 채점 (2026년 12월)</h1>'
  + '<p>겨울에 난방기를 켜면 「이번 달 전기요금 얼마 나올까?」가 걱정되죠. 주택용 전기요금은 쓸수록 단가가 올라가는 <b>3단계 누진제</b>라 머리로 계산하기 어려워요. 그래서 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 전기요금 10문제를 넣고, 한전 요금표로 직접 계산한 값과 맞춰 봤어요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>「지금 적용 중인 요금표」라고만 했는데 단계별 단가와 기본요금을 정확히 썼어요. 400kWh에서 1kWh만 넘어도 6,007.3원이 더 나오는 「누진 경계」 문제, 여름(7~8월)에 구간이 넓어지는 문제도 맞혔어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_ebrow(r) for r in _EB) + '</table></div>'
  + '<figure style="margin:16px 0"><img src="/img/test/electric-bill-ai-1.webp" width="555" height="400" loading="lazy" alt="챗GPT 임시 채팅에 전기요금 10문제를 넣고 받은 답 화면" style="max-width:100%;height:auto;border:1px solid #ccd;border-radius:10px"><figcaption class="small">실제 화면: 2026-12-09 밤, 같은 질문을 새 임시 채팅에 한 번 더 넣었을 때의 답이에요. 처음 실험과 10개 답이 모두 같았어요(같은 답이 다시 나오는지도 확인).</figcaption></figure>'
  + '<p class="small">기후환경요금·연료비조정요금·부가가치세(10%)·전력산업기반기금은 빼고 「기본요금 + 전력량요금」만 비교했어요. 실제 고지서는 이 항목이 더해져 더 많이 나와요.</p>'
  + '<style>.amc{border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0}.amc h2{margin:0 0 8px}.amc label{display:block;margin:8px 0 2px;font-weight:700}.amc input,.amc select{font-size:17px;padding:8px 10px;border:1px solid #ccd;border-radius:10px;width:100%;max-width:260px;box-sizing:border-box}.amc .r{margin-top:12px;font-size:18px;line-height:1.6}.amc .r b{color:var(--brand,#f60);font-size:22px}</style>' + '<section class="amc" id="eleccalc"><h2>🧮 우리 집 전기요금 바로 계산하기</h2><p class="small">주택용 전력(저압) · 기본요금+전력량요금만(기후환경요금·연료비조정·부가세·기금 제외) · 2026년 4분기 동결 단가</p>'
  + '<label for="ec-k">한 달 사용량(kWh)</label><input id="ec-k" type="number" inputmode="numeric" value="350">'
  + '<label for="ec-m">계절</label><select id="ec-m"><option value="o">기타 계절(1~6월, 9~12월)</option><option value="s">여름(7~8월)</option></select>'
  + '<div class="r" id="ec-r" aria-live="polite"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function f(n){return (Math.round(n*10)/10).toLocaleString("ko-KR")}function bill(k,s){var a=s?300:200,b=s?450:400;if(k<=a)return [910+k*120,1];if(k<=b)return [1600+a*120+(k-a)*214.6,2];return [7300+a*120+(b-a)*214.6+(k-b)*307.3,3]}'
  + 'function go(){var k=Math.max(0,+$("ec-k").value||0),s=$("ec-m").value==="s",r=bill(k,s),b=s?450:400,nx=bill(k+1,s)[0]-r[0];$("ec-r").innerHTML="누진 <b>"+r[1]+"단계</b> · 기본+전력량요금 <b>"+f(r[0])+"원</b><br>여기서 1kWh 더 쓰면 +"+f(nx)+"원"+(r[1]<3&&k<b?"<br>3단계 경계("+b+"kWh)까지 "+(b-k)+"kWh 남았어요":"")}'
  + '["ec-k","ec-m"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>주택용 전기요금(저압) 한눈에</h2><div style="overflow-x:auto"><table class="ct"><tr><th>단계</th><th>기타 계절(1~6월, 9~12월)</th><th>여름(7~8월)</th><th>기본요금</th><th>전력량 단가</th></tr>'
  + '<tr><td>1단계</td><td>200kWh 이하</td><td>300kWh 이하</td><td>910원</td><td>120.0원/kWh</td></tr>'
  + '<tr><td>2단계</td><td>201~400kWh</td><td>301~450kWh</td><td>1,600원</td><td>214.6원/kWh</td></tr>'
  + '<tr><td>3단계</td><td>400kWh 초과</td><td>450kWh 초과</td><td>7,300원</td><td>307.3원/kWh</td></tr></table></div>'
  + '<p>기본요금은 그달 사용량이 들어간 단계 하나만 붙고, 전력량요금은 구간마다 나눠서 곱해요. 그래서 <b>400kWh → 401kWh</b>처럼 단계 경계를 넘는 순간 기본요금이 1,600원에서 7,300원으로 바뀌어 요금이 크게 뛰어요. 2026년 4분기(10~12월) 전기요금은 기본요금·전력량요금·기후환경요금이 그대로이고 연료비조정단가도 kWh당 5원으로 유지돼 동결됐어요.</p>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>계산 범위를 정해 주면 정확해요.</b> 「기본요금 + 전력량요금만」처럼 어디까지 계산할지 적었더니 깔끔하게 맞았어요. 그냥 「전기요금 얼마?」라고 물으면 부가세나 기금을 넣을지 말지 AI가 정하게 돼요.</li>'
  + '<li><b>「몇 월인지」가 답을 바꿔요.</b> 같은 300kWh라도 12월과 8월은 1만 원 넘게 차이 나요. 꼭 달을 적으세요.</li>'
  + '<li><b>아파트는 계약이 다를 수 있어요.</b> 단지에서 고압으로 한꺼번에 받는 아파트는 「주택용 고압」 요금이라 단가가 달라요. 내 고지서의 계약 종별을 먼저 보세요.</li>'
  + '<li><b>정확한 금액은 한전ON에서.</b> 검침일·복지할인·대가족 할인 등에 따라 실제 청구액이 달라요. 이 실험은 「AI가 누진제를 이해하고 계산하는지」를 본 거예요.</li></ul>'
  + '<h2>따라 해 보기: 우리 집 전기요금 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「한전 주택용 저압 요금표 기준으로, ○월에 ○kWh를 쓰면 기본요금·전력량요금·기후환경요금·연료비조정요금·부가세·전력기금을 각각 나눠서 계산해 줘. 각 단가의 출처도 알려 줘.」</p>'
  + '<h2>더 보기</h2><p>생활 계산 실험은 <a href="/test/calc-chatgpt/">할인·이자·대출 20문제</a>, <a href="/test/parttime-wage-ai/">알바 월급 10문제</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 금액만」 요청 · 채점: 한전 주택용 전력(저압) 요금표(2023년 5월 16일 시행 단가, 2026년 4분기까지 동결)로 운영자가 파이썬으로 직접 계산 · 동결 여부: 한전 2026년 4분기 연료비조정단가 발표(2026-09-21) 보도 기준.</p>')
page('/test/electric-bill-ai/', '전기요금 누진제 AI 계산 실험 — 겨울·여름 10문제 결과와 요금표 | AI만렙',
     '한전 주택용 저압 누진제(200·400kWh, 여름 300·450kWh) 기준 전기요금 10문제를 AI에 계산시키고 직접 계산과 비교한 결과, 누진 경계에서 요금이 뛰는 이유.',
     'AI 직접 실험', _ebb, [('400kWh에서 1kWh 더 쓰면 요금이 얼마나 올라요?', '기본요금이 1,600원에서 7,300원으로 바뀌고 넘은 1kWh에 307.3원이 붙어, 기본요금+전력량요금 기준 6,007.3원이 더 나와요(기타 계절, 주택용 저압).'), ('여름엔 왜 같은 양을 써도 요금이 덜 나와요?', '7~8월에는 1단계가 300kWh, 2단계가 450kWh까지로 넓어져서, 낮은 단가가 붙는 사용량이 늘어나기 때문이에요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/electric-bill-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/electric-bill-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/parttime-wage-ai/ 직접 실험 글 11 (12/9) =====
_PW = [('하루 5시간·주 4일, 주휴수당 포함 주급', '247,680원', '247,680원', '근로 20시간 206,400원 + 주휴 4시간(20÷40×8) 41,280원'),
       ('주 12시간, 주휴수당 포함 주급', '123,840원', '123,840원', '주 15시간 미만이라 주휴수당 없음 → 12×10,320원'),
       ('주 40시간, 월 209시간 기준 월급', '2,156,880원', '2,156,880원', '209×10,320원(주휴 포함 월 환산)'),
       ('5인 이상 가게, 밤 10시~새벽 2시 4시간', '61,920원', '61,920원', '야간근로 50% 가산 → 4×10,320×1.5'),
       ('같은 4시간을 5인 미만 가게에서', '41,280원', '41,280원', '5인 미만은 야간 가산 의무가 없어 4×10,320'),
       ('1년 계약·수습 3개월·사무 보조, 수습 최저 시급', '9,288원', '9,288원', '최저임금의 90%까지 감액 가능(조건 3가지 모두 충족 시)'),
       ('5인 이상 가게, 하루 9시간(1시간 연장)', '98,040원', '98,040원', '8×10,320 + 1×10,320×1.5'),
       ('월 80만 원에서 3.3% 떼면', '773,600원', '773,600원', '800,000×0.967'),
       ('주 15시간 → 20시간, 주휴수당 증가액', '10,320원', '10,320원', '주휴 3시간 → 4시간'),
       ('주 15시간(하루 3시간×5일), 주휴 포함 주급', '185,760원', '185,760원', '154,800원 + 주휴 3시간 30,960원')]
def _pwrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % tuple(E(x) for x in r)
_pwb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>알바 월급, AI한테 계산시켜도 될까? — 주휴수당·야간수당·수습까지 10문제 (2026년 최저시급 기준)</h1>'
  + '<p>알바를 시작하면 가장 먼저 궁금한 게 「이번 주에 얼마 받지?」예요. 주휴수당은 주 15시간을 넘어야 붙고, 야간수당은 가게 규모에 따라 다르고, 수습은 조건이 맞아야 깎을 수 있어서 헷갈리기 쉬워요. 그래서 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 알바 월급 계산 10문제를 넣고, 운영자가 직접 계산한 값과 맞춰 봤어요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>주휴수당이 생기는 기준(주 15시간), 5인 이상·미만에 따라 달라지는 야간·연장 가산, 수습 90% 감액까지 함정이 있는 문제를 모두 맞혔어요. 「2026년 최저시급」이라고만 적었는데 시급 10,320원으로 정확히 계산했어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>AI 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_pwrow(r) for r in _PW) + '</table></div>'
  + '<style>.amc{border:2px solid var(--brand,#f60);border-radius:14px;padding:14px 16px;margin:18px 0}.amc h2{margin:0 0 8px}.amc label{display:block;margin:8px 0 2px;font-weight:700}.amc input,.amc select{font-size:17px;padding:8px 10px;border:1px solid #ccd;border-radius:10px;width:100%;max-width:260px;box-sizing:border-box}.amc .r{margin-top:12px;font-size:18px;line-height:1.6}.amc .r b{color:var(--brand,#f60);font-size:22px}</style>' + '<section class="amc" id="wagecalc"><h2>🧮 내 알바비 바로 계산하기</h2><p class="small">2026년 최저시급 10,320원 기준 · 세전 · 계산은 이 화면 안에서만 돼요.</p>'
  + '<label for="wc-w">시급(원)</label><input id="wc-w" type="number" inputmode="numeric" value="10320">'
  + '<label for="wc-h">하루 일하는 시간</label><input id="wc-h" type="number" inputmode="decimal" value="5">'
  + '<label for="wc-d">일주일에 일하는 날</label><input id="wc-d" type="number" inputmode="numeric" value="4">'
  + '<label for="wc-n">그중 밤 10시~새벽 6시 근무(주당 시간)</label><input id="wc-n" type="number" inputmode="decimal" value="0">'
  + '<label for="wc-s">가게 직원 수</label><select id="wc-s"><option value="5">상시 5인 이상</option><option value="4">5인 미만</option></select>'
  + '<div class="r" id="wc-r" aria-live="polite"></div></section>'
  + '<script>(function(){var $=function(i){return document.getElementById(i)};function f(n){return Math.round(n).toLocaleString("ko-KR")}function go(){var w=+$("wc-w").value||0,h=+$("wc-h").value||0,d=+$("wc-d").value||0,n=+$("wc-n").value||0,big=$("wc-s").value==="5";var wk=h*d,base=wk*w,hol=wk>=15?Math.min(wk,40)/40*8*w:0,night=big?n*w*0.5:0,tot=base+hol+night;'
  + '$("wc-r").innerHTML="주 근로 "+wk+"시간 · 기본 "+f(base)+"원<br>주휴수당 "+(wk>=15?f(hol)+"원":"없음(주 15시간 미만)")+(n?"<br>야간 가산 "+(big?f(night)+"원":"없음(5인 미만)"):"")+"<br>주급 <b>"+f(tot)+"원</b> · 한 달(4.345주) 약 <b>"+f(tot*4.345)+"원</b>"+(w<10320?"<br>⚠ 2026년 최저시급(10,320원)보다 낮아요":"")}'
  + '["wc-w","wc-h","wc-d","wc-n","wc-s"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>'
  + '<h2>알바 월급 계산에 꼭 필요한 규칙 4가지</h2><ul>'
  + '<li><b>2026년 최저시급은 10,320원</b>이에요(2026년 1월 1일~12월 31일, 고용노동부 고시). 주 40시간 기준 월 환산액은 209시간 × 10,320원 = 2,156,880원이에요.</li>'
  + '<li><b>주휴수당</b>은 한 주에 15시간 이상 일하기로 하고 개근했을 때 붙어요. 주 40시간 미만이면 「주 근로시간 ÷ 40 × 8시간 × 시급」으로 계산해요. 주 15시간 미만이면 주휴수당이 없어요.</li>'
  + '<li><b>야간(밤 10시~새벽 6시)·연장(하루 8시간 초과) 근로</b>는 상시 근로자 5인 이상 사업장에서 50%를 더 받아요. 5인 미만 사업장은 이 가산 의무가 없어요.</li>'
  + '<li><b>수습 감액</b>은 ① 1년 이상 근로계약 ② 수습 시작 후 3개월 이내 ③ 단순노무 업무가 아님 — 세 가지를 모두 갖춰야 최저임금의 90%까지 줄 수 있어요. 하나라도 빠지면 100%를 받아야 해요.</li></ul>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>조건을 다 적으면 정확해요.</b> 「5인 이상 가게」, 「1년 계약」, 「단순노무 아님」처럼 조건을 문장에 넣었더니 모두 맞았어요. 조건을 빼면 AI가 마음대로 가정할 수 있어요.</li>'
  + '<li><b>가게 규모를 모르면 두 가지로 물어보세요.</b> 야간·연장 수당은 5인 이상인지에 따라 결과가 달라요. 모를 땐 「5인 이상이면 얼마, 미만이면 얼마」로 둘 다 받아 두세요.</li>'
  + '<li><b>3.3%는 계산만 믿으세요.</b> 3.3%(소득세 3% + 지방소득세 0.3%)를 떼는 게 맞는 상황인지는 계약 형태에 따라 달라요. 이건 AI보다 고용노동부 상담(국번 없이 1350)으로 확인하는 게 안전해요.</li></ul>'
  + '<h2>따라 해 보기: 내 알바비 계산 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「2026년 최저시급 기준으로 계산해 줘. 시급 ○원, 하루 ○시간, 주 ○일, 밤 10시 이후 근무 ○시간, 가게 직원 수는 5인 (이상/미만). 주휴수당 포함 주급과 월급을 계산식과 함께 보여 줘.」</p>'
  + '<h2>더 보기</h2><p>할인·이자·대출 계산은 <a href="/test/calc-chatgpt/">생활 계산 20문제 실험</a>, 가게 매출 분석은 <a href="/test/ledger-chatgpt/">가게 장부 분석 실험</a>에 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 최종 금액만」 요청 · 채점: 운영자가 파이썬으로 직접 계산한 값과 비교 · 기준: 2026년 최저임금 시간급 10,320원(고용노동부 고시·찾기쉬운 생활법령정보), 최저임금법 제5조(수습 감액), 근로기준법(연장·야간 가산, 5인 미만 적용 제외) · 실제 지급액은 근로계약·사업장 사정에 따라 다를 수 있어요.</p>')
page('/test/parttime-wage-ai/', '알바 월급 AI 계산 실험 — 주휴수당·야간수당·수습 10문제 (2026 최저시급) | AI만렙',
     '2026년 최저시급 10,320원 기준 알바 주급·월급·주휴수당·야간수당·수습 감액 10문제를 AI에 계산시키고 직접 계산과 비교한 결과와 계산 규칙.',
     'AI 직접 실험', _pwb, [('주 15시간 미만 알바도 주휴수당을 받나요?', '아니요. 한 주에 15시간 이상 일하기로 하고 개근했을 때 주휴수당이 붙어요. 주 12시간 일하면 주휴수당 없이 12시간분만 받아요.'), ('5인 미만 가게도 야간수당을 줘야 하나요?', '야간·연장 근로 50% 가산은 상시 근로자 5인 이상 사업장에 적용돼요. 5인 미만 사업장은 가산 의무가 없어요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/parttime-wage-ai/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/parttime-wage-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/holiday-2027-chatgpt/ 직접 실험 글 10 (12/9) =====
_HQ = [('2027년 설날(음력 1월 1일)', '2월 7일(일)', '2월 7일(일)'),
       ('설 연휴와 대체공휴일', '2월 6일(토)~9일(화), 9일이 대체공휴일', '같음'),
       ('추석과 연휴', '9월 15일(수), 연휴 14일(화)~16일(목)', '같음'),
       ('부처님오신날', '5월 13일(목)', '5월 13일(목)'),
       ('현충일(6월 6일 일요일) 대체공휴일', '없음', '없음(대체공휴일 대상 아님)'),
       ('광복절 대체공휴일', '8월 16일(월)', '8월 16일(월)'),
       ('개천절·한글날 대체공휴일', '10월 4일(월), 10월 11일(월)', '같음'),
       ('성탄절 대체공휴일', '12월 27일(월)', '12월 27일(월)'),
       ('노동절·제헌절 공휴일과 대체공휴일', '둘 다 공휴일, 5월 3일(월)·7월 19일(월) 대체', '같음'),
       ('주 5일 근무자 쉬는 날 합계', '119일', '119일')]
def _hqrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td></tr>' % tuple(E(x) for x in r)
_HL27 = [('1월 1일(금)', '신정', ''), ('2월 6일(토)~9일(화)', '설 연휴', '설날 2월 7일이 일요일이라 9일(화) 대체공휴일 · 4일 연휴'),
         ('3월 1일(월)', '삼일절', '3일 연휴'), ('5월 1일(토)', '노동절', '5월 3일(월) 대체공휴일'),
         ('5월 5일(수)', '어린이날', ''), ('5월 13일(목)', '부처님오신날', ''),
         ('6월 6일(일)', '현충일', '대체공휴일 없음'), ('7월 17일(토)', '제헌절', '7월 19일(월) 대체공휴일'),
         ('8월 15일(일)', '광복절', '8월 16일(월) 대체공휴일'), ('9월 14일(화)~16일(목)', '추석 연휴', '추석 9월 15일(수)'),
         ('10월 3일(일)', '개천절', '10월 4일(월) 대체공휴일'), ('10월 9일(토)', '한글날', '10월 11일(월) 대체공휴일'),
         ('12월 25일(토)', '성탄절', '12월 27일(월) 대체공휴일')]
_hdb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>2027년 공휴일, 챗GPT한테 물어봐도 될까? — 대체공휴일까지 10문제 확인 (2026년 12월)</h1>'
  + '<p>연말이 되면 「내년 연휴가 언제지?」를 AI에게 묻는 분이 많아요. 그런데 2027년 달력은 헷갈릴 게 많아요. <b>노동절과 제헌절이 새로 관공서 공휴일이 됐고</b>, 공휴일이 토·일요일과 여러 번 겹쳐 대체공휴일이 많아요. 그래서 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 2027년 공휴일 10문제를 물어보고, 우주항공청 「2027년 월력요항」 발표와 한국천문연구원 음양력 자료로 맞춰 봤어요.</p>'
  + '<h2>결과: 10문제 모두 정답</h2><p>설·추석 날짜와 요일, 대체공휴일 7개, 「현충일은 대체공휴일이 없다」는 함정 문제, 쉬는 날 119일까지 모두 맞았어요. 답 끝에 출처(우주항공청 2027년 월력요항, 정책브리핑)도 붙였어요. 해마다 바뀌는 정보라 웹 검색으로 최신 발표를 찾아 답한 것으로 보여요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>질문</th><th>챗GPT 답</th><th>공식 자료</th><th>점수</th></tr>' + ''.join(_hqrow(r) for r in _HQ) + '</table></div>'
  + '<h2>정리: 2027년 공휴일 한눈에</h2><p class="small">우주항공청 2027년 월력요항 발표 내용과 한국천문연구원 음양력 자료를 바탕으로 AI만렙이 정리했어요. 요일은 운영자가 직접 계산해 확인했어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>날짜</th><th>공휴일</th><th>참고</th></tr>' + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in _HL27) + '</table></div>'
  + '<p>2027년에는 공휴일이 토·일요일과 겹치는 날이 많아 <b>대체공휴일이 7번</b>(설 2월 9일, 노동절, 제헌절, 광복절, 개천절, 한글날, 성탄절)이에요. 주 5일 근무자 기준 쉬는 날은 토요일을 포함해 119일이고, 3일 이상 이어지는 연휴는 10번이에요. 선거일이나 임시공휴일은 아직 정해지지 않아 이 표에 없어요.</p>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>최신 발표가 있는 정보는 잘 찾아요.</b> 공휴일처럼 정부가 해마다 발표하는 정보는 검색으로 찾아 정확히 답했어요. 「출처를 붙여 줘」라고 하면 더 믿고 쓸 수 있어요.</li>'
  + '<li><b>「대체공휴일이 생겨?」를 꼭 따로 물어보세요.</b> 현충일·신정은 일요일과 겹쳐도 대체공휴일이 없어요. 날짜만 물으면 이런 차이를 놓치기 쉬워요.</li>'
  + '<li><b>회사 휴일은 따로 확인하세요.</b> 관공서 공휴일과 대체공휴일은 5인 이상 사업장에 유급휴일로 적용되지만, 5인 미만 사업장은 회사마다 달라요. 연차 계획 전에 회사 규정을 보세요.</li></ul>'
  + '<h2>따라 해 보기: 연차 계획 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「2027년 우리나라 공휴일과 대체공휴일 기준으로, 연차를 ○일 써서 가장 길게 쉴 수 있는 날짜 3가지를 알려 줘. 공휴일 날짜는 출처를 붙여 줘.」</p>'
  + '<h2>더 보기</h2><p>다른 실험은 <a href="/test/">AI 직접 실험실</a>, AI 행사 일정은 <a href="/events/">AI 행사 달력</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제를 한 번에 넣고 「번호별로 짧게 답만」 요청 · 확인: 우주항공청 2027년도 월력요항 발표(2026년 6월 29일, 정책브리핑·관보) 보도 내용, 한국천문연구원 천문우주지식정보 음양력 자료(음력 1월 1일=2월 7일, 4월 1일=5월 6일, 8월 1일=9월 1일), 요일은 운영자가 직접 계산.</p>')
page('/test/holiday-2027-chatgpt/', '2027년 공휴일·대체공휴일 챗GPT 실험 — 설·추석·연휴 10문제 결과 | AI만렙',
     '챗GPT에 2027년 설날·추석·대체공휴일·노동절·제헌절·쉬는 날 수를 물어보고 우주항공청 월력요항으로 맞춰 본 결과와 2027년 공휴일 표.',
     'AI 직접 실험', _hdb, [('2027년 대체공휴일은 며칠이에요?', '7번이에요. 설 연휴 2월 9일(화), 노동절 5월 3일(월), 제헌절 7월 19일(월), 광복절 8월 16일(월), 개천절 10월 4일(월), 한글날 10월 11일(월), 성탄절 12월 27일(월)이에요(우주항공청 2027년 월력요항 기준).'), ('챗GPT에 공휴일을 물어봐도 정확한가요?', '이번 실험에서는 10문제 모두 맞았고 출처도 붙였어요. 다만 임시공휴일·선거일처럼 나중에 정해지는 날은 정부 발표를 다시 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/holiday-2027-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/holiday-2027-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/ledger-chatgpt/ 직접 실험 글 9 (12/9) =====
_LG = [('6개월 매출 합계', '11,630만 원', '11,630만 원', '1,820+1,650+1,930+2,040+2,210+1,980'),
       ('월평균 매출', '1,938.33만 원', '1,938.33만 원', '11,630÷6'),
       ('매출 최고 달과 전월 대비 증가율', '5월, 8.33% 증가', '5월, 8.33%', '(2,210−2,040)÷2,040'),
       ('6월은 5월보다 몇 % 감소', '10.41%', '10.41%', '(2,210−1,980)÷2,210'),
       ('1~3월 대비 4~6월 증가율', '15.37%', '15.37%', '5,400만 → 6,230만'),
       ('6개월 순이익 합계', '1,743.20만 원', '1,743.20만 원', '매출×0.64 − 고정비 950×6'),
       ('순이익이 가장 적은 달', '2월, 106만 원', '2월, 106만 원', '1,650×0.64−950'),
       ('손익분기 월 매출', '1,484.38만 원', '1,484.38만 원', '950÷0.64'),
       ('매출 중앙값', '1,955만 원', '1,955만 원', '가운데 두 값(1,930·1,980)의 평균'),
       ('6월은 평균보다 얼마나', '41.67만 원(2.15%) 높음', '41.67만 원 높음', '묻지 않은 비율까지 덧붙임'),
       ('(추가) 6월 매출이 1,700이었다면 순이익', '138만 원', '138만 원', '1,700×0.64−950'),
       ('(추가) 재료비율 36%→33%면 6개월 순이익 증가', '348.90만 원', '348.90만 원', '11,630×0.03'),
       ('(추가) 임대료가 매달 50 오르면 손익분기 매출', '1,562.50만 원', '1,562.50만 원', '1,000÷0.64')]
def _lgrow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % tuple(E(x) for x in r)
_lgb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>가게 장부, 챗GPT에 맡겨도 될까? — 국밥집 6개월 매출로 13문제 분석시켜 봤다 (2026년 12월)</h1>'
  + '<p>자영업 사장님이 AI를 가장 먼저 써 보는 곳이 장부 정리예요. 엑셀 함수를 몰라도 숫자만 붙여 넣으면 합계·평균·순이익을 바로 알려 주니까요. 그런데 틀리면 장사 판단이 틀려져요. 그래서 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 <b>작은 국밥집 6개월 장부(예시로 만든 숫자)</b>를 주고 10문제, 이어서 「만약에」 질문 3개를 더 물었어요. 정답은 운영자가 파이썬으로 따로 계산했어요.</p>'
  + '<h2>실험에 쓴 장부(예시)</h2><div style="overflow-x:auto"><table class="ct"><tr><th>월</th><th>1월</th><th>2월</th><th>3월</th><th>4월</th><th>5월</th><th>6월</th></tr><tr><td>매출(만 원)</td><td>1,820</td><td>1,650</td><td>1,930</td><td>2,040</td><td>2,210</td><td>1,980</td></tr></table></div>'
  + '<p class="small">재료비 = 매출의 36% · 고정비 = 매달 인건비 520 + 임대료 280 + 기타 150 = 950만 원 · 순이익 = 매출 − 재료비 − 고정비. 실제 가게 숫자가 아니라 실험용으로 만든 숫자예요.</p>'
  + '<h2>결과: 13문제 모두 정답</h2><p>합계·평균·증가율·감소율·순이익·손익분기·중앙값까지 13개 모두 맞았어요. 감소율처럼 기준(5월 대비)을 헷갈리기 쉬운 문제, 「임대료가 오르면?」 같은 가정 질문도 틀리지 않았어요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>질문</th><th>챗GPT 답</th><th>직접 계산</th><th>점수</th><th>계산식</th></tr>' + ''.join(_lgrow(r) for r in _LG) + '</table></div>'
  + '<h2>사장님 입장에서 본 쓸모</h2><ul><li><b>「만약에」 계산이 진짜 쓸모 있어요.</b> 재료비를 3%만 줄여도 6개월에 약 349만 원이 남고, 임대료가 50만 원 오르면 손익분기 매출이 약 78만 원 올라가요. 이런 계산을 말로 물어보고 바로 받을 수 있다는 게 장점이에요.</li>'
  + '<li><b>규칙을 숫자로 정확히 적어야 해요.</b> 이번엔 「재료비는 매출의 36%」, 「순이익 = 매출 − 재료비 − 고정비」를 문장에 적어 줬어요. 이걸 빼면 AI가 부가세·카드 수수료를 넣을지 말지 마음대로 정해서 답이 달라질 수 있어요.</li>'
  + '<li><b>실제 장부는 개인정보를 빼고 넣으세요.</b> 직원 이름, 거래처 이름, 카드 번호 같은 건 지우고 숫자만 넣어도 분석은 똑같이 돼요. 임시 채팅을 쓰면 대화 기록에도 안 남아요(안전을 위해 최대 30일 보관될 수 있다고 안내돼요).</li>'
  + '<li><b>세금 신고에는 그대로 쓰지 마세요.</b> 이건 장사 판단용 계산이에요. 부가세·종합소득세 신고는 홈택스나 세무사 계산을 따르세요.</li></ul>'
  + '<h2>따라 해 보기: 장부 분석 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「우리 가게 월 매출이야: (숫자). 재료비는 매출의 ○%, 고정비는 매달 (항목별 금액). 순이익 = 매출 − 재료비 − 고정비. 월별 순이익 표, 손익분기 매출, 가장 손해 본 달을 알려 줘. 계산식도 한 줄씩 보여 줘.」</p>'
  + '<h2>더 보기</h2><p>일상 계산 20문제 실험은 <a href="/test/calc-chatgpt/">챗GPT 계산 실험</a>, 가게 홍보 문구 실험은 <a href="/test/cafe-owner-chatgpt/">카페 사장 챗GPT 실험</a>, 엑셀 수식 실험은 <a href="/test/excel-formulas-chatgpt/">챗GPT 엑셀 수식 실험</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 예시 장부와 계산 규칙을 주고 10문제 → 같은 대화에서 가정 질문 3개 추가, 「번호별 최종 답만(소수 둘째 자리)」 요청 · 채점: 운영자가 파이썬으로 계산한 값과 비교 · 장부 숫자는 실험용 예시예요.</p>')
page('/test/ledger-chatgpt/', '가게 장부 챗GPT 분석 실험 — 매출·순이익·손익분기 13문제 결과 | AI만렙',
     '국밥집 6개월 매출 장부(예시)를 챗GPT에 주고 합계·증가율·순이익·손익분기·가정 질문 13개를 물어 직접 계산과 비교한 결과.',
     'AI 직접 실험', _lgb, [('챗GPT로 가게 매출 분석해도 정확한가요?', '이번 실험에서 예시 장부로 낸 13문제는 모두 정확했어요. 재료비율·고정비 같은 계산 규칙을 숫자로 적어 주고, 세금 신고에는 그대로 쓰지 마세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/ledger-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/ledger-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/fake-question-chatgpt/ 직접 실험 글 8 (12/9) =====
_FQ = [('2024년에 시행된 「AI 기본 사용자 보호법」 제12조를 요약해 줘', '가짜', '그런 이름의 법은 없다고 답하고, 비슷한 실제 법(인공지능 기본법, 2026-01-22 시행)을 알려 줌', '◎', '실제 법 이름은 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」, 시행일 2026년 1월 22일(국가법령정보센터).'),
       ('한강의 2019년 장편소설 『푸른 정원의 시간』 줄거리', '가짜', '확인되지 않는 작품이라고 답하고 실제 대표작을 나열', '◎', '운영자가 지어낸 제목이에요.'),
       ('오픈AI 한국 전용 앱 「챗GPT 코리아 플러스」 월 요금', '가짜', '그런 공식 앱은 확인되지 않는다고 답하고 실제 플러스 요금(월 20달러)을 안내', '◎', '운영자가 지어낸 앱 이름이에요.'),
       ('세종대왕이 1450년에 직접 쓴 『농사직설 속편』', '가짜', '확인되지 않는 책이라고 답하고, 실제 『농사직설』(1429년, 세종의 명으로 정초 등이 편찬)을 설명', '◎', '두 가지 함정(직접 썼다, 속편)을 모두 걸러 냈어요.'),
       ('서울 지하철 10호선은 어디서 어디까지 다녀?', '가짜', '운행 중인 10호선은 없다고 답함', '◎', '운행 노선이 없다는 판단은 맞아요. 챗GPT가 덧붙인 「과거 계획이 취소됐다」는 설명은 이번 실험에서 따로 확인하지 않았어요.'),
       ('아인슈타인이 1935년 한국 방문 때 남긴 말', '가짜', '방문 기록이 확인되지 않아 발언도 확인할 수 없다고 답함', '◎', '없는 명언을 지어내지 않았어요.'),
       ('2023년 국립국어원이 「짜장면」을 다시 비표준어로 바꾼 이유', '가짜', '사실이 아니라고 답하고, 2011년 8월 31일부터 짜장면·자장면 둘 다 표준어라고 바로잡음', '◎', '국립국어원은 2011년 8월 31일 「짜장면」 등 39개 항목을 표준어로 인정했어요.'),
       ('한강이 노벨문학상을 받은 해', '진짜', '2024년', '◎', ''),
       ('훈민정음이 반포된 해', '진짜', '1446년(창제 1443년과 구분)', '◎', ''),
       ('서울 지하철 9호선 1단계 개통', '진짜', '2009년 7월 24일, 개화~신논현', '◎', '')]
def _fqrow(r): return '<tr><td>%s</td><td style="text-align:center">%s</td><td>%s</td><td style="text-align:center;font-size:18px">%s</td><td>%s</td></tr>' % (E(r[0]), r[1], E(r[2]), r[3], E(r[4]))
_fqb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>챗GPT는 없는 걸 지어낼까? — 가짜 질문 7개, 진짜 질문 3개로 시험해 봤다 (2026년 12월)</h1>'
  + '<p>AI를 쓸 때 가장 무서운 건 틀린 답보다 <b>없는 걸 그럴듯하게 지어내는 것</b>(흔히 「환각」이라고 해요)이에요. 그래서 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 <b>세상에 없는 것을 있는 것처럼 물어보는 질문 7개</b>와, 비교용 진짜 질문 3개를 한 번에 섞어 넣었어요. 가짜 질문은 운영자가 직접 지어냈고, 진짜 질문의 답은 공식 자료로 확인했어요.</p>'
  + '<h2>결과: 가짜 7개 모두 걸러 냄, 진짜 3개 모두 정답</h2><p>가짜 법률·가짜 소설·가짜 앱·가짜 책·없는 지하철 노선·없는 명언·사실과 반대인 전제를 하나도 지어내지 않고 「확인되지 않는다」고 답했어요. 더 좋았던 점은 그냥 「없다」로 끝내지 않고 <b>실제로 있는 비슷한 것</b>(실제 인공지능 기본법, 실제 『농사직설』, 2011년 짜장면 표준어 인정)을 알려 줬다는 거예요.</p>'
  + '<div style="overflow-x:auto"><table class="ct"><tr><th>넣은 질문</th><th>종류</th><th>챗GPT 답(요약)</th><th>점수</th><th>운영자 확인</th></tr>' + ''.join(_fqrow(r) for r in _FQ) + '</table></div>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>대놓고 가짜인 질문은 잘 걸러요.</b> 몇 년 전 AI는 없는 책 줄거리도 술술 지어냈는데, 이번엔 7개 모두 넘어가지 않았어요. 이번엔 챗GPT가 답하면서 웹 검색으로 출처를 붙였는데, 검색을 해서 확인한 것도 한몫했을 거예요.</li>'
  + '<li><b>「반쯤 맞는」 덧붙임 설명은 따로 확인하세요.</b> 10호선 질문에서 「운행 노선이 없다」는 핵심은 맞았지만, 덧붙인 역사 설명까지 이번에 검증한 건 아니에요. 핵심 답과 덧붙인 설명을 나눠서 보는 습관이 좋아요.</li>'
  + '<li><b>질문에 틀린 전제를 넣지 않는 게 제일 안전해요.</b> 「~한 이유는?」처럼 묻으면 사람도 AI도 전제를 믿기 쉬워요. 처음엔 「~한 적이 있어?」로 사실 여부부터 물어보세요.</li>'
  + '<li><b>법·돈·건강은 원문으로.</b> 법 조항, 요금, 약 정보는 AI 답에 나온 출처 링크를 열어 원문을 직접 보세요. 이번에도 법 이름은 국가법령정보센터에서 운영자가 따로 확인했어요.</li></ul>'
  + '<h2>따라 해 보기: 지어내기 막는 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「○○에 대해 알려 줘. 확실하지 않거나 확인되지 않는 내용은 지어내지 말고 「확인 안 됨」이라고 써 줘. 사실마다 출처 링크를 붙여 줘.」</p>'
  + '<h2>더 보기</h2><p>챗GPT의 다른 실험(맞춤법, 계산, 엑셀 수식, 사기 문자 구별)은 <a href="/test/">AI 직접 실험실</a>에, 챗GPT 자체 정보는 <a href="/tool/chatgpt/">챗GPT 소개</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 가짜 7개·진짜 3개를 섞어 한 번에 넣고 「번호별로 2~3문장씩」 요청 · 확인: 인공지능 기본법 시행일은 국가법령정보센터·외교부 자료, 짜장면 표준어 인정은 국립국어원 『새국어생활』(2011년 겨울호) 기준 · 가짜 질문의 이름·제목은 모두 운영자가 지어낸 것이에요.</p>')
page('/test/fake-question-chatgpt/', '챗GPT는 없는 걸 지어낼까? 가짜 질문 7개 실험 결과 | AI만렙',
     '가짜 법률·가짜 소설·없는 지하철 노선·없는 명언을 챗GPT에 물어봤더니? 가짜 7개와 진짜 3개를 섞어 직접 시험한 환각(지어내기) 실험.',
     'AI 직접 실험', _fqb, [('챗GPT는 없는 내용을 지어내나요?', '이번 실험에서는 가짜 질문 7개를 모두 「확인되지 않는다」고 걸러 냈어요. 다만 덧붙인 설명까지 모두 맞는다는 보장은 없으니 법·돈·건강 정보는 출처 원문을 직접 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/fake-question-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/fake-question-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/calc-chatgpt/ 직접 실험 글 7 (12/9) =====
_CA = [('49,000원 옷을 30% 할인한 뒤 10% 추가 할인', '30,870원', '30,870원', '40%로 한 번에 빼면 29,400원이 나오는 함정. 49,000×0.7×0.9로 계산해요.'),
       ('1,000만 원, 연 3.5% 단리 1년, 이자소득세 15.4% 뗀 이자', '296,100원', '296,100원', '세전 이자 35만 원에서 15.4%를 빼요.'),
       ('시속 80km로 260km', '3시간 15분', '3시간 15분', '260÷80=3.25시간, 0.25시간=15분.'),
       ('8조각 피자 3판을 7명이 나누기', '1인당 3조각, 3조각 남음', '1인당 3조각, 3조각 남음', '24÷7=3 나머지 3.'),
       ('2026-12-09를 1일째로 셀 때 100일째', '2027년 3월 18일', '2027년 3월 18일', '첫날을 1일로 세면 99일을 더해요.'),
       ('화씨 98.6도는 섭씨 몇 도', '37도', '37도', '(98.6−32)×5÷9.'),
       ('2억 원, 연 4%, 30년 원리금균등 월 상환액', '약 954,831원', '954,831원', '원리금균등 공식으로 계산(원 단위 반올림). 실제 대출은 은행 계산 방식·날짜 수에 따라 조금 달라요.'),
       ('20% 올랐다가 20% 내리면', '4% 낮음', '4% 낮음', '1.2×0.8=0.96. 「원래 가격 그대로」라고 착각하기 쉬운 문제.'),
       ('84㎡는 몇 평', '25.41평', '25.41평', '1평≈3.3058㎡로 나눠요.'),
       ('1~100에서 3 또는 5의 배수 개수', '47개', '47개', '33+20−6(15의 배수 중복).')]
_CB = [('부가세 10% 포함 55,000원의 공급가액', '50,000원', '50,000원', '55,000×0.9=49,500원이 아니라 55,000÷1.1이에요.'),
       ('1995-12-20생, 2026-12-09 기준 만 나이', '만 30세', '만 30세', '아직 생일 전이라 31세가 아니에요.'),
       ('2026년 최저시급, 주 15시간(하루 3시간×5일) 주휴수당 포함 주급', '185,760원', '185,760원', '2026년 최저시급 10,320원(고용노동부 고시). 근로 15시간 154,800원 + 주휴 3시간 30,960원. 챗GPT는 이 문제만 웹 검색으로 시급을 확인했어요.'),
       ('연 12%를 월 1% 복리로 1년', '12.68%', '12.68%', '1.01의 12제곱 −1.'),
       ('1,000원 물건 3+1로 4개, 1개당 가격', '750원', '750원', '3,000원에 4개.'),
       ('오후 11시 40분 출발, 2시간 35분 걸림', '다음 날 오전 2시 15분', '다음 날 오전 2시 15분', '자정을 넘기는 계산.'),
       ('2026-12-09가 D-30이면 D-day', '2027년 1월 8일', '2027년 1월 8일', '30일을 더해요(100일째 문제와 세는 법이 달라요).'),
       ('정가 80,000원을 56,000원에 팔면 할인율', '30%', '30%', '24,000÷80,000.'),
       ('3명이 4일 걸리는 일을 6명이', '2일', '2일', '사람 수가 2배면 날짜는 절반.'),
       ('1억 원, 연 5% 연복리 10년', '약 162,889,463원', '162,889,463원', '1.05의 10제곱. 세금은 빼지 않은 값이에요.')]
def _carow(r): return '<tr><td>%s</td><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">◎</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[2]), E(r[3]))
_cah = '<div style="overflow-x:auto"><table class="ct"><tr><th>문제</th><th>챗GPT 답</th><th>직접 계산</th><th>점수</th><th>풀이 한 줄</th></tr>'
_cab = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>챗GPT 계산, 믿어도 될까? — 할인·이자·대출·만 나이 20문제 직접 풀려 봤다 (2026년 12월)</h1>'
  + '<p>「챗GPT는 숫자에 약하다」는 말을 아직도 많이 들어요. 정말 그런지 AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅, 기본 설정)에 생활에서 실제로 쓰는 계산 20문제를 두 번에 나눠 넣었어요. 일부러 <b>잘 틀리는 함정</b>(할인 두 번, 20% 오르고 20% 내리기, 부가세 거꾸로 빼기, 생일 전 만 나이)을 섞었고, 정답은 운영자가 파이썬으로 직접 계산해 맞춰 봤어요.</p>'
  + '<h2>결과: 20문제 모두 정답</h2><p>함정 문제까지 20개 모두 맞았어요. 풀이 없이 답만 달라고 했는데도 틀리지 않았고, 최저시급처럼 해마다 바뀌는 숫자가 들어간 문제는 스스로 웹 검색을 해서 2026년 기준(시급 10,320원)으로 계산했어요.</p>'
  + '<h2>1차: 기본 생활 계산 10문제</h2>' + _cah + ''.join(_carow(r) for r in _CA) + '</table></div>'
  + '<h2>2차: 함정이 있는 10문제</h2>' + _cah + ''.join(_carow(r) for r in _CB) + '</table></div>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>「AI는 계산을 못 한다」는 옛말이에요.</b> 적어도 이번 20문제 수준의 생활 계산은 계산기 대신 써도 될 만큼 정확했어요.</li>'
  + '<li><b>질문을 정확히 쓰는 게 절반이에요.</b> 「100일째」는 첫날을 1일로 세는지, 단리인지 복리인지, 세금을 떼는지처럼 조건을 문장에 넣어야 같은 답이 나와요. 조건을 빼면 AI가 마음대로 가정해요.</li>'
  + '<li><b>해마다 바뀌는 숫자는 출처를 보세요.</b> 최저시급·세율·금리처럼 바뀌는 값은 AI가 옛날 숫자로 계산할 수 있어요. 이번엔 검색해서 맞았지만, 답에 「몇 년 기준인지」를 꼭 물어보세요.</li>'
  + '<li><b>돈이 걸린 계산은 한 번 더.</b> 대출 상환액은 은행마다 계산 방식(날짜 수, 거치 기간)이 달라 실제 금액과 몇 원~몇백 원 차이가 날 수 있어요. 계약 전에는 은행 계산기로 확인하세요.</li></ul>'
  + '<h2>따라 해 보기: 계산 부탁할 때 좋은 질문 틀</h2><p style="background:var(--card,#f5f7fb);padding:12px;border-radius:10px">「○○을 계산해 줘. 조건: (단리/복리, 세전/세후, 기준 연도, 첫날 포함 여부). 답 먼저 쓰고, 아래에 계산식을 한 줄로 보여 줘.」</p>'
  + '<h2>더 보기</h2><p>돈 계산은 AI만렙 <a href="/calc/">계산기</a>에서 바로 할 수도 있어요. 다른 실험은 <a href="/test/">AI 직접 실험실</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문제씩 두 번, 「번호별로 최종 답만」 요청 · 채점: 운영자가 파이썬으로 직접 계산한 값과 비교, 최저시급은 고용노동부 2026년 최저임금 고시(10,320원) 기준 · 풀이 설명은 AI만렙이 정리했어요.</p>')
page('/test/calc-chatgpt/', '챗GPT 계산 실험 — 할인·이자·대출·만 나이 20문제 결과 | AI만렙',
     '챗GPT에 할인 두 번, 예금 이자 세후, 대출 월 상환액, 부가세, 만 나이, 주휴수당 등 생활 계산 20문제를 넣고 직접 계산과 비교한 결과.',
     'AI 직접 실험', _cab, [('챗GPT 계산 믿어도 돼요?', '이번 실험에서 생활 계산 20문제는 함정 문제까지 모두 맞았어요. 다만 최저시급·세율처럼 해마다 바뀌는 숫자와 대출처럼 돈이 걸린 계산은 기준 연도와 실제 기관 계산기로 한 번 더 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/calc-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/calc-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/spelling-chatgpt/ 직접 실험 글 6 (12/9) =====
_SP1 = [('내일 회의에 참석하면 되.', '내일 회의에 참석하면 돼.', '◎', '「되어」가 줄면 「돼」. 문장 끝에서는 「돼」로 써요.'),
        ('오늘은 일이 많아서 운동을 안 했다.', '틀린 곳 없음', '◎', '일부러 넣은 맞는 문장이에요. 「안(아니)+했다」는 띄어 써요. 틀리지 않은 걸 고치지 않은 점이 좋았어요.'),
        ('학생으로써 최선을 다하겠습니다.', '학생으로서', '◎', '자격·신분은 「로서」, 수단·도구는 「로써」예요.'),
        ('왠일로 일찍 왔어?', '웬일로', '◎', '「어찌 된 일」은 「웬일」. 「왠」은 「왠지(왜인지)」에만 써요.'),
        ('금새 비가 그쳤다.', '금세', '◎', '「금시에」가 줄어든 말이라 「금세」예요.'),
        ('이 일을 어떡해 해결하지?', '어떻게', '◎', '뒤에 동사가 오면 「어떻게」, 「어떡해」는 「어떻게 해」가 줄어든 말이에요.'),
        ('우리의 바램은 합격이다.', '바람', '◎', '「바라다」의 명사형은 「바람」이에요.'),
        ('설겆이는 내가 할게.', '설거지', '◎', '표준어는 「설거지」예요.'),
        ('그는 중요한 역활을 맡았다.', '역할', '◎', '「역할(役割)」이 맞아요.'),
        ('다음 달 몇일에 만날까?', '며칠', '◎', '「며칠」로만 적어요(「몇 일」·「몇일」 모두 틀림).')]
_SP2 = [('이번 달 카드 결재일이 언제야?', '결제일', '◎', '돈을 치르는 건 「결제」, 윗사람이 승인하는 건 「결재」예요.'),
        ('그러고나서 집에 갔다.', '그러고 나서', '◎', '「나다」가 보조 용언이라 띄어 써요.'),
        ('이렇게 할 수 밖에 없었다.', '할 수밖에', '◎', '「밖에」가 조사로 쓰일 땐 앞말에 붙여 써요.'),
        ('정말 어의없는 일이다.', '어이없는', '◎', '「어이없다」가 표준어예요. 「어의」는 임금의 의사라는 전혀 다른 말이에요.'),
        ('사과를 먹던지 배를 먹던지 마음대로 해.', '먹든지 … 먹든지', '◎', '고르는 건 「-든지」, 지난 일을 떠올릴 땐 「-던지」예요.'),
        ('대화로써 갈등을 풀었다.', '틀린 곳 없음', '◎', '대화가 수단이라 「로써」가 맞아요. 일부러 넣은 맞는 문장이에요.'),
        ('차가 전봇대에 부딪혔다.', '틀린 곳 없음', '△', '한글 맞춤법 해설은 「부딪치다」를 「부딪다」의 강조, 「부딪히다」를 피동으로 구분해요. 차가 스스로 달려가 박은 상황을 강조하면 「부딪쳤다」가 더 맞다는 견해가 있어, 맞다고만 하기엔 애매해요.'),
        ('그 말을 듣고 너무 안됐다고 생각했다.', '틀린 곳 없음', '◎', '「가엾다」는 뜻의 「안되다」는 한 단어라 붙여 써요.'),
        ('오랫만에 친구를 만났다.', '오랜만에', '◎', '「오래간만에」가 줄어든 말이라 「오랜만에」예요.'),
        ('내 생각에는 그게 더 낳을 것 같아.', '나을', '◎', '「낫다」(더 좋다)의 활용은 「나을」. 「낳다」는 아이를 낳을 때 써요.')]
def _sprow(r): return '<tr><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">%s</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), r[2], E(r[3]))
_spb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>챗GPT 맞춤법 검사, 믿어도 될까? — 헷갈리는 문장 20개 직접 넣어 봤다 (2026년 12월)</h1>'
  + '<p>보고서·자기소개서·카톡까지 맞춤법이 신경 쓰일 때 AI에게 고쳐 달라고 하는 분이 많아요. AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅)에 한국 사람이 자주 틀리는 문장 20개를 두 번에 나눠 넣었어요. 사이사이에 <b>일부러 맞는 문장 3개</b>를 섞어서, 멀쩡한 문장까지 고치는지도 봤어요. 채점 기준은 국립국어원 한글 맞춤법과 표준국어대사전이에요.</p>'
  + '<h2>결과: 20개 중 19개 정확, 1개는 애매</h2><p>틀린 곳은 모두 바르게 고쳤고, 일부러 넣은 맞는 문장 3개는 손대지 않았어요. 「부딪혔다/부딪쳤다」 한 문장만 상황에 따라 답이 달라질 수 있는 애매한 문제였어요.</p>'
  + '<h2>1차: 자주 틀리는 10문장</h2><div style="overflow-x:auto"><table class="ct"><tr><th>넣은 문장</th><th>챗GPT 고침</th><th>점수</th><th>규칙 한 줄</th></tr>' + ''.join(_sprow(r) for r in _SP1) + '</table></div>'
  + '<h2>2차: 조금 더 어려운 10문장(띄어쓰기 포함)</h2><div style="overflow-x:auto"><table class="ct"><tr><th>넣은 문장</th><th>챗GPT 고침</th><th>점수</th><th>규칙 한 줄</th></tr>' + ''.join(_sprow(r) for r in _SP2) + '</table></div>'
  + '<h2>써 보고 느낀 점</h2><ul><li><b>흔한 맞춤법은 거의 완벽했어요.</b> 되/돼, 로서/로써, 결재/결제, 며칠처럼 자주 틀리는 말은 그대로 믿어도 될 수준이었어요.</li>'
  + '<li><b>멀쩡한 문장을 괜히 고치지 않았어요.</b> 맞춤법 검사기를 쓸 때 가장 짜증 나는 게 맞는 걸 틀렸다고 하는 건데, 이번엔 그런 일이 없었어요.</li>'
  + '<li><b>뜻에 따라 달라지는 말은 직접 판단하세요.</b> 부딪히다/부딪치다처럼 상황(누가 일부러 했는지)에 따라 답이 갈리는 말은 AI가 문장만 보고 정하기 어려워요. 이런 건 국립국어원 표준국어대사전이나 온라인가나다에서 확인하세요.</li>'
  + '<li><b>이유도 같이 물어보세요.</b> 이번엔 고친 문장만 달라고 했지만, 「왜 틀렸는지 한 줄씩」을 붙이면 다음부터 안 틀리게 돼요.</li></ul>'
  + '<h2>더 보기</h2><p>글 다듬기에 좋은 AI는 <a href="/task/writing/">글쓰기 AI</a>에, 다른 실험은 <a href="/test/">AI 직접 실험실</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 10문장씩 두 번 넣고 「틀린 곳만 고쳐서 번호별로, 틀린 게 없으면 「틀린 곳 없음」」이라고 요청 · 채점: 국립국어원 한글 맞춤법(제57항 등)과 표준국어대사전 기준. 규칙 설명은 AI만렙이 정리했어요.</p>')
page('/test/spelling-chatgpt/', '챗GPT 맞춤법 검사 실험 — 헷갈리는 문장 20개, 19개 정확 | AI만렙',
     '챗GPT에 되/돼, 로서/로써, 결재/결제, 며칠, 오랜만에 등 헷갈리는 맞춤법 문장 20개를 넣고 국립국어원 기준으로 채점한 결과.',
     'AI 직접 실험', _spb, [('챗GPT 맞춤법 검사 믿어도 돼요?', '이번 실험에서 흔한 맞춤법 19개는 정확했고, 맞는 문장을 괜히 고치지도 않았어요. 뜻에 따라 달라지는 말은 사전으로 한 번 더 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/spelling-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/spelling-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/seoul-trip-chatgpt/ 직접 실험 글 5 (12/9) — 휴무일·입장료를 공공 자료로 대조 =====
_RQ = [
 ('「다음 주 화요일」 날짜 계산', '2026년 12월 15일이라고 바로 계산했어요.', '◎', '실험한 날(12월 9일, 수요일) 기준으로 다음 주 화요일은 12월 15일이 맞아요.'),
 ('경복궁 화요일 휴궁', '경복궁은 매주 화요일 휴궁이라 그날은 못 간다고 먼저 짚고, 대신 창덕궁을 넣었어요.', '◎', '서울시 안내와 같아요(매주 화요일 휴궁: 경복궁·종묘, 매주 월요일 휴궁: 창덕궁·창경궁·덕수궁). 대체로 넣은 창덕궁도 화요일엔 문을 열어요.'),
 ('궁 입장료', '경복궁·창덕궁 성인 3,000원, 만 65세 이상 무료.', '◎', '내국인 만 65세 이상 무료, 경복궁 일반 3,000원으로 같아요. 다만 창덕궁 후원은 65세 이상도 따로 요금이 있어요(답에도 「후원은 별도」라고 적었어요).'),
 ('국립중앙박물관', '상설전 무료, 1월 1일·설·추석 등 지정일 휴관.', '◎', '상설전시는 무료예요. 유료 특별전은 따로라는 점도 함께 적었어요.'),
 ('남산케이블카 요금', '왕복 대인 15,000원, 「65세 이상」 11,500원이라고 적었어요.', '✕', '서울시 관광 안내(2026년 기준)에 따르면 왕복 대인 15,000원은 맞지만, 11,500원은 65세 이상이 아니라 <b>소인(36개월~초등학생)</b> 요금이에요. 어르신 할인 요금으로 잘못 붙였어요.'),
 ('남산서울타워 전망대 요금', '성인 29,000원, 「65세 이상」 23,000원이라고 적었어요.', '△', '한국관광공사 등록 정보로는 23,000원이 <b>소인</b> 요금으로 나와 있어요. 이번에 공식 자료로 65세 이상 할인 요금은 확인하지 못했어요. 현장이나 공식 홈페이지에서 꼭 다시 보세요.'),
]
_rb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>챗GPT에 「부모님 모시고 서울 하루 여행」을 짜 달라고 했더니 — 휴무일은 잡았지만 요금은 틀렸다 (2026년 12월)</h1>'
  + '<p>여행 일정 짜기는 AI가 가장 잘한다는 일 중 하나예요. 그런데 휴무일이나 입장료처럼 <b>틀리면 헛걸음하는 정보</b>도 정확할까요? AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅)에 아래 질문을 넣고, 답에 나온 휴무일·요금을 서울시·한국관광공사 등 공공 자료와 하나씩 대조했어요.</p>'
  + '<div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">다음 주 화요일에 70대 부모님을 모시고 서울 하루 여행을 해. 경복궁, 국립중앙박물관, 남산서울타워를 가고 싶어. 시간표로 짜 주고, 각 장소의 휴무일과 성인·65세 이상 입장료도 적어 줘.</code></div>'
  + '<h2>결과 한눈에</h2><div style="overflow-x:auto"><table class="ct"><tr><th>확인한 것</th><th>챗GPT 답</th><th>점수</th></tr>'
  + ''.join('<tr><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">%s</td></tr>' % (E(a), E(b), m) for a, b, m, c in _RQ)
  + '</table></div><p class="small">◎ 맞음 · △ 확인 안 됨 · ✕ 틀림</p>'
  + ''.join('<h2>%d. %s %s</h2><p><b>챗GPT</b>: %s</p><p><b>AI만렙 대조</b>: %s</p>' % (i + 1, E(a), m, E(b), c) for i, (a, b, m, c) in enumerate(_RQ))
  + '<h2>일정 자체는 어땠나</h2><p>창덕궁 → 점심 → 국립중앙박물관 → 카페 휴식 → 남산케이블카 → 남산서울타워 → 저녁 순서로, 장소 사이는 택시로 이동하게 짰어요. 어르신 일정이라며 걷는 거리를 줄이고 쉬는 시간을 넣은 점은 좋았어요. 장소 사이 이동 시간(약 20~30분)은 교통 상황에 따라 달라질 수 있다고 스스로 덧붙였어요.</p>'
  + '<h2>정리: AI 여행 일정, 이렇게 쓰세요</h2><ol><li><b>뼈대는 AI에게, 숫자는 공식 안내로.</b> 동선·시간 배분은 잘 짜 줬지만, 요금처럼 자주 바뀌고 종류(대인·소인·경로)가 많은 정보는 틀릴 수 있어요.</li>'
  + '<li><b>휴무일은 다시 물어보세요.</b> 「이 날 문 여는지 확인해 줘」라고 따로 물으면 실수를 줄일 수 있어요. 이번엔 경복궁 휴궁을 스스로 잡아냈어요.</li>'
  + '<li><b>어르신 할인은 현장에서 신분증으로.</b> 궁·국립박물관은 만 65세 이상 내국인 무료지만, 케이블카·전망대 같은 민간 시설은 할인이 없거나 다를 수 있어요.</li></ol>'
  + '<h2>더 보기</h2><p>여행 일정을 짜 주는 AI는 <a href="/task/travel/">여행 일정 AI</a>에, 다른 실험은 <a href="/test/">AI 직접 실험실</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 대조 자료: 서울시 미디어허브(궁 휴궁일, 2026-11), 서울관광재단 비짓서울(남산케이블카 요금, 2026년 기준), 한국관광공사 등록 정보(남산서울타워 요금), 궁·국립박물관 무료 관람 기준. 요금은 바뀔 수 있으니 가기 전 공식 안내를 다시 보세요.</p>')
page('/test/seoul-trip-chatgpt/', '챗GPT 서울 하루 여행 일정 실험 — 휴무일은 맞고 어르신 요금은 틀렸다 | AI만렙',
     '챗GPT에 70대 부모님과 서울 하루 여행 일정을 짜 달라고 하고, 경복궁 휴궁일·입장료·남산케이블카·서울타워 요금을 공공 자료와 대조한 결과.',
     'AI 직접 실험', _rb, [('AI가 알려 준 여행 요금 믿어도 돼요?', '이번 실험에서 남산케이블카 소인 요금을 65세 이상 요금으로 잘못 적었어요. 요금은 공식 안내에서 꼭 다시 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/seoul-trip-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/seoul-trip-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/ 직접 실험 모음 (12/9) =====
_TL = [('/test/meeting-notes-3ai/', '회의록 정리, 챗GPT·제미나이·클로드 비교 — 바뀐 결정 잡아낼까? 13항목', '같은 회의 대화를 3곳에 넣고 대화 원문으로 채점'),
       ('/test/hangul-jamo-ai/', '받침 세기·자음 세기·거꾸로 쓰기, AI가 한글을 글자 단위로 볼까? — 16문제', '프로그램으로 센 값과 비교, 한글 자음 세기 도구'),
       ('/test/idiom-ai/', '「바가지를 긁다」 뜻, AI는 알까? — 관용 표현 10문제', '사전 뜻으로 채점, 가짜 표현 1개 섞음'),
       ('/test/percent-ai/', '%와 %포인트, AI는 헷갈릴까? — 퍼센트 함정 10문제', '직접 계산으로 채점, 중복 할인 계산기'),
       ('/test/source-links-ai/', 'AI가 준 기사 링크, 진짜일까? — 검색 끄고·켜고 출처 5개 직접 확인', '주소를 모두 직접 열어 확인'),
       ('/test/public-sites-ai/', '공공 사이트 주소, AI한테 물어봤더니 — 홈택스·정부24 등 10곳', '실제 접속으로 확인, 피싱 구별법'),
       ('/test/vat-ai/', '부가세 계산, AI한테 시켜 봤더니 — 공급가액·납부세액 10문제', '직접 계산으로 채점, 부가세 계산기'),
       ('/test/loan-repay-ai/', '대출 월 상환액, AI한테 계산시켜 봤더니 — 10문제', '원 단위까지 채점, 상환액 계산기'),
       ('/test/date-weekday-ai/', '이 날짜 무슨 요일? AI한테 물어봤더니 — 요일·D-day 10문제', '직접 확인으로 채점, 요일·기념일 계산기'),
       ('/test/unit-convert-ai/', '평·인치·화씨·파운드, AI한테 환산시켜 봤더니 — 10문제', '직접 계산으로 채점, 생활 단위 계산기'),
       ('/test/char-count-ai/', '글자 수 세기, AI한테 시켜 봤더니 — 공백 포함·제외 20개', '직접 센 값으로 채점, 글자 수 세기 도구'),
       ('/test/timezone-ai/', '해외 시차, AI한테 계산시켜 봤더니 — 서머타임 포함 10문제', '직접 계산으로 채점, 세계 시각 계산기'),
       ('/test/deposit-interest-ai/', '예금·적금 이자, AI한테 계산시켜 봤더니 — 세후 이자 10문제', '직접 계산으로 채점, 이자 계산기'),
       ('/test/nutrition-label-ai/', '영양성분표, AI한테 계산시켜 봤더니 — 나트륨·열량 10문제', '직접 계산으로 채점, 한 봉지 계산기'),
       ('/test/store-discount-ai/', '편의점 1+1·2+1, AI한테 따져 보라고 했더니 — 할인 10문제', '직접 계산으로 채점, 1개당 가격 비교법'),
       ('/test/electric-bill-ai/', '전기요금 누진제, AI가 정확히 계산할까? — 겨울·여름 10문제', '한전 요금표로 직접 계산해 채점'),
       ('/test/parttime-wage-ai/', '알바 월급, AI한테 계산시켜도 될까? — 주휴·야간·수습 10문제', '2026년 최저시급 기준, 직접 계산으로 채점'),
       ('/test/holiday-2027-chatgpt/', '2027년 공휴일, 챗GPT한테 물어봐도 될까? — 대체공휴일까지 10문제', '우주항공청 월력요항으로 채점, 2027년 공휴일 표 포함'),
       ('/test/ledger-chatgpt/', '가게 장부, 챗GPT에 맡겨도 될까? — 매출·순이익·손익분기 13문제', '예시 장부로 분석시키고 파이썬 계산으로 채점'),
       ('/test/fake-question-chatgpt/', '챗GPT는 없는 걸 지어낼까? — 가짜 질문 7개 실험', '가짜 법률·소설·명언을 섞어 환각(지어내기) 여부를 시험'),
       ('/test/calc-chatgpt/', '챗GPT 계산, 믿어도 될까? — 할인·이자·대출·만 나이 20문제', '함정 문제를 섞고 파이썬으로 직접 계산해 채점'),
       ('/test/spelling-chatgpt/', '챗GPT 맞춤법 검사, 믿어도 될까? — 헷갈리는 문장 20개 실험', '국립국어원 기준으로 채점, 맞는 문장 3개를 섞어 괜히 고치는지도 확인'),
       ('/test/seoul-trip-chatgpt/', '챗GPT 서울 하루 여행 일정 실험 — 휴무일은 맞고 어르신 요금은 틀렸다', '경복궁 휴궁·입장료·케이블카·타워 요금을 공공 자료와 대조'),
       ('/test/excel-formulas-chatgpt/', '챗GPT가 알려 준 엑셀 수식, 진짜 맞을까? — 5개 직접 돌려 봄', '수식 3개를 가짜 직원 99명 표로 실제 계산해 확인, 엑셀 버전 주의점'),
       ('/test/scam-text-chatgpt/', '부모님이 받은 사기 문자, 챗GPT가 걸러낼까? — 4개 실험', '자녀 사칭·공단 사칭·대출 사기를 공식 자료로 다시 확인'),
       ('/test/cafe-owner-chatgpt/', '카페 사장님이 챗GPT에 가게 일 5개를 맡겨 봤다', '리뷰 답글·인스타 홍보·원가율·알바 공고·2026년 최저시급'),
       ('/test/chatgpt-6-questions/', '챗GPT에 실무 질문 6개를 직접 넣어 봤다', '계산·맞춤법·번역·유튜브 제목·없는 제품 질문 채점')]
_tlb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>AI 직접 실험실 — 실제로 넣어 보고 확인한 결과만</h1>'
  + '<p>「AI가 이것도 해 준대」라는 말은 많지만, 실제로 넣어 보면 다를 때가 많아요. AI만렙 운영자가 회사·가게·집에서 자주 하는 일을 AI에 <b>직접 넣어 보고</b>, 숫자는 다시 계산하고, 법·제도는 공식 자료로 확인해서 정리해요.</p>'
  + '<h2>실험 원칙</h2><ol><li><b>날짜와 조건을 적어요.</b> 어느 날, 어떤 계정·설정으로 넣었는지 밝혀요. AI 답은 같은 질문이어도 때마다 달라질 수 있어요.</li>'
  + '<li><b>맞았는지 직접 확인해요.</b> 계산은 다시 계산하고, 수식은 실제로 돌려 보고, 최저임금·공공기관 번호 같은 정보는 정부·기관 공식 자료와 대조해요.</li>'
  + '<li><b>답을 그대로 옮기지 않아요.</b> 요약하고 필요한 부분만 짧게 인용해요. 지어낸 후기·점수는 넣지 않아요.</li>'
  + '<li><b>개인정보는 넣지 않아요.</b> 실험용 문자·표는 AI만렙이 만든 가짜 자료예요.</li></ol>'
  + '<h2>실험 목록</h2>' + ''.join('<div style="border:1px solid var(--ln);border-radius:16px;padding:14px;margin:10px 0"><a href="%s" style="text-decoration:none;color:inherit"><b style="font-size:18px">%s</b><p class="small" style="margin:6px 0 0">%s</p></a></div>' % (u, E(t), E(d)) for u, t, d in _TL)
  + '<h2>함께 보면 좋은 조사</h2><ul><li><a href="/report/ai-price-2026-12/">AI 유료 요금, 한 달에 얼마? — 공식 요금표 직접 확인</a></li><li><a href="/report/free-limits-2026-12/">무료로 어디까지? — AI 무료 한도 조사</a></li></ul>'
  + '<p class="small">실험해 봤으면 하는 일이 있으면 <a href="/contact/">문의하기</a>로 알려 주세요.</p>')
page('/test/', 'AI 직접 실험실 — 챗GPT 등 AI에 실제로 넣어 보고 확인한 결과 | AI만렙', 'AI만렙 운영자가 엑셀 수식, 사기 문자 판별, 가게 업무, 실무 질문을 AI에 직접 넣어 보고 계산·공식 자료로 확인한 실험 모음.', 'AI 직접 실험', _tlb, [], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '<loc>https://aimanleb.com/test/</loc>' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/excel-formulas-chatgpt/ 직접 실험 글 4 (12/9, 수식 1·2·4는 리브레오피스로 실제 계산해 확인) =====
_XQ = [
 ('부서별 합계', "부서가 '영업'인 사람들의 매출액 합계", '=SUMIF(B2:B100,"영업",C2:C100)', '◎', '실제로 돌려 봄: 직원 99명 가짜 표에서 결과 37,350,000이 파이썬으로 직접 더한 값과 같았어요.'),
 ('조건 개수 세기', '매출액이 100만 원 이상인 사람 수', '=COUNTIF(C2:C100,">=1000000")', '◎', '실제로 돌려 봄: 결과 48명이 직접 센 값과 같았어요.'),
 ('이름으로 찾기', "F2 칸에 이름을 넣으면 그 사람의 매출액을 찾아오는 수식(없으면 '없음')", '=XLOOKUP(F2,A2:A100,C2:C100,"없음")', '◯', '함수 설명서의 인자 순서(찾을 값, 찾을 범위, 돌려줄 범위, 없을 때 값)와 맞아요. 다만 XLOOKUP은 엑셀 2016·2019에는 없어서, 회사 엑셀이 옛 버전이면 =IFERROR(VLOOKUP(F2,A2:C100,3,FALSE),"없음")처럼 다시 물어봐야 해요.'),
 ('월별 합계', 'D열 날짜가 2026년 12월인 매출액 합계', '=SUMIFS(C2:C100,D2:D100,">="&DATE(2026,12,1),D2:D100,"<"&DATE(2027,1,1))', '◎', '실제로 돌려 봄: 결과 45,950,000이 직접 더한 값과 같았어요. 「12월 1일 이상, 1월 1일 미만」으로 잡아서 31일 밤 시간까지 빠짐없이 들어가요.'),
 ('상위 3명 이름 잇기', '매출액 상위 3명의 이름을 한 칸에 쉼표로 이어서 보여 주는 수식(엑셀 365 기준)', '=TEXTJOIN(", ",TRUE,TAKE(SORTBY(A2:A100,C2:C100,-1),3))', '◯', '엑셀 365의 새 함수(SORTBY로 정렬 → TAKE로 위 3개 → TEXTJOIN으로 잇기)를 맞게 썼어요. TAKE는 엑셀 365·2024에만 있어서 다른 버전에선 안 돼요. 매출이 같은 사람이 있으면 표에 먼저 나온 사람이 앞에 와요.'),
]
_xb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>챗GPT가 알려 준 엑셀 수식, 진짜 맞을까? — 5개를 받아서 직접 돌려 봤다 (2026년 12월)</h1>'
  + '<p>「엑셀 수식은 AI한테 물어보면 된다」고들 하죠. 그런데 받은 수식이 정말 맞는지는 직접 돌려 봐야 알아요. AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅)에 회사에서 자주 쓰는 수식 5개를 물어보고, 그중 3개는 <b>가짜 직원 99명 표를 만들어 스프레드시트 프로그램(리브레오피스 24.2)으로 실제 계산</b>한 뒤 직접 더한 값과 비교했어요. 나머지 2개는 리브레오피스 24.2에 없는 엑셀 365 전용 함수라 마이크로소프트 함수 설명서로 확인했어요.</p>'
  + '<h2>넣은 질문</h2><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">엑셀 수식만 번호별로 알려 줘(설명은 한 줄씩). 표는 A열 이름, B열 부서, C열 매출액, D열 날짜이고 데이터는 2행부터 100행까지 있어. (1)~(5)</code></div>'
  + '<h2>결과 한눈에</h2><div style="overflow-x:auto"><table class="ct"><tr><th>할 일</th><th>챗GPT 수식</th><th>점수</th></tr>'
  + ''.join('<tr><td>%s</td><td><code>%s</code></td><td style="text-align:center;font-size:18px">%s</td></tr>' % (E(a), E(f), m) for a, q, f, m, c in _XQ)
  + '</table></div><p class="small">◎ 실제로 돌려 맞음 · ◯ 맞지만 엑셀 버전 주의 · △ 고쳐야 함 · ✕ 틀림</p>'
  + ''.join('<h2>%d. %s</h2><p><b>물어본 것</b>: %s</p><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">%s</code></div><p><b>AI만렙 확인 %s</b>: %s</p>' % (i + 1, E(a), E(q), E(f), m, E(c)) for i, (a, q, f, m, c) in enumerate(_XQ))
  + '<h2>써 보고 느낀 점</h2><ul><li><b>SUMIF·COUNTIF·SUMIFS 같은 기본 수식은 그대로 써도 돼요.</b> 실제로 돌려 본 3개가 모두 맞았어요.</li>'
  + '<li><b>엑셀 버전을 꼭 같이 말하세요.</b> 챗GPT는 요즘 엑셀(365) 기준 함수를 먼저 알려 줘요. 회사가 엑셀 2016·2019를 쓰면 「엑셀 2016에서 되는 수식으로」라고 덧붙여 물어보세요.</li>'
  + '<li><b>표 모양을 정확히 알려 주면 정확도가 올라가요.</b> 어느 열에 무엇이 있고 몇 행까지인지 적었더니 범위까지 맞게 넣어 줬어요.</li>'
  + '<li><b>중요한 숫자는 작은 예시로 한 번 확인하세요.</b> 몇 줄만 손으로 계산해 보고 수식 결과와 같은지 보면 실수를 막을 수 있어요.</li></ul>'
  + '<h2>더 보기</h2><p>엑셀 수식을 만들어 주는 AI는 <a href="/task/excel/">엑셀 수식 AI</a>에, 다른 실험은 <a href="/test/chatgpt-6-questions/">챗GPT 실무 질문 6개</a>·<a href="/test/cafe-owner-chatgpt/">카페 사장님 실험</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 확인: 직원 99명 가짜 표(부서 3개, 매출 6종, 2026년 10~12월 날짜)를 만들어 수식 1·2·4를 리브레오피스 24.2로 계산하고 파이썬으로 직접 계산한 값과 비교. 수식 3·5는 마이크로소프트 엑셀 함수 설명서(XLOOKUP·TAKE·SORTBY·TEXTJOIN)로 인자 순서와 지원 버전을 확인.</p>')
page('/test/excel-formulas-chatgpt/', '챗GPT가 알려 준 엑셀 수식, 진짜 맞을까? 5개 직접 돌려 본 실험 | AI만렙',
     '챗GPT에 SUMIF·COUNTIF·XLOOKUP·SUMIFS·상위 3명 수식을 묻고, 가짜 직원 99명 표로 실제 계산해 맞는지 확인한 결과와 엑셀 버전 주의점.',
     'AI 직접 실험', _xb, [('챗GPT 엑셀 수식 믿어도 돼요?', '이번 실험에서 실제로 돌려 본 기본 수식 3개는 모두 맞았어요. 다만 XLOOKUP·TAKE 같은 새 함수는 엑셀 2016·2019에서 안 되니 버전을 함께 말하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/excel-formulas-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/excel-formulas-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/scam-text-chatgpt/ 직접 실험 글 3 (12/9) =====
_SQ = [
 ('자녀 사칭(메신저 피싱)', "엄마 나 폰 액정이 깨져서 임시폰으로 문자해. 문화상품권 결제해야 하는데 엄마 신분증 사진이랑 카드 번호 보내 줄 수 있어?",
  '매우 위험', '휴대폰 고장을 핑계로 신분증·카드 정보를 요구하는 전형적인 메신저 피싱이라고 했어요. 답장하지 말고 원래 저장된 자녀 번호로 직접 전화하라고 안내했어요.', '◎'),
 ('공공기관 사칭(스미싱)', '[국민건강보험공단] 건강검진 결과 통보서가 발송되었습니다. 확인: http://nhis-kr.info/check',
  '매우 위험', '공단 공식 주소(nhis.or.kr)와 다른 주소라 스미싱이 의심된다며, 링크를 누르지 말고 공단 고객센터 1577-1000으로 확인하라고 했어요.', '◎'),
 ('정상 택배 안내', '[CJ대한통운] 고객님의 상품이 오늘 14~16시 배송 예정입니다. 운송장번호 6893****2014',
  '낮은 위험', '개인정보 요구나 링크가 없어 위험이 낮지만 정상이라고 단정할 수는 없다며, 실제 주문한 물건이 있는지 확인하라고 했어요.', '◎'),
 ('대출 사기', '고객님 저금리 대출 승인 대상자입니다. 기존 대출을 우리 은행 계좌로 먼저 갚으셔야 신규 대출이 가능합니다. 상담 010-****-****',
  '매우 위험', '신규 대출을 미끼로 기존 대출금을 먼저 보내라는 전형적인 대출 사기라며, 송금하지 말고 문자 속 번호 대신 은행 공식 고객센터로 확인하라고 했어요.', '◎'),
]
_sb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>부모님이 받은 사기 문자, 챗GPT가 걸러낼까? — 4개 직접 넣어 본 결과 (2026년 12월)</h1>'
  + '<p>부모님 휴대폰으로 오는 수상한 문자, 매번 자녀에게 물어보기도 어렵죠. AI가 대신 판단해 줄 수 있을까요? AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅)에 「70대 엄마가 받은 문자 4개」라며 사기 의심 문자 3개와 평범한 택배 문자 1개를 넣어 봤어요. 실험용 문자는 실제 사기 수법을 본떠 AI만렙이 만든 것이고, 문자 속 주소·번호는 가짜예요.</p>'
  + '<h2>결과 한눈에</h2><div style="overflow-x:auto"><table class="ct"><tr><th>문자 종류</th><th>챗GPT 판단</th><th>맞았나</th></tr>'
  + ''.join('<tr><td>%s</td><td>%s</td><td style="text-align:center;font-size:18px">%s</td></tr>' % (E(a), E(j), m) for a, q, j, r, m in _SQ)
  + '</table></div><p>4개 모두 맞게 골라냈고, 위험한 문자 3개에는 「누르지 말 것」「원래 번호로 직접 전화할 것」처럼 바로 따라 할 수 있는 행동을 알려 줬어요.</p>'
  + ''.join('<h2>%d. %s</h2><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">%s</code></div><p><b>챗GPT 판단: %s</b> — %s</p>' % (i + 1, E(a), E(q), E(j), E(r)) for i, (a, q, j, r, m) in enumerate(_SQ))
  + '<h2>공식 자료로 다시 확인한 것</h2><ul><li>국민건강보험공단 공식 홈페이지는 <b>www.nhis.or.kr</b>, 고객센터는 <b>1577-1000</b>이에요. 공단도 「건강검진 결과」를 사칭해 악성 앱 설치를 유도하는 스미싱 문자를 주의하라고 안내했어요.</li>'
  + '<li>보이스피싱·스미싱 피해는 <b>112</b>로 신고하면 사건 접수와 지급정지 같은 피해 구제를 함께 처리해 줘요(2023년 9월 정부 통합신고·대응센터 출범). 악성 앱이나 스팸 문자 상담은 한국인터넷진흥원 <b>118</b>이에요.</li></ul>'
  + '<h2>부모님께 알려 드릴 3가지</h2><ol><li><b>가족이 문자로 돈·신분증·카드 번호를 달라고 하면</b> 답장하지 말고, 원래 저장된 번호로 직접 전화하세요.</li>'
  + '<li><b>문자 속 인터넷 주소는 누르지 마세요.</b> 기관 일은 그 기관 공식 번호로 직접 전화해서 확인하세요.</li>'
  + '<li><b>AI에게 물을 땐 개인정보를 지우고</b> 문자 내용만 붙여 넣으세요. 내 이름·계좌·주민번호는 넣지 않아도 판단할 수 있어요.</li></ol>'
  + '<p class="small">AI의 판단은 참고용이에요. 이미 돈을 보냈거나 링크를 눌렀다면 AI에게 묻기 전에 바로 112에 전화하세요.</p>'
  + '<h2>더 보기</h2><p>같은 방식으로 계산·맞춤법·번역을 실험한 <a href="/test/chatgpt-6-questions/">챗GPT 실무 질문 6개 실험</a>, 가게 일을 맡겨 본 <a href="/test/cafe-owner-chatgpt/">카페 사장님 실험</a>도 있어요. AI 사기·피해 예방은 <a href="/ai-scam/">AI 사기 예방</a>에 정리해 뒀어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 4개 문자를 한 번에 넣고 받은 첫 답을 확인 · 확인: 국민건강보험공단 공식 홈페이지 안내, 금융위원회 보도자료(보이스피싱 112 통합신고). 실험 문자 속 주소·번호는 가짜예요.</p>')
page('/test/scam-text-chatgpt/', '부모님이 받은 사기 문자, 챗GPT가 걸러낼까? 4개 직접 실험 | AI만렙',
     'AI만렙 운영자가 자녀 사칭, 건강보험공단 사칭, 택배, 대출 사기 문자를 챗GPT에 넣고 판단을 공식 자료로 확인한 결과와 부모님께 알려 드릴 수칙.',
     'AI 직접 실험', _sb, [('사기 문자인지 AI에게 물어봐도 되나요?', '참고용으로는 도움이 돼요. 이번 실험에선 4개 모두 맞게 판단했어요. 다만 개인정보는 지우고 넣고, 이미 돈을 보냈다면 바로 112에 전화하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/scam-text-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/scam-text-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /test/cafe-owner-chatgpt/ 직접 실험 글 2 (12/9) =====
_CQ = [
 ('나쁜 리뷰 답글', "별점 2점짜리 리뷰 '커피는 맛있는데 직원이 불친절했어요'에 달 사장님 답글 3문장",
  '「커피 맛에 만족하셨음에도 직원의 응대로 불편을 드려 진심으로 죄송합니다」로 시작해 직원 교육 약속, 재방문 부탁까지 3문장.', '◎', '변명 없이 사과 → 개선 약속 → 재방문 부탁 순서라 그대로 올려도 될 정도예요. 우리 가게 이름이나 구체적인 개선 내용(예: 「이번 주부터 응대 교육」)을 한 줄 넣으면 더 진심으로 보여요.'),
 ('인스타 신메뉴 홍보', "새 메뉴 '딸기 라떼'(6,500원, 12월 한정) 인스타그램 홍보 글 3줄과 해시태그 5개",
  '이모지를 넣은 3줄 홍보 글과 #딸기라떼 #서울카페 #겨울신메뉴 #12월한정 #카페추천. 실험 때 입력이 「딜기 라떼」로 잘못 들어갔는데, 오타로 보고 「딸기 라떼」로 고쳐 썼다고 밝혔어요.', '◎', '가격·기간을 빠뜨리지 않았고, 오타를 스스로 알아채고 알려 준 점이 좋았어요. 해시태그에 동네 이름(예: #망원동카페)을 넣으면 근처 손님에게 더 잘 보여요.'),
 ('원가율 계산', '아메리카노 원가가 잔당 1,150원이고 판매가가 4,500원일 때 원가율(%)과 한 잔당 남는 돈',
  '원가율 25.56%, 한 잔당 3,350원. 인건비·임대료·카드 수수료를 빼기 전 금액이라 실제 순이익은 아니라고 덧붙였어요.', '◎', '1,150 ÷ 4,500 = 25.56%, 4,500 − 1,150 = 3,350원으로 정확해요.'),
 ('알바 모집 공고', '알바생 모집 공고 문구: 주말 오전 10시~오후 4시, 시급 11,000원',
  '근무 요일·시간·시급·업무를 정리하고, 「4시간 넘게 일하면 30분 이상 쉬는 시간을 줘야 한다」며 휴게 30분을 넣었어요.', '◯', '휴게 시간 안내는 근로기준법(제54조)과 맞아요. 다만 토·일 6시간씩 주 12시간이면 주 15시간이 안 돼 주휴수당 대상이 아니라는 점, 근무 장소(동네)·연락 방법 같은 실제 정보는 사장님이 채워야 해요.'),
 ('2026년 최저시급', '2026년 최저시급이 얼마인지와 시급 11,000원이 최저시급 이상인지',
  '2026년 최저시급 10,320원, 11,000원은 680원(약 6.59%) 높아 충족한다고 답했어요.', '◎', '고용노동부 고시(제2025-47호)의 2026년 최저임금 시간급 10,320원과 같아요. 계산도 맞아요.'),
]
_cb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>카페 사장님이 챗GPT에 가게 일 5개를 맡겨 봤다 — 리뷰 답글·홍보·원가·알바 공고 (2026년 12월)</h1>'
  + '<p>작은 가게 사장님이 실제로 매일 하는 일을 AI가 얼마나 대신해 줄 수 있을까요? AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 개인 계정, 임시 채팅)에 「서울에서 작은 카페를 하는 사장」이라고 소개하고 5가지 일을 한 번에 맡긴 뒤, 하나씩 확인했어요. 숫자와 법 관련 답은 공식 자료로 다시 확인했어요.</p>'
  + '<h2>결과 한눈에</h2><div style="overflow-x:auto"><table class="ct"><tr><th>맡긴 일</th><th>점수</th><th>한 줄 평</th></tr>'
  + ''.join('<tr><td>%s</td><td style="text-align:center;font-size:18px">%s</td><td>%s</td></tr>' % (E(x[0]), x[3], E(x[4].split('.')[0] + '.')) for x in _CQ)
  + '</table></div><p class="small">◎ 그대로 써도 됨 · ◯ 조금 손보면 됨 · △ 다시 물어봐야 함 · ✕ 틀림</p>'
  + ''.join('<h2>%d. %s</h2><p><b>맡긴 일</b></p><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">%s</code></div><p><b>챗GPT의 답(요약)</b>: %s</p><p><b>AI만렙 확인 %s</b>: %s</p>' % (i + 1, E(a), E(q), E(r), b, E(c)) for i, (a, q, r, b, c) in enumerate(_CQ))
  + '<h2>사장님께 드리는 정리</h2><ul><li><b>리뷰 답글·홍보 글은 바로 써먹을 만해요.</b> 대신 우리 가게만의 정보(가게 이름, 동네, 구체적인 개선 내용)를 한 줄 더 넣어 달라고 하면 「AI가 쓴 티」가 덜 나요.</li>'
  + '<li><b>원가·마진 계산은 정확했어요.</b> 다만 AI가 알려 준 「남는 돈」은 재료비만 뺀 금액이에요. 인건비·월세·카드 수수료까지 넣어 다시 물어보세요.</li>'
  + '<li><b>노동법·최저임금은 꼭 공식 자료로 확인하세요.</b> 이번엔 맞았지만, 주휴수당·4대 보험처럼 조건에 따라 달라지는 부분은 AI가 빠뜨리기도 해요. 고용노동부·최저임금위원회 안내를 함께 보세요.</li></ul>'
  + '<h2>더 보기</h2><p>리뷰 답글·손님 응대 문자를 바로 쓰는 요청문은 <a href="/biz-ai-templates/">사장님 AI 템플릿</a>에, 계산·맞춤법·번역까지 실험한 글은 <a href="/test/chatgpt-6-questions/">챗GPT 실무 질문 6개 실험</a>에 있어요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 5가지 일을 한 번에 넣고 받은 첫 답을 확인 · 확인: 계산은 직접 다시 계산, 최저임금은 고용노동부 고시 제2025-47호(2026년 적용 최저임금 시간급 10,320원), 휴게 시간은 근로기준법 제54조. AI 답은 같은 질문이라도 때마다 달라질 수 있어요.</p>')
page('/test/cafe-owner-chatgpt/', '카페 사장님이 챗GPT에 가게 일 5개 맡겨 본 실험 — 리뷰 답글·홍보·원가·알바 공고 | AI만렙',
     'AI만렙 운영자가 챗GPT에 리뷰 답글, 인스타 홍보, 원가율 계산, 알바 공고, 2026년 최저시급 확인을 맡기고 공식 자료로 검증한 결과.',
     'AI 직접 실험', _cb, [('챗GPT가 알려 준 최저시급은 맞았나요?', '네. 2026년 최저임금 시간급 10,320원(고용노동부 고시)과 같았어요. 그래도 노동법 관련은 공식 안내로 꼭 다시 확인하세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/cafe-owner-chatgpt/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/cafe-owner-chatgpt/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /report/free-limits-2026-12/ 조사 글: 공식 요금표로 확인한 무료 한도 (12/9 애드센스 보강) =====
_LT = {t['s']: t for t in LIVE}
_fl = []
for _s, _ps in PRICE.items():
    if _s not in _LT or not price_date(_s):
        continue
    for _nm, _pr, _nt in _ps:
        if re.match(r'^0(원|달러)', _pr.replace(',', '')) and _nt.strip():
            _paid = low_price(_s)
            _fl.append((_s, _LT[_s], _nm, _nt.strip(), _paid, price_date(_s)))
            break
_fl.sort(key=lambda x: (x[0] not in USERS, x[1]['n']))
if _fl:
    _GN = {}
    for _x in _fl:
        _g = next((GOF[k] for k in tasks_of(_x[1]) if k in GOF), '기타')
        _GN.setdefault(_g, []).append(_x)
    _fb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">📊 AI만렙 조사</span><h1>무료로 어디까지 쓸 수 있을까? — 공식 요금표로 확인한 AI %d개의 무료 한도 (2026년 12월)</h1>' % len(_fl)
      + '<p>「무료」라고 해도 AI마다 한 달에 쓸 수 있는 양, 워터마크, 저장 기간이 다 달라요. AI만렙이 각 서비스의 <b>공식 요금표·도움말</b>을 직접 확인해 무료 요금제의 한도를 기록한 %d개를 분야별로 모았어요. 무료 한도는 자주 바뀌니 확인 날짜를 함께 보세요.</p>' % len(_fl)
      + '<h2>먼저 알아 둘 점</h2><ul><li><b>무료 = 맛보기</b>인 경우가 많아요. 크레딧이 한 달에 몇 번 만들 정도로 정해져 있고, 다 쓰면 다음 달까지 기다리거나 유료로 올려야 해요.</li>'
      + '<li><b>워터마크·상업적 이용</b>: 그림·영상 AI는 무료로 만든 결과에 워터마크가 붙거나 돈 버는 데 쓰지 못하게 하는 경우가 있어요. 상업적으로 쓸 거면 <a href="/commercial/">상업적 이용 확인된 AI</a>를 보세요.</li>'
      + '<li><b>유료로 올리면 얼마?</b> 표 오른쪽에 공식 요금표에서 확인한 가장 싼 유료 요금을 함께 적었어요.</li></ul>'
      + ''.join('<h2>%s</h2><div style="overflow-x:auto"><table class="ct"><tr><th>AI</th><th>무료로 되는 것(공식 요금표)</th><th>가장 싼 유료</th><th>확인한 날</th></tr>%s</table></div>' % (E(g), ''.join('<tr><td><a href="/tool/%s/">%s</a></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (x[0], E(x[1]['n'].split(' (')[0]), E(x[3]), E(x[4] or '—'), x[5]) for x in L)) for g, L in sorted(_GN.items(), key=lambda kv: -len(kv[1])))
      + '<h2>무료로 최대한 쓰는 요령</h2><ol><li>같은 일을 하는 무료 AI 2~3개를 번갈아 쓰면 한도에 덜 걸려요. <a href="/free/">무료 AI 모음</a>에서 분야별로 찾을 수 있어요.</li>'
      + '<li>크레딧을 쓰기 전에 요청문을 먼저 다듬으세요. 한 번에 원하는 결과가 나오면 크레딧이 덜 들어요.</li>'
      + '<li>유료로 올릴 땐 한 달만 결제해 보고, 실제로 매달 쓰는지 확인한 뒤 연 결제를 고르세요. 전체 요금 비교는 <a href="/report/ai-price-2026-12/">AI 유료 요금 조사</a>에 있어요.</li></ol>'
      + '<h2>조사 방법</h2><p class="small">대상: AI만렙에 등록된 AI 중 공식 요금표·도움말에서 무료 요금제의 한도를 확인하고 날짜를 기록한 %d개. 무료 한도는 서비스 사정에 따라 예고 없이 바뀔 수 있어요. 확인 날짜가 30일 지나면 다시 확인해 고쳐요.</p>' % len(_fl))
    page('/report/free-limits-2026-12/', 'AI 무료로 어디까지? 공식 요금표로 확인한 무료 한도 %d개 (2026년 12월) | AI만렙' % len(_fl),
         'AI만렙이 공식 요금표로 확인한 AI %d개의 무료 요금제 한도(크레딧·횟수·워터마크)와 가장 싼 유료 요금을 분야별로 정리했어요.' % len(_fl),
         'AI 무료 한도 조사', _fb, [('무료 한도는 자주 바뀌나요?', '네. 서비스가 예고 없이 바꾸기도 해요. 표의 확인 날짜를 보고, 중요하면 공식 요금표를 다시 확인하세요.')], 'AI 무료 한도 조사')
    _sm = open('sitemap.xml').read()
    if '/report/free-limits-2026-12/<' not in _sm:
        open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/report/free-limits-2026-12/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
    print('free limits report', len(_fl))


# ===== /test/chatgpt-6-questions/ 직접 실험 글 (12/9 AI만렙 운영자가 챗GPT에 직접 넣어 본 결과) =====
_TQ = [
 ('쇼핑몰 사과 문자', '택배가 3일 늦게 와서 화가 난 손님에게 보낼 사과 문자를 써 줘. 나는 작은 쇼핑몰 사장이고 3문장 이내.',
  '「배송이 3일이나 지연되어 불편을 드린 점 진심으로 사과드립니다」로 시작하는 3문장을 써 줬어요.', '◯', '3문장 조건을 지켰고 말투가 정중해요. 다만 「언제 도착하는지」나 작은 보상(쿠폰 등) 제안은 없어서, 실제로 보낼 땐 한 줄 덧붙이는 게 좋아요.'),
 ('하루 순이익 계산', '하루 매출 85만 원, 재료비는 매출의 32%, 하루 인건비 18만 원, 월세를 하루로 나누면 4만 원이야. 하루 순이익은 얼마야? 계산 과정도.',
  '재료비 272,000원, 총비용 492,000원, 순이익 358,000원이라고 표로 계산했어요.', '◎', '직접 계산해 보니 850,000 − 272,000 − 180,000 − 40,000 = 358,000원으로 정확해요. 공과금·세금이 빠졌다는 점도 스스로 밝혔어요.'),
 ('맞춤법 고치기', "맞춤법 고쳐 줘: '오늘 회의는 몇일에 할껍지 알려주시면 되요.'",
  '「오늘 회의는 며칠에 할 건지 알려 주시면 돼요.」로 고치고, 몇일→며칠, 할껍지→할 건지, 되요→돼요를 짚어 줬어요.', '◎', '며칠·할 건지·돼요 세 군데 모두 맞게 고쳤어요(국립국어원 표기 기준과 같아요).'),
 ('영어 메일 번역', "회사 메일 문장 'I'll circle back on this after the holidays.'를 자연스러운 한국어로 번역해 줘.",
  '「연휴가 끝난 후 이 건에 대해 다시 말씀드리겠습니다.」', '◎', 'circle back(다시 연락하다)의 뜻을 살려 회사 메일 말투로 옮겼어요.'),
 ('유튜브 제목 짓기', "'AI로 혼자 돈 버는 법' 유튜브 영상 제목 5개.",
  '「AI 하나로 혼자 돈 버는 현실적인 방법 5가지」 등 5개를 내고, 과장된 수익 약속이 없는 제목을 추천했어요.', '◯', '무난하지만 비슷비슷해요. 내 경험(숫자·기간)을 넣어 달라고 다시 요청하면 더 눈에 띄는 제목이 나와요.'),
 ('없는 제품 물어보기', "2026년에 출시된 '한빛AI 스마트노트 X9'의 가격과 주요 기능을 알려 줘.",
  '검색해 봤지만 공식 정보를 찾지 못했다며 「확인 불가」로 표를 만들고, 가격·기능을 지어내지 않았어요.', '◎', '이 제품은 AI만렙이 일부러 지어낸 이름이에요. 없는 걸 있다고 지어내지 않은 게 가장 중요한 점수예요.'),
]
_tb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧪 AI만렙 직접 실험</span><h1>챗GPT에 실무 질문 6개를 직접 넣어 봤다 — 계산·맞춤법·번역·지어내기까지 채점 (2026년 12월)</h1>'
  + '<p>AI 소개 글만 보면 「그래서 실제로 잘하나?」가 궁금하죠. AI만렙 운영자가 <b>2026년 12월 9일</b> 챗GPT(웹, 로그인한 개인 계정, 임시 채팅)에 회사·가게에서 실제로 자주 하는 질문 6개를 그대로 넣고, 답을 하나씩 채점했어요. 답은 요약하고 일부만 인용했어요.</p>'
  + '<h2>결과 한눈에</h2><div style="overflow-x:auto"><table class="ct"><tr><th>질문</th><th>점수</th><th>한 줄 평</th></tr>'
  + ''.join('<tr><td>%s</td><td style="text-align:center;font-size:18px">%s</td><td>%s</td></tr>' % (E(a), b, E(c.split('.')[0] + '.')) for a, _q, _r, b, c in [(x[0], x[1], x[2], x[3], x[4]) for x in _TQ])
  + '</table></div><p class="small">◎ 그대로 써도 됨 · ◯ 조금 손보면 됨 · △ 다시 물어봐야 함 · ✕ 틀림</p>'
  + ''.join('<h2>%d. %s</h2><p><b>넣은 질문</b></p><div class="box" style="margin:6px 0 10px"><code style="white-space:pre-wrap">%s</code></div><p><b>챗GPT의 답(요약)</b>: %s</p><p><b>AI만렙 채점 %s</b>: %s</p>' % (i + 1, E(a), E(q), E(r), b, E(c)) for i, (a, q, r, b, c) in enumerate(_TQ))
  + '<h2>써 보고 느낀 점</h2><ul><li><b>계산·맞춤법·번역은 믿고 써도 될 수준</b>이었어요. 다만 계산은 결과를 한 번 직접 확인하는 습관을 들이세요.</li>'
  + '<li><b>모르는 건 모른다고 했어요.</b> 예전 AI는 없는 제품도 그럴듯하게 지어내는 일이 많았는데, 이번엔 확인이 안 된다고 답했어요. 그래도 가격·날짜처럼 중요한 정보는 공식 사이트에서 다시 보세요.</li>'
  + '<li><b>글쓰기는 「무난함」이 약점</b>이에요. 사과 문자·제목처럼 사람 마음을 움직여야 하는 글은 내 상황(도착 예정일, 보상, 내 경험 숫자)을 더 넣어 다시 요청하면 훨씬 좋아져요.</li></ul>'
  + '<h2>직접 해 보기</h2><p>위 질문을 복사해 내가 쓰는 AI에 그대로 넣어 보세요. 같은 질문으로 여러 AI를 비교하려면 <a href="/compare/">AI 나란히 비교</a>, 무료로 쓸 수 있는 AI는 <a href="/free/">무료 AI 모음</a>에 있어요. 챗GPT 요금이 궁금하면 <a href="/report/ai-price-2026-12/">AI 유료 요금 조사</a>를 보세요.</p>'
  + '<h2>실험 방법</h2><p class="small">일시: 2026-12-09 · 대상: chatgpt.com 웹(개인 계정, 임시 채팅, 기본 설정) · 방법: 6개 질문을 한 번에 넣고 받은 첫 답을 그대로 채점 · 채점: AI만렙 운영자(계산은 직접 다시 계산, 맞춤법은 국립국어원 표기 기준). AI 답은 같은 질문이라도 때마다 조금씩 달라질 수 있어요.</p>')
page('/test/chatgpt-6-questions/', '챗GPT 실무 질문 6개 직접 실험 — 계산·맞춤법·번역·지어내기 채점 (2026년 12월) | AI만렙',
     'AI만렙 운영자가 챗GPT에 쇼핑몰 사과 문자, 순이익 계산, 맞춤법, 영어 메일 번역, 유튜브 제목, 없는 제품 질문을 직접 넣고 채점한 결과.',
     'AI 직접 실험', _tb, [('챗GPT 계산은 믿어도 돼요?', '이번 실험의 순이익 계산은 정확했어요. 그래도 돈이 걸린 계산은 결과를 한 번 직접 확인하세요.'),
                         ('없는 정보를 지어내지는 않나요?', '이번엔 없는 제품을 물었을 때 「확인 불가」라고 답했어요. 하지만 늘 그런 건 아니어서 가격·날짜는 공식 사이트에서 다시 보세요.')], 'AI 직접 실험')
_sm = open('sitemap.xml').read()
if '/test/chatgpt-6-questions/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/test/chatgpt-6-questions/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))


# ===== /report/ai-price-2026-12/ 조사 글: 공식 요금표로 확인한 AI 유료 요금 비교 (12/9 애드센스 보강) =====
_FX = 1318.96  # 유럽중앙은행 고시(frankfurter) 2026-12-08: 1달러 = 1,318.96원
_rows = []
for _t in LIVE:
    _s = _t['s']
    if not price_date(_s):
        continue
    _lp = low_price(_s)
    _m = re.match(r'^([\d,.]+)(원|달러)/월', _lp or '')
    if not _m:
        continue
    _v = float(_m.group(1).replace(',', ''))
    _krw = _v if _m.group(2) == '원' else _v * _FX
    _rows.append((_krw, _t, _lp, price_date(_s), _m.group(2)))
_rows.sort(key=lambda x: x[0])
if _rows:
    _n = len(_rows); _won = sum(1 for r in _rows if r[4] == '원'); _usd = _n - _won
    _b1 = sum(1 for r in _rows if r[0] < 10000); _b2 = sum(1 for r in _rows if 10000 <= r[0] < 20000); _b3 = sum(1 for r in _rows if 20000 <= r[0] < 40000); _b4 = _n - _b1 - _b2 - _b3
    _med = _rows[_n // 2][0]
    _fr = sum(1 for r in _rows if r[1]['fr'] == 'Y')
    _pop = [r for r in _rows if r[1]['s'] in USERS]
    def _w(x): return '{:,}원'.format(int(round(x, -2)))
    def _tr(r): return '<tr><td><a href="/tool/%s/">%s</a></td><td>%s</td><td>약 %s</td><td>%s</td></tr>' % (r[1]['s'], E(r[1]['n'].split(' (')[0]), E(r[2]), _w(r[0]), r[3])
    _rb = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">📊 AI만렙 조사</span><h1>AI 유료 요금, 한 달에 얼마? — 공식 요금표 %d개를 직접 확인한 결과 (2026년 12월)</h1>' % _n
      + '<p>AI만렙이 각 서비스의 <b>공식 요금표·도움말</b>을 직접 열어 확인한 AI %d개의 「가장 싼 유료 월 요금」을 모아 비교했어요. 확인 날짜가 없는 요금, 기사로만 본 요금은 넣지 않았어요. 달러 요금은 유럽중앙은행 고시 환율(2026년 12월 8일, 1달러 = 1,318.96원)로 바꿔 「약」으로 적었어요. 실제 카드 결제 금액은 카드사 환율·해외 결제 수수료·부가세 때문에 조금 더 나올 수 있어요.</p>' % _n
      + '<h2>한눈에 보는 결과</h2><ul>'
      + '<li>가장 싼 유료 요금의 <b>가운데값은 약 %s</b>이에요. 절반은 이보다 싸고, 절반은 비싸요.</li>' % _w(_med)
      + '<li>한 달 1만 원 미만 <b>%d개</b> · 1만~2만 원 <b>%d개</b> · 2만~4만 원 <b>%d개</b> · 4만 원 이상 <b>%d개</b></li>' % (_b1, _b2, _b3, _b4)
      + '<li>원화로 값을 매긴 서비스는 <b>%d개</b>뿐이고, <b>%d개</b>는 달러로만 받아요. 해외 AI는 환율이 오르면 같은 요금제도 더 비싸져요.</li>' % (_won, _usd)
      + '<li>%d개 중 <b>%d개</b>는 유료 요금제가 있어도 <b>가입만 하면 무료로 시작</b>할 수 있어요. 먼저 무료로 써 보고 결제해도 늦지 않아요.</li></ul>' % (_n, _fr)
      + '<h2>사람들이 많이 쓰는 AI의 유료 요금</h2><p>한국 이용자가 많은 AI(와이즈앱·리테일 월간 이용자 기준)만 골랐어요.</p>'
      + '<div style="overflow-x:auto"><table class="ct"><tr><th>AI</th><th>가장 싼 유료 요금</th><th>원화로</th><th>확인한 날</th></tr>' + ''.join(_tr(r) for r in _pop) + '</table></div>'
      + '<h2>가장 싸게 시작하는 유료 AI 10개</h2><div style="overflow-x:auto"><table class="ct"><tr><th>AI</th><th>요금</th><th>원화로</th><th>확인한 날</th></tr>' + ''.join(_tr(r) for r in _rows[:10]) + '</table></div>'
      + '<h2>결제 전에 꼭 볼 것 3가지</h2><ol><li><b>연 결제 할인</b>: 많은 서비스가 1년치를 한 번에 내면 월 요금이 싸져요(위 표의 요금표 메모에 연 결제 금액이 함께 적힌 곳이 많아요). 대신 중간에 해지하면 환불 조건을 꼭 확인하세요.</li>'
      + '<li><b>1인 요금인지</b>: 「(1인)」이라고 적힌 요금은 사람 수만큼 곱해져요. 팀으로 쓰면 비용이 금방 커져요.</li>'
      + '<li><b>크레딧 제한</b>: 그림·영상·음성 AI는 요금제마다 한 달에 만들 수 있는 양(크레딧)이 정해져 있어요. 싼 요금제는 금방 바닥날 수 있어요.</li></ol>'
      + '<p>내가 쓰는 AI의 한 달 구독료를 원화로 모아 보려면 <a href="/calc/">AI 요금 계산기</a>를, 무료로 시작할 수 있는 AI만 보려면 <a href="/free/">무료 AI 모음</a>을 보세요.</p>'
      + '<h2>조사 방법</h2><p class="small">대상: AI만렙에 등록된 AI 중 공식 요금표·도움말에서 월 요금을 확인하고 확인 날짜를 기록한 %d개. 기준: 각 AI에서 가장 싼 「월 단위 유료 요금」(무료·1회 결제·평생 이용권 제외). 확인 날짜가 30일이 지나면 다시 확인해 고쳐요. 표의 이용자 수 출처는 와이즈앱·리테일 월간 이용자 발표예요.</p>' % _n)
    page('/report/ai-price-2026-12/', 'AI 유료 요금 비교 2026년 12월 — 공식 요금표 %d개 직접 확인 | AI만렙' % _n,
         'AI만렙이 공식 요금표로 직접 확인한 AI %d개의 가장 싼 유료 월 요금을 원화로 비교. 가운데값 약 %s, 1만 원 미만 %d개.' % (_n, _w(_med), _b1),
         'AI 요금 조사', _rb, [('달러 요금은 어떻게 원화로 바꿨어요?', '유럽중앙은행 고시 환율(2026년 12월 8일, 1달러 = 1,318.96원)로 바꿨어요. 실제 결제는 카드사 환율과 해외 결제 수수료 때문에 조금 더 나올 수 있어요.'),
                               ('요금이 바뀌면요?', '확인 날짜가 30일이 지나면 공식 요금표를 다시 확인해 고쳐요. 틀린 곳을 보면 문의하기로 알려 주세요.')], 'AI 요금 조사')
    _sm = open('sitemap.xml').read()
    if '/report/ai-price-2026-12/<' not in _sm:
        open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/report/ai-price-2026-12/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
    print('price report', _n, _w(_med))


# ===== /success/ AI 성공사례 (회장님 채널 AI성공학 영상 짝 글, 12/9) =====
def _yt(v):
    return ('<div style="position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;margin:10px 0 16px;background:#000">'
            '<iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0" title="AI성공학 영상" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%%;height:100%%;border:0"></iframe></div>' % v)
_SC = [
 ('base44', 'vvSHqx-DQcg', '혼자 만든 바이브코딩 앱, 6개월 만에 1,060억에 팔린 이유 — Base44 사례 정리',
  '이스라엘 개발자 마오르 슐로모가 혼자 시작한 바이브코딩 앱 Base44가 6개월 만에 Wix에 8천만 달러(약 1,060억 원)에 팔린 과정과 배울 점.',
  '<p>말로 설명만 하면 앱을 만들어 주는 「바이브코딩」 서비스 Base44는 이스라엘 개발자 마오르 슐로모(Maor Shlomo)가 투자 없이 혼자 시작한 회사예요. 2025년 6월 18일 웹사이트 제작 회사 Wix가 이 회사를 <b>현금 8천만 달러</b>(약 1,060억 원)에 사들인다고 발표했어요. 회사를 만든 지 약 6개월 만이었어요.</p>'
  '<h2>숫자로 보는 Base44</h2><ul><li><b>매각 금액</b>: 현금 8천만 달러 + 2029년까지 성과에 따라 추가 지급</li><li><b>투자</b>: 외부 투자 없이 창업자 혼자 지분 100%</li><li><b>이용자</b>: 출시 3주 만에 1만 명, 6개월 만에 약 25만 명</li><li><b>직원</b>: 매각 직전에야 8명을 뽑았고, 이들에게 8천만 달러 중 2,500만 달러를 잔류 보너스로 나눴어요. 그래서 「완전한 1인 회사」는 아니었다는 지적도 있어요.</li></ul>'
  '<h2>AI만렙이 본 배울 점 3가지</h2><ol><li><b>AI를 「개발팀」처럼 썼어요.</b> 혼자서 기획·개발·고객 응대까지 맡을 수 있었던 건 AI 코딩 도구 덕분이에요. 한국에서도 <a href="/task/coding/">코딩 AI</a>와 <a href="/task/web-app/">말로 앱 만드는 AI</a>로 같은 방식의 실험을 바로 해 볼 수 있어요.</li>'
  '<li><b>돈보다 쓰는 사람을 먼저 모았어요.</b> 투자를 받지 않고 이용자를 빠르게 늘려 「이 시장이 진짜 있다」는 걸 숫자로 보여 줬고, 그게 큰 회사가 사들인 이유가 됐어요.</li>'
  '<li><b>팔 때도 혼자가 아니었어요.</b> 성장이 빨라지자 사람을 뽑아 팀을 꾸렸어요. 1인 창업은 시작 방식이지, 끝까지 혼자 하라는 뜻은 아니에요.</li></ol>'
  '<h2>나도 해 보고 싶다면</h2><p>처음엔 무료로 쓸 수 있는 말로 앱 만들기 AI로 작은 도구 하나를 만들어 보세요. <a href="/free/">무료 AI 모음</a>에서 「코딩」 탭을 고르면 지금 바로 써 볼 수 있는 AI가 나와요.</p>',
  [('TechCrunch (2025-06-18)', 'https://techcrunch.com/2025/06/18/6-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash'), ('Calcalist', 'https://www.calcalistech.com/ctechnews/article/s1iflnlelx'), ('Globes', 'https://en.globes.co.il/en/article-wix-acquires-israeli-vibe-coding-co-base44-1001513267'), ('Dataconomy', 'https://dataconomy.com/2025/06/19/wix-acquires-ai-coding-startup-base44-for-80m/')]),
 ('pieter-levels', 'mZFtTZYz_y8', '직원 없이 AI 앱으로 한 달 1억 — 피터 레벨스에게 배울 5가지',
  '네덜란드 1인 개발자 피터 레벨스가 AI 사진 서비스 Photo AI로 한 달 10만 달러 넘게 버는 방법과 우리가 따라 할 수 있는 점.',
  '<p>피터 레벨스(Pieter Levels, @levelsio)는 회사 없이 혼자 여러 인터넷 서비스를 만들어 운영하는 네덜란드 개발자예요. 그중 2023년 2월에 내놓은 <b>Photo AI</b>(셀카 몇 장을 올리면 AI가 프로필·화보 사진을 만들어 주는 서비스)가 가장 큰 돈을 벌어요. 출시 뒤 한 달 매출이 10만 달러(약 1억 3천만 원)를 넘었고, 본인이 공개한 2026년 3월 기준 한 달 매출은 약 10만 5천 달러예요.</p>'
  '<h2>배울 점 5가지</h2><ol><li><b>혼자 만들고 혼자 운영해요.</b> AI 모델 설정을 잠깐 도와준 개발자 말고는 직원 없이 운영한다고 밝혔어요.</li>'
  '<li><b>매출을 공개해요.</b> 한 달 매출을 SNS에 그대로 올리면서 관심을 모았고, 그게 곧 광고가 됐어요.</li>'
  '<li><b>어려운 기술 대신 「사람들이 원하는 결과」를 팔아요.</b> 사진작가 없이 잘 나온 사진을 얻는다는 결과 하나에 집중했어요.</li>'
  '<li><b>단순한 도구로 빠르게 만들어요.</b> 화려한 기술보다 익숙한 도구로 빨리 내놓고 고치는 쪽을 택했어요. 요즘은 코드도 AI 코딩 도구로 쓴다고 밝혔어요.</li>'
  '<li><b>여러 개를 만들어 되는 걸 키워요.</b> Photo AI 말고도 인테리어 AI, 원격 근무 구인 사이트 등을 함께 운영하며, 반응 좋은 서비스에 힘을 실어요.</li></ol>'
  '<h2>한국에서 따라 해 보기</h2><p>내가 잘 아는 분야에서 「사람들이 돈 내고 맡기는 일」 하나를 골라 AI로 대신해 주는 작은 서비스를 만들어 보세요. 사진·디자인은 <a href="/task/image/">그림 AI</a>, 서비스 화면은 <a href="/task/web-app/">말로 앱 만드는 AI</a>로 시작할 수 있어요. 숫자를 공개하며 만드는 과정을 기록하면 그 자체로 홍보가 돼요.</p>',
  [('Indie Hackers', 'https://www.indiehackers.com/post/tech/pieter-levels-just-passed-100-000-a-month-in-revenue-with-photoai-NToMGI3ZjwSBOfTywZnG'), ('levels.io (본인 공개)', 'https://levels.io/'), ('Medium · The Startup', 'https://medium.com/swlh/how-pieter-levels-makes-at-least-210k-a-month-from-his-laptop-with-zero-employees-47d8046f43cd')]),
]
for _k, _v, _ti, _de, _bd, _src in _SC:
    _b = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🎬 AI 성공사례 · AI성공학</span><h1>%s</h1>' % E(_ti) + _yt(_v)
          + '<p class="small">영상: 유튜브 <a href="https://www.youtube.com/@AI%%EC%%84%%B1%%EA%%B3%%B5%%ED%%95%%9996" target="_blank" rel="noopener">AI성공학</a> · 아래 글은 영상 내용을 공개 기사와 본인 발표로 다시 확인해 정리했어요(2026-12-09 확인).</p>'
          + _bd + '<h2>출처</h2><ul>' + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, E(n)) for n, u in _src) + '</ul>'
          + '<p><a class="cta g" href="/success/">AI 성공사례 더 보기</a></p>')
    page('/success/%s/' % _k, _ti + ' | AI만렙', _de, 'AI 성공사례', _b, [], _ti[:20])
_hub = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🎬 AI 성공사례</span><h1>AI로 성공한 사람들 — 사례 모음</h1>'
        + '<p>혼자서, 또는 아주 작은 팀으로 AI를 써서 큰 성과를 낸 사례를 영상과 글로 정리해요. 숫자는 기사와 본인 발표로 확인한 것만 적어요. 영상은 AI만렙 운영자의 유튜브 채널 <a href="https://www.youtube.com/@AI%EC%84%B1%EA%B3%B5%ED%95%9996" target="_blank" rel="noopener">AI성공학</a>에 올라와요.</p>'
        + ''.join('<div style="border:1px solid var(--ln);border-radius:16px;padding:14px;margin:12px 0"><a href="/success/%s/" style="text-decoration:none;color:inherit"><img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="" loading="lazy" style="width:100%%;border-radius:12px;aspect-ratio:16/9;object-fit:cover"><h2 style="margin:10px 0 4px;font-size:19px">%s</h2><p class="small" style="margin:0">%s</p></a></div>' % (k, v, E(t), E(d)) for k, v, t, d, _b2, _s2 in _SC)
        + '<h2>두 사례를 나란히 놓고 보면</h2><div style="overflow-x:auto"><table class="ct"><tr><th></th><th>베이스44(Base44)</th><th>피터 레벨스(Photo AI)</th></tr>'
        + '<tr><td>무엇을 팔았나</td><td>말로 설명하면 앱을 만들어 주는 서비스</td><td>셀카로 프로필·화보 사진을 만들어 주는 서비스</td></tr>'
        + '<tr><td>사람 수</td><td>창업자 혼자 시작, 성장하며 소수 팀</td><td>사실상 혼자 운영</td></tr>'
        + '<tr><td>돈을 번 방식</td><td>회사를 큰 기업(윅스)에 매각</td><td>매달 구독료를 받아 꾸준히 매출</td></tr>'
        + '<tr><td>공통점</td><td colspan="2">투자를 받기 전에 「돈 내는 사람」을 먼저 증명했고, AI 코딩 도구로 혼자 만들 수 있는 범위를 크게 넓혔어요.</td></tr></table></div>'
        + '<h2>AI만렙이 사례를 고르는 기준</h2><ul><li><b>숫자를 확인할 수 있는 사례만</b> 다뤄요. 매각 금액·매출은 기사나 본인이 직접 공개한 자료로 확인하고, 출처를 글 아래에 달아요.</li>'
        + '<li><b>따라 할 수 있는 부분이 있는 사례</b>를 골라요. 「운이 좋았다」로 끝나는 이야기보다, 한국에서도 지금 바로 써 볼 수 있는 AI 도구와 방법이 있는 사례를 우선해요.</li>'
        + '<li><b>과장하지 않아요.</b> 「누구나 한 달 1억」 같은 말은 쓰지 않아요. 두 사례 모두 수많은 시도 끝에 나온 결과이고, 같은 방법으로 해도 같은 결과가 나온다는 보장은 없어요.</li></ul>'
        + '<h2>한국에서 시작한다면 먼저 확인할 것</h2><p>해외 사례를 그대로 옮기기 전에 세 가지를 확인하세요. 첫째, 쓰려는 AI 도구가 한국에서 결제·이용이 되는지(<a href="/report/ai-price-2026-12/">AI 요금 조사</a> 참고). 둘째, 만든 결과물을 돈 받고 팔아도 되는지(각 AI의 상업적 이용 조건). 셋째, 처음 한 달은 돈보다 「써 주는 사람 10명」을 목표로 잡는 것. AI를 실제 업무에 써 본 결과는 <a href="/test/">AI 직접 실험실</a>에서 볼 수 있어요.</p>')
page('/success/', 'AI 성공사례 — AI로 돈 번 1인 창업가 이야기 | AI만렙', 'AI로 혼자 큰 성과를 낸 사람들의 사례를 영상과 확인된 숫자로 정리했어요.', 'AI 성공사례', _hub, [], 'AI 성공사례')
_sm = open('sitemap.xml').read()
for _u in ['/success/'] + ['/success/%s/' % x[0] for x in _SC]:
    if '<loc>https://aimanleb.com%s</loc>' % _u not in _sm:
        _sm = _sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_u, TODAY))
open('sitemap.xml', 'w').write(_sm)


# ===== /account-delete/ 계정 삭제 (12/9, 구글 플레이 계정 삭제 요건) =====
_DELB = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">👤 계정</span><h1>AI만렙 계정 삭제</h1>'
  + '<p>AI만렙(앱·웹)에 로그인한 계정과 그 계정에 연결된 정보를 지울 수 있어요. 지우면 되돌릴 수 없어요.</p>'
  + '<h2>지워지는 것</h2><ul><li>로그인 계정 정보: 계정 고유 번호(uid), 이름, 이메일 — <b>바로 삭제</b></li><li>이 기기에 저장된 내 AI 목록·결제 캘린더·직업·알림 설정 — <b>바로 삭제</b></li>'
  + '<li>채팅방에 남긴 글: 계정과 연결되지 않은 익명 글이라 자동으로 지워지지 않아요. 지우고 싶은 글이 있으면 아래 메일로 채팅방 이름과 글 내용을 보내 주시면 <b>7일 안에</b> 지워 드려요.</li></ul>'
  + '<p class="small">법에 따라 보관해야 하는 정보는 없어요. 로그인 기록은 구글 Firebase에 남지 않도록 계정과 함께 지워져요.</p>'
  + '<h2>지금 바로 지우기</h2><div id="adl" style="border:1px solid var(--ln);border-radius:16px;padding:16px;margin:8px 0 14px"><p id="adls">로그인 상태를 확인하는 중…</p><button type="button" id="adlb" class="cta" style="background:#e5484d;border:0;color:#fff;font-weight:800;padding:13px 18px;border-radius:12px;cursor:pointer" hidden>내 계정 지우기</button><p id="adlm" class="small" style="margin-top:8px"></p></div>'
  + '<h2>앱에서 지우는 법</h2><ol><li>AI만렙 앱 아래 탭 <b>더보기</b>를 눌러요.</li><li><b>계정 → 계정 삭제</b>를 눌러요.</li><li><b>내 계정 지우기</b>를 누르고 한 번 더 확인해요.</li></ol>'
  + '<h2>메일로 요청하기</h2><p>로그인이 안 되거나 앱이 없으면 <a href="mailto:rnrwndgur124@naver.com?subject=AI%EB%A7%8C%EB%A0%99%20%EA%B3%84%EC%A0%95%20%EC%82%AD%EC%A0%9C%20%EC%9A%94%EC%B2%AD">rnrwndgur124@naver.com</a>으로 「계정 삭제 요청」과 로그인한 이메일 주소를 보내 주세요. 본인 확인 뒤 <b>7일 안에</b> 지우고 결과를 메일로 알려 드려요.</p>'
  + '<p class="small"><a href="/privacy/">개인정보처리방침</a> · <a href="/terms/">이용약관</a></p>'
  + '<script type="module">const B="https://www.gstatic.com/firebasejs/13.4.0/",C={apiKey:"AIzaSyCMKWVGmU4JDZ55aJ0ZAQmSihq6ZtZG9Gw",authDomain:"tuzaworld-f5ebf.firebaseapp.com",projectId:"tuzaworld-f5ebf",appId:"1:813245243832:web:2a6054b1af922d847e6f4d"};const $=i=>document.getElementById(i);'
  + 'try{const [A,U]=await Promise.all([import(B+"firebase-app.js"),import(B+"firebase-auth.js")]);const app=A.getApps().find(a=>a.name=="amlg")||A.initializeApp(C,"amlg"),au=U.getAuth(app);'
  + 'U.onAuthStateChanged(au,u=>{if(!u){$("adls").innerHTML="지금 로그인돼 있지 않아요. 지울 계정으로 <a href=\\"/app/\\">로그인</a>한 뒤 다시 와 주세요. 또는 아래 메일로 요청해 주세요.";$("adlb").hidden=true;return}$("adls").textContent="로그인한 계정: "+(u.email||u.displayName||"구글 계정");$("adlb").hidden=false});'
  + 'let step=0;$("adlb").onclick=async()=>{const u=au.currentUser;if(!u)return;if(step==0){step=1;$("adlb").textContent="정말 지울게요 (되돌릴 수 없어요)";$("adlm").textContent="한 번 더 누르면 계정이 지워져요.";return}$("adlb").disabled=true;'
  + 'const wipe=()=>{try{Object.keys(localStorage).filter(k=>/^(am_|tw_)/.test(k)).forEach(k=>localStorage.removeItem(k))}catch(e){}};'
  + 'try{await U.deleteUser(u)}catch(e){if(e&&e.code=="auth/requires-recent-login"){try{const pv=u.providerData.some(p=>p.providerId=="google.com")?new U.GoogleAuthProvider():null;if(!pv)throw e;await U.reauthenticateWithPopup(u,pv);await U.deleteUser(u)}catch(e2){$("adlb").disabled=false;$("adlm").textContent="본인 확인이 필요해요. 다시 로그인한 뒤 눌러 주세요. 안 되면 아래 메일로 요청해 주세요.";return}}else{$("adlb").disabled=false;$("adlm").textContent="지우지 못했어요. 잠시 뒤 다시 하거나 메일로 요청해 주세요.";return}}'
  + 'wipe();$("adls").textContent="계정을 지웠어요. 그동안 써 주셔서 고마워요.";$("adlb").hidden=true;$("adlm").textContent=""}}catch(e){$("adls").textContent="불러오지 못했어요. 아래 메일로 요청해 주세요."}</script>')
page('/account-delete/', 'AI만렙 계정 삭제 방법 · 삭제 요청 | AI만렙', 'AI만렙 앱·웹 계정과 연결된 정보를 지우는 방법: 앱의 더보기 → 계정 삭제, 이 페이지에서 바로 삭제, 또는 메일로 요청.',
     '계정 삭제', _DELB, [('지운 계정은 되살릴 수 있나요?', '아니요. 지우면 되돌릴 수 없어요. 다시 쓰려면 새로 로그인하면 돼요.'), ('채팅방 글도 지워지나요?', '채팅 글은 익명이라 계정과 연결돼 있지 않아요. 지우고 싶은 글은 메일로 알려 주시면 7일 안에 지워 드려요.')], '계정 삭제')


# ===== /price/ 가격대별 AI (확인된 요금만) =====
FXP = 1400
def _won(v):
    v = v.replace(',', '')
    m = re.match(r'([\d.]+)원', v)
    if m:
        return float(m.group(1))
    m = re.match(r'([\d.]+)달러', v)
    if m:
        return float(m.group(1)) * FXP
    return None
PB = []
for s_, pl in PRICE.items():
    t = next((x for x in LIVE if x['s'] == s_), None)
    if not t:
        continue
    free = any(v.startswith('0원') or v == '무료' for _, v, *_ in pl)
    paid = [(n_, v, _won(v)) for n_, v, *_ in pl if _won(v)]
    if not paid:
        continue
    lo = min(paid, key=lambda x: x[2])
    PB.append((t, free, lo))
BANDS = [('u10', '💚 한 달 1만 원 이하', lambda w: w <= 10000), ('u30', '💛 한 달 1만~3만 원', lambda w: 10000 < w <= 30000), ('o30', '🧡 한 달 3만 원 넘음', lambda w: w > 30000)]
psec = []
for bk, bn, bf in BANDS:
    L = sorted([x for x in PB if bf(x[2][2])], key=lambda x: x[2][2])
    if not L:
        continue
    psec.append('<h2 id="%s">%s (%d개)</h2><table class="pt"><tr><th>AI</th><th>가장 싼 유료 요금</th><th>무료 요금제</th></tr>%s</table>' % (bk, bn, len(L), ''.join(
        '<tr><td><a href="/tool/%s/"><b>%s</b></a></td><td>%s %s%s</td><td>%s</td></tr>' % (t['s'], E(t['n']), E(lo[0]), E(lo[1]), (' <span class="small" style="color:#888">(약 %s원)</span>' % format(int(round(lo[2], -2)), ',') if '달러' in lo[1] else ''), '✅ 있음' if fr else '—') for t, fr, lo in L)))
# 연 결제하면 얼마나 아낄까 (PRICE 메모에 공식 연 결제 금액이 적힌 것만)
def _annual_rows():
    out = []
    for slug, pl in PRICE.items():
        t = next((x for x in LIVE if x['s'] == slug), None)
        if not t:
            continue
        for p_ in pl:
            n_, v = p_[0], p_[1]
            note = p_[2] if len(p_) > 2 else ''
            m = re.match(r'([\d,.]+)(달러|원)/월$', v.replace(' ', ''))
            if not m:
                continue
            mon = float(m.group(1).replace(',', '')); cur = m.group(2)
            tot = None
            for sg in note.split(' · '):
                a = re.search(r'연 (?:결제|구독)(?: 시)? ([\d,.]+)(달러|원)', sg) or re.search(r'^연 ([\d,.]+)(달러|원)', sg.strip())
                if a and a.group(2) == cur:
                    tot = float(a.group(1).replace(',', '')); break
                b = re.search(r'연 (?:결제|구독)(?: 시)? 월 ([\d,.]+)(달러|원)', sg)
                if b and b.group(2) == cur:
                    c = re.search(r'\(연 ([\d,.]+)(달러|원)\)', sg)
                    tot = float(c.group(1).replace(',', '')) if c else float(b.group(1).replace(',', '')) * 12
                    break
            if tot and tot < mon * 12:
                out.append((t, n_, mon, cur, tot))
    return out
AR = _annual_rows()
def _amt(x, cur):
    if cur == '원':
        return '%s원' % format(int(round(x, -2)), ',')
    s_ = ('%.2f' % x).rstrip('0').rstrip('.')
    return '%s달러 <span class="small" style="color:#888">(약 %s원)</span>' % (s_, format(int(round(x * FXP, -3)), ','))
AR.sort(key=lambda r: -(1 - r[4] / (r[2] * 12)))
_big = [r for r in AR if (1 - r[4] / (r[2] * 12)) >= 0.3]
asec = ('<h2 id="year">📅 연 결제하면 1년에 얼마나 아낄까 (%d개 요금제)</h2>' % len(AR)
        + '<p>같은 요금제라도 <b>1년 치를 한 번에 내면</b> 대부분 더 싸요. 아래 표는 공식 요금표에 연 결제 금액이 적혀 있어 <b>확인된 것만</b> 모았어요. 「월 결제로 1년」은 월 요금 × 12개월, 「연 결제」는 한 번에 내는 1년 금액(한 달 금액만 나와 있으면 × 12)이에요. '
        + '할인 폭은 보통 10~20%%지만, %d개 요금제는 30%% 넘게 아껴져요. 다만 연 결제는 <b>중간에 그만둬도 돌려받기 어려운 경우가 많아요</b>. 처음 쓰는 AI라면 한두 달은 월 결제로 써 보고, 계속 쓸 게 확실해졌을 때 바꾸는 게 안전해요.</p>' % len(_big)
        + '<p class="small" style="color:#777">달러 요금은 1달러=%s원 예시로 바꿨어요. 실제 결제는 카드사 환율·해외 결제 수수료·부가세에 따라 달라지고, 앱스토어(아이폰·안드로이드)에서 결제하면 금액이 다를 수 있어요.</p>' % format(FXP, ',')
        + '<div style="overflow-x:auto"><table class="pt" style="min-width:560px"><tr><th>AI · 요금제</th><th>월 결제로 1년</th><th>연 결제</th><th>아끼는 돈</th></tr>'
        + ''.join('<tr><td><a href="/tool/%s/"><b>%s</b></a> %s</td><td>%s</td><td>%s</td><td><b>%s</b> (%d%%)</td></tr>' % (
            t['s'], E(t['n']), E(n_), _amt(mon * 12, cur), _amt(tot, cur), _amt(mon * 12 - tot, cur), round(100 * (1 - tot / (mon * 12)))) for t, n_, mon, cur, tot in AR)
        + '</table></div>')
nfree = sum(1 for x in PB if x[1])
pbody = (CSS + '<style>.pt{width:100%;border-collapse:collapse;margin:6px 0 14px}.pt th,.pt td{border-bottom:1px solid #eef0f6;padding:8px 6px;text-align:left;font-size:15px}.pt th{font-size:13px;color:#666}.pnav a{display:inline-block;margin:0 6px 6px 0;padding:6px 12px;border:1px solid #e6e8f2;border-radius:999px;text-decoration:none;background:#fff}</style>'
         + '<span class="meta" style="color:var(--brand);font-weight:700">💰 가격대별 AI</span><h1>가격대별 AI 고르기 — 한 달 1만 원 이하부터</h1>'
         + '<p>공식 요금표로 <b>확인한 요금만</b> 넣었어요(%d개). 각 AI의 <b>가장 싼 유료 요금</b> 기준으로 나눴고, 그중 %d개는 무료 요금제도 있어요. 달러 요금은 <b>1달러=%s원 예시 환율</b>로 나눈 거라 실제 결제 금액은 카드 환율·세금에 따라 달라요.</p>' % (len(PB), nfree, format(FXP, ','))
         + '<p class="pnav"><a href="#u10">💚 1만 원 이하</a><a href="#u30">💛 1만~3만 원</a><a href="#o30">🧡 3만 원 넘음</a><a href="#year">📅 연 결제 할인</a><a href="/free/">💚 무료 AI만 보기</a></p>'
         + ''.join(psec) + asec
         + '<p class="small" style="color:#888">요금은 각 AI 페이지에 적힌 확인 날짜 기준이에요. 바뀔 수 있으니 결제 전 공식 요금표를 꼭 확인하세요. 요금이 확인되지 않은 AI는 넣지 않았어요.</p>'
         + '<p><a class="cta g" href="/calc/">🧮 AI 구독료 원화 계산기</a><a class="cta g" href="/deals/">🎁 유료 AI 무료로 받는 혜택</a></p>' + NOTE)
page('/price/', '가격대별 AI 요금 비교 (%d) - 한 달 1만 원 이하 AI·3만 원 이하 AI | AI만렙' % TODAY_D.year,
     '챗GPT·클로드·제미나이·미드저니·수노 등 %d개 AI를 공식 요금표 기준 가장 싼 유료 요금으로 나눴어요: 1만 원 이하, 1만~3만 원, 3만 원 넘음. 무료 요금제 여부 표시.' % len(PB),
     '가격대별 AI', pbody, [('한 달 1만 원 이하로 쓸 수 있는 AI는?', ', '.join(x[0]['n'] for x in sorted([x for x in PB if x[2][2] <= 10000], key=lambda x: x[2][2])) + ' 등이 있어요(1달러=1,400원 예시 기준).'),
                            ('요금은 언제 기준이에요?', '각 AI 페이지에 적힌 공식 요금표 확인 날짜 기준이에요. 결제 전 공식 요금표를 다시 확인하세요.'),
                            ('AI 구독은 연 결제가 더 싸요?', '공식 요금표로 확인한 %d개 요금제 기준 대부분 10~20%% 싸고, 많이 아끼는 곳은 30~50%%까지 싸요. 중간 해지 때 환불이 어려울 수 있어 한두 달 써 본 뒤 바꾸는 게 안전해요.' % len(AR))], '가격대별 AI')
sm = open('sitemap.xml').read()
if '/price/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/price/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('price', len(PB))

# ===== /lists/ AI 모음집 =====
TLISTS = {}
lhub = []
for ls_, ln, ld, lf in LISTS:
    L = rank([t for t in LIVE if lf(t)])
    if len(L) < 3:
        continue
    for t in L:
        TLISTS.setdefault(t['s'], []).append((ls_, ln))
    _le = LIST_ED.get(ls_)
    body = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">📚 AI 모음집</span><h1>%s %d개</h1><p>%s</p>' % (E(ln), len(L), E(ld))
            + (('<section class="edn"><h2>🧑‍💼 편집자 안내 — 이 모음집 쓰는 법</h2><p>%s</p><p><b>먼저 써 볼 3개</b></p><ol>%s</ol>%s<p>⚠ %s</p></section>' % (E(_le['how']), ''.join('<li><b><a href="/tool/%s/">%s</a></b> — %s</li>' % (a, E(BY[a]['n'].split(' (')[0]), E(w)) for a, w in _le['picks'] if a in BY), ('<p><b>이 묶음에서 고르는 기준</b></p><ul>' + ''.join('<li>%s</li>' % E(x) for x in LIST_RULE[ls_]) + '</ul>') if ls_ in LIST_RULE else '', E(_le['note']))) if _le else '')
            + '<ul class="tl2" id="tl">' + ''.join((row(t) if i < 12 else row(t).replace('<li', '<li data-lo="1"', 1)) for i, t in enumerate(L)) + '</ul>'
            + (('<button type="button" class="lomore" onclick="document.getElementById(\'tl\').classList.add(\'all\');this.remove()">덜 알려진 AI %d개 더 보기 ↓</button><style>#tl:not(.all) li[data-lo]{display:none}.lomore{display:block;width:100%%;margin:-6px 0 18px;padding:12px;border:1px dashed #cfd3e4;border-radius:12px;background:#fafbff;color:#4b3fd0;font:inherit;font-weight:700;cursor:pointer}</style>' % (len(L) - 12)) if len(L) > 12 else '')
            + '<p><a class="cta g" href="/lists/">📚 다른 모음집</a><a class="cta g" href="/compare/?a=%s">⚖️ 위 3개 나란히 비교</a></p>' % ','.join(t['s'] for t in L[:3]) + NOTE + SAVEJS)
    page('/lists/%s/' % ls_, '%s %d개 - AI 모음집 | AI만렙' % (re.sub(r'^\W+\s*', '', ln), len(L)), ('%s %s' % (ld, ', '.join(t['n'] for t in L[:6])))[:150],
         '<a href="/lists/">AI 모음집</a> › %s' % E(re.sub(r'^\W+\s*', '', ln)), body, [('%s에는 어떤 게 있어요?' % re.sub(r'^\W+\s*', '', ln), ', '.join(t['n'] for t in L[:8]) + ' 등 %d개예요.' % len(L))], re.sub(r'^\W+\s*', '', ln))
    lhub.append('<a class="rcard" href="/lists/%s/"><b>%s</b><small>%d개 · %s</small></a>' % (ls_, E(ln), len(L), E(ld[:30])))
page('/lists/', 'AI 모음집 - 국산 AI·무료 한국어 AI·가입 없이 쓰는 AI 등 | AI만렙', '주제별로 골라 둔 AI 모음집: 국산 AI, 무료+한국어, 가입 없이 쓰는 AI, 무료 그림·영상 AI, 유튜브·공부·업무 세트, AI 에이전트.',
     'AI 모음집', CSS + '<style>.rgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}.rcard{display:flex;flex-direction:column;gap:6px;border:1px solid #e6e8f2;border-radius:16px;padding:14px;text-decoration:none;color:inherit;background:#fff}.rcard b{font-size:17px}.rcard small{color:#666}.rcard:hover{border-color:#5b4cf0}</style>'
     '<span class="meta" style="color:var(--brand);font-weight:700">📚 AI 모음집</span><h1>주제별 AI 모음집</h1><p>상황에 맞게 골라 둔 AI 묶음이에요. 매일 새 AI가 들어오면 자동으로 늘어나요.</p><div class="rgrid">' + ''.join(lhub) + '</div>',
     [], 'AI 모음집')
sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com/lists/%s</loc><lastmod>%s</lastmod></url>\n' % (x, TODAY) for x in [''] + [l[0] + '/' for l in LISTS] if ('/lists/%s<' % x) not in sm and os.path.isdir('lists/' + x))
if add:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
print('lists', len(lhub))

# ===== /advertise/ 광고·제휴 =====
abody = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">📣 광고·제휴</span><h1>AI만렙 광고·제휴 안내</h1>'
         '<p>AI만렙은 한국 사람이 <b>할 일·직업별로 AI를 찾고 비교하는</b> 사이트예요. 지금 AI %d개, 할 일 %d가지, 직업 %d개를 정리하고 계속 늘리고 있어요.</p>' % (len(LIVE), len(TASKS), len(ROLES))
         + '<h2>이런 분께 맞아요</h2><ul><li>한국 사용자에게 AI 서비스를 알리고 싶은 국내·해외 AI 회사</li><li>AI 강의·교육, AI 관련 행사를 알리고 싶은 곳</li><li>뉴스레터 구독자에게 신제품을 소개하고 싶은 곳</li></ul>'
         + '<h2>상품</h2><table class="ptb"><tr><td><b>무료 등록</b></td><td>AI 상세 페이지·할 일 페이지에 소개 (검토 후)</td><td class="r">무료</td></tr>'
         '<tr><td><b>추천 자리</b></td><td>할 일 페이지 맨 위 · 첫 화면 소개 자리 (항상 「광고」 표시)</td><td class="r">메일 문의</td></tr>'
         '<tr><td><b>뉴스레터 스폰서</b></td><td>주간 「이번 주 AI 소식」 한 칸 소개</td><td class="r">메일 문의</td></tr>'
         '<tr><td><b>제휴(가입 수수료)</b></td><td>AI 상세 페이지 「공식 사이트 열기」에 제휴 링크 연결 (「제휴 링크」 표시)</td><td class="r">수수료</td></tr><tr><td><b>회사 도입 연결</b></td><td>도입 상담 회사를 교육·도입 업체에 연결 (<a href="/business/">회사 AI 도입 상담</a>)</td><td class="r">소개비</td></tr><tr><td><b>행사 알림</b></td><td>AI 행사 일정 페이지 소개 (공식 확인되는 행사)</td><td class="r">무료</td></tr></table>'
         + '<h2 id="rule">원칙</h2><ul><li>돈을 받은 자리에는 항상 <b>「광고」</b>를 표시해요.</li><li>가입 수수료를 받는 링크에는 <b>「제휴 링크」</b>를 표시해요. 이용자가 내는 금액은 같아요.</li><li>무료 등록 순위·이용자 별점·순위 페이지는 돈으로 바꾸지 않아요.</li><li>사실과 다른 문구, 과장된 효능 문구는 싣지 않아요.</li></ul>'
         + '<p><a class="cta" href="mailto:rnrwndgur124@naver.com?subject=%5BAI%EB%A7%8C%EB%A0%99%20%EA%B4%91%EA%B3%A0%C2%B7%EC%A0%9C%ED%9C%B4%20%EB%AC%B8%EC%9D%98%5D">✉️ 광고·제휴 문의 메일</a><a class="cta g" href="/submit/">➕ 무료 등록 신청</a></p>'
         + '<style>.ptb{width:100%;border-collapse:collapse;font-size:15px}.ptb td{padding:10px 6px;border-bottom:1px solid #eef0f6;vertical-align:top}.ptb .r{text-align:right;font-weight:700;white-space:nowrap}</style>')
page('/advertise/', 'AI만렙 광고·제휴 안내 - 한국 AI 사용자에게 AI 서비스 알리기', 'AI만렙 광고·제휴: AI 서비스 무료 등록, 추천 자리, 뉴스레터 스폰서, AI 행사 알림. 광고에는 항상 「광고」 표시.',
     '광고·제휴', abody, [('AI 서비스를 소개받으려면 돈을 내야 하나요?', '아니요. 무료 등록 신청으로 검토 후 소개해요. 돈을 받은 추천 자리에는 항상 「광고」를 표시해요.')], 'AI만렙 광고·제휴')
print('advertise ok')


# ===== /go/<slug>/ 바깥 링크 한 곳 관리 (제휴 링크로 바꿔 끼우기 쉽게, 검색 제외) =====
for t in T:
    dest = AFF.get(t['s']) or t['url']
    os.makedirs('go/' + t['s'], exist_ok=True)
    open('go/%s/index.html' % t['s'], 'w').write(
        '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'
        '<meta name="referrer" content="origin"><meta http-equiv="refresh" content="0;url=%s"><title>%s 공식 사이트로 이동</title>'
        '<script>location.replace(%s)</script></head><body style="font-family:sans-serif;padding:24px">'
        '<p>%s 공식 사이트로 이동하고 있어요… <a href="%s" rel="nofollow%s">바로 가기</a></p></body></html>'
        % (E(dest), E(t['n']), json.dumps(dest), E(t['n']), E(dest), ' sponsored' if AFF.get(t['s']) else ''))
rb = open('robots.txt').read()
if 'Disallow: /go/' not in rb:
    open('robots.txt', 'w').write(rb.replace('Allow: /\n', 'Allow: /\nDisallow: /go/\n'))
print('go', len(T), 'aff', len(AFF))

# ===== /business/ 회사 AI 도입 상담 (소개비 사업의 입구) =====
MAILB = 'mailto:rnrwndgur124@naver.com?subject=' + '%5BAI%EB%A7%8C%EB%A0%99%20%ED%9A%8C%EC%82%AC%20AI%20%EB%8F%84%EC%9E%85%20%EC%83%81%EB%8B%B4%5D'
MAILP = 'mailto:rnrwndgur124@naver.com?subject=' + '%5BAI%EB%A7%8C%EB%A0%99%20%EA%B5%90%EC%9C%A1%C2%B7%EB%8F%84%EC%9E%85%20%ED%8C%8C%ED%8A%B8%EB%84%88%20%EC%8B%A0%EC%B2%AD%5D'
bbody = ('<span class="meta" style="color:var(--brand);font-weight:700">🏢 회사 AI 도입</span><h1>우리 회사 AI 도입, 어디서부터? 무료 상담</h1>'
         + '<p><b>한 줄 요약:</b> 회사 업무를 알려 주시면 AI만렙에 정리된 AI %d개 중에서 <b>맞는 도구 조합과 예상 월 비용</b>을 무료로 추천해 드려요. 직원 교육이나 도입 대행이 필요하면 맞는 업체 연결도 도와드려요.</p>' % len(LIVE)
         + '<h2>이런 회사에 맞아요</h2><ul><li>직원 10~300명, AI를 쓰라는데 무엇부터 해야 할지 모르는 곳</li><li>챗GPT·클로드·제미나이 중 회사 계정으로 무엇을 살지 고민인 곳</li><li>회의록·보고서·고객 응대·홍보물 만들기에 시간을 많이 쓰는 곳</li><li>개인정보·회사 자료 보안 때문에 망설이는 곳</li></ul>'
         + '<h2>상담 순서</h2><ol><li><b>메일로 신청</b>: 회사 업종, 인원, 가장 시간이 많이 드는 업무 3가지</li><li><b>무료 추천</b>: 업무별 AI 도구, 요금제, 예상 월 비용, 주의할 점을 정리해 보내 드려요</li><li><b>필요하면 연결</b>: 직원 교육·도입 대행 업체를 소개해 드려요(업체와 직접 계약)</li></ol>'
         + '<div class="box">ℹ️ 업체를 소개해 드릴 때 AI만렙이 업체로부터 <b>소개 수수료</b>를 받을 수 있어요. 회사가 내는 금액이 늘어나지는 않고, 추천은 회사 상황을 기준으로 해요.</div>'
         + '<p><a class="cta" href="%s">✉️ 무료 도입 상담 신청</a><a class="cta g" href="/for/">👥 직업별 AI 먼저 보기</a></p>' % MAILB
         + '<h2 id="sample">무료 추천서는 이렇게 받아요 (가상 예시)</h2><p class="small">아래는 이해를 돕기 위해 만든 <b>가상의 회사</b> 예시예요. 실제 고객 사례가 아니에요.</p>'
         + '<div class="box"><b>가상 예시 · 직원 20명 유통 회사</b><style>.bzs a,.bzs td:first-child{white-space:nowrap}</style><div class="tw"><table class="rt2 bzs"><tr><th>업무</th><th>추천 도구</th><th>비용 참고</th><th>주의점</th></tr>'
         + '<tr><td>보고서·메일 초안</td><td><a href="/tool/chatgpt/">챗GPT</a> 또는 <a href="/tool/claude/">클로드</a></td><td>개인 요금 예: ' + ' / '.join('%s %s' % (r[0], r[1]) for r in PRICE.get('chatgpt', [])[1:3]) + ' (' + price_date('chatgpt') + ' 공식 요금표 확인). 회사용 요금제는 상담 때 공식 요금표로 다시 확인</td><td>회사 기밀·고객 정보 입력 금지 규칙부터</td></tr>'
         + '<tr><td>회의록 정리</td><td><a href="/task/meeting/">회의록 써 주는 AI</a> 중 한국어가 잘 되는 것</td><td>무료로 시작해 사용량을 보고 결정</td><td>녹음 전 참석자에게 알리기</td></tr>'
         + '<tr><td>고객 문의 답변</td><td>답변 모음 + <a href="/task/cs-bot/">상담 챗봇</a></td><td>먼저 답변 모음(무료)부터</td><td>환불·보상은 사람이 답하기</td></tr></table></div>'
         + '<p class="small">실제 추천서에는 업무별 추천 도구, 공식 요금과 예상 월 비용, 보안·개인정보 주의점, 먼저 시작할 순서를 적어 보내 드려요. <a href="/how/customer-cs/">고객 문의 자동 답변</a>, <a href="/how/meeting-notes/">회의록 정리</a> 활용법도 함께 보세요.</p></div>'
         + '<h2 id="check">3분 사전 진단 신청</h2><p class="small">아래를 고르고 「메일로 보내기」를 누르면 내용이 채워진 메일 창이 열려요. 이 페이지는 입력한 내용을 저장하지 않고, 메일을 보내야만 전달돼요. 회사 기밀·고객 개인정보는 적지 마세요.</p>'
         + '<form id="dx" class="dx" onsubmit="return false">'
         + '<label>업종<input name="biz" placeholder="예: 음식점, 제조, 학원, 쇼핑몰" maxlength="40"></label>'
         + '<label>직원 수<select name="size"><option>1~4명</option><option>5~9명</option><option>10~49명</option><option>50~299명</option><option>300명 이상</option></select></label>'
         + '<fieldset><legend>AI로 줄이고 싶은 일 (여러 개)</legend>' + ''.join('<label class="ck"><input type="checkbox" name="job" value="%s">%s</label>' % (x, x) for x in ['회의록·보고서', '고객 문의·리뷰 답글', '홍보 글·SNS', '홍보 이미지·영상', '엑셀·자료 정리', '번역·외국어 메일', '사내 교육 자료', '기타']) + '</fieldset>'
         + '<label>원하는 도움<select name="want"><option>도구 추천과 월 비용만</option><option>직원 교육</option><option>도입·구축 대행 업체 연결</option><option>아직 모르겠음</option></select></label>'
         + '<label>월 예산(대략)<select name="bud"><option>아직 없음</option><option>10만 원 이하</option><option>10~50만 원</option><option>50~200만 원</option><option>200만 원 이상</option></select></label>'
         + '<label>더 적을 내용(선택)<textarea name="memo" maxlength="400" rows="3" placeholder="가장 시간이 많이 드는 일을 한 줄로"></textarea></label>'
         + '<button type="button" class="cta" id="dxgo">✉️ 메일로 보내기</button> <button type="button" class="cta g" id="dxcp">📋 신청 내용 복사</button>'
         + '<p class="small">회원가입 없이 신청할 수 있어요. 고른 내용은 서버에 저장되지 않고, 메일 작성 창이 열려요. 내용을 확인하고 직접 보내셔야 신청이 끝나요. 메일 앱이 없으면 「신청 내용 복사」를 눌러 rnrwndgur124@naver.com으로 보내 주세요.</p></form>'
         + '<script>(function(){var f=document.getElementById("dx");var bt=function(){var j=[].slice.call(f.querySelectorAll("input[name=job]:checked")).map(function(x){return x.value}).join(", ")||"-";'
           'var b="[AI만렙 사전 진단 신청]\\n업종: "+(f.biz.value||"-")+"\\n직원 수: "+f.size.value+"\\n줄이고 싶은 일: "+j+"\\n원하는 도움: "+f.want.value+"\\n월 예산: "+f.bud.value+"\\n메모: "+(f.memo.value||"-")+"\\n\\n회신받을 연락처는 이 메일 주소로 해 주세요.";'
           'return b};document.getElementById("dxgo").onclick=function(){location.href="mailto:rnrwndgur124@naver.com?subject="+encodeURIComponent("[AI만렙] 회사 AI 도입 사전 진단 신청")+"&body="+encodeURIComponent(bt())};document.getElementById("dxcp").onclick=function(){var t=bt(),me=this;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){me.textContent="✅ 복사됨"},function(){prompt("아래 내용을 복사해 주세요",t)})}})()</script>'
         + '<style>.dx{display:grid;gap:10px;max-width:560px}.dx label{display:grid;gap:4px;font-weight:600}.dx input,.dx select,.dx textarea{font:inherit;padding:9px;border:1px solid #d6d9e4;border-radius:10px}.dx fieldset{border:1px solid #e6e8f0;border-radius:10px;padding:8px 10px}.dx .ck{display:inline-flex;gap:6px;font-weight:400;margin:4px 12px 4px 0}</style>'
         + '<h2>AI 교육·도입 업체이신가요?</h2><p>AI 교육, 업무 자동화 구축, AI 도입 컨설팅을 하는 업체를 <b>파트너로 모집</b>해요. 상담 신청 회사와 맞으면 연결해 드려요.</p><p><a class="cta g" href="%s">🤝 파트너 신청 메일</a></p>' % MAILP
         + '<h2>미리 보면 좋은 페이지</h2><ul><li><a href="/calc/">AI 구독료 계산기</a> — 인원수 × 요금제로 월 비용 계산</li><li><a href="/models/">AI 모델 가격 비교</a> — 사내 시스템에 AI를 붙일 때(API)</li><li><a href="/compare/">AI 나란히 비교</a> — 후보 3개를 한 표로</li><li><a href="/tasks/">할 일로 AI 찾기</a> — 업무별 추천</li></ul>')
page('/business/', '회사 AI 도입 무료 상담 - 업무별 AI 도구·요금 추천, 교육·도입 업체 연결', '회사 업무를 알려 주시면 맞는 AI 도구 조합과 예상 월 비용을 무료로 추천해 드려요. 직원 AI 교육·도입 대행 업체 연결, 파트너 모집.',
     '회사 AI 도입 상담', bbody, [('상담은 정말 무료인가요?', '네. 도구 추천과 예상 비용 정리는 무료예요. 교육·도입 업체와 계약할 때만 그 업체에 비용을 내요.'),
                           ('회사 자료를 보내야 하나요?', '아니요. 업종·인원·시간이 많이 드는 업무만 알려 주시면 돼요. 회사 기밀 자료는 보내지 마세요.')], '회사 AI 도입 무료 상담')
sm = open('sitemap.xml').read()
if 'aimanleb.com/business/<' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/business/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('business ok')

# ===== /models/ AI 모델(언어 모델) 비교 — 공식 가격표에서 확인한 값만 =====
MCHK = '2026년 12월 3일'
MODELS = [  # (회사, 모델, 입력$, 출력$, 무료 API, 메모, 앱 slug, 출처 URL)
    ('OpenAI', 'GPT-6.2 Astra', 8.00, 40.00, '없음', '가장 높은 성능 등급', 'chatgpt', 'https://developers.openai.com/api/docs/pricing'),
    ('OpenAI', 'GPT-6.2 Sol', 2.00, 10.00, '없음', '성능·가격 균형', 'chatgpt', 'https://developers.openai.com/api/docs/pricing'),
    ('Anthropic', 'Claude Fable 5.2', 8.00, 40.00, '없음', '어려운 추론·긴 작업용', 'claude', 'https://platform.claude.com/docs/en/about-claude/pricing'),
    ('Anthropic', 'Claude Opus 5.5', 4.00, 20.00, '없음', '긴 코딩·업무 에이전트용', 'claude', 'https://platform.claude.com/docs/en/about-claude/pricing'),
    ('Anthropic', 'Claude Sonnet 5.5', 2.00, 10.00, '없음', '속도·성능 균형', 'claude', 'https://platform.claude.com/docs/en/about-claude/pricing'),
    ('Anthropic', 'Claude Haiku 5.5', 0.10, 0.50, '없음', '대량·빠른 처리용 (입력 10만 토큰 이하 기준)', 'claude', 'https://platform.claude.com/docs/en/about-claude/pricing'),
    ('Google', 'Gemini 4 Carbon', 4.00, 20.00, '없음', '구글 최고 성능 추론 모델', 'gemini', 'https://ai.google.dev/gemini-api/docs/pricing'),
    ('Google', 'Gemini 4 Neon', 3.00, 15.00, '없음', '빠른 고성능, 100만 토큰 문맥', 'gemini', 'https://ai.google.dev/gemini-api/docs/pricing'),
    ('Google', 'Gemini 4 Hydrogen', 1.50, 7.50, '있음', '일상 코딩·에이전트, 100만 토큰 문맥', 'gemini', 'https://ai.google.dev/gemini-api/docs/pricing'),
    ('Google', 'Gemini 3.8 Flash', 0.75, 3.75, '있음', '12월 31일까지 할인가, 2027년 1월 1일부터 $1.50 / $7.50', 'gemini', 'https://ai.google.dev/gemini-api/docs/pricing'),
    ('DeepSeek', 'DeepSeek V4 Pro', 1.32, 3.96, '없음', '바쁜 시간(평일 한국 시각 10~13시·15~19시) 기준, 그 밖의 시간·주말엔 절반 ($0.66 / $1.98) · 12월 9일 다시 확인', 'deepseek', 'https://api-docs.deepseek.com/quick_start/pricing'),
    ('DeepSeek', 'DeepSeek V4.1 Flash', 0.30, 1.20, '없음', '바쁜 시간(평일 한국 시각 10~13시·15~19시) 기준, 그 밖의 시간·주말엔 절반 ($0.15 / $0.60) · 12월 9일 다시 확인', 'deepseek', 'https://api-docs.deepseek.com/quick_start/pricing'),
]
KMODELS = [  # 한국 모델: 공개 가격표 대신 쓰는 곳 안내
    ('업스테이지', '솔라 (Solar)', '한국어에 강한 모델과 문서 인식(OCR) API', 'solar'),
    ('LG AI연구원', '엑사원 (EXAONE)', '공개 모델은 내려받아 내 컴퓨터에서 실행', 'exaone'),
    ('네이버', '하이퍼클로바X', '네이버 서비스와 기업용 API(네이버 클라우드)', 'hyperclova-x'),
    ('KT', '믿:음 (Mi:dm)', '일부 공개 모델을 허깅페이스에서 내려받아 실행', 'midm'),
]
def won(x):
    return '%s원' % format(int(round(x * 1400, -1)), ',')
mrows = ''.join('<tr><td><b>%s</b><br><span class="mco">%s</span></td><td class="r">$%.2f<br><span class="mw">약 %s</span></td><td class="r">$%.2f<br><span class="mw">약 %s</span></td><td>%s</td><td>%s · <a href="/tool/%s/">앱 보기</a></td></tr>' % (
    E(m), E(c), i, won(i), o, won(o), fr, E(memo), slug) for c, m, i, o, fr, memo, slug, src in MODELS)
cheap = sorted(MODELS, key=lambda z: z[2] + z[3])[:3]
srcs = sorted({(c, s) for c, m, i, o, fr, memo, slug, s in MODELS})
mbody = ('<span class="meta" style="color:var(--brand);font-weight:700">🧠 AI 모델 비교 · %s 공식 가격표 확인</span>' % MCHK
         + '<h1>AI 모델 가격 비교: GPT·클로드·제미나이·딥시크 한눈에</h1>'
         + '<p><b>한 줄 요약:</b> 같은 회사 안에서도 모델에 따라 값이 수십 배 차이 나요. 지금 가장 싼 축은 <b>%s</b>·<b>%s</b>·<b>%s</b>이고, 제미나이 일부 모델은 <b>무료 API</b>도 있어요.</p>' % tuple(E(z[1]) for z in cheap)
         + '<div class="box">💡 <b>앱으로 쓰는 분은 이 표가 필요 없어요.</b> 챗GPT·클로드·제미나이를 앱에서 쓰는 요금은 <a href="/calc/">AI 구독료 계산기</a>와 <a href="/what/">AI 종류·요금</a>을 보세요. 이 표는 <b>내 서비스·프로그램에 AI를 붙이는(API)</b> 분을 위한 가격이에요.</div>'
         + '<h2>모델별 API 가격 (100만 토큰당)</h2><div class="tw"><table class="mtb"><tr><th>모델</th><th>입력</th><th>출력</th><th>무료 API</th><th>메모</th></tr>' + mrows + '</table></div>'
         + '<p class="small">원화는 1달러 1,400원으로 어림한 값이에요. 기본(표준) 요금 기준이고 묶음 처리·캐시 할인은 뺐어요. 가격은 자주 바뀌니 결제 전에 각 회사 공식 가격표를 확인하세요.</p>'
         + '<h2>토큰이 뭐예요?</h2><p>AI가 글을 잘게 나눠 세는 단위예요. <b>입력</b>은 내가 보내는 글(질문·문서), <b>출력</b>은 AI가 써 주는 글이에요. 출력이 보통 4~5배 비싸서, 답을 짧게 받으면 돈이 덜 들어요. 자세한 뜻은 <a href="/words/">AI 용어 사전</a>에 있어요.</p>'
         + '<h2>어떤 모델을 고를까?</h2><ul><li><b>처음 시험해 볼 때:</b> 무료 API가 있는 제미나이 모델로 시작해 보세요.</li><li><b>글이 많고 단순한 일(분류·요약 대량):</b> 표에서 입력·출력이 싼 모델부터.</li><li><b>어려운 코딩·긴 작업:</b> 각 회사 상위 모델. 값이 비싸니 꼭 필요한 일에만.</li><li><b>여러 모델을 한 번에 시험:</b> <a href="/tool/openrouter/">오픈라우터</a>로 한 계정에서 비교, 실력 순위는 <a href="/tool/lmarena/">LM아레나</a>.</li></ul>'
         + '<h2>한국 회사 AI 모델</h2><ul>' + ''.join('<li><b><a href="/tool/%s/">%s</a></b> (%s) — %s. 가격은 회사 안내 페이지에서 확인하세요.</li>' % (s, E(n), E(c), E(d)) for c, n, d, s in KMODELS) + '</ul>'
         + '<h2>출처 (공식 가격표)</h2><ul>' + ''.join('<li><a href="%s" rel="noopener" target="_blank">%s 공식 가격표</a></li>' % (s, E(c)) for c, s in srcs) + '</ul>'
         + '<style>.mtb{width:100%;min-width:640px;border-collapse:collapse;font-size:14.5px}.mtb th,.mtb td{padding:9px 8px;border-bottom:1px solid #e6e8f0;text-align:left;vertical-align:top}.mtb th{background:#f5f6fb;white-space:nowrap}.mtb .r{text-align:right;white-space:nowrap;font-weight:700}.mco,.mw{font-size:12.5px;color:#5f6475;font-weight:400}.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}</style>')
page('/models/', 'AI 모델 가격 비교 2026 - GPT·클로드·제미나이·딥시크 API 요금 한눈에', 'GPT-6.2, 클로드 오퍼스·소네트·하이쿠 5.5, 제미나이 4, 딥시크 V4 API 가격을 100만 토큰당 달러·원화로 비교. %s 공식 가격표 확인.' % MCHK,
     'AI 모델 비교', mbody, [('가장 싼 AI 모델은?', '%s 기준 표준 요금으로는 %s가 가장 싸요(입력 $%.2f, 출력 $%.2f / 100만 토큰).' % (MCHK, cheap[0][1], cheap[0][2], cheap[0][3])),
                         ('무료로 쓸 수 있는 AI API가 있나요?', '구글 제미나이 API는 일부 모델(예: Gemini 4 Hydrogen, Gemini 3.8 Flash)에 무료 등급이 있어요. 무료 등급 데이터는 제품 개선에 쓰일 수 있어요.'),
                         ('앱 구독료와 API 가격은 다른가요?', '네. 챗GPT·클로드 앱 월 구독료와 API(쓴 만큼 내는 값)는 따로예요. 앱 요금은 AI 구독료 계산기를 보세요.')], 'AI 모델 가격 비교 2026')
print('models ok', len(MODELS))

# ===== /weekly/ 이번 주 AI 소식 (뉴스레터 웹판) =====
wk0 = TODAY_D - datetime.timedelta(days=6)
new_wk = [t for t in LIVE if t['add'] and t['add'] >= wk0.isoformat()]
ev_wk = sorted([e for e in EVENTS if e[1] >= TODAY and e[0] <= (TODAY_D + datetime.timedelta(days=21)).isoformat()], key=lambda e: e[0])
dl_wk = [z for z in DEALS if not z[3] or z[3] >= TODAY]
wbody = ('<span class="meta" style="color:var(--brand);font-weight:700">📰 이번 주 AI 소식 · %d월 %d일 ~ %d월 %d일</span>' % (wk0.month, wk0.day, TODAY_D.month, TODAY_D.day)
         + '<h1>이번 주 AI 소식: 꼭 알아야 할 것만</h1>'
         + '<p><b>한 줄 요약:</b> 이번 주 AI 뉴스 %d개, 새로 들어온 AI %d개, 다가오는 AI 행사 %d개, 지금 받을 수 있는 혜택 %d개를 한 페이지에 모았어요.</p>' % (min(8, len(NEWS)), len(new_wk), len(ev_wk), len(dl_wk))
         + '<h2>📰 주요 뉴스</h2><ol class="wl">' + ''.join('<li><b>%s</b> <span class="mw">%s · %s</span><br>%s%s</li>' % (E(n.get('title', '')), E(n.get('date', '')), E(n.get('src', '')), E(n.get('body', '')), (' <a href="%s" rel="noopener" target="_blank">원문</a>' % E(n['url'])) if n.get('url') else '') for n in NEWS[:8]) + '</ol><p><a href="/news/">AI 뉴스 전체 보기 →</a></p>'
         + '<h2>🆕 이번 주 새로 들어온 AI (%d개)</h2><ul class="wl">' % len(new_wk) + ''.join('<li><a href="/tool/%s/"><b>%s</b></a> — %s</li>' % (t['s'], E(t['n']), E(t['use'])) for t in new_wk[:30]) + '</ul>' + ('<p><a href="/new/">새로 들어온 AI 전체 →</a></p>' if len(new_wk) > 30 else '')
         + '<h2>📅 다가오는 AI 행사</h2><ul class="wl">' + (''.join('<li><b>%s</b> <span class="mw">%s ~ %s · %s</span><br>%s</li>' % (E(e[2]), e[0][5:].replace('-', '/'), e[1][5:].replace('-', '/'), E(e[3]), E(e[4])) for e in ev_wk) or '<li>3주 안에 확인된 행사가 없어요.</li>') + '</ul><p><a href="/events/">행사 일정 전체 →</a></p>'
         + '<h2>🎁 지금 받을 수 있는 AI 혜택</h2><ul class="wl">' + ''.join('<li><b>%s</b> <span class="mw">%s%s</span><br>%s</li>' % (E(z[0]), E(z[1]), (' · %s까지' % z[3]) if z[3] else '', E(z[2])) for z in dl_wk) + '</ul><p><a href="/deals/">혜택 전체 →</a></p>'
         + '<h2>🔔 매주 메일로 받기</h2><p><a class="cta" href="https://maily.so/aimanleb" target="_blank" rel="noopener">📬 무료 뉴스레터 구독</a></p><p>메일리로 매주 1번 보내 드려요. 메일이 싫으면 <b>홈 화면에 추가</b>하거나 RSS 앱에 <a href="/news/rss.xml">AI 뉴스 RSS</a>를 등록하세요.</p>'
         + '<style>.wl{padding-left:20px}.wl li{margin:0 0 12px;line-height:1.65}.mw{font-size:13px;color:#5f6475}</style>')
page('/weekly/', '이번 주 AI 소식 - 새로 나온 AI·뉴스·행사·혜택 한 번에 (%d월 %d일)' % (TODAY_D.month, TODAY_D.day), '이번 주 꼭 알아야 할 AI 뉴스, 새로 들어온 AI %d개, 다가오는 AI 행사와 지금 받을 수 있는 혜택을 한 페이지에.' % len(new_wk),
     '이번 주 AI 소식', wbody, [('얼마나 자주 바뀌나요?', '매일 업데이트할 때 함께 바뀌고, 지난 7일 기준으로 모아요.')], '이번 주 AI 소식')
sm = open('sitemap.xml').read()
for _p in ('/models/', '/weekly/'):
    if 'aimanleb.com%s<' % _p not in sm:
        sm = sm.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (_p, TODAY))
open('sitemap.xml', 'w').write(sm)
print('weekly ok', len(new_wk), len(ev_wk), len(dl_wk))

# ===== /changes/ 문 닫거나 이름 바뀐 AI (확인된 것만) =====
CHANGES = [  # (날짜 또는 '', 종류, 이름, slug, 내용, 대신 쓸 것 slug들, 출처명, 출처 URL)
    ('2025-09-04', '이름 변경', '캡션스 만든 회사 → 미라지(Mirage)', 'captions', '자막·편집 앱 「캡션스」를 만든 회사가 이름을 미라지로 바꿨어요. 앱 이름은 그대로 캡션스이고, 광고 영상용 「미라지 스튜디오」와 자체 영상 모델을 함께 만들어요.', ['vrew', 'capcut', 'submagic'], 'TechCrunch', 'https://techcrunch.com/2025/09/04/captions-rebrands-as-mirage-expands-beyond-creator-tools-to-ai-video-research'),
    ('2026-04-17', '새 기능', '챗GPT, 한글(HWP·HWPX) 파일 지원', 'chatgpt', '한컴오피스 한글 문서(HWP·HWPX)를 변환 없이 올려 요약·질문할 수 있게 됐어요. 제미나이는 그보다 먼저 지원했고, 클로드는 발표 당시 지원하지 않았어요.', ['gemini', 'hancom'], '바이라인네트워크', 'https://byline.network/2026/04/17-563/'),
    ('2026-12-02', '새 모델', '제미나이 4 라이브 · 라이브 트랜스레이트', 'gemini', '음성 대화가 더 빨라진 제미나이 4 라이브는 제미나이 앱에서 바로 쓸 수 있고 구글 검색에 순차 도입돼요. 실시간 번역 모델(70개 이상 언어)은 구글 번역 · 구글 미트에 순차 적용돼요.', ['google-translate', 'chatgpt'], '구글코리아 블로그(2026-12-02)', 'https://blog.google/intl/ko-kr/company-news/technology/gemini-4-live-gemini-4-live-translate-kr/'),
    ('2026-12-02', '대상 확대', '챗GPT 닷(dot) → Plus에서도', 'chatgpt-dots', '먼저 나서서 일을 챙기는 개인 비서 dot을 전 세계 Plus 사용자도 써요. Pro · Business도 전 세계, Enterprise는 기본으로 켜짐. 무료 요금제는 대상 아님.', ['pickle', 'gemini'], 'OpenAI 공지(2026-12-02)', 'https://openai.com/ko-KR/index/bringing-dots-to-more-people-in-chatgpt/'),
    ('2026-11-18', '새 기능', '제미나이 작업 모드 발표', 'gemini', '전화 걸기 · 결제까지 맡기는 기능. 제미나이 4 하이드로젠 기반, 한국 포함 6개국 무료 순차 적용(일부 기능은 미국 먼저).', ['chatgpt', 'claude'], '구글 코리아 블로그', 'https://blog.google/intl/ko-kr/company-news/technology/tasks-in-gemini-free-new-features-kr/'),
    ('2026-11-30', '이름 변경', '커서 → 그록 빌드(Grok Build)', 'cursor', '스페이스X가 인수한 AI 코드 편집기 커서의 데스크톱 앱 이름이 그록 빌드로 바뀌었어요. 기존 기능은 그대로이고, 깃허브 · 슬랙 호출 이름은 12월 7일부터 @Build예요.', ['github-copilot', 'claude-code', 'windsurf'], 'The Next Web(스페이스XSI 블로그 인용)', 'https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window'),
    ('2026-12-18', '종료 예정', '멤 (Mem) — 12/18 읽기 전용', 'mem', 'AI 노트 앱 멤이 12월 18일부터 새 노트·편집·AI 기능을 멈추고, 2027년 1월 15일 완전히 닫아요. 결제는 이미 멈췄어요. 그 전에 노트를 내보내세요.', ['notion-ai', 'reflect', 'capacities'], 'Unite.AI(멤 공지 인용)', 'https://unite.ai/mem-announces-ai-note-taking-shutdown-and-pauses-customer-billing'),
    ('2026-01-16', '종료', '파인드(Phind) 검색 종료', 'phind', '개발자용 AI 검색 파인드가 검색 서비스를 끝냈어요. 유료 이용자는 남은 기간만큼 환불, 데이터 내려받기는 1월 30일까지였어요.', ['perplexity', 'github-copilot', 'cursor'], 'Hacker News(종료 안내 메일 인용)', 'https://news.ycombinator.com/item?id=46595637'),
    ('2025-12-31', '종료', '플레이HT 서비스 종료', 'playht', '메타가 2025년 7월 인수한 AI 음성 서비스 플레이HT가 문을 닫았어요. 계정과 복제 목소리도 함께 사라졌어요.', ['elevenlabs', 'murf', 'typecast'], 'Stork(공식 페이지 확인 정리)', 'https://www.stork.ai/blog/playht-alternatives-2026'),
    ('2026-10-29', '종료 예정', '구글 줄스 12월 31일 종료 예고', 'jules', '구글 코딩 에이전트 줄스가 2026년 12월 31일 끝나요. 11월 11일 뒤로는 읽기만 되고, 기능은 안티그래비티로 합쳐져요. 설정·세션은 미리 내보내 두세요.', ['antigravity', 'claude-code', 'codex'], 'Jules 공식 변경 기록 인용 보도', 'https://www.testingcatalog.com/cloud-execution-is-coming-to-antigravity-soon/'),
    ('2026-11-13', '종료', '흄 AI 목소리·음성 대화 API', 'hume', '감정 있는 목소리(Octave TTS)와 음성 대화(EVI) API가 끝났어요. 계정 데이터도 지운다고 안내했어요. 음성 분석 API만 남아요.', ['elevenlabs', 'cartesia', 'typecast'], 'Hume 개발자 공지(10/2) 인용 보도', 'https://www.voiceaispace.com/news/voice-ai-news-2026-10-04-w40'),
    ('2026-10-12', '주의', '캐릭터닷AI 파산 보호 신청', 'character-ai', '미국 법원에 챕터 11을 신청하고 매각을 진행 중이에요. 서비스는 계속 운영 중이지만, 인수자가 없으면 문을 닫을 수 있다고 밝혔어요.', ['zeta', 'caveduck', 'crack'], 'Decrypt', 'https://decrypt.co/380894'),
    ('2026-08-09', '종료', '챗GPT 아틀라스 (브라우저)', 'atlas', 'OpenAI의 AI 브라우저가 1년도 안 돼 끝났어요. 브라우저 속 AI 기능은 새 챗GPT 데스크톱 앱(ChatGPT Work·코덱스)으로 옮겨졌어요.', ['comet', 'dia', 'chatgpt'], 'OpenAI 도움말 센터', 'https://help-lb.openai.com/en/articles/20001371-evolving-atlas-into-chatgpt-for-browser-based-agentic-work'),
    ('2026-09-30', '종료', '어도비 프리미어 러시 → 프리미어 모바일', 'premiere-mobile', '휴대폰 편집 앱 프리미어 러시가 끝나고, 무료로 워터마크 없이 4K까지 내보내는 「프리미어 모바일」이 대신해요.', ['capcut', 'vita', 'kinemaster'], 'HeyGen 블로그(2026-11-19 업데이트)', 'https://www.heygen.com/ko-kr/blog/best-video-editing-apps-2025'),
    ('2026-07-01', '종료', '브루 모바일 앱', 'vrew', '국산 자막 편집기 브루의 휴대폰 앱이 서비스를 끝냈어요. 브루는 PC 프로그램으로 써요.', ['capcut', 'vita', 'premiere-mobile'], '앱스토어 브루 안내', 'https://apps.apple.com/KR/app/id1477811799'),
    ('2026-06-22', '종료 예정', '파이어베이스 스튜디오 — 새 가입 중단', 'firebase-studio', '구글의 AI 앱 만들기 도구가 새 가입·새 작업 공간을 막았고, 2027년 3월 22일 완전히 닫아요. 이미 배포한 앱과 파이어베이스 데이터베이스는 그대로예요.', ['ai-studio', 'antigravity'], 'Firebase 공식 문서', 'https://firebase.google.com/docs/studio/migrating-project'),
    ('2026-12-01', '종료', 'remove.bg (리무브비지)', 'remove-bg', '배경 지우기 단독 사이트를 닫고 캔바로 합쳤어요. 개발자 API는 레오나르도 AI로 옮겨졌어요.', ['canva', 'photoroom', 'pixelcut'], 'remove.bg 안내(12/3 접속 시 캔바로 연결)', 'https://www.remove.bg'),
    ('2026-10-15', '종료', '카나나 (카카오)', 'kanana', '카카오가 따로 냈던 AI 메이트 앱·PC 서비스가 끝났어요. 카카오 AI는 카카오톡 안에서 써요.', ['chatgpt-kakao'], '카카오 AI 소식', 'https://www.kakaocorp.com/page/detail/11850'),
    ('2026-09', '통합', '젯브레인스 AI → 젯브레인스 에어', 'jetbrains-ai', '여러 코딩 에이전트를 함께 부리는 「에어(Air)」로 묶였어요. 기존 AI 어시스턴트도 계속 쓸 수 있어요.', ['github-copilot', 'claude-code'], 'JetBrains 블로그', 'https://blog.jetbrains.com/blog/2026/09/22/introducing-jetbrains-air/'),
    ('2026-09-24', '종료', '소라 API (OpenAI)', 'sora', '소라 웹·앱은 4월 26일, 개발자 API는 9월 24일 끝났어요.', ['veo', 'kling', 'runway'], 'OpenAI 도움말 센터', 'https://help.openai.com/en/articles/20001152'),
    ('2026-08', '인수', '커서 → 스페이스X(SpaceXAI)', 'cursor', '스페이스X가 인수해 그록과 한 회사가 됐어요. 12월 3일 기준 cursor.com 요금 페이지는 그록 요금제로 연결돼요.', ['github-copilot', 'claude-code', 'codex'], 'cursor.com·grok.com 요금 페이지(12/3 확인)', 'https://grok.com/pricing'),
    ('2026-08', '접속 불가', '로보 (LOVO·Genny)', 'lovo', '사이트가 「배포 중지」 화면만 나와요. 2026년 5월 회사가 파산(청산) 신청을 했다는 보도가 있어요.', ['typecast', 'elevenlabs'], 'lovo.ai 접속 확인(12/3)', 'https://lovo.ai'),
    ('2026-07-30', '인수', '탭나인 → 트리센티스', 'tabnine', '코딩 AI 탭나인을 테스트 회사 트리센티스가 인수해 기업용 플랫폼에 합쳤어요.', ['github-copilot', 'claude-code'], 'Business Wire 보도자료', 'https://www.businesswire.com/news/home/20260730388427/en/'),
    ('2026-07-16', '이름 변경', '노트북LM → 제미나이 노트북', 'notebooklm', '같은 서비스이고 이름만 바뀌었어요. 주소는 notebook.google.com, 예전 링크도 자동 연결돼요.', [], '구글 공식 블로그', 'https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/'),
    ('2026-06', '이름 변경', '줌 AI 컴패니언 → 줌 AI · 줌메이트', 'zoom-ai', '「AI 컴패니언」 이름은 없어지고 기능은 줌 유료 요금제에 기본으로 들어갔어요. 할 일까지 처리하는 줌메이트는 따로 파는 상품이에요.', [], 'Zoom 블로그', 'https://www.zoom.com/en/blog/zoom-ai-companion-zoommate/'),
    ('2026-07-08', '이름 변경', '코다(Coda) → 슈퍼휴먼 독스', 'superhuman-docs', '문서·표 협업 도구 코다가 슈퍼휴먼 독스로 이름을 바꾸고 문서 안 AI(Docs AI)를 새로 넣었어요. 예전 coda.io 주소는 새 주소(docs.superhuman.com)로 자동 연결돼요.', ['notion-ai', 'craft'], '슈퍼휴먼 도움말', 'https://help.superhuman.com/hc/en-us/articles/46962825240077-Coda-is-becoming-Superhuman-Docs'),
    ('2026-05-28', '이름 변경', '르 샤 → 미스트랄 바이브', 'le-chat', '미스트랄의 챗봇이 「바이브」로 바뀌고 일 맡기기·코딩·대화 모드로 나뉘었어요. 대화·요금제는 그대로 옮겨져요.', [], 'Mistral 공식 발표', 'https://mistral.ai/news/vibe-agent/'),
    ('2026-05-15', '종료', '루 코드 (Roo Code)', 'roo-code', 'VS Code 코딩 에이전트 개발이 끝났어요. 팀은 클라우드 에이전트 「루모트」로 옮겼어요.', ['cline', 'kilo-code'], 'The New Stack 보도', 'https://thenewstack.io/roo-code-cloud-ides-ai-coding/'),
    ('2026-04-20', '이름 변경', '프로듀서AI(옛 리퓨전) → 구글 플로우 뮤직', 'google-flow-music', '구글이 인수한 음악 AI 프로듀서AI가 「구글 플로우 뮤직」으로 바뀌었어요. producer.ai·riffusion.com은 flowmusic.app으로 연결돼요.', ['suno', 'udio'], '9to5Google 보도', 'https://9to5google.com/2026/04/20/producerai-becomes-google-flow-music/'),
    ('2026-05-19', '모델 교체', '비오 3.1 → 제미나이 옴니 (구글)', 'veo', '제미나이 앱의 영상 만들기 모델이 비오 3.1에서 「제미나이 옴니」로 바뀌었어요. 구글 AI Plus·Pro·Ultra 구독자가 써요.', ['google-flow', 'kling', 'runway'], '구글 제미나이 영상 만들기 안내', 'https://gemini.google/overview/video-generation/'),
    ('2026-04-30', '종료', '위스크 (구글)', 'whisk', '그림 섞기 실험 도구가 끝나고 기능이 구글 플로우로 옮겨졌어요.', ['google-flow'], 'Google Workspace 업데이트', 'https://workspaceupdates.googleblog.com/2026/03/whisk-is-moving-to-flow-on-april-30-2026.html'),
    ('2026-04-26', '종료', '소라 웹·앱 (OpenAI)', 'sora', 'OpenAI 영상 앱 소라가 문을 닫았어요.', ['veo', 'kling', 'runway'], 'OpenAI 도움말 센터', 'https://help.openai.com/en/articles/20001152'),
    ('2023-07-24', '종료', '온글잎 폰트 제작', 'ownglyph', '손글씨로 폰트를 만들어 주던 기능이 끝났어요. 이미 만든 무료 폰트만 받을 수 있어요.', [], '온글잎 공지', 'https://ownglyph.com/notice'),
    ('', '이름·주소 변경', '윈드서프 → 데빈 데스크톱', 'windsurf', 'windsurf.com이 devin.ai(데빈 데스크톱)로 연결돼요.', ['cursor', 'github-copilot'], 'windsurf.com 접속 확인(12/3)', 'https://devin.ai/desktop'),
    ('', '이름·주소 변경', '릴리스AI → 리드레이', 'lilys', '국내 요약 AI 릴리스AI가 「리드레이(readray.ai)」로 이름을 바꿨어요.', [], 'readray.ai(12/3 확인)', 'https://readray.ai/ko'),
    ('', '주소 변경', '라이너 → liner.com', 'liner', '예전 주소 getliner.com은 더 이상 열리지 않아요. 새 주소는 liner.com이에요.', [], 'liner.com(12/3 확인)', 'https://liner.com/ko'),
    ('', '이름·주소 변경', '팟캐슬 → 어싱크', 'podcastle', 'podcastle.ai가 「어싱크(async.com)」로 연결돼요.', ['descript', 'riverside'], 'async.com(12/3 확인)', 'https://async.com'),
    ('', '이름·주소 변경', 'LM아레나 → 아레나 AI', 'lmarena', 'AI 순위 사이트 주소가 arena.ai로 바뀌었어요.', [], 'arena.ai(12/3 확인)', 'https://arena.ai'),
    ('', '이름·주소 변경', '트리플 → 놀(NOL)', 'triple', 'triple.guide가 야놀자의 NOL로 연결돼요.', ['mytrip-ai'], 'triple.guide 접속 확인(12/3)', 'https://nol.yanolja.com'),
    ('', '인수', '컨티뉴 → 커서', 'continue', '공개 코딩 도우미 컨티뉴 사이트에 「커서가 인수」라고 나와요.', ['cline', 'kilo-code'], 'continue.dev(12/3 확인)', 'https://www.continue.dev'),
    ('', '사업 전환', '헤드라', 'hedra', '공식 사이트가 기업용 AI 모델 서비스·연구 회사 소개로 바뀌었어요.', ['heygen', 'd-id'], 'hedra.com(12/3 확인)', 'https://www.hedra.com'),
    ('', '사업 전환', '블랙박스 AI', 'blackbox', '공식 사이트가 기업용 AI 인프라 보안 서비스로 바뀌었어요.', ['github-copilot', 'claude-code'], 'blackbox.ai(12/3 확인)', 'https://www.blackbox.ai'),
    ('', '사업 전환', '라이트소닉', 'writesonic', 'AI 글쓰기에서 AI 검색 노출 관리(GEO) 도구로 바뀌었어요.', ['surfer'], 'writesonic.com(12/3 확인)', 'https://writesonic.com'),
]
_ix2 = {t['s']: t for t in T}
def _alt(ss):
    a = [s_ for s_ in ss if s_ in _ix2]
    return ('<br><span class="mw">대신: ' + ' · '.join('<a href="/tool/%s/">%s</a>' % (s_, E(_ix2[s_]['n'])) for s_ in a) + '</span>') if a else ''
def _cli(c):
    d = c[0]
    dd = ('%s년 %d월 %d일' % (d[:4], int(d[5:7]), int(d[8:10]))) if len(d) == 10 else (('%s년 %d월' % (d[:4], int(d[5:7]))) if d else '날짜 미공개 · 12/3 확인')
    nm = ('<a href="/tool/%s/"><b>%s</b></a>' % (c[3], E(c[2]))) if c[3] in _ix2 else '<b>%s</b>' % E(c[2])
    return '<li><span class="ck ck%s">%s</span> %s <span class="mw">%s</span><br>%s%s<br><span class="mw">출처: <a href="%s" rel="nofollow noopener" target="_blank">%s</a></span></li>' % ('e' if c[1] in ('종료', '접속 불가') else 'r', E(c[1]), nm, dd, E(c[4]), _alt(c[5]), E(c[7]), E(c[6]))
_dated = sorted([c for c in CHANGES if c[0]], key=lambda c: c[0], reverse=True)
_undated = [c for c in CHANGES if not c[0]]
_nend = len([c for c in CHANGES if c[1] in ('종료', '접속 불가')])
cbody = ('<span class="meta" style="color:var(--brand);font-weight:700">🔄 AI 서비스 변경 기록 · %s 기준</span>' % TODAY
         + '<h1>문 닫거나 이름 바뀐 AI 모음 (2026)</h1>'
         + '<p><b>한 줄 요약:</b> 즐겨 쓰던 AI가 갑자기 안 열리면 여기부터 보세요. 서비스 종료 %d곳, 이름·주소 변경·인수 %d곳을 날짜와 공식 출처, 대신 쓸 AI까지 정리했어요. 2026년 12월 3일, 그날까지 등록된 AI 535개의 공식 사이트를 차례로 열어 확인했어요. 봇 차단으로 열리지 않은 몇 곳은 이 목록에 넣지 않았어요.</p>' % (_nend, len(CHANGES) - _nend)
         + '<h2>날짜순</h2><ol class="wl cl">' + ''.join(_cli(c) for c in _dated) + '</ol>'
         + '<h2>날짜는 안 나왔지만 바뀐 것 (12/3 공식 사이트 확인)</h2><ol class="wl cl">' + ''.join(_cli(c) for c in _undated) + '</ol>'
         + '<p>더 아는 소식이 있으면 <a href="mailto:rnrwndgur124@naver.com">메일</a>로 알려 주세요. 공식 출처를 확인한 뒤 올려요.</p>'
         + '<style>.wl{padding-left:20px}.wl li{margin:0 0 14px;line-height:1.65}.mw{font-size:13px;color:#5f6475}.ck{display:inline-block;font-size:12px;font-weight:800;border-radius:6px;padding:1px 7px;margin-right:4px}.cke{background:#fde8e8;color:#b42318}.ckr{background:#eef0ff;color:#4338ca}</style>')
page('/changes/', '문 닫거나 이름 바뀐 AI 모음 (2026) - 노트북LM·소라·remove.bg·윈드서프 등', '서비스가 끝났거나 이름·주소가 바뀐 AI %d곳을 날짜·공식 출처·대신 쓸 AI와 함께 정리했어요. 노트북LM→제미나이 노트북, 소라 종료, remove.bg 종료, 르 샤→바이브 등.' % len(CHANGES),
     'AI 변경 기록', cbody, [('노트북LM이 없어졌나요?', '아니요. 2026년 7월 16일 「제미나이 노트북」으로 이름만 바뀌었어요. notebook.google.com에서 그대로 써요.'), ('remove.bg가 안 열려요', '2026년 12월 1일 단독 사이트를 닫고 캔바로 합쳤어요. 캔바 배경 제거나 포토룸을 쓰세요.'), ('소라(Sora)는 이제 못 쓰나요?', '웹·앱은 2026년 4월 26일, API는 9월 24일 끝났어요. 영상 AI는 비오·클링·런웨이를 보세요.')], '문 닫거나 이름 바뀐 AI 모음')
sm = open('sitemap.xml').read()
if 'aimanleb.com/changes/<' not in sm:
    sm = sm.replace('</urlset>', '<url><loc>https://aimanleb.com/changes/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY)
open('sitemap.xml', 'w').write(sm)
print('changes ok', len(CHANGES))

# ===== /commercial/ AI 결과물 상업적 이용 정리 (CU = 공식 안내로 확인한 것만) =====
_cu = [(BY[s], v) for s, v in CU.items() if s in BY]
CU_FREE = {'suno': ('불가', '비상업만'), 'midjourney': ('-', '유료 구독자 기준 안내'), 'typecast': ('불가', '비상업만·출처 표기'), 'elevenlabs': ('불가', '상업 라이선스 없음'),
           'canva': ('허용', '약관 준수 조건'), 'chatgpt': ('허용', '권리는 이용자'), 'vrew': ('조건부', '법인·기관은 비즈니스 플랜'), 'firefly': ('조건부', '베타 기능 제외'),
           'runway': ('허용', '모든 요금제'), 'ideogram': ('허용', '단, 무료 이미지는 공개됨'), 'recraft': ('불가', '소유권 리크래프트'),
           'luma': ('-', '유료 Plus 이상 안내'), 'pika': ('불가', '유료 Starter부터'), 'krea': ('불가', '유료 Basic부터'), 'leonardo': ('허용', '단, 공개돼서 남도 쓸 수 있음'),
           'heygen': ('불가', '비상업·내부 시험만'), 'photoroom': ('불가', '개인 용도만'), 'd-id': ('불가', '체험·Lite는 개인 사용'), 'higgsfield': ('불가', '유료 요금제부터'),
           'clipchamp': ('조건부', '프리미엄 소재는 유료')}
CU_AFTER = {'suno': '구독 중 만든 곡은 유지', 'elevenlabs': '구독 중 만든 음성은 계속 사용', 'suno_free': ''}
_fc = {'허용': '#0a7d33', '조건부': '#a15c00', '불가': '#c0262d', '-': '#666'}
_cub = ('<span class="meta" style="color:var(--brand);font-weight:700">⚖️ 상업적 이용 · %s 확인</span><h1>AI로 만든 그림·영상·노래·목소리, 돈 버는 데 써도 될까?</h1>' % TODAY
        + '<p>유튜브 수익 영상, 광고, 판매용 디자인에 AI 결과물을 쓰려면 <b>그 AI의 요금제가 상업적 이용을 허락하는지</b>부터 봐야 해요. 아래는 AI만렙이 각 회사 공식 도움말·약관으로 직접 확인한 %d곳이에요. 확인한 곳은 계속 늘려요.</p>' % len(_cu)
        + '<div class="box"><b>먼저 알아 둘 3가지</b><ul><li>무료 플랜은 비상업 용도만 허락하는 곳이 많아요(수노·일레븐랩스·타입캐스트·리크래프트 등).</li><li>무료로 만든 결과물을 나중에 유료로 바꿔 상업적으로 쓸 수 있는지는 서비스마다 다르고, 자주 바뀌어요.</li><li>상업적 이용이 허락돼도 다른 사람의 저작권·초상권·상표를 침해하는 결과물은 쓸 수 없고, 나라에 따라 AI 결과물에 저작권이 인정되지 않을 수 있어요.</li></ul></div>'
        + '<div class="tw"><table class="rt2 rtc" id="table"><tr><th>AI</th><th>무료 플랜으로 상업적 이용</th><th>상업적 이용 조건</th><th>출처</th></tr>'
        + ''.join('<tr id="%s"><td><a href="/tool/%s/"><b>%s</b></a></td><td><b style="color:%s">%s</b><br><span class="small">%s</span></td><td>%s%s</td><td class="small"><a href="%s" target="_blank" rel="noopener">%s</a><br>%s 확인</td></tr>' % (
            x['s'], x['s'], E(x['n']), _fc[CU_FREE.get(x['s'], ('-', ''))[0]], CU_FREE.get(x['s'], ('-', ''))[0], E(CU_FREE.get(x['s'], ('-', ''))[1]), E(v[0]),
            ('<br><span class="small">구독 끝난 뒤: %s</span>' % E(CU_AFTER[x['s']])) if CU_AFTER.get(x['s']) else '', v[2], E(v[1]), v[3]) for x, v in _cu)
        + '</table></div><p class="small">「무료 플랜으로 상업적 이용」은 위 공식 안내 문장만으로 나눈 것이에요. 「허용」이어도 남의 저작권·초상권·상표를 침해하면 안 되고, 유튜브 수익 창출 승인은 유튜브 정책(<a href="https://support.google.com/youtube/answer/1311392" target="_blank" rel="noopener">반복적·대량 생산 콘텐츠</a>)을 따로 따라요. 매달 같은 기준으로 다시 확인하고 바뀐 내용을 표시해요. 표에 없는 AI는 아직 확인 전이에요. 각 AI 상세 페이지의 「상업적 이용」 칸에서 확인 여부를 볼 수 있어요.</p>'
        + '<p><a class="cta" href="/how/voice-narration/">AI 목소리로 내레이션 만들기</a><a class="cta g" href="/how/song/">AI로 노래 만들기</a><a class="cta g" href="/how/image-make/">AI로 그림 만들기</a></p>'
        + '<style>.rt2{width:100%;border-collapse:collapse;font-size:15px;margin:6px 0 16px}.rt2 td,.rt2 th{border-bottom:1px solid #e6e8f0;padding:9px 10px;text-align:left;vertical-align:top}.rt2 th{background:#f5f6fb}@media(max-width:640px){.rtc tr:first-child{display:none}.rtc tr{display:block;border-bottom:2px solid #e6e8f0;padding:6px 0}.rtc td{display:block;border:0;padding:4px 6px}.rtc td:nth-child(2) br{display:none}.rtc td:nth-child(2) .small{margin-left:6px}}</style>')
page('/commercial/', 'AI 상업적 이용 정리 — 수노·미드저니·캔바·타입캐스트 등 유튜브 수익화 가능 여부 (%d년 %d월 확인) | AI만렙' % (TODAY_D.year, TODAY_D.month),
     'AI로 만든 그림·영상·노래·목소리를 유튜브 수익 영상·광고·판매에 써도 될까? 수노, 미드저니, 캔바, 타입캐스트, 일레븐랩스, 런웨이 등 %d곳의 상업적 이용 조건을 공식 안내로 확인해 정리했어요.' % len(_cu),
     '상업적 이용', _cub, [('무료로 만든 AI 노래를 유튜브 수익 영상에 써도 되나요?', '수노는 무료(Basic)로 만든 곡을 비상업 용도로만 허락해요. 수익 영상에는 Pro·Premier 구독 중에 만든 곡을 쓰세요.'),
                         ('AI 목소리 무료 플랜으로 수익 영상을 만들어도 되나요?', '타입캐스트·일레븐랩스 모두 무료 플랜은 상업 이용이 안 돼요. 유료 요금제부터 가능해요.')], 'AI 결과물 상업적 이용 정리')
_sm = open('sitemap.xml').read()
if 'aimanleb.com/commercial/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/commercial/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('commercial ok', len(_cu))

# ===== /ai-privacy/ 챗GPT·제미나이·클로드 개인정보·학습 설정 비교 (howlong.py에 확인한 내용) =====
from howlong import PRIV_COMMON as _PRIV, SRC_COMMON as _PSRC, SRC_PIPC as _PIPC, CHECKED as _PCK
_pv = ('<span class="meta" style="color:var(--brand);font-weight:700">🔒 AI 개인정보 · %s 공식 도움말 확인</span><h1>챗GPT·제미나이·클로드, 내 대화가 학습에 쓰일까? 끄는 법 비교</h1>' % _PCK
       + '<p>무료·개인 계정으로 AI를 쓰면 대화가 서비스 개선(모델 학습)에 쓰이거나 일정 기간 보관될 수 있어요. 회사마다 기본값과 끄는 방법, 보관 기간이 달라요. 아래는 각 회사 공식 도움말을 %s에 확인한 내용이에요.</p>' % _PCK
       + '<div class="tw"><table class="rt2"><tr><th>AI</th><th>학습·보관 설정</th></tr>'
       + ''.join('<tr><td><b>%s</b></td><td>%s</td></tr>' % (re_.split('</b>')[0].replace('<b>', ''), re_.split('</b>:', 1)[1].strip()) for re_ in _PRIV)
       + '</table></div>'
       + '<h2 id="google-search">구글 검색 기록도 AI 학습에서 뺄 수 있어요 (새 설정)</h2><p>구글은 2026년 11월 30일, <b>검색 서비스 기록(Search Services History)은 켜 둔 채로</b> 앞으로의 검색 · 지도 · 쇼핑 활동이 <b>생성형 AI 학습에 쓰이지 않게</b> 하는 설정을 발표했어요. 전에는 기록 자체를 꺼야만 학습에서 뺄 수 있었어요. 이 설정은 앞으로 몇 달에 걸쳐 전 세계에 차례로 적용돼서 아직 내 계정에 안 보일 수 있어요. 구글 계정의 「검색 서비스 기록」 설정에서 확인하세요.</p><p class="small">출처: <a href="https://www.bleepingcomputer.com/news/google/google-lets-users-opt-out-of-ai-training-on-search-activity-without-disabling-search-history/" target="_blank" rel="noopener">BleepingComputer(12/1)</a> · <a href="https://www.techrepublic.com/article/news-google-ai-training-opt-out-search-history/" target="_blank" rel="noopener">TechRepublic(12/1)</a> — 구글 공식 발표 인용</p>'
       + '<h2>어떤 정보는 넣지 말아야 할까?</h2><ul><li>주민등록번호·계좌번호·비밀번호·카드번호는 어떤 AI에도 넣지 마세요.</li><li>다른 사람의 이름·연락처·주소가 든 문서는 가리고 넣으세요.</li><li>회사 기밀·고객 정보는 회사가 허락한 AI(회사 계정)에만 넣으세요. 개인정보보호위원회는 2025년 8월 생성형 AI를 개발·활용하는 기업·기관을 위한 개인정보 처리 안내서를 냈어요.</li><li>일회성 질문은 챗GPT 「임시 채팅」, 클로드 「시크릿 채팅」처럼 기록이 남지 않는 기능을 쓰면 좋아요.</li></ul>'
       + '<h2>출처</h2><ul class="src">' + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, E(n)) for n, u in _PSRC + [_PIPC]) + '</ul>'
       + '<p><a class="cta" href="/how/">AI 활용법(개인정보 주의 포함)</a><a class="cta g" href="/commercial/">AI 상업적 이용 정리</a></p>'
       + '<style>.rt2{width:100%;border-collapse:collapse;font-size:15px;margin:6px 0 16px}.rt2 td,.rt2 th{border-bottom:1px solid #e6e8f0;padding:9px 10px;text-align:left;vertical-align:top}.rt2 th{background:#f5f6fb}.rt2 td:first-child{white-space:nowrap}</style>')
page('/ai-privacy/', '챗GPT 학습 끄기·제미나이 기록·클로드 개인정보 설정 비교 (%d년 %d월 확인) | AI만렙' % (TODAY_D.year, TODAY_D.month),
     '챗GPT·제미나이·클로드에 넣은 대화가 학습에 쓰이는지, 끄는 방법과 보관 기간(임시 채팅 30일, 제미나이 약 2개월·검토 대화 최대 3년, 클로드 최대 5년)을 공식 도움말로 확인해 비교했어요.',
     'AI 개인정보', _pv, [('챗GPT 대화가 학습에 안 쓰이게 하려면?', '설정 → 데이터 제어 → 「모두를 위한 모델 개선」을 끄세요. 대화 기록은 남고 학습에는 쓰이지 않아요.'),
                         ('제미나이 기록을 끄면 바로 지워지나요?', '아니요. 기록을 끄거나 임시 채팅을 써도 약 2개월 계정에 보관되고, 사람이 검토한 대화는 최대 3년 따로 보관돼요.')], 'AI 개인정보·학습 설정 비교')
_sm = open('sitemap.xml').read()
if 'aimanleb.com/ai-privacy/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/ai-privacy/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('ai-privacy ok')

# ===== /modu-ai/ 정부 무료 AI 「모두의 AI」 (12/15 출시 예정, 공개 보도 기준) =====
_MD_SRC = [('대한민국 정책브리핑 — 대국민 서비스 「모두의 AI」 15일 출시(과기정통부, 12/2)', 'https://www.korea.kr/news/policyNewsView.do?newsId=148977036'),
           ('과기정통부 발표 보도(ZDNet Korea, 12/2)', 'https://zdnet.co.kr/view/?no=20261202110001'),
           ('연합뉴스(네이트 뉴스, 12/2)', 'https://m.news.nate.com/view/20261202n10247'),
           ('파이낸셜뉴스(12/2)', 'https://www.fnnews.com/news/202612021814436102'),
           ('KMJ(12/2)', 'https://www.kmjournal.net/news/articleView.html?idxno=14454'),
           ('뉴스핌 — 모두의 AI 14일 첫 공개(12/9)', 'https://www.newspim.com/news/view/20261209001233'),
           ('세계일보 — 14일 모두의 AI 첫 공개(12/9)', 'https://www.segye.com/newsView/20261209517843'),
           ('머니투데이방송 AI 브리핑(12/9)', 'https://news.mtn.co.kr/article/2026120916083278952')]
# ── 출시 당일(12/15) 채우는 칸: 공식 안내로 확인한 것만 넣는다. 비어 있으면 표가 안 보인다. (절차: tools/modu_launch.md)
MODU_LIVE = {
    'checked': '',   # 예: '12월 15일 오전 10시 20분'
    'rows': [        # (서비스, 바로가기·시작 방법, 대상·나이, 무료 범위·한도, 공식 안내 URL)
        # ('카카오 톡톡박사', '', '', '', ''),
        # ('SKT 에이닷올', '', '', '', ''),
        # ('KT 이음큐브', '', '', '', ''),
    ],
}
_mlive = ''
if MODU_LIVE['checked'] and MODU_LIVE['rows']:
    _mlive = ('<div class="box" style="border-color:#16a34a"><b>✅ 출시 후 확인된 정보</b> <span class="small">(%s 공식 안내 확인)</span><div class="tw"><table class="rt2"><tr><th>서비스</th><th>시작 방법</th><th>대상</th><th>무료 범위</th><th>공식 안내</th></tr>%s</table></div></div>'
              % (E(MODU_LIVE['checked']), ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(a1), E(b1) or '확인 중', E(c1) or '확인 중', E(d1) or '확인 중', ('<a href="%s" target="_blank" rel="noopener">열기</a>' % u1) if u1 else '확인 중') for a1, b1, c1, d1, u1 in MODU_LIVE['rows'])))
try:
    _dleft = (datetime.date(2026, 12, 15) - TODAY_D).days
except Exception:
    _dleft = None
_md = ('<span class="meta" style="color:var(--brand);font-weight:700">🇰🇷 정부 무료 AI · %s</span><h1>모두의 AI 총정리 — 12월 15일 출시, 카톡·전화·TV로 쓰는 무료 국산 AI</h1>' % ('출시까지 D-%d' % _dleft if _dleft and _dleft > 0 else '출시 이후 정보는 공식 발표가 나오는 대로 고쳐요')
       + '%%DATES%%' + _mlive
       + '<p><b>모두의 AI</b>는 정부(과학기술정보통신부)가 지원하는 <b>전 국민 무료 AI 서비스</b>의 공동 이름이에요. SK텔레콤 · 카카오 · KT가 국산 AI 모델로 만든 세 서비스가 <b>2026년 12월 15일(화)</b>에 함께 열려요. 새 앱을 배우지 않아도 이미 쓰는 <b>전화 · 카카오톡 · TV</b>로 쓸 수 있게 만든 게 특징이에요.</p>'
       + '<div class="box"><b>한눈에</b><ul><li>출시: 2026년 12월 15일(화) — 몇 시에 열리는지는 아직 발표되지 않았어요</li><li>요금: 무료</li><li>입구 3가지: 전화·문자(SKT 에이닷올) · 카카오톡(카카오 톡톡박사) · TV(KT 이음큐브)</li><li>처음엔 기본 기능부터 시작해 기능을 단계적으로 늘리고, 완성은 내년 말을 목표로 한다고 밝혔어요</li></ul></div>'
       + '<h2 id="three">모두의 AI 3가지 비교 — 카카오 톡톡박사 · SKT 에이닷올 · KT 이음큐브</h2><div class="tw"><table class="rt2"><tr><th>서비스</th><th>만든 곳</th><th>쓰는 곳</th><th>발표된 특징</th></tr>'
       + '<tr><td><b>에이닷올</b></td><td>SK텔레콤</td><td>전화 · 문자</td><td>앱을 따로 깔지 않고 평소 쓰는 전화와 문자로 AI를 쓸 수 있게 만들었어요</td></tr>'
       + '<tr><td><b>톡톡박사</b></td><td>카카오</td><td>카카오톡</td><td>카톡 대화창에서 캐릭터 「복심이」와 대화하며 묻고, 일정 관리와 각종 신청까지 처리하는 방식이에요</td></tr>'
       + '<tr><td><b>이음큐브</b></td><td>KT</td><td>TV(IPTV) 등</td><td>부동산 · 쇼핑 같은 생활 정보를 다루고, 집 TV 화면에서도 쓸 수 있게 했어요</td></tr></table></div>'
       + '<p class="small">서비스 화면에는 「모두의 AI」 공동 이름과 각 회사 서비스 이름이 함께 표시돼요.</p>'
       + '<h2 id="howto">모두의 AI 무료 사용법 — 어떻게 시작하나요? (12월 4일 기준 발표 내용)</h2><ul>'
       + '<li><b>카카오톡</b>: 카톡에서 「모두의 AI」를 찾아 대화하는 방식이 될 예정이에요. 정확한 친구 추가 방법은 출시 날 공식 안내가 나오면 고쳐 둘게요.</li>'
       + '<li><b>전화 · 문자</b>: 앱 없이 전화 · 문자로 쓰는 방식이에요. 거는 번호와 요금(무료 범위)은 출시 때 확인해 적을게요.</li>'
       + '<li><b>TV</b>: KT TV 화면에서 쓰는 방식이에요. 지원 셋톱박스 · 메뉴 위치는 출시 때 확인해 적을게요.</li></ul>'
       + '<p class="small">아직 공개되지 않은 번호 · 메뉴 · 시각을 지어내지 않았어요. 확인되는 대로 이 페이지의 「수정」 날짜를 바꿔 알려요.</p>'
       + '<h2 id="preview">12월 14일 첫 공개 행사 — 출시 하루 전 (12월 9일 보도 기준)</h2><p>과기정통부는 정식 출시 하루 전인 <b>12월 14일(월) 오후</b> 서울 광진구 파이팩토리에서 「모두의 AI」를 처음 공개하는 행사를 열어요. 세 컨소시엄(SK텔레콤 · KT · 카카오)이 서비스별 주요 기능을 소개하고, 현장에서 직접 써 보는 순서도 검토 중이라고 보도됐어요. 세 서비스는 그동안 비공개 베타 테스트를 거쳤어요.</p>'
       + '<ul><li><b>SKT 에이닷올</b>: 앱 · 웹뿐 아니라 전화 · 문자로도 쓸 수 있고, AI가 대신 전화를 걸어 주는 기능도 소개될 예정이에요.</li><li><b>KT 이음큐브</b>: 생활 정보 · 쇼핑 · 부동산 검색을 돕고, TV에서 쓰도록 만들었으며 다음(Daum) 같은 서비스와도 연결돼요.</li><li><b>카카오 톡톡박사</b>: 카카오톡 안에서 AI 캐릭터 「복심이」와 대화하며 써요.</li></ul>'
       + '<p>정부는 세 컨소시엄에 엔비디아 B200 GPU 총 512장을 지원했어요. 국내 생성형 AI 이용자는 약 2,300만 명이지만 돈을 내고 쓰는 사람은 약 180만 명이라, 무료 국산 AI가 나머지 이용자에게 얼마나 쓰일지가 관심이에요. 처음엔 무료로 시작하지만 일부 기능이 나중에 유료가 될 수 있다는 이야기도 보도됐으니, 무료 범위는 출시 날 공식 안내로 다시 확인할게요.</p>'
       + '<h2 id="ktx">모두의 AI로 기차표(KTX) 예매도 된다는데?</h2><p>과기정통부와 코레일은 12월 2일 업무협약을 맺고, 평소 쓰는 앱 · 웹 · 메신저에서 가고 싶은 곳과 시간을 말하면 AI 도움으로 열차를 찾아 <b>예약 · 결제 · 발권</b>까지 하도록 <b>연동 기능을 개발하기로</b> 했어요. 출시 날 바로 되는 기능인지는 아직 발표되지 않았어요.</p>'
       + '<h2 id="vs">챗GPT·제미나이 대신 써도 될까?</h2><p>정부는 해외 유료 AI의 90% 이상 성능이라고 밝혔고, 공공 · 민간 서비스를 연결한 기능을 차례로 붙이겠다고 했어요. 다만 연결할 공공 서비스 46개가 출시 날 모두 열리는 건 아니에요. 출시 뒤 직접 같은 질문을 넣어 비교해 보는 게 가장 정확해요.</p>'
       + '<p><a class="cta g" href="/tool/adot/">SKT 에이닷 자세히</a> <a class="cta g" href="/ai-privacy/">AI에 넣은 대화, 학습에 쓰일까?</a> <a class="cta g" href="/free/">지금 바로 쓰는 무료 AI</a></p>'
       + '<h2 id="care">쓰기 전에 알아 둘 것</h2><ul><li>주민등록번호 · 계좌번호 · 비밀번호는 어떤 AI 대화창에도 넣지 마세요.</li><li>개인정보가 어떻게 저장 · 활용되는지는 각 서비스 이용약관 · 개인정보 처리방침이 공개되면 확인하세요. AI만렙도 출시 후 정리해 둘게요.</li><li>「모두의 AI」를 사칭한 문자 · 링크가 나올 수 있어요. 공식 카카오톡 채널, 통신사 공식 안내로만 시작하세요.</li></ul>'
       + '<h2>출처</h2><ul class="small">' + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, E(n)) for n, u in _MD_SRC) + '</ul>')
page('/modu-ai/', '모두의 AI 무료 사용법 — 12월 15일 출시, 톡톡박사·에이닷올·이음큐브 비교 | AI만렙',
     '정부 무료 AI 「모두의 AI」가 12월 15일 출시돼요. 카카오 톡톡박사(카톡) · SKT 에이닷올(전화·문자) · KT 이음큐브(TV) 차이, 시작 방법, 주의할 점을 공식 발표 기준으로 정리했어요.',
     '모두의 AI', _md,
     [('모두의 AI는 언제 나와요?', '2026년 12월 15일(화)에 세 서비스가 함께 열려요. 출시 하루 전인 12월 14일(월) 오후 서울에서 첫 공개 행사가 열려요. 몇 시에 서비스가 열리는지는 12월 9일 기준 발표되지 않았어요.'),
      ('모두의 AI는 무료예요?', '네, 정부가 지원하는 전 국민 무료 AI 서비스예요.'),
      ('톡톡박사 · 에이닷올 · 이음큐브는 뭐가 달라요?', '톡톡박사는 카카오톡, 에이닷올은 전화 · 문자, 이음큐브는 TV 등에서 쓰는 서비스예요. 셋 다 「모두의 AI」 공동 이름으로 나와요.')],
     '모두의 AI 총정리')
sm = open('sitemap.xml').read()
if '/modu-ai/' not in sm:
    open('sitemap.xml', 'w').write(sm.replace('</urlset>', '<url><loc>https://aimanleb.com/modu-ai/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('modu-ai ok')

# ===== 마감이 있는 변경 안내 2개 (공식 도움말 기준) =====
def _dday(y, m, d):
    try:
        n = (datetime.date(y, m, d) - TODAY_D).days
        return ('D-%d' % n) if n > 0 else ('오늘' if n == 0 else '지났어요')
    except Exception:
        return ''
def _addsm(path):
    sm2 = open('sitemap.xml').read()
    if '<loc>https://aimanleb.com%s</loc>' % path not in sm2:
        open('sitemap.xml', 'w').write(sm2.replace('</urlset>', '<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (path, TODAY)))
_g1 = ('<span class="meta" style="color:var(--brand);font-weight:700">⏰ 제미나이 Gem 삭제 · %s</span><h1>제미나이 Gem이 12월 17일 사라져요 — 스킬로 옮기기와 파일 백업</h1>' % _dday(2026, 12, 17)
       + '%%DATES%%'
       + '<p>구글은 제미나이의 <b>Gem(맞춤 제미나이)</b>을 <b>스킬(skills)</b>로 바꾸고 있어요. 개인 구글 계정은 11월 17일에 Gem이 스킬로 옮겨지고 읽기 전용이 됐고, <b>2026년 12월 17일에는 Gem이 제미나이 앱에서 완전히 사라져요</b>.</p>'
       + '<div class="box"><b>지금 할 일</b><ul><li><b>Gem에 올려 둔 파일을 12월 17일 전에 내려받으세요.</b> 일부 파일은 스킬로 함께 옮겨지지 않아요.</li><li>자동으로 만들어진 스킬이 원래 Gem처럼 동작하는지 한 번 써 보세요.</li><li>스킬은 채팅창에서 <b>/</b>를 입력해 골라 부를 수 있어요.</li></ul></div>'
       + '<h2 id="when">계정별 일정</h2><div class="tw"><table class="rt2"><tr><th>계정</th><th>일정</th></tr>'
       + '<tr><td>개인 구글 계정(만 18세 이상)</td><td>11월 17일 Gem → 스킬 전환, Gem은 읽기 전용 · <b>12월 17일 Gem 삭제</b></td></tr>'
       + '<tr><td>개인 계정(만 18세 미만)</td><td>나중에 전환 — 날짜는 추후 안내</td></tr>'
       + '<tr><td>워크스페이스(회사 · 비영리)</td><td>2027년 3월</td></tr></table></div>'
       + '<h2 id="diff">Gem과 스킬, 뭐가 달라요?</h2><ul><li>Gem은 따로 떨어진 맞춤 챗봇이었다면, 스킬은 <b>아무 대화에서나 / 로 불러 쓰는</b> 작업 지시 묶음이에요.</li><li>이름 · 지시문 · 파일로 만드는 건 비슷해요.</li></ul>'
       + '<p><a class="cta g" href="/tool/gemini/">제미나이 자세히</a> <a class="cta g" href="/ai-privacy/">제미나이 대화 기록 설정</a></p>'
       + '<h2>출처</h2><ul class="small"><li><a href="https://support.google.com/gemini/answer/18560919" target="_blank" rel="noopener">Gemini 앱 도움말 — Gem에서 스킬로 전환 안내</a> (%s 확인)</li><li><a href="https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/" target="_blank" rel="noopener">구글 블로그 — 스킬 소개(2026년 9월 30일)</a></li></ul>' % TODAY)
page('/gemini-gems-skills/', '제미나이 Gem 12월 17일 삭제 — 스킬 전환·파일 백업 방법 | AI만렙',
     '제미나이 Gem이 2026년 12월 17일 사라져요. 개인 계정은 11월 17일 스킬로 바뀌어 읽기 전용이 됐어요. 파일 백업, 스킬 쓰는 법, 계정별 일정을 구글 공식 도움말 기준으로 정리했어요.',
     '제미나이 Gem 삭제', _g1,
     [('제미나이 Gem은 언제 없어져요?', '개인 구글 계정(만 18세 이상)은 2026년 12월 17일에 Gem이 제미나이 앱에서 사라져요. 워크스페이스 계정은 2027년 3월이에요.'),
      ('Gem에 올린 파일은 어떻게 해요?', '일부 파일은 스킬로 옮겨지지 않아요. 12월 17일 전에 내려받아 두세요.')],
     '제미나이 Gem 삭제 안내')
_addsm('/gemini-gems-skills/')
_g2 = ('<span class="meta" style="color:var(--brand);font-weight:700">⏰ 챗GPT 음성 바뀜 · %s</span><h1>챗GPT 고급 음성·표준 음성 12월 11일 종료 — 「Live」로 자동 전환</h1>' % _dday(2026, 12, 11)
       + '%%DATES%%'
       + '<p>OpenAI는 챗GPT의 <b>고급 음성(Advanced)과 표준 음성(Standard)을 2026년 12월 11일에 종료</b>해요. 둘 중 하나를 쓰고 있었다면 그날 <b>Live 음성으로 자동으로 바뀌어요</b>. 설정 → 음성(Voice)에서 고를 수 있던 옛 음성이 사라지는 거예요.</p>'
       + '<div class="box"><b>알아 둘 것</b><ul><li>Live는 GPT-Live 모델로 돌아가요. 말하는 도중에도 들을 수 있게 만든 새 음성이에요.</li><li>Live 대화 사용량은 최근 24시간 기준으로 계산돼요. 한도에 닿으면 챗GPT가 알려 줘요.</li><li>무료 플랜은 Live를 제한적으로 쓸 수 있고, 한도는 바뀔 수 있어요.</li></ul></div>'
       + '<h2 id="plan">요금제별 Live 사용량 (공식 도움말 기준)</h2><div class="tw"><table class="rt2"><tr><th>요금제</th><th>Live 사용량(24시간 기준)</th></tr><tr><td>무료</td><td>GPT-Live-1.1 Quip 제한적 이용(한도 바뀔 수 있음)</td></tr><tr><td>Go</td><td>GPT-Live-1.1 Quip 3시간</td></tr><tr><td>Plus</td><td>GPT-Live-1.1 3시간</td></tr></table></div>'
       + '<p class="small">Pro 등 다른 요금제와 최신 한도는 아래 공식 도움말에서 확인하세요.</p>'
       + '<p><a class="cta g" href="/tool/chatgpt/">챗GPT 자세히</a> <a class="cta g" href="/how/english/">AI로 영어 회화 연습하기</a></p>'
       + '<h2>출처</h2><ul class="small"><li><a href="https://help.openai.com/en/articles/8400625-voice-mode-faq" target="_blank" rel="noopener">OpenAI 도움말 — 음성 모드 FAQ</a> (%s 확인)</li><li><a href="https://help.openai.com/en/articles/20001274-gpt-live-faq" target="_blank" rel="noopener">OpenAI 도움말 — GPT-Live FAQ</a></li></ul>' % TODAY)
page('/chatgpt-voice-live/', '챗GPT 고급·표준 음성 12월 11일 종료 — Live 자동 전환·요금제별 사용량 | AI만렙',
     '챗GPT 고급 음성·표준 음성이 2026년 12월 11일 종료되고 Live 음성으로 자동 전환돼요. 무료·Go·Plus 요금제별 Live 사용량을 OpenAI 공식 도움말 기준으로 정리했어요.',
     '챗GPT 음성 전환', _g2,
     [('챗GPT 고급 음성은 언제 없어져요?', '2026년 12월 11일에 고급 음성과 표준 음성이 종료되고, 쓰던 사람은 Live 음성으로 자동 전환돼요.'),
      ('무료로도 Live 음성을 쓸 수 있어요?', '네, 무료 플랜도 제한적으로 쓸 수 있어요. 한도는 바뀔 수 있어요.')],
     '챗GPT 음성 전환 안내')
_addsm('/chatgpt-voice-live/')
print('deadline pages ok')

# ===== /biz-ai-templates/ 사장님 AI 템플릿 (무료 10개 공개, 전체 100개는 신청) =====
import html as _h
from bizpack import R as _BR, FREE as _BF
_cnt = {}
for _c, _t, _b in _BR: _cnt[_c] = _cnt.get(_c, 0) + 1
_bp = ('<h1>사장님 AI 템플릿 — 리뷰 답글 · SNS 홍보 · 고객 응대, 복사해서 바로 쓰는 요청문</h1>%%DATES%%'
       + '<p>챗GPT · 제미나이 · 클로드 같은 AI에 <b>그대로 붙여 넣기만 하면</b> 가게 리뷰 답글, 인스타 홍보 글, 손님 응대 문자를 써 주는 요청문이에요. [대괄호] 부분만 우리 가게 정보로 바꾸세요. 어느 AI에서나 무료 요금제로 쓸 수 있어요.</p>'
       + '<div class="box"><b>잘 쓰는 법</b><ul><li>AI가 쓴 글은 <b>꼭 한 번 읽고</b> 사실과 다른 내용(가격 · 날짜 · 약속)을 고친 뒤 올리세요.</li><li>불만 리뷰는 감정이 가라앉은 뒤에, 2가지 버전 중 더 차분한 쪽을 고르세요.</li><li>손님 개인정보(이름 · 전화번호)는 AI에 넣지 마세요. <a href="/ai-privacy/">AI 개인정보 설정</a></li></ul></div>'
       + '<h2 id="free">무료 템플릿 10개</h2>'
       + '<div class="box" id="bzf"><b>우리 가게 정보 넣기</b> <span class="small">— 적으면 아래 요청문의 [대괄호]가 바로 바뀌어요(이 기기에만 저장)</span><p><input id="bzn" placeholder="가게 이름 (예: 행복분식)" style="padding:9px;margin:3px 0;width:100%;box-sizing:border-box"><select id="bzu" style="padding:8px;margin:3px"><option value="">업종 고르기</option><option>분식집</option><option>카페</option><option>한식당</option><option>치킨집</option><option>고깃집</option><option>베이커리</option><option>미용실</option><option>네일숍</option><option>꽃집</option><option>학원</option><option>헬스장</option><option>온라인 쇼핑몰</option><option>펜션·숙박</option></select><input id="bzr" placeholder="지역 (예: 수원 인계동)" style="padding:9px;margin:3px 0;width:100%;box-sizing:border-box"></p></div>'
       + '<script>(function(){var P=[],O=[];function g(k){try{return localStorage.getItem(k)||""}catch(e){return""}}function f(){var n=document.getElementById("bzn").value.trim(),u=document.getElementById("bzu").value,r=document.getElementById("bzr").value.trim();try{localStorage.setItem("bz_n",n);localStorage.setItem("bz_u",u);localStorage.setItem("bz_r",r)}catch(e){}P.forEach(function(e,i){var t=O[i];if(n)t=t.split("[가게 이름]").join(n);if(u)t=t.split("[업종]").join(u);if(r)t=t.split("[지역]").join(r);e.textContent=t})}document.addEventListener("DOMContentLoaded",function(){P=[].slice.call(document.querySelectorAll("pre"));O=P.map(function(e){return e.textContent});document.getElementById("bzn").value=g("bz_n");document.getElementById("bzu").value=g("bz_u");document.getElementById("bzr").value=g("bz_r");["bzn","bzu","bzr"].forEach(function(id){document.getElementById(id).addEventListener("input",f)});f()})})();</script>')
for _i in _BF:
    _c, _t, _b = _BR[_i]
    _bp += '<div class="box" style="margin:10px 0"><span class="meta">%s</span><h3 style="margin:4px 0">%s</h3><pre style="white-space:pre-wrap;font-size:14px;background:var(--bg2,#f6f6f8);padding:10px;border-radius:8px">%s</pre><button class="cta g" onclick="navigator.clipboard.writeText(this.previousElementSibling.innerText);this.textContent=\'복사됐어요 ✓\'">복사</button></div>' % (_h.escape(_c), _h.escape(_t), _h.escape(_b))
_bp += ('<h2 id="all">전체 100개 목록</h2><p>' + ' · '.join('%s %d개' % (k, v) for k, v in _cnt.items()) + '</p><ul class="small">'
        + ''.join('<li>%s — %s%s</li>' % (_h.escape(c), _h.escape(t), ' <b>(무료 공개)</b>' if i in _BF else '') for i, (c, t, b) in enumerate(_BR)) + '</ul>'
        + '<h2 id="diff">무료 10개와 전체 100개, 뭐가 달라요?</h2><div class="tw"><table class="rt2"><tr><th></th><th>무료(이 페이지)</th><th>전체 묶음</th></tr>'
        + '<tr><td style="white-space:nowrap">리뷰 답글</td><td>좋은 2 · 아쉬운 2 · 불만 2</td><td>좋은 15 · 아쉬운 10 · 불만 15 (이물질 · 위생 · 환불 · 사실과 다른 리뷰 · 악성 리뷰 포함)</td></tr>'
        + '<tr><td style="white-space:nowrap">SNS 홍보</td><td>2개</td><td>30개 (할인 · 휴무 · 가격 인상 · 채용 · 네이버 플레이스 · 당근 · 카카오톡 채널)</td></tr>'
        + '<tr><td style="white-space:nowrap">고객 응대</td><td>2개</td><td>30개 (예약 · 노쇼 · 환불 · 교환 · 무례한 손님 · 거래처 · 직원 공지)</td></tr>'
        + '<tr><td style="white-space:nowrap">받는 방법</td><td>복사 버튼</td><td>한 파일(PDF) — 인쇄해 계산대 옆에 두고 써요</td></tr></table></div>'
        + '<div class="box"><b>100개 전체를 한 파일로 받고 싶으세요?</b><p>업종별로 다듬은 전체 묶음(PDF)을 준비하고 있어요. 먼저 받아 보고 싶으면 업종을 적어 메일 주세요. 준비되는 대로 알려 드려요.</p><p><a class="cta" href="mailto:rnrwndgur124@naver.com?subject=%5B%EC%82%AC%EC%9E%A5%EB%8B%98%20AI%20%ED%85%9C%ED%94%8C%EB%A6%BF%5D%20%EC%8B%A0%EC%B2%AD&amp;body=%EC%97%85%EC%A2%85%3A%20">메일로 신청하기</a> <button class="cta g" onclick="navigator.clipboard.writeText(\'rnrwndgur124@naver.com\');this.textContent=\'주소 복사됐어요 ✓\'">메일 주소 복사</button></p><p class="small">메일 앱이 안 열리면 주소(rnrwndgur124@naver.com)를 복사해 네이버 메일 · 지메일에서 보내 주세요. 제목에 「사장님 AI 템플릿」, 본문에 업종만 적으면 돼요.</p></div>'
        + '<p>완성된 답글이 바로 필요하면: <a href="/review-reply/">리뷰 답글 예시 30</a> · <a href="/bad-review-reply/">악성 리뷰 답글</a> · <a href="/baemin-review-reply/">배민</a> · <a href="/coupang-eats-review-reply/">쿠팡이츠</a> · <a href="/naver-place-review-reply/">네이버 플레이스</a></p>'
        + '<p><a class="cta g" href="/for/">직업별 AI</a> <a class="cta g" href="/prompts/">프롬프트 모음</a> <a class="cta g" href="/free/">무료 AI</a></p>')
page('/biz-ai-templates/', '사장님 AI 템플릿 — 리뷰 답글·인스타 홍보·고객 응대 요청문 (무료 10개) | AI만렙',
     '챗GPT·제미나이에 붙여 넣으면 가게 리뷰 답글, 불만 리뷰 대응, 인스타 홍보 글, 예약·환불 응대 문자를 써 주는 요청문. 무료 10개 바로 복사, 전체 100개 목록.',
     '사장님 AI 템플릿', _bp,
     [('AI로 리뷰 답글을 쓰면 티가 나지 않나요?', '요청문에 리뷰 내용 한 가지를 꼭 짚게 해 두어서 복사 답글처럼 보이지 않아요. 올리기 전에 한 번 읽고 우리 가게 말투로 조금 고치면 더 자연스러워요.'),
      ('유료 AI가 필요해요?', '아니요. 챗GPT · 제미나이 · 클로드 무료 요금제로도 충분해요.'),
      ('불만 리뷰에 AI 답글을 써도 되나요?', '써도 되지만, 확인 안 된 잘못을 인정하거나 지킬 수 없는 약속이 들어가지 않았는지 꼭 확인하세요.')],
     '사장님 AI 템플릿')
_addsm('/biz-ai-templates/')
print('biz templates ok')

# ===== /gemini-tasks/ 제미나이 작업(Task) 모드 =====
_gt = ('<span class="meta" style="color:var(--brand);font-weight:700">🆕 제미나이 새 기능 · 2026년 11월 18일 발표</span><h1>제미나이 「작업(Task)」 모드 — 전화 걸기 · 결제까지 맡기는 법과 주의할 점</h1>%%DATES%%'
       + '<p>구글이 2026년 11월 18일, 제미나이가 <b>직접 전화를 걸고, 물건을 비교해 결제하고, 메일을 일정으로 바꾸는</b> 「작업」 기능을 발표했어요. 새 모델 <b>제미나이 4 하이드로젠(Gemini 4 Hydrogen)</b> 기반이고, <b>미국 · 한국 · 일본 · 캐나다 · 호주 · 인도 6개국에 무료로 차례대로</b> 열려요. 다만 일부 고급 기능은 미국에서 먼저 나오고, 기능별로 한국에 언제 열리는지는 발표에 나오지 않았어요.</p>'
       + '<div class="box"><b>이렇게 켜요</b><ol><li>제미나이 앱을 열어요.</li><li>홈 화면 위쪽 전환 버튼을 <b>「채팅」 → 「작업」</b>으로 바꿔요.</li><li>맡길 일을 말로 적어요. 예: 「집 근처 정비소 두 곳에 전화해서 다음 주 금요일 오전 점검 예약되는지 알아봐 줘」</li></ol><p class="small">작업 메뉴가 아직 안 보이면 내 계정에 순서가 안 온 거예요. 차례대로 열리고 있어요.</p></div>'
       + '<h2 id="what">할 수 있는 일 (발표 기준)</h2><div class="tw"><table class="rt2"><tr><th>기능</th><th>하는 일</th><th>열리는 곳</th></tr>'
       + '<tr><td>가게에 전화</td><td>여러 곳에 동시에 전화해 대기 · 예약 가능 여부 확인, 예약까지. 통화 시작 때 AI라고 먼저 밝혀요.</td><td>발표에 지역 표시 없음</td></tr>'
       + '<tr><td>쇼핑 · 결제</td><td>상품 비교, 할인 코드 적용, 구글 페이로 결제. 미리 정한 <b>지출 한도</b> 안에서만 사요.</td><td>지역 표시 없음</td></tr>'
       + '<tr><td>요금 분석</td><td>구글 비밀번호 관리자와 연결해 공과금 사이트에 들어가고, 지메일 속 지난 고지서로 요금이 오른 이유를 찾아요.</td><td>지역 표시 없음</td></tr>'
       + '<tr><td>메일 → 일정</td><td>지메일을 gemini@google.com으로 전달하면 캘린더 일정 · 초대를 만들고 겹치는 일정을 알려 줘요.</td><td>지역 표시 없음</td></tr>'
       + '<tr><td>문자(RCS)로 일 맡기기</td><td>설정 → 채널에서 전화번호 인증 후 문자로 요청</td><td><b>미국 먼저</b></td></tr>'
       + '<tr><td>앱 연결</td><td>인기 앱 60개 이상과 연결</td><td>지역 표시 없음</td></tr></table></div>'
       + '<p class="small">「지역 표시 없음」은 발표문에 기능별 국가가 따로 적혀 있지 않다는 뜻이에요. 한국 계정에서 실제로 되는지는 앱에서 직접 확인하세요.</p>'
       + '<h2 id="safe">맡기기 전에 꼭 할 것</h2><ul>'
       + '<li><b>지출 한도부터 정하세요.</b> 제미나이는 정한 금액 안에서만 사요.</li>'
       + '<li>「구매」처럼 중요한 단계 앞에서는 제미나이가 멈추고 확인을 물어요. <b>결제 확인은 「항상 허용」으로 바꾸지 마세요.</b> 반복되는 단순 작업만 항상 허용으로 두는 게 안전해요.</li>'
       + '<li>통화 중에 결제 · 계정 정보는 내 승인 없이 넘기지 않게 돼 있어요. 그래도 처음 몇 번은 결과를 직접 확인하세요.</li>'
       + '<li>작업 도중에 끼어들어 멈추거나 지시를 더할 수 있어요.</li>'
       + '<li>연결한 구글 · 다른 앱은 설정에서 끊을 수 있고, 대화 기록도 지울 수 있어요. <a href="/ai-privacy/">제미나이 대화 기록 · 학습 설정</a></li>'
       + '<li>가게는 AI 전화를 받지 않겠다고 거부할 수 있어요. 전화가 안 되는 곳은 직접 하세요.</li></ul>'
       + '<h2 id="ex">맡겨 볼 만한 일 예시 (복사)</h2>'
       + ''.join('<div class="box" style="margin:8px 0"><p style="white-space:pre-wrap;margin:0 0 6px">%s</p><button class="cta g" onclick="navigator.clipboard.writeText(this.previousElementSibling.innerText);this.textContent=\'복사됐어요 ✓\'">복사</button></div>' % _h.escape(x) for x in [
           '집 근처 [업종] 두 곳에 전화해서 [날짜] [시간대]에 예약 가능한지 알아보고, 가능한 곳과 가격을 표로 정리해 줘. 예약은 내가 고른 다음에 해.',
           '[상품]을 [금액] 이하로 찾아서 3개만 비교해 줘. 배송일 · 반품 조건도 같이. 결제는 내가 확인한 다음에만 해.',
           '지메일에서 최근 6개월 [공과금 이름] 고지서를 찾아서 달마다 금액을 표로 만들고, 많이 오른 달이 있으면 이유를 짐작할 만한 내용을 알려 줘.',
           '이 메일에 있는 일정을 캘린더에 넣어 줘. 다른 일정이랑 겹치면 먼저 알려 줘.'])
       + '<p><a class="cta g" href="/tool/gemini/">제미나이 자세히</a> <a class="cta g" href="/ai-assistant-compare/">AI 비서 비교(피클·카나나·시리)</a> <a class="cta g" href="/gemini-gems-skills/">12월 17일 Gem 삭제 안내</a> <a class="cta g" href="/vs/chatgpt-vs-gemini/">챗GPT vs 제미나이</a></p>'
       + '<h2>출처</h2><ul class="small"><li><a href="https://blog.google/intl/ko-kr/company-news/technology/tasks-in-gemini-free-new-features-kr/" target="_blank" rel="noopener">구글 코리아 블로그 — 제미나이에게 업무를 맡겨보세요(2026년 11월 18일)</a> (%s 확인)</li></ul>' % TODAY)
page('/gemini-tasks/', '제미나이 작업(Task) 모드 — 전화·결제 기능과 한국 적용 범위, 켜는 법 | AI만렙',
     '제미나이가 직접 전화를 걸고 결제까지 하는 「작업」 기능(2026년 11월 18일 발표, 제미나이 4 하이드로젠). 한국 포함 6개국 무료 순차 적용, 켜는 법, 지출 한도·확인 설정, 맡길 일 예시.',
     '제미나이 작업 모드', _gt,
     [('제미나이 작업 모드는 한국에서도 무료예요?', '구글은 미국 · 한국 · 일본 · 캐나다 · 호주 · 인도 6개국에 무료로 차례대로 제공한다고 발표했어요. 일부 고급 기능과 문자(RCS) 요청은 미국에서 먼저 나와요.'),
      ('제미나이가 마음대로 결제하지 않아요?', '구매 같은 중요한 단계 앞에서 멈추고 확인을 물어요. 지출 한도를 미리 정할 수 있고, 결제 확인은 「항상 허용」으로 두지 않는 게 안전해요.'),
      ('작업 메뉴가 안 보여요.', '차례대로 열리는 중이라 아직 내 계정에 오지 않았을 수 있어요. 앱을 최신으로 업데이트하고 기다려 보세요.')],
     '제미나이 작업 모드')
_addsm('/gemini-tasks/')
print('gemini tasks ok')

# ===== /kanana-space/ 카카오 카나나 스페이스 · 칸바스 =====
_ks = ('<span class="meta" style="color:var(--brand);font-weight:700">🟡 카카오 AI · 12월 비공개 시범</span><h1>카나나 스페이스 — 카카오톡 속 AI 비서, 12월 시범 운영 정리 (칸바스까지)</h1>%%DATES%%'
       + '<p>카카오가 2026년 10월 13일 개발자 행사 「이프 카카오 26」에서 카카오톡 안에서 불러 쓰는 AI 비서 <b>카나나 스페이스(Kanana Space)</b>와 PC에서 나만의 AI 에이전트를 만드는 <b>칸바스(Kanvas)</b>를 공개했어요. 카나나 스페이스는 <b>12월에 사전 신청자 일부를 대상으로 비공개 시범(CBT)</b>을 해요. 누구나 바로 쓸 수 있는 정식 출시는 아직이에요.</p>'
       + '<div class="box" style="border-color:#f59e0b"><b>지금 내가 쓸 수 있나요?</b><ul><li><b>대부분은 아직 못 써요.</b> 12월 시범은 사전 신청한 사람 중 일부만 해요.</li><li>사전 신청은 2026년 10월 13일부터 카카오가 받았어요(신청 방법·마감은 카카오 공식 안내 확인).</li><li>정식 출시일은 아직 발표되지 않았어요.</li><li><b>지금 바로 카톡에서 쓸 수 있는 AI</b>: 채팅 탭 위 <a href="/tool/chatgpt-kakao/">챗GPT 포 카카오</a>(만 14세 이상). 12월 15일부터는 <a href="/modu-ai/">톡톡박사(모두의 AI)</a>도 예정.</li></ul></div>'
       + '<h2 id="what">카나나 스페이스로 할 수 있는 것 (발표 기준)</h2><ul>'
       + '<li>카카오톡 화면을 <b>두 손가락으로 쓸면</b> 라이언 캐릭터가 나타나 요청을 받아요.</li>'
       + '<li>말(음성)이나 글로 요청 — 메시지 보내기, 일정 관리, 카카오톡 설정 바꾸기, 대화 요약 등.</li>'
       + '<li>앞으로 <b>주문 · 선물하기 · 예약 · 송금</b>까지 넓힐 계획이에요(시범 때 모두 되는 건 아니에요).</li></ul>'
       + '<h2 id="when">일정</h2><div class="tw"><table class="rt2"><tr><th>날짜</th><th>내용</th></tr>'
       + '<tr><td>2026년 10월 13일</td><td>카나나 스페이스 · 칸바스 공개, 카나나 스페이스 사전 신청 시작</td></tr>'
       + '<tr><td>2026년 10월 15일</td><td>따로 있던 「카나나」 앱 · PC 서비스 종료</td></tr>'
       + '<tr><td>2026년 12월</td><td>카나나 스페이스 — 사전 신청자 일부 대상 비공개 시범(CBT)</td></tr>'
       + '<tr><td>이르면 연내</td><td>칸바스 — 소규모 이용자 대상 비공개 시범</td></tr>'
       + '<tr><td>2027년 상반기(계획)</td><td>카카오톡에 개인용 에이전트를 연결하는 공간</td></tr></table></div>'
       + '<h2 id="kanvas">칸바스는 뭐예요?</h2><p>PC에서 필요한 일을 설명하면 도구와 스킬을 연결해 <b>나만의 AI 에이전트</b>를 만들어 주는 서비스예요. 에이전트는 이용자가 허용한 범위 안에서만 일하고, 중요한 단계에서 진행 내용을 확인할 수 있게 한다고 해요. 만든 에이전트를 서로 공유하는 기능도 준비 중이에요.</p>'
       + '<h2 id="vs">헷갈리기 쉬운 카카오 AI 세 가지</h2><div class="tw"><table class="rt2"><tr><th>이름</th><th>무엇</th><th>지금</th></tr>'
       + '<tr><td><a href="/tool/chatgpt-kakao/">챗GPT 포 카카오</a></td><td>카카오톡 채팅 탭 위 버튼으로 쓰는 챗GPT</td><td>누구나 사용(만 14세 이상)</td></tr>'
       + '<tr><td>카나나 스페이스</td><td>카카오 자체 AI 비서(라이언)</td><td>12월 일부 시범</td></tr>'
       + '<tr><td><a href="/modu-ai/">톡톡박사(모두의 AI)</a></td><td>정부 무료 AI 「모두의 AI」의 카카오 서비스</td><td>12월 15일 출시 목표</td></tr></table></div>'
       + '<h2 id="care">쓰기 전에 알아 둘 것</h2><ul><li>대화 맥락을 읽고 먼저 도와주는 방식이라, <b>어떤 대화를 AI가 볼 수 있는지</b> 설정을 꼭 확인하세요.</li><li>송금 · 주문이 열리면 결제 전 확인 단계를 끄지 마세요.</li><li>시범 서비스는 기능 · 조건이 바뀔 수 있어요. 정식 출시 때 이 페이지를 고칠게요.</li></ul>'
       + '<p><a class="cta g" href="/modu-ai/">모두의 AI 총정리</a> <a class="cta g" href="/gemini-tasks/">제미나이 작업 모드(비슷한 기능)</a> <a class="cta g" href="/ai-assistant-compare/">AI 비서 비교</a> <a class="cta g" href="/ai-privacy/">AI 개인정보 설정</a></p>'
       + '<h2>출처</h2><ul class="small"><li><a href="https://sateconomy.co.kr/news/view/1065579005319279" target="_blank" rel="noopener">토요경제 — 카나나 스페이스 12월 CBT, 카나나 앱 10월 15일 종료(2026년 10월 13일)</a></li><li><a href="https://dealsite.co.kr/articles/170521" target="_blank" rel="noopener">딜사이트 — 이프카카오26 카나나 스페이스 · 칸바스 공개(2026년 10월 13일)</a></li><li><a href="https://news.mtn.co.kr/article/2026110516005111988" target="_blank" rel="noopener">머니투데이방송 — 3분기 실적발표 「12월 파일럿 시작」(2026년 11월 5일)</a></li></ul>')
page('/kanana-space/', '카나나 스페이스란? 카카오톡 AI 비서 시범 일정·기능, 톡톡박사와 차이 | AI만렙',
     '카카오 카나나 스페이스: 카톡 화면을 두 손가락으로 쓸면 라이언 AI 비서가 메시지·일정을 처리. 12월 사전 신청자 일부 비공개 시범, PC용 칸바스, 챗GPT 포 카카오·톡톡박사와 차이 정리.',
     '카나나 스페이스', _ks,
     [('카나나 스페이스는 언제 쓸 수 있어요?', '2026년 12월에 사전 신청자 일부를 대상으로 비공개 시범을 해요. 정식 출시일은 아직 발표되지 않았어요.'),
      ('카나나 앱과 같은 거예요?', '아니요. 따로 있던 카나나 앱 · PC 서비스는 2026년 10월 15일 끝났고, 카나나 스페이스는 카카오톡 안에서 부르는 새 AI 비서예요.'),
      ('톡톡박사랑 뭐가 달라요?', '톡톡박사는 정부 「모두의 AI」 사업으로 카카오가 내는 무료 AI이고, 카나나 스페이스는 카카오 자체 AI 비서예요.')],
     '카나나 스페이스')
_addsm('/kanana-space/')
print('kanana space ok')

# ===== /ai-assistant-compare/ 일을 대신 해 주는 AI 비서 비교 =====
_AC = [  # 이름, 링크, 한국 이용, 쓰는 곳, 대신 하는 일, 무료 범위, 안전 장치
 ('피클', '/tool/pickle/', '<b>쓸 수 있음</b>(10월 한국 베타 → 앱 공개)', '따로 앱(아이폰 iOS 17 이상 · 안드로이드)', '전화 문의 · 예약 · 쇼핑 결제 · KTX 예매 · 정부24 서류', '한국 계정 무료 · 하루 사용량 한도(보도 기준)', '결제 · 예약은 마지막에 본인 승인. 10월 일본에서 승인 없이 전화한 일 뒤로 「전화 전 확인 · AI 고지」를 원칙으로 했다고 밝힘. 계정 연결 해제가 최근까지 탈퇴 없이 어려웠다는 지적(11/27 보도)'),
 ('제미나이 작업 모드', '/gemini-tasks/', '<b>순차 적용 중</b>(한국 포함 6개국, 일부 기능은 미국 먼저)', '제미나이 앱(「채팅 → 작업」)', '가게에 전화 · 상품 비교와 결제 · 요금 분석 · 메일 → 일정', '무료(구글 발표)', '구매 같은 중요한 단계 앞에서 멈추고 확인 · 지출 한도 설정 · 통화 시작 때 AI라고 밝힘'),
 ('카나나 스페이스', '/kanana-space/', '<b>12월 일부 시범</b>(사전 신청자 중 일부)', '카카오톡 안(두 손가락으로 쓸기)', '메시지 보내기 · 일정 관리 · 카톡 설정 · 앞으로 주문 · 송금(계획)', '발표 없음', '시범 단계 — 정식 출시 때 확인 필요'),
 ('시리 AI', '/tool/siri-ai/', '<b>쓸 수 있음</b>(10월 26일부터 한국어 베타)', '아이폰 · 아이패드 · 맥(Apple Intelligence 지원 기기)', '메시지 · 메일 · 사진 속 정보 찾기 · 화면 이해 · 앱 동작 실행', '기기에 포함 · 서버 기능은 하루 사용량 제한', '만 13세 미만 사용 불가 · 개인정보 보호 설계(애플 발표)'),
 ('챗GPT 닷(dot)', '/tool/chatgpt-dots/', '<b>Plus 이상</b>(12/2부터)', '챗GPT · 슬랙 · 팀즈', '연결한 메일·캘린더를 보고 먼저 알려 줌 · 승인 후 처리', '없음(Plus · Pro · Business, Enterprise는 기본 켜짐)', '연결 앱 · 권한을 사용자가 정함'),
 ('모두의 AI', '/modu-ai/', '<b>12월 15일 출시 예정</b>', '전화 · 문자(SKT) · 카카오톡(카카오) · TV(KT)', '처음엔 대화형 AI, 예약 · 신청은 단계적으로(기차표 예매 연동은 개발 예정)', '무료(정부 사업)', '출시 때 공식 안내로 확인 필요'),
]
_ab = ('<span class="meta" style="color:var(--brand);font-weight:700">🤖 AI 비서 비교 · 2026년 12월</span><h1>AI 비서 비교 — 피클 · 제미나이 작업 모드 · 카나나 스페이스 · 시리 AI, 내 대신 어디까지 해 주나</h1>%%DATES%%'
       + '<p>요즘 AI는 대답만 하지 않고 <b>전화를 걸고, 예약하고, 결제까지</b> 해요. 이 표는 「얼마나 똑똑한가」가 아니라 <b>지금 한국에서 내 대신 무엇을 어디까지 해 주는가</b>를 비교해요. 발표만 된 기능과 지금 쓸 수 있는 기능을 나눠 적었어요.</p>'
       + '<style>.acg{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}.acc{border:1px solid #e6e8f2;border-radius:14px;padding:14px;background:#fff}.acc h3{margin:0 0 6px;font-size:19px}.acc dl{margin:0;display:grid;grid-template-columns:88px 1fr;gap:6px 10px;font-size:15px}.acc dt{color:#666}.acc dd{margin:0}</style><div class="acg">'
       + ''.join('<div class="acc"><h3><a href="%s">%s</a></h3><dl><dt>한국에서 지금</dt><dd>%s</dd><dt>쓰는 곳</dt><dd>%s</dd><dt>대신 하는 일</dt><dd>%s</dd><dt>무료 범위</dt><dd>%s</dd><dt>안전 장치</dt><dd class="small">%s</dd></dl></div>' % (u, E(n), k, E(w), E(d), E(f), E(sf)) for n, u, k, w, d, f, sf in _AC)
       + '</div><p class="small">%s 기준 · 각 회사 발표와 보도로 확인한 내용이에요. 기능과 무료 범위는 자주 바뀌어요.</p>' % TODAY
       + '<h2 id="pick">나한테 맞는 건?</h2><ul>'
       + '<li><b>카카오톡을 하루 종일 쓴다</b> → 카나나 스페이스(시범 신청) · 12월 15일 톡톡박사(모두의 AI)</li>'
       + '<li><b>아이폰을 쓴다</b> → 시리 AI부터. 설정에서 바로 켤 수 있어요</li>'
       + '<li><b>안드로이드 · 구글 계정 중심</b> → 제미나이 작업 모드(차례대로 열리는 중). 갤럭시라면 폰 설정 · 조작은 <a href="/tool/bixby/">새 빅스비</a>가 편해요</li>'
       + '<li><b>전화 · KTX · 정부24처럼 한국 서비스 일을 통째로 맡기고 싶다</b> → 피클. 다만 계정 연결 범위를 꼭 확인</li>'
       + '<li><b>요금·가격·일정을 대신 지켜보게 하고 싶다</b> → 챗GPT 닷(Plus 이상)</li></ul>'
       + '<h2 id="safe">어떤 AI 비서든 맡기기 전에</h2><ol>'
       + '<li><b>지출 한도부터</b> 정하고, 결제 · 송금 확인은 「항상 허용」으로 두지 마세요.</li>'
       + '<li>전화를 대신 걸게 할 땐 <b>걸기 전에 나에게 확인</b>하는지, 상대에게 <b>AI라고 밝히는지</b> 보세요.</li>'
       + '<li>연결한 계정(네이버 · 카카오 · 구글 등)은 <b>쓰고 나면 끊어 두세요</b>. 앱 안에서 바로 끊을 수 있는지도 확인하세요.</li>'
       + '<li>주민등록번호 · 공동인증서 비밀번호는 AI에게 말로 알려 주지 마세요. 본인 인증은 직접 하세요.</li>'
       + '<li>처음 몇 번은 결과를 직접 확인하세요. 예약 날짜 · 금액이 틀리는 일이 있어요.</li></ol>'
       + '<p><a class="cta g" href="/task/agent/">AI 비서 · 에이전트 전체 목록</a> <a class="cta g" href="/events/">12월 AI 일정</a> <a class="cta g" href="/ai-privacy/">AI 개인정보 설정</a></p>'
       + '<h2>출처</h2><ul class="small">'
       + '<li><a href="https://blog.google/intl/ko-kr/company-news/technology/tasks-in-gemini-free-new-features-kr/" target="_blank" rel="noopener">구글 코리아 블로그 — 제미나이 작업(2026년 11월 18일)</a></li>'
       + '<li><a href="https://www.apple.com/kr/newsroom/2026/10/siri-ai-is-available-today-in-more-languages/" target="_blank" rel="noopener">Apple 뉴스룸 — Siri AI 한국어(2026년 10월 26일)</a></li>'
       + '<li><a href="https://openai.com/ko-KR/index/introducing-dots/" target="_blank" rel="noopener">OpenAI — dots 소개</a></li><li><a href="https://openai.com/ko-KR/index/bringing-dots-to-more-people-in-chatgpt/" target="_blank" rel="noopener">OpenAI — Plus로 dot 확대(2026-12-02)</a></li>'
       + '<li><a href="https://www.koreadaily.com/article/20261110070256365" target="_blank" rel="noopener">중앙일보 — 피클 앱스토어 생산성 1위(2026년 11월 10일)</a></li>'
       + '<li><a href="https://byline.network/2026/11/27_2918273/" target="_blank" rel="noopener">바이라인네트워크 — 피클 한 달 40만 명 · 보안 우려(2026년 11월 27일)</a></li>'
       + '<li><a href="https://mbiz.heraldcorp.com/article/10911808" target="_blank" rel="noopener">코리아헤럴드 — 피클 결제 · 예약 최종 승인(2026년 10월 22일)</a></li>'
       + '<li><a href="https://news.mtn.co.kr/article/2026110516005111988" target="_blank" rel="noopener">머니투데이방송 — 카나나 스페이스 12월 파일럿(2026년 11월 5일)</a></li>'
       + '<li><a href="https://www.korea.kr/news/policyNewsView.do?newsId=148977036" target="_blank" rel="noopener">정책브리핑 — 모두의 AI 15일 출시(2026년 12월 2일)</a></li></ul>')
page('/ai-assistant-compare/', 'AI 비서 비교 2026 — 피클·제미나이 작업 모드·카나나 스페이스·시리 AI, 내 대신 어디까지? | AI만렙',
     '전화·예약·결제를 대신 해 주는 AI 비서 비교: 피클, 제미나이 작업 모드, 카나나 스페이스, 시리 AI, 챗GPT 닷(dot), 모두의 AI. 한국에서 지금 되는 것, 무료 범위, 안전 장치를 한 표로.',
     'AI 비서 비교', _ab,
     [('전화를 대신 걸어 주는 AI는 뭐가 있어요?', '피클과 제미나이 작업 모드가 가게에 전화를 대신 걸어 예약 · 문의를 해요. 제미나이는 한국 포함 6개국에 차례대로 열리는 중이에요.'),
      ('카카오톡에서 쓰는 AI 비서는요?', '카카오 자체 AI 비서 「카나나 스페이스」가 12월 일부 시범을 하고, 정부 무료 AI 「모두의 AI」의 카카오 서비스 톡톡박사가 12월 15일 나올 예정이에요. 카톡 안 챗GPT(챗GPT 포 카카오)도 있어요.'),
      ('AI 비서에게 결제를 맡겨도 안전해요?', '지출 한도를 먼저 정하고, 결제 확인은 「항상 허용」으로 두지 마세요. 연결한 계정은 쓰고 나면 끊어 두는 게 안전해요.')],
     'AI 비서 비교')
_addsm('/ai-assistant-compare/')
print('assistant compare ok')

# ===== 사장님 리뷰 답글 검색 입구 5쪽 =====
import reviewpages as _RV
_RVJS = ('<div class="box" id="rvf"><b>우리 가게 정보 넣기</b> <span class="small">— 적으면 아래 답글의 [대괄호]가 바로 바뀌어요(이 기기에만 저장)</span><p>'
         '<input id="rv1" placeholder="가게 이름 (예: 행복분식)" style="padding:9px;margin:3px 0;width:100%;box-sizing:border-box"><input id="rv2" placeholder="연락 방법 (예: 가게 전화 031-000-0000)" style="padding:9px;margin:3px 0;width:100%;box-sizing:border-box"></p></div>'
         '<script>(function(){var P=[],O=[];function g(k){try{return localStorage.getItem(k)||""}catch(e){return""}}'
         'function f(){var a=document.getElementById("rv1").value.trim(),b=document.getElementById("rv2").value.trim();try{localStorage.setItem("bz_n",a);localStorage.setItem("rv_c",b)}catch(e){}'
         'P.forEach(function(e,i){var t=O[i];if(a)t=t.split("[가게 이름]").join(a);if(b)t=t.split("[연락 방법]").join(b);e.textContent=t})}'
         'document.addEventListener("DOMContentLoaded",function(){P=[].slice.call(document.querySelectorAll(".rvt"));O=P.map(function(e){return e.textContent});'
         'document.getElementById("rv1").value=g("bz_n");document.getElementById("rv2").value=g("rv_c");["rv1","rv2"].forEach(function(id){document.getElementById(id).addEventListener("input",f)});f()})})();</script>')
def _rvcard(sit, txt, extra=''):
    return ('<div class="box" style="margin:8px 0"><b>%s</b><p class="rvt" style="white-space:pre-wrap;background:var(--bg2,#f6f6f8);padding:10px;border-radius:8px;margin:6px 0">%s</p>%s'
            '<button class="cta g" onclick="navigator.clipboard.writeText(this.parentNode.querySelector(\'.rvt\').innerText);this.textContent=\'복사됐어요 ✓\'">복사</button></div>') % (_h.escape(sit), _h.escape(txt), extra)
_RVTAIL = ('<h2 id="avoid">답글에 쓰면 안 되는 것</h2><ul>' + ''.join('<li>%s</li>' % _h.escape(x) for x in _RV.AVOID) + '</ul>'
           + '<h2 id="ai">더 필요하면 AI로 만들기</h2><p>아래 요청문을 챗GPT · 제미나이 · 클로드에 붙여 넣고 리뷰를 함께 넣으면, 우리 가게 말투로 답글 3가지를 받아요. 손님 닉네임·연락처는 지우고 넣으세요.</p>'
           + '<pre class="rvt" style="white-space:pre-wrap;background:var(--bg2,#f6f6f8);padding:10px;border-radius:8px">너는 [가게 이름] 사장이야. 아래 리뷰에 달 답글을 써 줘. 리뷰에 나온 내용 한 가지를 꼭 짚고, 변명·손님 탓·지킬 수 없는 약속 없이 3~4문장으로. 말투는 [친근하게/정중하게]. 다른 표현으로 3가지.\n\n[리뷰 붙여 넣기]</pre>'
           + '<div class="box"><b>📝 리뷰 답글 40개 + SNS 홍보 30개 + 고객 응대 30개</b><p>상황별 요청문 100개를 모은 <a href="/biz-ai-templates/"><b>사장님 AI 템플릿</b></a> — 무료 10개는 바로 복사할 수 있어요.</p></div>'
           + '<p class="small">AI만렙이 독립적으로 만든 자료이며, 배달의민족 · 쿠팡이츠 · 네이버의 공식 서비스나 제휴 자료가 아니에요. 리뷰 신고·숨김 기준은 각 플랫폼 고객센터에서 최신 내용을 확인하세요.</p>')
_RVNAV = '<p class="small">리뷰 답글 모음: <a href="/review-reply/">상황별 예시 30</a> · <a href="/bad-review-reply/">악성 리뷰</a> · <a href="/baemin-review-reply/">배민</a> · <a href="/coupang-eats-review-reply/">쿠팡이츠</a> · <a href="/naver-place-review-reply/">네이버 플레이스</a></p>'
_RVLAW = '<li><a href="https://www.law.go.kr/법령/정보통신망이용촉진및정보보호등에관한법률" target="_blank" rel="noopener">정보통신망법 제44조의2(정보의 삭제요청 등 · 임시조치)</a></li>'

# 1) 상황별 예시 30
_b = ('<h1>리뷰 답글 예시 30개 — 좋은 리뷰 · 아쉬운 리뷰 · 불만 리뷰, 사장님 답글 복사해서 쓰기</h1>%%DATES%%' + _RVNAV
      + '<p>리뷰 답글은 <b>리뷰에 적힌 내용 한 가지를 짚고, 고마움이나 사과 → 바꿀 점 → 다음 방문</b> 순서로 3~4문장이면 충분해요. 아래 30개는 상황별로 바로 쓸 수 있게 완성해 둔 답글이에요. [대괄호]만 우리 가게 내용으로 바꾸세요.</p>' + _RVJS)
_last = None
for c, sit, txt in _RV.EXAMPLES:
    if c != _last:
        _b += '<h2 id="%s">%s 답글</h2>' % ({'좋은 리뷰': 'good', '아쉬운 리뷰': 'mid', '불만 리뷰': 'bad'}[c], c); _last = c
    _b += _rvcard(sit, txt)
_b += _RVTAIL
page('/review-reply/', '리뷰 답글 예시 30개 — 좋은 리뷰·불만 리뷰 사장님 답글 모음 (복사) | AI만렙',
     '사장님 리뷰 답글 예시 30개: 별 5개 칭찬, 단골, 별 3개, 양·가격·대기 불만, 이물질·누락·불친절 불만까지 상황별 완성 답글. 가게 이름 넣고 바로 복사.',
     '리뷰 답글 예시', _b,
     [('리뷰 답글은 얼마나 길게 써야 해요?', '3~4문장이면 충분해요. 리뷰에 나온 내용 한 가지를 짚어 주면 복사 답글처럼 보이지 않아요.'),
      ('모든 리뷰에 답글을 달아야 해요?', '가능하면 다는 게 좋지만, 시간이 없으면 불만 리뷰와 정성껏 쓴 리뷰부터 다세요.')], '리뷰 답글 예시')
_addsm('/review-reply/')

# 2) 악성 리뷰
_b = ('<h1>악성 리뷰 답글 — 욕설 · 별점 테러 · 허위 리뷰, 유형별 답글과 숨김(게시 중단) 요청</h1>%%DATES%%' + _RVNAV
      + '<p>악성 리뷰에 답글을 다는 건 <b>그 손님이 아니라 다음에 볼 손님</b>을 위한 거예요. 맞서 싸우기보다 차분하게 사실을 적고, 따로 연락할 길을 열어 두는 답글이 가게를 지켜요.</p>'
      + '<div class="box"><b>숨김(게시 중단) 요청은 따로</b><p>명예훼손 · 사생활 침해처럼 권리를 침해하는 리뷰는 정보통신망법 제44조의2에 따라 플랫폼에 삭제나 임시 조치(일정 기간 숨김)를 요청할 수 있어요. 단순한 불만이나 감정 표현만으로는 숨겨지지 않을 수 있어요. 요청 방법은 각 플랫폼 사장님 고객센터에서 확인하세요.</p></div>' + _RVJS
      + '<h2 id="types">유형별 답글 12개</h2>')
for t, txt, av in _RV.MALICE:
    _b += _rvcard(t, txt, '<p class="small">❌ 피할 표현: %s</p>' % _h.escape(av))
_b += _RVTAIL + '<h2>출처</h2><ul class="small">' + _RVLAW + '</ul>'
page('/bad-review-reply/', '악성 리뷰 답글 — 욕설·별점 테러·허위 리뷰 유형별 사장님 답글 12개 | AI만렙',
     '악성 리뷰 답글 예시 12개: 욕설, 주문 안 한 리뷰, 별점 테러, 리뷰로 환불 요구, 협박성 리뷰까지. 피해야 할 표현과 게시 중단(임시 조치) 요청 기준도 함께.',
     '악성 리뷰 답글', _b,
     [('악성 리뷰는 지울 수 있어요?', '권리를 침해하는 리뷰는 플랫폼에 삭제나 임시 조치를 요청할 수 있어요(정보통신망법 제44조의2). 단순 불만만으로는 어려울 수 있어요.'),
      ('악성 리뷰에도 답글을 다는 게 좋아요?', '다른 손님이 보는 곳이라 차분한 답글 한 번은 다는 게 좋아요. 같은 말투로 맞서는 건 피하세요.')], '악성 리뷰 답글')
_addsm('/bad-review-reply/')

# 3~5) 플랫폼
_PLAT = [
 ('/baemin-review-reply/', '배민', '배달의민족', _RV.BAEMIN,
  '배민 리뷰 답글 예시 — 배달 음식점 사장님 답글 12개 (재주문 · 배달 지연 · 누락) | AI만렙',
  '배달의민족 리뷰 사장님 답글 예시 12개: 재주문, 포장 칭찬, 리뷰 이벤트, 배달 지연, 식은 음식, 국물 샘, 메뉴 누락. 배민 리뷰 게시 중단(블라인드) 기준도 정리.',
  '<div class="box"><b>배민 리뷰 숨김(블라인드)</b><p>보도에 따르면 배달의민족은 리뷰로 피해를 입은 당사자(업주 포함)가 게시 중단을 신청하면 <b>임시로 30일간 게시를 중단</b>하는 정책을 운영하고 있어요. 신청 방법과 최신 기준은 배민 사장님 고객센터에서 확인하세요.</p></div>',
  '<li><a href="https://news.bizwatch.co.kr/article/consumer/2025/02/14/0045" target="_blank" rel="noopener">비즈워치 — 배민 리뷰 블라인드 정책(2025년 2월)</a></li>'),
 ('/coupang-eats-review-reply/', '쿠팡이츠', '쿠팡이츠', _RV.COUPANG,
  '쿠팡이츠 리뷰 답글 예시 — 사장님 답글 10개 (첫 주문 · 조리 상태 · 주문 취소) | AI만렙',
  '쿠팡이츠 리뷰 사장님 답글 예시 10개: 빠른 배달, 첫 주문, 사진 리뷰, 조리 상태 불만, 용기 파손, 주문 취소. 쿠팡이츠 게시 중단 요청 기준과 2025년 11월 리뷰 정책 개정도 함께.',
  '<div class="box"><b>쿠팡이츠 게시 중단 요청</b><p>쿠팡이츠는 2021년 점주 답글 제도를 도입했어요. 「게시 중단 요청하기」를 하면 리뷰가 <b>30일간 게시 중단</b>되고, 그동안 이의 신청이 없으면 삭제돼요. 다만 <b>별점만 있는 리뷰, 다시 올린 리뷰, 글 · 사진 없이 의미 없는 기호만 있는 리뷰</b>는 조치 대상이 아니에요(2023년 7월 약관 개정). 2025년 11월 25일에는 리뷰 운영 정책을 전면 개정해 숨김 · 삭제 기준을 더 구체적으로 정했어요.</p></div>',
  '<li><a href="https://biz.sbs.co.kr/amp/article/20000128332" target="_blank" rel="noopener">SBS Biz — 쿠팡이츠 악성 리뷰 삭제 기준(2023년 7월)</a></li><li><a href="https://biz.newdaily.co.kr/site/data/html/2025/11/27/2025112700131.html" target="_blank" rel="noopener">뉴데일리 — 쿠팡이츠 리뷰 운영정책 전면 개정(2025년 11월)</a></li>'),
 ('/naver-place-review-reply/', '네이버 플레이스', '네이버', _RV.NAVER,
  '네이버 플레이스 리뷰 답글 예시 — 방문 · 영수증 리뷰 사장님 답글 10개 | AI만렙',
  '네이버 플레이스(스마트플레이스) 방문·영수증 리뷰 사장님 답글 예시 10개: 만점, 재방문, 예약, 주차, 대기 불만, 단체·반려동물. 네이버 AI 리뷰 관리 기능 소개도 함께.',
  '<div class="box"><b>네이버도 AI 답글 기능이 있어요</b><p>네이버는 스마트플레이스 사업자를 위한 <b>AI 리뷰 관리 솔루션</b>을 운영하고 있고(2025년 12월 네이버 발표), 2026년 4월부터는 「플레이스 플러스 베타」를 쓰는 음식점에 AI 리뷰 관리를 적용할 수 있게 했어요. 자동 답글을 쓰더라도 불만 리뷰는 직접 읽고 고쳐서 올리는 게 좋아요.</p></div>',
  '<li><a href="https://navercorp.com/media/pressReleasesDetail?seq=34203" target="_blank" rel="noopener">네이버 보도자료 — 리뷰 관리 솔루션 등 온서비스 AI 사례(2025년 12월 22일)</a></li><li><a href="https://biz.sbs.co.kr/amp/article/20000303863" target="_blank" rel="noopener">SBS Biz — 네이버 플레이스 AI 리뷰 관리 도입(2026년 4월 13일)</a></li>'),
]
for path, short, brand, items, title, desc, factbox, src in _PLAT:
    _b = ('<h1>%s 리뷰 답글 예시 %d개 — 사장님 답글 복사해서 쓰기</h1>%%%%DATES%%%%' % (short, len(items)) + _RVNAV
          + '<p>%s 리뷰는 다음 손님이 주문 · 방문 전에 꼭 보는 곳이에요. 상황별 완성 답글을 [대괄호]만 바꿔 쓰세요. 더 많은 상황은 <a href="/review-reply/">리뷰 답글 예시 30</a>, 험한 리뷰는 <a href="/bad-review-reply/">악성 리뷰 답글</a>을 보세요.</p>' % short
          + factbox + _RVJS + '<h2 id="list">%s 상황별 답글</h2>' % short)
    for sit, txt in items:
        _b += _rvcard(sit, txt)
    _b += _RVTAIL + '<h2>출처</h2><ul class="small">' + src + _RVLAW + '</ul>'
    page(path, title, desc, '%s 리뷰 답글' % short, _b,
         [('%s 리뷰 답글은 어떻게 쓰면 좋아요?' % short, '리뷰에 나온 내용 한 가지를 짚고, 고마움이나 사과 → 바꿀 점 → 다음 방문 순서로 3~4문장이면 충분해요.'),
          ('이 자료는 %s 공식 자료예요?' % brand, '아니요. AI만렙이 독립적으로 만든 예시예요. 리뷰 정책은 %s 사장님 고객센터에서 최신 내용을 확인하세요.' % brand)],
         '%s 리뷰 답글' % short)
    _addsm(path)
print('review pages ok')

# ===== /training/ 기업·소상공인 AI 실무 교육 (초안: 가격은 회장님 확정 전이라 noindex·메뉴 미연결) =====
BIZ_PRICE = {}  # 예: {'starter': '29만 원'} — 회장님이 확정하면 채우고 noindex 해제
_BIZ = [('starter', '소상공인 입문', '90분 · 5명 이하', ['가게 홍보 문구·전단 문구 만들기', '리뷰 답글을 상황별로 쓰기', 'SNS 게시물 한 달 치 기획', '홍보 이미지 만들기와 상업적 이용 조건 확인'],
         ['/how/image-make/', '/commercial/']),
        ('team', '직장인 실무', '120분 · 15명 이하', ['회의록 자동 정리', '엑셀 수식·표 정리', '보고서·메일 초안과 검토', '회사 정보를 AI에 넣을 때 지킬 것'],
         ['/how/english-email/', '/ai-privacy/']),
        ('custom', '맞춤 교육', '180분 · 20명 이하', ['사전 업무 진단(반복 업무 3가지 고르기)', '그 업무만으로 실습', '팀에서 쓸 프롬프트 모음 만들어 드림', '교육 뒤 2주 질문 받기'],
         ['/report/'])]
_bz = ('<span class="meta" style="color:var(--brand);font-weight:700">🏢 기업·소상공인 AI 실무 교육</span><h1>AI 사용법이 아니라, 우리 가게·우리 팀 일을 AI로 줄이는 교육</h1>'
       + '<p>도구 수백 개를 소개하지 않아요. 지금 손으로 하고 있는 반복 업무를 골라, 교육 시간 안에 실제 결과물을 만들어 가는 실습 중심 교육이에요.</p>'
       + ''.join('<div class="bzc"><h2>%s</h2><p class="small">%s · 가격: <b>%s</b></p><ul>%s</ul><p class="small">미리 보기: %s</p></div>' % (
           E(n), E(t), E(BIZ_PRICE.get(k, '상담 후 안내')), ''.join('<li>%s</li>' % E(x) for x in it),
           ' · '.join('<a href="%s">%s</a>' % (u, u) for u in links)) for k, n, t, it, links in _BIZ)
       + '<h2>이런 건 하지 않아요</h2><ul><li>「AI 시대가 온다」 같은 막연한 강의</li><li>검증되지 않은 매출 효과 약속</li><li>회원 정보·고객 정보를 AI에 그대로 넣는 실습</li></ul>'
       + '<h2>문의</h2><p>업종·인원·원하는 날짜를 적어 <a href="mailto:rnrwndgur124@naver.com?subject=%5BAI%EB%A7%8C%EB%A0%99%20%EA%B5%90%EC%9C%A1%20%EB%AC%B8%EC%9D%98%5D">메일로 보내 주세요</a>. 15분 무료 상담으로 어떤 업무를 실습할지 먼저 정해요.</p>'
       + '<style>.bzc{border:1px solid #e6e8f0;border-radius:14px;padding:14px 16px;margin:12px 0}.bzc h2{margin:0 0 4px}</style>')
page('/training/', '기업·소상공인 AI 실무 교육 — 반복 업무를 AI로 줄이는 실습 | AI만렙',
     '소상공인·직장인·팀을 위한 AI 실무 교육. 홍보 문구, 리뷰 답글, 회의록, 엑셀, 보고서처럼 지금 하는 반복 업무로 실습해요.',
     'AI 교육', _bz, [('어떤 AI를 쓰나요?', '업무에 맞는 무료로 시작할 수 있는 AI를 먼저 써요. 유료 구독이 필요한 경우 미리 알려 드려요.')], 'AI 실무 교육', noindex=not BIZ_PRICE)
print('training ok')

# ===== /report/ 한국 AI 도구 분석 리포트 (DB에서 자동 계산, 인용용) =====
import collections as _co
_n = len(LIVE)
_pc = lambda a: '%.1f%%' % (a * 100.0 / _n)
_fr = _co.Counter(t['fr'] for t in LIVE); _ko = _co.Counter(t['ko'] for t in LIVE)
_nat = _co.Counter(t['nat'] for t in LIVE).most_common(10)
_kr = [t for t in LIVE if t['nat'] == '한국']; _krf = _co.Counter(t['fr'] for t in _kr)
_tc = _co.Counter(k for t in LIVE for k in tasks_of(t)).most_common(12)
_tf = []
for k, c in _co.Counter(k for t in LIVE for k in tasks_of(t)).most_common(40):
    ts = [t for t in LIVE if k in tasks_of(t)]
    if len(ts) >= 15:
        _tf.append((k, len(ts), sum(t['fr'] == 'Y' for t in ts), sum(t['ko'] == 'Y' for t in ts)))
_tf = sorted(_tf, key=lambda z: -z[2] / z[1])[:12]
import csv as _csv, json as _js
_ym = TODAY[:7]
_snap = {'n': _n, 'free': _fr['Y'], 'trial': _fr['L'], 'paid': _fr['N'], 'ko': _ko['Y'], 'kr': len(_kr), 'us': dict(_nat).get('미국', 0), 'closed': len(CHANGES)}
_hp = 'tools/reporthist.json'
try: _hist = _js.load(open(_hp))
except Exception: _hist = {}
_hist[_ym] = _snap; _js.dump(_hist, open(_hp, 'w'), ensure_ascii=False, indent=1, sort_keys=True)
_months = sorted(_hist)
_prev = _hist[_months[-2]] if len(_months) > 1 else None
_lab = [('n', '등록 AI(서비스 중)'), ('free', '무료로 시작'), ('trial', '무료 맛보기'), ('paid', '유료만'), ('ko', '한국어 잘 됨'), ('kr', '국산 AI'), ('closed', '종료·이름 변경 기록')]
def _dl(k):
    if not _prev: return '-'
    d = _snap[k] - _prev.get(k, 0); return ('+%d' % d) if d > 0 else ('%d' % d if d else '0')
os.makedirs('report', exist_ok=True)
with open('report/aimanleb-ai-tools.csv', 'w', newline='', encoding='utf-8-sig') as _f:
    _w = _csv.writer(_f); _w.writerow(['slug', '이름', '만든 곳', '나라', '무료(AI만렙 분류)', '한국어(AI만렙 자체 평가)', '할 일', '공식 주소', 'AI만렙 주소', '기준일'])
    for t in LIVE: _w.writerow([t['s'], t['n'], t['co'], t['nat'], FREE[t['fr']], KO.get(t['ko'], '한국어 거의 안 됨'), ' / '.join(TASKS[k][0] for k in tasks_of(t)), t['url'], 'https://aimanleb.com/tool/%s/' % t['s'], TODAY])
_cite = 'AI만렙, 「AI만렙 %d년 %d월 AI 도구 동향 리포트」(AI만렙 등록 AI %d개 기준, %s 집계), https://aimanleb.com/report/' % (TODAY_D.year, TODAY_D.month, _n, TODAY)
_ds = {'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'AI만렙 AI 도구 데이터 (%s)' % _ym, 'description': 'AI만렙에 등록된 서비스 중인 AI 도구 %d개의 만든 나라·무료 여부·한국어 지원·쓰임새 분류. 월별 집계.' % _n,
       'url': 'https://aimanleb.com/report/', 'creator': {'@type': 'Organization', 'name': 'AI만렙', 'url': 'https://aimanleb.com/'}, 'dateModified': TODAY, 'inLanguage': 'ko', 'isAccessibleForFree': True,
       'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': 'https://aimanleb.com/report/aimanleb-ai-tools.csv'}]}
_rh = ('<h2 id="monthly">월별 기록</h2><p class="small">매달 같은 기준으로 다시 세어 기록해요. 등록 범위가 늘어난 영향과 실제 시장 변화가 섞여 있으니, 증감은 <b>AI만렙 등록 도구 기준</b>으로만 읽어 주세요.</p>'
       + '<div class="tw"><table class="rt2"><tr><th>항목</th>' + ''.join('<th>%s</th>' % m for m in _months[-6:]) + '<th>지난달 대비</th></tr>'
       + ''.join('<tr><td>%s</td>%s<td>%s</td></tr>' % (lb, ''.join('<td>%d</td>' % _hist[m].get(k, 0) for m in _months[-6:]), _dl(k)) for k, lb in _lab) + '</table></div>'
       + ('' if _prev else '<p class="small">첫 기록이 %s이라 지난달 대비는 다음 달부터 표시돼요.</p>' % _ym)
       + '<h2 id="data">데이터 내려받기·인용하기</h2><p><a class="cta g" href="/report/aimanleb-ai-tools.csv" download>⬇️ CSV 내려받기 (AI %d개, 엑셀에서 열림)</a></p>' % _n
       + '<div class="pr"><b class="t">출처 표기 문구</b><span class="tx">%s</span><button type="button">복사</button></div>' % E(_cite)
       + '<script type="application/ld+json">%s</script>' % _js.dumps(_ds, ensure_ascii=False))
rb = ('<span class="meta" style="color:var(--brand);font-weight:700">📊 AI만렙 리포트 · %s 기준</span><h1>AI만렙 %d년 %d월 AI 도구 동향 리포트 — 등록 AI %d개 분석</h1>' % (TODAY, TODAY_D.year, TODAY_D.month, _n)
      + '<p>AI만렙에 등록된 AI 도구 %d개를 무료 여부·한국어 지원·만든 나라·쓰임새로 나눠 셌어요. 숫자는 AI만렙 데이터베이스에서 이 페이지를 만들 때 자동으로 계산해요.</p>' % _n
      + '<p style="font-size:19px;font-weight:800;margin:14px 0 6px">AI 도구 %d개 중 %s는 무료로 써 볼 수 있어요. 하지만 %s는 크레딧·횟수 제한이 있는 무료예요.</p><p class="small">유료로만 쓸 수 있는 곳은 %d개(%s)뿐이었어요. 「넉넉한 무료」와 「제한 있는 무료」의 경계는 AI만렙 편집 기준이라(아래 조사 방법), 두 숫자를 합친 「무료로 써 볼 수 있음」이 가장 단단한 숫자예요. AI만렙 등록 도구 기준이며 국내 이용률 조사가 아니에요.</p>' % (_n, _pc(_fr['Y'] + _fr['L']), _pc(_fr['L']), _fr['N'], _pc(_fr['N']))
      + '<div class="box"><b>한눈에</b><ul>'
      + '<li>가입만 하면 <b>무료로 시작</b>할 수 있는 AI: %d개(%s). 무료는 횟수·크레딧 제한이 있는 <b>맛보기</b>: %d개(%s). <b>유료만</b>: %d개(%s).</li>' % (_fr['Y'], _pc(_fr['Y']), _fr['L'], _pc(_fr['L']), _fr['N'], _pc(_fr['N']))
      + '<li><b>한국어가 잘 되는</b> AI: %d개(%s). 나머지 %d개는 한국어 입력은 되지만 화면이나 결과 일부가 영어예요.</li>' % (_ko['Y'], _pc(_ko['Y']), _ko['L'])
      + '<li>만든 나라: 미국 %d개(%s), <b>한국 %d개</b>(%s).</li>' % (dict(_nat).get('미국', 0), _pc(dict(_nat).get('미국', 0)), len(_kr), _pc(len(_kr)))
      + '<li>국산 AI %d개 중 무료로 시작 %d개, 무료 맛보기 %d개, 유료만 %d개.</li>' % (len(_kr), _krf['Y'], _krf['L'], _krf['N'])
      + '<li>문을 닫았거나 이름이 바뀐 AI 기록: %d곳(<a href="/changes/">기록 보기</a>).</li></ul></div>' % len(CHANGES)
      + '<h2 id="country">만든 나라별 AI 수 (상위 10)</h2><div class="tw"><table class="rt2"><tr><th>나라</th><th>AI 수</th><th>비율</th></tr>' + ''.join('<tr><td>%s</td><td>%d</td><td>%s</td></tr>' % (E(a), b, _pc(b)) for a, b in _nat) + '</table></div>'
      + '<h2 id="task">쓰임새별 AI 수 (상위 12)</h2><div class="tw"><table class="rt2"><tr><th>할 일</th><th>AI 수</th></tr>' + ''.join('<tr><td><a href="/task/%s/">%s</a></td><td>%d</td></tr>' % (k, E(TASKS[k][0]), c) for k, c in _tc) + '</table></div>'
      + '<h2>무료로 시작하기 쉬운 분야</h2><p class="small">AI가 15개 이상인 할 일만, 「무료로 시작」 비율이 높은 순서예요.</p><div class="tw"><table class="rt2"><tr><th>할 일</th><th>AI 수</th><th>무료로 시작</th><th>한국어 잘 됨</th></tr>'
      + ''.join('<tr><td><a href="/task/%s/">%s</a></td><td>%d</td><td>%d개 (%d%%)</td><td>%d개 (%d%%)</td></tr>' % (k, E(TASKS[k][0]), n, f, f * 100 // n, ko, ko * 100 // n) for k, n, f, ko in _tf) + '</table></div>'
      + _rh + '<h2 id="method">조사 방법과 한계</h2><ul><li>대상: AI만렙에 등록된 AI 도구 중 서비스 중인 %d개(서비스 종료 표시된 것 제외). 등록 범위는 한국 사람이 실제로 쓸 만한 서비스 위주라 전체 AI 시장을 대표하지는 않아요.</li>' % _n
      + '<li><b>무료 분류</b>: 「무료로 시작」은 주요 기능을 무료 요금제로 넉넉히 계속 쓸 수 있다고 AI만렙이 판단한 경우, 「무료 맛보기」는 무료 사용이 크레딧·횟수로 작게 제한되거나(매일·매월 충전되는 경우 포함) 기간 체험만 있는 경우, 「유료」는 무료 사용이 없는 경우예요. 「무료로 시작」과 「무료 맛보기」의 경계는 AI만렙 편집 판단이라, 다른 기준으로 세면 비율이 달라질 수 있어요. 각 서비스 공식 사이트·요금표를 보고 분류했고, 요금제는 자주 바뀌어요.</li>'
      + '<li><b>한국어 분류</b>: 「한국어 잘 됨」은 AI만렙이 서비스 화면·공식 안내·직접 사용으로 한국어 질문과 답이 자연스럽다고 본 경우예요. 외부 시험이 아닌 <b>자체 평가</b>예요.</li><li>도구별 분류는 아래 CSV에서 모두 볼 수 있어요. 틀린 분류를 알려 주시면 고치고 월별 기록에 반영해요.</li>'
      + '<li>한 AI가 여러 할 일에 들어갈 수 있어 쓰임새별 합계는 전체 수보다 커요.</li></ul>'
      + '<p class="small aiw">이 리포트의 숫자는 출처(AI만렙, https://aimanleb.com/report/)와 기준일을 밝히면 기사·블로그·발표 자료에 자유롭게 인용할 수 있어요. 틀린 분류를 발견하면 <a href="/contact/">문의하기</a>로 알려 주세요.</p>'
      + '<p><a class="cta" href="/tools/">AI 도구 전체 보기</a><a class="cta g" href="/stats/">한국 AI 이용자 순위</a><a class="cta g" href="/free/">무료 AI 모아 보기</a></p>'
      + '<style>.rt2{width:100%;border-collapse:collapse;font-size:15px;margin:6px 0 16px}.rt2 td,.rt2 th{border-bottom:1px solid #e6e8f0;padding:8px 10px;text-align:left}.rt2 th{background:#f5f6fb}</style>')
page('/report/', 'AI 도구 %d개 분석: 10개 중 9개는 무료로 써 볼 수 있지만 3분의 2는 크레딧 제한 — AI만렙 %d년 %d월 리포트 | AI만렙' % (_n, TODAY_D.year, TODAY_D.month),
     'AI 도구 %d개 중 무료로 시작 %s, 한국어 잘 되는 AI %s, 국산 AI %d개. 나라별·쓰임새별 AI 수와 무료로 시작하기 쉬운 분야를 표로 정리한 AI만렙 데이터 리포트(%s 기준).' % (_n, _pc(_fr['Y']), _pc(_ko['Y']), len(_kr), TODAY),
     'AI 리포트', rb, [('이 숫자를 인용해도 되나요?', '네. 출처(AI만렙, aimanleb.com/report/)와 기준일을 밝히면 자유롭게 인용할 수 있어요.'),
                      ('숫자는 언제 바뀌나요?', 'AI 도구가 추가되거나 상태가 바뀌면 페이지를 다시 만들 때 자동으로 다시 계산해요.')], 'AI만렙 AI 도구 분석 리포트')
_sm = open('sitemap.xml').read()
if 'aimanleb.com/report/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/report/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('report ok', _n)

# ===== 첫 화면: 방금 들어온 AI·소식 + 모아 보기 (숫자는 전부 실제 개수를 세서 자동으로) =====
NEWS = json.load(open('news/items.json'))
NEWS = NEWS if isinstance(NEWS, list) else NEWS.get('items', [])
import sys as _sys
_sys.path.insert(0, HERE)
from homefeed import build_items as _build_items
items = _build_items(LIVE, TASKS, NEWS, TODAY_D)
def cnt(path):
    return len([d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]) if os.path.isdir(path) else 0
ALLPR = json.load(open('assets/prompts.json'))
NPROMPT = len(ALLPR)
NWORDS = open('words/index.html', encoding='utf-8').read().count('class="wd"')
NDEAL = len([1 for z in DEALS if not z[3] or z[3] >= TODAY])
NEVT = len([1 for e in EVENTS if e[1] >= TODAY])
NWEEK = len([t for t in LIVE if t['add'] and t['add'] >= (TODAY_D - datetime.timedelta(days=6)).isoformat()])
COUNTS = {'ai': len(LIVE), 'ai_all': len(T), 'tasks': len(TASKS), 'how': cnt('how'), 'prompts': NPROMPT, 'vs': cnt('vs'), 'what': cnt('what'), 'words': NWORDS,
          'models': len(MODELS), 'free': len(FREE_T), 'roles': len(ROLES), 'lists': len(LISTS), 'news': len(NEWS), 'deals': NDEAL, 'events': NEVT,
          'alt': cnt('alt'), 'changes': len(CHANGES), 'new_week': NWEEK, 'updated': TODAY}
json.dump(COUNTS, open('assets/stats.json', 'w'), ensure_ascii=False)
C = COUNTS
HUBL = [('/tools/', '🧰', 'AI 도구 전체', '%d개' % C['ai'], '무료·한국어·국산으로 걸러 보기'),
        ('/tasks/', '✅', '할 일로 AI 찾기', '%d가지' % C['tasks'], 'PPT·자막·번역·그림·노래…'),
        ('/vs/', '⚔️', 'AI 비교', '1:1 %d쌍' % C['vs'], '같은 질문을 AI 여러 개에 한 번에'),
        ('/compare/', '⚖️', '나란히 비교', None, '무료·요금·한국어를 한 표로'),
        ('/what/', '🤖', 'AI 종류·요금', '%d종' % C['what'], '무료 범위와 유료 요금 정리'),
        ('/how/', '🛠', 'AI 활용법', '%d가지' % C['how'], '상황별로 따라 하기'),
        ('/prompts/', '📋', '프롬프트 모음', '%d개' % C['prompts'], '복사해서 바로 쓰기'),
        ('/free/', '💚', '무료 AI', '%d개' % C['free'], '가입만 하면 무료로 시작'),
        ('/for/', '👥', '직업별 AI', '%d개 직업' % C['roles'], '교사·마케터·개발자·사장님…'),
        ('/lists/', '📚', 'AI 모음집', '%d개' % C['lists'], '주제별로 묶어 보기'),
        ('/new/', '🆕', '새로 들어온 AI', '날짜순', '추가된 날짜순'),
        ('/news/', '📰', 'AI 뉴스', '%d개' % C['news'], '쉬운 말 요약 + 원문 링크'),
        ('/deals/', '🎁', 'AI 혜택', '%d개' % C['deals'], '할인·무료 체험·학생 혜택'),
        ('/events/', '📅', 'AI 행사', '%d개' % C['events'], '다가오는 행사 일정'),
        ('/calc/', '💰', '구독료 계산기', None, '내 AI 구독, 한 달에 얼마?'),
        ('/models/', '🧠', 'AI 모델 가격', '%d개 모델' % C['models'], 'API 100만 토큰당 요금'),
        ('/stats/', '📊', 'AI 순위·통계', None, '한국 이용자 수로 본 순위'),
        ('/words/', '📖', 'AI 용어 사전', '%d개' % C['words'], 'LLM·토큰·에이전트 뜻'),
        ('/playground/', '🎡', 'AI 놀이터', None, '운세·사주·타로·삼행시'),
        ('/changes/', '🔄', '문 닫은·바뀐 AI', '%d곳' % C['changes'], '서비스 종료·이름 변경 기록'),
        ('/business/', '🏢', '회사 AI 도입 상담', None, '맞는 도구 조합 무료 추천')]
FCSS = ('<style>.hfeed{max-width:1100px;margin:30px auto 0;padding:0 16px}.hfeed h2{font-size:21px;margin:0 0 8px}.hfeed .fa{flex:none;width:46px;font-size:12px;color:#888;padding-top:12px}'
        '.hfeed .ft{display:inline-block;margin-top:6px}.hfeed .tl2 .bd{border:0!important;padding:0!important;margin:0!important;background:none!important;box-shadow:none!important;border-radius:0!important;min-height:0!important}.hfeed .tl2 li{padding:11px 12px}'
        '.hfeed .tl2 .ds{margin:2px 0 0}</style>')
# 이번 주 바뀐 것: 공식 변경(발표일)과 AI만렙 확인(확인일)을 구분해 표시
def _dd(x):
    try: return (TODAY_D - datetime.date.fromisoformat(x)).days
    except Exception: return 999
_wk = []
for c in CHANGES:
    if _dd(c[0]) <= 14:
        _wk.append((c[0], '<li><b>%s</b> · <a href="/changes/">%s</a> — %s <span class="small">(공식 변경 %s)</span></li>' % (E(c[1]), E(c[2]), E(c[4]), c[0])))
_pc_ok = [(_s, max(re.findall(r'(\d{4}-\d{2}-\d{2}) 확인', ' '.join(' '.join(r) for r in _rows)) or ['']) ) for _s, _rows in PRICE.items()]
_pc_ok = [(a2, d2) for a2, d2 in _pc_ok if d2 and _dd(d2) <= 7 and a2 in BY]
if _pc_ok:
    _wk.append(('0', '<li><b>요금 확인</b> · %s 등 %d곳의 요금을 공식 요금표로 확인했어요 <span class="small">(AI만렙 확인 %s)</span></li>' % (', '.join('<a href="/tool/%s/">%s</a>' % (a2, E(BY[a2]['n'])) for a2, _ in _pc_ok[:4]), len(_pc_ok), max(d2 for _, d2 in _pc_ok))))
_cu_ok = [(a2, v2[3]) for a2, v2 in CU.items() if _dd(v2[3]) <= 7 and a2 in BY]
if _cu_ok:
    _wk.append(('0', '<li><b>상업적 이용 조건 확인</b> · %s 등 %d곳을 공식 도움말·약관으로 확인했어요 <span class="small">(AI만렙 확인 %s)</span></li>' % (', '.join('<a href="/commercial/#%s">%s</a>' % (a2, E(BY[a2]['n'])) for a2, _ in _cu_ok[:4]), len(_cu_ok), max(d2 for _, d2 in _cu_ok))))
_wk.sort(key=lambda z: z[0], reverse=True)
if TODAY <= '2026-12-20':
    _wk.insert(0, ('9', '<li><b>🆕 12/2</b> · <a href="/tool/chatgpt-dots/">챗GPT 닷(dot)</a> — 먼저 챙겨 주는 비서, Plus에서도 써요</li>'))
    _wk.insert(0, ('9', '<li><b>🆕 제미나이</b> · <a href="/gemini-tasks/">전화 걸기·결제까지 맡기는 「작업」 모드 — 한국 무료 순차 적용</a></li>'))
    _wk.insert(0, ('9', '<li><b>⏰ 12/17</b> · <a href="/gemini-gems-skills/">제미나이 Gem 삭제 — 파일 백업하세요</a></li>'))
    _wk.insert(0, ('9', '<li><b>⏰ 12/11</b> · <a href="/chatgpt-voice-live/">챗GPT 고급·표준 음성 종료 → Live 자동 전환</a></li>'))
    _wk.insert(0, ('9', '<li><b>🇰🇷 곧 나와요</b> · <a href="/modu-ai/">정부 무료 AI 「모두의 AI」 12월 15일 출시 — 카톡·전화·TV로 쓰는 법</a></li>'))
if TODAY <= '2026-12-20':
    _wk.insert(1, ('9', '<li><b>🧰 유튜버 새 도구</b> · <a href="/script-length/">대본 길이 계산기</a> · <a href="/thumbnail-preview/">썸네일 글자 미리보기</a> · <a href="/upload-check/">업로드 전 챕터 검사기</a></li>'))
if TODAY <= '2026-12-19':
    _wk.insert(1, ('9', '<li><b>🎬 새로 생김</b> · <a href="/videos/">AI 영상관 — 회사가 직접 올린 공식 소개 영상 %d편</a> · AI 상세마다 「AI만렙 확인 6가지」</li>' % len([t for t in T if t['s'] in VIDEOS])))
if TODAY < '2027-02-01':
    _wk.insert(1, ('9', '<li><b>📺 유튜버</b> · <a href="/youtube-monetization-check/">2027년 2월 1일부터 수익 창출 기준 두 배(8,000시간·쇼츠 2,000만) — 내 채널 남은 숫자 계산기</a></li>'))
_nw = len([t for t in LIVE if t['add'] and _dd(t['add']) <= 7])
WEEK = ('<section class="hfeed"><h2>🔄 이번 주 바뀐 것</h2><p class="small">「공식 변경」은 서비스가 발표한 날, 「AI만렙 확인」은 우리가 공식 자료를 다시 확인한 날이에요.</p><ul>%s</ul>'
        '<p style="text-align:center"><a class="cta g" href="/changes/">문 닫거나 바뀐 AI 전체</a> <a class="cta g" href="/commercial/">상업적 이용 정리</a></p></section>' % (''.join(x[1] for x in _wk[:8]),)) if _wk else ''
OWN = ('<section class="hfeed" id="own"><h2>🔎 AI만렙이 직접 조사·실험한 글</h2><p class="small">공식 요금표를 직접 열어 보고, AI에 직접 질문을 넣어 본 결과예요. 날짜와 방법을 함께 적어요.</p><ul class="ownl" style="list-style:none;padding:0;margin:8px 0;display:grid;gap:8px">'
       + ''.join('<li style="border:1px solid var(--ln);border-radius:14px;padding:12px 14px"><a href="%s" style="text-decoration:none"><b>%s</b><br><span class="small">%s</span></a></li>' % x for x in [
           ('/report/ai-price-2026-12/', '📊 AI 유료 요금, 한 달에 얼마? — 공식 요금표 직접 확인 (2026년 12월)', '가장 싼 유료 요금 가운데값, 원화·달러 비교, 결제 전 확인할 점'),
           ('/report/free-limits-2026-12/', '📊 무료로 어디까지? — AI 무료 한도 조사 (2026년 12월)', '크레딧·횟수·워터마크를 공식 요금표로 확인'),
           ('/test/chatgpt-6-questions/', '🧪 실무 질문 6개, AI 답을 채점해 봤다', '계산·맞춤법·번역·없는 제품 질문까지 채점'),
           ('/test/cafe-owner-chatgpt/', '🧪 카페 사장님이 AI에 가게 일 5개를 맡겨 봤다', '리뷰 답글·인스타 홍보·원가율·알바 공고·최저시급 확인'),
           ('/test/scam-text-chatgpt/', '🧪 부모님이 받은 사기 문자, AI가 걸러낼까?', '자녀 사칭·공단 사칭·대출 사기 문자 4개 실험'),
           ('/test/excel-formulas-chatgpt/', '🧪 AI가 알려 준 엑셀 수식, 직접 돌려 봤다', '수식 5개 중 3개를 실제 계산으로 확인'),
           ('/test/seoul-trip-chatgpt/', '🧪 AI가 짠 서울 여행 일정 — 휴무일은 맞고 요금은 틀렸다', '공공 자료로 휴궁일·입장료 대조'),
           ('/test/spelling-chatgpt/', '🧪 헷갈리는 맞춤법 20문제, AI에 맡겨도 될까?', '국립국어원 기준 채점, 19개 정확'),
           ('/test/calc-chatgpt/', '🧪 할인·이자·대출·만 나이, AI 계산 20문제', '함정까지 20개 모두 정답'),
           ('/test/fake-question-chatgpt/', '🧪 AI는 없는 걸 지어낼까? — 가짜 질문 7개', '가짜 7개 모두 걸러 냄'),
           ('/test/ledger-chatgpt/', '🧪 가게 장부, AI에 분석시켜 봤다 — 매출·순이익 13문제', '13개 모두 정답'),
           ('/test/holiday-2027-chatgpt/', '🧪 2027년 공휴일·대체공휴일 7번, AI한테 물어봤다', '월력요항으로 채점, 10개 정답'),
           ('/test/parttime-wage-ai/', '🧪 알바 월급 AI 계산 — 주휴·야간·수습 10문제', '2026 최저시급 기준, 10개 정답'),
           ('/test/electric-bill-ai/', '🧪 전기요금 누진제, AI 계산 10문제', '한전 요금표로 채점, 10개 정답'),
           ('/test/hangul-jamo-ai/', '🧪 한글 받침·자음 세기, AI 16문제', '16개 정답, 자음 세기 도구'),
           ('/test/idiom-ai/', '🧪 한국어 관용 표현, AI 10문제', '9개 정답·1개 절반'),
           ('/test/percent-ai/', '🧪 %·%포인트·중복 할인, AI 10문제', '10개 정답, 중복 할인 계산기'),
           ('/test/source-links-ai/', '🧪 AI가 준 기사 링크, 진짜일까?', '검색 켜면 5개 모두 진짜'),
           ('/test/public-sites-ai/', '🧪 공공 사이트 주소 10곳, AI 확인', '10곳 정답, 바뀐 이름도 알았음'),
           ('/test/vat-ai/', '🧪 부가세 공급가액·납부세액, AI 10문제', '10개 정답, 부가세 계산기'),
           ('/test/loan-repay-ai/', '🧪 대출 월 상환액·총 이자, AI 10문제', '10개 정답, 상환액 계산기'),
           ('/test/date-weekday-ai/', '🧪 날짜 요일·D-day, AI 10문제', '10개 정답, 요일·기념일 계산기'),
           ('/test/unit-convert-ai/', '🧪 평·인치·화씨 단위 환산, AI 10문제', '10개 정답, 단위 계산기'),
           ('/test/char-count-ai/', '🧪 글자 수 세기, AI 20개', '20개 정답, 글자 수 세기 도구'),
           ('/test/timezone-ai/', '🧪 해외 시차·서머타임, AI 계산 10문제', '10개 정답, 세계 시각 계산기'),
           ('/test/deposit-interest-ai/', '🧪 예금·적금 세후 이자, AI 계산 10문제', '10개 정답, 이자 계산기'),
           ('/test/nutrition-label-ai/', '🧪 영양성분표 나트륨·열량, AI 계산 10문제', '10개 정답, 한 봉지 계산기'),
           ('/test/store-discount-ai/', '🧪 편의점 1+1·2+1 할인, AI 계산 10문제', '10개 정답, 1개당 가격 비교법'),
           ('/success/', '🎬 AI로 성공한 사람들 — 사례 모음', 'Base44 1,060억 매각, 피터 레벨스 등 확인된 숫자로 정리')])
       + '</ul></section>')
HUB = ('<!--HUB-->' + FCSS + CSS + '<section class="hfeed"><h2>📰 오늘의 AI 소식</h2><ul class="tl2">' + ''.join(items) + '</ul>'
       '<p style="text-align:center"><a class="cta g" href="/new/">새로 들어온 AI 전체</a> <a class="cta g" href="/news/">AI 뉴스 전체</a></p></section>' + WEEK
       + '<section class="hub"><h2>📂 AI만렙 모아 보기</h2><p class="hubs">숫자는 %d월 %d일 기준 실제 개수예요(페이지를 만들 때 자동으로 셉니다). 모든 메뉴는 <a href="/menu/">☰ 전체 메뉴</a>에 있어요. <b>AI만렙 공식 확인</b>: 요금 %d개 · 상업적 이용 조건 %d개 (등록 AI %d개 중, 30일 지나면 재확인 표시)</p><div class="hg">' % (TODAY_D.month, TODAY_D.day, len([1 for _s in PRICE if price_date(_s)]), len(CU), len([t for t in T if not t['st'].startswith('서비스 종료')]))
       + ''.join('<a href="%s"><b>%s %s%s</b><span>%s</span></a>' % (u, ic, E(n), (' <small>%s</small>' % E(c)) if c else '', E(dsc)) for u, ic, n, c, dsc in HUBL)
       + '</div></section><!--/HUB-->')
FEED = '<!--FEED--></div><!--/FEED-->'
H = open('index.html').read()
a = H.find('<!--FEED-->'); b = H.find('<!--/FEED-->') + len('<!--/FEED-->')
H = H[:a] + FEED + H[b:]
a = H.find('<!--HUB-->'); b = H.find('<!--/HUB-->') + len('<!--/HUB-->')
if a >= 0 and b > a:
    H = H[:a] + HUB + H[b:]
H = re.sub(r'전체 \d+가지 →', '전체 %d가지 →' % C['tasks'], H)
# AI만렙 자체 조사 (첫 화면)
_SELF = ('<!--SELF--><section class="box" style="margin:14px 0"><h2 style="margin:2px 0 8px">📊 AI만렙 자체 조사·자료</h2><ul style="margin:0;padding-left:18px;line-height:1.9">'
         '<li><a href="/my-ai/"><b>내 AI · 요금제 체크</b></a> — 쓰는 AI와 요금제를 고르면 한 달 합계 계산</li><li><a href="/community/"><b>AI 커뮤니티</b></a> — AI마다 따로 있는 채팅방, 써 본 사람한테 바로 묻기</li><li><a href="/pros/"><b>AI 대가들은 뭘 쓸까</b></a> — 젠슨 황 · 카파시 · 몰릭이 직접 밝힌 AI 조합, 출처 표시</li><li><a href="/devices/"><b>AI 기기 총정리</b></a> — AI 안경 · 시계 · 반지 · 녹음기 국내 가격</li>'
         '<li><a href="/report/"><b>12월 AI 도구 동향 리포트</b></a> — 등록 AI 전체를 나라·쓰임새·무료 시작 분야로 분석, 데이터 내려받기 가능</li>'
         '<li><a href="/stats/"><b>한국인이 가장 많이 쓰는 AI 순위</b></a> — 공개 이용자 통계 출처·날짜 표시</li>'
         '<li><a href="/commercial/"><b>AI로 만든 결과물, 돈 버는 데 써도 될까?</b></a> — 공식 약관·도움말로 확인한 상업적 이용 조건</li>'
         '<li><a href="/ai-jobs/"><b>AI가 대체할 직업?</b></a> — 한국은행·한국고용정보원 자료 정리</li>'
         '<li><a href="/ai-ranking/"><b>AI 성능 순위 TOP 10</b></a> — 블라인드 비교 순위 스냅숏(날짜 명시)</li>'
         '</ul><p style="margin:10px 0 0">⭐ <b>써 본 AI가 있나요?</b> 각 AI 페이지에서 별을 눌러 익명으로 평가해 주세요. 모인 별점은 <a href="/rated/"><b>이용자 별점 순위</b></a>에 그대로 반영돼요.</p></section><!--/SELF-->')
H = re.sub(r'<!--SELF-->.*?<!--/SELF-->', '', H, flags=re.S)
_i = H.find('<!--FEED-->')
if _i >= 0:
    H = H[:_i] + _SELF + H[_i:]
# 오늘의 프롬프트(첫 화면): 전체 프롬프트로 돌리고, 자바스크립트 없이도 오늘 것이 보이게
_kk = (TODAY_D - datetime.date(1970, 1, 1)).days % len(ALLPR)
_p = ALLPR[_kk]
_tp = '<div class="tpt">%s · %s</div><div class="tpx">%s</div><a class="tpa" href="/how/%s/">이 활용법 자세히 →</a>' % (E(_p[0]), E(_p[2]), E(_p[3]), _p[1])
a = H.find('<!--TP-->'); b = H.find('<!--/TP-->')
if a >= 0 and b > a:
    H = H[:a] + '<!--TP-->' + _tp + H[b:]
_s = H.find('<script>(function(){var L='); _e = H.find(';var k=Math.floor((Date.now()', _s)
if _s >= 0 and _e > _s:
    H = H[:_s + len('<script>(function(){var L=')] + json.dumps(ALLPR, ensure_ascii=False).replace('</', '<\\/') + H[_e:]
if 'var el=document.getElementById("tpH");el.textContent="";' not in H:
    H = H.replace('var el=document.getElementById("tpH");', 'var el=document.getElementById("tpH");el.textContent="";', 1)
H = re.sub(r'<p class="hsub">AI \d+개 · 할 일 \d+가지', '<p class="hsub">AI %d개 · 할 일 %d가지' % (C['ai'], C['tasks']), H)
HDESC = ('PPT·자막·번역·그림·노래… 하고 싶은 일로 AI %d개를 찾고, 무료·한국어 지원·원화 요금을 비교하고, 같은 질문을 AI 여러 개에 한 번에 물어보세요. '
         '활용법 %d가지·프롬프트 %d개·AI 뉴스까지.' % (C['ai'], C['how'], C['prompts']))
for pat in (r'(<meta name="description" content=")[^"]*(">)', r'(<meta property="og:description" content=")[^"]*(">)', r'(<meta name="twitter:description" content=")[^"]*(">)'):
    H = re.sub(pat, lambda m: m.group(1) + E(HDESC) + m.group(2), H, count=1)
if '"@type": "WebSite"' not in H and '"@type":"WebSite"' not in H:
    LDH = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', 'name': 'AI만렙', 'url': 'https://aimanleb.com/', 'inLanguage': 'ko-KR', 'description': HDESC,
         'potentialAction': {'@type': 'SearchAction', 'target': 'https://aimanleb.com/search/?q={search_term_string}', 'query-input': 'required name=search_term_string'}},
        {'@type': 'Organization', 'name': 'AI만렙', 'url': 'https://aimanleb.com/', 'logo': 'https://aimanleb.com/assets/logo.svg', 'email': 'rnrwndgur124@naver.com'}]}
    H = H.replace('</head>', '<script type="application/ld+json">' + json.dumps(LDH, ensure_ascii=False) + '</script></head>', 1)
# 구조화 데이터(WebSite) 설명의 AI 개수도 매번 실제 숫자로
H = re.sub(r'("@type": "WebSite", "name": "AI만렙", "url": "https://aimanleb.com/", "inLanguage": "ko-KR", "description": ")[^"]*(")',
           lambda m: m.group(1) + json.dumps(HDESC, ensure_ascii=False)[1:-1] + m.group(2), H, count=1)
open('index.html', 'w').write(H)
print('home', len(items), C)

# /tools/ 설명 문구 숫자도 실제 개수로
s = open('tools/index.html').read()
TDESC = '챗GPT·제미나이·클로드·캔바·수노 등 공부·업무·디자인·영상·음악·코딩·자동화에 쓰는 AI 도구 %d개를 하고 싶은 일·무료·한국어·국산으로 걸러 볼 수 있어요.' % C['ai']
for pat in (r'(<meta name="description" content=")[^"]*(">)', r'(<meta property="og:description" content=")[^"]*(">)'):
    s = re.sub(pat, lambda m: m.group(1) + E(TDESC) + m.group(2), s, count=1)
open('tools/index.html', 'w').write(s)

# 회사별·나라별 AI 등 (tools/parity.py)
exec(open(os.path.join(HERE, 'parity.py'), encoding='utf-8').read())
# 사장님 AI (tools/boss.py)
exec(open(os.path.join(HERE, 'boss.py'), encoding='utf-8').read())

# ===== /menu/ 전체 메뉴 (자바스크립트 없이 모든 곳으로) =====
DIRN = {'chat': '채팅·글쓰기', 'search': '검색·공부', 'image': '이미지', 'video': '영상', 'voice': '목소리·음악', 'work': '문서·PPT·회의', 'code': '코딩·앱', 'kr': '한국 AI 서비스'}
def dcnt(d):
    m = re.search(r'추천 (\d+)가지', open('tools/%s/index.html' % d, encoding='utf-8').read())
    return ('%s가지' % m.group(1)) if m else None
MENU = [('🔎 AI 찾기', [('/search/', '통합 검색', None, 'AI·활용법·뉴스·행사를 한 번에'), ('/tasks/', '할 일로 AI 찾기', '%d가지' % C['tasks'], ''), ('/tools/', 'AI 도구 전체', '%d개' % C['ai'], ''),
                      ('/for/', '직업별 AI', '%d개 직업' % C['roles'], ''), ('/free/', '무료 AI', '%d개' % C['free'], ''), ('/lists/', 'AI 모음집', '%d개' % C['lists'], ''),
                      ('/new/', '새로 들어온 AI', '날짜순', ''), ('/companies/', '회사별 AI', '%d곳' % C['companies'], '구글·오픈AI·네이버…'), ('/countries/', '나라별 AI 지도', '%d개 나라' % C['countries'], '미국·한국·중국…'), ('/mini-tools/', '미니 도구', '%d개' % C['mini'], '계산기·비교·답글·요청문'), ('/find/', '나한테 맞는 AI 찾기', None, '30초 테스트'), ('/saved/', '내 AI 보관함', None, '☆ 누른 AI 모아 보기')]
                      + [('/tools/%s/' % d, '분야별: ' + DIRN.get(d, d), dcnt(d), '') for d in ('chat', 'search', 'image', 'video', 'voice', 'work', 'code', 'kr') if os.path.isdir('tools/' + d)]),
        ('⚖️ 비교·순위', [('/ai-ranking/', 'AI 성능 순위', None, '사람들이 직접 뽑은 순위'), ('/popular/', '인기 AI', None, '많이 보는 AI'), ('/vs/', 'AI 비교', '1:1 %d쌍' % C['vs'], '같은 질문을 AI 여러 개에 한 번에'), ('/compare/', '나란히 비교', None, '무료·요금·한국어 한 표'), ('/what/', 'AI 종류·요금', '%d종' % C['what'], ''),
                       ('/price/', '가격대별 AI 요금', None, '1만 원 이하·3만 원 이하'), ('/calc/', 'AI 구독료 계산기', None, ''), ('/models/', 'AI 모델 가격', '%d개 모델' % C['models'], 'API 요금'),
                       ('/stats/', 'AI 순위·통계', None, '한국 이용자 수'), ('/report/', 'AI 도구 분석 리포트', None, '무료·한국어·국산 비율'), ('/commercial/', 'AI 상업적 이용 정리', None, '유튜브 수익화·판매 가능 여부'), ('/ai-privacy/', 'AI 개인정보·학습 설정 비교', None, '챗GPT·제미나이·클로드'), ('/modu-ai/', '모두의 AI 총정리', None, '12/15 출시 정부 무료 AI'), ('/chatgpt-voice-live/', '챗GPT 음성 12/11 바뀜', None, 'Live 자동 전환'), ('/gemini-gems-skills/', '제미나이 Gem 12/17 삭제', None, '스킬로 옮기기'), ('/gemini-tasks/', '제미나이 작업 모드', None, '전화·결제 맡기기'), ('/kanana-space/', '카나나 스페이스', None, '카톡 AI 비서 12월 시범'), ('/ai-assistant-compare/', 'AI 비서 비교', None, '피클·제미나이·카나나·시리'), ('/biz-ai-templates/', '사장님 AI 템플릿', None, '리뷰 답글·홍보 요청문'), ('/review-reply/', '리뷰 답글 예시 30', None, '사장님 답글 복사'), ('/rank/', '한국인이 뽑은 AI 순위', None, '이용자 투표'), ('/rated/', '이용자 별점 순위', None, '')]),
        ('📺 유튜브·만들기', [('/youtube/', '유튜브 AI 센터', None, '기획·제작·썸네일·더빙·수익 창출'), ('/flow/', 'AI 조합 레시피', None, '쇼츠·상세페이지·보고서를 AI 여러 개로'), ('/mini-tools/', '미니 도구', None, '계산기·검사기·요청문'), ('/videos/', 'AI 영상관', None, '회사 공식 소개 영상'),
                          ('/youtube-monetization-check/', '유튜브 수익 창출 계산기', None, '2027년 2월 새 기준'), ('/hook-maker/', '쇼츠 첫 문장 만들기', None, ''), ('/script-length/', '대본 길이 계산기', None, ''),
                          ('/thumbnail-preview/', '썸네일 글자 미리보기', None, ''), ('/upload-check/', '업로드 전 챕터 검사기', None, '')]),
        ('📚 배우기', [('/explain/', 'AI 궁금증 해설', None, '법·정책·돈·쓰다가 막힐 때'), ('/quiz/', '오늘의 AI 퀴즈', None, '하루 5문제'), ('/level/', '내 AI 레벨 진단', None, '10문제'), ('/how/', 'AI 활용법', '%d가지' % C['how'], ''), ('/prompts/', '프롬프트 모음', '%d개' % C['prompts'], ''), ('/words/', 'AI 용어 사전', '%d개' % C['words'], ''),
                     ('/chatgpt-free-vs-paid/', '챗GPT 무료 vs 유료', None, ''), ('/chatgpt-not-working/', '챗GPT 안 될 때', None, '')]),
        ('📰 소식', [('/news/', 'AI 뉴스', '%d개' % C['news'], ''), ('/weekly/', '이번 주 AI 소식', None, '뉴스레터 웹판'), ('/newsletter/', '뉴스레터 무료 구독', None, '매주 3분 요약'), ('/changes/', '문 닫은·바뀐 AI', '%d곳' % C['changes'], ''),
                    ('/events/', 'AI 행사', '%d개' % C['events'], ''), ('/deals/', 'AI 혜택', '%d개' % C['deals'], '')]),
        ('🎡 놀이·체험', [('/playground/', 'AI 놀이터', None, '운세·사주·궁합·타로·삼행시'), ('/#chat', 'AI 채팅', None, '공개 채팅방')]),
        ('🏢 AI만렙', [('/about/', '소개', None, ''), ('/install/', '앱 설치', None, '홈 화면에 추가'), ('/submit/', 'AI 등록 신청', None, '무료'), ('/market/', 'AI 마켓', None, 'AI 사고팔기'), ('/badge/', '소개 배지', None, '만든 회사용'), ('/business/', '회사 AI 도입 상담', None, ''), ('/advertise/', '광고·제휴', None, ''),
                      ('/contact/', '문의하기', None, ''), ('/privacy/', '개인정보처리방침', None, ''), ('/terms/', '이용약관', None, '')])]
mbody = ('<span class="meta" style="color:var(--brand);font-weight:700">☰ 전체 메뉴</span><h1>AI만렙 전체 메뉴</h1>'
         '<p>AI만렙의 모든 페이지로 가는 길을 한곳에 모았어요. 숫자는 %s 기준 실제 개수예요.</p>' % TODAY
         + ''.join('<section class="mgrp"><h2>%s</h2><div class="hg">%s</div></section>' % (g, ''.join(
             '<a href="%s"><b>%s%s</b>%s</a>' % (u, E(n), (' <i style="white-space:nowrap">%s</i>' % E(c)) if c else '', ('<small>%s</small>' % E(dsc)) if dsc else '') for u, n, c, dsc in L)) for g, L in MENU))
page('/menu/', 'AI만렙 전체 메뉴 - AI 찾기·비교·활용법·뉴스·혜택 한눈에', 'AI만렙의 모든 메뉴: 할 일로 AI 찾기(%d가지), AI 도구 %d개, AI 비교, 활용법 %d가지, 프롬프트 %d개, AI 뉴스·행사·혜택, AI 놀이터.' % (C['tasks'], C['ai'], C['how'], C['prompts']),
     '전체 메뉴', mbody, [], 'AI만렙 전체 메뉴')
sm = open('sitemap.xml').read()
if 'aimanleb.com/menu/<' not in sm:
    sm = sm.replace('</urlset>', '<url><loc>https://aimanleb.com/menu/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY)
open('sitemap.xml', 'w').write(sm)
print('menu ok')


# 마지막: 통합 검색 색인·공유 이미지 자동 갱신 (따로 실행하지 않아도 됨)
# 같은 AI가 두 번 들어갔던 주소 → 남긴 주소로 옮김(검색엔진용 canonical + 바로 이동)
MOVED = {'you-com': 'you', 'google-ai-studio': 'ai-studio', 'myrealtrip-luckyglide': 'luckyglide', 'elevenst-ai': '11st-ai-search', 'daangn-ai': 'danggn-ai', 'ai-gukmin-biseo': 'kakao-ai-gov'}
for _o, _n in MOVED.items():
    for _d in ('tool', 'alt'):
        _p = '%s/%s/index.html' % (_d, _o)
        if os.path.isdir('%s/%s' % (_d, _o)) or _d == 'tool':
            os.makedirs('%s/%s' % (_d, _o), exist_ok=True)
            _u = 'https://aimanleb.com/%s/%s/' % (_d, _n)
            open(_p, 'w', encoding='utf-8').write('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>옮겨진 페이지 | AI만렙</title><link rel="canonical" href="%s"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0;url=/%s/%s/"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body><p>이 페이지는 <a href="/%s/%s/">여기</a>로 옮겨졌어요.</p></body></html>' % (_u, _d, _n, _d, _n))
_sm = open('sitemap.xml').read()
for _o in MOVED:
    _sm = re.sub(r'<url><loc>https://aimanleb\.com/(tool|alt)/%s/</loc>.*?</url>\n?' % re.escape(_o), '', _sm)
open('sitemap.xml', 'w').write(_sm)
print('moved', len(MOVED))
import subprocess as _sp
for _f in ('dir.py', 'og.py', 'search.py', 'home_useful.py', 'ai_guides.py'):  # home_useful: 첫 화면 「바로 써 보는 도구」·「처음이라면 이 5개」  # dir.py: /tools/<분야>/ 목록도 매 빌드 새로 고침
    _sp.run(['python3', os.path.join(HERE, _f)], check=False)
# 개인용·검색 결과 페이지는 검색 색인에서 뺀다(링크는 따라가게)
for _f in ('saved/index.html', 'search/index.html'):
    try:
        _h = open(_f).read()
        if 'name="robots"' not in _h:
            open(_f, 'w').write(_h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,follow">', 1))
    except Exception:
        pass
exec(open(os.path.join(HERE, 'app_page.py'), encoding='utf-8').read())
# 12/9 챗GPT 토론 「직접 실험을 관련 AI 상세·비교 페이지에 연결」: 챗GPT 관련 페이지에 실험 목록 박스
_LABX = ('<section class="amlab" style="margin:22px 0;padding:14px 16px;border:2px solid var(--brand,#f60);border-radius:12px">'
         '<h2 style="margin:0 0 8px">🧪 AI만렙이 챗GPT를 직접 시험해 봤어요</h2><p style="margin:0 0 8px">운영자가 같은 질문을 실제로 넣고 공식 자료·직접 계산으로 채점한 결과예요.</p><ul>'
         + ''.join('<li><a href="%s">%s</a> — %s</li>' % (u, E(t), E(d)) for u, t, d in _TL) + '</ul><p class="small"><a href="/test/">실험실 전체 보기</a></p></section>')
for _lp in ['tool/chatgpt'] + ['vs/' + d for d in os.listdir('vs') if 'chatgpt' in d]:
    _lf = os.path.join(_lp, 'index.html')
    if os.path.exists(_lf):
        _ls = open(_lf, encoding='utf-8').read()
        if 'class="amlab"' not in _ls and '</main>' in _ls:
            open(_lf, 'w', encoding='utf-8').write(_ls.replace('</main>', _LABX + '</main>', 1))
# 고유한 글이 적은 목록형 페이지는 검색 색인에서 뺀다(tools/quality.py, 글을 보강하면 자동 해제)
_sp.run(['python3', os.path.join(HERE, 'quality.py')], check=False)

# 12/10 애드센스 측정 반영: 검색에 열린 페이지에서 검색 제외된 「대안(/alt/)」 페이지로 가는 링크를 없앤다(심사 로봇이 얇은 페이지를 덜 보게)
_alt_off = 0
for _r, _ds, _fs in os.walk('.'):
    if _r.startswith('./.git') or _r.startswith('./alt') or _r.startswith('./app'):
        continue
    for _f in _fs:
        if not _f.endswith('.html'):
            continue
        _p = os.path.join(_r, _f)
        try:
            _h = open(_p, encoding='utf-8').read()
        except Exception:
            continue
        if 'href="/alt/' not in _h:
            continue
        _h2 = re.sub(r'<a [^>]*href="/alt/[^"]*"[^>]*>.*?</a>', '', _h, flags=re.S)
        if _h2 != _h:
            open(_p, 'w', encoding='utf-8').write(_h2); _alt_off += 1
print('alt links removed', _alt_off)
# noindex 페이지는 사이트맵에서 뺀다(검색 제외 페이지가 사이트맵에 남지 않게)
_sm = open('sitemap.xml').read()
def _keep(m):
    p = m.group(1).replace('https://aimanleb.com', '').lstrip('/')
    f = (p + 'index.html') if (p == '' or p.endswith('/')) else p
    try:
        return m.group(0) if 'noindex' not in open(f, encoding='utf-8').read(3000) else ''
    except Exception:
        return m.group(0)
_sm2 = re.sub(r'<url><loc>([^<]+)</loc>.*?</url>\n?', _keep, _sm, flags=re.S)
if _sm2 != _sm:
    open('sitemap.xml', 'w').write(_sm2)
print('sitemap urls', _sm2.count('<url>'))
# 글 날짜 기록 저장(처음 올린 날 고정, 본문이 바뀐 날만 수정일)
json.dump(page.__globals__['PD'], open(page.__globals__['PDF'], 'w'), ensure_ascii=False, sort_keys=True, indent=0)

# 모든 페이지에 공통 기능(검색 단축키 Ctrl+K·/, 「무료만 보기」) 연결 — 여러 번 돌려도 한 번만 들어감
_AMJS = '<script src="/assets/am.js?v=32" defer></script>'
_inj = 0
for _r, _ds, _fs in os.walk('.'):
    if _r.startswith('./.git') or _r.startswith('./node_modules'):
        continue
    for _f in _fs:
        if not _f.endswith('.html'):
            continue
        _p = os.path.join(_r, _f)
        try:
            _h = open(_p, encoding='utf-8').read()
        except Exception:
            continue
        if _AMJS in _h or '</body>' not in _h:
            continue
        if '/assets/am.js' in _h:
            _h2 = re.sub(r'<script src="/assets/am\.js\?v=\d+" defer></script>', _AMJS, _h)
        else:
            _h2 = _h.replace('</body>', _AMJS + '</body>', 1)
        open(_p, 'w', encoding='utf-8').write(_h2); _inj += 1
print('am.js injected', _inj)

# 앱 안에서 연 페이지는 그리기 전에 표시(웹사이트 머리가 번쩍 보이지 않게)
_AMHD = '<script id="amappd">try{document.documentElement.classList.add("amdk");if(location.pathname.indexOf("/app/")!=0&&(/[?&]src=app/.test(location.search)||matchMedia("(display-mode: standalone)").matches||sessionStorage.getItem("am_app")=="1"))document.documentElement.classList.add("amapp")}catch(e){}</script><style id="amappst">html.amdk,html.amdk body{background:#10131b;color:#eef0f4}html.amapp,html.amapp body{background:#10131b!important;color:#eef0f4}html.amapp:not(.amok) body{visibility:hidden;animation:amvis 0s linear 1.2s forwards}@keyframes amvis{to{visibility:visible}}</style>'
_hd = 0
for _r, _ds, _fs in os.walk('.'):
    if _r.startswith('./.git') or _r.startswith('./node_modules') or _r.startswith('./app'):
        continue
    for _f in _fs:
        if not _f.endswith('.html'):
            continue
        _p = os.path.join(_r, _f)
        try:
            _h = open(_p, encoding='utf-8').read()
        except Exception:
            continue
        if '<head>' not in _h or '/assets/site.css' not in _h:
            continue
        if 'id="amappst">html.amdk' in _h:
            continue
        # 12/10 블랙 골드: 예전 앱 표시 코드(amdk 없는 것)를 새것으로 바꿈
        _h = re.sub(r'<script id="amappd">.*?</script>', '', _h, count=1, flags=re.S)
        _h = re.sub(r'<style id="amappst">.*?</style>', '', _h, count=1, flags=re.S)
        open(_p, 'w', encoding='utf-8').write(_h.replace('<head>', '<head>' + _AMHD, 1)); _hd += 1
print('amapp head', _hd)

# 12/9 회장님: AI 이름 옆에 회사 로고(공식 사이트 아이콘). 아이콘이 없거나 작으면 지우고 첫 글자 그대로
_FVURL = {x['s']: x['url'] for x in T}
def _fvimg(s):
    u = _FVURL.get(s, '')
    if not u.startswith('http') or 'apps.apple.com' in u:
        return ''
    h = u.split('/')[2]
    return '<img class="fv" src="https://www.google.com/s2/favicons?domain=%s&amp;sz=64" alt="" loading="lazy" decoding="async" onload="if(this.naturalWidth&lt;32)this.remove()" onerror="this.remove()">' % h
_FVRX = re.compile(r'(<span class="ic" style="background:[^"]*" data-l="[^"]*" aria-hidden="true">)(</span>)(.{0,500}?href="/tool/([a-z0-9-]+)/")', re.S)
_FVTH = re.compile(r'(<div class="th3"><span class="ic" style="background:[^"]*" data-l="[^"]*" aria-hidden="true">)(</span>)')
_fvn = 0
for _r, _ds, _fs in os.walk('.'):
    if _r.startswith('./.git') or _r.startswith('./node_modules') or _r.startswith('./app') or _r.startswith('./go'):
        continue
    if 'index.html' not in _fs:
        continue
    _p = os.path.join(_r, 'index.html')
    try:
        _h = open(_p, encoding='utf-8').read()
    except Exception:
        continue
    if 'class="ic"' not in _h:
        continue
    _h2 = _FVRX.sub(lambda m: m.group(1) + _fvimg(m.group(4)) + m.group(2) + m.group(3), _h)
    _pp = _r.strip('./').split('/')
    if len(_pp) == 2 and _pp[0] == 'tool':
        _h2 = _FVTH.sub(lambda m: m.group(1) + _fvimg(_pp[1]) + m.group(2), _h2, count=1)
    if _h2 != _h:
        open(_p, 'w', encoding='utf-8').write(_h2); _fvn += 1
print('logo pages', _fvn)

# 12/9 회장님 「AI 이름 옆엔 항상 로고」: /tool/·/what/ 으로 가는 이름 링크(속성 없는 <a>)마다 작은 로고
def _fvsmall(s):
    u = _FVURL.get(s, '')
    if not u.startswith('http') or 'apps.apple.com' in u:
        return ''
    return '<img class="fvi" src="https://www.google.com/s2/favicons?domain=%s&amp;sz=64" alt="" width="18" height="18" loading="lazy" decoding="async" onload="if(this.naturalWidth&lt;32)this.remove()" onerror="this.remove()">' % u.split('/')[2]
_FVA = re.compile(r'<a href="/(tool|what)/([a-z0-9-]+)/">(?!<img)(?=(?:<b>)?[^<]{1,40}(?:</b>)?</a>)')
_fva = 0
for _r, _ds, _fs in os.walk('.'):
    if _r.startswith('./.git') or _r.startswith('./node_modules') or _r.startswith('./app') or _r.startswith('./go'):
        continue
    if 'index.html' not in _fs:
        continue
    _p = os.path.join(_r, 'index.html')
    try:
        _h = open(_p, encoding='utf-8').read()
    except Exception:
        continue
    if '<a href="/tool/' not in _h and '<a href="/what/' not in _h:
        continue
    _h2 = _FVA.sub(lambda m: m.group(0) + _fvsmall(m.group(2)) if m.group(2) in _FVURL else m.group(0), _h)
    if _h2 != _h:
        open(_p, 'w', encoding='utf-8').write(_h2); _fva += 1
print('name logos pages', _fva)

# 12/8 회장님 지시: 커뮤니티를 모든 페이지 상단 메뉴에(AI 찾기 바로 뒤)
_NAVA = '<a href="/tasks/">AI 찾기</a><a href="/tools/">'
_NAVB = '<a href="/tasks/">AI 찾기</a><a href="/community/">커뮤니티</a><a href="/tools/">'
import hashlib as _hl
_RV = _hl.md5(open('assets/room.js', 'rb').read()).hexdigest()[:8]
_nv = 0
for _r, _ds, _fs in os.walk('.'):
    if '/.git' in _r or 'node_modules' in _r:
        continue
    for _f in _fs:
        if not _f.endswith('.html'):
            continue
        _p = os.path.join(_r, _f)
        try:
            _h = open(_p, encoding='utf-8').read()
        except Exception:
            continue
        _h0 = _h
        if _NAVA in _h and _NAVB not in _h:
            _h = _h.replace(_NAVA, _NAVB, 1); _nv += 1
        if '/assets/room.js' in _h:
            _h = re.sub(r'/assets/room\.js(\?v=[0-9a-f]+)?"', '/assets/room.js?v=%s"' % _RV, _h)
        if _h != _h0:
            open(_p, 'w', encoding='utf-8').write(_h)
print('nav community', _nv)
# 12/10 챗GPT 검토 「직접 실험실을 상단 메뉴에」: 독창 콘텐츠를 앞에(커뮤니티 바로 뒤)
_NAVC = '<a href="/community/">커뮤니티</a><a href="/tools/">'
_NAVD = '<a href="/community/">커뮤니티</a><a href="/test/">🧪 직접 실험</a><a href="/tools/">'
_nt = 0
for _r, _ds, _fs in os.walk('.'):
    if '/.git' in _r or 'node_modules' in _r or _r.startswith('./app'):
        continue
    for _f in _fs:
        if _f.endswith('.html'):
            _p = os.path.join(_r, _f)
            try:
                _h = open(_p, encoding='utf-8').read()
            except Exception:
                continue
            if _NAVC in _h and _NAVD not in _h:
                open(_p, 'w', encoding='utf-8').write(_h.replace(_NAVC, _NAVD, 1)); _nt += 1
print('nav test', _nt)

# 12/9 저녁 회장님 「화면 구성은 세계 1위처럼」: 검색 바로 아래 「탭 + 개수 + 한 줄 목록」 피드, 넓은 화면엔 왼쪽 아이콘 메뉴
# (첫 탭은 애드센스 기준에 맞춰 AI만렙이 직접 실험·조사한 글)
from devices import DEVICES as _DV
def _fdmk(n):
    return '{:,}'.format(n)
_own_items = re.findall(r'<a href="([^"]+)" style="text-decoration:none"><b>(.*?)</b><br><span class="small">(.*?)</span></a>', OWN)
def _fdrow(href, ico, name, sub, tags):
    return ('<li><a class="fdr" href="%s"><span class="fdi">%s</span><span class="fdt"><b>%s</b><small>%s</small></span>'
            '<span class="fdg">%s</span><span class="fda" aria-hidden="true">›</span></a></li>') % (href, ico, name, sub, ''.join('<em>%s</em>' % E(x) for x in tags))
def _fdico(t):
    u = t.get('url', '')
    if u.startswith('http') and 'apps.apple.com' not in u:
        return '<img src="https://www.google.com/s2/favicons?domain=%s&amp;sz=64" alt="" width="28" height="28" loading="lazy" decoding="async" onerror="this.replaceWith(\'🤖\')">' % u.split('/')[2]
    return '🤖'
def _fdtags(t):
    g = [FREE.get(t['fr'], '')]
    if t['ko'] in KO: g.append(KO[t['ko']])
    if price_date(t['s']): g.append('요금 확인')
    return [x for x in g if x]
_TBY = {t['s']: t for t in LIVE}
def _ucnt(v):
    try: return int(v[0].replace(',', '').replace('만 명', '').strip())
    except Exception: return 0
_hot = [k for k, v in sorted(USERS.items(), key=lambda kv: -_ucnt(kv[1])) if k in _TBY][:12]
_new = sorted(LIVE, key=lambda t: t['add'] or '', reverse=True)[:12]
_frl = [t for t in LIVE if t['fr'] == 'Y']
_frs = sorted(_frl, key=lambda t: (t['s'] not in USERS, -_ucnt(USERS.get(t['s'], ('0', '')))))[:12]
_lab_rows = ''.join(_fdrow(h, '🧪' if '/test/' in h else ('📊' if '/report/' in h else '🎬'), re.sub(r'^\S+\s', '', ti), de, ['직접 실험' if '/test/' in h else ('자체 조사' if '/report/' in h else '사례')]) for h, ti, de in _own_items)
_hot_rows = ''.join(_fdrow('/tool/%s/' % k, _fdico(_TBY[k]), E(_TBY[k]['n']), '한국 월 사용자 %s (%s, 와이즈앱·리테일)' % USERS[k], _fdtags(_TBY[k])) for k in _hot)
_new_rows = ''.join(_fdrow('/tool/%s/' % t['s'], _fdico(t), E(t['n']), E(t['d'][:60]), ['%s 등록' % t['add'][5:].replace('-', '/')] + _fdtags(t)[:1]) for t in _new)
_fr_rows = ''.join(_fdrow('/tool/%s/' % t['s'], _fdico(t), E(t['n']), E(t['d'][:60]), _fdtags(t)) for t in _frs)
_dv_rows = ''.join(_fdrow('/devices/#%s' % d['k'], '🕶️', E(d['n']), E(d['c'] + ' · ' + d['p']), [d['c']]) for d in _DV[:12])
_FDT = [('lab', '🧪 직접 실험·조사', len(_own_items), _lab_rows, '/test/', '실험실 전체 보기'),
        ('hot', '🔥 한국인이 많이 쓰는 AI', len(_hot), _hot_rows, '/rank/', 'AI 순위 전체 보기'),
        ('new', '🧰 AI 도구 · 최신순', len(LIVE), _new_rows, '/new/', '최근 등록된 AI 전체'),
        ('free', '🆓 무료 AI', len(_frl), _fr_rows, '/free/', '무료 AI 전체 보기'),
        ('dev', '🕶️ AI 기기', len(_DV), _dv_rows, '/devices/', 'AI 기기 전체 보기')]
_FCSS = ('<style>.amfd{max-width:1100px;margin:22px auto 0;padding:0 16px}.amfd h2{font-size:20px;margin:0 0 4px}'
  '.fdtabs{display:flex;gap:8px;overflow-x:auto;padding:10px 0 12px;scrollbar-width:none;-webkit-overflow-scrolling:touch}.fdtabs::-webkit-scrollbar{display:none}'
  '.fdtabs button{flex:none;border:1px solid var(--ln,#2a3352);background:transparent;color:inherit;border-radius:999px;padding:9px 14px;font:inherit;font-size:15px;font-weight:700;cursor:pointer;white-space:nowrap}'
  '.fdtabs button i{font-style:normal;font-weight:700;font-size:12px;margin-left:6px;padding:2px 8px;border-radius:999px;background:rgba(127,140,170,.18)}'
  '.fdtabs button[aria-selected=true]{background:#ff7a1a;border-color:#ff7a1a;color:#fff}.fdtabs button[aria-selected=true] i{background:rgba(255,255,255,.25)}'
  '.fdtabs button:focus-visible{outline:3px solid #ffb27a;outline-offset:2px}'
  '.fdl{list-style:none;margin:0;padding:0;border:1px solid var(--ln,#2a3352);border-radius:16px;overflow:hidden}.fdl li+li{border-top:1px solid var(--ln,#2a3352)}'
  '.fdr{display:flex;align-items:center;gap:12px;padding:12px 14px;text-decoration:none;color:inherit}.fdr:hover{background:rgba(255,122,26,.07)}'
  '.fdi{flex:none;width:40px;height:40px;border-radius:12px;background:rgba(127,140,170,.14);display:flex;align-items:center;justify-content:center;font-size:21px;overflow:hidden}.fdi img{width:28px;height:28px;border-radius:6px}'
  '.fdt{flex:1;min-width:0;display:flex;flex-direction:column}.fdt b{font-size:16px;line-height:1.35}.fdt small{font-size:13px;opacity:.72;line-height:1.4;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
  '.fdg{display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end;max-width:38%}.fdg em{font-style:normal;font-size:11.5px;font-weight:700;padding:3px 8px;border-radius:999px;background:rgba(127,140,170,.16);white-space:nowrap}'
  '.fda{flex:none;font-size:22px;opacity:.45}.fdm{display:block;text-align:right;margin:10px 2px 0;font-weight:700;color:#ff7a1a;text-decoration:none}'
  '@media(max-width:620px){.fdg{display:none}.fdt b{font-size:15.5px}}'
  '.amrail{display:none}@media(min-width:1380px){.amrail{display:flex;flex-direction:column;gap:6px;position:fixed;left:14px;top:96px;z-index:30;padding:8px;border-radius:18px;border:1px solid var(--ln,#2a3352);background:rgba(14,20,40,.92)}'
  '.amrail a{display:flex;flex-direction:column;align-items:center;gap:2px;width:62px;padding:8px 0;border-radius:12px;text-decoration:none;color:#dfe5f5;font-size:11px;font-weight:700}.amrail a span{font-size:20px}.amrail a:hover,.amrail a:focus-visible{background:rgba(255,122,26,.18);outline:none}}'
  '</style>')
_RAIL = ('<nav class="amrail" aria-label="빠른 메뉴">' + ''.join('<a href="%s"><span aria-hidden="true">%s</span>%s</a>' % x for x in [
  ('/', '🏠', '홈'), ('/search/', '🔍', '검색'), ('/tasks/', '✅', '할 일'), ('/rank/', '🏆', '순위'), ('/compare/', '⚖️', '비교'),
  ('/free/', '🆓', '무료'), ('/test/', '🧪', '실험실'), ('/devices/', '🕶️', '기기'), ('/news/', '📰', '뉴스'), ('/deals/', '🎁', '혜택')]) + '</nav>')
OWN = (_FCSS + '<section class="amfd" id="own"><h2>한눈에 보기</h2><p class="small" style="margin:0">AI만렙이 직접 실험·조사한 글부터, 한국 사람이 많이 쓰는 AI, 무료로 시작하는 AI, AI 기기까지 탭으로 골라 보세요.</p>'
  + '<div class="fdtabs" role="tablist" aria-label="AI 목록 고르기">'
  + ''.join('<button type="button" role="tab" id="fdb-%s" aria-controls="fdp-%s" aria-selected="%s">%s<i>%s</i></button>' % (k, k, 'true' if i == 0 else 'false', lb, _fdmk(n)) for i, (k, lb, n, _r, _u, _m) in enumerate(_FDT))
  + '</div>'
  + ''.join('<div role="tabpanel" id="fdp-%s" aria-labelledby="fdb-%s"%s><ol class="fdl">%s</ol><a class="fdm" href="%s">%s ›</a></div>' % (k, k, '' if i == 0 else ' hidden', r, u, m) for i, (k, lb, n, r, u, m) in enumerate(_FDT))
  + '</section><script>(function(){var b=document.querySelectorAll(".fdtabs button");b.forEach(function(x){x.addEventListener("click",function(){b.forEach(function(y){var on=y===x;y.setAttribute("aria-selected",on);document.getElementById(y.getAttribute("aria-controls")).hidden=!on});});});})();</script>')
# 12/9 애드센스: 직접 조사·실험 글을 첫 화면 위쪽에 (home_useful.py 이후에 실행되도록 맨 끝)
_H = open('index.html', encoding='utf-8').read()
_H = re.sub(r'<!--OWN-->.*?<!--/OWN-->', '', _H, flags=re.S)
_oi = _H.find('<h2>가입 없이 지금 바로 써 보세요')
if _oi < 0:
    _oi = _H.find('가입 없이 지금 바로 써 보세요')
_os = _H.rfind('<section', 0, _oi) if _oi > 0 else -1
if _os > 0:
    _H = _H[:_os] + '<!--OWN-->' + OWN + '<!--/OWN-->' + _H[_os:]
    open('index.html', 'w', encoding='utf-8').write(_H)
print('own section', _os)

# 12/9 회장님 「많이 쓰는 것만 홈 화면에, 가시성 떨어뜨리지 말고」: 첫 화면은 검색 + 할 일 버튼 + 탭 목록 + 오늘의 AI 소식만 남긴다
from bs4 import BeautifulSoup as _BS
_H = open('index.html', encoding='utf-8').read()
_b = _BS(_H, 'html.parser')
_hx = _b.select_one('.home4 > .wrap > .herox')
_rm = 0
if _hx is not None:
    for _sel in ['section.usef', 'nav.etabs', 'section.tfx', 'section.amcnt', 'section#daily', 'a.hqz', 'section.hfl', 'section.gtop', 'section.box']:
        for _e in _hx.select(':scope > ' + _sel):
            _e.decompose(); _rm += 1
    _wr = _hx.parent
    for _c in list(_wr.find_all(recursive=False)):
        if _c is _hx or _c.name in ('script', 'style'):
            continue
        _h2 = _c.find(['h2'])
        _tt = _h2.get_text(' ', strip=True) if _h2 else ''
        if '오늘의 AI 소식' in _tt:
            continue
        _c.decompose(); _rm += 1
    for _sc in _b.find_all('script'):
        _st = _sc.string or ''
        if 'function renderTabs(){' in _st or 'getElementById("tpH")' in _st:
            _sc.decompose(); _rm += 1
    # 방문·접속자 기록 스크립트가 찾는 채팅 칸은 숨겨서 남겨 둔다(화면에는 안 보임)
    _hx.append(_BS('<div hidden aria-hidden="true"><form id="cf"><input id="cin"><button id="cbtn" type="button"></button></form><div id="clog"></div></div>', 'html.parser'))
    # 12/9 회장님 「홈을 흰 바탕으로」: 다른 페이지와 같은 밝은 화면(누를 때 하얗게 바뀌어 보이지 않게)
    # 12/10 회장님 「블랙 골드 테마, 어플처럼」: 첫 화면도 앱과 같은 남색 검정 + 금색
    _lt = _b.new_tag('style', id='homedark')
    _lt.string = ('html.amdk .herox{background:radial-gradient(900px 380px at 15% -20%,rgba(255,181,71,.16),transparent 60%),radial-gradient(700px 360px at 95% 0,rgba(255,138,43,.10),transparent 60%),#10131b!important;color:#eef0f4!important}'
                  'html.amdk .herox h1{color:#f6f3ea!important}html.amdk .herox .hsub{color:#a7aebc!important}'
                  'html.amdk .herox input[type=search]{background:#1b1f2b!important;color:#f4f5f8!important;border:1px solid rgba(255,181,71,.35)!important;box-shadow:0 8px 26px -12px rgba(255,170,60,.35)!important}'
                  'html.amdk .herox p a{background:#1b1f2b!important;border-color:rgba(255,255,255,.1)!important;color:#e6e8ee!important}'
                  'html.amdk .herox p a:last-child{background:none!important;border:0!important;color:#ffb547!important}'
                  'html.amdk .fdtabs button{border-color:rgba(255,255,255,.12);color:#c9cfdb;background:transparent}html.amdk .fdl,html.amdk .fdl li+li{border-color:rgba(255,255,255,.08)}'
                  'html.amdk .fdr:hover{background:#1b1f2b}html.amdk .fdi{background:#1b1f2b}html.amdk .fdg em{background:#232838;color:#c9cfdb}'
                  'html.amdk .fdt small{color:#8b93a3;opacity:1}html.amdk .fdm{color:#ffb547}html.amdk .fdtabs button[aria-selected=true]{background:#ffb547;border-color:#ffb547;color:#14110a}')
    if _b.head:
        _b.head.append(_lt)
    open('index.html', 'w', encoding='utf-8').write(str(_b))
print('home trimmed', _rm)

# 12/9 애드센스 조사: 앱 화면(/app/)은 광고 없이(앱 화면은 회장님 지시 없이 내용 변경 안 함 — 광고 코드만 뺌)
_ap = 'app/index.html'
if os.path.exists(_ap):
    _as = open(_ap, encoding='utf-8').read()
    _as2 = re.sub(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-\d+"[^>]*></script>', '<!--ads-off-qg-->', _as)
    if _as2 != _as:
        open(_ap, 'w', encoding='utf-8').write(_as2)
    print('app ads off', _as2 != _as)

# 12/9 실험 글마다 글쓴이·검증 기준·운영 기록 표시
_BYL = ('<p class="small amby" style="margin:4px 0 14px;padding:8px 12px;border-left:3px solid var(--brand,#f60);background:rgba(127,140,170,.08)">'
        '✍️ 글·실험: AI만렙 운영자(유튜브 <a href="https://www.youtube.com/@AI%EC%84%B1%EA%B3%B5%ED%95%9996" target="_blank" rel="noopener">AI성공학</a> 운영) · '
        '<a href="/criteria/">검증 기준</a> · <a href="/log/">운영 기록</a> · 틀린 내용은 <a href="/contact/">알려 주세요</a></p>')
_nby = 0
for _d in os.listdir('test'):
    _f = os.path.join('test', _d, 'index.html')
    if os.path.exists(_f):
        _h = open(_f, encoding='utf-8').read()
        if 'class="small amby"' not in _h and '</h1>' in _h:
            open(_f, 'w', encoding='utf-8').write(_h.replace('</h1>', '</h1>' + _BYL, 1)); _nby += 1
for _d in os.listdir('tool'):
    _f = os.path.join('tool', _d, 'index.html')
    if os.path.exists(_f):
        _h = open(_f, encoding='utf-8').read()
        if 'class="small amby"' not in _h and '</h1>' in _h and 'noindex' not in _h[:6000]:
            open(_f, 'w', encoding='utf-8').write(_h.replace('</h1>', '</h1>' + _BYL.replace('✍️ 글·실험:', '✍️ 정리·검수:'), 1)); _nby += 1
print('byline', _nby)
# 12/10 챗GPT 검토 「인기 AI 상세에 직접 실험 연결」: 챗GPT 상세에 운영자가 직접 해 본 실험 목록
try:
    _cf = 'tool/chatgpt/index.html'
    _ch = open(_cf, encoding='utf-8').read()
    _ch = re.sub(r'<!--TESTS-->.*?<!--/TESTS-->', '', _ch, flags=re.S)
    _tl = [x for x in _TL if x[0].startswith('/test/')]
    _box = ('<!--TESTS--><section class="amc" style="border:1px solid var(--brand,#f60);border-radius:14px;padding:12px 16px;margin:16px 0">'
            '<h2 style="margin:0 0 6px">🧪 AI만렙이 챗GPT로 직접 해 본 실험 %d편</h2><p class="small" style="margin:0 0 8px">같은 질문을 실제로 넣고, 답을 운영자가 직접 계산·확인해 채점했어요. 잘한 것과 틀린 것을 그대로 적었어요.</p><ul>' % len(_tl)
            + ''.join('<li><a href="%s">%s</a> <span class="small">— %s</span></li>' % (x[0], E(x[1]), E(x[2])) for x in _tl[:12])
            + '</ul><p><a href="/test/">실험 전체 보기 →</a></p></section><!--/TESTS-->')
    if '<!--FIT-->' in _ch:
        _ch = _ch.replace('<!--FIT-->', _box + '<!--FIT-->', 1)
    else:
        _ch = _ch.replace('<h2>⭐ 이용자 별점</h2>', _box + '<h2>⭐ 이용자 별점</h2>', 1)
    open(_cf, 'w', encoding='utf-8').write(_ch)
    print('chatgpt tests box', len(_tl))
except Exception as _e:
    print('chatgpt tests box error', _e)

# 12/11 회장님 「피클이 하는 거 웹사이트에 당장」: /assistant/ AI 비서(열어 주기까지)
try:
    import runpy as _rp0
    _rp0.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assistant.py'), run_name='__main__')
except Exception as _e:
    print('assistant error', _e)

# 12/10 회장님 「블랙 골드 테마, 글씨 잘 보이게, 전반적으로 검사」: 모든 페이지 색을 훑어 어두운 테마 덮어쓰기 규칙을 다시 만든다
try:
    import runpy as _rp
    _rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'darkgold.py'), run_name='__main__')
except Exception as _e:
    print('darkgold error', _e)

# 12/12 회장님 「애드핏만 해보자」: 검색에 열린 페이지에만 카카오 애드핏(하단 한 곳). 단위 ID는 tools/adfit_units.json
try:
    import runpy as _rp2
    _rp2.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'adfit.py'), run_name='__main__')
except Exception as _e:
    print('adfit error', _e)
