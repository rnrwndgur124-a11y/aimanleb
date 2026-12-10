# AI만렙 — 큰 AI 디렉토리처럼 「회사별 · 나라별」로 찾기 (taaft.py 안에서 exec로 실행, 같은 변수 사용)
# 만드는 것: /companies/ 회사 목록, /company/<회사>/ (AI 2개 이상 만든 회사만), /countries/ 나라별 지도, /country/<나라>/ (3개 이상)
import collections as _col

# ---------- 회사 ----------
_KO_SLUG = {'네이버': 'naver', '뤼튼테크놀로지스': 'wrtn-technologies', '보이저엑스': 'voyagerx', '업스테이지': 'upstage',
            '카페24': 'cafe24', '카카오': 'kakao', '카카오브레인': 'kakaobrain', '엔씨소프트': 'ncsoft', 'LG AI연구원': 'lg-ai-research'}
def co_slug(c):
    if c in _KO_SLUG:
        return _KO_SLUG[c]
    s = re.sub(r'[^a-z0-9]+', '-', c.lower()).strip('-')
    return s
CO_T = _col.defaultdict(list)
for _t in LIVE:
    CO_T[_t['co']].append(_t)
CO_PAGE = {}
for _c, _L in CO_T.items():
    _sl = co_slug(_c)
    if len(_L) >= 2 and _sl and _sl not in CO_PAGE.values():
        CO_PAGE[_c] = _sl
def co_link(c):
    return ('<a href="/company/%s/">%s</a>' % (CO_PAGE[c], E(c))) if c in CO_PAGE else E(c)

# ---------- 나라 ----------
NAT_SLUG = {'미국': 'usa', '중국': 'china', '독일': 'germany', '이스라엘': 'israel', '싱가포르': 'singapore', '영국': 'uk', '캐나다': 'canada',
            '호주': 'australia', '인도': 'india', '프랑스': 'france', '네덜란드': 'netherlands', '스페인': 'spain', '체코': 'czechia', '노르웨이': 'norway',
            '일본': 'japan', '홍콩': 'hong-kong', '폴란드': 'poland', '오스트리아': 'austria', '스웨덴': 'sweden', '이탈리아': 'italy', '스위스': 'switzerland'}
REGIONS = [('북미', ['미국', '캐나다']), ('유럽', ['영국', '독일', '프랑스', '네덜란드', '스페인', '체코', '노르웨이', '폴란드', '오스트리아', '스웨덴', '이탈리아', '스위스',
                                         '헝가리', '슬로바키아', '우크라이나', '룩셈부르크', '리투아니아', '덴마크', '포르투갈', '아르메니아']),
           ('동아시아', ['한국', '중국', '일본', '홍콩', '대만']), ('중동', ['이스라엘', '튀르키예', '아랍에미리트']), ('동남아시아', ['싱가포르', '말레이시아', '베트남', '인도네시아']),
           ('남아시아', ['인도']), ('오세아니아', ['호주', '뉴질랜드']), ('중남미', ['브라질', '멕시코', '아르헨티나']), ('그 밖', ['오픈소스', '해외'])]
NAT_T = _col.defaultdict(list)
for _t in LIVE:
    NAT_T[_t['nat']].append(_t)
NAT_PAGE = {n: s for n, s in NAT_SLUG.items() if len(NAT_T.get(n, [])) >= 3}
def nat_url(n):
    if n == '한국':
        return '/tools/kr/'
    return ('/country/%s/' % NAT_PAGE[n]) if n in NAT_PAGE else ('/countries/#n-%d' % (sum(map(ord, n)) % 100000))
def nat_link(n):
    return '<a href="%s">%s</a>' % (nat_url(n), E(n))

PCSS = ('<style>.fx{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 14px}.fx span{background:#f5f6fb;border-radius:10px;padding:7px 11px;font-size:14px}.fx b{color:#5b4cf0}'
        '.cgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px;margin:8px 0 18px}.cgrid a{border:1px solid #e3e5f0;border-radius:12px;padding:10px 12px;text-decoration:none;color:inherit;background:#fff}'
        '.cgrid a:hover{border-color:#5b4cf0}.cgrid b{display:block;font-size:15.5px}.cgrid small{color:#777}.cgrid i{font-style:normal;color:#5b4cf0;font-weight:800}'
        '.rbar{margin:10px 0 18px}.rbar .r{display:grid;grid-template-columns:92px 1fr 48px;gap:8px;align-items:center;margin:7px 0;font-size:14.5px}.rbar .b{height:14px;border-radius:7px;background:linear-gradient(90deg,#5b4cf0,#8b7cff)}'
        '.rbar .n{text-align:right;font-weight:800;color:#5b4cf0}.chips a{display:inline-block;border:1px solid #e3e5f0;border-radius:99px;padding:4px 10px;margin:3px 4px 3px 0;font-size:13.5px;text-decoration:none;color:inherit;background:#fff}'
        '.chips a:hover{border-color:#5b4cf0}.chips a i{font-style:normal;color:#5b4cf0;font-weight:800;margin-left:3px}.flt{width:100%;max-width:420px;padding:10px 12px;border:1px solid #ccd;border-radius:12px;font-size:16px;margin:6px 0 10px}</style>')

def _facts(L):
    nf = sum(1 for t in L if t['fr'] == 'Y'); nk = sum(1 for t in L if t['ko'] == 'Y')
    npc = sum(1 for t in L if price_date(t['s'])); ncu = sum(1 for t in L if t['s'] in CU)
    return nf, nk, npc, ncu
def _factbox(L):
    nf, nk, npc, ncu = _facts(L)
    return ('<div class="fx"><span>AI <b>%d</b>개</span><span>무료로 시작 <b>%d</b></span><span>한국어 잘 됨 <b>%d</b></span><span>공식 요금 확인 <b>%d</b></span><span>상업적 이용 확인 <b>%d</b></span></div>'
            % (len(L), nf, nk, npc, ncu))
def _taskchips(L):
    cnt = _col.Counter(k for t in L for k in tasks_of(t))
    return '<p class="chips">' + ''.join('<a href="/task/%s/">%s %s<i>%d</i></a>' % (k, TASKS[k][2], E(TASKS[k][0]), n) for k, n in cnt.most_common(14)) + '</p>' if cnt else ''

# ---------- /company/<회사>/ ----------
for _c, _sl in CO_PAGE.items():
    L = rank(CO_T[_c]); nf, nk, npc, ncu = _facts(L)
    nats = _col.Counter(t['nat'] for t in L).most_common(1)[0][0]
    body = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🏢 회사별 AI · %s</span>' % nat_link(nats)
            + '<h1>%s AI %d개 — 무료·한국어·요금 한눈에</h1>' % (E(_c), len(L)) + '%%DATES%%'
            + '<p><b>%s</b>(%s)에서 만든 AI 서비스 중 AI만렙에 등록된 %d개를 모았어요. 무료로 시작할 수 있는 건 %d개, 한국어가 잘 되는 건 %d개예요. 요금과 상업적 이용 조건은 공식 자료로 확인한 것만 각 AI 페이지에 날짜와 함께 적어 뒀어요.</p>'
               % (E(_c), E(nats), len(L), nf, nk)
            + _factbox(L)
            + '<h2>%s AI 전체 목록</h2><ul class="tl2">%s</ul>' % (E(_c), ''.join(row(t) for t in L))
            + '<h2>%s AI로 할 수 있는 일</h2>' % E(_c) + _taskchips(L)
            + '<p><a class="cta g" href="/companies/">🏢 다른 회사 AI 보기</a><a class="cta g" href="%s">🌍 %s AI 모두 보기</a><a class="cta g" href="/compare/?a=%s">⚖️ 나란히 비교</a></p>' % (nat_url(nats), E(nats), ','.join(t['s'] for t in L[:3]))
            + NOTE + SAVEJS)
    faq = [('%s AI는 뭐가 있어요?' % _c, ', '.join(t['n'] for t in L) + ' (AI만렙 등록 기준 %d개)' % len(L)),
           ('%s AI 중 무료로 쓸 수 있는 건?' % _c, (', '.join(t['n'] for t in L if t['fr'] == 'Y') + '는 가입하면 무료로 시작할 수 있어요. 무료 범위는 각 AI 페이지에서 확인하세요.') if nf else '모두 무료 맛보기만 있거나 유료예요. 각 AI 페이지에서 요금을 확인하세요.'),
           ('%s AI 한국어 돼요?' % _c, ('%s는 한국어가 잘 돼요.' % ', '.join(t['n'] for t in L if t['ko'] == 'Y')) if nk else '한국어 입력은 되지만 화면·결과 일부가 영어인 경우가 많아요.')]
    page('/company/%s/' % _sl, '%s AI %d개 - 무료·한국어·요금 정리 | AI만렙' % (_c, len(L)),
         ('%s에서 만든 AI %d개: %s. 무료 %d개, 한국어 %d개, 공식 요금 확인 %d개.' % (_c, len(L), ', '.join(t['n'] for t in L[:6]), nf, nk, npc))[:155],
         '<a href="/companies/">회사별 AI</a> › %s' % E(_c), body, faq, '%s AI 서비스' % _c)
    _addsm('/company/%s/' % _sl)

# ---------- /companies/ ----------
_big = sorted(CO_PAGE, key=lambda c: (-len(CO_T[c]), c.lower()))
_one = sorted([c for c in CO_T if c not in CO_PAGE], key=lambda c: c.lower())
_cb = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🏢 회사별 AI</span><h1>AI 회사 %d곳 — 회사별로 AI 서비스 찾기</h1>' % len(CO_T) + '%%DATES%%'
       + '<p>AI만렙에 등록된 AI %d개를 <b>만든 회사</b>별로 묶었어요. 구글·마이크로소프트처럼 AI를 여러 개 만든 회사는 회사 페이지에서 한 번에 비교할 수 있어요. 나라별로 보려면 <a href="/countries/">나라별 AI 지도</a>로 가세요.</p>' % len(LIVE)
       + '<h2>AI를 2개 이상 만든 회사 %d곳</h2><div class="cgrid">%s</div>' % (len(_big), ''.join(
           '<a href="/company/%s/"><b>%s <i>%d</i></b><small>%s · %s</small></a>' % (CO_PAGE[c], E(c), len(CO_T[c]), E(CO_T[c][0]['nat']), E(', '.join(t['n'] for t in rank(CO_T[c])[:3]))) for c in _big))
       + '<h2>그 밖의 회사 %d곳</h2><input class="flt" id="cflt" placeholder="회사나 AI 이름으로 찾기 (예: 카카오, 캡컷)" aria-label="회사 찾기">' % len(_one)
       + '<style>#clist a{white-space:normal;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere}</style><p class="chips" id="clist">' + ''.join('<a href="/tool/%s/" data-k="%s">%s<i>%s</i></a>' % (CO_T[c][0]['s'], E((c + ' ' + CO_T[c][0]['n']).lower()), E(c), E(' · ' + CO_T[c][0]['n'])) for c in _one) + '</p>'
       + '<script>(function(){var i=document.getElementById("cflt");if(!i)return;i.addEventListener("input",function(){var q=i.value.trim().toLowerCase();document.querySelectorAll("#clist a").forEach(function(a){a.style.display=!q||a.dataset.k.indexOf(q)>=0?"":"none"})})})();</script>'
       + NOTE)
page('/companies/', 'AI 회사 목록 %d곳 - 구글·오픈AI·네이버 등 회사별 AI 서비스 | AI만렙' % len(CO_T),
     'AI 서비스 %d개를 만든 회사 %d곳을 회사별로 정리. 구글 %d개, 마이크로소프트 %d개, 어도비 %d개 등 회사마다 무료·한국어·요금 비교.' % (len(LIVE), len(CO_T), len(CO_T.get('Google', [])), len(CO_T.get('Microsoft', [])), len(CO_T.get('Adobe', []))),
     '회사별 AI', _cb, [('AI를 가장 많이 만든 회사는?', ', '.join('%s %d개' % (c, len(CO_T[c])) for c in _big[:5]) + ' 순이에요(AI만렙 등록 기준).'),
                     ('한국 회사가 만든 AI는?', '나라별 AI 지도의 한국 페이지에서 %d개를 볼 수 있어요.' % len(NAT_T.get('한국', [])))], 'AI 회사 목록')
_addsm('/companies/')

# ---------- /country/<나라>/ ----------
for _n, _sl in NAT_PAGE.items():
    L = rank(NAT_T[_n]); nf, nk, npc, ncu = _facts(L)
    secs = []
    for g in GROUPS:
        G = [t for t in L if any(GOF[k] == g for k in tasks_of(t))]
        if G:
            secs.append('<h2>%s · %s %d개</h2><ul class="tl2">%s</ul>' % (E(_n), E(g), len(G), ''.join(row(t) for t in G[:15])) + ('<p class="small">더 보기: ' + ', '.join('<a href="/tool/%s/">%s</a>' % (t['s'], E(t['n'])) for t in G[15:]) + '</p>' if len(G) > 15 else ''))
    cos = _col.Counter(t['co'] for t in L).most_common(12)
    body = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🌍 나라별 AI</span>'
            + '<h1>%s AI 서비스 %d개 — 무료·한국어로 쓸 수 있는 것까지</h1>' % (E(_n), len(L)) + '%%DATES%%'
            + '<p>%s 회사가 만든 AI 중 AI만렙에 등록된 %d개를 분야별로 모았어요. 무료로 시작할 수 있는 건 %d개, 한국어가 잘 되는 건 %d개예요.</p>' % (E(_n), len(L), nf, nk)
            + _factbox(L)
            + '<h2>%s의 AI 회사</h2><p class="chips">%s</p>' % (E(_n), ''.join(('<a href="/company/%s/">%s<i>%d</i></a>' % (CO_PAGE[c], E(c), k)) if c in CO_PAGE else ('<a href="/tool/%s/">%s<i>%d</i></a>' % (CO_T[c][0]['s'], E(c), k)) for c, k in cos))
            + ''.join(secs)
            + '<p><a class="cta g" href="/countries/">🌍 나라별 AI 지도</a><a class="cta g" href="/tools/kr/">🇰🇷 한국 AI 서비스</a><a class="cta g" href="/companies/">🏢 회사별 AI</a></p>'
            + NOTE + SAVEJS)
    faq = [('%s AI는 뭐가 있어요?' % _n, ', '.join(t['n'] for t in L[:10]) + (' 등 %d개예요.' % len(L))),
           ('%s AI 중 무료로 쓸 수 있는 건?' % _n, ('%s 등 %d개는 가입하면 무료로 시작할 수 있어요.' % (', '.join([t['n'] for t in L if t['fr'] == 'Y'][:6]), nf)) if nf else '무료 맛보기만 있거나 유료예요.'),
           ('%s AI 한국어 돼요?' % _n, ('%s 등 %d개는 한국어가 잘 돼요.' % (', '.join([t['n'] for t in L if t['ko'] == 'Y'][:6]), nk)) if nk else '대부분 한국어 입력은 되지만 화면이 영어예요.')]
    page('/country/%s/' % _sl, '%s AI 서비스 %d개 - %s 회사가 만든 AI 목록 | AI만렙' % (_n, len(L), _n),
         ('%s 회사가 만든 AI %d개: %s. 무료 %d개, 한국어 %d개.' % (_n, len(L), ', '.join(t['n'] for t in L[:6]), nf, nk))[:155],
         '<a href="/countries/">나라별 AI</a> › %s' % E(_n), body, faq, '%s AI 서비스' % _n)
    _addsm('/country/%s/' % _sl)

# ---------- /countries/ 지도 ----------
_rg = []
for rn, ns in REGIONS:
    cnt = sum(len(NAT_T.get(n, [])) for n in ns)
    _rg.append((rn, ns, cnt))
_known = {n for _, ns, _c in _rg for n in ns}
_other = [n for n in NAT_T if n not in _known]
if _other:
    _rg[-1] = (_rg[-1][0], _rg[-1][1] + _other, _rg[-1][2] + sum(len(NAT_T[n]) for n in _other))
_mx = max(c for _, _, c in _rg) or 1
_small = sorted([n for n in NAT_T if n not in NAT_PAGE and n != '한국'], key=lambda n: (-len(NAT_T[n]), n))
_nb = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🌍 나라별 AI 지도</span><h1>나라별 AI 지도 — AI 서비스는 어느 나라에서 많이 만들까?</h1>%%DATES%%'
       + '<p>AI만렙에 등록된 AI %d개를 만든 회사의 나라로 나눴어요. 미국이 %d개로 가장 많고, 한국 %d개, 중국 %d개 순이에요. 나라 이름을 누르면 그 나라 AI만 모아 볼 수 있어요.</p>'
          % (len(LIVE), len(NAT_T.get('미국', [])), len(NAT_T.get('한국', [])), len(NAT_T.get('중국', [])))
       + '<h2>지역별 AI 개수</h2><div class="rbar">' + ''.join('<div class="r"><span>%s</span><div><div class="b" style="width:%d%%"></div></div><span class="n">%d</span></div>' % (E(rn), max(2, round(c * 100 / _mx)), c) for rn, ns, c in sorted(_rg, key=lambda x: -x[2]) if c) + '</div>'
       + ''.join('<h2>%s</h2><p class="chips">%s</p>' % (E(rn), ''.join('<a href="%s">%s<i>%d</i></a>' % (nat_url(n), E(n), len(NAT_T[n])) for n in sorted(ns, key=lambda n: -len(NAT_T.get(n, []))) if NAT_T.get(n))) for rn, ns, c in sorted(_rg, key=lambda x: -x[2]) if c)
       + '<h2>AI가 1~2개인 나라</h2>' + ''.join('<div id="n-%d"><b>%s</b>: %s</div>' % (sum(map(ord, n)) % 100000, E(n), ', '.join('<a href="/tool/%s/" style="white-space:nowrap">%s</a>' % (t['s'], E(t['n'])) for t in NAT_T[n])) for n in _small)
       + '<p><a class="cta g" href="/tools/kr/">🇰🇷 한국 AI 서비스</a><a class="cta g" href="/companies/">🏢 회사별 AI</a><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a></p>' + NOTE)
page('/countries/', '나라별 AI 지도 - 미국·한국·중국 AI 서비스 몇 개? (%d년 %d월) | AI만렙' % (TODAY_D.year, TODAY_D.month),
     'AI 서비스 %d개를 나라별로: 미국 %d개, 한국 %d개, 중국 %d개, 독일 %d개 등 %d개 나라. 지역별 개수와 나라별 AI 목록.' % (len(LIVE), len(NAT_T.get('미국', [])), len(NAT_T.get('한국', [])), len(NAT_T.get('중국', [])), len(NAT_T.get('독일', [])), len(NAT_T)),
     '나라별 AI', _nb, [('AI 서비스를 가장 많이 만든 나라는?', '미국이에요. AI만렙 등록 AI %d개 중 %d개가 미국 회사가 만들었어요.' % (len(LIVE), len(NAT_T.get('미국', [])))),
                     ('한국 AI는 몇 개예요?', 'AI만렙에 등록된 한국 AI는 %d개예요. 한국 AI 서비스 페이지에서 분야별로 볼 수 있어요.' % len(NAT_T.get('한국', [])))], '나라별 AI 지도')
_addsm('/countries/')

# ---------- AI 상세의 「만든 곳」을 회사·나라 페이지로 연결 ----------
_lk = 0
for _t in T:
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _old = '<dt>만든 곳</dt><dd>%s (%s)</dd>' % (E(_t['co']), E(_t['nat']))
    if _old in _h:
        _h = _h.replace(_old, '<dt>만든 곳</dt><dd>%s (%s)</dd>' % (co_link(_t['co']), nat_link(_t['nat'])), 1)
        open(_f, 'w', encoding='utf-8').write(_h); _lk += 1
C['companies'] = len(CO_T); C['company_pages'] = len(CO_PAGE); C['countries'] = len(NAT_T); C['country_pages'] = len(NAT_PAGE)
print('parity companies', len(CO_T), 'pages', len(CO_PAGE), '| countries', len(NAT_T), 'pages', len(NAT_PAGE), '| tool links', _lk)

# ---------- /mini-tools/ 미니 도구 모음 (사이트 안에서 바로 쓰는 도구) ----------
_KIT_NAME = {'excel-formula': '엑셀 수식 만들기', 'email': '업무 메일 쓰기', 'report-write': '보고서 쓰기', 'ppt': 'PPT 목차 짜기', 'detail-page': '상세페이지 문구',
             'instagram-caption': '인스타 글 쓰기', 'self-intro': '자기소개서 쓰기', 'meeting-notes': '회의록 정리', 'blog': '블로그 글 구조', 'english-email': '영어 이메일',
             'youtube-script': '유튜브 대본 쓰기', 'naming': '가게·브랜드 이름 짓기', 'wedding-speech': '결혼식 축사 쓰기', 'job-posting': '구인 공고 쓰기', 'menu-description': '메뉴 설명 쓰기',
             'interview': '면접 예상 질문·답변', 'study-plan': '시험 공부 계획', 'business-plan': '사업계획서 초안', 'notice-message': '공지·안내 문자', 'cs-reply': '고객 문의 답변', 'resignation': '사직서·퇴사 인사',
             'shorts-script': '쇼츠 대본 쓰기', 'thumbnail': '썸네일 아이디어', 'sns-post': 'SNS 홍보 글', 'travel': '여행 일정 짜기', 'hard-message': '말하기 어려운 메시지', 'parent-letter': '가정통신문 쓰기', 'proposal': '제안서 쓰기', 'event-plan': '행사 기획안',
             'spell-check': '맞춤법 고치기', 'sql-query': 'SQL 쿼리 짜기', 'podcast-plan': '팟캐스트 기획', 'gift-pick': '선물 고르기', 'moving': '이사 체크리스트', 'translate': '자연스러운 번역'}
try:
    from kits import KITS as _KITS
except Exception:
    _KITS = {}
MINI = [
    ('🧮 계산·비교', [('/level/', '🎮', '내 AI 레벨 진단', '10문제 1분, Lv.1 AI 첫걸음 ~ Lv.10 AI 만렙과 레벨 올리는 법'),
                     ('/calc/', '💰', 'AI 구독료 계산기', '쓰는 AI를 체크하면 한 달·1년 요금을 원화로. 공식 요금 비교표 포함'),
                     ('/compare/', '⚖️', 'AI 나란히 비교', 'AI 2~3개의 무료·요금·한국어를 한 표로'),
                     ('/vs/', '🥊', 'AI 삼자대면', '같은 질문을 AI 여러 개에 한 번에 보내고 답 비교·투표'),
                     ('/models/', '🧠', 'AI 모델 가격표', '개발자용 API 요금 비교')]),
    ('📺 유튜버 도구', [('/youtube-monetization-check/', '💰', '유튜브 수익 창출·수익 계산기', '구독자·시청 시간·쇼츠 조회수로 남은 숫자, RPM으로 예상 수익, 2027년 2월 새 기준 D-day'),
                     ('/hook-maker/', '🎣', '쇼츠 첫 문장(훅) 만들기', '주제만 넣으면 첫 문장 틀 16개, 복사·AI에게 더 받기'),
                     ('/script-length/', '⏱', '대본 길이 계산기', '대본 글자 수와 내 말하기 속도로 영상 길이, 쇼츠 3분 맞추기'),
                     ('/thumbnail-preview/', '🖼', '썸네일 글자 미리보기', '휴대폰·작은 칸 크기에서 글자가 읽히는지 확인, PNG 저장'),
                     ('/upload-check/', '✅', '업로드 전 검사기', '제목·설명란 글자 수와 챕터 타임코드 규칙 검사')]),
    ('🧭 AI 찾기', [('/find/', '🎯', '나한테 맞는 AI 찾기', '질문 몇 개로 30초 만에 추천'),
                   ('/flow/', '🧩', 'AI 조합 레시피', '쇼츠·상세페이지·보고서를 AI 여러 개로 끝내는 순서'),
                   ('/search/', '🔍', '통합 검색', 'AI·활용법·뉴스·행사를 한 번에 (Ctrl+K)'),
                   ('/tasks/', '✅', '할 일로 AI 찾기', '%d가지 할 일별 추천' % len(TASKS)),
                   ('/saved/', '⭐', '내 AI 보관함', '☆ 누른 AI만 모아 보기')]),
    ('🏪 사장님 도구', [('/review-reply/', '💬', '리뷰 답글 만들기', '가게 이름만 넣으면 상황별 답글 30개에 자동으로'),
                     ('/bad-review-reply/', '🛡', '악성 리뷰 답글', '감정 상하지 않게 대응하는 문장'),
                     ('/baemin-review-reply/', '🛵', '배민 리뷰 답글', '배달 앱 리뷰 상황별'),
                     ('/biz-ai-templates/', '📋', '사장님 AI 템플릿', '리뷰·홍보·응대 요청문 복사')]),
    ('✍️ 빈칸 채우면 완성되는 요청문', [('/how/%s/#kit' % k, '🧰', _KIT_NAME.get(k, k), _KITS[k].get('ready_title', '')) for k in _KITS if os.path.exists('how/%s/index.html' % k)]),
    ('🎡 재미로', [('/quiz/', '🧠', '오늘의 AI 상식 퀴즈', '하루 5문제, 연속 기록·결과 공유'), ('/playground/', '🔮', 'AI 놀이터', '운세·사주·궁합·타로·꿈해몽·MBTI·삼행시'), ('/prompts/', '📎', '프롬프트 모음', '복사해서 바로 쓰는 요청문')]),
]
_nm = sum(len(L) for _, L in MINI)
_mb = (CSS + PCSS + '<style>.mtg{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px;margin:8px 0 20px}.mtg a{display:flex;gap:10px;align-items:flex-start;border:1px solid #e3e5f0;border-radius:14px;padding:12px;background:#fff;text-decoration:none;color:inherit}'
       '.mtg a:hover{border-color:#5b4cf0;box-shadow:0 2px 10px rgba(91,76,240,.08)}.mtg .e{font-size:24px;line-height:1}.mtg b{display:block;font-size:16px}.mtg small{color:#666;font-size:13.5px;line-height:1.45}</style>'
       + '<span class="meta" style="color:var(--brand);font-weight:700">🧰 미니 도구</span><h1>AI 미니 도구 %d개 — 가입 없이 바로 쓰는 계산기·비교·답글·요청문</h1>' % _nm + '%%DATES%%'
       + '<p>AI만렙 안에서 <b>가입 없이 바로 쓰는 작은 도구</b>를 한곳에 모았어요. 요금 계산, AI 비교, 리뷰 답글, 빈칸만 채우면 완성되는 요청문까지 무료예요.</p>'
       + ''.join('<h2>%s</h2><div class="mtg">%s</div>' % (g, ''.join('<a href="%s"><span class="e">%s</span><span><b>%s</b><small>%s</small></span></a>' % (u, e, E(n), E(d)) for u, e, n, d in L)) for g, L in MINI if L)
       + NOTE)
page('/mini-tools/', 'AI 미니 도구 %d개 - 구독료 계산기·AI 비교·리뷰 답글·요청문 만들기 무료 | AI만렙' % _nm,
     '가입 없이 바로 쓰는 AI 미니 도구 %d개: AI 구독료 계산기, AI 나란히 비교, 같은 질문 여러 AI에 보내기, 리뷰 답글 만들기, 엑셀 수식·메일·PPT 요청문 키트.' % _nm,
     '미니 도구', _mb, [('미니 도구는 무료예요?', '네, 모두 무료이고 가입하지 않아도 써요. AI 삼자대면만 각 AI 회사 로그인이 필요해요.'),
                      ('요청문 키트는 어떻게 써요?', '빈칸(받는 사람, 목적 등)을 채우면 챗GPT·제미나이·클로드에 그대로 붙여 넣을 요청문이 완성돼요. 복사 버튼을 누르세요.')], 'AI 미니 도구')
_addsm('/mini-tools/')
C['mini'] = _nm
print('mini-tools', _nm)

# ---------- 첫 화면: 종류별 탭 줄 (도구·할 일·회사·나라·모음·모델·뉴스…) ----------
_ET = [('/new/', '🆕', '새로 나온 AI', C.get('new_week')), ('/daily/', '🌟', '오늘의 AI', None), ('/level/', '🎮', '내 AI 레벨', None), ('/quiz/', '🧠', '오늘의 퀴즈', None), ('/popular/', '🔥', '인기 AI', None), ('/ai-ranking/', '🏅', 'AI 성능 순위', None), ('/tools/', '🧠', 'AI 도구', C.get('ai')), ('/tasks/', '✅', '할 일', C.get('tasks')), ('/flow/', '🧩', 'AI 조합', None), ('/youtube/', '📺', '유튜브 AI', None), ('/for/', '👥', '직업별', len(ROLES)),
       ('/companies/', '🏢', '회사', C.get('companies')), ('/countries/', '🌍', '나라', C.get('countries')), ('/lists/', '📚', '모음집', C.get('lists')),
       ('/free/', '💚', '무료 AI', C.get('free')), ('/models/', '🧩', 'AI 모델', C.get('models')), ('/news/', '📰', '뉴스', C.get('news')), ('/explain/', '💡', 'AI 궁금증', None),
       ('/prompts/', '📎', '프롬프트', C.get('prompts')), ('/deals/', '🎁', '혜택', C.get('deals')), ('/events/', '📅', '행사', C.get('events')),
       ('/mini-tools/', '🧰', '미니 도구', C.get('mini')), ('/rank/', '🏆', '순위', None), ('/newsletter/', '📮', '뉴스레터', None), ('/install/', '📲', '앱 설치', None)]
_ETB = ('<!--ETABS--><nav class="etabs" aria-label="종류별로 보기"><style>.etabs{display:flex;gap:6px;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:2px 2px 8px;margin:0 auto 16px;max-width:980px}'
        '.etabs::-webkit-scrollbar{display:none}.etabs a{flex:none;display:inline-flex;align-items:center;gap:5px;border:1px solid #e1e3ee;border-radius:12px;padding:7px 11px;text-decoration:none;color:#1d1d2b;background:#fff;font-size:14px;white-space:nowrap}'
        '.etabs a:hover{border-color:#5b4cf0}.etabs i{font-style:normal;font-weight:800;color:#5b4cf0;font-size:13px}</style>'
        + ''.join('<a href="%s">%s %s%s</a>' % (u, e, E(n), (' <i>%s</i>' % format(c, ',')) if isinstance(c, int) else '') for u, e, n, c in _ET)
        + '</nav><!--/ETABS-->')
_hh = open('index.html', encoding='utf-8').read()
if '<!--ETABS-->' in _hh:
    _hh = re.sub(r'<!--ETABS-->.*?<!--/ETABS-->', lambda m: _ETB, _hh, 1, flags=re.S)
elif '<!--FEED-->' in _hh:
    _hh = _hh.replace('<!--FEED-->', _ETB + '<!--FEED-->', 1)
open('index.html', 'w', encoding='utf-8').write(_hh)
print('home tabs', len(_ET))

# ---------- /newsletter/ 뉴스레터 구독 · /install/ 앱 설치 ----------
_MAILY = 'https://maily.so/aimanleb'
_nlb = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">📮 뉴스레터</span><h1>AI만렙 뉴스레터 — 매주 AI 소식을 3분 안에, 무료</h1>' + '%%DATES%%'
        + '<p>새로 나온 AI, 요금·무료 범위가 바뀐 AI, 마감이 다가오는 AI 혜택을 <b>일주일에 한 번</b> 메일로 정리해 보내 드려요. 공식 발표로 확인한 것만 씁니다.</p>'
        + '<p><a class="cta" href="%s" target="_blank" rel="noopener">📬 무료로 구독하기</a> <a class="cta g" href="/weekly/">📰 이번 주 웹판 먼저 보기</a></p>' % _MAILY
        + '<h2>매주 받는 것</h2><ul><li>🆕 <b>새로 나온 AI</b>: 이번 주 AI만렙에 들어온 AI 중 쓸 만한 것</li><li>🔄 <b>바뀐 것</b>: 요금 인상·무료 범위 변경·서비스 종료·이름 변경</li>'
        + '<li>🎁 <b>혜택</b>: 공식 할인·무료 제공, 마감일과 함께</li><li>📎 <b>복사용 요청문 1개</b>: 바로 붙여 쓰는 프롬프트</li></ul>'
        + '<h2>이번 주에 보낼 내용 미리 보기</h2>' + WEEK
        + '<p class="small" style="color:#777">구독은 외부 뉴스레터 서비스 메일리(maily.so)에서 받아요. 입력한 메일 주소는 메일리가 처리하고, AI만렙 데이터베이스에는 저장하지 않아요. 언제든 메일 아래 링크로 구독을 끊을 수 있어요. 자세한 내용은 <a href="/privacy/">개인정보처리방침</a>.</p>'
        + '<p><a class="cta" href="%s" target="_blank" rel="noopener">📬 무료로 구독하기</a></p>' % _MAILY)
page('/newsletter/', 'AI 뉴스레터 무료 구독 - 매주 새로 나온 AI·요금 변경·혜택 3분 요약 | AI만렙',
     '매주 한 번, 새로 나온 AI와 요금·무료 범위 변경, 마감 임박 AI 혜택, 복사용 요청문 1개를 메일로. 공식 발표로 확인한 것만 정리하는 무료 AI 뉴스레터.',
     '뉴스레터', _nlb, [('뉴스레터는 무료예요?', '네, 무료예요. 메일 아래 링크로 언제든 구독을 끊을 수 있어요.'),
                      ('얼마나 자주 와요?', '일주일에 한 번 보내요. 지난 소식은 이번 주 AI 소식(웹판)에서도 볼 수 있어요.')], 'AI만렙 뉴스레터')
_addsm('/newsletter/')

_inb = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">📲 앱 설치</span><h1>AI만렙을 앱처럼 설치하기 — 휴대폰·PC 홈 화면에 1초</h1>' + '%%DATES%%'
        + '<p>AI만렙은 앱스토어 없이 <b>홈 화면에 아이콘으로 설치</b>할 수 있어요. 설치하면 주소를 칠 필요 없이 바로 열리고, 화면도 앱처럼 꽉 차게 보여요. 용량은 거의 차지하지 않아요.</p>'
        + '<p><button id="instb" class="cta" style="border:0;cursor:pointer;display:none">📲 지금 설치하기</button></p>'
        + '<h2>안드로이드 (크롬·삼성 인터넷)</h2><ol class="gst"><li>크롬에서 aimanleb.com을 열어요.</li><li>오른쪽 위 ⋮ 메뉴를 눌러요.</li><li>「홈 화면에 추가」 또는 「앱 설치」를 눌러요. 삼성 인터넷은 아래 ☰ 메뉴 → 「현재 페이지 추가」 → 「홈 화면」이에요.</li></ol>'
        + '<h2>아이폰·아이패드 (사파리)</h2><ol class="gst"><li>사파리에서 aimanleb.com을 열어요.</li><li>아래쪽 공유 버튼(네모에 위 화살표)을 눌러요.</li><li>「홈 화면에 추가」 → 「추가」를 눌러요.</li></ol>'
        + '<h2>PC (크롬·엣지)</h2><ol class="gst"><li>주소창 오른쪽 끝의 설치 아이콘(모니터에 아래 화살표)을 눌러요.</li><li>「설치」를 누르면 바탕화면·시작 메뉴에 AI만렙이 생겨요.</li></ol>'
        + '<p class="small" style="color:#777">설치해도 개인정보를 따로 받지 않아요. 지우고 싶으면 일반 앱처럼 아이콘을 길게 눌러 삭제하면 돼요.</p>'
        + '<script>(function(){var d,b=document.getElementById("instb");window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();d=e;b.style.display="inline-block"});b.onclick=function(){if(d){d.prompt();d=null;b.style.display="none"}}})();</script>' + GCSS)
