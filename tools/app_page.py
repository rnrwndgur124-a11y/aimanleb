# /app/ 「AI만렙 — 내가 쓸 AI 찾기」 설치형 웹앱. taaft.py 안에서 exec로 실행(같은 전역 변수 사용).
# 회장님 지시 2026-12-08: 내가 쓸 AI 찾기 앱 + AI 뉴스 + 더보기, 홈페이지와 연계.
_ap_tools = {}
for _k in TASKS:
    _L = rank([t for t in LIVE if _k in t['tasks']])[:6]
    _ap_tools[_k] = [x['s'] for x in _L]
_ap_r5 = {}
for _r in ROLES:
    _seen = []
    for _k in _r[4]:
        for _x in _ap_tools.get(_k, [])[:2]:
            if _x not in _seen:
                _seen.append(_x)
    _ap_r5[_r[0]] = _seen[:5]
from pros import PROS as _PROS
from devices import DEVICES as _DEV, CP as _CP, CP_NOTE as _CPN
_ap_used = sorted({s for v in _ap_tools.values() for s in v} | {i[0] for _p in _PROS for i in _p['items']})
_ap_T = {t['s']: t for t in LIVE}
_AP_BIG = ('OpenAI', 'Google', '구글', 'Anthropic', 'Meta', '메타', 'Microsoft', '마이크로소프트', '네이버', 'NAVER', 'Naver', '카카오', 'Kakao', '삼성', 'Samsung', 'LG', 'SK', 'Apple', '애플', 'Amazon', '아마존', 'NVIDIA', '엔비디아', 'xAI', 'Adobe', '어도비', 'ByteDance', '바이트댄스', 'Alibaba', '알리바바', 'Mistral', 'DeepSeek', 'Perplexity', 'Canva', 'Notion', 'Figma', 'GitHub', 'Runway', 'ElevenLabs', 'Midjourney', 'Tencent', '텐센트', 'KT', '업스테이지', 'Upstage', '뤼튼')
def _ap_new14():
    _c = (TODAY_D - datetime.timedelta(days=3)).isoformat()
    return [t for t in LIVE if (t.get('add') or '') >= _c and not t['st']]
def _ap_hot():
    def sc(t):
        big = any(b.lower() in (t.get('co') or '').lower() for b in _AP_BIG)
        return (not big, pop_tier(t['s']), t['ko'] != 'Y', {'Y': 0, 'L': 1, 'N': 2}[t['fr']], t['nat'] != '한국', '' if not t.get('add') else ''.join(chr(255 - ord(c)) for c in t['add']))
    return sorted(_ap_new14(), key=sc)
def _ap_mini(L):
    return [[t['s'], t['n'].split(' (')[0], (t['url'].split('/')[2] if t['url'].startswith('http') and 'apps.apple.com' not in t['url'] else ''), t['fr'], t['ko'], t['d'][:34], t.get('co', '')] for t in L]
