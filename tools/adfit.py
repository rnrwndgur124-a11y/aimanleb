"""카카오 애드핏 광고를 검색에 열린(noindex 아닌) 페이지에만 넣는다.

광고 단위 ID는 tools/adfit_units.json 에 둔다:
  {"pc": "DAN-xxxx", "mobile": "DAN-yyyy"}   # pc = 728x90, mobile = 320x100
파일이 없거나 비어 있으면 아무것도 하지 않는다. 다시 돌려도 중복으로 넣지 않는다.
광고 자리: 본문이 끝난 뒤, 하단 메뉴(<footer>) 바로 위 한 곳. 메뉴·버튼과 붙지 않게 여백과 '광고' 표시를 둔다.
"""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = os.path.join(ROOT, 'tools', 'adfit_units.json')
MARK_S, MARK_E = '<!--adfit-->', '<!--/adfit-->'
SKIP = ('about/', 'contact/', 'privacy/', 'terms/', 'refund/', 'account-delete/', 'plus/', '404.html')


def block(u):
    pc = u.get('pc', '').strip()
    mo = u.get('mobile', '').strip()
    parts = ['<div class="adfit-wrap" style="max-width:760px;margin:36px auto 12px;padding:0 12px;text-align:center">',
             '<p style="font-size:11px;color:#8a90a0;margin:0 0 6px">광고</p>']
    if pc:
        parts.append('<div class="adfit-pc"><ins class="kakao_ad_area" style="display:none;" data-ad-unit="%s" data-ad-width="728" data-ad-height="90"></ins></div>' % pc)
    if mo:
        parts.append('<div class="adfit-mo"><ins class="kakao_ad_area" style="display:none;" data-ad-unit="%s" data-ad-width="320" data-ad-height="100"></ins></div>' % mo)
    parts.append('<style>.adfit-mo{display:none}@media(max-width:760px){.adfit-pc{display:none}.adfit-mo{display:block}}</style>')
    parts.append('<script type="text/javascript" src="//t1.daumcdn.net/kas/static/ba.min.js" async></script></div>')
    return MARK_S + ''.join(parts) + MARK_E


def main():
    if not os.path.exists(CONF):
        print('adfit: no units, skip'); return
    u = json.load(open(CONF, encoding='utf-8'))
    if not (u.get('pc') or u.get('mobile')):
        print('adfit: empty units, skip'); return
    b = block(u)
    on = off = 0
    for f in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
        h = open(f, encoding='utf-8').read()
        h2 = re.sub(re.escape(MARK_S) + '.*?' + re.escape(MARK_E), '', h, flags=re.S)
        noidx = re.search(r'<meta name="robots"[^>]*noindex', h2)
        if not noidx and not rel.startswith(SKIP) and '<footer' in h2:
            h2 = h2.replace('<footer', b + '<footer', 1); on += 1
        else:
            off += 1
        if h2 != h:
            open(f, 'w', encoding='utf-8').write(h2)
    print('adfit on', on, 'off', off)


if __name__ == '__main__':
    main()