page('/install/', 'AI만렙 앱 설치 - 휴대폰·PC 홈 화면에 추가하는 법 (안드로이드·아이폰) | AI만렙',
     'AI만렙을 앱스토어 없이 홈 화면에 설치하는 법: 안드로이드 크롬·삼성 인터넷, 아이폰 사파리, PC 크롬·엣지. 1초면 끝나고 용량도 거의 없어요.',
     '앱 설치', _inb, [('앱스토어에 없어요?', '앱스토어 없이 브라우저에서 바로 홈 화면에 설치하는 방식이에요. 기능은 사이트와 같아요.'),
                     ('설치하면 알림이 와요?', '아니요. 지금은 알림을 보내지 않아요.')], 'AI만렙 앱 설치')
_addsm('/install/')
print('newsletter + install')

# ---------- AI 상세: 「바로 쓰는 요청문」 · 「업데이트 기록」 (큰 디렉토리의 Prompts·Releases처럼) ----------
_PRBY = _col.defaultdict(list)
for _p in ALLPR:
    _PRBY[_p[1]].append(_p)
_CHBY = _col.defaultdict(list)
for _c in CHANGES:
    _CHBY[_c[3]].append(_c)
_PRCSS = ('<style>.pr{position:relative;border:1px solid #e3e5f0;border-radius:12px;padding:10px 12px 10px;margin:8px 0;background:#fafbff}.pr .t{display:block;font-size:13px;color:#5b4cf0;margin-bottom:3px}'
          '.pr .tx{display:block;white-space:pre-wrap;font-size:14.5px;line-height:1.6}.pr button{position:static;float:none;margin-top:6px;border:1px solid #ccd;background:#fff;border-radius:8px;padding:5px 12px;cursor:pointer;font-weight:700}'
          '.rel3{list-style:none;padding:0;margin:6px 0 16px;border-left:3px solid #e3e5f0}.rel3 li{padding:4px 0 8px 12px;font-size:14.5px}.rel3 b{color:#5b4cf0}</style>')
_ins = 0
for _t in T:
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    if '<!--XTRA-->' in _h:
        _h = re.sub(r'<!--XTRA-->.*?<!--/XTRA-->', '', _h, flags=re.S)
    _hs = []
    for _k in tasks_of(_t):
        if _k in ('agent', 'automation', 'agent-builder', 'browser', 'local', 'korean'):
            continue
        for _hw in _HOWBY.get(_k, []):
            if _hw not in _hs: _hs.append(_hw)
        _u = TASKS[_k][4]
        if _u and _u.startswith('/how/'):
            _x = _u.strip('/').split('/')[-1]
            if _x not in _hs: _hs.append(_x)
    _ps = []
    for _hw in _hs:
        for _p in _PRBY.get(_hw, [])[:1]:
            _ps.append(_p)
        if len(_ps) >= 3: break
    _blk = ''
    # 12/9 애드센스: 기능과 안 맞는 틀 요청문 방지 — 범용 대화형 AI이면서 자체 첫 요청(GUIDE)이 없을 때만 보여 줌
    if _ps and not _t['st'].startswith('서비스 종료') and 'chat' in tasks_of(_t) and not globals().get('GUIDE', {}).get(_t['s']):
        _blk += ('<h2>📎 %s에 바로 붙여 쓰는 요청문</h2><p class="small" style="color:#666">복사해서 %s 입력창에 붙여 넣고, 괄호 안만 내 상황으로 바꾸세요.</p>' % (E(_t['n']), E(_t['n']))
                 + ''.join('<div class="pr"><b class="t">%s · %s</b><span class="tx">%s</span><button type="button">복사</button> <a class="small" href="/how/%s/">활용법 보기 →</a></div>' % (E(_p[0]), E(_p[2]), E(_p[3]), _p[1]) for _p in _ps))
    _rel = []
    for _c in _CHBY.get(_t['s'], []):
        _rel.append((_c[0] or '9999', '<li><b>%s</b> %s · %s <span class="small" style="color:#888">(출처: <a href="%s" target="_blank" rel="noopener">%s</a>)</span></li>' % (E(_c[0] or '최근'), E(_c[1]), E(_c[4]), _c[7], E(_c[6]))))
    _pd = price_date(_t['s'])
    if _pd:
        _rel.append((_pd, '<li><b>%s</b> AI만렙이 공식 요금표 확인</li>' % _pd))
    if _t['s'] in CU:
        _rel.append((CU[_t['s']][3], '<li><b>%s</b> AI만렙이 상업적 이용 조건 확인</li>' % CU[_t['s']][3]))
    if _t['add']:
        _rel.append((_t['add'], '<li><b>%s</b> AI만렙에 등록</li>' % _t['add']))
    _rel = [x[1] for x in sorted(_rel, key=lambda x: x[0], reverse=True)]
    if _rel:
        _blk += '<h2>🗓 업데이트 기록</h2><ul class="rel3">%s</ul>' % ''.join(_rel)
    if _blk and '<h2>이런 일에 써요</h2>' in _h:
        _h = _h.replace('<h2>이런 일에 써요</h2>', '<!--XTRA-->' + _PRCSS + _blk + '<!--/XTRA--><h2>이런 일에 써요</h2>', 1)
        open(_f, 'w', encoding='utf-8').write(_h); _ins += 1
print('tool extras', _ins)

from urllib.parse import quote
# ── 소개 배지 (만든 회사가 자기 사이트에 달면 AI만렙으로 링크) ──
_BADGE = '''<svg xmlns="http://www.w3.org/2000/svg" width="232" height="56" viewBox="0 0 232 56"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4F46E5"/><stop offset="1" stop-color="#9333EA"/></linearGradient></defs><rect x=".5" y=".5" width="231" height="55" rx="12" fill="%s" stroke="url(#g)"/><rect x="10" y="10" width="36" height="36" rx="9" fill="url(#g)"/><rect x="17" y="31" width="5" height="9" rx="2" fill="#fff" opacity=".55"/><rect x="25.5" y="26" width="5" height="14" rx="2" fill="#fff" opacity=".8"/><rect x="34" y="20" width="5" height="20" rx="2" fill="#fff"/><path d="M36.5 13l1.2 2.8 2.8 1.2-2.8 1.2-1.2 2.8-1.2-2.8-2.8-1.2 2.8-1.2z" fill="#D9F99D"/><text x="56" y="24" font-family="Pretendard,'Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif" font-size="11" fill="%s">한국 AI 모음 AI만렙에</text><text x="56" y="42" font-family="Pretendard,'Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif" font-size="15.5" font-weight="700" fill="%s">소개된 AI ✓</text></svg>'''
open('assets/badge.svg', 'w', encoding='utf-8').write(_BADGE % ('#fff', '#666', '#1d1d2b'))
open('assets/badge-dark.svg', 'w', encoding='utf-8').write(_BADGE % ('#14141f', '#aab', '#fff'))

def _bcode(s, n, dark=False):
    return '<a href="https://aimanleb.com/tool/%s/" target="_blank" rel="noopener"><img src="https://aimanleb.com/assets/badge%s.svg" alt="%s - AI만렙에 소개된 AI" width="232" height="56"></a>' % (s, '-dark' if dark else '', n.replace('"', ''))

_BJS = ('<script>document.addEventListener("click",function(e){var b=e.target.closest(".bcp");if(!b)return;var t=document.getElementById(b.dataset.t);'
        'try{navigator.clipboard.writeText(t.value)}catch(x){t.select();document.execCommand("copy")}b.textContent="복사됨 ✓";setTimeout(function(){b.textContent="코드 복사"},1500)})</script>')
_BCSS = '<style>.bdg{border:1px dashed #ccd;border-radius:12px;padding:10px 12px;margin:8px 0 16px;background:#fcfcff}.bdg textarea{width:100%;box-sizing:border-box;font:12px/1.5 monospace;border:1px solid #dde;border-radius:8px;padding:6px;height:64px;margin:6px 0}.bdg .bcp{border:1px solid #ccd;background:#fff;border-radius:8px;padding:5px 12px;cursor:pointer}</style>'
_bi = 0
for _t in T:
    if _t['st'].startswith('서비스 종료'):
        continue
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--BDG-->.*?<!--/BDG-->', '', _h, flags=re.S)
    if '<h2>자주 묻는 질문</h2>' not in _h:
        continue
    _blk = ('<!--BDG-->' + _BCSS + '<details class="bdg"><summary><b>🏷 이 AI를 만든 회사라면 — 소개 배지 달기</b></summary>'
            '<p class="small" style="margin:8px 0 4px">회사 홈페이지에 아래 코드를 붙이면 이 배지가 보여요. 누르면 이 소개 페이지로 와요. 무료예요.</p>'
            '<p><img src="/assets/badge.svg" alt="AI만렙에 소개된 AI 배지" width="232" height="56" loading="lazy"></p>'
            '<textarea id="bc-%s" readonly>%s</textarea><button type="button" class="bcp" data-t="bc-%s">코드 복사</button> <a class="small" href="/badge/">어두운 배지·안내 →</a></details>%s'
            '<p class="small" style="margin:-6px 0 18px">✏️ 정보가 틀렸나요? <a href="mailto:rnrwndgur124@naver.com?subject=%s">고칠 내용 알려 주기</a> — 확인 후 바로 고쳐요.</p><!--/BDG-->'
            % (_t['s'], E(_bcode(_t['s'], _t['n'])), _t['s'], _BJS, quote('[AI만렙 정보 수정] %s (/tool/%s/)' % (_t['n'], _t['s']))))
    _blk = re.sub(r'<details class="bdg">.*?</details>', '', _blk, flags=re.S)  # 상세 페이지 반복 블록 제거, 배지 안내는 /badge/에만
    _h = _h.replace('<h2>자주 묻는 질문</h2>', _blk + '<h2>자주 묻는 질문</h2>', 1)
    open(_f, 'w', encoding='utf-8').write(_h); _bi += 1

_bopts = ''.join('<option value="%s">%s</option>' % (_t['s'], E(_t['n'])) for _t in sorted(LIVE, key=lambda x: x['n']))
_bb = (CSS + PCSS + _BCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🏷 소개 배지</span><h1>AI만렙 소개 배지 — 우리 AI가 소개됐다면 무료로 달아 보세요</h1>' + '%%DATES%%'
       + '<p>AI만렙에 소개된 AI 서비스는 회사 홈페이지·블로그·깃허브 README에 <b>「AI만렙에 소개된 AI」 배지</b>를 달 수 있어요. 비용은 없고, 배지를 누르면 한국어 소개 페이지(요금·쓰는 법·비슷한 AI)로 연결돼요.</p>'
       + '<h2>1. 내 AI 고르기</h2><p><select id="bsel" style="font-size:16px;padding:8px;border-radius:10px;border:1px solid #ccd;max-width:100%%">%s</select></p>' % _bopts
       + '<h2>2. 배지 모양 고르기</h2><p><label><input type="radio" name="bth" value="" checked> 밝은 배지</label> &nbsp; <label><input type="radio" name="bth" value="-dark"> 어두운 배지</label></p>'
       + '<p id="bprev" style="padding:14px;border-radius:12px;background:#f3f4f8"><img id="bimg" src="/assets/badge.svg" width="232" height="56" alt="배지 미리 보기"></p>'
       + '<h2>3. 코드 복사해서 붙이기</h2><div class="bdg"><b>HTML (홈페이지)</b><textarea id="bch" readonly></textarea><button type="button" class="bcp" data-t="bch">코드 복사</button></div>'
       + '<div class="bdg"><b>마크다운 (깃허브 README·노션)</b><textarea id="bcm" readonly></textarea><button type="button" class="bcp" data-t="bcm">코드 복사</button></div>'
       + '<h2>우리 AI가 아직 없다면</h2><p><a class="cta" href="/submit/">AI 서비스 등록 신청 →</a> 확인 후 소개 페이지를 만들어 드려요.</p>'
       + '<p class="small" style="color:#777">배지는 AI만렙이 그 서비스를 보증한다는 뜻이 아니에요. 소개 내용이 틀렸다면 소개 페이지의 「정보가 틀렸나요?」로 알려 주세요.</p>'
       + '<script>(function(){var s=document.getElementById("bsel"),h=document.getElementById("bch"),m=document.getElementById("bcm"),im=document.getElementById("bimg"),pv=document.getElementById("bprev");'
       + 'var q=(location.hash||"").slice(1);if(q&&s.querySelector("option[value=\\""+q+"\\"]"))s.value=q;'
       + 'function u(){var th=(document.querySelector("input[name=bth]:checked")||{}).value||"",sl=s.value,n=s.options[s.selectedIndex].text.replace(/"/g,"");'
       + 'var img="https://aimanleb.com/assets/badge"+th+".svg",url="https://aimanleb.com/tool/"+sl+"/";im.src="/assets/badge"+th+".svg";pv.style.background=th?"#2a2a38":"#f3f4f8";'
       + 'h.value="<a href=\\""+url+"\\" target=\\"_blank\\" rel=\\"noopener\\"><img src=\\""+img+"\\" alt=\\""+n+" - AI만렙에 소개된 AI\\" width=\\"232\\" height=\\"56\\"></a>";'
       + 'm.value="[!["+n+" - AI만렙에 소개된 AI]("+img+")]("+url+")"}'
       + 's.onchange=u;document.querySelectorAll("input[name=bth]").forEach(function(r){r.onchange=u});u()})();</script>' + _BJS + GCSS)
page('/badge/', 'AI만렙 소개 배지 - AI 서비스 홈페이지에 무료로 다는 「AI만렙에 소개된 AI」 | AI만렙',
     'AI만렙에 소개된 AI 서비스라면 회사 홈페이지·블로그·깃허브 README에 무료 배지를 달 수 있어요. HTML·마크다운 코드 복사, 밝은·어두운 배지.',
     '소개 배지', _bb, [('배지를 달면 돈이 드나요?', '아니요, 무료예요.'),
                      ('배지를 누르면 어디로 가요?', 'AI만렙의 그 AI 소개 페이지(요금·쓰는 법·비슷한 AI)로 가요.'),
                      ('우리 AI가 목록에 없어요.', '「AI 서비스 등록 신청」 페이지에서 신청하면 확인 후 소개 페이지를 만들어요.')], 'AI만렙 소개 배지')
_addsm('/badge/')
C['badge'] = _bi
print('badge pages', _bi)

# ── 오늘의 AI (홈, 매일 바뀜) ──
import hashlib as _hl, json as _js
_DP = [t for t in LIVE if t['s'] in GUIDE and t['fr'] in ('Y', 'L') and not t['st'] and '줘' in (GUIDE[t['s']].get('q') or '') and not set(tasks_of(t)) & {'coding', 'code-review', 'agent-builder', 'open-source', 'local'}]
_DP.sort(key=lambda t: _hl.md5(('d' + t['s']).encode()).hexdigest())
_DJ = [[t['s'], t['n'], t['d'], (GUIDE[t['s']].get('good') or [''])[0], GUIDE[t['s']]['q'], color(t['s']), FREE[t['fr']]] for t in _DP]
_DBY = {x[0]: x for x in _DJ}
# 날짜별 「오늘의 AI」 일정: 한 번 정한 날은 바뀌지 않게 저장
_SF = os.path.join(HERE, 'daily_sched.json')
try:
    _SCH = _js.load(open(_SF, encoding='utf-8'))
except Exception:
    _SCH = {}
_today = datetime.datetime.utcnow() + datetime.timedelta(hours=9)
_today = _today.date()
if not _SCH:
    _SCH[_today.isoformat()] = 'submagic' if 'submagic' in _DBY else _DJ[0][0]
_used = list(_SCH.values())
_cyc = [x[0] for x in _DJ]
for _k in range(-30, 61):
    _ds = (_today + datetime.timedelta(days=_k)).isoformat()
    if _ds in _SCH and _SCH[_ds] in _DBY:
        continue
    if _k < 0 and _ds not in _SCH:
        continue
    _recent = set(_used[-120:])
    _pick = next((c for c in _cyc if c not in _recent), None) or _cyc[(_today.toordinal() + _k) % len(_cyc)]
    _SCH[_ds] = _pick; _used.append(_pick)
_SCH = dict(sorted(_SCH.items()))
_js.dump(_SCH, open(_SF, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
_DOUT = {d: _DBY[sl] for d, sl in _SCH.items() if sl in _DBY and d >= (_today - datetime.timedelta(days=1)).isoformat()}
_js.dump(_DOUT, open('assets/daily.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
_d0 = _DBY.get(_SCH.get(_today.isoformat()))
_dn = _today.toordinal()
if _d0:
    _DB = ('<!--DAILY--><section id="daily" style="max-width:980px;margin:0 auto 18px;padding:0 2px"><style>#daily .dc,#daily .dc p{white-space:normal;text-align:left}#daily .dc{border:1px solid #e3e5f0;border-radius:18px;padding:14px 16px;background:linear-gradient(135deg,#fff,#f7f5ff);color:#1d1d2b}'
           '#daily .dk{font-size:13px;font-weight:800;color:#5b4cf0;letter-spacing:.02em}#daily .dn{display:flex;align-items:center;gap:10px;margin:6px 0 4px}#daily .di{width:38px;height:38px;border-radius:11px;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}'
           '#daily .dn a{font-size:19px;font-weight:800;color:#1d1d2b;text-decoration:none}#daily .dd{margin:4px 0;font-size:15px;line-height:1.55}#daily .dg{font-size:14px;color:#127a3e;margin:2px 0 8px}'
           '#daily .dq{white-space:pre-wrap;background:#fff;border:1px dashed #cfcaf7;border-radius:10px;padding:8px 10px;font-size:14px;line-height:1.55;margin:6px 0}#daily button,#daily .dl{border:1px solid #ccd;background:#fff;border-radius:9px;padding:6px 12px;font-size:14px;cursor:pointer;color:#1d1d2b;text-decoration:none;font-family:inherit;display:inline-block;margin:2px 4px 2px 0}'
           '#daily .dl.p{background:#5b4cf0;border-color:#5b4cf0;color:#fff;font-weight:700}#daily small{color:#777}</style>'
           '<div class="dc"><span class="dk">🌟 오늘의 AI</span> <small id="ddate"></small>'
           '<div class="dn"><span class="di" id="dic" style="background:%s">%s</span><a id="dnm" href="/tool/%s/">%s</a> <span class="bg f" id="dfr" style="font-size:12px">%s</span></div>'
           '<p class="dd" id="dds">%s</p><p class="dg" id="dgd">👍 %s</p>'
           '<div class="dq" id="dqq">%s</div>'
           '<button type="button" id="dcp">첫 질문 복사</button><a class="dl p" id="dgo" href="/tool/%s/">쓰는 법 보기 →</a><a class="dl" href="/daily/">지난 오늘의 AI</a>'
           '<p style="margin:6px 0 0"><small>매일 자정에 다른 AI로 바뀌어요. 내일 또 와서 확인하세요.</small></p></div>'
           '<script>(function(){var n=Math.floor((Date.now()+324e5)/864e5),D=new Date(n*864e5);document.getElementById("ddate").textContent=(D.getUTCMonth()+1)+"월 "+D.getUTCDate()+"일";'
           'var ds=D.toISOString().slice(0,10);if(ds!=="%s"){fetch("/assets/daily.json").then(function(r){return r.json()}).then(function(A){var x=A[ds];if(!x)return;'
           'var $=function(i){return document.getElementById(i)};$("dic").style.background=x[5];$("dic").textContent=x[1].charAt(0);$("dnm").textContent=x[1];$("dnm").href=$("dgo").href="/tool/"+x[0]+"/";'
           '$("dfr").textContent=x[6];$("dds").textContent=x[2];$("dgd").textContent="👍 "+x[3];$("dqq").textContent=x[4]}).catch(function(){})}'
           'document.getElementById("dcp").onclick=function(){var t=document.getElementById("dqq").textContent,b=this;try{navigator.clipboard.writeText(t)}catch(e){}b.textContent="복사됨 ✓";setTimeout(function(){b.textContent="첫 질문 복사"},1500)}})();</script></section><!--/DAILY-->'
           % (_d0[5], E(_d0[1][0]), _d0[0], E(_d0[1]), E(_d0[6]), E(_d0[2]), E(_d0[3]), E(_d0[4]), _d0[0], _today.isoformat()))
    _hh = open('index.html', encoding='utf-8').read()
    _hh = re.sub(r'<!--DAILY-->.*?<!--/DAILY-->', '', _hh, flags=re.S)
    if '<!--/ETABS-->' in _hh:
        _hh = _hh.replace('<!--/ETABS-->', '<!--/ETABS-->' + _DB, 1)
        open('index.html', 'w', encoding='utf-8').write(_hh)
    # 지난 오늘의 AI (최근 30일 + 다음 7일은 숨김)
    _rows = []
    for _k in range(0, 30):
        _dt = _today - datetime.timedelta(days=_k)
        _x = _DBY.get(_SCH.get(_dt.isoformat()))
        if not _x:
            continue
        _rows.append('<li><b>%d월 %d일</b> <a href="/tool/%s/">%s</a> — %s</li>' % (_dt.month, _dt.day, _x[0], E(_x[1]), E(_x[2])))
    _dly = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🌟 오늘의 AI</span><h1>오늘의 AI — 매일 하나씩, 바로 써 보는 AI 소개</h1>' + '%%DATES%%'
            + '<p>AI만렙 첫 화면에는 매일 자정마다 <b>무료로 써 볼 수 있는 AI 하나</b>가 바뀌어 나와요. 잘하는 것 한 줄과 복사해서 바로 넣는 첫 질문까지 함께. 아래는 지금까지 소개한 AI예요(최근 30일).</p>'
            + '<ul class="rel3" style="list-style:none;padding-left:0">%s</ul>' % ''.join(_rows)
            + '<p><a class="cta" href="/">오늘의 AI 보러 가기 →</a> <a class="cta g" href="/newsletter/">📮 매주 메일로 받기</a></p>' + GCSS)
    page('/daily/', '오늘의 AI - 매일 하나씩 소개하는 무료로 써 보는 AI (최근 30일) | AI만렙',
         '매일 자정 바뀌는 「오늘의 AI」: 무료로 써 볼 수 있는 AI 하나와 잘하는 것, 복사해서 바로 쓰는 첫 질문. 최근 30일 목록.',
         '오늘의 AI', _dly, [('오늘의 AI는 어떻게 고르나요?', 'AI만렙이 쓰는 법을 정리해 둔 AI 중 무료로 시작할 수 있는 것을 날마다 돌아가며 소개해요. 광고를 받고 고르지 않아요.')], '오늘의 AI')
    _addsm('/daily/')
    print('daily pool', len(_DJ), 'today', _d0[0], 'sched', len(_SCH))

# ── AI 상세: 이 AI를 많이 쓰는 직업 (직업별 AI로 연결) ──
_ri = 0
for _t in T:
    if _t['st'].startswith('서비스 종료'):
        continue
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--ROLEC-->.*?<!--/ROLEC-->', '', _h, flags=re.S)
    _tk = set(tasks_of(_t))
    _sc = []
    for _i, (_rs, _rn, _ric, _rd, _rtk, _rtips) in enumerate(ROLES):
        _o = len(_tk & set(_rtk))
        if _o:
            _sc.append((-_o, _i, _rs, _rn, _ric))
    _sc.sort()
    if not _sc:
        continue
    _blk = ('<!--ROLEC--><h2>👥 이런 직업에서 많이 써요</h2><p>' + ''.join('<a class="bg t" href="/for/%s/">%s %s</a>' % (x[2], x[4], E(x[3])) for x in _sc[:5])
            + '<a class="bg t more" href="/for/">직업 %d개 전체</a></p><!--/ROLEC-->' % len(ROLES))
    if '<!--BDG-->' in _h:
        _h = _h.replace('<!--BDG-->', _blk + '<!--BDG-->', 1)
    elif '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', _blk + '<h2>자주 묻는 질문</h2>', 1)
    else:
        continue
    open(_f, 'w', encoding='utf-8').write(_h); _ri += 1
print('role chips', _ri)

# ── 구조화 데이터(검색 결과에 앱 정보·목록·경로 표시) ──
_CATMAP = {'코딩': 'DeveloperApplication', '이미지·디자인': 'DesignApplication', '영상': 'MultimediaApplication', '목소리·음악': 'MultimediaApplication',
           '업무': 'BusinessApplication', '공부·검색': 'EducationalApplication', '글쓰기·대화': 'BusinessApplication', '한국 AI': 'BusinessApplication'}
def _ld(obj):
    return '<script type="application/ld+json" data-am="ld">' + _js.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'
def _crumb(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': 'https://aimanleb.com' + u} for i, (n, u) in enumerate(items)]}
def _put_ld(f, objs):
    try:
        h = open(f, encoding='utf-8').read()
    except Exception:
        return False
    h = re.sub(r'<script type="application/ld\+json" data-am="ld">.*?</script>', '', h, flags=re.S)
    if '</head>' not in h:
        return False
    h = h.replace('</head>', _ld({'@context': 'https://schema.org', '@graph': objs}) + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(h)
    return True
_nld = 0
for _t in LIVE:
    _tk = tasks_of(_t)
    _grp = TASKS[_tk[0]][1] if _tk and _tk[0] in TASKS else '업무'
    _app = {'@type': 'SoftwareApplication', 'name': _t['n'], 'url': 'https://aimanleb.com/tool/%s/' % _t['s'], 'sameAs': _t['url'],
            'description': _t['d'], 'applicationCategory': _CATMAP.get(_grp, 'BusinessApplication'),
            'author': {'@type': 'Organization', 'name': _t['co']}}
    if _t['fr'] in ('Y', 'L'):
        _app['offers'] = {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW', 'description': FREE[_t['fr']]}
    if _put_ld('tool/%s/index.html' % _t['s'], [_app, _crumb([('홈', '/'), ('AI 찾기', '/tasks/'), (_t['n'], '/tool/%s/' % _t['s'])])]):
        _nld += 1
for _k, _v in TASKS.items():
    _f = 'task/%s/index.html' % _k
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _sl = []
    for _m in re.finditer(r'<a class="nm" href="/tool/([a-z0-9\-]+)/">', _h):
        if _m.group(1) not in _sl: _sl.append(_m.group(1))
    _il = {'@type': 'ItemList', 'name': _v[0] + ' 추천', 'numberOfItems': len(_sl),
           'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': 'https://aimanleb.com/tool/%s/' % s} for i, s in enumerate(_sl[:50])]}
    if _put_ld(_f, [_il, _crumb([('홈', '/'), ('할 일로 AI 찾기', '/tasks/'), (_v[0], '/task/%s/' % _k)])]):
        _nld += 1
for _r in ROLES:
    _f = 'for/%s/index.html' % _r[0]
    if _put_ld(_f, [_crumb([('홈', '/'), ('직업별 AI', '/for/'), (_r[1], '/for/%s/' % _r[0])])]):
        _nld += 1
print('ld+json pages', _nld)

# ── 새로 들어온 AI RSS (/new/rss.xml) ──
from email.utils import format_datetime as _fdt
from xml.sax.saxutils import escape as _xe
_NEWL = sorted([t for t in LIVE if t['add']], key=lambda t: (t['add'], t['s']), reverse=True)[:60]
_items = []
for _t in _NEWL:
    _dt = datetime.datetime.fromisoformat(_t['add'] + 'T09:00:00+09:00')
    _items.append('<item><title>%s</title><link>https://aimanleb.com/tool/%s/</link><guid isPermaLink="true">https://aimanleb.com/tool/%s/</guid><pubDate>%s</pubDate><description>%s</description><category>%s</category></item>'
                  % (_xe(_t['n']), _t['s'], _t['s'], _fdt(_dt), _xe('%s · %s · %s — %s' % (_t['co'], _t['nat'], FREE[_t['fr']], _t['d'])), _xe(', '.join(TASKS[k][0] for k in tasks_of(_t)[:3] if k in TASKS))))
_rss = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>AI만렙 — 새로 들어온 AI</title><link>https://aimanleb.com/new/</link>'
        '<description>AI만렙에 새로 들어온 AI 서비스(무료 여부·한국어 지원·쓰임새)</description><language>ko</language><lastBuildDate>%s</lastBuildDate>%s</channel></rss>'
        % (_fdt(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))), ''.join(_items)))
os.makedirs('new', exist_ok=True)
open('new/rss.xml', 'w', encoding='utf-8').write(_rss)
_LNK = '<link rel="alternate" type="application/rss+xml" title="AI만렙 새로 들어온 AI" href="/new/rss.xml">'
for _f in ('new/index.html', 'index.html'):
    _h = open(_f, encoding='utf-8').read()
    if _LNK not in _h and '</head>' in _h:
        _h = _h.replace('</head>', _LNK + '</head>', 1)
    if _f == 'new/index.html' and 'href="/new/rss.xml">📡' not in _h:
        _h = _h.replace('</h1>', '</h1><p class="small"><a href="/new/rss.xml">📡 RSS로 새 AI 받아 보기</a> · <a href="/newsletter/">📮 매주 메일로 받기</a></p>', 1)
    open(_f, 'w', encoding='utf-8').write(_h)
print('new rss', len(_items))

# ── 내 AI 레벨 진단 (/level/) — 10문제, 레벨 1~10, 약한 부분에 맞춘 다음 단계 ──
_LQ = [
    ('AI(챗GPT·제미나이 등)를 얼마나 자주 쓰세요?', ['거의 안 써요', '한 달에 몇 번', '일주일에 몇 번', '거의 매일'], ('daily', '매일 하나씩 써 보기', '/daily/')),
    ('지금까지 써 본 AI 서비스는 몇 개예요?', ['0~1개', '2~3개', '4~6개', '7개 이상'], ('tasks', '할 일별로 AI 골라 써 보기', '/tasks/')),
    ('질문할 때 역할·상황·원하는 형식을 같이 적나요?', ['그냥 짧게 물어봐요', '가끔 상황을 적어요', '대부분 상황과 형식을 적어요', '예시까지 넣고 고쳐 가며 물어요'], ('prompt', '복사해 쓰는 요청문으로 질문 실력 올리기', '/prompts/')),
    ('AI 답의 숫자·사실을 확인하나요?', ['그대로 믿어요', '가끔 확인해요', '중요한 건 확인해요', '출처를 받아 항상 확인해요'], ('verify', '출처를 달아 주는 AI 검색 써 보기', '/task/search/')),
    ('PDF·엑셀·사진 같은 파일을 AI에 올려 써 봤나요?', ['안 해 봤어요', '한두 번', '종종 해요', '업무에 늘 써요'], ('files', 'PDF에 질문하는 AI 써 보기', '/task/pdf-chat/')),
    ('AI로 그림·영상·목소리를 만들어 봤나요?', ['안 해 봤어요', '하나 해 봤어요', '두 가지 이상', '결과물을 실제로 써요'], ('media', '그림 만드는 AI부터 시작하기', '/task/image/')),
    ('반복되는 일을 AI로 자동화해 봤나요?(메일 정리, 자료 모으기 등)', ['아니요', '해 보고 싶어요', '한두 개 해 봤어요', '여러 개를 돌리고 있어요'], ('auto', '일 자동화하는 AI 알아보기', '/task/automation/')),
    ('회사 자료·개인정보를 AI에 넣을 때 조심하나요?', ['생각해 본 적 없어요', '조금 신경 써요', '민감한 건 빼고 넣어요', '학습 설정까지 꺼 두고 써요'], ('privacy', 'AI 개인정보·학습 설정 비교 보기', '/ai-privacy/')),
    ('AI 유료 요금제를 고를 때 비교해 보나요?', ['써 본 적 없어요', '그냥 유명한 걸 써요', '무료 범위를 비교해요', '원화 요금·조건까지 비교해요'], ('price', 'AI 구독료 한눈에 비교하기', '/calc/#compare')),
    ('AI 덕분에 일·공부 시간이 얼마나 줄었나요?', ['모르겠어요', '조금', '눈에 띄게', '일하는 방식이 바뀌었어요'], ('work', '내 직업에 맞는 AI 찾기', '/for/')),
]
_LV = ['AI 첫걸음', 'AI 구경꾼', 'AI 새내기', 'AI 입문자', 'AI 활용가', 'AI 숙련자', 'AI 고수', 'AI 달인', 'AI 마스터', 'AI 만렙']
_lqh = ''.join('<div class="lq" data-i="%d"><p class="lqt"><b>%d.</b> %s</p>%s</div>' % (
    i, i + 1, E(q), ''.join('<label><input type="radio" name="q%d" value="%d"> %s</label>' % (i, v, E(o)) for v, o in enumerate(opts))) for i, (q, opts, _) in enumerate(_LQ))
_ljs = ('<script>(function(){var LV=' + _js.dumps(_LV, ensure_ascii=False) + ',NX=' + _js.dumps([[x[2][1], x[2][2]] for x in _LQ], ensure_ascii=False) + ';'
        'var f=document.getElementById("lvf"),r=document.getElementById("lvr"),prev=null;try{prev=JSON.parse(localStorage.getItem("am_level")||"null")}catch(e){}'
        'if(prev){var pv=document.getElementById("lvprev");pv.style.display="";pv.textContent="지난번 결과: Lv."+prev.l+" "+LV[prev.l-1]+" ("+prev.d+") — 다시 해 보고 얼마나 올랐는지 확인하세요."}'
        'f.onsubmit=function(e){e.preventDefault();var s=0,a=[],miss=0;for(var i=0;i<' + str(len(_LQ)) + ';i++){var c=f.querySelector("input[name=q"+i+"]:checked");if(!c){miss++;continue}var v=+c.value;s+=v;a.push([v,i])}'
        'if(miss){alert("아직 안 고른 문제가 "+miss+"개 있어요.");return}'
        'var l=Math.max(1,Math.min(10,Math.round(s/3)));if(s>=29)l=10;'
        'a.sort(function(x,y){return x[0]-y[0]});var weak=a.slice(0,3).filter(function(x){return x[0]<3});'
        'var bar="";for(var k=1;k<=10;k++)bar+=k<=l?"🟪":"⬜";'
        'document.getElementById("lvl").textContent="Lv."+l;document.getElementById("lvn").textContent=LV[l-1];document.getElementById("lvb").textContent=bar;document.getElementById("lvs").textContent=s+" / 30점";'
        'document.getElementById("lvw").innerHTML=weak.length?weak.map(function(x){return "<li><a href=\\""+NX[x[1]][1]+"\\">"+NX[x[1]][0]+" →</a></li>"}).join(""):"<li>모든 영역이 최고 수준이에요. <a href=\\"/new/\\">새로 들어온 AI</a>로 계속 앞서 가세요.</li>";'
        'r.style.display="";r.scrollIntoView({behavior:"smooth",block:"start"});'
        'var d=new Date(Date.now()+324e5).toISOString().slice(0,10);try{localStorage.setItem("am_level",JSON.stringify({l:l,s:s,d:d}))}catch(e){}'
        'var txt="내 AI 레벨은 Lv."+l+" "+LV[l-1]+"!\\n"+bar+"\\n1분 진단 👉 https://aimanleb.com/level/";'
        'document.getElementById("lvsh").onclick=function(){if(navigator.share){navigator.share({text:txt}).catch(function(){})}else{try{navigator.clipboard.writeText(txt)}catch(e){}this.textContent="결과 복사됨 ✓"}}};'
        '})();</script>')
