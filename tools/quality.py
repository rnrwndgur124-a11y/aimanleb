"""검색 품질 관문: 고유한 글이 적은(다른 페이지와 같은 카드·목록이 대부분인) 페이지를 검색 색인에서 뺀다.

- 대상: 모든 페이지(첫 화면·소개·문의·개인정보·약관 제외). 2026-12-06 회장님 지시 「무조건 애드센스 통과 기준」.
- 고유 글 = 사이트 전체에서 3쪽 이하에만 나오는 줄의 글자 수 합.
- 고유 글이 MIN 미만이면 <meta name="robots" content="noindex,follow" data-qg="1">을 넣는다(링크는 계속 따라감).
- 나중에 글을 보강해 MIN 이상이 되면 다음 빌드 때 data-qg 표시가 붙은 noindex만 자동으로 걷어 낸다.
- 사이트맵 정리는 taaft.py의 「noindex 페이지는 사이트맵에서 뺀다」 단계가 이어서 처리한다.
"""
import collections
import html
import os
import re
import sys

MIN = 600
GATE = None  # None = 모든 페이지 (WHITE 제외). 애드센스 통과 기준(회장님 지시 2026-12-06): 모든 페이지에 같은 잣대
WHITE = {'', 'about', 'contact', 'privacy', 'terms'}
SKIP = ('./.git', './assets', './og', './node_modules', './_src', './backup')
QG = '<meta name="robots" content="noindex,follow" data-qg="1">'


def lines_of(s):
    m = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
    b = m.group(1) if m else re.sub(r'.*<body[^>]*>', '', s, flags=re.S)
    b = re.sub(r'<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>|<header.*?</header>', '', b, flags=re.S)
    b = re.sub(r'<(br|p|li|h\d|div|tr|td|section)[^>]*>', '\n', b)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    out = [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n')]
    return [x for x in out if len(x) >= 8]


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
        pages[f] = (s, lines_of(s))
    freq = collections.Counter()
    for _s, L in pages.values():
        for x in set(L):
            freq[x] += 1
    added = removed = kept = 0
    by = collections.Counter()
    for f, (s, L) in pages.items():
        parts = f.split('/')  # ['.', 'for', 'civil', 'index.html']
        top = '' if len(parts) < 3 else parts[1]
        if top in WHITE or (GATE is not None and (len(parts) < 4 or top not in GATE)):
            continue
        uniq = sum(len(x) for x in set(L) if freq[x] <= 3)
        has_qg = QG in s
        other_noindex = (not has_qg) and re.search(r'<meta[^>]+robots[^>]+noindex', s[:6000])
        if other_noindex:
            continue  # 다른 규칙으로 이미 검색 제외된 페이지는 건드리지 않음
        if uniq < MIN and not has_qg:
            s2 = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + QG, 1)
            if s2 != s:
                open(f, 'w', encoding='utf-8').write(s2)
                added += 1
                by[parts[1]] += 1
        elif uniq >= MIN and has_qg:
            open(f, 'w', encoding='utf-8').write(s.replace(QG, '', 1))
            removed += 1
        elif uniq < MIN:
            kept += 1
            by[parts[1]] += 1
    print('quality gate: noindex +%d (유지 %d), 해제 %d · %s' % (added, kept, removed, dict(by)))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
