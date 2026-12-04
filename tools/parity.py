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
       + '<p class="chips" id="clist">' + ''.join('<a href="/tool/%s/" data-k="%s">%s<i>%s</i></a>' % (CO_T[c][0]['s'], E((c + ' ' + CO_T[c][0]['n']).lower()), E(c), E(' · ' + CO_T[c][0]['n'])) for c in _one) + '</p>'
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