_lb = (CSS + PCSS + '<style>.lq{border:1px solid #e3e5f0;border-radius:14px;padding:12px 14px;margin:10px 0;background:#fff}.lqt{margin:0 0 8px;font-size:16px}.lq label{display:block;padding:7px 8px;border-radius:9px;cursor:pointer;font-size:15px}.lq label:hover{background:#f4f2ff}.lq input{margin-right:6px}'
       '#lvr{scroll-margin-top:80px;border:2px solid #5b4cf0;border-radius:18px;padding:18px;margin:16px 0;background:linear-gradient(135deg,#fff,#f4f1ff);text-align:center}#lvl{font-size:44px;font-weight:900;color:#5b4cf0;display:block}#lvn{font-size:22px;font-weight:800;display:block}#lvb{font-size:20px;letter-spacing:2px;display:block;margin:8px 0}#lvw{text-align:left;margin:10px auto;max-width:520px}'
       '#lvprev{background:#fff7e0;border:1px solid #f3d27a;border-radius:12px;padding:8px 12px;font-size:14.5px}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">🎮 AI 레벨 진단</span><h1>내 AI 레벨은? AI 활용 능력 1분 진단 (10문제)</h1>' + '%%DATES%%'
       + '<p>10문제에 답하면 <b>Lv.1 AI 첫걸음 ~ Lv.10 AI 만렙</b> 중 내 레벨과, 레벨을 올리려면 무엇부터 하면 좋을지 알려 드려요. 답은 이 기기에만 저장되고 어디로도 보내지 않아요.</p>'
       + '<p id="lvprev" style="display:none"></p>'
       + '<form id="lvf">' + _lqh + '<p><button class="cta" style="border:0;cursor:pointer;font-size:17px">내 레벨 보기</button></p></form>'
       + '<div id="lvr" style="display:none"><span id="lvl"></span><span id="lvn"></span><span id="lvb"></span><span id="lvs" class="small"></span>'
       + '<h2 style="font-size:18px;margin-top:14px">레벨을 올리려면 이것부터</h2><ul id="lvw"></ul>'
       + '<p><button type="button" id="lvsh" class="cta" style="border:0;cursor:pointer">↗ 결과 공유하기</button> <a class="cta g" href="/for/">내 직업에 맞는 AI</a></p>'
       + '<p class="small" style="color:#777">재미로 보는 자가 진단이에요. 시험이나 자격과는 관계없어요.</p></div>'
       + _ljs + GCSS)
page('/level/', 'AI 활용 능력 테스트 - 내 AI 레벨은? 10문제 1분 진단 (Lv.1~Lv.10) | AI만렙',
     '10문제로 알아보는 내 AI 활용 레벨(Lv.1 AI 첫걸음 ~ Lv.10 AI 만렙). 질문 실력·사실 확인·파일 활용·자동화·개인정보까지 점검하고, 레벨을 올리는 다음 단계를 알려 드려요. 무료, 저장 안 함.',
     'AI 레벨 진단', _lb, [('결과가 어디에 저장돼요?', '이 기기(브라우저)에만 저장돼요. 다음에 다시 하면 지난번 레벨과 비교해 보여 줘요.'),
                       ('점수는 어떻게 매겨요?', '문제마다 0~3점, 30점 만점을 10단계로 나눠요. 재미로 보는 자가 진단이에요.')], '내 AI 레벨 진단')
_addsm('/level/')
print('level quiz', len(_LQ))

# ── 첫 화면 「AI만렙이 확인한 숫자」 + /criteria/ 소개 기준 ──
_n_ko = sum(1 for t in LIVE if t['ko'] == 'Y')
_n_kr = sum(1 for t in LIVE if t['nat'] == '한국')
_n_pr = len([s for s in PRICE if price_date(s) and any(t['s'] == s for t in LIVE)])  # 12/9: 홈 숫자 하나로 맞춤(확인 날짜 있는 것만)
_n_cu = len([s for s in CU if any(t['s'] == s for t in LIVE)])
_n_gd = len([t for t in LIVE if t['s'] in GUIDE])
_n_free = sum(1 for t in LIVE if t['fr'] in ('Y', 'L'))
_CNT = [('/tools/', len(LIVE), '소개한 AI'), ('/lists/korean-ok/', _n_ko, '한국어 잘 되는 AI'), ('/lists/korean-made/', _n_kr, '국산 AI'),
        ('/free/', _n_free, '무료 시작·맛보기'), ('/calc/#compare', _n_pr, '공식 요금 확인'), ('/lists/krw-price/', sum(1 for t in LIVE if any(re.match(r'[0-9,]+원/', p) for _, p, _ in PRICE.get(t['s'], []))), '원화 요금 확인'), ('/commercial/', _n_cu, '상업적 이용 확인'), ('/tasks/', _n_gd, 'AI별 쓰는 법')]
_CB = ('<!--CNT--><section class="amcnt" aria-label="AI만렙이 확인한 숫자"><style>.amcnt{max-width:980px;margin:0 auto 16px;padding:0 2px}.amcnt .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}'
       '.amcnt a{display:block;border:1px solid #e3e5f0;border-radius:14px;padding:10px 12px;background:#fff;text-decoration:none;color:#1d1d2b;text-align:left}.amcnt a:hover{border-color:#5b4cf0}'
       '.amcnt b{display:block;font-size:22px;font-weight:900;color:#5b4cf0}.amcnt span{font-size:13px;color:#555;word-break:keep-all;display:block;line-height:1.35}.amcnt p{margin:6px 2px 0;font-size:12.5px;color:#777;text-align:left}@media(max-width:520px){.amcnt .g{grid-template-columns:repeat(3,1fr)}.amcnt b{font-size:19px}}</style>'
       '<div class="g">' + ''.join('<a href="%s"><b>%s</b><span>%s</span></a>' % (u, format(n, ','), E(lb)) for u, n, lb in _CNT) + '</div>'
       '<p>요금·상업적 이용은 공식 요금표·약관을 직접 열어 확인한 것만 셉니다. <a href="/criteria/" style="display:inline;border:0;padding:0;background:none;color:#5b4cf0">AI만렙이 AI를 소개하는 기준 →</a></p></section><!--/CNT-->')
_hh = open('index.html', encoding='utf-8').read()
_hh = re.sub(r'<!--CNT-->.*?<!--/CNT-->', '', _hh, flags=re.S)
if '<!--/ETABS-->' in _hh:
    _hh = _hh.replace('<!--/ETABS-->', '<!--/ETABS-->' + _CB, 1)
    open('index.html', 'w', encoding='utf-8').write(_hh)
_crb = (CSS + PCSS + '<span class="meta" style="color:var(--brand);font-weight:700">🔎 소개 기준</span><h1>AI만렙이 AI를 소개하는 기준 — 무엇을 확인하고, 무엇은 쓰지 않나</h1>' + '%%DATES%%'
        + '<p>AI만렙은 한국 사람이 AI를 고를 때 꼭 알아야 할 것(무료 범위, 한국어, 원화 요금, 상업적 이용)을 정리해요. 아래는 정보를 싣는 규칙이에요.</p>'
        + '<h2>1. 공식 출처로 확인한 것만 써요</h2><ul><li>요금은 각 서비스의 <b>공식 요금표</b>를 열어 확인하고, 확인한 날짜를 AI 상세 페이지 「업데이트 기록」에 남겨요. 지금 <b>%d개</b> AI의 요금을 확인했어요.</li>' % _n_pr
        + '<li>상업적 이용(유튜브 수익 영상·판매 가능 여부)은 <b>공식 약관·도움말</b> 링크와 함께 적어요. 지금 <b>%d곳</b>을 확인했어요(<a href="/commercial/">상업적 이용 정리</a>).</li>' % _n_cu
        + '<li>출시·종료·이름 변경은 회사 공식 발표나 공식 블로그를 출처로 달아요(<a href="/changes/">바뀐 AI 기록</a>).</li></ul>'
        + '<h2>2. 확인하지 못한 건 채우지 않아요</h2><ul><li>숫자를 짐작해서 쓰지 않아요. 확인 전이면 「확인 전」이라고 그대로 둬요.</li><li>문을 닫은 서비스는 지우지 않고 「서비스 종료」로 표시해, 예전 글을 보고 찾아온 분이 헤매지 않게 해요.</li></ul>'
        + '<h2>3. 「무료」와 「한국어」는 이렇게 나눠요</h2><ul><li><b>무료로 시작</b>: 주요 기능을 무료로 넉넉히 써 볼 수 있음 · <b>무료 맛보기</b>: 크레딧·횟수·기간이 정해진 무료 · <b>유료</b>: 무료로는 거의 못 씀</li>'
        + '<li id="ko"><b>한국어 3단계</b>(목록 카드의 점 3개) — <b>3단계 한국어 기본</b>: 한국에서 만든 서비스라 화면·답이 한국어 기본 · <b>2단계 한국어 잘 됨</b>: 해외 서비스지만 한국어로 질문·결과가 자연스러움 · <b>1단계 한국어 일부</b>: 영어 중심이라 화면이나 결과 일부만 한국어</li><li>무료 범위는 자주 바뀌어서, 결제 전에는 공식 사이트에서 한 번 더 확인하시길 권해요.</li></ul>'
        + '<h2 id="check">「AI만렙 확인 6가지」는 이렇게 매겨요</h2><p>AI마다 아래 6가지를 <b>공식 자료와 AI만렙이 확인한 데이터로만</b> 표시해요. 누가 더 좋다는 점수가 아니라, 한국에서 쓰기 편한지 한눈에 보는 체크예요. 목록 카드의 「✅ 확인 n/6」도 같은 기준이고, 목록에서 「확인 많은 순」으로 정렬할 수 있어요.</p><ul>'
          '<li><b>무료로 시작</b>: 무료로 시작하거나 맛보기가 있으면 ✓</li><li><b>한국어</b>: 한국어로 잘 되면 ✓, 일부만 되면 △</li><li><b>원화 요금</b>: 공식 요금표에 원화 가격이 있으면 ✓ (국내 카드 결제가 편함), 달러만 있으면 ✗</li>'
          '<li><b>상업적 이용 확인</b>: 공식 약관·도움말을 열어 수익 영상·판매에 써도 되는지 확인했으면 ✓</li><li><b>국산</b>: 국내 회사가 만들었으면 ✓</li><li><b>쓰는 법</b>: AI만렙이 처음 써 보기 3단계와 첫 요청문을 정리했으면 ✓</li></ul>'
          '<p class="small" style="color:#666">－ 표시는 「아직 확인 전」이라는 뜻이에요. 확인하는 대로 채우고, 돈을 받고 ✓를 붙이지 않아요.</p>'
        + '<h2>4. 돈을 받고 순서를 바꾸지 않아요</h2><ul><li>추천 순서는 무료 여부·한국어·AI만렙이 확인한 정보로 정해요. 일부 「공식 사이트 열기」는 제휴 링크일 수 있지만, 제휴 여부는 순서와 평가에 영향을 주지 않아요(<a href="/advertise/">광고·제휴 원칙</a>).</li>'
        + '<li>이용자 별점은 한 사람이 한 번만 줄 수 있고, 가짜 별점·후기를 만들지 않아요.</li></ul>'
        + '<h2>5. 틀린 정보는 바로 고쳐요</h2><ul><li>모든 AI 상세 페이지 아래 「정보가 틀렸나요?」로 알려 주시면 확인 후 고쳐요.</li><li>AI 서비스를 운영하신다면 <a href="/submit/">무료 등록 신청</a>을 해 주세요. 확인 후 소개 페이지를 만들어요.</li></ul>'
        + '<h2>지금 숫자</h2><p>소개한 AI <b>%d개</b> · 한국어 잘 되는 AI <b>%d개</b> · 국산 AI <b>%d개</b> · AI별 쓰는 법 <b>%d개</b> · 할 일 <b>%d가지</b> · 직업 <b>%d개</b></p>' % (len(LIVE), _n_ko, _n_kr, _n_gd, len(TASKS), len(ROLES))
        + GCSS)
page('/criteria/', 'AI만렙 소개 기준 - 공식 요금표·약관으로 확인한 것만 씁니다 | AI만렙',
     'AI만렙이 AI 정보를 싣는 규칙: 공식 요금표·약관으로 확인하고 날짜를 남김, 확인 못 한 건 채우지 않음, 무료·한국어 구분 기준, 돈 받고 순서 안 바꿈, 틀린 정보 정정.',
     '소개 기준', _crb, [('요금은 얼마나 자주 확인해요?', '새 AI를 넣을 때와 요금이 바뀌었다는 공식 발표가 있을 때 다시 확인하고, 확인 날짜를 AI 상세 페이지에 남겨요.'),
                       ('광고를 받으면 순위가 올라가요?', '아니요. 추천 순서는 돈과 관계없이 정해요.')], 'AI만렙 소개 기준')
_addsm('/criteria/')
print('counters', _CNT[:3], 'criteria ok')

# ── AI 상세: 이런 분께 맞아요 / 안 맞아요 + 다른 AI와 비교 ──
_FIT_CSS = ('<style>.fit2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0 12px}@media(max-width:560px){.fit2{grid-template-columns:1fr}}.fit2>div{border-radius:14px;padding:10px 14px}'
            '.fit2 .y{background:#effaf3;border:1px solid #bfe6cc}.fit2 .n{background:#fff5f3;border:1px solid #f3cdc4}.fit2 b{display:block;margin-bottom:4px}.fit2 ul{margin:0;padding-left:18px}.fit2 li{font-size:14.5px;line-height:1.55;margin:2px 0}'
            '.cmpx{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:4px 0 18px}.cmpx select{font-size:15px;padding:7px 8px;border-radius:10px;border:1px solid #ccd;max-width:100%}.cmpx a{border:1px solid #5b4cf0;border-radius:10px;padding:7px 12px;text-decoration:none;font-weight:700}</style>')
_nfit = 0
for _t in LIVE:
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--FIT-->.*?<!--/FIT-->', '', _h, flags=re.S)
    if '<h2>⭐ 이용자 별점</h2>' not in _h:
        continue
    _tk = [k for k in tasks_of(_t) if k in TASKS and k not in ('korean', 'local', 'open-source')]
    _y, _n = [], []
    if _tk:
        _y.append('%s이 필요한 분' % ' · '.join(TASKS[k][0].replace(' AI', '').replace('하는', '하기').strip() for k in _tk[:2]) if False else '「%s」가 필요한 분' % TASKS[_tk[0]][0])
    if _t['fr'] == 'Y': _y.append('돈 안 내고 주요 기능을 써 보고 싶은 분')
    if _t['ko'] == 'Y': _y.append('한국어로 묻고 답 받는 게 편한 분')
    if _t['nat'] == '한국': _y.append('국내 회사 서비스가 편한 분(한국 고객센터·원화)')
    _cf = CU_FREE.get(_t['s'], ('', ''))[0]
    if _cf == '허용': _y.append('무료로 만든 결과물도 상업적으로 쓰려는 분(공식 안내 기준)')
    if _t['fr'] == 'N': _n.append('무료로만 쓰려는 분 — 사실상 유료예요')
    elif _t['fr'] == 'L': _n.append('많이 쓸 분 — 무료는 맛보기 수준이에요')
    if _t['ko'] != 'Y': _n.append('한국어 화면·한국어 답이 꼭 필요한 분')
    if _cf == '불가': _n.append('무료로 만든 걸 수익 영상·판매에 쓰려는 분(무료 플랜은 상업적 이용 불가)')
    if _t['nat'] == '중국': _n.append('회사 자료·개인정보를 넣어야 하는 일(중국 회사 서비스)')
    # 12/10 챗GPT 검토: 「안 맞을 수 있어요」에 실제 단점(AI만렙 정리 aiguide의 알아 둘 점)을 넣는다
    try:
        from aiguide import G as _AG
    except Exception:
        _AG = {}
    for _b in (_AG.get(_t['s'], {}) or {}).get('bad', []):
        if len(_n) >= 3:
            break
        if _b not in _n:
            _n.append(_b)
    if not _n: _n.append('딱 맞는 AI인지 모르겠다면 아래 「비슷한 AI」와 비교해 보세요')
    # 비교 후보: 같은 첫 할 일의 다른 AI 상위 6개
    _peers = []
    if _tk:
        for _o in rank([x for x in LIVE if _tk[0] in tasks_of(x) and x['s'] != _t['s']])[:6]:
            _peers.append(_o)
    _cmp = ''
    if _peers:
        _cmp = ('<div class="cmpx"><b>⚖️ 다른 AI와 비교:</b> <select id="cmpsel" aria-label="비교할 AI">%s</select> <a id="cmpgo" href="/compare/?a=%s,%s">나란히 보기 →</a></div>'
                % (''.join('<option value="%s">%s</option>' % (o['s'], E(o['n'])) for o in _peers), _t['s'], _peers[0]['s'])
                + '<script>(function(){var s=document.getElementById("cmpsel"),a=document.getElementById("cmpgo");s.onchange=function(){a.href="/compare/?a=%s,"+s.value}})();</script>' % _t['s'])
    _blk = ('<!--FIT-->' + _FIT_CSS + '<h2>🎯 이런 분께 맞아요 / 안 맞아요</h2><div class="fit2"><div class="y"><b>👍 맞아요</b><ul>%s</ul></div><div class="n"><b>🤔 안 맞을 수 있어요</b><ul>%s</ul></div></div>%s<!--/FIT-->'
            % (''.join('<li>%s</li>' % E(x) for x in _y[:4]), ''.join('<li>%s</li>' % E(x) for x in _n[:3]), _cmp))
    _m = re.search(r'<div class="rt" data-s="[^"]*">', _h)
    if _m and _h.find('<h2>⭐ 이용자 별점</h2>') > _m.start():
        _h = _h[:_m.start()] + _blk + _h[_m.start():]
    else:
        _h = _h.replace('<h2>⭐ 이용자 별점</h2>', _blk + '<h2>⭐ 이용자 별점</h2>', 1)
    open(_f, 'w', encoding='utf-8').write(_h); _nfit += 1
print('fit blocks', _nfit)

# ── 첫 화면 「분야별 TOP 3」 ── 12/6: 자동 점수 대신 편집자가 「처음 하나만 고른다면」 기준으로 고름(이유 한 줄)
_GPICK = {
    '글쓰기·대화': [('chatgpt', '뭐든 처음 물어볼 때'), ('claude', '긴 글 읽고 다듬기'), ('wrtn', '한국어 화면, 무료로 편하게')],
    '공부·검색': [('perplexity', '출처 달린 검색'), ('notebooklm', '내 자료만으로 묻고 공부'), ('liner', '논문 · 학술 자료 찾기')],
    '이미지·디자인': [('gemini', '말로 그리고 말로 고치기'), ('miricanvas', '한국어 카드뉴스 · 상세페이지'), ('canva', '템플릿으로 SNS 디자인')],
    '영상': [('capcut', '무료 편집 · 자동 자막'), ('vrew', 'PC로 말하는 영상 자막 · 컷 편집'), ('kling', '글 · 사진으로 짧은 영상')],
    '목소리·음악': [('typecast', '한국어 내레이션'), ('elevenlabs', '여러 나라 말 더빙'), ('suno', '노래 한 곡 통째로')],
    '업무': [('clovanote', '회의 녹음 → 회의록'), ('gamma', '발표 자료 초안'), ('notion-ai', '문서 · 메모 정리')],
    '코딩': [('claude-code', '내 컴퓨터 코드를 직접 고치기'), ('github-copilot', '편집기 안 자동 완성'), ('replit', '설치 없이 앱 만들어 공개')],
    '한국 AI': [('papago', '번역 · 여행 회화'), ('kanana-talk', '카톡 안 약속 · 일정 비서'), ('adot', '통화 요약 · 휴대폰 비서')],
}
_GB = []
for _g in GROUPS:
    _ks = [k for k, v in TASKS.items() if v[1] == _g]
    _pool = {}
    _cnt = 0
    for _t in LIVE:
        _tt = tasks_of(_t)
        if set(_tt) & set(_ks):
            _cnt += 1
            if _tt and _tt[0] in _ks:
                _pool[_t['s']] = _t
    if _g in _GPICK:
        _GB.append('<div class="gt"><a class="gh" href="/tasks/#%s">%s <i>%d</i></a><ol>%s</ol></div>' % (
            E(_g), E(_g), _cnt, ''.join('<li><a href="/tool/%s/">%s</a> <span>%s</span><br><small>%s</small></li>' % (_s2, E(BY[_s2]['n'].split(' (')[0]), E(FREE[BY[_s2]['fr']]), E(_w2)) for _s2, _w2 in _GPICK[_g] if _s2 in BY)))
        continue
    if len(_pool) < 3:
        continue
    _top = rank(list(_pool.values()))[:3]
    _GB.append('<div class="gt"><a class="gh" href="/tasks/#%s">%s <i>%d</i></a><ol>%s</ol></div>' % (
        E(_g), E(_g), _cnt, ''.join('<li><a href="/tool/%s/">%s</a> <span>%s</span></li>' % (t['s'], E(t['n']), E(FREE[t['fr']])) for t in _top)))
_GT = ('<!--GTOP--><section class="gtop"><style>.gtop{max-width:980px;margin:0 auto 18px;padding:0 2px}.gtop h2{font-size:19px;margin:6px 0 8px;color:inherit}.gtop .w{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,160px),1fr));gap:8px}@media(max-width:520px){.gtop .gt{padding:9px 9px}.gtop ol{padding-left:16px}.gtop li{font-size:14px}}'
       '.gtop .gt{border:1px solid #e3e5f0;border-radius:14px;padding:10px 12px;background:#fff;color:#1d1d2b;text-align:left}.gtop .gh{font-weight:800;text-decoration:none;color:#1d1d2b}.gtop .gh i{font-style:normal;color:#5b4cf0;font-size:13px}'
       '.gtop ol{margin:6px 0 0;padding-left:20px}.gtop li{margin:3px 0;font-size:14.5px;line-height:1.35}.gtop li small{font-size:12.5px;color:#666}.gtop li a{color:#1d1d2b;font-weight:600;text-decoration:none}.gtop li span{font-size:12px;color:#888;white-space:nowrap}.gtop p{font-size:12.5px;color:#888;margin:6px 2px 0;text-align:left}</style>'
       '<h2>📊 분야별 편집자 추천 3</h2><div class="w">' + ''.join(_GB) + '</div><p>AI만렙 편집자가 「이 분야에서 처음 하나만 고른다면」 기준으로 고른 3개예요. 돈을 받고 바꾸지 않아요. 고른 이유는 각 AI의 「편집자 의견」에 있어요. <a href="/criteria/">기준 보기</a></p></section><!--/GTOP-->')
_hh = open('index.html', encoding='utf-8').read()
_hh = re.sub(r'<!--GTOP-->.*?<!--/GTOP-->', '', _hh, flags=re.S)
if '<!--/DAILY-->' in _hh:
    _hh = _hh.replace('<!--/DAILY-->', '<!--/DAILY-->' + _GT, 1)
    open('index.html', 'w', encoding='utf-8').write(_hh)
print('group top3', len(_GB))

# ── AI 상세: 이용자 한마디(익명 후기) ──
_RV_CSS = ('<style>.rvw{border:1px solid #e3e5f0;border-radius:14px;padding:12px 14px;margin:8px 0 18px;background:#fff}.rvl{list-style:none;padding:0;margin:0 0 10px}.rvl li{border-bottom:1px solid #f0f1f6;padding:7px 0;font-size:14.5px;line-height:1.55}'
           '.rvl li b{color:#f5a623;letter-spacing:1px;margin-right:4px}.rvl li span{color:#999;font-size:12px;margin-left:4px}.rvl .em{color:#888}.rvf textarea{width:100%;box-sizing:border-box;border:1px solid #ccd;border-radius:10px;padding:8px;font:inherit;font-size:15px;min-height:64px}'
           '.rvf .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:6px}.rvf select{font-size:15px;padding:6px;border-radius:9px;border:1px solid #ccd}.rvf button{border:0;background:#5b4cf0;color:#fff;border-radius:10px;padding:8px 14px;font-weight:700;cursor:pointer}.rvf small{color:#888}</style>')
_RV_JS = ('<script>(function(){var W=document.getElementById("rvw");if(!W)return;var S=W.dataset.s,B="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/reviews/"+S,K="am_rv_"+S,L=W.querySelector(".rvl"),F=W.querySelector(".rvf"),M=W.querySelector(".rvm");'
          'var BAD=["시발","씨발","씨빨","병신","븅신","좆","지랄","개새","새끼","ㅅㅂ","ㅂㅅ","fuck","shit"];'
          'function esc(s){return String(s).replace(/[&<>"\\x27]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","\\x27":"&#39;"}[c]})}'
          'function clean(s){BAD.forEach(function(w){s=s.split(w).join("**")});return s}'
          'function dt(t){if(!t)return"";var d=new Date(t+324e5);return (d.getUTCMonth()+1)+"월 "+d.getUTCDate()+"일"}'
          'function uid(){var u;try{u=localStorage.getItem("tw_uid");if(!u){u="u"+Math.random().toString(36).slice(2,12)+Date.now().toString(36);localStorage.setItem("tw_uid",u)}}catch(e){u="u"+Math.random().toString(36).slice(2,14)}return u}'
          'function load(){fetch(B+".json").then(function(r){return r.json()}).then(function(d){var a=d?Object.keys(d).map(function(k){return d[k]}).filter(function(x){return x&&x.x&&x.s}):[];a.sort(function(p,q){return(q.t||0)-(p.t||0)});'
          'L.innerHTML=a.length?a.slice(0,8).map(function(x){return"<li><b>"+"★★★★★".slice(0,x.s)+"</b>"+esc(clean(x.x))+"<span>"+dt(x.t)+"</span></li>"}).join(""):"<li class=\\"em\\">아직 한마디가 없어요. 써 보셨다면 첫 번째로 남겨 주세요.</li>";'
          'var N=document.querySelector(".rvn");if(N)N.textContent=a.length?" "+a.length+"개":""}).catch(function(){L.innerHTML="<li class=\\"em\\">한마디를 불러오지 못했어요. 잠시 뒤 다시 열어 주세요.</li>"})}'
          'var done=false;try{done=!!localStorage.getItem(K)}catch(e){}if(done){F.style.display="none";M.textContent="한마디를 남겨 주셔서 고마워요!"}'
          'F.onsubmit=function(e){e.preventDefault();var x=F.querySelector("textarea").value.trim(),s=+F.querySelector("select").value;'
          'if(x.length<5||x.length>150){M.textContent="5~150자로 써 주세요.";return}if(/https?:|www\\.|\\d{3,4}-?\\d{4}/.test(x)){M.textContent="링크·전화번호는 쓸 수 없어요.";return}'
          'M.textContent="저장 중…";fetch(B+"/"+uid()+".json",{method:"PUT",body:JSON.stringify({s:s,x:x,t:{".sv":"timestamp"}})}).then(function(r){if(r.ok){try{localStorage.setItem(K,"1")}catch(e){}F.style.display="none";M.textContent="한마디를 남겨 주셔서 고마워요!";load()}else{M.textContent="이미 남기셨거나 저장할 수 없는 글이에요."}}).catch(function(){M.textContent="잠시 뒤 다시 시도해 주세요."})};'
          'load()})();</script>')
_nrv = 0
for _t in LIVE:
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--RVW-->.*?<!--/RVW-->', '', _h, flags=re.S)
    _anc = '<h2>🚀 처음 써 보기 (3분)</h2>' if '<h2>🚀 처음 써 보기 (3분)</h2>' in _h else ('<h2>💰 요금</h2>' if '<h2>💰 요금</h2>' in _h else None)
    if not _anc:
        continue
    _blk = ('<!--RVW-->' + _RV_CSS + '<details class="rvd" style="margin:14px 0"><summary style="cursor:pointer;font-weight:800;font-size:17px">💬 이용자 한마디<span class="rvn small" style="color:#888;font-weight:400"></span></summary>'
            '<div class="rvw" id="rvw" data-s="%s"><ul class="rvl"><li class="em">불러오는 중…</li></ul>'
            '<form class="rvf"><textarea maxlength="150" placeholder="%s 써 보니 어땠나요? 좋았던 점·아쉬운 점을 한 줄로 (5~150자)" aria-label="한마디"></textarea>'
            '<div class="row"><select aria-label="별점"><option value="5">★★★★★</option><option value="4">★★★★</option><option value="3">★★★</option><option value="2">★★</option><option value="1">★</option></select>'
            '<button>남기기</button><small>익명 · 한 번만 · 링크·전화번호 불가</small></div></form><p class="rvm small" style="margin:6px 0 0;color:#5b4cf0"></p>'
            '<p class="small" style="color:#999;margin:4px 0 0">부적절한 글은 <a href="mailto:rnrwndgur124@naver.com?subject=%s">알려 주세요</a>. 확인 후 지워요.</p></div>' % (_t['s'], E(_t['n']), quote('[AI만렙 한마디 신고] ' + _t['s']))
            + '</details>' + _RV_JS + '<!--/RVW-->')
    _h = _h.replace(_anc, _blk + _anc, 1)
    open(_f, 'w', encoding='utf-8').write(_h); _nrv += 1
print('review blocks', _nrv)

# ── /popular/ 인기 AI · 급상승 (AI만렙 조회 수 기준) ──
_KRWHY = {'chatgpt': '처음 하나만 고른다면 여기서 시작하는 사람이 가장 많아요.', 'gemini': '구글 계정만 있으면 바로 쓰고, 안드로이드 폰과 이어져요.', 'claude': '긴 글 읽기 · 문장 다듬기에 강해서 일하는 사람이 많이 써요.',
          'copilot': '윈도우 · 엣지에 들어 있어 따로 설치하지 않고 써요.', 'grok': 'X(옛 트위터) 화제와 최신 이야기를 빨리 다뤄요.', 'perplexity': '답마다 출처 링크가 달리는 검색형 AI예요.',
          'adot': 'SKT의 휴대폰 비서 · 통화 요약으로 많이 써요.', 'notebooklm': '내 자료만으로 묻고 답하는 공부 · 정리용이에요.', 'wrtn': '한국어 화면의 무료 AI라 처음 쓰기 편해요.', 'genspark': '조사해서 보고서 · 슬라이드까지 만들어 주는 에이전트예요.'}
_KRL = sorted(USERS.items(), key=lambda kv: -int(kv[1][0].replace(',', '').split('만')[0]))
_KRPOP = ('<h2>🇰🇷 한국에서 가장 많이 쓰는 AI %d</h2><p>스마트폰 앱 이용자 표본조사(와이즈앱 · 리테일)로 본 한 달 이용자 수예요. AI만렙 조회 수와 달리 「실제로 매달 쓰는 사람」 기준이라, 어떤 AI가 대세인지 볼 때는 이 표가 가장 믿을 만해요. 웹으로만 쓰는 사람은 빠져 있어서 실제 이용자는 이보다 많을 수 있어요.</p>' % len(_KRL)
           + '<div class="tw"><table class="rt2"><tr><th>순위</th><th>AI</th><th>한 달 이용자</th><th>왜 많이 쓰나</th></tr>'
           + ''.join('<tr><td><b>%d</b></td><td><a href="/tool/%s/"><b>%s</b></a></td><td style="white-space:nowrap">%s<br><span class="small" style="color:#888">%s</span></td><td>%s</td></tr>' % (i + 1, k, E(BY[k]['n'].split(' (')[0]) if k in BY else k, E(v[0]), E(v[1]), E(_KRWHY.get(k, ''))) for i, (k, v) in enumerate(_KRL))
           + '</table></div><p class="small" style="color:#777">출처: 와이즈앱 · 리테일 스마트폰 표본조사(월간 사용자 수). 조사 달이 AI마다 조금 다를 수 있어요. 더 자세한 숫자와 기준은 <a href="/stats/">AI 순위 · 통계</a>에 있어요.</p>'
           + '<style>.rt2{width:100%;border-collapse:collapse;font-size:15px;margin:6px 0}.rt2 th,.rt2 td{border-bottom:1px solid #eef0f6;padding:9px 6px;text-align:left;vertical-align:top}.rt2 th{color:#666;font-weight:600;font-size:13px}.tw{overflow-x:auto}</style>')
_pb = (CSS + PCSS + '<style>.pop{list-style:none;padding:0;counter-reset:p}.pop li{display:flex;align-items:center;gap:10px;border-bottom:1px solid #eef0f6;padding:9px 2px}.pop li i{font-style:normal;font-weight:900;color:#5b4cf0;width:28px;text-align:right}'
       '.pop .ic{width:30px;height:30px;border-radius:9px;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;flex:none}.pop a{font-weight:700;text-decoration:none;color:inherit}.pop small{margin-left:auto;color:#888;white-space:nowrap}.pop .up{color:#e5484d;font-weight:700}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">🔥 인기 AI</span><h1>인기 AI 순위 — 한국에서 가장 많이 쓰는 AI와 이번 주 많이 본 AI</h1>' + '%%DATES%%'
       + '<p>AI만렙에서 최근 7일 동안 <b>많이 본 AI</b>와, 최근 이틀 사이 <b>갑자기 많이 보기 시작한 AI</b>예요. 누가 봤는지는 저장하지 않고 날짜별 조회 수만 세요. 광고로 순서를 바꾸지 않아요.</p>'
       + _KRPOP
       + '<h2>🔥 이번 주 AI만렙에서 많이 본 AI</h2><ol class="pop" id="pw"><li>불러오는 중…</li></ol>'
       + '<h2>📈 급상승 AI</h2><ol class="pop" id="pu"><li>불러오는 중…</li></ol>'
       + '<p class="small" style="color:#777">조회 수가 아직 적을 때는 순위가 크게 흔들릴 수 있어요. 별점 순위는 <a href="/rated/">이용자 별점 순위</a>, 투표 순위는 <a href="/rank/">한국인이 뽑은 AI 순위</a>에서 볼 수 있어요.</p>'
       + '<script>(function(){var B="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/views/",n=Math.floor((Date.now()+324e5)/864e5),ds=[];for(var i=0;i<7;i++)ds.push(new Date((n-i)*864e5).toISOString().slice(0,10));'
       + 'Promise.all([fetch("/assets/ai-index.json").then(function(r){return r.json()})].concat(ds.map(function(d){return fetch(B+d+".json").then(function(r){return r.ok?r.json():null}).catch(function(){return null})}))).then(function(R){var I=R[0],D=R.slice(1),wk={},rec={},old={};'
       + 'D.forEach(function(m,i){if(!m)return;Object.keys(m).forEach(function(s){if(!I[s]||typeof m[s]!=="number")return;wk[s]=(wk[s]||0)+m[s];if(i<2)rec[s]=(rec[s]||0)+m[s];else old[s]=(old[s]||0)+m[s]})});'
       + 'function row(s,i,note){var t=I[s];return"<li><i>"+(i+1)+"</i><span class=\\"ic\\" style=\\"background:"+t[6]+"\\">"+t[0].charAt(0)+"</span><a href=\\"/tool/"+s+"/\\">"+t[0].replace(/</g,"&lt;")+"</a><small>"+note+"</small></li>"}'
       + 'var w=Object.keys(wk).sort(function(a,b){return wk[b]-wk[a]}).slice(0,20);document.getElementById("pw").innerHTML=w.length?w.map(function(s,i){return row(s,i,"조회 "+wk[s])}).join(""):"<li>아직 조회 기록이 쌓이는 중이에요. 내일 다시 와 보세요.</li>";'
       + 'var u=Object.keys(rec).filter(function(s){return rec[s]>=2}).map(function(s){var base=(old[s]||0)/5*2;return[s,rec[s]-base]}).filter(function(x){return x[1]>0}).sort(function(a,b){return b[1]-a[1]}).slice(0,10);'
       + 'document.getElementById("pu").innerHTML=u.length?u.map(function(x,i){return row(x[0],i,"<span class=\\"up\\">▲ 최근 2일 "+rec[x[0]]+"</span>")}).join(""):"<li>아직 급상승 AI가 없어요.</li>"})})();</script>'
       + GCSS)
