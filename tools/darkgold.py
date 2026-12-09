# -*- coding: utf-8 -*-
"""12/10 회장님 「블랙 골드 테마, 어플처럼」 + 「어두워도 글씨는 잘 보이게, 전반적으로 다 검사해」
사이트 전체 CSS(site.css + 각 페이지 <style>)와 인라인 style을 훑어서,
밝은 바탕·어두운 글씨·보라색 강조를 어두운 바탕·밝은 글씨·금색으로 바꾸는 덮어쓰기 규칙을 자동으로 만든다.
결과는 assets/site.css 끝의 DKAUTO 구역에 넣는다(빌드할 때마다 다시 만듦).
앱 화면(/app/)은 건드리지 않는다.
"""
import os, re, colorsys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, 'assets', 'site.css')
START, END = '/* DKAUTO START (tools/darkgold.py가 만듦, 손으로 고치지 말 것) */', '/* DKAUTO END */'

CARD = '#1b1f2b'      # 밝은 칸 → 이 색
CARD2 = '#232838'     # 칩·작은 버튼
TX = '#eef0f4'        # 어두운 글씨 → 밝은 글씨
SUB = '#b4bac8'       # 회색 글씨
GOLD = '#ffb547'
INK = '#14110a'       # 금색 바탕 위 글씨
LN = 'rgba(255,255,255,.12)'

NAMED = {'white': (255, 255, 255), 'black': (0, 0, 0), '#fff': (255, 255, 255), '#000': (0, 0, 0)}
COLRE = re.compile(r'#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|\bwhite\b|\bblack\b')


def parse_color(s):
    s = s.strip().lower()
    if s in NAMED:
        return NAMED[s] + (1.0,)
    if s.startswith('#'):
        h = s[1:]
        if len(h) in (3, 4):
            h = ''.join(c * 2 for c in h)
        if len(h) not in (6, 8):
            return None
        try:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
            a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
            return (r, g, b, a)
        except ValueError:
            return None
    m = re.match(r'rgba?\(([^)]*)\)', s)
    if m:
        p = [x for x in re.split(r'[\s,/]+', m.group(1)) if x]
        try:
            v = [float(x.rstrip('%')) for x in p]
        except ValueError:
            return None
        if len(v) < 3:
            return None
        return (v[0], v[1], v[2], v[3] if len(v) > 3 else 1.0)
    return None


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2])


def hls(c):
    return colorsys.rgb_to_hls(c[0] / 255, c[1] / 255, c[2] / 255)


def is_purple(c):
    h, l, s = hls(c)
    return s > .35 and .66 <= h <= .83 and .25 < l < .75


def light_text(c):
    """채도 있는 글씨색(초록·빨강 등)을 어두운 바탕에서 잘 보이게 밝힘"""
    h, l, s = hls(c)
    r, g, b = colorsys.hls_to_rgb(h, max(l, .68), min(s, .9))
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))


def map_bg(val):
    cols = [parse_color(x) for x in COLRE.findall(val)]
    cols = [c for c in cols if c and c[3] >= .35]
    if not cols:
        return None
    if 'url(' in val:
        return None
    ls = [lum(c) for c in cols]
    if max(ls) < .4:
        return None                       # 이미 어두움
    if all(is_purple(c) for c in cols):
        return ('background:%s' % GOLD, INK)  # 보라 버튼 → 금색 버튼
    if min(ls) >= .4:
        h, l, s = hls(cols[0])
        if s > .5 and .3 < l < .7 and ls[0] < .6:
            return None                   # 진한 색 버튼(초록·주황 등)은 그대로
        return ('background:%s' % (CARD if max(ls) > .85 else CARD2), None)
    return None


def map_color(val):
    c = parse_color(val)
    if not c or c[3] < .3:
        return None
    L = lum(c)
    h, l, s = hls(c)
    if is_purple(c):
        return GOLD
    if L < .03 and s < .3:
        return TX
    if s < .25:
        if L < .12:
            return TX
        if L < .35:
            return SUB
        return None
    if L < .28:
        return light_text(c)
    return None


def map_border(val):
    cols = [parse_color(x) for x in COLRE.findall(val)]
    cols = [c for c in cols if c]
    if not cols:
        return None
    c = cols[0]
    if is_purple(c):
        return 'rgba(255,181,71,.45)'
    if lum(c) > .55:
        return LN
    return None


SKIP_SEL = re.compile(r'html\.amapp|html\.amdk|:root|^html$|^body$|^html\s*,\s*body$|\.amtop|\.amtab|#amside|#amsince|::?-webkit-scrollbar|@')
IMG_SEL = re.compile(r'(^|[\s>+~])img\b|\.fvi?\b|\.ic\b|\bimg\.|svg|video|iframe|picture')


def iter_rules(css):
    """중첩된 @media 안의 규칙까지 (선택자, 선언) 로 펼친다. @keyframes·@font-face 는 건너뜀"""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    i, n = 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        head = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == '{':
                depth += 1
            elif css[k] == '}':
                depth -= 1
            k += 1
        body = css[j + 1:k - 1]
        if head.startswith('@media') or head.startswith('@supports'):
            for r in iter_rules(body):
                yield r
        elif head.startswith('@'):
            pass
        else:
            yield head.split(';')[-1].strip(), body
        i = k


def decls(body):
    for d in body.split(';'):
        if ':' not in d:
            continue
        p, v = d.split(':', 1)
        yield p.strip().lower(), v.replace('!important', '').strip()


