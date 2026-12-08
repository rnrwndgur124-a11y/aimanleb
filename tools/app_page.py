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
_ap_used = sorted({s for v in _ap_tools.values() for s in v})
_ap_T = {t['s']: t for t in LIVE}
_APP = {
    'tasks': {k: [TASKS[k][0], TASKS[k][2]] for k in TASKS if _ap_tools.get(k)},
    'tt': {k: v for k, v in _ap_tools.items() if v},
    'ai': {s: [_ap_T[s]['n'], FREE.get(_ap_T[s]['fr'], ''), KO.get(_ap_T[s]['ko'], ''), (PRICE[s][1][1] if s in PRICE and len(PRICE[s]) > 1 else ''), _ap_T[s]['url'], _ap_T[s]['d'][:70],
               __import__('hashlib').md5(repr((_ap_T[s]['d'], _ap_T[s]['st'], PRICE.get(s), _ap_T[s]['fr'])).encode()).hexdigest()[:8]] for s in _ap_used},
    'roles': [[r[0], r[1], r[2], r[3], [k for k in r[4] if k in _ap_tools and _ap_tools[k]],
               (ROLE_ED.get(r[0], {}).get('ask') or [])[1:2], ROLE_ED.get(r[0], {}).get('why') or [], _ap_r5[r[0]]] for r in ROLES],
    'news': [{'t': n.get('title', ''), 'b': n.get('body', ''), 'w': n.get('why', ''), 'd': n.get('date', ''), 's': n.get('src', ''), 'u': n.get('url', ''), 'c': n.get('cat', '')}
             for n in json.load(open('news/items.json', encoding='utf-8'))[:40]],
}
os.makedirs('app', exist_ok=True)
json.dump(_APP, open('assets/app.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump({
    'name': 'AI만렙 — 내가 쓸 AI 찾기', 'short_name': 'AI만렙',
    'description': '내 직업·할 일에 맞는 AI 찾기, 바로 쓰는 요청문, 오늘의 AI 뉴스',
    'start_url': '/app/?src=pwa', 'scope': '/', 'display': 'standalone', 'background_color': '#ffffff', 'theme_color': '#5b4cf0', 'lang': 'ko',
    'icons': [{'src': '/assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}],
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