page('/popular/', '인기 AI 순위 2026 - 한국에서 가장 많이 쓰는 AI · 이번 주 많이 본 AI | AI만렙',
     'AI만렙 이용자가 최근 7일 동안 많이 본 AI와 급상승 AI. 날짜별 조회 수만 세며 광고로 순서를 바꾸지 않아요.',
     '인기 AI', _pb, [('순위는 어떻게 정해요?', 'AI만렙에서 각 AI 상세 페이지를 본 횟수를 날짜별로 세서 최근 7일을 합쳐요. 같은 사람이 같은 페이지를 여러 번 열어도 한 번 방문(세션)에 한 번만 세요.')], '인기 AI 순위')
_addsm('/popular/')
print('popular page ok')

# ── /flow/ AI 조합 레시피: 여러 AI를 순서대로 이어 결과물 하나 끝내기 ──
exec(open('tools/flows_data.py', encoding='utf-8').read())
_LIVES = {t['s']: t for t in LIVE}
_HOWT = {}
for _k in set(k for f in FLOWS for k in f['how']):
    try:
        _m = re.search(r'<h1[^>]*>(.*?)</h1>', open('how/%s/index.html' % _k, encoding='utf-8').read(), re.S)
        _HOWT[_k] = re.sub(r'<[^>]+>', '', _m.group(1)).strip() if _m else _k
    except Exception:
        pass
_FL_CSS = ('<style>.flw{list-style:none;padding:0;margin:10px 0 18px;counter-reset:f}.flw>li{position:relative;border:1px solid #e3e5f0;border-radius:16px;padding:14px 14px 12px 56px;margin:0 0 12px;background:#fff}'
           '.flw>li:before{counter-increment:f;content:counter(f);position:absolute;left:14px;top:14px;width:30px;height:30px;border-radius:50%;background:#5b4cf0;color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center}'
           '.flw>li:not(:last-child):after{content:"";position:absolute;left:28px;top:48px;bottom:-14px;border-left:2px dashed #d6d2fb}'
           '.flw h3{margin:2px 0 4px;font-size:18px}.flw p{margin:4px 0 8px;line-height:1.6}.ftl{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.ftl a{display:inline-flex;align-items:center;gap:6px;border:1px solid #e1e3ee;border-radius:12px;padding:5px 10px 5px 5px;text-decoration:none;color:#1d1d2b;font-weight:700;font-size:14.5px;background:#fafaff}'
           '.ftl a:first-child{border-color:#5b4cf0}.ftl i{width:24px;height:24px;border-radius:7px;color:#fff;font-style:normal;font-size:12.5px;display:flex;align-items:center;justify-content:center}.ftl small{font-weight:400;color:#2a8a4a;font-size:12px}'
           '.fq{background:#f6f5ff;border-radius:12px;padding:10px 12px;margin-top:6px}.fq pre{white-space:pre-wrap;word-break:keep-all;margin:4px 0 6px;font:inherit;font-size:14.5px;line-height:1.55}.fq button{border:0;background:#5b4cf0;color:#fff;border-radius:9px;padding:6px 12px;font-weight:700;cursor:pointer}.fq .fvs{display:inline-block;margin-left:4px;font-size:14px;font-weight:700;text-decoration:none;border:1px solid #5b4cf0;border-radius:9px;padding:5px 10px}'
           '.fsum{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 4px}.fsum span{border-radius:99px;padding:5px 11px;font-size:13.5px;background:#eef0ff;color:#3b2fd0;font-weight:700}.fsum .g{background:#e8f7ee;color:#1e7a44}'
           '.fgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px;margin:8px 0 18px}.fgrid a{display:block;border:1px solid #e3e5f0;border-radius:14px;padding:12px 14px;text-decoration:none;color:inherit;background:#fff}'
           '.fgrid a:hover{border-color:#5b4cf0}.fgrid b{display:block;font-size:16.5px;margin:2px 0}.fgrid small{color:#666;font-size:13.5px;line-height:1.5;display:block}.fgrid em{font-style:normal;color:#5b4cf0;font-size:12.5px;font-weight:700}</style>')
_FL_JS = ('<script>document.querySelectorAll(".fq button").forEach(function(b){b.onclick=function(){var t=b.parentNode.querySelector("pre").innerText;'
          '(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓";setTimeout(function(){b.textContent="요청문 복사"},1500)},function(){var r=document.createRange();r.selectNodeContents(b.parentNode.querySelector("pre"));var s=getSelection();s.removeAllRanges();s.addRange(r)})}})</script>')
FREEL = {'Y': '무료', 'L': '무료 맛보기', 'N': '유료'}


def _fchip(s):
    t = _LIVES[s]
    return '<a href="/tool/%s/"><i style="background:%s">%s</i>%s<small>%s%s</small></a>' % (s, color(s), E(t['n'][:1]), E(t['n'].split(' (')[0].split(' — ')[0]), FREEL[t['fr']], ' · 한국어' if t['ko'] == 'Y' else '')


_nfl = 0
_FLBY = {}
for _f in FLOWS:
    _st = [(a, [s for s in b if s in _LIVES], c, d) for a, b, c, d in _f['steps']]
    _st = [x for x in _st if x[1]]
    _f['_st'] = _st
    _allfree = all(any(_LIVES[s]['fr'] in ('Y', 'L') for s in b) for _, b, _, _ in _st)
    _f['_free'] = _allfree
    for _, b, _, _ in _st:
        for s in b:
            _FLBY.setdefault(s, []).append(_f)
for _f in FLOWS:
    _st = _f['_st']
    _ss = []
    for a, b, c, d in _st:
        _ss.append('<li><h3>%s</h3><p>%s</p><div class="ftl">%s</div>%s</li>' % (E(a), E(c), ''.join(_fchip(s) for s in b),
                   ('<div class="fq"><small style="color:#666">📋 이 단계에 쓰는 요청문 — [ ] 칸만 바꾸세요</small><pre>%s</pre><button type="button">요청문 복사</button> <a class="fvs" href="/vs/?q=%s">⚔️ AI 여러 개에 물어보기</a></div>' % (E(d), quote(d[:2900]))) if d else ''))
    _others = [g for g in FLOWS if g['s'] != _f['s']]
    _body = (CSS + PCSS + _FL_CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧩 AI 조합 레시피</span>'
             + '<h1>%s %s — AI %d단계 조합</h1>' % (_f['e'], E(_f['n']), len(_st)) + '%%DATES%%'
             + '<p><b>%s</b></p><p class="small" style="color:#555">이런 분께: %s</p>' % (E(_f['goal']), E(_f['who']))
             + '<div class="fsum"><span>%d단계</span><span>AI %d개 중 골라 쓰기</span>%s</div>' % (len(_st), len(set(s for _, b, _, _ in _st for s in b)), '<span class="g">💚 모든 단계 무료로 시작 가능</span>' if _f['_free'] else '<span>일부 단계는 유료 AI</span>')
             + '<p class="small" style="color:#777">단계마다 맨 앞(테두리 있는) AI가 기본 추천이고, 옆의 AI로 바꿔도 돼요. AI 이름을 누르면 무료 범위·요금·쓰는 법을 볼 수 있어요.</p>'
             + '<h2>따라 하기</h2><ol class="flw">' + ''.join(_ss) + '</ol>'
             + '<h2>⚠️ 알아 둘 점</h2><ul>' + ''.join('<li>%s</li>' % E(x) for x in _f['tips'])
             + '<li>수익 영상·판매에 쓸 수 있는지는 <a href="/commercial/">AI별 상업적 이용 정리</a>에서 확인하세요.</li></ul>'
             + '<h2>더 자세히</h2><div class="ftl">' + ''.join('<a href="/task/%s/"><i style="background:#5b4cf0">✓</i>%s</a>' % (k, E(TASKS[k][0])) for k in _f['tasks'] if k in TASKS)
             + ''.join('<a href="/how/%s/"><i style="background:#1e9e6a">↗</i>%s</a>' % (k, E(_HOWT[k])) for k in _f['how'] if k in _HOWT) + '</div>'
             + '<h2>다른 AI 조합 레시피</h2><div class="fgrid">' + ''.join('<a href="/flow/%s/"><em>%d단계</em><b>%s %s</b><small>%s</small></a>' % (g['s'], len(g['_st']), g['e'], E(g['n']), E(g['goal'])) for g in _others[:6]) + '</div>'
             + '<p><a href="/flow/">AI 조합 레시피 전체 보기 →</a></p>' + _FL_JS + GCSS)
    _tl = 'AI로 %s - %s 단계별 AI 조합과 복사용 요청문 | AI만렙' % (_f['n'], ' → '.join(a for a, _, _, _ in _st))
    page('/flow/%s/' % _f['s'], _tl if len(_tl) < 90 else 'AI로 %s - 단계별 AI 조합과 복사용 요청문 | AI만렙' % _f['n'],
         '%s 어떤 AI를 어떤 순서로 쓰는지 %d단계로 정리했어요. 단계마다 무료로 쓸 수 있는 AI와 복사해서 쓰는 요청문, 알아 둘 점까지.' % (_f['goal'], len(_st)),
         _f['n'], _body,
         [('AI 하나로 다 할 수는 없어요?', '챗GPT 같은 AI 하나로도 글·그림은 되지만, 목소리·영상 편집·디자인처럼 잘하는 AI가 따로 있는 일은 나눠 쓰는 편이 결과가 좋아요. 단계마다 맨 앞 AI가 기본 추천이에요.'),
          ('전부 무료로 할 수 있어요?', '모든 단계를 무료로 시작할 수 있어요.' if _f['_free'] else '일부 단계는 유료 AI가 더 잘해요. 단계마다 무료로 시작할 수 있는 AI에 「무료」 표시를 달았어요.')],
         'AI로 %s' % _f['n'])
    _fp = 'flow/%s/index.html' % _f['s']
    _put_ld(_fp, [{'@context': 'https://schema.org', '@type': 'HowTo', 'name': 'AI로 ' + _f['n'], 'description': _f['goal'], 'inLanguage': 'ko',
                   'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': a, 'text': c} for i, (a, _, c, _) in enumerate(_st)]},
                  _crumb([('홈', '/'), ('AI 조합 레시피', '/flow/'), (_f['n'], '/flow/%s/' % _f['s'])])])
    _addsm('/flow/%s/' % _f['s'])
    _nfl += 1
_fhb = (CSS + PCSS + _FL_CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🧩 AI 조합 레시피</span><h1>AI 조합 레시피 %d가지 — 여러 AI를 순서대로 이어 일 하나 끝내기</h1>' % len(FLOWS) + '%%DATES%%'
        + '<p>쇼츠 한 편, 상세페이지, 회의 보고서처럼 <b>AI 하나로는 끝나지 않는 일</b>을 어떤 AI로 어떤 순서로 하면 되는지 정리했어요. 단계마다 무료로 쓸 수 있는 AI와 복사해서 쓰는 요청문이 있어요.</p>'
        + '<div class="fgrid">' + ''.join('<a href="/flow/%s/"><em>%d단계%s</em><b>%s %s</b><small>%s</small></a>' % (g['s'], len(g['_st']), ' · 💚 무료로 시작' if g['_free'] else '', g['e'], E(g['n']), E(g['goal'])) for g in FLOWS) + '</div>'
        + '<p class="small" style="color:#777">AI 하나만 찾는다면 <a href="/tasks/">할 일로 AI 찾기</a>, 한 가지 일을 자세히 따라 하려면 <a href="/how/">AI 활용법</a>을 보세요.</p>' + GCSS)
page('/flow/', 'AI 조합 레시피 %d가지 - 쇼츠·상세페이지·회의 보고서를 AI 여러 개로 끝내는 순서 | AI만렙' % len(FLOWS),
     '유튜브 쇼츠, 스마트스토어 상세페이지, 회의 녹음 보고서, 발표 자료, 가게 홍보 영상, 논문 자료 조사, 앱 시제품까지. 어떤 AI를 어떤 순서로 쓰는지 단계별로 정리했어요.',
     'AI 조합 레시피', _fhb, [('AI 조합 레시피가 뭐예요?', '결과물 하나를 끝내는 데 필요한 AI를 순서대로 묶은 안내예요. 예를 들어 쇼츠는 대본 AI → 목소리 AI → 영상 AI → 편집 앱 순서로 써요.')], 'AI 조합 레시피')
_put_ld('flow/index.html', [{'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'AI 조합 레시피', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': 'https://aimanleb.com/flow/%s/' % g['s'], 'name': 'AI로 ' + g['n']} for i, g in enumerate(FLOWS)]},
                            _crumb([('홈', '/'), ('AI 조합 레시피', '/flow/')])])
_addsm('/flow/')
# AI 상세·할 일 페이지에 「이 AI가 들어간 조합」 연결
_nfx = 0
for _s, _fl in _FLBY.items():
    _fp = 'tool/%s/index.html' % _s
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--FLW-->.*?<!--/FLW-->', '', _h, flags=re.S)
    _anc = '<!--BDG-->' if '<!--BDG-->' in _h else ('<h2>자주 묻는 질문</h2>' if '<h2>자주 묻는 질문</h2>' in _h else None)
    if not _anc:
        continue
    _u = []
    for g in _fl:
        if g not in _u:
            _u.append(g)
    _blk = ('<!--FLW--><h2>🧩 이 AI가 들어간 조합 레시피</h2><ul>' + ''.join('<li><a href="/flow/%s/">%s AI로 %s</a> <span class="small" style="color:#888">— %s</span></li>' % (g['s'], g['e'], E(g['n']), E(' → '.join(a for a, _, _, _ in g['_st']))) for g in _u[:4]) + '</ul><!--/FLW-->')
    _h = _h.replace(_anc, _blk + _anc, 1)
    open(_fp, 'w', encoding='utf-8').write(_h); _nfx += 1
_ntk = 0
for _k in TASKS:
    _fl = [g for g in FLOWS if _k in g['tasks']]
    if not _fl:
        continue
    _fp = 'task/%s/index.html' % _k
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--FLW-->.*?<!--/FLW-->', '', _h, flags=re.S)
    _anc = '<h2>자주 묻는 질문</h2>' if '<h2>자주 묻는 질문</h2>' in _h else None
    if not _anc:
        continue
    _blk = ('<!--FLW--><h2>🧩 이 일이 들어간 AI 조합 레시피</h2><ul>' + ''.join('<li><a href="/flow/%s/">%s AI로 %s</a> <span class="small" style="color:#888;white-space:nowrap">— %d단계</span></li>' % (g['s'], g['e'], E(g['n']), len(g['_st'])) for g in _fl[:4]) + '</ul><!--/FLW-->')
    _h = _h.replace(_anc, _blk + _anc, 1)
    open(_fp, 'w', encoding='utf-8').write(_h); _ntk += 1
print('flows', _nfl, 'tool links', _nfx, 'task links', _ntk)

# ── /ai-jobs/ AI와 일자리: 한국은행·한국고용정보원 자료 정리 ──
_JR = [('doctor', '의사·의료진'), ('accountant', '회계·세무 담당'), ('lawyer', '변호사·법무 담당'), ('translator', '번역가·통역사'), ('cs', '고객 상담원'),
       ('office', '직장인(사무직)'), ('secretary', '비서·사무 보조'), ('marketer', '마케터'), ('designer', '디자이너'), ('developer', '개발자'), ('journalist', '기자·에디터'), ('civil', '공무원·공공기관')]
_JR = [(k, n) for k, n in _JR if any(r[0] == k for r in ROLES)]
_jb = (CSS + PCSS + '<style>.jk{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px;margin:10px 0 16px}.jk div{border:1px solid #e3e5f0;border-radius:14px;padding:10px 12px;background:#fff}'
       '.jk b{display:block;font-size:24px;color:#5b4cf0;font-weight:900}.jk span{font-size:14px;line-height:1.45;display:block}.jk small{color:#888;font-size:12px}.src{font-size:13px;color:#777}'
       '.jr{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 16px}.jr a{border:1px solid #dcd8fb;border-radius:99px;padding:6px 12px;text-decoration:none;font-weight:700;font-size:14.5px;background:#f7f6ff;white-space:nowrap}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">💼 AI와 일자리</span><h1>AI가 대체할 직업? 한국은행·한국고용정보원 자료로 본 AI와 일자리</h1>' + '%%DATES%%'
       + '<p>「AI 때문에 내 일자리가 없어질까?」를 공식 기관 자료로만 정리했어요. 결론부터: <b>AI에 많이 노출된 직업은 사무·전문직</b>이지만, <b>노출됐다고 곧 사라지는 건 아니고</b>, 지금까지의 고용 둔화는 AI보다 <b>청년 인구 감소</b> 영향이 컸다는 분석이에요.</p>'
       + '<div class="jk"><div><b>341만 개</b><span>AI 노출지수 상위 20% 일자리 (전체의 약 12%)</span><small>한국은행, 2023.11</small></div>'
       + '<div><b>51%</b><span>AI에 많이 노출된 근로자 비중 — 그중 24%는 혜택, 27%는 대체·소득 감소 위험</span><small>한국은행·IMF, 2025.2</small></div>'
       + '<div><b>28.6%</b><span>AI를 도입한 사업체 비율 (2,297곳 조사)</span><small>한국고용정보원, 2026.8</small></div>'
       + '<div><b>약 30%</b><span>생성형 AI 노출도가 0인 직업에서 일하는 취업자</span><small>한국고용정보원, 2026.8</small></div></div>'
       + '<h2>1. AI에 많이 노출된 직업은 「고학력·고소득」 쪽</h2>'
       + '<p>한국은행은 직업별 업무 설명과 AI 관련 특허 내용이 얼마나 겹치는지로 「AI 노출지수」를 계산했어요. 지수 상위 20%에 드는 일자리가 약 341만 개였고, 의사·회계사·자산운용가·변호사처럼 데이터를 분석하고 판단하는 고학력·고소득 직업과 화학공학 기술자, 철도 기관사, 발전장치 조작원 등이 높게 나왔어요. 산업용 로봇이 주로 반복·육체 노동을 바꿨던 것과 다른 점이에요.</p>'
       + '<p class="src">출처: 한국은행 「BOK 이슈노트: AI와 노동시장 변화」(2023.11.16) · <a href="https://news.mtn.co.kr/news-detail/2023111610065219972" rel="nofollow noopener" target="_blank">머니투데이방송 보도</a></p>'
       + '<h2>2. 노출 = 대체가 아니에요: 「보완도」</h2>'
       + '<p>한국은행이 IMF와 함께 낸 후속 연구는 직업의 사회적·물리적 성격(사람을 직접 대하거나 책임이 큰 일 등)이 AI 대체를 얼마나 막아 주는지(보완도)를 함께 봤어요. 근로자의 약 51%가 AI에 많이 노출돼 있는데, 그중 <b>24%</b>는 노출도 높고 보완도도 높아 AI로 <b>생산성 혜택</b>을 볼 그룹, <b>27%</b>는 노출도는 높고 보완도는 낮아 <b>대체되거나 소득이 줄 위험</b>이 큰 그룹으로 나뉘었어요. 의사·금융 전문가·대학 교수 등은 혜택 쪽으로 분류됐어요.</p>'
       + '<p class="src">출처: 한국은행 「BOK 이슈노트: AI와 한국경제」(2025.2.10) · <a href="https://economist.co.kr/article/view/ecn202502100043" rel="nofollow noopener" target="_blank">이코노미스트 보도</a></p>'
       + '<h2>3. 실제 고용은 어땠나: 「AI보다 청년 인구 감소」</h2>'
       + '<p>한국고용정보원은 고용보험 자료로 2023년 이후를 분석했는데, AI 노출 수준과 관계없이 모든 직종에서 신규 취득자가 줄었고, 가장 큰 원인은 청년 인구 감소 등 노동 공급 쪽이었다고 봤어요. AI를 도입한 사업체는 28.6%였고, 도입 기업은 사람을 줄이기보다 반복 업무를 줄이고 생산성을 높이는 데 주로 쓴다고 답했어요. 다만 고객 안내·상담 직종처럼 생성형 AI가 빠르게 들어오는 곳과 청년층의 「입문 일자리」 변화는 계속 지켜봐야 한다고 했어요.</p>'
       + '<p class="src">출처: 한국고용정보원 「고용이슈」 2026년 여름호(2026.8.31) · <a href="https://www.moel.go.kr/news/enews/report/enewsView.do?news_seq=19850" rel="nofollow noopener" target="_blank">고용노동부 보도자료</a></p>'
       + '<h2>4. 앞으로 10년: 반복·규칙 업무는 줄고, 돌봄·의료는 늘고</h2>'
       + '<p>한국고용정보원의 「2025~2035 정성적 일자리 전망」은 일자리 감소 요인으로 자동화와 AI를 가장 많이 꼽았어요. 반복·규칙적인 업무와 창작·디자인 일부, 현장 접객은 줄고, 고령화로 의료·돌봄 쪽은 늘어날 것으로 봤어요.</p>'
       + '<p class="src">출처: 한국고용정보원 「2025~2035 정성적 일자리 전망」(2026.5) · <a href="https://eiec.kdi.re.kr/policy/materialView.do?num=281217" rel="nofollow noopener" target="_blank">KDI 경제정보센터 요약</a></p>'
       + '<h2>그래서 지금 할 일</h2><ul><li><b>내 일에서 AI가 잘하는 부분(초안·요약·정리)을 먼저 AI에게 맡기고</b>, 판단·책임·사람을 대하는 부분에 시간을 쓰는 쪽이 보완도를 높이는 방법이에요.</li>'
       + '<li>내 직업에 맞는 AI부터 써 보세요. 아래 직업을 누르면 그 일에 쓰는 AI와 주의할 점이 나와요.</li>'
       + '<li>지금 내가 AI를 얼마나 쓰는지 궁금하면 <a href="/level/">내 AI 레벨 진단(1분)</a>, 일 하나를 AI로 끝내는 순서는 <a href="/flow/">AI 조합 레시피</a>를 보세요.</li></ul>'
       + '<div class="jr">' + ''.join('<a href="/for/%s/">%s</a>' % (k, E(n)) for k, n in _JR) + '<a href="/for/">직업 %d개 전체 →</a></div>' % len(ROLES)
       + '<p class="small" style="color:#777">※ 이 글은 공식 기관 자료의 요약이에요. 「대체 가능성」 같은 숫자는 연구 방법에 따른 추정이라 실제 해고·실업 숫자가 아니에요. 자세한 내용은 각 출처 원문을 확인하세요.</p>' + GCSS)
page('/ai-jobs/', 'AI가 대체할 직업 · AI와 일자리 2026 - 한국은행·한국고용정보원 자료 정리 | AI만렙',
     'AI 노출지수 상위 일자리 341만 개(한국은행), 노출 근로자 51% 중 24%는 혜택·27%는 대체 위험(한국은행·IMF), 고용 둔화는 청년 인구 감소 영향(한국고용정보원 2026). 공식 자료만 정리.',
     'AI와 일자리', _jb, [('AI가 대체할 직업은 뭐예요?', '한국은행 분석에서는 의사·회계사·자산운용가·변호사 같은 고학력·고소득 직업과 화학공학 기술자·기관사 등이 AI 노출지수가 높았어요. 다만 노출이 곧 대체는 아니고, 사람을 직접 대하거나 책임이 큰 직업은 AI로 오히려 생산성 혜택을 볼 가능성이 크다는 후속 연구가 있어요.'),
                       ('요즘 취업이 어려운 게 AI 때문이에요?', '한국고용정보원(2026년 여름)은 2023년 이후 고용보험 신규 취득자 감소의 결정적 원인을 청년 인구 감소 등 노동 공급 요인으로 봤어요. 다만 상담·고객 안내처럼 AI가 빠르게 들어오는 직종과 청년 입문 일자리는 계속 지켜봐야 한다고 했어요.')],
     'AI가 대체할 직업 · AI와 일자리')
_put_ld('ai-jobs/index.html', [_crumb([('홈', '/'), ('직업별 AI', '/for/'), ('AI와 일자리', '/ai-jobs/')])])
_addsm('/ai-jobs/')
_fh = open('for/index.html', encoding='utf-8').read()
_fh = re.sub(r'<!--AIJ-->.*?<!--/AIJ-->', '', _fh, flags=re.S)
_m = re.search(r'<h2', _fh)
if _m:
    _fh = _fh[:_m.start()] + '<!--AIJ--><div class="box" style="margin:8px 0 14px">💼 <a href="/ai-jobs/"><b>AI가 대체할 직업? 한국은행·고용정보원 자료로 본 AI와 일자리</b></a></div><!--/AIJ-->' + _fh[_m.start():]
    open('for/index.html', 'w', encoding='utf-8').write(_fh)
print('ai-jobs ok', len(_JR))
_nrj = 0
for _r in ROLES:
    _fp = 'for/%s/index.html' % _r[0]
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--AIJ-->.*?<!--/AIJ-->', '', _h, flags=re.S)
    if '<h2>자주 묻는 질문</h2>' not in _h:
        continue
    _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--AIJ--><p class="small" style="margin:14px 0">💼 AI가 이 직업을 대신할까? → <a href="/ai-jobs/">한국은행·한국고용정보원 자료로 본 AI와 일자리</a></p><!--/AIJ--><h2>자주 묻는 질문</h2>', 1)
    open(_fp, 'w', encoding='utf-8').write(_h); _nrj += 1
print('role ai-jobs links', _nrj)

# ── /ai-ranking/ AI 성능 순위: Arena(옛 LMArena) 텍스트 순위 스냅숏 (날짜·출처 명시) ──
_AR_DATE = '2026-12-04'
_AR = [(1, 'Gemini 4 Carbon', '구글', 1539, 'gemini'), (2, 'Gemini 4 Argon', '구글', 1528, 'gemini'), (3, 'Gemini 4 Neon', '구글', 1523, 'gemini'),
       (4, 'Claude Opus 5.5', '앤트로픽', 1514, 'claude'), (5, 'Claude Fable 5.1', '앤트로픽', 1512, 'claude'), (6, 'Claude Opus 5', '앤트로픽', 1506, 'claude'),
       (7, 'Muse Wonder', '메타', 1504, 'meta-ai'), (8, 'Gemini 4 Hydrogen', '구글', 1502, 'gemini'), (9, 'Claude Opus 4.6', '앤트로픽', 1502, 'claude'), (10, 'Gemini 3.8 Flash', '구글', 1501, 'gemini')]
_arc = {}
for _r in _AR:
    _arc[_r[2]] = _arc.get(_r[2], 0) + 1
_arb = (CSS + PCSS + '<style>.arl{list-style:none;padding:0;margin:8px 0 6px}.arl li{display:flex;align-items:center;gap:10px;border-bottom:1px solid #eef0f6;padding:10px 2px}.arl i{font-style:normal;font-weight:900;color:#5b4cf0;width:24px;text-align:right;flex:none}'
        '.arl .m{flex:1;min-width:0}.arl .m b{display:block;font-size:16px}.arl .m small{color:#777;font-size:13px}.arl .sc{font-weight:800;font-variant-numeric:tabular-nums;flex:none}.arl a{flex:none;font-size:13.5px;border:1px solid #dcd8fb;border-radius:99px;padding:4px 10px;text-decoration:none;white-space:nowrap}.arc{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0 14px}'
        '.arc span{border-radius:99px;background:#eef0ff;color:#3b2fd0;font-weight:700;padding:5px 12px;font-size:14px}</style>'
        '<span class="meta" style="color:var(--brand);font-weight:700">🏅 AI 성능 순위</span><h1>AI 성능 순위 TOP 10 — 사람들이 블라인드로 고른 AI 모델 (2026년 12월)</h1>' + '%%DATES%%'
        + '<p>같은 질문에 이름을 가린 AI 두 개가 답하고, 사람들이 더 나은 답에 투표해 점수를 매기는 <b>Arena(옛 LMArena) 텍스트 순위</b>예요. 가장 많이 인용되는 AI 순위 중 하나예요. 아래는 <b>%s 기준</b> 상위 10개예요.</p>' % _AR_DATE
        + '<div class="arc">' + ''.join('<span>%s %d개</span>' % (E(k), v) for k, v in sorted(_arc.items(), key=lambda x: -x[1])) + '</div>'
        + '<ol class="arl">' + ''.join('<li><i>%d</i><span class="m"><b>%s</b><small>%s</small></span><span class="sc">%d</span><a href="/tool/%s/">%s</a></li>' % (n, E(m), E(c), sc, sl, E(BY[sl]['n'])) for n, m, c, sc, sl in _AR) + '</ol>'
        + '<p class="small" style="color:#777">점수가 1~2점 차이면 사실상 비슷한 수준이에요. 같은 모델도 「생각을 더 오래 하는 설정」에 따라 점수가 다르게 매겨져요. 출처: <a href="https://pydantic.dev/models/benchmarks/lmarena/" rel="nofollow noopener" target="_blank">Pydantic AI 모델 레지스트리의 Arena 텍스트 집계(12월 4일 갱신)</a>, <a href="https://metatext.io/benchmarks/lmarena-elo" rel="nofollow noopener" target="_blank">Metatext 집계</a> — 두 곳의 상위 순위가 같은 것을 확인했어요. 원본: <a href="https://arena.ai/leaderboard" rel="nofollow noopener" target="_blank">Arena 순위표(arena.ai)</a>.</p>'
        + '<h2>이 순위, 이렇게 보세요</h2><ul><li><b>모델 이름 ≠ 앱 이름</b>: 「Gemini 4 Carbon」은 제미나이 앱 안에서 쓰는 모델 중 하나예요. 무료 요금제에서 쓰는 모델은 이보다 가벼운 것일 수 있어요.</li>'
        + '<li><b>대화·글쓰기 만족도 순위</b>예요. 코딩·여러 단계 일 처리(에이전트) 순위는 따로 매겨지고 순서가 달라요.</li>'
        + '<li><b>한국어만의 순위는 아니에요.</b> 한국어로 쓸 땐 같은 질문을 2~3개 AI에 넣어 직접 비교해 보세요 → <a href="/vs/">AI 삼자대면</a></li>'
        + '<li>점수가 높아도 <b>요금·무료 범위·개인정보</b>가 나에게 맞는지는 따로 봐야 해요 → <a href="/calc/">AI 구독료 계산기</a> · <a href="/free/">무료 AI</a></li></ul>'
        + '<h2>다른 순위도 보기</h2><ul><li><a href="/rank/">한국인이 뽑은 AI 순위</a> — AI만렙 이용자 투표</li><li><a href="/popular/">이번 주 인기 AI</a> — AI만렙에서 많이 본 AI</li><li><a href="/rated/">이용자 별점 순위</a></li><li><a href="/models/">AI 모델 API 가격표</a> — 개발자용 요금 비교</li></ul>'
        + GCSS)
page('/ai-ranking/', 'AI 성능 순위 TOP 10 (2026년 12월) - Arena 블라인드 투표로 본 제미나이·클로드·메타 모델 순위 | AI만렙',
     'AI 성능 순위 2026년 12월 4일 기준: 1위 Gemini 4 Carbon, 4위 Claude Opus 5.5, 7위 Muse Wonder. 사람들이 이름을 가린 두 AI의 답을 비교 투표한 Arena(옛 LMArena) 텍스트 순위 상위 10개와 보는 법.',
     'AI 성능 순위', _arb, [('AI 성능 1위는 뭐예요?', '%s 기준 Arena 텍스트 순위 1위는 구글의 Gemini 4 Carbon(점수 1539)이에요. 상위 10개 중 구글 모델 5개, 앤트로픽(클로드) 모델 4개, 메타 모델 1개예요.' % _AR_DATE),
                          ('이 순위는 어떻게 매겨요?', '같은 질문에 이름을 가린 AI 두 개가 답하고, 사람들이 더 나은 쪽에 투표한 결과를 체스 점수처럼 계산해요. 그래서 대화·글쓰기에서 사람들이 느끼는 만족도에 가까워요.')],
     'AI 성능 순위 TOP 10')
_put_ld('ai-ranking/index.html', [{'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'AI 성능 순위 TOP 10 (%s 기준)' % _AR_DATE,
                                   'itemListElement': [{'@type': 'ListItem', 'position': n, 'name': m} for n, m, c, sc, sl in _AR]}, _crumb([('홈', '/'), ('AI 성능 순위', '/ai-ranking/')])])
_addsm('/ai-ranking/')
print('ai-ranking ok')

# ── AI 상세: 별점 분포 막대 (읽기만) ──
_RTD = ('<!--RTD--><div class="rtd" aria-label="별점 분포"></div><style>.rtd{margin:8px 0 2px;max-width:320px}.rtd div{display:flex;align-items:center;gap:6px;font-size:12.5px;color:#666;margin:2px 0}'
        '.rtd i{font-style:normal;width:22px;text-align:right}.rtd span{flex:1;height:8px;background:#f1ece0;border-radius:99px;overflow:hidden}.rtd span b{display:block;height:100%;background:#f5a623;border-radius:99px}.rtd em{font-style:normal;width:28px}</style>'
        '<script>(function(){var R=document.querySelector(".rt"),D=document.querySelector(".rtd");if(!R||!D)return;'
        'fetch("https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/rate/"+R.dataset.s+".json").then(function(r){return r.json()}).then(function(d){if(!d)return;var c=[0,0,0,0,0,0],n=0;'
        'Object.keys(d).forEach(function(k){var v=+d[k];if(v>=1&&v<=5){c[v]++;n++}});if(n<1)return;var h="";for(var v=5;v>=1;v--){var p=Math.round(c[v]*100/n);h+="<div><i>"+v+"★</i><span><b style=\\"width:"+p+"%\\"></b></span><em>"+c[v]+"</em></div>"}D.innerHTML=h}).catch(function(){})})();</script><!--/RTD-->')
