"""검색 품질 관문: 고유한 글이 적은(다른 페이지와 같은 카드·목록이 대부분인) 페이지를 검색 색인에서 뺀다.

- 대상: 모든 페이지(첫 화면·소개·문의·개인정보·약관 제외). 2026-12-06 회장님 지시 「무조건 애드센스 통과 기준」.
- 고유 글 = 사이트 전체에서 3쪽 이하에만 나오는 줄의 글자 수 합.
- 틀 글 걸러내기: 페이지 이름(h1)과 숫자를 가린 뒤에도 4쪽 이상에 똑같이 나오는 줄은 이름만 바꿔 끼운 '틀'이라
  고유 글로 치지 않는다. 두 기준(그냥 고유 글, 틀을 뺀 고유 글)을 모두 MIN 이상 넘어야 검색에 남는다.
- 검색 제외 페이지에는 광고 코드를 넣지 않는다(있으면 걷어 내고, 풀리면 되살린다).
- 고유 글이 MIN 미만이면 <meta name="robots" content="noindex,follow" data-qg="1">을 넣는다(링크는 계속 따라감).
- 나중에 글을 보강해 MIN 이상이 되면 다음 빌드 때 data-qg 표시가 붙은 noindex만 자동으로 걷어 낸다.
- 사이트맵 정리는 taaft.py의 「noindex 페이지는 사이트맵에서 뺀다」 단계가 이어서 처리한다.
"""
import collections
import html
import os
import re
import sys

