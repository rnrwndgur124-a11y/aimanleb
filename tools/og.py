#!/usr/bin/env python3
"""페이지별 공유 이미지(1200x630). /tool/ /for/ /task/ /alt/ 페이지의 og:image를 바꿔 준다.
python3 tools/og.py  (taaft.py 다음에 실행. 이미 같은 내용의 이미지가 있으면 건너뜀)"""
import os, re, html, hashlib
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
W, H = 1200, 630
KIND = {'tool': ('AI 도구', (91, 76, 240)), 'for': ('직업별 AI', (16, 163, 127)), 'task': ('할 일로 AI 찾기', (234, 88, 12)), 'alt': ('대안 AI', (219, 39, 119)), 'flow': ('AI 조합 레시피', (14, 116, 144)), 'page': ('AI만렙 정리', (202, 138, 4))}
# 최상위 해설·도구 페이지(공유가 많은 곳)도 페이지별 공유 이미지
PAGES = ['youtube', 'youtube-monetization-check', 'youtube-ai-features', 'youtube-ai-monetization', 'ai-basic-law', 'ai-copyright', 'ai-scam', 'ai-homework-rules', 'ai-jobs', 'ai-ranking', 'ai-privacy', 'quiz', 'explain', 'level', 'modu-ai', 'chatgpt-free-vs-paid', 'chatgpt-not-working', 'chatgpt-voice-live', 'gemini-gems-skills', 'gemini-tasks', 'commercial', 'calc', 'find', 'mini-tools', 'flow', 'free', 'popular', 'daily']


def font(p, s):
    return ImageFont.truetype(p, s, index=1)


def wrap(d, text, f, maxw, maxl):
    lines, cur = [], ''
    for ch in text:
        if d.textlength(cur + ch, font=f) > maxw:
            lines.append(cur)
            cur = ch.lstrip()
            if len(lines) == maxl:
                break
        else:
            cur += ch
    else:
        lines.append(cur)
    if len(lines) > maxl:
        lines = lines[:maxl]
    if len(lines) == maxl and ''.join(lines) != text.replace('\n', ''):
        lines[-1] = lines[-1][:-1] + '…'
    return lines


def make(kind, title, sub, out):
    label, col = KIND[kind]
    im = Image.new('RGB', (W, H), (14, 17, 34))
    d = ImageDraw.Draw(im)
    for i in range(H):  # 은은한 그라데이션
        a = i / H
        d.line([(0, i), (W, i)], fill=(int(14 + 20 * a), int(17 + 8 * a), int(34 + 40 * a)))
    d.ellipse([W - 420, -200, W + 160, 380], fill=tuple(int(c * 0.35) for c in col))
    d.rounded_rectangle([70, 70, 70 + d.textlength(label, font=font(FB, 30)) + 44, 122], 26, fill=col)
    d.text((92, 76), label, font=font(FB, 30), fill='white')
    ft = font(FB, 76 if len(title) <= 14 else 62)
    y = 165
    for ln in wrap(d, title, ft, W - 150, 2):
        d.text((70, y), ln, font=ft, fill='white')
        y += ft.size + 18
    fs = font(FR, 34)
    y += 10
    for ln in wrap(d, sub, fs, W - 150, 3):
        d.text((70, y), ln, font=fs, fill=(205, 208, 230))
        y += 50
    d.rounded_rectangle([70, H - 110, 130, H - 50], 14, fill=(91, 76, 240))
    d.text((83, H - 104), '만', font=font(FB, 36), fill='white')
    d.text((146, H - 102), 'AI만렙', font=font(FB, 40), fill='white')
    d.text((300, H - 94), 'aimanleb.com · 한국 사람을 위한 AI 찾기', font=font(FR, 28), fill=(170, 175, 205))
    im.save(out, 'JPEG', quality=82, optimize=True)


os.makedirs('og', exist_ok=True)
made = skip = 0
def _targets():
    for kind in KIND:
        if kind == 'page':
            for slug in PAGES:
                yield kind, slug, os.path.join(slug, 'index.html')
            continue
        if not os.path.isdir(kind):
            continue
        for slug in sorted(os.listdir(kind)):
            yield kind, slug, os.path.join(kind, slug, 'index.html')


for kind, slug, p in _targets():
    if True:
        if not os.path.isfile(p):
            continue
        s = open(p, encoding='utf-8').read()
        h1 = re.search(r'<h1>(.*?)</h1>' if kind != 'page' else r'<h1[^>]*>(.*?)</h1>', s, re.S)
        ds = re.search(r'<meta name="description" content="([^"]*)"', s)
        if not h1:
            continue
        title = html.unescape(re.sub(r'<[^>]+>', '', h1.group(1))).strip()
        sub = html.unescape(ds.group(1)) if ds else ''
        if kind == 'tool':
            m = re.search(r'<p style="font-size:17px">(.*?)</p>', s, re.S)
            if m:
                sub = html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))
        key = hashlib.md5((kind + title + sub).encode()).hexdigest()[:8]
        name = '%s-%s-%s.jpg' % (kind, slug, key)
        out = os.path.join('og', name)
        if not os.path.exists(out):
            for old in os.listdir('og'):
                if re.fullmatch(r'%s-%s-[0-9a-f]{8}\.jpg' % (re.escape(kind), re.escape(slug)), old) and old != name:
                    os.remove(os.path.join('og', old))
            make(kind, title, sub, out)
            made += 1
        else:
            skip += 1
        url = 'https://aimanleb.com/og/' + name
        s2 = re.sub(r'<meta property="og:image" content="[^"]*"', '<meta property="og:image" content="%s"' % url, s)
        s2 = re.sub(r'<meta name="twitter:image" content="[^"]*"', '<meta name="twitter:image" content="%s"' % url, s2)
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2)
print('og made', made, 'kept', skip)