_nrd = 0
for _t in LIVE:
    _f = 'tool/%s/index.html' % _t['s']
    try:
        _h = open(_f, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--RTD-->.*?<!--/RTD-->', '', _h, flags=re.S)
    _a = '<p class="small" style="margin:8px 0 4px">써 보셨어요?'
    if _a not in _h or 'class="rt"' not in _h:
        continue
    _h = _h.replace(_a, _RTD + _a, 1)
    open(_f, 'w', encoding='utf-8').write(_h); _nrd += 1
print('rating dist', _nrd)

# ── 직업별 페이지에 「이 직업에 맞는 AI 조합 레시피」 ──
_nrf = 0
for _r in ROLES:
    _fp = 'for/%s/index.html' % _r[0]
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--RFL-->.*?<!--/RFL-->', '', _h, flags=re.S)
    _rt = set(_r[4])
    _sc = sorted(((len(_rt & set(g['tasks'])), i, g) for i, g in enumerate(FLOWS)), key=lambda x: (-x[0], x[1]))
    _pick = [g for n, i, g in _sc if n > 0][:3]
    if not _pick or '<!--AIJ-->' not in _h:
        continue
    _blk = ('<!--RFL--><h2>🧩 %s에게 맞는 AI 조합 레시피</h2><ul>' % E(_r[1]) + ''.join('<li><a href="/flow/%s/">%s AI로 %s</a> <span class="small" style="color:#888;white-space:nowrap">— %d단계</span></li>' % (g['s'], g['e'], E(g['n']), len(g['_st'])) for g in _pick) + '</ul><!--/RFL-->')
    _h = _h.replace('<!--AIJ-->', _blk + '<!--AIJ-->', 1)
    open(_fp, 'w', encoding='utf-8').write(_h); _nrf += 1
print('role flows', _nrf)

# ── 첫 화면 「AI 조합 레시피」 줄 ──
_hh = open('index.html', encoding='utf-8').read()
_hh = re.sub(r'<!--HFL-->.*?<!--/HFL-->', '', _hh, flags=re.S)
_hf = ('<!--HFL--><section class="hfl" aria-label="AI 조합 레시피"><style>.hfl{max-width:980px;margin:0 auto 18px;padding:0 2px}.hfl h2{font-size:20px;margin:6px 0 8px;color:inherit}.hfl .r{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:4px}.hfl .r::-webkit-scrollbar{display:none}'
       '.hfl a.c{flex:none;width:200px;border:1px solid #e3e5f0;border-radius:14px;padding:10px 12px;background:#fff;text-decoration:none;color:#1d1d2b}.hfl a.c:hover{border-color:#5b4cf0}.hfl a.c b{display:block;font-size:15px;line-height:1.35;word-break:keep-all}.hfl a.c small{color:#777;font-size:12.5px}.hfl p{margin:6px 2px 0;font-size:13.5px;text-align:left}.hfl p a{color:#cfc8ff;font-weight:700}</style>'
       '<h2>🧩 AI 여러 개로 일 하나 끝내기</h2><div class="r">' + ''.join('<a class="c" href="/flow/%s/"><b>%s %s</b><small>%d단계%s</small></a>' % (g['s'], g['e'], E(g['n']), len(g['_st']), ' · 무료로 시작' if g['_free'] else '') for g in FLOWS[:10])
       + '</div><p><a href="/flow/">AI 조합 레시피 %d가지 전체 →</a></p></section><!--/HFL-->' % len(FLOWS))
if '<!--GTOP-->' in _hh:
    _hh = _hh.replace('<!--GTOP-->', _hf + '<!--GTOP-->', 1)
    open('index.html', 'w', encoding='utf-8').write(_hh)
    print('home flows ok')

# ── /find/ 결과에 「이어서 해 볼 AI 조합」 붙이기 ──
_FM = {'image': ['card-news', 'brand-kit'], 'video': ['youtube-shorts', 'store-promo-video'], 'voice': ['song-and-mv', 'podcast-episode'],
       'work': ['meeting-to-report', 'report-to-slides'], 'code': ['app-prototype', 'work-automation'], 'chat': ['exam-study-pack', 'job-application']}
_FBY = {g['s']: g for g in FLOWS}
_fmj = _js.dumps({k: [[s, _FBY[s]['e'] + ' AI로 ' + _FBY[s]['n'], len(_FBY[s]['_st'])] for s in v if s in _FBY] for k, v in _FM.items()}, ensure_ascii=False)
_fh = open('find/index.html', encoding='utf-8').read()
_fh = re.sub(r'<!--FFL-->.*?<!--/FFL-->', '', _fh, flags=re.S)
_fs = ('<!--FFL--><script>(function(){var M=' + _fmj + ',R=document.getElementById("qres");if(!R)return;'
       'function cat(){var h=R.innerHTML;if(/\\/tools\\/image\\//.test(h))return"image";if(/\\/tools\\/video\\//.test(h))return"video";if(/\\/tools\\/voice\\/|\\/what\\/suno\\//.test(h))return"voice";'
       'if(/\\/tools\\/work\\/|notebooklm/.test(h))return"work";if(/\\/tools\\/code\\/|code-beginner/.test(h))return"code";return"chat"}'
       'new MutationObserver(function(){if(!R.innerHTML||R.querySelector(".ffl"))return;var L=M[cat()]||[];if(!L.length)return;var d=document.createElement("div");d.className="ffl";'
       'd.style.cssText="border:1px solid #e3e5f0;border-radius:14px;padding:10px 14px;margin:12px 0;background:#fafaff";'
       'd.innerHTML="<b>🧩 이어서 해 볼 AI 조합</b><ul style=\\"margin:6px 0 0;padding-left:18px\\">"+L.map(function(x){return"<li><a href=\\"/flow/"+x[0]+"/\\">"+x[1]+"</a> <span class=\\"small\\" style=\\"color:#888;white-space:nowrap\\">— "+x[2]+"단계</span></li>"}).join("")+"</ul>";R.appendChild(d)}).observe(R,{childList:true})})();</script><!--/FFL-->')
_fh = _fh.replace('</main>', _fs + '</main>', 1)
open('find/index.html', 'w', encoding='utf-8').write(_fh)
print('find flows ok')
_lh = open('level/index.html', encoding='utf-8').read()
_lh = re.sub(r'<!--LFL-->.*?<!--/LFL-->', '', _lh, flags=re.S)
_lp = [g for g in FLOWS if g['s'] in ('meeting-to-report', 'exam-study-pack', 'youtube-shorts', 'work-automation')]
if '<h2>자주 묻는 질문</h2>' in _lh:
    _lh = _lh.replace('<h2>자주 묻는 질문</h2>', '<!--LFL--><h2>🧩 레벨 올리기 좋은 AI 조합 레시피</h2><p>AI 하나만 쓰던 단계에서, 여러 AI를 이어 일 하나를 끝내 보면 레벨이 가장 빨리 올라요.</p><ul>' + ''.join('<li><a href="/flow/%s/">%s AI로 %s</a> <span class="small" style="color:#888;white-space:nowrap">— %d단계</span></li>' % (g['s'], g['e'], E(g['n']), len(g['_st'])) for g in _lp) + '</ul><!--/LFL--><h2>자주 묻는 질문</h2>', 1)
    open('level/index.html', 'w', encoding='utf-8').write(_lh)
    print('level flows ok')

# ── /quiz/ 오늘의 AI 상식 퀴즈 (용어 사전으로 매일 5문제, 연속 기록은 이 기기에만) ──
import html as _html
_W = []
for _m in re.finditer(r'<div class="wd" data-g="([^"]*)" data-k="[^"]*"><em>[^<]*</em><b>([^<]*)</b><span>([^<]*)</span>', re.sub(r' ?<a class="wln"[^>]*>[^<]*</a>', '', open('words/index.html', encoding='utf-8').read())):
    _g, _t, _d = (_html.unescape(x) for x in _m.groups())
    _base = _t.split(' (')[0].strip()
    if _base and _base.lower() not in _d.lower():
        _W.append([_t, _d, _g])
_nWq = len(_W)
# 「이 설명에 맞는 AI는?」 문제: 처음 들어온 대표 AI 중 설명에 이름이 안 나오는 것만
for _t in LIVE:
    if (_t['add'] or '9') > '2026-11-26':
        continue
    _nm = _t['n'].split(' (')[0].split(' →')[0].strip()
    _dd2 = _t['d'].strip()
    if not (15 <= len(_dd2) <= 110) or _nm.lower() in _dd2.lower() or _t['co'].split(' (')[0].lower() in _dd2.lower():
        continue
    _W.append([_nm, _dd2, 'AI 도구', '/tool/%s/' % _t['s']])
_nTq = len(_W) - _nWq
print('quiz words', _nWq, 'tools', _nTq)
_qzj = _js.dumps(_W, ensure_ascii=False)
_qb = (CSS + PCSS + '<style>.qz2{border:1px solid #e3e5f0;border-radius:16px;padding:14px;background:#fff;margin:10px 0 16px}.qz2 .bar{height:6px;background:#eef0f6;border-radius:99px;overflow:hidden;margin-bottom:10px}.qz2 .bar i{display:block;height:100%;background:#5b4cf0}'
       '.qz2 .df{font-size:17px;line-height:1.6;margin:6px 0 12px;font-weight:700}.qz2 .op{display:grid;gap:8px}.qz2 .op button{text-align:left;border:1px solid #d9dcef;background:#fafaff;border-radius:12px;padding:11px 12px;font-size:16px;cursor:pointer;font-family:inherit}'
       '.qz2 .op button.ok{background:#e8f7ee;border-color:#1e9e6a;font-weight:800}.qz2 .op button.no{background:#fff0ee;border-color:#e5484d}.qz2 .ex{margin:10px 0 0;font-size:14.5px;color:#444}.qz2 .nx{margin-top:12px;border:0;background:#5b4cf0;color:#fff;border-radius:12px;padding:10px 16px;font-weight:800;font-size:15px;cursor:pointer}'
       '.qz2 .big{font-size:34px;font-weight:900;color:#5b4cf0;margin:4px 0}.qz2 .em{font-size:26px;letter-spacing:2px}.qz2 .st{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.qz2 .st span{background:#eef0ff;color:#3b2fd0;border-radius:99px;padding:5px 12px;font-weight:700;font-size:14px}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">🧠 오늘의 퀴즈</span><h1>오늘의 AI 상식 퀴즈 — 하루 5문제, 1분이면 끝</h1>' + '%%DATES%%'
       + '<p>AI 뉴스에 자주 나오는 말(LLM, 토큰, 할루시네이션…) 3문제와 「이 설명에 맞는 AI는?」 2문제, 매일 5문제로 익혀요. 문제는 <b>매일 자정에 바뀌고</b>, 연속 기록은 이 기기에만 저장돼요. 가입 없이 바로 풀어요.</p>'
       + '<div class="qz2" id="qz2"><p>불러오는 중…</p></div>'
       + '<p class="small" style="color:#777">문제는 <a href="/words/">AI 용어 사전 %d개</a>와 <a href="/tools/">AI 도구 %d개</a>에서 나와요. 틀린 말은 사전에서 다시 보면 오래 기억돼요.</p>' % (_nWq, _nTq)
       + '<script>(function(){var W=' + _qzj + ',B=document.getElementById("qz2");'
       'function day(){var d=new Date(Date.now()+324e5);return d.toISOString().slice(0,10)}var D=day(),N=Math.floor((Date.now()+324e5)/864e5);'
       'function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}var R=rng(N*7919+13);'
       'function pick(n,ex){var o=[];var g=0;while(o.length<n&&g<500){g++;var i=Math.floor(R()*W.length);if(o.indexOf(i)<0&&ex.indexOf(i)<0)o.push(i)}return o}'
       'var WI=[],TI=[];W.forEach(function(w,j){(w[2]==="AI 도구"?TI:WI).push(j)});function pk(L,n){var o=[],g=0;while(o.length<n&&g<500){g++;var i=L[Math.floor(R()*L.length)];if(o.indexOf(i)<0)o.push(i)}return o}var PW=pk(WI,3),PT=pk(TI,TI.length>=8?2:0);var ORD=PT.length?[PW[0],PT[0],PW[1],PT[1],PW[2]]:pk(WI,5);'
       'var Qs=ORD.map(function(i){var same=W.map(function(w,j){return j}).filter(function(j){return j!==i&&W[j][2]===W[i][2]});var ds=[];var g=0;while(ds.length<3&&g<300){g++;var pool=(same.length>=3&&(W[i][2]==="AI 도구"||R()<0.7))?same:WI;var j=pool[Math.floor(R()*pool.length)];if(j!==i&&ds.indexOf(j)<0)ds.push(j)}'
       'var op=ds.concat([i]);for(var k=op.length-1;k>0;k--){var r=Math.floor(R()*(k+1));var t=op[k];op[k]=op[r];op[r]=t}return{a:i,op:op}});'
       'var S={};try{S=JSON.parse(localStorage.getItem("am_qz")||"{}")||{}}catch(e){}var res=[],q=0;'
       'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
       'function show(){var Q=Qs[q];B.innerHTML="<div class=\\"bar\\"><i style=\\"width:"+(q/5*100)+"%\\"></i></div><div class=\\"small\\" style=\\"color:#888\\">"+(q+1)+" / 5 · "+esc(W[Q.a][2])+"</div><div class=\\"df\\">"+esc(W[Q.a][1])+"</div><p class=\\"small\\" style=\\"margin:0 0 8px;color:#666\\">"+(W[Q.a][2]==="AI 도구"?"이 설명에 맞는 AI는?":"이 뜻에 맞는 말은?")+"</p><div class=\\"op\\">"+Q.op.map(function(j){return"<button type=\\"button\\" data-j=\\""+j+"\\">"+esc(W[j][0])+"</button>"}).join("")+"</div><div class=\\"ex\\"></div>";'
       'B.querySelectorAll(".op button").forEach(function(b){b.onclick=function(){if(B.querySelector(".op .ok"))return;var j=+b.dataset.j,ok=j===Q.a;res.push(ok?1:0);B.querySelectorAll(".op button").forEach(function(x){if(+x.dataset.j===Q.a)x.className="ok";else if(x===b)x.className="no"});'
       'B.querySelector(".ex").innerHTML=(ok?"⭕ 맞았어요!":"❌ 정답은 「"+esc(W[Q.a][0])+"」예요.")+(W[Q.a][3]?" <a href=\\""+W[Q.a][3]+"\\" target=\\"_blank\\">"+esc(W[Q.a][0])+" 자세히 보기</a>":"")+" <button type=\\"button\\" class=\\"nx\\">"+(q<4?"다음 문제 →":"결과 보기")+"</button>";B.querySelector(".nx").onclick=function(){q++;q<5?show():done()}}})}'
       'function done(){var sc=res.reduce(function(a,b){return a+b},0),y=new Date((N-1)*864e5).toISOString().slice(0,10);if(S.last!==D){S.streak=(S.last===y?(S.streak||0):0)+1;S.last=D;S.best=Math.max(S.best||0,S.streak);S.total=(S.total||0)+1}S[D]=sc;try{localStorage.setItem("am_qz",JSON.stringify(S))}catch(e){}'
       'var em=res.map(function(x){return x?"🟩":"🟥"}).join(""),txt="AI만렙 오늘의 AI 퀴즈 "+D.slice(5).replace("-","/")+"\\n"+em+" "+sc+"/5 · 연속 "+S.streak+"일\\nhttps://aimanleb.com/quiz/";'
       'var wrong=Qs.filter(function(Q,i){return!res[i]});B.innerHTML="<div class=\\"small\\" style=\\"color:#888\\">오늘의 결과</div><div class=\\"big\\">"+sc+" / 5</div><div class=\\"em\\">"+em+"</div><div class=\\"st\\"><span>🔥 연속 "+S.streak+"일</span><span>🏆 최고 "+S.best+"일</span><span>📅 푼 날 "+S.total+"일</span></div>"'
       '+(wrong.length?"<p><b>다시 볼 말</b><br>"+wrong.map(function(Q){return"「"+esc(W[Q.a][0])+"」 — "+esc(W[Q.a][1])}).join("<br>")+"</p>":"<p>전부 맞혔어요! 🎉</p>")+"<button type=\\"button\\" class=\\"nx\\" id=\\"qsh\\">결과 복사해서 자랑하기</button><p class=\\"small\\" style=\\"color:#777;margin-top:10px\\">내일 자정에 새 문제가 나와요. 내일 또 와서 연속 기록을 이어 가세요!</p>";'
       'document.getElementById("qsh").onclick=function(){var b=this;(navigator.clipboard?navigator.clipboard.writeText(txt):Promise.reject()).then(function(){b.textContent="복사했어요 ✓"},function(){prompt("복사해서 보내세요",txt)})}}'
       'if(S[D]!==undefined){res=[];B.innerHTML="<p>오늘 퀴즈는 이미 풀었어요: <b>"+S[D]+" / 5</b> · 🔥 연속 "+(S.streak||1)+"일</p><button type=\\"button\\" class=\\"nx\\" id=\\"qre\\">한 번 더 풀기(기록은 그대로)</button><p class=\\"small\\" style=\\"color:#777;margin-top:10px\\">내일 자정에 새 문제가 나와요.</p>";document.getElementById("qre").onclick=function(){q=0;res=[];show();done=function(){var sc=res.reduce(function(a,b){return a+b},0);B.innerHTML="<div class=\\"big\\">"+sc+" / 5</div><p class=\\"small\\">다시 푼 결과는 기록에 넣지 않아요.</p>"}}}else show()})();</script>'
       + GCSS)
page('/quiz/', '오늘의 AI 상식 퀴즈 - 하루 5문제로 AI 용어 익히기 (매일 새 문제) | AI만렙',
     'LLM·토큰·할루시네이션·에이전트 같은 AI 용어를 매일 5문제 퀴즈로 익혀요. 자정마다 새 문제, 연속 기록, 결과 공유. 가입 없이 무료.',
     '오늘의 퀴즈', _qb, [('문제는 언제 바뀌어요?', '한국 시간 자정마다 새 5문제로 바뀌어요. 같은 날에는 누가 풀어도 같은 문제가 나와서 친구와 점수를 비교할 수 있어요.'),
                       ('기록은 어디에 저장돼요?', '연속 기록과 점수는 이 기기의 브라우저에만 저장되고 AI만렙 서버로 보내지 않아요.')], '오늘의 AI 상식 퀴즈')
_addsm('/quiz/')
print('quiz words', len(_W))
_wh = open('words/index.html', encoding='utf-8').read()
_wh = re.sub(r'<!--WQZ-->.*?<!--/WQZ-->', '', _wh, flags=re.S)
_m = re.search(r'<div class="srch"', _wh) or re.search(r'<h2', _wh)
if _m:
    _wh = _wh[:_m.start()] + '<!--WQZ--><div class="box" style="margin:8px 0 14px">🧠 외운 만큼 맞혀 보세요 → <a href="/quiz/"><b>오늘의 AI 상식 퀴즈(하루 5문제)</b></a></div><!--/WQZ-->' + _wh[_m.start():]
    open('words/index.html', 'w', encoding='utf-8').write(_wh)
_hh = open('index.html', encoding='utf-8').read()
_hh = re.sub(r'<!--HQZ-->.*?<!--/HQZ-->', '', _hh, flags=re.S)
_hq = ('<!--HQZ--><a href="/quiz/" class="hqz" style="display:flex;align-items:center;gap:10px;max-width:980px;margin:-6px auto 16px;border:1px solid #e3e5f0;border-radius:14px;padding:10px 14px;background:#fff;color:#1d1d2b;text-decoration:none;box-sizing:border-box">'
       '<span style="font-size:22px">🧠</span><span style="flex:1;min-width:0"><b style="display:block;font-size:15px">오늘의 AI 상식 퀴즈</b><small id="hqzs" style="color:#666">하루 5문제 · 1분</small></span><span style="color:#5b4cf0;font-weight:800;white-space:nowrap">풀기 →</span></a>'
       '<script>(function(){try{var S=JSON.parse(localStorage.getItem("am_qz")||"{}"),D=new Date(Date.now()+324e5).toISOString().slice(0,10),e=document.getElementById("hqzs");if(!e)return;'
       'if(S[D]!==undefined)e.textContent="오늘 "+S[D]+"/5 · 🔥 연속 "+(S.streak||1)+"일 — 내일 또 와요";else if(S.last)e.textContent="아직 안 풀었어요 · 🔥 연속 기록 "+(S.streak||0)+"일 이어 가기"}catch(x){}})();</script><!--/HQZ-->')
if '<!--/DAILY-->' in _hh:
    _hh = _hh.replace('<!--/DAILY-->', '<!--/DAILY-->' + _hq, 1)
    open('index.html', 'w', encoding='utf-8').write(_hh)
    print('home quiz ok')
_dh = open('daily/index.html', encoding='utf-8').read()
_dh = re.sub(r'<!--DQZ-->.*?<!--/DQZ-->', '', _dh, flags=re.S)
if '<h2>자주 묻는 질문</h2>' in _dh:
    _dh = _dh.replace('<h2>자주 묻는 질문</h2>', '<!--DQZ--><div class="box" style="margin:14px 0">🧠 매일 하나 더: <a href="/quiz/"><b>오늘의 AI 상식 퀴즈(5문제)</b></a> · 🎮 <a href="/level/">내 AI 레벨 진단</a></div><!--/DQZ--><h2>자주 묻는 질문</h2>', 1)
    open('daily/index.html', 'w', encoding='utf-8').write(_dh)

# ── /youtube-ai-monetization/ AI 영상 유튜브 수익 창출 정책 정리 ──
_ym = (CSS + PCSS + '<style>.ymk{display:grid;gap:10px;margin:10px 0 16px}.ymk div{border-radius:14px;padding:12px 14px}.ymk .n{background:#fff5f3;border:1px solid #f3cdc4}.ymk .y{background:#effaf3;border:1px solid #bfe6cc}.ymk b{display:block;margin-bottom:4px;font-size:16px}.ymk p{margin:2px 0;line-height:1.6}.ymc{list-style:none;padding:0}.ymc li{padding:7px 0;border-bottom:1px solid #eef0f6}.ymc li:before{content:"☐ ";color:#5b4cf0;font-weight:900}.src{font-size:13px;color:#777}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜브 수익 창출</span><h1>AI로 만든 유튜브 영상, 수익 창출 될까? — 2026년 유튜브 정책 정리</h1>' + '%%DATES%%'
       + '<div class="box"><b>결론 3줄</b><ul><li><b>AI를 썼다는 이유만으로 수익 창출이 막히지는 않아요.</b> 유튜브는 AI로 이야기를 더 잘 만드는 크리에이터는 계속 수익을 낼 수 있다고 밝혔어요.</li>'
       + '<li>막히는 건 <b>틀로 찍어 낸 듯 비슷한 영상을 대량으로 올리는 채널</b>, <b>자극·불쾌감으로 조회수를 끄는 영상</b>, <b>실존 인물처럼 만든 AI가 건강·돈·법 조언을 하는 영상</b>이에요.</li>'
       + '<li>그래서 핵심은 <b>영상마다 내 기획·해설·편집이 들어갔느냐</b>예요.</li></ul></div>'
       + '<h2>유튜브가 「진정성 없는 콘텐츠」로 보는 3가지</h2><p>유튜브는 수익 창출 정책의 「반복적인 콘텐츠」를 2025년 7월 「진정성 없는 콘텐츠(inauthentic content)」로 이름을 바꿨고, 2026년 7월에는 수익을 낼 수 없는 유형을 세 가지로 더 자세히 설명했어요.</p>'
       + '<div class="ymk"><div class="n"><b>① 틀로 찍어 낸 반복 영상</b><p>AI·CGI·템플릿으로 만들어 영상끼리 차이가 거의 없는 영상이 채널을 채운 경우. AI 목소리가 같은 틀의 글을 읽기만 하는 영상, 남의 글·기사를 그대로 읽어 주는 영상이 대표적이에요.</p></div>'
       + '<div class="n"><b>② 자극·불쾌감으로 조회수를 끄는 영상</b><p>보는 사람을 불안하거나 불쾌하게 만들어 조회수를 노리는 영상. 위험에 빠진 동물을 구조하는 장면을 일부러 연출한 영상 같은 경우로, AI로 만들었는지와 관계없이 제한될 수 있어요.</p></div>'
       + '<div class="n"><b>③ 실존 인물을 흉내 낸 AI가 민감한 조언을 하는 영상</b><p>실제 사람처럼 만든 AI 아바타가 의료·투자·법률 같은 민감한 주제를 조언하는 채널은 수익을 낼 수 없어요.</p></div></div>'
       + '<p class="src">출처: <a href="https://support.google.com/youtube/answer/1311392?hl=ko" rel="nofollow noopener" target="_blank">YouTube 고객센터 — 채널 수익 창출 정책</a> · <a href="https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/" rel="nofollow noopener" target="_blank">TechCrunch(2026.7.20)</a> · <a href="https://mobile.newsis.com/view/NISX20260726_0003723647" rel="nofollow noopener" target="_blank">뉴시스(2026.7.26)</a></p>'
       + '<h2>이렇게 만들면 괜찮아요</h2><div class="ymk"><div class="y"><b>✅ AI는 도구, 이야기는 내 것</b><p>AI로 자료 조사·대본 초안·자막·그림을 만들어도, 주제 선정과 내 의견·경험·해설이 들어가면 AI를 쓴 것 자체는 문제가 아니에요.</p></div>'
       + '<div class="y"><b>✅ 영상마다 다른 구성</b><p>같은 틀이라도 영상마다 새 정보·새 장면·내 결론이 있어야 해요. 「제목만 바꾼 같은 영상」이 반복되면 채널 전체가 위험해져요.</p></div>'
       + '<div class="y"><b>✅ 실제처럼 보이는 AI 장면은 표시</b><p>실제 사람·장소·사건처럼 보이는 AI 영상·목소리는 업로드할 때 「변경되거나 합성된 콘텐츠」 항목에 표시하라고 유튜브가 안내해요.</p></div></div>'
       + '<p class="small" style="color:#666">참고: 해설·클립·모음·리액션 영상을 보는 「재사용된 콘텐츠」 정책은 이번 설명과 별개로 그대로예요. 남의 영상을 쓸 땐 내 해설이 중심이어야 해요.</p>'
       + '<h2>올리기 전 체크리스트 10</h2><ul class="ymc"><li>이 영상에만 있는 내 의견·경험·결론이 1분 이상 들어갔나</li><li>지난 영상들과 구성·장면이 충분히 다른가(제목만 바꾼 건 아닌가)</li><li>대본을 AI가 썼다면 내가 고치고 사실을 확인했나(숫자·이름·날짜)</li><li>남의 기사·글·영상을 그대로 읽거나 붙이지 않았나</li>'
       + '<li>실제처럼 보이는 AI 장면·목소리면 「변경되거나 합성된 콘텐츠」를 표시했나</li><li>실존 인물 얼굴·목소리를 허락 없이 쓰지 않았나</li><li>건강·투자·법률 이야기를 AI 아바타가 단정적으로 조언하지 않나</li><li>배경음악·효과음·그림이 상업적으로 써도 되는 것인가</li><li>썸네일·제목이 영상 내용과 맞나(낚시 아닌가)</li><li>자극적인 장면으로 불안·불쾌감을 노리지 않았나</li></ul>'
       + '<h2>관련 도구·방법</h2><ul><li><a href="/flow/youtube-shorts/">AI로 유튜브 쇼츠 한 편 만들기(5단계 조합)</a></li><li><a href="/how/youtube-script/">유튜브 대본 쓰는 법 + 요청문 키트</a></li><li><a href="/commercial/">AI별 상업적 이용(수익 영상에 써도 되나) 정리</a></li><li><a href="/task/shorts/">쇼츠·릴스 편집 AI</a> · <a href="/task/tts/">AI 목소리</a> · <a href="/task/subtitle/">자막 AI</a></li></ul>'
       + '<p class="small" style="color:#777">※ 이 글은 유튜브 공식 안내와 보도를 바탕으로 한 요약이에요. 수익 창출 심사는 유튜브가 채널 전체를 보고 판단하니, 최신 기준은 YouTube 고객센터에서 확인하세요.</p>' + GCSS)
page('/youtube-ai-monetization/', 'AI 영상 유튜브 수익 창출 될까? 2026 정책 정리 - 막히는 3가지와 체크리스트 | AI만렙',
     'AI로 만든 유튜브 영상도 수익 창출 가능할까? 유튜브 「진정성 없는 콘텐츠」 정책(2026년 7월 설명)의 막히는 3가지 — 틀로 찍은 반복 영상, 자극 영상, 실존 인물 AI의 민감 조언 — 와 올리기 전 체크리스트 10.',
     'AI 영상 수익 창출', _ym, [('AI로 만든 영상도 수익 창출이 돼요?', '네, AI를 썼다는 이유만으로 막히지는 않아요. 다만 틀로 찍어 낸 듯 비슷한 영상을 대량으로 올리거나, 자극적인 연출로 조회수를 노리거나, 실존 인물처럼 만든 AI가 건강·투자·법률 조언을 하는 채널은 수익을 낼 수 없어요.'),
                               ('AI 목소리(TTS)로 읽어 주는 영상은요?', 'AI 목소리 자체가 문제는 아니에요. 같은 틀의 글을 AI 목소리로 읽기만 하는 영상이 반복되면 「진정성 없는 콘텐츠」로 볼 수 있어요. 영상마다 내 해설과 새 정보를 넣으세요.')],
     'AI로 만든 유튜브 영상, 수익 창출 될까?')
_put_ld('youtube-ai-monetization/index.html', [_crumb([('홈', '/'), ('AI 영상 수익 창출', '/youtube-ai-monetization/')])])
_addsm('/youtube-ai-monetization/')
for _fp in ('flow/youtube-shorts/index.html', 'flow/long-to-shorts/index.html', 'flow/faceless-explainer/index.html', 'for/youtuber/index.html', 'task/shorts/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--YMN-->.*?<!--/YMN-->', '', _h, flags=re.S)
    _a = '<h2>자주 묻는 질문</h2>'
    if _a in _h:
        _h = _h.replace(_a, '<!--YMN--><div class="box" style="margin:14px 0">📺 AI로 만든 영상, 수익 창출 될까? → <a href="/youtube-ai-monetization/"><b>2026 유튜브 정책 정리와 올리기 전 체크리스트</b></a></div><!--/YMN-->' + _a, 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('yt monetization ok')

# ── /ai-basic-law/ AI 기본법 쉽게: 이용자·크리에이터·사장님은 뭘 해야 하나 ──
_ab = (CSS + PCSS + '<style>.abt{width:100%;border-collapse:collapse;margin:8px 0}.abq{display:grid;gap:10px;margin:10px 0 16px}.abq div{border:1px solid #e3e5f0;border-radius:14px;padding:12px 14px;background:#fff}.abq b{display:block;margin-bottom:4px}.src{font-size:13px;color:#777}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">⚖️ AI 기본법</span><h1>AI 기본법 쉽게 정리 — 내 영상·그림에 「AI 표시」 해야 하나?</h1>' + '%%DATES%%'
       + '<div class="box"><b>결론 3줄</b><ul><li>한국 「AI 기본법」(인공지능 발전과 신뢰 기반 조성 등에 관한 기본법)이 <b>2026년 1월 22일</b>부터 시행됐어요.</li>'
       + '<li>「AI로 만든 결과물」 표시 의무는 <b>AI 서비스를 제공하는 사업자</b>에게 있어요. AI를 창작 도구로 쓰는 <b>일반 이용자·크리에이터에게 직접 지운 의무는 아니에요.</b></li>'
       + '<li>다만 <b>진짜처럼 보이는 딥페이크</b>는 더 엄격하게 표시해야 하고, 유튜브 같은 플랫폼은 따로 AI 표시 규칙이 있어요.</li></ul></div>'
       + '<h2>누가 무엇을 해야 하나</h2><div class="abq">'
       + '<div><b>🏢 AI 서비스를 제공하는 회사(AI 사업자)</b>생성형 AI로 돌아가는 서비스라는 사실을 이용자에게 미리 알리고, 그 AI로 만든 결과물이 밖으로 나갈 때 AI로 만들었다는 표시(워터마크 등)를 해야 해요. 진짜와 구분하기 어려운 딥페이크는 사람이 바로 알아볼 수 있게 표시해야 해요.</div>'
       + '<div><b>🎨 AI를 도구로 쓰는 이용자·크리에이터</b>웹툰 작가처럼 AI를 창작 도구로 쓰는 이용자는 법이 정한 표시 의무 대상이 아니라고 정부가 설명했어요. 하지만 유튜브·인스타 같은 플랫폼 규칙과 광고 표시 규칙은 따로 지켜야 해요.</div>'
       + '<div><b>🏪 AI 챗봇·AI 상담을 붙인 가게·회사</b>내가 AI 기능을 넣은 서비스를 손님에게 제공한다면 「AI로 응대한다」는 사실을 알리는 쪽이 안전해요. 해당 여부가 애매하면 과기정통부 「AI기본법 지원데스크」 안내를 확인하세요.</div></div>'
       + '<h2>어기면?</h2><p>의무를 어기면 시정 명령과 <b>최대 3,000만 원 과태료</b>를 받을 수 있어요. 다만 정부는 시행 초기 혼란을 줄이려고 과태료와 사실조사를 <b>최소 1년 이상 미루는 계도 기간</b>을 두기로 했어요. 「처벌을 미룬 것」이지 의무가 없어진 건 아니에요.</p>'
       + '<p class="src">출처: <a href="https://mobile.newsis.com/view/NISX20260121_0003484769" rel="nofollow noopener" target="_blank">뉴시스(2026.1.21)</a> · <a href="https://www.newsis.com/view/NISX20260121_0003485509" rel="nofollow noopener" target="_blank">뉴시스 — 누가, 언제, 어떻게 붙이나</a> · <a href="https://biz.sbs.co.kr/amp/article/20000286450" rel="nofollow noopener" target="_blank">SBS Biz — 웹툰작가 AI 표시 의무 없다…딥페이크는 필수</a> · <a href="https://www.heraldk.com/article/2026012118293709444" rel="nofollow noopener" target="_blank">헤럴드경제</a></p>'
       + '<h2>크리에이터라면 이렇게</h2><ul><li>유튜브: 실제처럼 보이는 AI 장면·목소리는 업로드 때 「변경되거나 합성된 콘텐츠」 표시 → <a href="/youtube-ai-monetization/">AI 영상 수익 창출 정리</a></li>'
       + '<li>실존 인물 얼굴·목소리를 흉내 낸 딥페이크는 만들지 마세요. 표시와 별개로 명예훼손·초상권 문제가 생길 수 있어요.</li>'
       + '<li>AI로 만든 그림·음악을 판매·광고에 쓸 땐 그 AI 서비스의 상업적 이용 조건을 확인하세요 → <a href="/commercial/">AI별 상업적 이용 정리</a></li>'
       + '<li>광고·협찬 콘텐츠는 AI 사용과 상관없이 「광고」 표시를 해야 해요.</li></ul>'
       + '<p class="small" style="color:#777">※ 법률 자문이 아닌 쉬운 요약이에요. 내 사업이 대상인지 애매하면 과기정통부 안내나 전문가 상담을 받으세요.</p>' + GCSS)
page('/ai-basic-law/', 'AI 기본법 쉽게 정리 - AI 생성물 표시 누가 해야 하나? 크리에이터·사장님 체크 (2026) | AI만렙',
     '2026년 1월 22일 시행된 AI 기본법: AI 생성물 표시 의무는 AI 사업자에게, 창작 도구로 쓰는 이용자는 대상 아님(딥페이크는 엄격). 과태료 최대 3천만 원, 최소 1년 계도 기간. 크리에이터·사장님이 챙길 것.',
     'AI 기본법', _ab, [('AI로 만든 그림을 올릴 때 꼭 「AI 생성」 표시를 해야 해요?', 'AI 기본법의 표시 의무는 AI 서비스를 제공하는 사업자에게 있어서, 창작 도구로 쓰는 일반 이용자에게 직접 지운 의무는 아니라고 정부가 설명했어요. 다만 유튜브 등 플랫폼의 AI 표시 규칙과 딥페이크 관련 규칙은 따로 지켜야 해요.'),
                        ('위반하면 바로 과태료를 내요?', '최대 3,000만 원 과태료 규정이 있지만, 정부는 최소 1년 이상 과태료·사실조사를 미루는 계도 기간을 두기로 했어요.')],
     'AI 기본법 쉽게 정리')
_put_ld('ai-basic-law/index.html', [_crumb([('홈', '/'), ('AI 기본법', '/ai-basic-law/')])])
_addsm('/ai-basic-law/')
for _fp in ('youtube-ai-monetization/index.html', 'commercial/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--ABL-->.*?<!--/ABL-->', '', _h, flags=re.S)
    _a = '<h2>자주 묻는 질문</h2>'
    if _a in _h:
        _h = _h.replace(_a, '<!--ABL--><div class="box" style="margin:14px 0">⚖️ 한국 AI 기본법 — 내가 「AI 표시」를 해야 할까? → <a href="/ai-basic-law/"><b>AI 기본법 쉽게 정리</b></a></div><!--/ABL-->' + _a, 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('ai basic law ok')

# ── /ai-copyright/ AI로 만든 그림·노래·글, 저작권 있을까? (한국 기준) ──
_ac = (CSS + PCSS + '<style>.act{display:grid;gap:8px;margin:10px 0 16px}.act div{border:1px solid #e3e5f0;border-radius:14px;padding:10px 14px;background:#fff;line-height:1.6}.act b{color:#5b4cf0;white-space:nowrap}.src{font-size:13px;color:#777}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">©️ AI 저작권</span><h1>AI로 만든 그림·노래·글, 저작권 있을까? — 한국 기준 쉽게 정리</h1>' + '%%DATES%%'
       + '<div class="box"><b>결론 3줄</b><ul><li><b>AI가 혼자 만든 결과물은 저작권으로 보호받기 어려워요.</b> 한국 저작권법은 사람이 창작한 것을 보호해요.</li>'
       + '<li><b>사람이 창작적으로 손댄 부분</b>(직접 쓴 글, 직접 그린 스케치, 결과물을 고르고 배열한 구성 등)은 그 부분만큼 저작권 등록이 될 수 있어요.</li>'
       + '<li>저작권과 별개로, <b>AI 서비스 약관이 상업적 이용을 허락하는지</b>와 <b>남의 작품과 비슷하지 않은지</b>는 따로 확인해야 해요.</li></ul></div>'
       + '<h2>한국저작권위원회 안내서의 예시</h2><p>한국저작권위원회는 2025년 6월 「생성형 인공지능 활용 저작물의 저작권 등록 안내서」를 냈어요. 핵심은 <b>등록 요건이 사람의 창작적 기여</b>라는 점이고, 이런 예를 들었어요.</p>'
       + '<div class="act"><div><b>만화</b> — 글은 사람이, 그림은 AI가 만들었다면 <b>글 부분만</b> 등록할 수 있어요.</div>'
       + '<div><b>그림</b> — 사람이 스케치하고 AI가 색을 칠했다면 <b>스케치 부분</b>에만 등록 효력이 있어요.</div>'
       + '<div><b>여러 AI 그림 모음</b> — AI가 만든 이미지를 사람이 고르고 배열해 새 구성을 만들었다면 <b>편집저작물</b>로 등록할 수 있어요.</div>'
       + '<div><b>노래</b> — AI가 쓴 가사를 사람이 작곡한 곡에 얹었다면 <b>작곡 부분만</b>. AI가 만든 곡을 사람이 불렀다면 저작권 등록은 안 되지만, 부른 사람·음반을 만든 사람으로서 <b>저작인접권</b> 등록은 가능해요.</div></div>'
       + '<p class="src">출처: <a href="https://www.copyright.or.kr/information-materials/publication/research-report/view.do?brdctsno=54253" rel="nofollow noopener" target="_blank">한국저작권위원회 — 생성형 인공지능 활용 저작물의 저작권 등록 안내서(2025.6.30)</a> · <a href="https://www.kocca.kr/trendott/vol04/trend_1.html" rel="nofollow noopener" target="_blank">한국콘텐츠진흥원 해설</a> · <a href="https://www.newsis.com/view/NISX20231227_0002572112" rel="nofollow noopener" target="_blank">뉴시스 — 문체부 「인간이 창작한 저작물만 보호」(2023.12)</a></p>'
       + '<h2>헷갈리기 쉬운 세 가지는 따로 봐야 해요</h2><ol><li><b>내 권리(저작권)</b> — AI가 다 만든 부분은 남이 따라 써도 막기 어려울 수 있어요. 내 손을 거친 과정(스케치·수정·편집 기록, 요청문)을 남겨 두세요.</li>'
       + '<li><b>써도 되는지(서비스 약관)</b> — 같은 AI라도 무료·유료 요금제에 따라 상업적 이용 조건이 달라요 → <a href="/commercial/">AI별 상업적 이용 정리</a></li>'
       + '<li><b>남의 작품 침해</b> — AI 결과물이 유명 캐릭터·그림·노래와 비슷하면 원저작물 침해가 될 수 있어요. 「○○ 스타일로」, 실존 작가·가수 이름을 넣는 요청은 피하세요.</li></ol>'
       + '<h2>앞으로 바뀔 수 있는 것</h2><p>정부는 저작권 등록 때 AI를 썼는지 밝히도록 하는 제도 개선을 추진하고 있어요(2026년 11월 보도). 등록을 생각한다면 AI를 어디에 썼는지 미리 정리해 두는 게 좋아요. <a href="https://zdnet.co.kr/view/?no=20261112160345" rel="nofollow noopener" target="_blank">지디넷코리아(2026.11.12)</a></p>'
       + '<h2>함께 보기</h2><ul><li><a href="/ai-basic-law/">AI 기본법 — 「AI 표시」는 누가 해야 하나</a></li><li><a href="/youtube-ai-monetization/">AI 영상 유튜브 수익 창출 정리</a></li><li><a href="/flow/song-and-mv/">AI로 노래·뮤직비디오 만들기</a></li></ul>'
       + '<p class="small" style="color:#777">※ 법률 자문이 아닌 쉬운 요약이에요. 실제 등록·분쟁은 한국저작권위원회 상담이나 전문가에게 확인하세요.</p>' + GCSS)
page('/ai-copyright/', 'AI 그림·노래 저작권 있을까? 한국 기준 정리 - 저작권 등록 되는 경우·안 되는 경우 (2026) | AI만렙',
     'AI가 혼자 만든 그림·노래·글은 저작권 보호가 어렵고, 사람이 창작적으로 기여한 부분만 등록 가능(한국저작권위원회 2025 안내서). 만화·그림·노래 예시, 상업적 이용·침해와의 차이까지.',
     'AI 저작권', _ac, [('AI로 만든 그림도 저작권 등록이 돼요?', 'AI가 혼자 만든 부분은 어렵고, 사람이 직접 그리거나 고르고 배열하는 등 창작적으로 기여한 부분만큼 등록될 수 있어요(한국저작권위원회 2025년 6월 안내서).'),
                       ('저작권이 없으면 마음대로 팔아도 돼요?', '아니요. 저작권 보호와는 별개로 AI 서비스 약관이 상업적 이용을 허락해야 하고, 남의 작품과 비슷하면 침해가 될 수 있어요.')],
     'AI로 만든 그림·노래·글, 저작권 있을까?')
_put_ld('ai-copyright/index.html', [_crumb([('홈', '/'), ('AI 저작권', '/ai-copyright/')])])
_addsm('/ai-copyright/')
for _fp in ('commercial/index.html', 'ai-basic-law/index.html', 'flow/song-and-mv/index.html', 'task/image/index.html', 'task/song/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--ACP-->.*?<!--/ACP-->', '', _h, flags=re.S)
    _a = '<h2>자주 묻는 질문</h2>'
    if _a in _h:
        _h = _h.replace(_a, '<!--ACP--><div class="box" style="margin:14px 0">©️ AI로 만든 결과물, 저작권 있을까? → <a href="/ai-copyright/"><b>한국 기준 쉽게 정리</b></a></div><!--/ACP-->' + _a, 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('ai copyright ok')

# ── /explain/ AI 궁금증 해결: 정책·순위·사용법 해설 모음 ──
_EX = [('📌 지금 꼭 알아야 할 것', [('/modu-ai/', '모두의 AI 무료 사용법 — 12월 15일 출시'), ('/gemini-gems-skills/', '제미나이 Gem 12월 17일 삭제 — 백업 방법'), ('/chatgpt-voice-live/', '챗GPT 고급·표준 음성 12월 11일 종료'), ('/chatgpt-free-vs-paid/', '챗GPT 무료 vs 유료 차이')]),
       ('⚖️ 법·정책·돈', [('/youtube-ai-monetization/', 'AI로 만든 유튜브 영상, 수익 창출 될까?'), ('/ai-basic-law/', 'AI 기본법 — AI 표시는 누가 해야 하나'), ('/ai-copyright/', 'AI로 만든 그림·노래, 저작권 있을까?'), ('/commercial/', 'AI별 상업적 이용 정리'), ('/ai-privacy/', 'AI 개인정보·학습 끄기 설정')]),
       ('📊 순위·통계·일자리', [('/ai-ranking/', 'AI 성능 순위 TOP 10'), ('/stats/', '한국인이 많이 쓰는 AI 통계'), ('/rank/', '한국인이 뽑은 AI 순위(투표)'), ('/ai-jobs/', 'AI가 대체할 직업? AI와 일자리')]),
       ('🛠 쓰다가 막힐 때', [('/chatgpt-not-working/', '챗GPT 안 될 때 해결법'), ('/ai-assistant-compare/', 'AI 비서 비교'), ('/gemini-tasks/', '제미나이 작업 모드'), ('/words/', 'AI 용어 사전'), ('/criteria/', 'AI만렙 소개 기준')])]
_EX = [(g, [(u, t) for u, t in L if os.path.exists(u.strip('/') + '/index.html')]) for g, L in _EX]
_eb = (CSS + PCSS + '<style>.exg{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:8px;margin:8px 0 18px}.exg a{display:block;border:1px solid #e3e5f0;border-radius:12px;padding:11px 13px;background:#fff;text-decoration:none;color:#1d1d2b;font-weight:700;line-height:1.45}.exg a:hover{border-color:#5b4cf0}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">💡 AI 궁금증</span><h1>AI 궁금증 해결 — 법·정책·순위·사용법 해설 모음</h1>' + '%%DATES%%'
       + '<p>「AI로 만든 영상도 돈이 되나?」, 「AI 그림에 저작권이 있나?」, 「어떤 AI가 제일 좋나?」처럼 자주 묻는 질문을 공식 자료로 확인해 쉽게 풀었어요.</p>'
       + ''.join('<h2>%s</h2><div class="exg">%s</div>' % (g, ''.join('<a href="%s">%s</a>' % (u, E(t)) for u, t in L)) for g, L in _EX if L) + GCSS)
page('/explain/', 'AI 궁금증 해결 - 유튜브 수익·AI 기본법·저작권·성능 순위·일자리 해설 모음 | AI만렙',
     'AI 영상 유튜브 수익 창출, AI 기본법 표시 의무, AI 그림 저작권, AI 성능 순위, AI가 대체할 직업까지. 자주 묻는 AI 질문을 공식 자료로 확인해 쉽게 풀었어요.',
     'AI 궁금증', _eb, [], 'AI 궁금증 해결')
_addsm('/explain/')
print('explain hub', sum(len(L) for g, L in _EX))

# ── /ai-scam/ AI 목소리·딥페이크 사기 막는 법 (금융위 10계명 기준) ──
_sc = (CSS + PCSS + '<style>.scg{display:grid;gap:8px;margin:10px 0 16px}.scg div{border:1px solid #f3cdc4;background:#fff8f6;border-radius:14px;padding:11px 14px;line-height:1.6}.scg b{display:block}.src{font-size:13px;color:#777}.sos{border:2px solid #e5484d;border-radius:14px;padding:12px 14px;background:#fff;margin:12px 0}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">🛡 AI 사기 예방</span><h1>AI 목소리·딥페이크 사기 막는 법 — 가족 목소리도 의심하세요</h1>' + '%%DATES%%'
       + '<p>AI로 목소리와 얼굴을 흉내 내기가 쉬워지면서, <b>가족·지인인 척하는 전화·영상</b> 사기가 늘고 있어요. 금융위원회·금융감독원이 2026년 2월 낸 「보이스피싱 피해예방 10계명」에도 「가족도 AI 조작을 의심하고 일단 끊고 직접 확인」이 들어갔어요.</p>'
       + '<div class="sos"><b>🚨 지금 의심되는 전화를 받았다면</b><ol style="margin:6px 0 0"><li><b>일단 끊으세요.</b> 끊지 못하게 하면 그게 사기 신호예요.</li><li>가족·회사·기관에 <b>내가 아는 번호로 직접</b> 다시 걸어 확인하세요.</li><li>이미 돈을 보냈다면 <b>112</b>나 보낸 은행 고객센터에 바로 <b>지급정지</b>를 요청하세요.</li></ol></div>'
       + '<h2>이런 말이 나오면 사기를 의심하세요</h2><div class="scg">'
       + '<div><b>「엄마, 나야. 폰이 고장 나서…」</b>목소리가 똑같아도 AI일 수 있어요. 급하게 돈·인증번호·신분증 사진을 달라면 끊고 원래 번호로 확인해요.</div>'
       + '<div><b>「수사 중이니 전화 끊지 마세요」</b>수사기관은 수사 중이라며 전화를 못 끊게 하지 않아요. 모텔 등에 혼자 있으라는 요구는 사기예요.</div>'
       + '<div><b>「이 앱을 깔아 주세요 / 이 링크를 눌러 주세요」</b>앱 설치·삭제 지시는 거절하고, 모르는 링크는 누르지 마세요.</div>'
       + '<div><b>「대출을 갚을 계좌는 여기예요」</b>금융회사는 회사 명의 공식 계좌만 써요. 개인·낯선 법인 계좌로 보내라면 사기예요.</div>'
       + '<div><b>영상통화로 얼굴을 보여 주며 돈을 요구</b>얼굴도 딥페이크로 만들 수 있어요. 영상이 짧게 끊기거나, 질문에 엉뚱하게 답하면 더 의심하세요.</div></div>'
       + '<p class="src">출처: <a href="https://www.fsc.go.kr/no010101/86250" rel="nofollow noopener" target="_blank">금융위원회·금융감독원 「보이스피싱 피해예방 10계명」(2026.2.10)</a></p>'
       + '<h2>미리 해 두면 좋은 것</h2><ul><li><b>가족끼리 확인 질문 정하기</b> — 「우리 집 강아지 이름은?」처럼 남이 모르는 질문을 미리 정해 두면, 목소리를 흉내 내도 가려낼 수 있어요.</li>'
       + '<li><b>안심차단서비스 가입</b> — 금융위가 10계명에서 권한 서비스예요. 내 이름으로 몰래 대출이 나가는 것을 막아 줘요.</li>'
       + '<li><b>SNS에 목소리·얼굴 영상을 올릴 때 조심</b> — 짧은 음성으로도 목소리를 흉내 낼 수 있어요. 공개 범위를 줄이세요.</li>'
       + '<li><b>부모님께 이 페이지 보내 드리기</b> — 아래 「링크 복사」로 가족 단톡방에 공유해 주세요.</li></ul>'
       + '<h2>함께 보기</h2><ul><li><a href="/ai-basic-law/">AI 기본법 — 딥페이크 표시 규칙</a></li><li><a href="/ai-privacy/">AI 개인정보 설정</a></li><li><a href="/for/senior/">어르신·AI 입문자를 위한 AI</a></li></ul>'
       + '<p class="small" style="color:#777">※ 최신 수법과 대응은 금융감독원·경찰청 공식 안내를 함께 확인하세요.</p>' + GCSS)
page('/ai-scam/', 'AI 목소리·딥페이크 보이스피싱 막는 법 - 가족 목소리도 의심, 일단 끊고 확인 (2026) | AI만렙',
     'AI로 가족 목소리·얼굴을 흉내 내는 보이스피싱 대처법. 금융위·금감원 10계명 기준: 일단 끊고 직접 확인, 앱 설치·링크 거절, 지급정지 요청, 가족 확인 질문 정하기.',
     'AI 사기 예방', _sc, [('가족 목소리로 돈을 보내 달라는 전화가 왔어요.', '일단 끊고, 가족의 원래 번호로 직접 전화해 확인하세요. AI로 목소리를 흉내 낼 수 있어서 목소리만으로는 믿으면 안 돼요.'),
                          ('이미 돈을 보냈어요.', '바로 112나 돈을 보낸 은행 고객센터에 연락해 지급정지를 요청하세요. 빠를수록 돌려받을 가능성이 커요.')],
     'AI 목소리·딥페이크 사기 막는 법')
_put_ld('ai-scam/index.html', [_crumb([('홈', '/'), ('AI 사기 예방', '/ai-scam/')])])
_addsm('/ai-scam/')
for _fp in ('for/senior/index.html', 'for/parent/index.html', 'explain/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--ASC-->.*?<!--/ASC-->', '', _h, flags=re.S)
    if _fp.startswith('explain'):
        _h = _h.replace('<h2>⚖️ 법·정책·돈</h2><div class="exg">', '<h2>⚖️ 법·정책·돈</h2><div class="exg"><!--ASC--><a href="/ai-scam/">AI 목소리·딥페이크 사기 막는 법</a><!--/ASC-->', 1)
    elif '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--ASC--><div class="box" style="margin:14px 0">🛡 가족 목소리를 흉내 내는 AI 사기가 늘고 있어요 → <a href="/ai-scam/"><b>AI 목소리·딥페이크 사기 막는 법</b></a></div><!--/ASC--><h2>자주 묻는 질문</h2>', 1)
    open(_fp, 'w', encoding='utf-8').write(_h)
print('ai scam ok')
# 용어 사전 카드 → 관련 해설 페이지 연결
_WL = {'AI 기본법': '/ai-basic-law/', '워터마크 (AI 표시)': '/ai-basic-law/', '저작권과 AI': '/ai-copyright/', '딥페이크': '/ai-scam/', '벤치마크': '/ai-ranking/', 'AI 에이전트': '/flow/'}
_wh = open('words/index.html', encoding='utf-8').read()
_wh = re.sub(r' ?<a class="wln"[^>]*>[^<]*</a>', '', _wh)
_nwl = 0
for _t, _u in _WL.items():
    _pat = '<b>%s</b><span>' % _t
    _i = _wh.find(_pat)
    if _i < 0:
        continue
    _j = _wh.find('</span>', _i + len(_pat))
    _wh = _wh[:_j] + ' <a class="wln" href="%s" style="white-space:nowrap;font-weight:700">자세히 →</a>' % _u + _wh[_j:]
    _nwl += 1
open('words/index.html', 'w', encoding='utf-8').write(_wh)
print('word links', _nwl)

# ── /ai-homework-rules/ 과제·시험에 AI 써도 될까? ──
_hw = (CSS + PCSS + '<style>.src{font-size:13px;color:#777}.hwr{counter-reset:h;list-style:none;padding:0}.hwr li{position:relative;padding:10px 0 10px 40px;border-bottom:1px solid #eef0f6;line-height:1.6}.hwr li:before{counter-increment:h;content:counter(h);position:absolute;left:4px;top:10px;width:26px;height:26px;border-radius:50%;background:#5b4cf0;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:14px}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">🎓 학생 AI 사용</span><h1>과제·시험에 AI 써도 될까? — 학생이 꼭 알아야 할 기준 6가지</h1>' + '%%DATES%%'
       + '<div class="box"><b>결론</b><ul><li>AI 사용 규칙은 <b>학교·수업마다 달라요.</b> 대학들이 가이드라인을 만들고 있고, 교육부와 한국대학교육협의회는 2026년 2월 「대학 AI 활용 윤리 가이드라인」 시안을 공개했어요.</li>'
       + '<li>기본은 <b>「허락된 범위에서 쓰고, 쓴 곳을 밝히고, 결과는 내가 책임진다」</b>예요.</li><li>시험에서 허락 없이 AI를 쓰면 부정행위예요. 실제로 대학 시험에서 AI 부정행위가 적발된 일이 있었어요.</li></ul></div>'
       + '<h2>기준 6가지</h2><ol class="hwr">'
       + '<li><b>수업 안내부터 확인</b> — 강의계획서·과제 공지에 AI 사용 가능 여부가 있는지 먼저 봐요. 없으면 선생님·교수님께 물어보는 게 가장 안전해요.</li>'
       + '<li><b>쓴 곳을 밝히기</b> — 아이디어 정리·맞춤법·번역 등 어디에 썼는지 과제 끝에 적어요. 요청문과 답을 저장해 두면 나중에 설명하기 쉬워요.</li>'
       + '<li><b>시험엔 허락 없이 쓰지 않기</b> — 온라인 시험이라도 AI 사용은 대부분 금지예요. 친구와 답을 공유하는 것과 똑같이 봐요.</li>'
       + '<li><b>사실·출처는 직접 확인</b> — AI는 없는 논문·통계를 지어낼 수 있어요. 참고문헌은 하나하나 찾아봐요.</li>'
       + '<li><b>내 생각이 중심</b> — AI가 쓴 문장을 그대로 내면 다른 사람과 비슷해지고, 배우는 것도 없어요. 뼈대와 결론은 내가 잡아요.</li>'
       + '<li><b>나이·개인정보 확인</b> — AI 서비스마다 쓸 수 있는 나이가 약관에 정해져 있어요. 이름·학번·연락처 같은 개인정보는 넣지 마세요.</li></ol>'
       + '<p class="src">출처: <a href="https://www.kcue.or.kr/_upload/news/2026/02/27/application_98622bfb32070167ba2133387f8b8f1d.pdf" rel="nofollow noopener" target="_blank">한국대학교육협의회·교육부 보도자료 — 대학 AI 활용 윤리 가이드라인 시안 간담회(2026.2.26)</a> · <a href="https://v.daum.net/v/20260116050307421" rel="nofollow noopener" target="_blank">노컷뉴스 — 고려대 AI 활용 가이드라인 배포(2026.1)</a> · <a href="https://www.newsis.com/view/NISX20251112_0003399781" rel="nofollow noopener" target="_blank">뉴시스 — 대학 시험 AI 부정행위·교육청 지침(2025.11)</a></p>'
       + '<h2>이렇게 쓰면 공부가 돼요</h2><ul><li>모르는 개념을 「쉬운 예시로 설명해 줘」라고 묻기 → <a href="/task/homework/">숙제 도와주는 AI</a></li><li>내가 쓴 글의 논리 빈틈만 짚어 달라고 하기 → <a href="/flow/paper-research/">논문·과제 자료 조사부터 점검까지</a></li>'
       + '<li>시험 범위로 예상 문제 만들어 풀기 → <a href="/flow/exam-study-pack/">시험 자료로 요약·퀴즈·암기 카드</a></li><li>제출 전 인용 표시 점검 → <a href="/task/plagiarism/">표절 검사 AI</a> · <a href="/task/ai-detect/">AI 글 탐지</a></li></ul>'
       + '<p class="small" style="color:#777">※ AI 글 탐지기는 틀릴 수 있어요. 탐지 결과만으로 판단하기보다, 내가 쓴 과정을 보여 줄 수 있게 초안·기록을 남겨 두세요.</p>' + GCSS)
page('/ai-homework-rules/', '과제·시험에 AI 써도 될까? 학생이 알아야 할 기준 6가지 (2026 대학 가이드라인) | AI만렙',
     'AI 사용 규칙은 학교·수업마다 달라요. 교육부·대교협 대학 AI 윤리 가이드라인 시안(2026.2), 대학 시험 AI 부정행위 사례, 허락된 범위·사용 표시·출처 확인 등 기준 6가지.',
     '학생 AI 사용', _hw, [('과제에 챗GPT 써도 돼요?', '학교·수업마다 달라요. 강의계획서나 과제 공지를 먼저 확인하고, 허락된 범위에서 쓴 뒤 어디에 썼는지 밝히는 게 기본이에요.'),
                          ('AI 탐지기에 걸리면 어떡해요?', 'AI 글 탐지기는 틀릴 수 있어요. 직접 쓴 초안·수정 기록·AI와 나눈 대화를 남겨 두면 내가 쓴 과정을 설명할 수 있어요.')],
     '과제·시험에 AI 써도 될까?')
_put_ld('ai-homework-rules/index.html', [_crumb([('홈', '/'), ('학생 AI 사용', '/ai-homework-rules/')])])
_addsm('/ai-homework-rules/')
for _fp in ('for/student/index.html', 'for/teen/index.html', 'task/homework/index.html', 'task/ai-detect/index.html', 'explain/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--AHR-->.*?<!--/AHR-->', '', _h, flags=re.S)
    if _fp.startswith('explain'):
        _h = _h.replace('<h2>⚖️ 법·정책·돈</h2><div class="exg">', '<h2>⚖️ 법·정책·돈</h2><div class="exg"><!--AHR--><a href="/ai-homework-rules/">과제·시험에 AI 써도 될까?</a><!--/AHR-->', 1)
    elif '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--AHR--><div class="box" style="margin:14px 0">🎓 과제·시험에 AI 써도 될까? → <a href="/ai-homework-rules/"><b>학생이 알아야 할 기준 6가지</b></a></div><!--/AHR--><h2>자주 묻는 질문</h2>', 1)
    open(_fp, 'w', encoding='utf-8').write(_h)
print('homework rules ok')

# ── /youtube-monetization-check/ 유튜브 수익 창출 조건 계산기 (2027.2.1 새 기준 포함) ──
_yc = (CSS + PCSS + '<style>.src{font-size:13px;color:#777}.ycf{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}.ycf label{display:block;font-size:14px;font-weight:700;color:#333}.ycf input{width:100%;box-sizing:border-box;font-size:18px;padding:10px 12px;border:1.5px solid #d9dcea;border-radius:12px;margin-top:4px}.ycr{display:grid;gap:10px;margin:14px 0}.ycr .c{border:1px solid #e6e8f2;border-radius:14px;padding:12px 14px;background:#fff}.ycr .c.ok{border-color:#9fd9b3;background:#f2fbf5}.ycr .h{display:flex;justify-content:space-between;gap:8px;align-items:center;font-weight:800}.ycr .h span{white-space:nowrap;font-size:14px;padding:3px 9px;border-radius:99px;background:#eef0f6}.ycr .ok .h span{background:#1f9d55;color:#fff}.ycr .b{height:8px;border-radius:9px;background:#eef0f6;overflow:hidden;margin:7px 0 3px}.ycr .b i{display:block;height:100%;background:#5b4cf0}.ycr .ok .b i{background:#1f9d55}.ycr p{margin:3px 0;font-size:14px;color:#555;line-height:1.55}.ycs{display:grid;gap:10px;margin:10px 0}.ycs div{border:1px solid #e6e8f2;border-radius:14px;padding:12px 14px}.ycs p{margin:4px 0;font-size:14px;line-height:1.55;color:#444}.ycd{background:#1d1b3a;color:#fff;border-radius:14px;padding:12px 14px;margin:10px 0}.ycd b{color:#ffd66b}@media(max-width:520px){.ycf{grid-template-columns:1fr}}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜브 수익 창출</span><h1>유튜브 수익 창출 조건 계산기 — 2027년 2월 바뀌는 기준까지</h1>' + '%%DATES%%'
       + '<div class="box"><b>먼저 결론</b><ul><li><b>2027년 2월 1일부터</b> 새로 신청하는 채널의 광고 수익 기준이 <b>두 배</b>가 돼요: 긴 영상 시청 <b>8,000시간</b>(최근 365일) 또는 쇼츠 조회 <b>2,000만 회</b>(최근 90일). 구독자 1,000명 조건은 그대로예요.</li>'
       + '<li>그 전에 이미 파트너 프로그램(YPP)에 들어간 채널은 새 기준을 다시 받지 않아요.</li>'
       + '<li>같은 날부터 쇼츠 광고·구독 수익은 <b>최근 90일 쇼츠 조회 1,000만 회 이상</b>인 채널만 받아요. 아래로 내려가도 YPP 자격과 긴 영상 수익은 그대로고, 다시 넘으면 자동으로 재개돼요.</li></ul></div>'
       + '<div class="ycd" id="ycd"></div>'
       + '<h2>내 채널 숫자 넣기</h2><p class="small" style="color:#666">YouTube 스튜디오 → 수익 창출 메뉴에서 볼 수 있는 숫자예요. 이 기기에만 저장돼요.</p>'
       + '<div class="ycf"><div><label for="ys">구독자 수</label><input id="ys" type="number" min="0" inputmode="numeric" placeholder="예: 650"></div>'
       + '<div><label for="yh">긴 영상 공개 시청 시간 (최근 365일, 시간)</label><input id="yh" type="number" min="0" inputmode="numeric" placeholder="예: 2100"></div>'
       + '<div><label for="yv">쇼츠 조회수 (최근 90일)</label><input id="yv" type="number" min="0" inputmode="numeric" placeholder="예: 1200000"></div>'
       + '<div><label for="yu">공개 업로드 수 (최근 90일)</label><input id="yu" type="number" min="0" inputmode="numeric" placeholder="예: 8"></div></div>'
       + '<div class="ycr" id="ycr"></div>'
       + '<p class="src">기준 출처: <a href="https://support.google.com/youtube/answer/72857?hl=ko" rel="nofollow noopener" target="_blank">YouTube 고객센터 — YouTube에서 수익 창출하는 방법</a> · <a href="https://support.google.com/youtube/answer/13429240?hl=ko" rel="nofollow noopener" target="_blank">확장된 YouTube 파트너 프로그램 개요</a> · <a href="https://support.google.com/youtube/answer/12504220?hl=ko" rel="nofollow noopener" target="_blank">Shorts 수익 창출 정책</a> · <a href="https://blog.youtube/intl/ko-kr/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/" rel="nofollow noopener" target="_blank">유튜브 공식 블로그 — YPP 변경 사항(2026.8)</a> · <a href="https://v.daum.net/v/VLwzyQx2Af" rel="nofollow noopener" target="_blank">지디넷코리아(2026.8)</a></p>'
       + '<h2>조회수로 예상 수익 계산</h2><p class="small" style="color:#666">RPM은 <b>유튜브 몫을 뺀 뒤 조회수 1,000회당 내가 받는 돈</b>이에요(광고·멤버십·프리미엄 등 합계, 쇼츠는 참여 조회 1,000회당). 채널마다 크게 달라서, YouTube 스튜디오 → 분석 → 수익 탭에 나오는 <b>내 RPM</b>을 넣어야 맞아요.</p>'
       + '<div class="ycf"><div><label for="rv">긴 영상 한 달 조회수</label><input id="rv" type="number" min="0" inputmode="numeric" placeholder="예: 50000"></div><div><label for="rr">긴 영상 내 RPM (원)</label><input id="rr" type="number" min="0" inputmode="decimal" placeholder="스튜디오에서 확인"></div>'
       + '<div><label for="sv">쇼츠 한 달 참여 조회수</label><input id="sv" type="number" min="0" inputmode="numeric" placeholder="예: 300000"></div><div><label for="sr">쇼츠 내 RPM (원)</label><input id="sr" type="number" min="0" inputmode="decimal" placeholder="스튜디오에서 확인"></div>'
       + '<div><label for="gt">목표 한 달 수익 (원, 선택)</label><input id="gt" type="number" min="0" inputmode="numeric" placeholder="예: 1000000"></div></div><div class="ycd" id="rvo" style="background:#123b2a">조회수와 RPM을 넣으면 계산돼요.</div>'
       + '''<script>(function(){var ids=['rv','rr','sv','sr','gt'],K='am_ytr';function n(i){var v=parseFloat(document.getElementById(i).value);return isNaN(v)||v<0?0:v}function f(x){return Math.round(x).toLocaleString('ko-KR')}
function run(){var a=n('rv'),b=n('rr'),c=n('sv'),d=n('sr'),g=n('gt');try{localStorage.setItem(K,JSON.stringify(ids.map(n)))}catch(e){}var o=document.getElementById('rvo');if(!(b||d)){o.innerHTML='조회수와 <b>내 RPM</b>을 넣으면 계산돼요.';return}
var L=a*b/1000,S=c*d/1000,M=L+S,h='한 달 예상 <b>'+f(M)+'원</b> (긴 영상 '+f(L)+'원 + 쇼츠 '+f(S)+'원) · 1년이면 약 <b>'+f(M*12)+'원</b>';
if(g>0){if(b>0)h+='<br>목표 '+f(g)+'원을 긴 영상만으로 채우려면 한 달 약 <b>'+f(g/b*1000)+'회</b>';if(d>0)h+='<br>쇼츠만으로는 한 달 참여 조회 약 <b>'+f(g/d*1000)+'회</b>'}o.innerHTML=h+'<br><span style="font-size:13px;opacity:.8">※ 추정치예요. 계절·시청자 나라·광고주에 따라 달라지고, 세금은 빼지 않았어요.</span>'}
try{var sv=JSON.parse(localStorage.getItem(K)||'null');if(sv)ids.forEach(function(i,k){if(sv[k])document.getElementById(i).value=sv[k]})}catch(e){}ids.forEach(function(i){document.getElementById(i).addEventListener('input',run)});run()})();</script>'''
       + '<h2>단계별 기준 한눈에</h2><div class="ycs">'
       + '<div><b>💛 팬 후원</b> <span class="small">멤버십·Super Thanks·쇼핑 등</span><p>지금: 구독자 500 + 최근 90일 공개 업로드 3개 + (시청 3,000시간 또는 쇼츠 300만)</p><p>2027.2.1부터: 이번 발표에 바뀐다는 내용 없음</p></div>'
       + '<div><b>💰 광고 수익</b> <span class="small">긴 영상·쇼츠 광고, 프리미엄</span><p>지금: 구독자 1,000 + (시청 4,000시간 또는 쇼츠 1,000만)</p><p>2027.2.1부터 새 신청: 구독자 1,000 + (시청 <b>8,000</b>시간 또는 쇼츠 <b>2,000만</b>)</p></div>'
       + '<div><b>📱 쇼츠 수익 받기</b><p>지금: YPP 가입 채널</p><p>2027.2.1부터: 매달 최근 90일 쇼츠 조회 <b>1,000만</b> 이상</p></div></div>'
       + '<p class="small" style="color:#666">시청 시간은 공개한 긴 영상 기준이고, 쇼츠 조회수는 유효 조회만 세요. 광고 수익은 만 18세 이상이거나, 18세 이상 보호자가 애드센스로 대신 받을 수 있어야 해요. 수익 배분은 긴 영상 55%, 쇼츠는 크리에이터 몫으로 나눈 금액의 45%예요.</p>'
       + '<h2>AI로 시청 시간 늘리기</h2><ul><li>긴 영상 1편을 쇼츠 여러 개로 → <a href="/flow/long-to-shorts/">롱폼에서 쇼츠 뽑기 조합</a></li><li>쇼츠 한 편을 처음부터 → <a href="/flow/youtube-shorts/">AI로 쇼츠 만들기 5단계</a></li>'
       + '<li>끝까지 보게 만드는 대본 → <a href="/how/youtube-script/">유튜브 대본 요청문 키트</a></li><li>AI로 만든 영상이 수익 심사에서 막히지 않게 → <a href="/youtube-ai-monetization/">AI 영상 수익 창출 정책 정리</a></li></ul>'
       + '<p class="small" style="color:#777">※ 기준은 유튜브 공식 안내를 요약했어요. 심사는 유튜브가 채널 전체를 보고 판단하고 기간도 걸리니, 최신 기준은 YouTube 스튜디오와 고객센터에서 확인하세요.</p>'
       + '''<script>(function(){var D=new Date('2027-02-01T00:00:00+09:00'),now=new Date(),dd=Math.ceil((D-now)/864e5),ids=['ys','yh','yv','yu'],K='am_ytc';
function n(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)||v<0?0:v}
function f(x){return Math.round(x).toLocaleString('ko-KR')}
function pc(a,b){return Math.min(100,Math.round(a/b*100))}
function card(t,ok,pct,lines){return '<div class="c'+(ok?' ok':'')+'"><div class="h">'+t+'<span>'+(ok?'충족 ✅':pct+'%')+'</span></div><div class="b"><i style="width:'+pct+'%"></i></div>'+lines.filter(function(l){return l}).map(function(l){return '<p>'+l+'</p>'}).join('')+'</div>'}
function best(s,h,v,S,H,V){var a=Math.min(1,s/S),b=Math.max(Math.min(1,h/H),Math.min(1,v/V));return Math.round(Math.min(a,b)*100)}
function miss(s,S,u,h,H,v,V){var a=[];if(s<S)a.push('구독자 '+f(S-s)+'명');if(u!==null&&u<3)a.push('공개 업로드 '+(3-u)+'개');var t=(h>=H||v>=V)?'':'시청 '+f(H-h)+'시간 또는 쇼츠 '+f(V-v)+'회';return (a.length?a.join(' · ')+' 더':'')+(a.length&&t?', 그리고 ':'')+(t?t+' 더':'')}
function run(){var s=n('ys'),h=n('yh'),v=n('yv'),u=n('yu');try{localStorage.setItem(K,JSON.stringify([s,h,v,u]))}catch(e){}
var o='';
var fOk=s>=500&&u>=3&&(h>=3000||v>=3e6);o+=card('팬 후원 (멤버십·Super Thanks)',fOk,Math.min(best(s,h,v,500,3000,3e6),u>=3?100:Math.round(u/3*100)),[fOk?'지금 신청할 수 있는 숫자예요.':miss(s,500,u,h,3000,v,3e6)]);
var aOk=s>=1000&&(h>=4000||v>=1e7);var need=Math.max(0,4000-h);o+=card('광고 수익 · 지금 기준',aOk,best(s,h,v,1000,4000,1e7),[aOk?'지금 기준을 채웠어요. 2월 1일 전에 YPP에 들어가면 새 기준을 다시 받지 않아요.':miss(s,1000,null,h,4000,v,1e7),(!aOk&&dd>0&&need>0&&v<1e7)?'1월 31일까지 시청 시간을 채우려면 하루 평균 약 <b>'+f(Math.ceil(need/dd))+'시간</b> 더 필요해요(심사 기간이 걸리니 여유 있게).':'']);
var nOk=s>=1000&&(h>=8000||v>=2e7);o+=card('광고 수익 · 2027.2.1 새 기준',nOk,best(s,h,v,1000,8000,2e7),[nOk?'새 기준도 채웠어요.':miss(s,1000,null,h,8000,v,2e7)]);
var sOk=v>=1e7;o+=card('쇼츠 수익 · 2027.2.1부터',sOk,pc(v,1e7),[sOk?'최근 90일 쇼츠 조회 1,000만 회를 넘었어요.':'최근 90일 쇼츠 조회 '+f(1e7-v)+'회 더 (YPP 채널이라면 기준 아래여도 긴 영상 수익은 그대로)']);
document.getElementById('ycr').innerHTML=o}
document.getElementById('ycd').innerHTML=dd>0?'⏳ 새 기준 시행 <b>2027년 2월 1일</b>까지 <b>D-'+dd+'</b>':'새 기준이 <b>2027년 2월 1일</b>부터 시행 중이에요.';
try{var sv=JSON.parse(localStorage.getItem(K)||'null');if(sv)ids.forEach(function(id,i){if(sv[i])document.getElementById(id).value=sv[i]})}catch(e){}
ids.forEach(function(id){document.getElementById(id).addEventListener('input',run)});run()})();</script>''' + GCSS)
page('/youtube-monetization-check/', '유튜브 수익 창출 조건·조회수 수익 계산기 2027 - 8,000시간·쇼츠 2,000만 새 기준 | AI만렙',
     '내 구독자·시청 시간·쇼츠 조회수를 넣으면 유튜브 수익 창출(팬 후원·광고 수익) 조건까지 남은 숫자를, 조회수와 내 RPM으로 한 달 예상 수익을 계산해요. 2027년 2월 1일부터 바뀌는 8,000시간·쇼츠 2,000만 회 새 기준과 쇼츠 수익 1,000만 회 유지 조건까지.',
     '유튜브 수익 창출 계산기', _yc, [('유튜브 수익 창출 조건이 2027년에 바뀌나요?', '네. 2027년 2월 1일부터 새로 신청하는 채널의 광고 수익 기준이 시청 8,000시간(최근 365일) 또는 쇼츠 조회 2,000만 회(최근 90일)로 두 배가 돼요. 구독자 1,000명 조건은 그대로이고, 이미 YPP에 들어간 채널은 영향이 없어요.'),
                                    ('쇼츠만 올리는 채널은 어떻게 되나요?', '2027년 2월 1일부터 쇼츠 광고·구독 수익은 최근 90일 쇼츠 조회 1,000만 회 이상인 채널에 매달 적용돼요. 기준 아래로 내려가도 YPP 자격은 유지되고, 다시 넘으면 자동으로 재개돼요.'),
                                    ('구독자 500명이면 뭘 할 수 있어요?', '구독자 500명, 최근 90일 공개 업로드 3개, 그리고 시청 3,000시간 또는 쇼츠 300만 회를 채우면 멤버십·Super Thanks 같은 팬 후원 기능을 신청할 수 있어요.')],
     '유튜브 수익 창출 조건 계산기')
_put_ld('youtube-monetization-check/index.html', [_crumb([('홈', '/'), ('유튜브 수익 창출 계산기', '/youtube-monetization-check/')])])
_addsm('/youtube-monetization-check/')
for _fp in ('youtube-ai-monetization/index.html', 'flow/youtube-shorts/index.html', 'flow/long-to-shorts/index.html', 'flow/faceless-explainer/index.html', 'flow/youtube-upload-pack/index.html', 'flow/youtube-thumbnail/index.html', 'for/youtuber/index.html', 'task/shorts/index.html', 'explain/index.html', 'calc/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--YMC-->.*?<!--/YMC-->', '', _h, flags=re.S)
    if _fp.startswith('explain'):
        _h = _h.replace('<h2>⚖️ 법·정책·돈</h2><div class="exg">', '<h2>⚖️ 법·정책·돈</h2><div class="exg"><!--YMC--><a href="/youtube-monetization-check/">유튜브 수익 창출 조건 계산기 (2027 새 기준)</a><!--/YMC-->', 1)
    elif '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--YMC--><div class="box" style="margin:14px 0">🧮 내 채널, 수익 창출까지 얼마나 남았을까? → <a href="/youtube-monetization-check/"><b>유튜브 수익 창출 조건 계산기 (2027년 2월 새 기준 포함)</b></a></div><!--/YMC--><h2>자주 묻는 질문</h2>', 1)
    else:
        continue
    open(_fp, 'w', encoding='utf-8').write(_h)
print('yt check ok')

# ── /youtube-ai-features/ 유튜브 안에 있는 AI 기능 정리 (크리에이터용) ──
_yf = (CSS + PCSS + '<style>.src{font-size:13px;color:#777}.yfc{display:grid;gap:12px;margin:12px 0}.yfc>div{border:1px solid #e6e8f2;border-radius:16px;padding:14px 16px;background:#fff}.yfc h3{margin:0 0 6px;font-size:18px}.yfc p{margin:4px 0;line-height:1.6}.yfc .w{font-size:14px;color:#555}.yfc .k{display:inline-block;font-size:12.5px;font-weight:800;color:#5b4cf0;background:#f0eeff;border-radius:99px;padding:2px 9px;margin-bottom:6px}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜브 수익 창출</span><h1>유튜브 안에 있는 AI 기능 정리 — 자동 더빙·쇼츠 AI·챕터 (2026)</h1>' + '%%DATES%%'
       + '<div class="box"><b>먼저 결론</b><ul><li>따로 돈 내는 AI 없이도 <b>유튜브 스튜디오와 쇼츠 안에 무료 AI 기능</b>이 여러 개 들어 있어요.</li>'
       + '<li>한국 크리에이터에게 가장 쓸모 있는 건 <b>자동 더빙</b>이에요. 한국어 영상을 영어 더빙 트랙으로 바꿔 해외 시청자에게 보여 줄 수 있어요.</li>'
       + '<li>기능마다 나라·언어별로 <b>순차 적용</b>이라 내 채널에 아직 안 보일 수 있어요.</li></ul></div>'
       + '<h2>기능별 정리</h2><div class="yfc">'
       + '<div><span class="k">유튜브 스튜디오</span><h3>🌏 자동 더빙</h3><p>영상 속 말을 번역해 다른 언어 음성 트랙을 자동으로 만들어요. 더빙된 영상은 설명란에 「자동 더빙됨」 표시가 붙고, 시청자는 원래 소리로 바꿔 들을 수 있어요.</p>'
       + '<p><b>한국어 영상 → 영어</b>(원래 목소리의 높낮이·억양을 살리는 「표현형 음성」 지원) 또는 <b>인도네시아어</b>로 더빙돼요. 2026년 2월 모든 채널로 확대됐고, 지원 언어는 27개예요.</p>'
       + '<p class="w">켜는 곳: 유튜브 스튜디오의 「고급 설정」(내 채널에 열려 있을 때). 올리기 전에 더빙을 미리 듣고 고를 수도 있어요. 유튜브는 더빙 트랙이 원래 영상 추천에 불리하지 않다고 밝혔어요. 이름·전문 용어는 틀릴 수 있으니 꼭 들어 보세요.</p></div>'
       + '<div><span class="k">쇼츠</span><h3>🎬 쇼츠 안에서 영상 만들기 (비오 3 패스트)</h3><p>쇼츠 만들기 화면에서 글을 넣으면 소리까지 있는 짧은 영상 클립을 만들어요. 구글 딥마인드의 영상 모델을 쇼츠용으로 맞춘 것으로, 무료이고 480p예요.</p>'
       + '<p class="w">AI로 만든 장면에는 AI 표시와 보이지 않는 워터마크가 붙어요. 이것만 이어 붙인 영상은 수익 창출 심사에서 불리할 수 있으니 내 해설을 중심에 두세요.</p></div>'
       + '<div><span class="k">쇼츠 · YouTube Create 앱</span><h3>🔁 제미나이 옴니 리믹스·대화형 편집</h3><p>2026년 5월부터 쇼츠 리믹스와 YouTube Create 앱에서 제미나이 옴니로 다른 쇼츠를 바탕으로 새 장면을 만들 수 있어요(무료). 2026년 메이드 온 유튜브에서는 글로 「말 자르기·음악 맞추기·첫 문구 넣기·장면 순서 바꾸기」를 시키는 대화형 편집 도우미를 발표했어요.</p>'
       + '<p class="w">나라·언어별로 차례로 열리는 기능이라 아직 안 보일 수 있어요.</p></div>'
       + '<div><span class="k">유튜브 스튜디오</span><h3>🧭 자동 챕터</h3><p>설명란에 타임코드를 적지 않아도 유튜브가 자동으로 챕터를 만들 수 있어요. 직접 적으면 자동 챕터보다 우선해요. 직접 적을 땐 첫 줄이 00:00이고, 3개 이상·각 10초 이상이어야 해요.</p>'
       + '<p class="w">자막으로 챕터 타임코드를 한 번에 만드는 법 → <a href="/flow/youtube-upload-pack/">제목·설명란·챕터 정리 조합</a></p></div></div>'
       + '<p class="src">출처: <a href="https://support.google.com/youtube/answer/15569972?hl=ko" rel="nofollow noopener" target="_blank">YouTube 고객센터 — 자동 더빙 사용하기</a> · <a href="https://blog.youtube/news-and-events/youtube-auto-dubbing-expressive-speech/" rel="nofollow noopener" target="_blank">유튜브 공식 블로그 — 자동 더빙 확대(2026.2)</a> · <a href="https://blog.youtube/intl/ko-kr/news-and-events/generative-ai-creation-tools-made-on-youtube-2025/" rel="nofollow noopener" target="_blank">유튜브 공식 블로그 — 비오 3 패스트</a> · <a href="https://blog.youtube/news-and-events/youtube-news-google-io-2026/" rel="nofollow noopener" target="_blank">유튜브 공식 블로그 — Google I/O 2026</a> · <a href="https://blog.youtube/intl/ko-kr/news-and-events/made-on-youtube-new-tools-power-creation-journey-kr/" rel="nofollow noopener" target="_blank">메이드 온 유튜브 2026</a> · <a href="https://support.google.com/youtube/answer/9884579?hl=ko" rel="nofollow noopener" target="_blank">YouTube 고객센터 — 동영상 챕터</a></p>'
       + '<h2>유튜브 밖 AI와 같이 쓰면</h2><ul><li>내 목소리를 살린 다국어 더빙·자막 → <a href="/flow/video-dubbing/">영상 더빙 조합</a> · <a href="/task/dubbing/">더빙 AI</a></li><li>쇼츠 한 편 처음부터 → <a href="/flow/youtube-shorts/">쇼츠 만들기 5단계</a></li>'
       + '<li>얼굴 없이 정보 영상 → <a href="/flow/faceless-explainer/">내 해설로 정보 영상 만들기</a></li><li>수익 창출 기준·남은 숫자 → <a href="/youtube-monetization-check/">유튜브 수익 창출 조건 계산기</a> · <a href="/youtube-ai-monetization/">AI 영상 수익 창출 정책</a></li></ul>'
       + '<p class="small" style="color:#777">※ 유튜브 공식 안내를 요약했어요. 기능 이름·메뉴 위치는 바뀔 수 있으니 YouTube 스튜디오에서 확인하세요.</p>' + GCSS)
page('/youtube-ai-features/', '유튜브 AI 기능 정리 2026 - 자동 더빙 한국어·쇼츠 AI 영상·자동 챕터 켜는 법 | AI만렙',
     '유튜브 스튜디오와 쇼츠 안에 있는 무료 AI 기능 정리. 한국어 영상을 영어로 바꾸는 자동 더빙(27개 언어), 쇼츠 비오 3 패스트, 제미나이 옴니 리믹스, 자동 챕터까지 켜는 곳과 주의점.',
     '유튜브 AI 기능', _yf, [('유튜브 자동 더빙은 한국어도 되나요?', '네. 유튜브 고객센터 기준 한국어 영상은 영어(표현형 음성 지원) 또는 인도네시아어로 자동 더빙돼요. 2026년 2월 모든 채널로 확대됐어요.'),
                          ('자동 더빙을 켜면 원래 영상 추천에 불리한가요?', '유튜브는 자동 더빙 트랙이 원래 영상의 추천에 불리하지 않고, 다른 언어 시청자에게 발견되는 데 도움이 될 수 있다고 밝혔어요.')],
     '유튜브 안에 있는 AI 기능 정리')
_put_ld('youtube-ai-features/index.html', [_crumb([('홈', '/'), ('유튜브 AI 기능', '/youtube-ai-features/')])])
_addsm('/youtube-ai-features/')
for _fp in ('youtube-ai-monetization/index.html', 'youtube-monetization-check/index.html', 'for/youtuber/index.html', 'flow/video-dubbing/index.html', 'task/dubbing/index.html', 'flow/youtube-shorts/index.html', 'explain/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--YAF-->.*?<!--/YAF-->', '', _h, flags=re.S)
    if _fp.startswith('explain'):
        _h = _h.replace('<h2>⚖️ 법·정책·돈</h2><div class="exg">', '<h2>⚖️ 법·정책·돈</h2><div class="exg"><!--YAF--><a href="/youtube-ai-features/">유튜브 안에 있는 AI 기능 (자동 더빙 등)</a><!--/YAF-->', 1)
    elif '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--YAF--><div class="box" style="margin:14px 0">🌏 한국어 영상을 영어로 자동 더빙? → <a href="/youtube-ai-features/"><b>유튜브 안에 있는 무료 AI 기능 정리</b></a></div><!--/YAF--><h2>자주 묻는 질문</h2>', 1)
    else:
        continue
    open(_fp, 'w', encoding='utf-8').write(_h)
