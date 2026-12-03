#!/usr/bin/env python3
"""첫 화면 「⚡ 방금 들어온 AI · 소식」 목록 만들기.
- taaft.py가 첫 화면을 만들 때 build_items()를 쓴다.
- 아침 뉴스 갱신(news.py)은 refresh()로 이 목록과 뉴스 개수만 가볍게 바꾼다(다른 페이지는 건드리지 않음).
python3 tools/homefeed.py"""
import os, json, re, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = lambda s: html.escape(s, quote=True)
FREE = {'Y': '무료로 시작', 'L': '무료 맛보기', 'N': '유료'}
FCLS = {'Y': 'f', 'L': 'l', 'N': 'p'}
COLORS = ['#5b4cf0', '#10a37f', '#d97757', '#4285f4', '#e4405f', '#f59e0b', '#0ea5e9', '#8b5cf6', '#14b8a6', '#ef4444']


def color(s):
    return COLORS[sum(map(ord, s)) % len(COLORS)]


def build_items(live, tasks, news, today_d, n=8):
    def ndate(s):
        m = re.match(r'(\d+)월 (\d+)일', s or '')
        if not m:
            return None
        y = today_d.year if int(m.group(1)) <= today_d.month else today_d.year - 1
        return datetime.date(y, int(m.group(1)), int(m.group(2))).isoformat()

    def ago2(d):
        k = (today_d - datetime.date.fromisoformat(d)).days
        return '오늘' if k <= 0 else '어제' if k == 1 else '%d일 전' % k

    feed = [('t', t['add'], t, i) for i, t in enumerate(live) if t['add']] + [('n', ndate(x['date']), x, i) for i, x in enumerate(news) if ndate(x['date'])]
    feed.sort(key=lambda z: (z[1], z[0] == 't', z[3] if z[0] == 't' else -z[3]), reverse=True)
    items = []
    for kind, d, x, _ in feed[:n]:
        if kind == 't':
            tk = [k for k in x['tasks'] if k in tasks]
            k = tk[0] if tk else ''
            items.append('<li><span class="fa">%s</span> <span class="ic" style="background:%s" data-l="%s" aria-hidden="true"></span><div class="bd"><a class="nm" href="/tool/%s/">%s</a> <span class="bg %s">%s</span>'
                         '<p class="ds">%s</p>%s</div></li>' % (ago2(d), color(x['s']), E(x['n'][0]), x['s'], E(x['n']), FCLS[x['fr']], FREE[x['fr']], E(x['d']),
                                                                ('<a class="bg t ft" href="/task/%s/">%s</a>' % (k, E(tasks[k][0]))) if k else ''))
        else:
            items.append('<li><span class="fa">%s</span> <span class="ic" style="background:#334155" data-l="📰" aria-hidden="true"></span><div class="bd"><a class="nm" href="/news/">%s</a>'
                         '<p class="ds">%s</p><span class="bg ft">%s</span></div></li>' % (ago2(d), E(x['title']), E(x.get('why', '')), E(x.get('cat', '소식'))))
    return items


def refresh():
    """아침 뉴스 뒤: 첫 화면 목록·뉴스 개수만 바꾼다."""
    g = {}
    exec(open(os.path.join(HERE, 'aidb.py'), encoding='utf-8').read(), g)
    T = [dict(zip(['s', 'n', 'co', 'nat', 'fr', 'ko', 'url', 'd', 'use', 'tasks', 'add', 'ours', 'st'], x)) for x in g['TOOLS']]
    live = [t for t in T if not t['st'].startswith('서비스 종료')]
    news = json.load(open(os.path.join(ROOT, 'news', 'items.json'), encoding='utf-8'))
    news = news if isinstance(news, list) else news.get('items', [])
    today_d = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
    items = build_items(live, g['TASKS'], news, today_d)
    p = os.path.join(ROOT, 'index.html')
    h = open(p, encoding='utf-8').read()
    a = h.find('<section class="hfeed">')
    if a < 0:
        return False
    u1 = h.find('<ul class="tl2">', a); u2 = h.find('</ul>', u1)
    h2 = h[:u1] + '<ul class="tl2">' + ''.join(items) + h[u2:]
    h2 = re.sub(r'(<a href="/news/"><b>📰 AI 뉴스 <small>)\d+(개</small>)', lambda m: m.group(1) + str(len(news)) + m.group(2), h2)
    open(p, 'w', encoding='utf-8').write(h2)
    sp = os.path.join(ROOT, 'assets', 'stats.json')
    try:
        st = json.load(open(sp, encoding='utf-8'))
        st['news'] = len(news)
        json.dump(st, open(sp, 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception:
        pass
    return h2 != h


if __name__ == '__main__':
    print('홈 목록 갱신', refresh())
