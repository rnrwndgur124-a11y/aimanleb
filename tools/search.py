#!/usr/bin/env python3
"""/search/ 통합 검색: 사이트 전체 페이지(제목·설명) + AI 뉴스 + 행사를 한 번에.
python3 tools/search.py  (taaft.py 다음에 실행)"""
import os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
_src = open(os.path.join(HERE, 'grow.py')).read()
_g = {'__file__': os.path.join(HERE, 'grow.py')}
exec(_src[:_src.find('def prompt_box')], _g)
page, E = _g['page'], _g['E']

KIND = [('/tool/', 'AI'), ('/task/', '할 일'), ('/for/', '직업별'), ('/vs/', '비교'), ('/how/', '활용법'), ('/flow/', 'AI 조합'), ('/what/', 'AI 소개'),
        ('/words/', '용어'), ('/prompts/', '프롬프트'), ('/events/', '행사'), ('/deals/', '혜택'), ('/news/', '뉴스'), ('/tools/', 'AI 도구'), ('/', '페이지')]
SKIP = ('/search/', '/saved/', '/404', '/live-', '/learn/')
items = []
for root, ds, fs in os.walk('.'):
    if '.git' in root or '/assets' in root:
        continue
    if 'index.html' not in fs:
        continue
    path = root[1:] + '/' if root != '.' else '/'
    path = path.replace('//', '/')
    if any(path.startswith(x) for x in SKIP):
        continue
    s = open(os.path.join(root, 'index.html'), encoding='utf-8', errors='ignore').read()
    if 'http-equiv="refresh"' in s or 'noindex' in s[:3000]:
        continue
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if not t:
        continue
    title = html.unescape(t.group(1)).split(' | ')[0].strip()
    kind = next(k for p, k in KIND if path.startswith(p))
    items.append({'u': path, 't': title, 'd': html.unescape(d.group(1))[:140] if d else '', 'k': kind})
try:
    for n in json.load(open('news/items.json', encoding='utf-8')):
        items.append({'u': n['url'], 't': n['title'], 'd': (n.get('date', '') + ' · ' + n.get('body', ''))[:140], 'k': '뉴스', 'x': 1})
except Exception:
    pass
# AI 도구 항목에 무료·국산·한국어 정보를 붙여 검색 결과 거르기에 씀 (aidb 확인된 값만)
try:
    import sys as _sys
    _sys.path.insert(0, HERE)
    import aidb as _aidb
    _AT = {t[0]: t for t in _aidb.TOOLS}
    for _it in items:
        if _it['k'] == 'AI':
            _t = _AT.get(_it['u'].strip('/').split('/')[-1])
            if _t:
                _it['f'] = 1 if _t[4] == 'Y' else 0
                _it['n'] = 1 if _t[3] == '한국' else 0
                _it['o'] = 1 if _t[5] == 'Y' else 0
except Exception:
    pass