def build_rules(css_sources):
    out = {}

    def add(sel, prop):
        out.setdefault(sel, [])
        if prop not in out[sel]:
            out[sel].append(prop)

    for css in css_sources:
        for sel, body in iter_rules(css):
            if not sel or SKIP_SEL.search(sel):
                continue
            sels = [s.strip() for s in sel.split(',') if s.strip()]
            sels = [s for s in sels if not SKIP_SEL.search(s)]
            if not sels:
                continue
            props = []
            for p, v in decls(body):
                if p in ('background', 'background-color'):
                    if any(IMG_SEL.search(s) for s in sels):
                        continue
                    m = map_bg(v)
                    if m:
                        props.append(m[0] + '!important')
                        if m[1]:
                            props.append('color:%s!important' % m[1])
                elif p == 'color':
                    m = map_color(v)
                    if m:
                        props.append('color:%s!important' % m)
                elif p in ('border', 'border-color', 'border-top', 'border-bottom', 'border-left', 'border-right', 'outline'):
                    m = map_border(v)
                    if m:
                        side = '' if p in ('border', 'border-color') else p.replace('border', '') if p.startswith('border') else None
                        if p == 'outline':
                            props.append('outline-color:%s!important' % m)
                        else:
                            props.append('border%s-color:%s!important' % (side, m))
                elif p == 'box-shadow' and 'rgba(' in v:
                    pass
            if not props:
                continue
            key = ','.join('html.amdk ' + s for s in sels)
            for pr in props:
                add(key, pr)
    return out


INL_BG = re.compile(r'background(?:-color)?\s*:\s*([^;"]+)', re.I)
INL_COL = re.compile(r'(?<![-\w])color\s*:\s*([^;"]+)', re.I)


def inline_rules(styles):
    """인라인 style="..." 안의 색을 속성 선택자로 덮어씀"""
    rules = []
    seen = set()
    for st in styles:
        for m in INL_BG.finditer(st):
            raw = m.group(0).strip()
            v = m.group(1).strip()
            mm = map_bg(v)
            if mm and raw not in seen:
                seen.add(raw)
                rules.append('html.amdk [style*="%s"]{%s!important%s}' % (raw.replace('"', ''), mm[0], (';color:%s!important' % mm[1]) if mm[1] else ''))
        for m in INL_COL.finditer(st):
            raw = m.group(0).strip()
            v = m.group(1).strip()
            mc = map_color(v)
            if mc and raw not in seen:
                seen.add(raw)
                rules.append('html.amdk [style*="%s"]{color:%s!important}' % (raw.replace('"', ''), mc))
    # 자바스크립트로 그린 칸은 브라우저가 style 값을 "color: rgb(1, 2, 3)" 꼴로 바꿔 두므로 그 꼴도 덮는다
    extra = []
    for r in rules:
        m = re.match(r'html\.amdk \[style\*="(background-color|background|color)\s*:\s*(#[0-9a-fA-F]{3,6})"\]\{(.*)\}$', r)
        if not m:
            continue
        c = parse_color(m.group(2))
        if not c:
            continue
        props = ('background-color', 'background') if m.group(1).startswith('background') else ('color',)
        for prop in props:
            extra.append('html.amdk [style*="%s: rgb(%d, %d, %d)"]{%s}' % (prop, c[0], c[1], c[2], m.group(3)))
    return rules + extra


def main():
    base = open(CSS, encoding='utf-8').read()
    if START in base:
        base = base[:base.index(START)].rstrip() + '\n'
    sources = [base]
    styles = set()
    pages = 0
    for r, ds, fs in os.walk(ROOT):
        rel = os.path.relpath(r, ROOT)
        if rel.startswith('.git') or rel.startswith('app') or rel.startswith('node_modules'):
            continue
        for f in fs:
            if not f.endswith('.html'):
                continue
            try:
                h = open(os.path.join(r, f), encoding='utf-8').read()
            except Exception:
                continue
            pages += 1
            for m in re.finditer(r'<style(?: id="([^"]*)")?[^>]*>(.*?)</style>', h, flags=re.S):
                if m.group(1) in ('amappst', 'homedark'):
                    continue
                sources.append(m.group(2))
            for m in re.finditer(r'style="([^"]*)"', h):
                styles.add(m.group(1))
            # 스크립트가 만드는 칸의 색(문자열 속 color:#xxx)도 모은다
            for m in re.finditer(r'(?:background-color|background|(?<![-\w])color)\s*:\s*#[0-9a-fA-F]{3,6}\b', h):
                styles.add(m.group(0))
    for jsf in ('am.js', 'room.js'):
        jp = os.path.join(ROOT, 'assets', jsf)
        if os.path.exists(jp):
            for m in re.finditer(r'(?:background-color|background|(?<![-\w])color)\s*:\s*#[0-9a-fA-F]{3,6}\b', open(jp, encoding='utf-8').read()):
                styles.add(m.group(0))
    # 같은 <style> 은 한 번만
    seen, uniq = set(), []
    for s in sources:
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    rules = build_rules(uniq)
    lines = ['%s{%s}' % (k, ';'.join(v)) for k, v in rules.items()]
    lines += inline_rules(sorted(styles))
    block = START + '\n' + '\n'.join(lines) + '\n' + END + '\n'
    open(CSS, 'w', encoding='utf-8').write(base + block)
    print('darkgold: pages %d, css blocks %d, rules %d, bytes %d' % (pages, len(uniq), len(lines), len(block)))


if __name__ == '__main__':
    main()
