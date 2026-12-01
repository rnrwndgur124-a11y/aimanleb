#!/usr/bin/env python3
"""AI 뉴스 페이지 다시 만들기.
사용: python3 tools/news.py [새소식.json]
- news/items.json(최신이 앞) 에 새 소식을 앞에 붙이고(같은 url은 건너뜀) 최대 40개 유지
- news/index.html 목록·칩 숫자·업데이트 날짜, news/rss.xml, sitemap.xml의 /news/ lastmod 갱신
새 소식 형식: [{"r":"kr|gl","url":"","cat":"","who":"","date":"12월 1일","title":"","body":"","why":"","src":""}]
"""
import json, sys, re, html, datetime, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
items = json.load(open('news/items.json'))
if len(sys.argv) > 1:
    new = json.load(open(sys.argv[1]))
    seen = {i['url'] for i in items}
    add = [n for n in new if n['url'] not in seen]
    for n in add:
        for k in ('r', 'url', 'cat', 'who', 'date', 'title', 'body', 'why', 'src'):
            assert n.get(k), f'빈 칸: {k} in {n}'
        assert n['r'] in ('kr', 'gl')
    items = add + items
    print('추가', len(add))
items = items[:40]
json.dump(items, open('news/items.json', 'w'), ensure_ascii=False, indent=1)
e = lambda x: html.escape(x, quote=True)
RG = {'kr': '🇰🇷 국내', 'gl': '🌍 해외'}
cards = ''.join(
    f'<a class="nc" data-r="{i["r"]}" href="{e(i["url"])}" target="_blank" rel="noopener nofollow" data-m="news">'
    f'<div class="top"><b>{e(i["cat"])}</b><span class="rg">{RG[i["r"]]}</span>{e(i["who"])} · {e(i["date"])}</div>'
    f'<h3>{e(i["title"])}</h3><p>{e(i["body"])}</p><div class="why">💡 {e(i["why"])}</div>'
    f'<span class="src">출처: {e(i["src"])} ↗</span></a>' for i in items)
nk = sum(i['r'] == 'kr' for i in items)
s = open('news/index.html').read()
a = s.index('<div class="news">') + len('<div class="news">')
b = s.index('</div><p class="meta"', a)
s = s[:a] + cards + s[b:]
s = re.sub(r'<button class="on" data-nr="all">전체 \d+</button><button data-nr="kr">🇰🇷 국내 \d+</button><button data-nr="gl">🌍 해외 \d+</button>',
           f'<button class="on" data-nr="all">전체 {len(items)}</button><button data-nr="kr">🇰🇷 국내 {nk}</button><button data-nr="gl">🌍 해외 {len(items)-nk}</button>', s)
s = re.sub(r'<b>\d+월 \d+일 업데이트</b>', f'<b>{now.month}월 {now.day}일 업데이트</b>', s)
s = re.sub(r'"dateModified":"[^"]*"', f'"dateModified":"{now.date().isoformat()}"', s)
open('news/index.html', 'w').write(s)
# RSS
rfc = now.strftime('%a, %d %b %Y %H:%M:%S +0900')
rss = ['<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>AI만렙 AI 뉴스</title>'
       '<link>https://aimanleb.com/news/</link><description>국내·해외 AI 소식을 쉬운 말로 매일 아침 요약</description>'
       f'<language>ko</language><lastBuildDate>{rfc}</lastBuildDate>']
for i in items:
    rss.append(f'<item><title>{e(i["title"])}</title><link>{e(i["url"])}</link><guid isPermaLink="false">{e(i["url"])}</guid>'
               f'<description>{e(i["body"] + " " + i["why"])}</description><category>{e(i["cat"])}</category></item>')
rss.append('</channel></rss>\n')
open('news/rss.xml', 'w').write('\n'.join(rss))
sm = open('sitemap.xml').read()
sm = re.sub(r'(<loc>https://aimanleb.com/news/</loc>\s*<lastmod>)[^<]*', r'\g<1>' + now.date().isoformat(), sm)
open('sitemap.xml', 'w').write(sm)
print('뉴스', len(items), '국내', nk)
# 홈 AI 뉴스 상자에 오늘 첫 소식
h = open('index.html').read()
h2 = re.sub(r'(<a class="bx" href="/news/">.*?<div class="bxb"><p>)(.*?)(</p>)',
            lambda m: m.group(1) + f'📌 {now.month}월 {now.day}일: {e(items[0]["title"])}' + m.group(3), h, count=1, flags=re.S)
open('index.html', 'w').write(h2)
print('홈 갱신', h != h2)