_APP = {
    'tasks': {k: [TASKS[k][0], TASKS[k][2]] for k in TASKS if _ap_tools.get(k)},
    'tt': {k: v for k, v in _ap_tools.items() if v},
    'ai': {s: [_ap_T[s]['n'], FREE.get(_ap_T[s]['fr'], ''), KO.get(_ap_T[s]['ko'], ''), (PRICE[s][1][1] if s in PRICE and len(PRICE[s]) > 1 else ''), _ap_T[s]['url'], _ap_T[s]['d'][:70],
               __import__('hashlib').md5(repr((_ap_T[s]['d'], _ap_T[s]['st'], PRICE.get(s), _ap_T[s]['fr'])).encode()).hexdigest()[:8]] for s in _ap_used},
    'roles': [[r[0], r[1], r[2], r[3], [k for k in r[4] if k in _ap_tools and _ap_tools[k]],
               (ROLE_ED.get(r[0], {}).get('ask') or [])[1:2], ROLE_ED.get(r[0], {}).get('why') or [], _ap_r5[r[0]]] for r in ROLES],
    'pros': [[p['k'], p['n'], p['who'], p['when'], p['sum'], p['items'], p['tip'], p['src']] for p in _PROS],
    'dev': [[d['k'], d['c'], d['n'], d['m'], d['ai'], d['do'], d['kr'], d['p'], d['note'], d['t'] if d['t'] in _ap_T else '', d['src']] for d in _DEV],


    'pl': {k: plans_for(k) for k in list(PRICE) + list(PLAN_ALIAS) if k in _ap_T and plans_for(k)},
    'nw': [[t['s'], t['n'].split(' (')[0], t['add'], t['tasks'][:6], t['d'][:50]] for t in sorted([t for t in LIVE if t.get('add')], key=lambda t: t['add'], reverse=True)[:60]],
    'rv': {k: v for k, v in REVIEWS.items() if v},
    'ev': [[e[0], e[1], e[2], e[8]] for e in sorted([e for e in EVENTS if e[1] >= TODAY], key=lambda e: e[0])[:12]],
    'dl': [[d[0], d[1][:40], d[3]] for d in DEALS if d[3] and d[3][:10] >= TODAY][:12],
    'yt': [list(v) for v in __import__('success_videos').VIDEOS],
    'ytc': __import__('success_videos').CHANNEL,
    'st': {'n': len(LIVE), 'fy': len([t for t in LIVE if t['fr'] == 'Y']), 'f': len([t for t in LIVE if t['fr'] in ('Y', 'L')]), 'k': len([t for t in LIVE if t['ko'] == 'Y']),
           'd': [len([t for t in LIVE if t.get('add') == (TODAY_D - datetime.timedelta(days=i)).isoformat()]) for i in range(13, -1, -1)],
           'td': _ap_mini([t for t in LIVE if t.get('add') == TODAY][:8]),
           'yd': _ap_mini([t for t in LIVE if t.get('add') == (TODAY_D - datetime.timedelta(days=1)).isoformat()][:8]),
           'h': _ap_mini(_ap_hot()[:5]),
           'fn': _ap_mini([t for t in sorted(_ap_new14(), key=lambda t: t['add'], reverse=True) if t['fr'] == 'Y'][:6])},
    'news': [{'t': n.get('title', ''), 'b': n.get('body', ''), 'w': n.get('why', ''), 'd': n.get('date', ''), 's': n.get('src', ''), 'u': n.get('url', ''), 'c': n.get('cat', '')}
             for n in json.load(open('news/items.json', encoding='utf-8'))[:12]],
}
os.makedirs('app', exist_ok=True)
json.dump(_APP, open('assets/app.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump({
    'name': 'AI만렙 — 내가 쓸 AI 찾기', 'short_name': 'AI만렙',
    'description': '내 직업·할 일에 맞는 AI 찾기, 바로 쓰는 요청문, 오늘의 AI 뉴스',
    'start_url': '/app/?src=pwa', 'scope': '/', 'display': 'standalone', 'background_color': '#10131b', 'theme_color': '#10131b', 'lang': 'ko',
    'icons': [{'src': '/assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'}, {'src': '/assets/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
    'shortcuts': [{'name': 'AI 찾기', 'url': '/app/#find'}, {'name': 'AI 뉴스', 'url': '/app/#news'}],
}, open('app/manifest.webmanifest', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

exec(open(os.path.join(HERE, 'app_ui.py'), encoding='utf-8').read())
page('/app/', 'AI만렙 앱 — 내가 쓸 AI 찾기 · 직업별 AI · 오늘의 AI 뉴스', '하고 싶은 일이나 내 직업을 고르면 맞는 AI와 바로 쓰는 요청문을 보여 주는 무료 앱. 오늘의 AI 뉴스 3줄 요약까지 홈 화면에 설치해 쓰세요.',
     '📱 AI만렙 앱', _ap_body,
     [('AI만렙 앱은 무료예요?', '네, 무료예요. 홈 화면에 설치해도 돈이 들지 않아요. 앱에서 소개하는 각 AI의 요금은 AI마다 달라요.'),
      ('앱과 홈페이지는 뭐가 달라요?', '같은 데이터예요. 앱은 「내 직업」을 기억해 두고 바로 맞는 AI와 뉴스를 보여 주는 게 달라요. 자세한 내용과 후기는 홈페이지 상세 페이지로 이어져요.')],
     'AI만렙 앱')
_h = open('app/index.html', encoding='utf-8').read()
_h = _h.replace('<link rel="manifest" href="/manifest.webmanifest">', '<link rel="manifest" href="/app/manifest.webmanifest">')
if '/app/manifest.webmanifest' not in _h:
    _h = _h.replace('</head>', '<link rel="manifest" href="/app/manifest.webmanifest"></head>', 1)
open('app/index.html', 'w', encoding='utf-8').write(_h)
_sm = open('sitemap.xml').read()
if '/app/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/app/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))
print('app ok', len(_APP['roles']), len(_APP['tt']), len(_APP['ai']), len(_APP['news']))

# /pros/ 「AI 대가들은 뭘 쓸까」 — 앱과 같은 데이터(tools/pros.py), 본인이 밝힌 것만 + 출처
_pb = ['<h1>AI 대가들은 뭘 쓸까</h1><p>AI를 만들거나 가장 많이 연구하는 사람들은 실제로 어떤 AI를 쓸까요? 본인이 인터뷰 · 영상 · 글에서 <b>직접 밝힌 것만</b> 모아 출처와 날짜를 달았어요. 말한 시점 이후 바뀌었을 수 있으니 날짜를 같이 보세요.</p>%%DATES%%',
       '<p><a class="btn" href="/app/#pro">📱 앱에서 보고 내 조합과 비교하기</a></p>']
for _p in _PROS:
    _pb.append('<h2>%s — %s</h2><p class="small" style="color:#666">%s</p><p>%s</p>' % (E(_p['n']), E(_p['who']), E(_p['when']), E(_p['sum'])))
    _pb.append('<table><tr><th>AI</th><th>어디에 쓰나</th></tr>' + ''.join('<tr><td><a href="/tool/%s/">%s</a></td><td>%s</td></tr>' % (s, E(_ap_T[s]['n']), E(u)) for s, u in _p['items']) + '</table>')
    _pb.append('<p><b>따라 해 볼 점</b> · %s</p><p class="small">출처: %s</p>' % (E(_p['tip']), ' · '.join('<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (E(u), E(t)) for t, u in _p['src'])))
from collections import Counter as _Cn
_pc = _Cn(s for _p in _PROS for s, u in _p['items'])
_pb.append('<h2>정리: 대가들이 겹쳐서 쓰는 AI</h2><p>' + ', '.join('%s(%d명)' % (E(_ap_T[s]['n']), c) for s, c in _pc.most_common() if c > 1) + '을(를) 두 명 이상이 함께 꼽았어요. 공통점은 <b>AI 하나만 쓰지 않고, 일마다 잘하는 AI를 골라 쓴다</b>는 점이에요. 같은 질문을 여러 AI에 물어 비교하거나, 검색은 검색에 강한 AI로, 코딩은 코딩 도구로 나눠 써요.</p>')
_pb.append('<p>내 일에 맞는 조합은 <a href="/find/">나한테 맞는 AI 찾기</a>나 <a href="/app/#job">앱의 직업별 AI 추천</a>에서 바로 볼 수 있어요. AI만렙 이용자들이 실제로 많이 쓰는 AI는 <a href="/app/#pop">앱의 「사람들이 많이 쓰는 AI」</a>에서 실시간으로 볼 수 있어요.</p>')
page('/pros/', 'AI 대가들은 뭘 쓸까 — 젠슨 황 · 카파시 · 몰릭이 직접 밝힌 AI 조합', '엔비디아 젠슨 황, 안드레이 카파시, 와튼스쿨 이선 몰릭, 사이먼 윌리슨이 인터뷰 · 영상 · 글에서 직접 밝힌 AI 사용법을 출처와 함께 정리했어요.',
     'AI 대가들은 뭘 쓸까', ''.join(_pb),
     [('여기 나온 정보는 어디서 왔어요?', '각 사람이 인터뷰 · 영상 · 블로그에서 직접 말한 내용만 정리했고, 아래에 출처 링크와 날짜를 달았어요. 추측이나 소문은 넣지 않아요.'),
      ('대가들이 쓰는 AI를 따라 쓰면 좋아요?', '출발점으로는 좋아요. 다만 이분들도 일마다 AI를 나눠 쓰니, 내 일에 맞는지는 무료 요금제로 먼저 써 보고 정하세요.')],
     'AI 대가들은 뭘 쓸까')
_sm = open('sitemap.xml').read()
if '/pros/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/pros/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))

# /devices/ 「AI 기기」 — 안경 · 시계 · 반지 · 녹음기 · 헤드셋 (tools/devices.py)
_db = ['<h1>AI 기기 총정리 — 안경 · 시계 · 반지 · 녹음기</h1><p>AI가 스마트폰 밖으로 나오고 있어요. 안경이 눈앞을 보고 답하고, 시계와 반지가 몸 상태를 읽고, 녹음기가 회의를 받아 적어 요약해요. 국내에서 살 수 있거나 출시가 확정된 AI 기기를 <b>제조사 발표와 공식 판매 페이지로 확인한 정보만</b> 모았어요.</p>%%DATES%%',
       '<p><a class="btn" href="/app/#dev">📱 앱에서 보기 · 토론방에서 물어보기</a></p>',
       '<p class="small" style="color:#888;font-size:12px">' + E(_CPN) + '</p>',
       '<table><tr><th>기기</th><th>가격(발표 기준)</th></tr>' + ''.join('<tr><td><a href="#%s">%s</a><br><span class="small" style="color:#888">%s · %s</span></td><td>%s</td></tr>' % (d['k'], E(d['n']), E(d['c']), E(d['ai'].split(' (')[0]), E((d['p'] or '공식 사이트 확인').split(' (')[0])) for d in _DEV) + '</table>']
for _c in list(dict.fromkeys(d['c'] for d in _DEV)):  # 12/11: 데이터에 있는 분류 전부(전엔 일부 분류가 빠져 6개 기기가 안 보였음)
    _L = [d for d in _DEV if d['c'] == _c]
    if not _L:
        continue
    _db.append('<h2>%s</h2>' % E(_c))
    for d in _L:
        _db.append('<h3 id="%s">%s</h3><dl class="kv"><dt>만든 곳</dt><dd>%s</dd><dt>들어 있는 AI</dt><dd>%s%s</dd><dt>할 수 있는 일</dt><dd>%s</dd><dt>국내 출시</dt><dd>%s</dd><dt>가격</dt><dd>%s</dd></dl><p>%s</p><p class="small">출처: %s</p>%s' % (
            d['k'], E(d['n']), E(d['m']), E(d['ai']), (' · <a href="/tool/%s/" style="white-space:nowrap">AI 자세히</a>' % d['t']) if d['t'] in _ap_T else '', E(d['do']), E(d['kr']), E(d['p'] or '공식 사이트에서 확인하세요'), E(d['note']),
            ' · '.join('<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (E(u), E(t)) for t, u in d['src']),
            ('<p><a href="%s" target="_blank" rel="sponsored noopener nofollow" style="display:inline-block;background:#f5b301!important;color:#111!important;font-weight:800;padding:11px 18px;border-radius:12px;text-decoration:none;border:0!important">🛒 쿠팡에서 지금 가격 보기</a></p>' % E(_CP[d['k']])) if d['k'] in _CP else ''))
_db.append('<h2>사기 전에 꼭 볼 것</h2><ul><li><b>폰과 맞는지</b>: 안경 · 시계 · 반지는 대부분 특정 폰(갤럭시, 아이폰)과 연결해야 기능이 다 돼요.</li><li><b>구독료</b>: 녹음기처럼 기기값 말고 매달 AI 요금이 따로 드는 제품이 있어요.</li><li><b>촬영 · 녹음 예절</b>: 카메라 안경과 녹음기는 상대가 알 수 있게 쓰세요. 시험장 등 반입이 금지된 곳도 있어요.</li><li><b>가격 변동</b>: 출시 뒤 할인 · 통신사 결합으로 실제 가격이 달라질 수 있어요. 위 가격은 발표 기준이에요.</li></ul>')
page('/devices/', 'AI 기기 총정리 — AI 안경 · 시계 · 반지 · 이어폰 · 녹음기 가격과 기능 (2026)', '삼성 인텔리전트 아이웨어, 레이밴 메타, 갤럭시 워치9 · 링, 플라우드 AI 녹음기, 갤럭시 XR까지 국내에서 살 수 있는 AI 기기의 기능과 가격을 공식 발표 기준으로 정리했어요.',
     'AI 기기', ''.join(_db),
     [('AI 안경은 뭘 할 수 있어요?', '안경에 달린 카메라 · 마이크로 눈앞 사물에 대해 묻고, 외국어를 번역하고, 길 안내를 받을 수 있어요. 지금 나온 제품은 대부분 화면 없이 소리로 답해 줘요.'),
      ('가격 정보는 믿을 만해요?', '제조사 발표나 공식 판매 페이지, 그 발표를 전한 기사로 확인한 가격만 적었어요. 확인 안 된 가격은 비워 두고 공식 사이트로 안내해요.')],
     'AI 기기')
_sm = open('sitemap.xml').read()
if '/devices/<' not in _sm:
    open('sitemap.xml', 'w').write(_sm.replace('</urlset>', '<url><loc>https://aimanleb.com/devices/</loc><lastmod>%s</lastmod></url>\n</urlset>' % TODAY))

exec(open(os.path.join(HERE, 'community.py'), encoding='utf-8').read())
