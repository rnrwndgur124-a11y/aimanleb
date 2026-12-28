#!/usr/bin/env python3
"""게임 웹판을 이 사이트의 /play/ 로 옮긴다. python3 _src/play_sync.py <게임 파일 폴더(cheoksal 저장소 gh-pages)> <출력 폴더>
게임이 새로 나올 때마다 다시 돌리고 커밋한다. 게임 코드는 바꾸지 않고, 원스토어 연결만 끄고 설치 정보만 붙인다."""
import os, sys, json, shutil, hashlib
SRC, OUT = sys.argv[1], sys.argv[2]; P = os.path.join(OUT, 'play'); os.makedirs(P, exist_ok=True)
NEW = set()
for r, ds, fs in os.walk(SRC):
    ds[:] = [d for d in ds if d != '.git']
    for n in fs:
        if n in ('.git', '.nojekyll'): continue
        k = os.path.relpath(os.path.join(r, n), SRC); NEW.add(k); os.makedirs(os.path.dirname(os.path.join(P, k)), exist_ok=True); shutil.copyfile(os.path.join(r, n), os.path.join(P, k))
for r, _, fs in os.walk(P):   # 게임에서 빠진 파일은 여기서도 뺀다
    for n in fs:
        if os.path.relpath(os.path.join(r, n), P) not in NEW: os.remove(os.path.join(r, n))
f = P + '/one.js'; s = open(f, encoding='utf-8').read(); assert s.count('import(CF.sdk)') == 1; open(f, 'w', encoding='utf-8').write(s.replace('import(CF.sdk)', "Promise.reject('웹판')"))
f = P + '/index.html'; s = open(f, encoding='utf-8').read(); assert s.count('<meta charset="utf-8">') >= 1
s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8"><link rel="manifest" href="/play.webmanifest"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/img/app192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="theme-color" content="#0b0912"><script>window.__fameCF={any:1,s:"w"}</script><script>if("serviceWorker"in navigator)navigator.serviceWorker.register("/play/sw.js",{scope:"/play/"}).catch(function(){})</script>', 1)
open(f, 'w', encoding='utf-8').write(s)
L = []
for r, _, fs in os.walk(P):
    for n in fs:
        p = os.path.join(r, n); k = os.path.relpath(p, P).replace(os.sep, '/')
        if k in ('sw.js', 'files.json'): continue
        L.append([k, os.path.getsize(p), hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]])
L.sort(); v = hashlib.md5(json.dumps(L).encode()).hexdigest()[:8]
json.dump({'v': v, 'size': sum(x[1] for x in L), 'files': L}, open(P + '/files.json', 'w'), separators=(',', ':'))
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'play_sw.js'), P + '/sw.js')
json.dump({"name": "꼬마 검객 키우기", "short_name": "꼬마 검객", "id": "/play/", "start_url": "/play/", "scope": "/", "display": "fullscreen", "display_override": ["fullscreen", "standalone"], "orientation": "landscape", "background_color": "#0b0912", "theme_color": "#0b0912", "lang": "ko", "icons": [{"src": "/img/app192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/img/app512.png", "sizes": "512x512", "type": "image/png"}]}, open(OUT + '/play.webmanifest', 'w'), ensure_ascii=False)
print('판', v, len(L), '개', round(sum(x[1] for x in L) / 1048576, 1), 'MB')