print('yt features ok')

# ── /youtube/ 유튜브 AI 센터: 기획→제작→썸네일·업로드→해외→수익 창출 단계별 허브 ──
_YT_FLOWS = {f['s']: f for f in FLOWS}
_YTT = [('/youtube-monetization-check/', '💰 수익 창출 조건·수익 계산기'), ('/hook-maker/', '🎣 쇼츠 첫 문장(훅) 만들기'), ('/script-length/', '⏱ 대본 길이 계산기'), ('/thumbnail-preview/', '🖼 썸네일 글자 미리보기'), ('/upload-check/', '✅ 업로드 전 챕터 검사기')]
_YTS = [
    ('💡', '기획·대본', '무슨 영상을 만들지 정하고, 끝까지 보게 만드는 대본을 써요.',
     [('/how/youtube-script/#kit', '유튜브 대본 요청문 키트'), ('/how/shorts-script/#kit', '쇼츠 대본 요청문 키트'), ('/flow/faceless-explainer/', '얼굴 없이 내 해설로 정보 영상'), ('/task/youtube-summary/', '참고 영상 요약 AI'), ('/hook-maker/', '쇼츠 첫 문장(훅) 만들기'), ('/script-length/', '대본 길이 계산기')],
     ['chatgpt', 'claude', 'perplexity', 'lilys', 'subscribr', '1of10']),
    ('🎬', '제작·편집', '목소리·장면·자막을 붙이고 세로·가로로 편집해요.',
     [('/flow/youtube-shorts/', '쇼츠 한 편 만들기 5단계'), ('/flow/long-to-shorts/', '긴 영상을 쇼츠 여러 개로'), ('/task/subtitle/', '자막 다는 AI'), ('/task/tts/', 'AI 목소리'), ('/task/video-edit/', '영상 편집 AI'), ('/task/bgm/', '배경음악 AI'), ('/vs/capcut-vs-vrew/', '캡컷 vs 브루 비교'), ('/vs/typecast-vs-vrew/', '타입캐스트 vs 브루 비교')],
     ['vrew', 'capcut', 'typecast', 'elevenlabs', 'opus-clip', 'firecut', 'videostew']),
    ('🖼', '썸네일·업로드', '눌러 보고 싶은 썸네일과 제목·설명란·챕터를 한 번에.',
     [('/flow/youtube-thumbnail/', '썸네일 만들기 4단계'), ('/flow/youtube-upload-pack/', '제목·설명란·챕터 정리'), ('/how/thumbnail/#kit', '썸네일 아이디어 키트'), ('/task/thumbnail/', '썸네일 만드는 AI'), ('/thumbnail-preview/', '썸네일 글자 미리보기 도구'), ('/upload-check/', '업로드 전 검사기(챕터·글자 수)'), ('/vs/canva-vs-capcut/', '캔바 vs 캡컷 비교')],
     ['ideogram', 'canva', 'miricanvas', 'photoroom', 'pikzels', 'viewstats']),
    ('🌏', '해외 시청자', '한국어 영상을 다른 언어로 더빙·자막해 보는 사람을 넓혀요.',
     [('/youtube-ai-features/', '유튜브 자동 더빙·AI 기능 정리'), ('/flow/video-dubbing/', '영상 더빙 조합'), ('/task/dubbing/', '더빙 AI')],
     ['perso', 'rask', 'heygen']),
    ('💰', '수익 창출', '수익 창출 기준까지 남은 숫자와, AI 영상이 막히지 않는 기준을 확인해요.',
     [('/youtube-monetization-check/', '수익 창출 조건·조회수 수익 계산기'), ('/youtube-ai-monetization/', 'AI 영상 수익 창출 정책'), ('/commercial/', 'AI별 상업적 이용'), ('/ai-copyright/', 'AI 그림·노래 저작권'), ('/ai-basic-law/', 'AI 기본법 — AI 표시')],
     []),
]
_ytb = (CSS + PCSS + _FL_CSS + '<style>.yts{border:1px solid #e6e8f2;border-radius:18px;padding:14px 16px;margin:12px 0;background:#fff}.yts h2{margin:0 0 4px;font-size:21px}.yts p{margin:2px 0 8px;color:#555}.ytl{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin:6px 0}.ytl a{border:1px solid #e1e3ee;border-radius:12px;padding:10px 12px;text-decoration:none;color:#1d1d2b;font-weight:700;background:#fafaff}.ytl a:hover{border-color:#5b4cf0}.yst{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0 4px}.yst a{background:#1d1b3a;color:#fff;border-radius:99px;padding:6px 12px;font-weight:800;text-decoration:none;font-size:14px}</style>'
        '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜브 AI</span><h1>유튜브 AI 센터 — 기획부터 수익 창출까지 단계별로</h1>' + '%%DATES%%'
        + '<p>유튜브 영상 한 편을 만드는 순서대로, 단계마다 쓰기 좋은 AI와 복사용 요청문, 꼭 알아야 할 유튜브 정책을 모았어요. <b>AI는 시간을 줄이는 도구</b>이고, 수익 창출 심사에서는 <b>영상마다 들어간 내 기획·해설</b>이 중요해요.</p>'
        + '<div class="yst">' + ''.join('<a href="#y%d">%s %s</a>' % (i, e, n) for i, (e, n, d, L, T) in enumerate(_YTS)) + '</div>'
        + '<div class="box" style="margin:12px 0"><b>🧰 가입 없이 바로 쓰는 유튜버 도구</b><div class="ytl" style="margin-top:8px">' + ''.join('<a href="%s">%s</a>' % (u, t) for u, t in _YTT) + '</div></div>'
        + ''.join('<section class="yts" id="y%d"><h2>%s %d. %s</h2><p>%s</p><div class="ytl">%s</div>%s</section>' % (
            i, e, i + 1, n, E(d), ''.join('<a href="%s">%s</a>' % (u, E(t)) for u, t in L if os.path.exists(u.split('#')[0].strip('/') + '/index.html') or u.startswith('/youtube')),
            ('<p class="small" style="margin:10px 0 2px;color:#888">이 단계에 많이 쓰는 AI</p><div class="ftl">' + ''.join(_fchip(s) for s in T if s in _LIVES) + '</div>') if T else '') for i, (e, n, d, L, T) in enumerate(_YTS))
        + '<p class="small" style="color:#777">※ 도구 옆 「무료·무료 맛보기」 표시는 각 AI 상세 페이지의 확인 날짜 기준이에요. 수익 영상에 써도 되는지는 서비스·요금제마다 달라요.</p>' + GCSS)