MIN = 800  # 12/9: 600→800 (자동 생성 느낌 줄이기)
MINS = {'tool': 900, 'vs': 1000, 'task': 1000}  # 12/10 애드센스 측정: 얇은 AI 비교·할 일 페이지는 검색에서 뺌  # 12/9 회장님 「떨어질 이유 없애」: 같은 틀로 찍은 AI 소개(/tool/)는 기준을 높여 고유 글이 많은 것만 검색에 남김
GATE = None  # None = 모든 페이지 (WHITE 제외). 애드센스 통과 기준(회장님 지시 2026-12-06): 모든 페이지에 같은 잣대
WHITE = {'', 'about', 'contact', 'privacy', 'terms'}
# 12/9 저녁 회장님 「무조건 통과」 + 챗GPT 토론: 같은 틀 페이지는 심사 기간에 고유 글이 많은 것만 검색에 남긴다.
# 섹션별 상한(고유 글 많은 순, /tool/은 직접 쓴 「처음 써 보기」 안내가 있는 AI 우선). 승인 뒤에도 바로 풀지 않는다.
CAPS = {'tool': 200, 'task': 50, 'for': 40}
# 12/9 애드센스 조사(구글 도움말·운영자 후기): 로그인해야 쓰는 도구·앱 화면에는 광고를 넣지 않는다(검색 노출은 유지)
NOADS = {'app', 'vs'}
# 구글 정책 「다른 곳 영상을 모아 끼워 넣기만 한 화면」에 해당할 수 있는 영상 모음은 심사 기간 검색·광고에서 뺀다
FORCE_OFF = {'videos'}
SKIP = ('./.git', './assets', './og', './node_modules', './_src', './backup')
QG = '<meta name="robots" content="noindex,follow" data-qg="1">'
ADS = re.compile(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-\d+"[^>]*></script>')
ADS_KEEP = '<!--ads-off-qg-->'
ADS_TAG = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7676256918707971" crossorigin="anonymous"></script>'


def lines_of(s):
    m = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
    b = m.group(1) if m else re.sub(r'.*<body[^>]*>', '', s, flags=re.S)
    b = re.sub(r'<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>|<header.*?</header>', '', b, flags=re.S)
    b = re.sub(r'<(br|p|li|h\d|div|tr|td|section|article|dd|dt|summary)[^>]*>', '\n', b)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    out = [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n')]
    return [x for x in out if len(x) >= 8]


def name_tokens(s):
    h = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    name = html.unescape(re.sub(r'<[^>]+>', '', h.group(1))).strip() if h else ''
    return sorted({w for w in re.split(r'[\s·,:()\[\]「」—\-|/]+', name) if len(w) >= 2}, key=len, reverse=True)


def norm(x, toks):
    for w in toks:
        x = x.replace(w, '§')
    return re.sub(r'\d+(?:[.,]\d+)*', '0', x)


def main(root='.'):
    os.chdir(root)
    pages = {}
    for r, _ds, fs in os.walk('.'):
        if r.startswith(SKIP) or 'index.html' not in fs:
            continue
        f = os.path.join(r, 'index.html')
        s = open(f, encoding='utf-8', errors='ignore').read()
        if 'http-equiv="refresh"' in s[:6000]:
            continue
        L = lines_of(s)
        toks = name_tokens(s)
        pages[f] = (s, L, [norm(x, toks) for x in L])
    freq = collections.Counter()
    fnorm = collections.Counter()
    for _s, L, N in pages.values():
        for x in set(L):
            freq[x] += 1
        for x in set(N):
            fnorm[x] += 1
    added = removed = kept = 0
    by = collections.Counter()
    cand = collections.defaultdict(list)
    dec = {}
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
        from aiguide import G as _G
        gk = set(_G)
    except Exception:
        gk = set()

    def pri(top, parts):
        return 1 if (top == 'tool' and len(parts) > 3 and parts[2] in gk) else 0
    for f, (s, L, N) in pages.items():
        parts = f.split('/')  # ['.', 'for', 'civil', 'index.html']
        top = '' if len(parts) < 3 else parts[1]
        if top in WHITE or (GATE is not None and (len(parts) < 4 or top not in GATE)):
            continue
        uniq = sum(len(x) for x in set(L) if freq[x] <= 3)
        seen = set()
        tuniq = 0
        for x, n in zip(L, N):
            if n not in seen:
                seen.add(n)
                if fnorm[n] <= 3:
                    tuniq += len(x)
        uniq = min(uniq, tuniq)
        has_qg = QG in s
        other_noindex = (not has_qg) and re.search(r'<meta[^>]+robots[^>]+noindex', s[:6000])
        if other_noindex:
            continue  # 다른 규칙으로 이미 검색 제외된 페이지는 건드리지 않음
        mn = MINS.get(top, MIN)
        if top in CAPS and len(parts) > 3 and uniq >= mn:
            cand[top].append((pri(top, parts), uniq, f))
        if top in FORCE_OFF:
            uniq = -1
        dec[f] = (top, uniq, mn, has_qg)
    for top, lst in cand.items():
        lst.sort(reverse=True)
        for _p, _u, f in lst[CAPS[top]:]:
            t, u, mn, hq = dec[f]
            dec[f] = (t, -1, mn, hq)
    for f, (top, uniq, mn, has_qg) in dec.items():
        s = pages[f][0]
        parts = f.split('/')
        if top in NOADS and len(parts) == 3:
            if ADS.search(s):
                open(f, 'w', encoding='utf-8').write(ADS.sub(ADS_KEEP, s))
            continue
        if uniq < mn and not has_qg:
            s2 = ADS.sub(ADS_KEEP, s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + QG, 1))
            if s2 != s:
                open(f, 'w', encoding='utf-8').write(s2)
                added += 1
                by[parts[1]] += 1
        elif uniq >= mn and has_qg:
            open(f, 'w', encoding='utf-8').write(s.replace(QG, '', 1).replace(ADS_KEEP, ADS_TAG))
            removed += 1
        elif uniq < mn:
            if ADS.search(s):
                open(f, 'w', encoding='utf-8').write(ADS.sub(ADS_KEEP, s))
            kept += 1
            by[parts[1]] += 1
    print('quality gate: noindex +%d (유지 %d), 해제 %d · %s' % (added, kept, removed, dict(by)))


META = '<meta name="google-adsense-account" content="ca-pub-7676256918707971">'


def ads_pass(root='.'):
    # 모든 페이지에 애드센스 확인 메타, 검색 공개 페이지에만 광고 스크립트
    nm = na = 0
    for r, ds, fs in os.walk(root):
        ds[:] = [d for d in ds if not d.startswith('.') and d not in ('tools', 'node_modules')]
        for fn in fs:
            if not fn.endswith('.html'):
                continue
            f = os.path.join(r, fn)
            s = open(f, encoding='utf-8', errors='ignore').read()
            if '<head' not in s[:3000] or 'http-equiv="refresh"' in s[:6000]:
                continue
            s2 = s
            if META not in s2:
                s2 = re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + META, s2, count=1)
                nm += 1
            noidx = re.search(r'<meta[^>]+robots[^>]+noindex', s2[:6000])
            if not noidx and ADS_KEEP not in s2 and not ADS.search(s2):
                s2 = s2.replace(META, META + ADS_TAG, 1)
                na += 1
            if s2 != s:
                open(f, 'w', encoding='utf-8').write(s2)
    print('ads pass: meta +%d, adsense script +%d' % (nm, na))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
    ads_pass(sys.argv[1] if len(sys.argv) > 1 else '.')