order = {k: i for i, (_, k) in enumerate(KIND)}
items.sort(key=lambda x: (order.get(x['k'], 99), x['t']))
os.makedirs('assets', exist_ok=True)
json.dump(items, open('assets/search.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

SYN = {"피피티": "ppt", "파워포인트": "ppt", "발표": "ppt", "이미지": "그림", "짤": "그림", "음악": "노래", "작곡": "노래", "bgm": "노래", "동영상": "영상", "비디오": "영상",
       "릴스": "쇼츠", "자소서": "자기소개서", "레포트": "요약", "리포트": "요약", "통역": "번역", "녹취": "받아쓰기", "stt": "받아쓰기", "tts": "목소리", "성우": "목소리",
       "누끼": "배경", "개발": "코딩", "홈페이지": "웹사이트", "공짜": "무료", "챗지피티": "챗gpt", "쳇gpt": "챗gpt", "지피티": "gpt", "재미나이": "제미나이", "제미니": "제미나이",
       "컨퍼런스": "행사", "콘퍼런스": "행사", "전시회": "행사", "페스티벌": "행사", "세미나": "행사", "할인": "혜택", "무료체험": "혜택", "나노바나나": "제미나이", "나노 바나나": "제미나이", "클로드코드": "클로드 코드", "코덱스": "codex", "커서ai": "커서", "퍼플": "퍼플렉시티", "딥씨크": "딥시크", "그록": "grok", "미드저니": "midjourney", "소라": "sora", "수노ai": "수노", "캡컷": "capcut", "브루": "vrew", "노션": "notion", "뤼튼": "wrtn", "웹툰": "웹툰", "증명사진": "프로필", "사진복원": "복원", "옛날사진": "복원", "콜봇": "전화", "크롤링": "웹 자료", "앱만들기": "앱 만드는", "랜딩페이지": "홈페이지"}
body = ('<style>.sq{width:100%;padding:15px 16px;border:2px solid #5b4cf0;border-radius:16px;font-size:18px;box-sizing:border-box}.sk{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}'
        '.sk button{border:1px solid #d9dcef;background:#fff;border-radius:99px;padding:6px 12px;font-size:14px;cursor:pointer}.sk button.on,.sk button[aria-pressed=true]{background:#5b4cf0;color:#fff;border-color:#5b4cf0}'
        '.sr{list-style:none;padding:0}.sr li{border-bottom:1px solid #eef0f6;padding:12px 2px}.sr a{font-size:17px;font-weight:700;text-decoration:none}.sr .kd{display:inline-block;background:#eef0fb;color:#5b4cf0;border-radius:99px;padding:1px 8px;font-size:12px;margin-right:6px}'
        '.sr p{margin:4px 0 0;color:#555;font-size:14.5px}.sr mark{background:#fff3b0;padding:0}</style>'
        '<span class="meta" style="color:var(--brand);font-weight:700">🔍 통합 검색</span><h1>AI만렙 전체 검색</h1>'
        '<p>AI 도구·할 일·직업별 추천·비교·활용법·용어·행사·혜택·뉴스를 한 번에 찾아요.</p>'
        '<input class="sq" id="sq" type="search" placeholder="예: 피피티, 무료 그림, 유튜브 자막, AI 행사" autofocus>'
        '<div class="sk" id="sf" aria-label="AI 거르기"><button type="button" data-f="f">💸 무료로 시작</button><button type="button" data-f="n">🇰🇷 국산 AI</button><button type="button" data-f="o">가 한국어 잘 됨</button></div><div class="sk" id="sk"></div><p class="small" id="sc" style="color:#666"></p><ul class="sr" id="sr"></ul>'
        '<script>(function(){var SYN=' + json.dumps(SYN, ensure_ascii=False) + ',D=[],K="",F={},FB=document.getElementById("sf"),q=document.getElementById("sq"),R=document.getElementById("sr"),C=document.getElementById("sc"),B=document.getElementById("sk");'
        'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
        'function hl(s,ws){s=esc(s);ws.forEach(function(w){if(w.length<1)return;var i=s.toLowerCase().indexOf(w);if(i>=0)s=s.slice(0,i)+"<mark>"+s.slice(i,i+w.length)+"</mark>"+s.slice(i+w.length)});return s}'
        'function run(){var raw=q.value.trim().toLowerCase(),ws=raw.split(/\\s+/).filter(Boolean),ws2=ws.map(function(w){return SYN[w]||w}),FON=Object.keys(F).some(function(k){return F[k]});'
        'try{history.replaceState(null,"",raw?"?q="+encodeURIComponent(q.value.trim()):location.pathname)}catch(e){}'
        'var L=D.filter(function(x){var h=(x.t+" "+x.d+" "+x.k).toLowerCase();return (ws.length||FON)&&ws.every(function(w,i){return h.indexOf(w)>=0||h.indexOf(ws2[i])>=0})});'
        'var FK=Object.keys(F).filter(function(k){return F[k]});if(FK.length)L=L.filter(function(x){return x.k==="AI"&&FK.every(function(k){return x[k]===1})});L.forEach(function(x){var t=x.t.toLowerCase();x.s=ws.reduce(function(a,w,i){return a+(t.indexOf(w)>=0||t.indexOf(ws2[i])>=0?3:0)},0)+(x.k==="AI"?1:0);var nm=t.split(" - ")[0].trim(),q2=ws2.join(" ");if(nm===raw||nm===q2)x.s+=8;else if(nm.indexOf(raw)===0||nm.indexOf(q2)===0)x.s+=4;if((x.k==="할 일"||x.k==="직업별")&&ws.every(function(w,i){return w==="무료"||nm.indexOf(w)>=0||nm.indexOf(ws2[i])>=0}))x.s+=5});L.sort(function(a,b){return b.s-a.s});'
        'var ks={};L.forEach(function(x){ks[x.k]=(ks[x.k]||0)+1});B.innerHTML=(ws.length||FON)?["<button data-k=\\"\\" class=\\""+(K?"":"on")+"\\">전체 "+L.length+"</button>"].concat(Object.keys(ks).map(function(k){return "<button data-k=\\""+k+"\\" class=\\""+(K===k?"on":"")+"\\">"+k+" "+ks[k]+"</button>"})).join(""):"";'
        'var V=K?L.filter(function(x){return x.k===K}):L;C.textContent=(ws.length||FON)?(V.length?V.length+"개 찾았어요":"찾는 결과가 없어요. 다른 말로 찾아보거나 아래 바로가기를 눌러 보세요."):"전체 "+D.length+"개 페이지에서 찾아요.";'
        'R.innerHTML=V.slice(0,80).map(function(x){return "<li><span class=\\"kd\\">"+esc(x.k)+"</span><a href=\\""+esc(x.u)+"\\""+(x.x?" target=\\"_blank\\" rel=\\"nofollow noopener\\"":"")+">"+hl(x.t,ws.concat(ws2))+"</a><p>"+hl(x.d,ws.concat(ws2))+"</p></li>"}).join("")+(ws.length&&!V.length?"<li><a href=\\"/tasks/\\">✅ 할 일로 AI 찾기</a></li><li><a href=\\"/for/\\">👥 직업별 AI</a></li><li><a href=\\"/find/\\">🧭 질문 3개로 맞는 AI 찾기</a></li>":"")}'
        'var EX="<li style=\\"border:0\\"><p style=\\"margin:0 0 8px;color:#555;font-size:14px\\"><b>💡 이렇게 찾아보세요</b></p><div class=\\"sk\\"><button type=\\"button\\" data-q=\\"피피티\\">피피티</button><button type=\\"button\\" data-q=\\"무료 그림\\">무료 그림</button><button type=\\"button\\" data-q=\\"유튜브 자막\\">유튜브 자막</button><button type=\\"button\\" data-q=\\"쇼츠\\">쇼츠</button><button type=\\"button\\" data-q=\\"엑셀\\">엑셀</button><button type=\\"button\\" data-q=\\"자기소개서\\">자기소개서</button><button type=\\"button\\" data-q=\\"번역\\">번역</button><button type=\\"button\\" data-q=\\"노래\\">노래</button><button type=\\"button\\" data-q=\\"받아쓰기\\">받아쓰기</button><button type=\\"button\\" data-q=\\"국산\\">국산</button><button type=\\"button\\" data-q=\\"회의록\\">회의록</button><button type=\\"button\\" data-q=\\"배경 지우기\\">배경 지우기</button><button type=\\"button\\" data-q=\\"코딩\\">코딩</button><button type=\\"button\\" data-q=\\"공부\\">공부</button></div></li>";var _run=run;run=function(){_run();if(!q.value.trim())R.innerHTML=EX};R.onclick=function(e){var b=e.target.closest("button[data-q]");if(!b)return;q.value=b.dataset.q;K="";run();q.focus()};'
        'FB.onclick=function(e){var b=e.target.closest("button");if(!b)return;var k=b.dataset.f;F[k]=!F[k];b.className=F[k]?"on":"";b.setAttribute("aria-pressed",F[k]?"true":"false");K="";run()};B.onclick=function(e){var b=e.target.closest("button");if(!b)return;K=b.dataset.k;run()};q.oninput=function(){K="";run()};'
        'fetch("/assets/search.json").then(function(r){return r.json()}).then(function(d){D=d;try{var u=new URLSearchParams(location.search).get("q");if(u)q.value=u}catch(e){}run()})})();</script>')
page('/search/', 'AI만렙 통합 검색 - AI 도구·활용법·행사·뉴스 한 번에 찾기', 'AI만렙의 AI 도구, 할 일, 직업별 추천, 비교, 활용법, 용어, 행사, 혜택, 뉴스를 한 번에 검색해요.',
     '검색', body, [], 'AI만렙 통합 검색')
print('search', len(items))

# 검색창 바로 추천(자동 완성)용 가벼운 목록: 할 일 + AI (am.js가 검색창을 누를 때만 받아 감)
_g2 = {}
exec(open(os.path.join(HERE, 'aidb.py'), encoding='utf-8').read(), _g2)
_TK = _g2['TASKS']
_T2 = [x for x in _g2['TOOLS'] if not x[12].startswith('서비스 종료')]
_COL = ['#5b4cf0', '#10a37f', '#d97757', '#4285f4', '#e4405f', '#f59e0b', '#0ea5e9', '#8b5cf6', '#14b8a6', '#ef4444']
_cnt = {}
for x in _T2:
    for k in x[9]:
        _cnt[k] = _cnt.get(k, 0) + 1
_sug = {'t': [[x[0], x[1], x[4], x[5], 1 if x[3] == '한국' else 0, _COL[sum(map(ord, x[0])) % len(_COL)],
               ' '.join([x[0].replace('-', ' '), x[2], x[8]] + [_TK[k][0] for k in x[9] if k in _TK])] for x in _T2],
        'k': [[k, v[0], v[2], v[3], _cnt.get(k, 0)] for k, v in _TK.items() if _cnt.get(k, 0)],
        's': SYN}
json.dump(_sug, open('assets/suggest.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('suggest', len(_sug['t']), len(_sug['k']))