page('/youtube/', '유튜브 AI 센터 - 대본·쇼츠·썸네일·더빙·수익 창출까지 AI로 단계별 정리 | AI만렙',
     '유튜브 영상을 AI로 만드는 순서대로 정리했어요. 기획·대본, 제작·편집, 썸네일·업로드, 해외 더빙, 수익 창출(2027년 새 기준 계산기·AI 영상 정책)까지 단계마다 쓰기 좋은 AI와 복사용 요청문.',
     '유튜브 AI', _ytb, [('AI로 만든 유튜브 영상도 수익 창출이 돼요?', 'AI를 썼다는 이유만으로 막히지는 않아요. 틀로 찍어 낸 듯한 반복 영상, 자극적인 연출, 실존 인물처럼 만든 AI의 민감한 조언은 수익을 낼 수 없어요. 영상마다 내 기획·해설을 넣으세요.'),
                         ('유튜브 AI 도구는 뭐부터 쓰면 돼요?', '대본은 챗GPT·클로드, 자막·편집은 브루·캡컷, 목소리는 타입캐스트·일레븐랩스, 썸네일은 캔바·미리캔버스로 시작하면 무료 범위에서 대부분 해볼 수 있어요.')],
     '유튜브 AI 센터')
_put_ld('youtube/index.html', [_crumb([('홈', '/'), ('유튜브 AI', '/youtube/')])])
_addsm('/youtube/')
for _fp in ('for/youtuber/index.html', 'youtube-monetization-check/index.html', 'youtube-ai-features/index.html', 'youtube-ai-monetization/index.html', 'lists/youtube-kit/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--YTH-->.*?<!--/YTH-->', '', _h, flags=re.S)
    _m = re.search(r'</h1>', _h)
    if not _m:
        continue
    _h = _h[:_m.end()] + '<!--YTH--><p style="margin:6px 0 10px"><a href="/youtube/" style="font-weight:800">📺 유튜브 AI 센터 — 기획부터 수익 창출까지 단계별로 보기 →</a></p><!--/YTH-->' + _h[_m.end():]
    open(_fp, 'w', encoding='utf-8').write(_h)
print('youtube hub ok')

# ── /thumbnail-preview/ 썸네일 글자 미리보기 (내 사진은 이 기기 안에서만 처리) ──
_tp = (CSS + PCSS + '<style>.tpf{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}.tpf label{display:block;font-size:14px;font-weight:700;color:#333}.tpf input[type=text],.tpf select{width:100%;box-sizing:border-box;font-size:17px;padding:9px 11px;border:1.5px solid #d9dcea;border-radius:12px;margin-top:4px;background:#fff}.tpf input[type=range]{width:100%}'
       '.tpv{display:grid;gap:14px;margin:14px 0}.tpv figure{margin:0}.tpv figcaption{font-size:13.5px;color:#666;margin-bottom:4px;font-weight:700}.tpv img{display:block;border-radius:10px;box-shadow:0 2px 10px rgba(0,0,0,.15);max-width:100%}.tpb{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.tpb button,.tpb label.up{border:0;background:#5b4cf0;color:#fff;border-radius:12px;padding:10px 16px;font-weight:800;font-size:15px;cursor:pointer}.tpb .g{background:#eef0f6;color:#333}@media(max-width:520px){.tpf{grid-template-columns:1fr}}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜버 도구</span><h1>썸네일 글자 미리보기 — 작게 줄여도 읽힐까?</h1>' + '%%DATES%%'
       + '<p>썸네일은 휴대폰 목록에서 <b>손가락 두 마디만 한 크기</b>로 보여요. 배경 사진과 큰 글자를 넣고, 큰 화면·휴대폰·작은 칸 세 가지 크기로 한 번에 확인해 보세요. <b>사진은 서버로 올라가지 않고 이 기기 안에서만</b> 처리돼요.</p>'
       + '<div class="tpb"><label class="up" for="tpi">🖼 배경 사진 고르기</label><input id="tpi" type="file" accept="image/*" style="display:none"><button type="button" class="g" id="tpx">사진 빼기</button></div>'
       + '<div class="tpf"><div><label for="t1">큰 글자 1줄</label><input id="t1" type="text" maxlength="14" value="AI로 10분 만에"></div><div><label for="t2">큰 글자 2줄 (선택)</label><input id="t2" type="text" maxlength="14" value="쇼츠 완성"></div>'
       + '<div><label for="tc">글자 색</label><select id="tc"><option value="#ffffff">흰색</option><option value="#ffe14d">노란색</option><option value="#111111">검은색</option><option value="#ff4d4d">빨간색</option></select></div>'
       + '<div><label for="tpos">글자 위치</label><select id="tpos"><option value="l">왼쪽</option><option value="c">가운데</option><option value="r">오른쪽</option></select></div>'
       + '<div><label for="ts">글자 크기</label><input id="ts" type="range" min="80" max="220" value="150"></div><div><label for="tbg">사진 없을 때 배경</label><select id="tbg"><option value="#1d1b3a">남색</option><option value="#c2410c">주황</option><option value="#0f766e">청록</option><option value="#f4f4f5">밝은 회색</option></select></div></div>'
       + '<div class="tpv"><figure><figcaption>큰 화면 (16:9)</figcaption><img id="v1" alt="썸네일 큰 화면 미리보기" style="width:640px"></figure><figure><figcaption>휴대폰 목록 크기</figcaption><img id="v2" alt="썸네일 휴대폰 미리보기" style="width:320px"></figure><figure><figcaption>작은 칸 (옆 추천 영상 정도)</figcaption><img id="v3" alt="썸네일 작은 미리보기" style="width:168px"></figure></div>'
       + '<div class="tpb"><button type="button" id="tpd">PNG로 저장 (1280×720)</button></div>'
       + '<h2>읽히는 썸네일 체크</h2><ul><li>가장 작은 칸에서도 글자가 읽히나요? 안 읽히면 글자 수를 줄이세요(한 줄 8자 안팎).</li><li>글자와 배경 색이 확실히 대비되나요? 흰 글자 + 검은 테두리가 가장 무난해요.</li><li>오른쪽 아래는 영상 길이 표시가 덮을 수 있어요. 중요한 글자는 피하세요.</li><li>제목과 같은 말을 반복하기보다, 제목이 못 하는 말을 넣으세요.</li></ul>'
       + '<p>썸네일 배경 그림·아이디어를 AI로 만드는 순서 → <a href="/flow/youtube-thumbnail/">유튜브 썸네일 만들기 4단계</a> · <a href="/youtube/">유튜브 AI 센터</a></p>'
       + '''<script>(function(){var C=document.createElement('canvas');C.width=1280;C.height=720;var X=C.getContext('2d'),IMG=null,K='am_tp';
function g(i){return document.getElementById(i)}
function draw(){X.fillStyle=g('tbg').value;X.fillRect(0,0,1280,720);if(IMG){var r=Math.max(1280/IMG.width,720/IMG.height),w=IMG.width*r,h=IMG.height*r;X.drawImage(IMG,(1280-w)/2,(720-h)/2,w,h)}
var L=[g('t1').value,g('t2').value].filter(function(s){return s.trim()}),fs=+g('ts').value,col=g('tc').value,pos=g('tpos').value;X.font='900 '+fs+'px "Pretendard","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif';X.textBaseline='middle';X.lineJoin='round';
var x=pos==='l'?70:pos==='r'?1210:640;X.textAlign=pos==='l'?'left':pos==='r'?'right':'center';var lh=fs*1.15,y0=360-(L.length-1)*lh/2;
L.forEach(function(t,i){var y=y0+i*lh;X.lineWidth=Math.max(10,fs*0.14);X.strokeStyle=col==='#111111'?'#ffffff':'#000000';X.strokeText(t,x,y,1140);X.fillStyle=col;X.fillText(t,x,y,1140)});
var u=C.toDataURL('image/jpeg',0.9);['v1','v2','v3'].forEach(function(i){g(i).src=u});try{localStorage.setItem(K,JSON.stringify([g('t1').value,g('t2').value,g('tc').value,g('tpos').value,g('ts').value,g('tbg').value]))}catch(e){}}
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s)['t1','t2','tc','tpos','ts','tbg'].forEach(function(i,k){if(s[k]!==undefined&&s[k]!==null)g(i).value=s[k]})}catch(e){}
['t1','t2','tc','tpos','ts','tbg'].forEach(function(i){g(i).addEventListener('input',draw);g(i).addEventListener('change',draw)});
g('tpi').addEventListener('change',function(){var f=this.files&&this.files[0];if(!f)return;var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){IMG=im;draw()};im.src=rd.result};rd.readAsDataURL(f)});
g('tpx').onclick=function(){IMG=null;g('tpi').value='';draw()};
g('tpd').onclick=function(){var a=document.createElement('a');a.href=C.toDataURL('image/png');a.download='thumbnail-1280x720.png';document.body.appendChild(a);a.click();a.remove()};
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(draw);draw()})();</script>'''
       + GCSS)
page('/thumbnail-preview/', '유튜브 썸네일 글자 미리보기 - 작게 줄여도 읽힐까? 휴대폰·작은 칸 크기로 확인 (무료) | AI만렙',
     '배경 사진과 큰 글자를 넣으면 유튜브 썸네일이 큰 화면·휴대폰 목록·작은 추천 칸에서 어떻게 보이는지 한 번에 확인하고 1280×720 PNG로 저장해요. 사진은 서버로 올라가지 않아요.',
     '썸네일 미리보기', _tp, [('사진이 어디로 올라가나요?', '올라가지 않아요. 고른 사진은 이 기기의 브라우저 안에서만 그려지고, 저장 버튼을 누르면 내 기기로 바로 내려받아요.'),
                           ('썸네일 글자는 몇 자가 좋아요?', '정해진 규칙은 없지만, 휴대폰 목록과 작은 추천 칸에서도 읽히려면 한 줄 8자 안팎, 2줄 이내가 무난해요. 이 도구의 작은 칸 미리보기로 직접 확인해 보세요.')],
     '썸네일 글자 미리보기')
_put_ld('thumbnail-preview/index.html', [_crumb([('홈', '/'), ('썸네일 미리보기', '/thumbnail-preview/')])])
_addsm('/thumbnail-preview/')
for _fp in ('flow/youtube-thumbnail/index.html', 'how/thumbnail/index.html', 'task/thumbnail/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--TPV-->.*?<!--/TPV-->', '', _h, flags=re.S)
    if '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--TPV--><div class="box" style="margin:14px 0">🔍 만든 썸네일, 휴대폰에서 글자가 읽힐까? → <a href="/thumbnail-preview/"><b>썸네일 글자 미리보기 (무료, 사진은 기기 안에서만)</b></a></div><!--/TPV--><h2>자주 묻는 질문</h2>', 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('thumb preview ok')

# ── /script-length/ 대본 길이 계산기 (내 말하기 속도로, 쇼츠 3분 기준 확인) ──
_SAMPLE = '안녕하세요. 오늘은 인공지능으로 영상 대본을 쓰는 방법을 알려 드릴게요. 처음에는 주제를 한 문장으로 정하고, 보는 사람이 궁금해할 질문을 세 개쯤 적어 봐요. 그다음 질문마다 짧게 답을 달면 대본의 뼈대가 생겨요. 마지막으로 내 경험과 의견을 한두 문장씩 넣으면, 다른 영상과 다른 나만의 대본이 완성돼요.'
_sl = (CSS + PCSS + '<style>.slt{width:100%;box-sizing:border-box;min-height:170px;font-size:16px;line-height:1.6;padding:12px;border:1.5px solid #d9dcea;border-radius:14px;font-family:inherit}.slr{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.slr span{background:#eef0ff;color:#3b2fd0;border-radius:99px;padding:6px 12px;font-weight:800;font-size:14.5px}.slo{background:#1d1b3a;color:#fff;border-radius:14px;padding:14px 16px;margin:10px 0;line-height:1.7}.slo b{color:#ffd66b;font-size:1.15em}'
       '.slf{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}.slf label{display:block;font-size:14px;font-weight:700}.slf input{width:100%;box-sizing:border-box;font-size:17px;padding:9px 11px;border:1.5px solid #d9dcea;border-radius:12px;margin-top:4px}.sls{border:1px dashed #c9cce0;border-radius:14px;padding:12px 14px;margin:12px 0;background:#fafaff}.sls p.q{font-size:16.5px;line-height:1.75;margin:8px 0}.sls button{border:0;background:#5b4cf0;color:#fff;border-radius:12px;padding:9px 15px;font-weight:800;font-size:15px;cursor:pointer}@media(max-width:520px){.slf{grid-template-columns:1fr}}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜버 도구</span><h1>대본 길이 계산기 — 몇 분짜리 영상이 될까?</h1>' + '%%DATES%%'
       + '<p>대본을 붙여 넣으면 글자 수와 <b>내 말하기 속도로 읽었을 때의 길이</b>를 바로 계산해요. 말하는 속도는 사람마다 달라서, 아래 「내 속도 재기」로 한 번 맞춰 두면 정확해져요(이 기기에만 저장).</p>'
       + '<textarea class="slt" id="slx" placeholder="여기에 대본을 붙여 넣으세요."></textarea>'
       + '<div class="slr" id="slc"></div>'
       + '<div class="slf"><div><label for="slv">내 속도 (공백 뺀 글자 / 1분)</label><input id="slv" type="number" min="60" max="900" value="300"></div><div><label for="slg">목표 길이 (초, 선택)</label><input id="slg" type="number" min="5" placeholder="예: 60"></div></div>'
       + '<p class="small" style="color:#777;margin-top:-4px">처음 값 300은 예시예요. 「내 속도 재기」를 하면 내 속도로 바뀌어요.</p>'
       + '<div class="slo" id="slo">대본을 넣으면 계산돼요.</div>'
       + '<div class="sls"><b>⏱ 내 속도 재기</b><p class="small" style="color:#666;margin:4px 0">시작을 누르고 아래 글을 영상 찍을 때처럼 소리 내어 읽은 뒤 끝을 누르세요.</p><p class="q" id="slq">' + E(_SAMPLE) + '</p><button type="button" id="slb">시작</button> <span id="slm" class="small"></span></div>'
       + '<h2>알아 두면 좋은 기준</h2><ul><li>유튜브 쇼츠는 2024년 10월 15일부터 <b>최대 3분</b>까지 올릴 수 있어요(세로 또는 정사각형 화면). 1분이 넘는 쇼츠에 저작권 주장이 걸린 음악·영상이 있으면 막힐 수 있어요.</li><li>대본 길이는 말만 센 거예요. 화면만 보여 주는 구간·효과음 구간은 따로 더하세요.</li><li>쇼츠는 첫 1~2초 안에 관심을 잡아야 한다고 유튜브가 안내해요. 첫 문장을 가장 짧고 궁금하게 쓰세요.</li></ul>'
       + '<p class="src" style="font-size:13px;color:#777">출처: <a href="https://blog.youtube/intl/ko-kr/news-and-events/---/" rel="nofollow noopener" target="_blank">유튜브 공식 블로그 — 쇼츠 최대 3분</a> · <a href="https://www.youtube.com/yt/creators/ko/" rel="nofollow noopener" target="_blank">YouTube 크리에이터 안내</a></p>'
       + '<p>대본을 AI로 쓰는 순서 → <a href="/how/youtube-script/#kit">유튜브 대본 키트</a> · <a href="/how/shorts-script/#kit">쇼츠 대본 키트</a> · <a href="/youtube/">유튜브 AI 센터</a></p>'
       + '''<script>(function(){var K='am_sl';function g(i){return document.getElementById(i)}function f(n){return Math.round(n).toLocaleString('ko-KR')}function mmss(s){s=Math.round(s);return Math.floor(s/60)+'분 '+(s%60)+'초'}
var SAMPLE=g('slq').textContent.replace(/\\s/g,'').length;
function run(){var t=g('slx').value,c=t.replace(/\\s/g,'').length,ca=t.length,ss=(t.match(/[.!?…。]+|[다요죠까]\\s*\\n/g)||[]).length,v=+g('slv').value||300,gs=+g('slg').value||0;
try{localStorage.setItem(K,JSON.stringify({v:v,g:gs,t:t.slice(0,20000)}))}catch(e){}
g('slc').innerHTML='<span>공백 뺀 '+f(c)+'자</span><span>공백 포함 '+f(ca)+'자</span><span>문장 약 '+f(ss)+'개</span>';
if(!c){g('slo').innerHTML='대본을 넣으면 계산돼요.'+(gs?'<br>목표 '+mmss(gs)+'에 맞추려면 공백 뺀 약 <b>'+f(gs/60*v)+'자</b>':'');return}
var sec=c/v*60,h='예상 길이 <b>'+mmss(sec)+'</b> (내 속도 '+f(v)+'자/분 기준)';
h+=sec<=180?'<br>✅ 쇼츠(최대 3분)에 들어가요.':'<br>쇼츠로 올리려면 약 '+mmss(sec-180)+' 줄여야 해요(공백 뺀 약 '+f((sec-180)/60*v)+'자).';
if(gs){var d=sec-gs;h+='<br>목표 '+mmss(gs)+'까지 '+(d>0?'약 <b>'+f(d/60*v)+'자 줄이기</b>':'약 <b>'+f(-d/60*v)+'자 더 쓰기</b>')}g('slo').innerHTML=h}
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s){if(s.v)g('slv').value=s.v;if(s.g)g('slg').value=s.g;if(s.t)g('slx').value=s.t}}catch(e){}
['slx','slv','slg'].forEach(function(i){g(i).addEventListener('input',run)});
var T0=0;g('slb').onclick=function(){if(!T0){T0=Date.now();this.textContent='끝';g('slm').textContent='읽는 중…'}else{var m=(Date.now()-T0)/60000;T0=0;this.textContent='다시 재기';if(m<0.08){g('slm').textContent='너무 빨라요. 다시 읽어 보세요.';return}var v=Math.round(SAMPLE/m);g('slv').value=v;g('slm').textContent='내 속도: 1분에 약 '+v+'자로 맞췄어요.';run()}};run()})();</script>'''
       + GCSS)
page('/script-length/', '대본 길이 계산기 - 글자 수로 영상 몇 분? 내 말하기 속도로 쇼츠 3분 맞추기 (무료) | AI만렙',
     '유튜브·쇼츠 대본을 붙여 넣으면 글자 수와 내 말하기 속도로 읽었을 때 몇 분짜리 영상이 되는지 계산해요. 내 속도 재기, 쇼츠 3분 기준, 목표 길이에 맞춰 줄일 글자 수까지.',
     '대본 길이 계산기', _sl, [('대본 몇 글자면 1분이에요?', '말하는 속도는 사람마다 달라요. 이 도구의 「내 속도 재기」로 1분에 읽는 글자 수를 먼저 재면, 내 속도 기준으로 길이를 계산해 줘요.'),
                            ('쇼츠는 몇 분까지 올릴 수 있어요?', '2024년 10월 15일부터 세로 또는 정사각형 영상은 최대 3분까지 쇼츠로 올릴 수 있어요.')],
     '대본 길이 계산기')
_put_ld('script-length/index.html', [_crumb([('홈', '/'), ('대본 길이 계산기', '/script-length/')])])
_addsm('/script-length/')
for _fp in ('how/youtube-script/index.html', 'how/shorts-script/index.html', 'flow/youtube-shorts/index.html', 'flow/faceless-explainer/index.html', 'task/shorts/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--SLN-->.*?<!--/SLN-->', '', _h, flags=re.S)
    if '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--SLN--><div class="box" style="margin:14px 0">⏱ 이 대본, 읽으면 몇 분일까? → <a href="/script-length/"><b>대본 길이 계산기 (내 말하기 속도로)</b></a></div><!--/SLN--><h2>자주 묻는 질문</h2>', 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('script length ok')

# ── /upload-check/ 업로드 전 제목·설명란·챕터 검사기 ──
_uc = (CSS + PCSS + '<style>.ucf label{display:block;font-size:14px;font-weight:700;margin:10px 0 4px}.ucf input,.ucf textarea{width:100%;box-sizing:border-box;font-size:16px;padding:10px 12px;border:1.5px solid #d9dcea;border-radius:12px;font-family:inherit;line-height:1.55}.ucf textarea{min-height:200px}.ucn{font-size:13.5px;color:#666;margin-top:3px}.ucn.bad{color:#d92d20;font-weight:800}'
       '.ucr{border:1px solid #e6e8f2;border-radius:14px;padding:12px 14px;margin:12px 0;background:#fff}.ucr li{margin:3px 0}.ucr .ok{color:#1f9d55;font-weight:800}.ucr .no{color:#d92d20;font-weight:800}.uct{width:100%;border-collapse:collapse;font-size:14.5px}.uct td{padding:5px 6px;border-bottom:1px solid #eef0f6}.uct td:first-child{font-weight:800;white-space:nowrap}.uct td:last-child{color:#666;white-space:nowrap;text-align:right}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜버 도구</span><h1>업로드 전 검사기 — 제목·설명란·챕터 한 번에 확인</h1>' + '%%DATES%%'
       + '<p>올리기 전에 제목과 설명란을 붙여 넣으면 <b>글자 수</b>와 <b>챕터 타임코드 규칙</b>을 바로 검사해요. 챕터는 첫 줄이 00:00이고, 3개 이상, 시간 순서대로, 각 10초 이상이어야 유튜브에 표시돼요. 입력한 내용은 이 기기에만 저장돼요.</p>'
       + '<div class="ucf"><label for="uct">제목</label><input id="uct" type="text" placeholder="영상 제목"><div class="ucn" id="ucn1"></div>'
       + '<label for="ucd">설명란 (챕터 타임코드 포함)</label><textarea id="ucd" placeholder="00:00 시작\n01:20 준비물\n03:45 만드는 순서\n..."></textarea><div class="ucn" id="ucn2"></div>'
       + '<label for="ucl">영상 길이 (선택, 예: 12:30)</label><input id="ucl" type="text" inputmode="numeric" placeholder="분:초"></div>'
       + '<div class="ucr" id="ucr"></div>'
       + '<p class="src" style="font-size:13px;color:#777">챕터 규칙 출처: <a href="https://support.google.com/youtube/answer/9884579?hl=ko" rel="nofollow noopener" target="_blank">YouTube 고객센터 — 동영상 챕터</a>. 제목 100자·설명 5,000자는 유튜브 입력 칸의 한도예요.</p>'
       + '<p>자막으로 챕터·설명란을 AI에게 맡기는 순서 → <a href="/flow/youtube-upload-pack/">제목·설명란·챕터 정리 조합</a> · <a href="/youtube/">유튜브 AI 센터</a></p>'
       + '''<script>(function(){var K='am_uc';function g(i){return document.getElementById(i)}function E(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function sec(t){var p=t.split(':').map(Number);return p.length===3?p[0]*3600+p[1]*60+p[2]:p[0]*60+p[1]}function hms(s){var h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(x).padStart(2,'0')}
function run(){var t=g('uct').value,d=g('ucd').value,L=g('ucl').value.trim();try{localStorage.setItem(K,JSON.stringify([t,d,L]))}catch(e){}
var n1=[...t].length;g('ucn1').textContent=n1+' / 100자'+(/[<>]/.test(t)?' · < > 기호는 제목에 쓸 수 없어요':'');g('ucn1').className='ucn'+(n1>100||/[<>]/.test(t)?' bad':'');
var n2=[...d].length;g('ucn2').textContent=n2.toLocaleString('ko-KR')+' / 5,000자';g('ucn2').className='ucn'+(n2>5000?' bad':'');
var C=[];d.split('\\n').forEach(function(l){var m=l.match(/^\\s*[\\[(]?((?:\\d{1,2}:)?\\d{1,2}:\\d{2})[\\])]?\\s*[-–—·:]?\\s*(.*)$/);if(m)C.push({s:sec(m[1]),t:m[1],n:m[2].trim()})});
var out=[],ok=true;if(!C.length){g('ucr').innerHTML='<b>챕터</b><br>설명란에 「00:00 제목」 형식의 줄이 없어요. 챕터를 안 넣으면 유튜브가 자동 챕터를 만들 수도 있어요.';return}
function chk(c,msg){out.push('<li class="'+(c?'ok':'no')+'">'+(c?'✅ ':'❌ ')+msg+'</li>');if(!c)ok=false}
chk(C[0].s===0,'첫 타임코드가 00:00'+(C[0].s===0?'이에요':'이 아니에요 (지금 '+C[0].t+')'));
chk(C.length>=3,'챕터 '+C.length+'개'+(C.length>=3?'':' — 3개 이상이어야 해요'));
var asc=C.every(function(c,i){return!i||c.s>C[i-1].s});chk(asc,asc?'시간 순서대로예요':'시간 순서가 뒤바뀐 줄이 있어요');
var sh=C.filter(function(c,i){return i&&c.s-C[i-1].s<10}).map(function(c){return c.t});chk(!sh.length,sh.length?'10초보다 짧은 챕터: '+sh.join(', ')+' 바로 앞':'모든 챕터가 10초 이상이에요');
var len=0;if(/^\\d{1,2}(:\\d{2}){1,2}$/.test(L)){len=sec(L);var last=C[C.length-1];chk(len-last.s>=10,len-last.s>=10?'마지막 챕터도 10초 이상이에요':'마지막 챕터('+last.t+')가 영상 끝까지 10초가 안 돼요');var over=C.filter(function(c){return c.s>=len});if(over.length)chk(false,'영상 길이보다 뒤에 있는 타임코드: '+over.map(function(c){return c.t}).join(', '))}
var noName=C.filter(function(c){return!c.n}).length;if(noName)chk(false,'제목이 없는 타임코드 '+noName+'줄');
var rows=C.map(function(c,i){var nx=i<C.length-1?C[i+1].s:(len||0);return'<tr><td>'+E(c.t)+'</td><td>'+E(c.n||'(제목 없음)')+'</td><td>'+(nx>c.s?hms(nx-c.s):'')+'</td></tr>'}).join('');
g('ucr').innerHTML='<b>챕터 검사 '+(ok?'<span class="ok">통과 ✅</span>':'<span class="no">고칠 곳이 있어요</span>')+'</b><ul style="list-style:none;padding:0;margin:6px 0">'+out.join('')+'</ul><table class="uct">'+rows+'</table>'}
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s){g('uct').value=s[0]||'';g('ucd').value=s[1]||'';g('ucl').value=s[2]||''}}catch(e){}
['uct','ucd','ucl'].forEach(function(i){g(i).addEventListener('input',run)});run()})();</script>'''
       + GCSS)
page('/upload-check/', '유튜브 챕터 검사기·제목 글자 수 - 업로드 전 타임코드 규칙(00:00·3개·10초) 확인 (무료) | AI만렙',
     '유튜브 제목(100자)·설명란(5,000자) 글자 수와 챕터 타임코드 규칙(첫 줄 00:00, 3개 이상, 시간 순서, 각 10초 이상)을 붙여 넣기만 하면 바로 검사해요. 챕터별 길이까지.',
     '업로드 전 검사기', _uc, [('유튜브 챕터가 안 보여요. 왜 그래요?', '첫 타임코드가 00:00인지, 타임코드가 3개 이상인지, 시간 순서대로인지, 각 챕터가 10초 이상인지 확인하세요. 이 검사기에 설명란을 붙여 넣으면 어디가 문제인지 바로 알려 줘요.'),
                             ('유튜브 제목은 몇 자까지 돼요?', '제목은 100자, 설명란은 5,000자까지 들어가요. 다만 휴대폰 목록에서는 제목 앞부분만 보이니 중요한 말을 앞에 두세요.')],
     '업로드 전 검사기')
_put_ld('upload-check/index.html', [_crumb([('홈', '/'), ('업로드 전 검사기', '/upload-check/')])])
_addsm('/upload-check/')
for _fp in ('flow/youtube-upload-pack/index.html',):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--UCK-->.*?<!--/UCK-->', '', _h, flags=re.S)
    if '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--UCK--><div class="box" style="margin:14px 0">✅ 만든 챕터가 규칙에 맞는지 → <a href="/upload-check/"><b>업로드 전 검사기 (제목·설명란·챕터)</b></a></div><!--/UCK--><h2>자주 묻는 질문</h2>', 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('upload check ok')

# ── /hook-maker/ 쇼츠·영상 첫 문장(훅) 만들기 ──
_HOOKS = ['{t}, 처음이면 이것부터 보세요.', '{t} 할 때 제일 많이 하는 실수 하나.', '{t}, 1분 만에 끝내는 순서.', '{t} 전에 꼭 확인할 3가지.', '{t}, 돈 안 들이고 해 봤습니다.', '아직도 {t} 이렇게 하세요?',
          '{t}, 해 보니 생각과 달랐던 점.', '{t} 하기 전에 알았으면 좋았을 것.', '{t}, 이것만 바꿔도 달라져요.', '{t}, 초보와 고수의 차이 하나.', '{t}, 직접 비교해 봤습니다.', '{t}에서 아무도 말 안 해 주는 것.',
          '{t}, 오늘 바로 써먹는 방법.', '{t} 하다가 실패했던 이유.', '{t}, 딱 하나만 기억하세요.', '{t}, 이 순서로 하면 덜 헤매요.']
_hk = (CSS + PCSS + '<style>.hkf{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.hkf input{flex:1;min-width:200px;font-size:17px;padding:10px 12px;border:1.5px solid #d9dcea;border-radius:12px}.hkl{list-style:none;padding:0;margin:10px 0;display:grid;gap:8px}.hkl li{display:flex;gap:8px;align-items:center;justify-content:space-between;border:1px solid #e6e8f2;border-radius:12px;padding:10px 12px;background:#fff;font-size:16.5px;font-weight:700}'
       '.hkl button{flex:none;border:0;background:#eef0ff;color:#3b2fd0;border-radius:10px;padding:6px 10px;font-weight:800;cursor:pointer}.hka{display:inline-block;margin:6px 0;background:#5b4cf0;color:#fff;border-radius:12px;padding:10px 16px;font-weight:800;text-decoration:none}</style>'
       '<span class="meta" style="color:var(--brand);font-weight:700">📺 유튜버 도구</span><h1>쇼츠 첫 문장(훅) 만들기 — 주제만 넣으면 16개</h1>' + '%%DATES%%'
       + '<p>쇼츠는 처음 1~2초 안에 넘길지 말지가 정해진다고 유튜브가 안내해요. 주제를 넣으면 바로 쓸 수 있는 첫 문장 틀 16개를 만들어 줘요. 마음에 드는 걸 복사해서 <b>내 영상 내용에 맞게</b> 고쳐 쓰세요.</p>'
       + '<div class="hkf"><input id="hkt" type="text" maxlength="30" placeholder="주제 예: 캡컷 자막 넣기" value="AI로 썸네일 만들기"></div>'
       + '<ul class="hkl" id="hkl"></ul>'
       + '<a class="hka" id="hka" href="/vs/">⚔️ AI에게 내 영상에 맞는 훅 10개 더 받기</a>'
       + '<h2>훅을 쓸 때 지킬 것</h2><ul><li>첫 문장이 약속한 내용은 영상 안에서 꼭 보여 주세요. 내용과 다른 낚시 문장은 끝까지 보는 사람을 줄여요.</li><li>숫자(3가지, 1분)를 넣었다면 실제로 그 숫자대로 구성하세요.</li><li>같은 틀만 매번 쓰면 채널이 비슷해 보여요. 영상마다 바꾸고, 내 경험 한 줄을 붙이세요.</li></ul>'
       + '<p class="src" style="font-size:13px;color:#777">참고: <a href="https://www.youtube.com/yt/creators/ko/" rel="nofollow noopener" target="_blank">YouTube 크리에이터 안내 — 쇼츠는 처음 1~2초가 중요</a></p>'
       + '<p>대본 전체를 쓰려면 → <a href="/how/shorts-script/#kit">쇼츠 대본 키트</a> · <a href="/script-length/">대본 길이 계산기</a> · <a href="/youtube/">유튜브 AI 센터</a></p>'
       + '<script>(function(){var H=' + _js.dumps(_HOOKS, ensure_ascii=False) + ',K="am_hk";function g(i){return document.getElementById(i)}function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
         'function run(){var t=g("hkt").value.trim()||"내 주제";try{localStorage.setItem(K,t)}catch(e){}g("hkl").innerHTML=H.map(function(h){var s=h.replace("{t}",t);return"<li><span>"+E(s)+"</span><button type=\\"button\\" data-s=\\""+E(s)+"\\">복사</button></li>"}).join("");'
         'g("hkl").querySelectorAll("button").forEach(function(b){b.onclick=function(){var s=b.getAttribute("data-s");(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(function(){b.textContent="✓"},function(){prompt("복사하세요",s)})}});'
         'g("hka").href="/vs/?q="+encodeURIComponent("「"+t+"」 주제로 유튜브 쇼츠 첫 문장(훅) 10개를 만들어 줘. 15자 안팎, 영상에서 실제로 보여 줄 내용만 약속하고 과장·낚시는 빼 줘. 질문형·숫자형·반전형을 섞어 줘.")}'
         'try{var s=localStorage.getItem(K);if(s)g("hkt").value=s}catch(e){}g("hkt").addEventListener("input",run);run()})();</script>'
       + GCSS)
page('/hook-maker/', '쇼츠 첫 문장(훅) 만들기 - 주제만 넣으면 16개 · 유튜브 쇼츠 시작 멘트 (무료) | AI만렙',
     '유튜브 쇼츠·릴스 첫 문장(훅)을 주제만 넣으면 16개 만들어 줘요. 복사해서 내 영상에 맞게 고쳐 쓰고, AI에게 더 받아 볼 수도 있어요. 낚시 없이 끝까지 보게 만드는 훅 쓰는 법까지.',
     '훅 만들기', _hk, [('쇼츠 첫 문장이 왜 중요해요?', '쇼츠는 피드를 넘기는 사람이 처음 1~2초 안에 계속 볼지 정해요. 첫 문장이 영상에서 무엇을 보여 줄지 짧고 분명하게 알려 주면 끝까지 보는 사람이 늘어요.'),
                       ('여기 나온 문장을 그대로 써도 되나요?', '틀로 쓰되 내 영상 내용에 맞게 고쳐 쓰세요. 같은 틀만 반복하면 채널이 비슷해 보이고, 약속한 내용을 영상에서 꼭 보여 줘야 해요.')],
     '쇼츠 첫 문장(훅) 만들기')
_put_ld('hook-maker/index.html', [_crumb([('홈', '/'), ('훅 만들기', '/hook-maker/')])])
_addsm('/hook-maker/')
for _fp in ('how/shorts-script/index.html', 'flow/youtube-shorts/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--HKM-->.*?<!--/HKM-->', '', _h, flags=re.S)
    if '<h2>자주 묻는 질문</h2>' in _h:
        _h = _h.replace('<h2>자주 묻는 질문</h2>', '<!--HKM--><div class="box" style="margin:14px 0">🎣 첫 문장이 안 떠오를 때 → <a href="/hook-maker/"><b>쇼츠 첫 문장(훅) 만들기 — 주제만 넣으면 16개</b></a></div><!--/HKM--><h2>자주 묻는 질문</h2>', 1)
        open(_fp, 'w', encoding='utf-8').write(_h)
print('hook maker ok')

for _fp in ('for/youtuber/index.html', 'lists/youtube-kit/index.html'):
    try:
        _h = open(_fp, encoding='utf-8').read()
    except Exception:
        continue
    _h = re.sub(r'<!--YTT-->.*?<!--/YTT-->', '', _h, flags=re.S)
    _m = re.search(r'<!--/YTH-->', _h)
    if _m:
        _h = _h[:_m.end()] + '<!--YTT--><div class="box" style="margin:8px 0 14px"><b>🧰 유튜버 무료 도구</b> · ' + ' · '.join('<a href="%s">%s</a>' % (u, t.split(' ', 1)[1]) for u, t in _YTT) + '</div><!--/YTT-->' + _h[_m.end():]
        open(_fp, 'w', encoding='utf-8').write(_h)
print('yt tools box ok')

# ── 첫 화면 메인 목록 (해외 1등식): 검색 바로 아래 탭 목록 + 오른쪽 사이드바 ──
def _tf_row(t, i=None):
    _tk = tasks_of(t)
    lp = low_price(t['s']) if price_date(t['s']) else ''
    nw = t['add'] and (TODAY_D - datetime.date.fromisoformat(t['add'])).days <= 3
    chips = ''.join('<a class="c t" href="/task/%s/">%s</a>' % (k, E(TASKS[k][0])) for k in _tk[:1])
    chips += '<span class="c %s">%s</span>' % (FCLS[t['fr']], FREE[t['fr']])
    if t['ko'] == 'Y':
        chips += '<span class="c">한국어 잘 됨</span>'
    if lp:
        chips += '<span class="c">💰 %s부터</span>' % E(lp)
    if t['s'] in USERS:
        chips = '<span class="c u">🇰🇷 한 달 %s</span>' % E(USERS[t['s']][0]) + chips
    return ('<li class="tr"><a class="ti" href="/tool/%s/" style="background:%s" aria-hidden="true" tabindex="-1">%s</a><div class="tb"><div class="th"><a class="tn" href="/tool/%s/">%s</a>%s%s</div>'
            '<p class="td">%s</p><div class="tc">%s</div></div><div class="ta"><button class="sv" data-sv="%s" aria-label="%s 보관함에 저장">☆</button><a class="go" href="/go/%s/" target="_blank" rel="nofollow noopener">써 보기 ↗</a></div></li>'
            % (t['s'], color(t['s']), E(t['n'][:1]), t['s'], E(t['n']), '<span class="nw">NEW</span>' if nw else '', '<span class="kr">국산</span>' if t['nat'] == '한국' else '',
               E(t['d']), chips, t['s'], E(t['n']), t['s']))
_tf_live = [t for t in LIVE if not t['st'].startswith('서비스 종료')]
_tf_new = sorted(_tf_live, key=lambda t: (t['add'] or '', t['s']), reverse=True)[:8]
_tf_free = [t for t in _tf_live if t['fr'] == 'Y' and t['ko'] == 'Y'][:8]
_tf_kr = sorted([t for t in _tf_live if t['nat'] == '한국'], key=lambda t: (t['add'] or ''), reverse=True)[:8]
_tf_hot = rank(_tf_live)[:8]
_TFT = [('hot', '🔥 많이 쓰는 AI', _tf_hot, '/popular/', '인기 AI 전체'), ('new', '🆕 새로 나온 AI', _tf_new, '/new/', '새로 들어온 AI 전체'),
        ('free', '🆓 무료 · 한국어', _tf_free, '/free/', '무료 AI 전체'), ('kr', '🇰🇷 국산 AI', _tf_kr, '/lists/korean-made/', '국산 AI 전체')]
_top_tasks = [k for k in ('ppt', 'subtitle', 'image', 'translate', 'shorts', 'meeting', 'excel', 'tts', 'blog', 'video', 'resume', 'song') if k in TASKS]
_TFB = ('<!--TFEED--><section class="tfx" aria-label="AI 목록"><style>'
        '.tfx{max-width:1100px;margin:18px auto 22px;padding:0 16px}.tfg{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:18px;align-items:start}@media(max-width:900px){.tfg{grid-template-columns:minmax(0,1fr)}}.tfm,.tfs{min-width:0}'
        '.tfm{background:#fff;border:1px solid #e6e8f2;border-radius:18px;padding:6px 14px 12px;color:#1d1d2b}.tfn{display:flex;gap:4px;overflow-x:auto;border-bottom:1px solid #eef0f6;margin:0 -14px;padding:8px 10px 0}'
        '.tfn button{flex:none;border:0;background:none;font:inherit;font-weight:800;font-size:15px;color:#777;padding:9px 12px;border-bottom:3px solid transparent;cursor:pointer}.tfn button.on{color:#5b4cf0;border-bottom-color:#5b4cf0}'
        '.tfx .tfl{list-style:none;margin:0;padding:0}.tfx .tr{display:flex;gap:12px;align-items:flex-start;padding:13px 0;border-bottom:1px solid #f0f1f7}.tfx .tr:last-child{border-bottom:0}'
        '.tfx .ti{flex:none;width:44px;height:44px;border-radius:12px;color:#fff;font-weight:900;font-size:19px;display:flex;align-items:center;justify-content:center;text-decoration:none}'
        '.tfx .tb{flex:1;min-width:0}.tfx .th{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.tfx .tn{font-weight:800;font-size:17px;color:#1d1d2b;text-decoration:none;overflow-wrap:anywhere;min-width:0}.tfx .tn:hover{color:#5b4cf0}'
        '.tfx .nw,.tfx .kr{font-size:11px;font-weight:900;border-radius:6px;padding:2px 6px}.tfx .nw{background:#5b4cf0;color:#fff}.tfx .kr{background:#e8f4ff;color:#1565c0}'
        '.tfx .td{margin:3px 0 6px;color:#555;font-size:14.5px;line-height:1.5;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}'
        '.tfx .tc{display:flex;gap:5px;flex-wrap:wrap}.tfx .tc .c{font-size:12.5px;border-radius:99px;padding:3px 9px;background:#f3f4f8;color:#444;text-decoration:none;white-space:nowrap}.tfx .tc .c.t{background:#efedff;color:#4b3fd0;font-weight:700}.tfx .tc .c.u{background:#111827;color:#fff;font-weight:700}.tfx .tc .c.f{background:#e6f6ec;color:#17803d}.tfx .tc .c.l{background:#fff5e0;color:#9a6200}.tfx .tc .c.p{background:#fdecec;color:#b42318}'
        '.tfx .ta{flex:none;display:flex;flex-direction:column;align-items:flex-end;gap:6px}.tfx .ta .sv{border:1px solid #e1e3ee;background:#fff;border-radius:10px;width:34px;height:32px;cursor:pointer;font-size:16px}'
        '.tfx .ta .go{font-size:13px;font-weight:800;color:#fff;background:#5b4cf0;border-radius:10px;padding:7px 10px;text-decoration:none;white-space:nowrap}'
        '.tfx .tfa{display:block;text-align:center;font-weight:800;color:#5b4cf0;text-decoration:none;padding:10px 0 2px}'
        '.tfs{display:grid;gap:12px}.tfs>div{background:#fff;border:1px solid #e6e8f2;border-radius:16px;padding:12px 14px;color:#1d1d2b}.tfs h3{margin:0 0 8px;font-size:16px}'
        '.tfs ul{list-style:none;margin:0;padding:0}.tfs li{padding:5px 0;border-bottom:1px solid #f3f4f8;font-size:14.5px}.tfs li:last-child{border-bottom:0}.tfs a{color:#1d1d2b;text-decoration:none}.tfs a:hover{color:#5b4cf0}'
        '.tfs .nl{background:linear-gradient(135deg,#5b4cf0,#7c3aed);color:#fff;border:0}.tfs .nl a.b{display:inline-block;margin-top:8px;background:#fff;color:#5b4cf0;font-weight:800;border-radius:10px;padding:8px 12px}'
        '@media(max-width:900px){.tfs .tyt{display:none}}@media(max-width:520px){.tfx{padding:0}.tfm{padding:4px 10px 10px}.tfn{margin:0 -10px}.tfx .tr{display:grid;grid-template-columns:40px minmax(0,1fr);column-gap:10px}.tfx .ti{width:40px;height:40px}.tfx .ta{grid-column:2;flex-direction:row;align-items:center;margin-top:6px}.tfx .ta .go{padding:6px 10px;font-size:13px}.tfx .ta .sv{height:30px}}'
        '</style><div class="tfg"><div class="tfm"><div class="tfn" role="tablist">'
        + ''.join('<button type="button" role="tab" data-t="%s"%s>%s</button>' % (k, ' class="on" aria-selected="true"' if i == 0 else ' aria-selected="false"', n) for i, (k, n, L, u, ut) in enumerate(_TFT))
        + '</div>'
        + ''.join('<div class="tfp" data-p="%s"%s><ol class="tfl">%s</ol><a class="tfa" href="%s">%s →</a></div>' % (k, '' if i == 0 else ' hidden', ''.join(_tf_row(t) for t in L) if L else '<li class="tr">불러오는 중…</li>', u, ut) for i, (k, n, L, u, ut) in enumerate(_TFT))
        + '</div><aside class="tfs">'
        + '<div class="nl"><h3>📮 매주 새로 나온 AI 3분 요약</h3><p style="margin:0;font-size:14px;opacity:.92">새 AI · 요금 변경 · 무료 혜택만 골라 보내 드려요.</p><a class="b" href="/newsletter/">무료로 받아 보기</a></div>'
        + '<div><h3>🔎 많이 찾는 할 일</h3><ul>' + ''.join('<li><a href="/task/%s/">%s %s</a></li>' % (k, TASKS[k][2], E(TASKS[k][0])) for k in _top_tasks[:8]) + '</ul><a class="tfa" href="/tasks/" style="padding-top:6px">할 일 %d가지 전체 →</a></div>' % len(TASKS)
        + '<div class="tyt"><h3>📺 유튜버 도구</h3><ul><li><a href="/youtube-monetization-check/">💰 수익 창출 조건 계산기</a></li><li><a href="/hook-maker/">🎣 쇼츠 첫 문장 만들기</a></li><li><a href="/script-length/">⏱ 대본 길이 계산기</a></li><li><a href="/thumbnail-preview/">🖼 썸네일 글자 미리보기</a></li><li><a href="/youtube/">🎬 유튜브 AI 센터</a></li></ul></div>'
        + '<div><h3>⚖️ 많이 보는 비교</h3><ul><li><a href="/vs/chatgpt-vs-gemini/">챗GPT vs 제미나이</a></li><li><a href="/vs/chatgpt-vs-claude/">챗GPT vs 클로드</a></li><li><a href="/vs/capcut-vs-vrew/">캡컷 vs 브루</a></li><li><a href="/vs/canva-vs-miricanvas/">캔바 vs 미리캔버스</a></li><li><a href="/vs/suno-vs-udio/">수노 vs 유디오</a></li></ul></div>'
        + '</aside></div>'
        + '<script>(function(){var R=document.querySelector(".tfx");if(!R)return;var done=false;'
          'R.querySelectorAll(".tfn button").forEach(function(b){b.onclick=function(){R.querySelectorAll(".tfn button").forEach(function(x){x.classList.toggle("on",x===b);x.setAttribute("aria-selected",x===b)});'
          'R.querySelectorAll(".tfp").forEach(function(p){p.hidden=p.dataset.p!==b.dataset.t});if(b.dataset.t==="pop"&&!done){done=true;pop()}}});'
          'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
          'function pop(){var B="https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/views/",n=Math.floor((Date.now()+324e5)/864e5),ds=[];for(var i=0;i<7;i++)ds.push(new Date((n-i)*864e5).toISOString().slice(0,10));'
          'Promise.all([fetch("/assets/ai-index.json").then(function(r){return r.json()})].concat(ds.map(function(d){return fetch(B+d+".json").then(function(r){return r.ok?r.json():null}).catch(function(){return null})}))).then(function(X){var I=X[0],wk={};'
          'X.slice(1).forEach(function(m){if(!m)return;Object.keys(m).forEach(function(s){if(I[s]&&typeof m[s]==="number")wk[s]=(wk[s]||0)+m[s]})});var L=Object.keys(wk).sort(function(a,b){return wk[b]-wk[a]}).slice(0,8);'
          'var F={"Y":["f","무료로 시작"],"L":["l","무료 맛보기"],"N":["p","유료"]};var o=R.querySelector(\'.tfp[data-p="pop"] .tfl\');'
          'o.innerHTML=L.length?L.map(function(s){var t=I[s],f=F[t[3]]||F.L;return\'<li class="tr"><a class="ti" href="/tool/\'+s+\'/" style="background:\'+t[6]+\'" aria-hidden="true" tabindex="-1">\'+esc(t[0].charAt(0))+\'</a><div class="tb"><div class="th"><a class="tn" href="/tool/\'+s+\'/">\'+esc(t[0])+\'</a>\'+(t[5]==="한국"?\'<span class="kr">국산</span>\':"")+\'</div><p class="td">\'+esc(t[2])+\'</p><div class="tc"><span class="c \'+f[0]+\'">\'+f[1]+\'</span><span class="c">이번 주 조회 \'+wk[s]+\'</span></div></div><div class="ta"><a class="go" href="/go/\'+s+\'/" target="_blank" rel="nofollow noopener">써 보기 ↗</a></div></li>\'}).join(""):\'<li class="tr">조회 기록이 쌓이는 중이에요.</li>\'})}'
          'try{var S=JSON.parse(localStorage.getItem("am_saved")||"[]");R.querySelectorAll(".sv").forEach(function(b){if(S.indexOf(b.dataset.sv)>=0)b.textContent="★";b.addEventListener("click",function(){var S2;try{S2=JSON.parse(localStorage.getItem("am_saved")||"[]")}catch(e){S2=[]}var k=b.dataset.sv,i=S2.indexOf(k);if(i>=0)S2.splice(i,1);else S2.push(k);try{localStorage.setItem("am_saved",JSON.stringify(S2))}catch(e){}b.textContent=i>=0?"☆":"★"})})}catch(e){}'
          '})();</script></section><!--/TFEED-->')
_hh = open('index.html', encoding='utf-8').read()
_hh = re.sub(r'<!--TFEED-->.*?<!--/TFEED-->', '', _hh, flags=re.S)
if '<!--CNT-->' in _hh:
    _hh = _hh.replace('<!--CNT-->', _TFB + '<!--CNT-->', 1)
open('index.html', 'w', encoding='utf-8').write(_hh)
print('home feed ok', len(_tf_new), len(_tf_free), len(_tf_kr))
