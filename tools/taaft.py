#!/usr/bin/env python3
"""TAAFT식 구조: /tool/<도구>/ 상세, /task/<할 일>/, /tasks/ 허브, /saved/ 보관함, /submit/ 등록 신청, /new/ 새로 들어온 AI.
데이터는 tools/aidb.py. python3 tools/taaft.py"""
import os, json, re, datetime, html
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'grow.py')).read()
_g = {'__file__': os.path.join(HERE, 'grow.py')}
exec(_src[:_src.find('def prompt_box')], _g)
page, TODAY, E = _g['page'], _g['TODAY'], _g['E']
exec(open(os.path.join(HERE, 'aidb.py')).read())
os.chdir(os.path.dirname(HERE))
TODAY_D = datetime.date.fromisoformat(TODAY)
FREE = {'Y': '무료로 시작', 'L': '무료 맛보기', 'N': '유료'}
FCLS = {'Y': 'f', 'L': 'l', 'N': 'p'}
KO = {'Y': '한국어 잘 됨', 'L': '한국어 일부'}
T = [dict(zip(['s', 'n', 'co', 'nat', 'fr', 'ko', 'url', 'd', 'use', 'tasks', 'add', 'ours', 'st'], x)) for x in TOOLS]
BY = {t['s']: t for t in T}
ORDER = {t['s']: i for i, t in enumerate(T)}
COLORS = ['#5b4cf0', '#10a37f', '#d97757', '#4285f4', '#e4405f', '#f59e0b', '#0ea5e9', '#8b5cf6', '#14b8a6', '#ef4444']

CSS = ('<style>.tl2{list-style:none;margin:10px 0 18px;padding:0;border:1px solid #e6e8f0;border-radius:14px;overflow:hidden;background:#fff}'
       '.tl2 li{display:flex;gap:12px;align-items:flex-start;padding:13px 14px;border-top:1px solid #eef0f6}.tl2 li:first-child{border-top:0}'
       '.tl2 .ic{flex:none;width:40px;height:40px;border-radius:11px;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:17px}'
       '.tl2 .bd{flex:1;min-width:0}.tl2 .nm{font-weight:800;font-size:16.5px;text-decoration:none;color:inherit}.tl2 .nm:hover{color:#5b4cf0}'
       '.tl2 .ds{margin:3px 0 5px;font-size:14.5px;line-height:1.5;color:#333}.bg{display:inline-block;font-size:11.5px;border-radius:99px;padding:2px 8px;margin:2px 4px 2px 0;background:#f1f2f8;color:#444;text-decoration:none}'
       '.bg.f{background:#e6f7ee;color:#127a3e}.bg.l{background:#fff4dc;color:#8a5a00}.bg.p{background:#fde8e8;color:#a12121}.bg.t:hover{background:#e7e5ff}.bg.x{background:#ffe4e4;color:#b00020;font-weight:700}'
       '.tl2 .sv{flex:none;border:1px solid #dde;background:#fff;border-radius:10px;width:38px;height:38px;font-size:18px;cursor:pointer;color:#999}.tl2 .sv.on{color:#f59e0b;border-color:#f5c56b;background:#fff8e6}'
       '.tl2 .ag{font-size:12px;color:#888}.th2{display:flex;gap:14px;align-items:center;margin:6px 0 10px}.th2 .ic{width:60px;height:60px;border-radius:16px;font-size:26px;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}'
       '.th2 h1{margin:0;font-size:28px}.svbig{border:1px solid #f5c56b;background:#fff8e6;border-radius:12px;padding:11px 16px;font-weight:800;cursor:pointer;margin:6px 6px 6px 0;font-size:15px}'
       '.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px;margin:8px 0 18px}.tgrid a{display:flex;justify-content:space-between;gap:8px;border:1px solid #e3e5f0;border-radius:12px;padding:11px 13px;text-decoration:none;color:inherit;background:#fff}'
       '.tgrid a:hover{border-color:#5b4cf0}.tgrid b{font-weight:700}.tgrid small{color:#5b4cf0;font-weight:800}.warn{background:#fff1f1;border:1px solid #f3c0c0;border-radius:12px;padding:12px 14px;margin:10px 0}'
       '.kv{display:grid;grid-template-columns:110px 1fr;gap:6px 12px;font-size:15px;margin:10px 0 16px}.kv dt{color:#777}.kv dd{margin:0}</style>')
SAVEJS = ('<script>(function(){var K="am_saved";function g(){try{return JSON.parse(localStorage.getItem(K)||"[]")}catch(e){return[]}}function s(a){try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}}'
          'function paint(){var a=g();document.querySelectorAll("[data-sv]").forEach(function(b){var on=a.indexOf(b.dataset.sv)>=0;b.classList.toggle("on",on);if(b.classList.contains("svbig"))b.textContent=on?"★ 보관함에 저장됨":"☆ 내 AI 보관함에 저장";else{b.textContent=on?"★":"☆";b.title=on?"보관함에서 빼기":"보관함에 저장"}})}'
          'document.addEventListener("click",function(e){var b=e.target.closest("[data-sv]");if(!b)return;e.preventDefault();var a=g(),i=a.indexOf(b.dataset.sv);if(i>=0)a.splice(i,1);else a.unshift(b.dataset.sv);s(a.slice(0,200));paint()});paint()})();</script>')
NOTE = '<p class="small" style="color:#777">무료 범위·요금·기능은 자주 바뀌어요. 가입·결제 전에 공식 사이트에서 꼭 확인하세요. AI만렙은 소개하는 회사에서 돈을 받지 않습니다.</p>'


def color(s):
    return COLORS[sum(map(ord, s)) % len(COLORS)]


def ago(d):
    n = (TODAY_D - datetime.date.fromisoformat(d)).days
    return '오늘 추가' if n <= 0 else ('%d일 전 추가' % n if n < 30 else '')


def tasks_of(t):
    return [k for k in t['tasks'] if k in TASKS]


def row(t, show_tasks=True):
    b = '<span class="bg %s">%s</span><span class="bg">%s</span><span class="bg">%s</span>' % (FCLS[t['fr']], FREE[t['fr']], KO.get(t['ko'], ''), E(t['nat']))
    if t['st']:
        b = '<span class="bg x">⚠ 주의</span>' + b
    tk = ''.join('<a class="bg t" href="/task/%s/">%s</a>' % (k, E(TASKS[k][0])) for k in tasks_of(t)[:4]) if show_tasks else ''
    a = ago(t['add'])
    return ('<li><span class="ic" style="background:%s">%s</span><div class="bd"><a class="nm" href="/tool/%s/">%s</a> <span class="ag">%s%s</span>'
            '<p class="ds">%s</p>%s%s</div><button class="sv" data-sv="%s" aria-label="보관함">☆</button></li>'
            % (color(t['s']), E(t['n'][0]), t['s'], E(t['n']), E(t['co']), (' · ' + a) if a else '', E(t['d']), b, tk, t['s']))


def rank(ts):
    return sorted(ts, key=lambda t: (bool(t['st']), not t['ours'], {'Y': 0, 'L': 1, 'N': 2}[t['fr']], ORDER[t['s']]))


out = []
# --- 도구 상세
VS = set(os.listdir('vs')) if os.path.isdir('vs') else set()
VSKEY = {'chatgpt': 'chatgpt', 'claude': 'claude', 'gemini': 'gemini', 'grok': 'grok', 'deepseek': 'deepseek', 'copilot': 'copilot', 'perplexity': 'perplexity', 'wrtn': 'wrtn', 'notebooklm': 'notebooklm', 'midjourney': 'midjourney', 'suno': 'suno'}
for t in T:
    sims = sorted([u for u in T if u['s'] != t['s'] and not u['st'] and set(u['tasks']) & set(t['tasks'])],
                  key=lambda u: (-len(set(u['tasks']) & set(t['tasks'])), u['n']))[:6]
    vsl = []
    if t['s'] in VSKEY:
        for d in sorted(VS):
            p = d.split('-vs-')
            if len(p) == 2 and VSKEY[t['s']] in p:
                o = p[1] if p[0] == VSKEY[t['s']] else p[0]
                on = next((u['n'] for u in T if VSKEY.get(u['s']) == o), o)
                vsl.append('<a class="bg t" href="/vs/%s/">%s vs %s</a>' % (d, E(t['n']), E(on)))
    hows = [TASKS[k][4] for k in tasks_of(t) if TASKS[k][4]]
    hows = list(dict.fromkeys(hows))[:4]
    hown = {v: next(TASKS[k][0] for k in TASKS if TASKS[k][4] == v) for v in hows}
    body = (CSS + '<div class="th2"><span class="ic" style="background:%s">%s</span><div><h1>%s</h1><div class="small" style="color:#666">%s · %s · %s</div></div></div>'
            % (color(t['s']), E(t['n'][0]), E(t['n']), E(t['co']), E(t['nat']), E(FREE[t['fr']]))
            + ('<div class="warn">⚠ %s</div>' % E(t['st']) if t['st'] else '')
            + '<p style="font-size:17px">%s</p>' % E(t['d'])
            + ('<p><a class="cta" href="%s" target="_blank" rel="nofollow noopener">공식 사이트 열기 ↗</a><button class="svbig" data-sv="%s">☆ 내 AI 보관함에 저장</button></p>' % (t['url'], t['s']) if not t['st'].startswith('서비스 종료') else '')
            + '<dl class="kv"><dt>이럴 때</dt><dd>%s</dd><dt>무료</dt><dd>%s</dd><dt>한국어</dt><dd>%s</dd><dt>만든 곳</dt><dd>%s (%s)</dd></dl>'
            % (E(t['use']), E(FREE[t['fr']] + {'Y': ' — 가입하면 무료로 쓸 수 있어요', 'L': ' — 무료는 횟수·크레딧 제한, 계속 쓰려면 유료', 'N': ' — 무료로는 못 써요'}[t['fr']]), E(KO.get(t['ko'], '')), E(t['co']), E(t['nat']))
            + '<h2>이런 일에 써요</h2><p>' + ''.join('<a class="bg t" style="font-size:14px;padding:5px 11px" href="/task/%s/">%s %s</a>' % (k, TASKS[k][2], E(TASKS[k][0])) for k in tasks_of(t)) + '</p>'
            + (('<h2>AI만렙에서 더 보기</h2><p>' + ('<a class="bg t" href="%s">📘 %s 자세히</a>' % (t['ours'], E(t['n'])) if t['ours'] else '') + ''.join('<a class="bg t" href="%s">🛠 %s 활용법</a>' % (h, E(hown[h])) for h in hows) + ''.join(vsl[:6]) + '</p>') if (t['ours'] or hows or vsl) else '')
            + ('<h2>비슷한 AI</h2><ul class="tl2">' + ''.join(row(u, False) for u in sims) + '</ul>' if sims else '')
            + NOTE + '<p><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a><a class="cta g" href="/find/">🧭 나한테 맞는 AI 찾기</a></p>' + SAVEJS)
    faq = [('%s 무료예요?' % t['n'], {'Y': '네, 가입하면 무료로 시작할 수 있어요. 더 많이 쓰거나 고급 기능은 유료예요.', 'L': '무료로 맛보기(횟수·크레딧 제한)가 있고, 계속 쓰려면 유료예요.', 'N': '아니요, 유료로만 쓸 수 있어요.'}[t['fr']] + ' 요금은 자주 바뀌니 공식 사이트에서 확인하세요.'),
           ('%s 한국어 돼요?' % t['n'], {'Y': '한국어로 묻고 답하기가 잘 돼요.', 'L': '한국어 입력은 대부분 되지만 화면이나 결과 일부가 영어예요.'}.get(t['ko'], '')),
           ('%s 말고 비슷한 AI는?' % t['n'], (', '.join(u['n'] for u in sims) + ' 등이 비슷한 일을 해요.') if sims else 'AI만렙 할 일별 페이지에서 찾아보세요.')]
    title = '%s - %s 무료·한국어·비슷한 AI | AI만렙' % (t['n'], ('종료된 서비스' if t['st'].startswith('서비스 종료') else TASKS[tasks_of(t)[0]][0] if tasks_of(t) else 'AI'))
    out.append(page('/tool/%s/' % t['s'], title, ('%s: %s 무료 여부, 한국어 지원, 이럴 때 쓰면 좋은지, 비슷한 AI까지.' % (t['n'], t['d']))[:150],
                    '<a href="/tasks/">AI 찾기</a> › %s' % E(t['n']), body, faq, t['n']))

# --- 할 일 페이지
for k, (nm, grp, ic, kw, how) in TASKS.items():
    L = rank([t for t in T if k in t['tasks']])
    live = [t for t in L if not t['st'].startswith('서비스 종료')]
    free = [t['n'] for t in live if t['fr'] == 'Y']
    rel = [(k2, v) for k2, v in TASKS.items() if v[1] == grp and k2 != k]
    body = (CSS + '<span class="meta" style="color:var(--brand);font-weight:700">%s %s · 2026년 12월</span><h1>%s 추천 %d가지</h1>' % (ic, E(grp), E(nm), len(live))
            + '<p><strong>한 줄 요약</strong>: %s</p>' % (('무료로 바로 시작할 수 있는 건 <b>' + E(', '.join(free[:4])) + '</b>' + (' 등이에요.' if len(free) > 4 else '이에요.')) if free else '대부분 무료 맛보기 뒤 유료예요. 먼저 맛보기로 결과를 확인해 보세요.')
            + (('<div class="box">🛠 따라 하기: <a href="%s"><b>%s 방법과 복사용 질문</b></a></div>' % (how, E(nm.replace(' AI', '')))) if how else '')
            + '<ul class="tl2">' + ''.join(row(t) for t in L) + '</ul>' + NOTE
            + '<h2>고르는 법</h2><ul><li><b>돈을 안 쓰고 싶다</b> → <span class="bg f">무료로 시작</span> 표시부터.</li><li><b>한국어가 중요하다</b> → “한국어 잘 됨” 표시.</li><li><b>둘 중 고민</b> → 같은 요청을 둘 다 넣어 보세요. <a href="/vs/">AI 비교</a>에서 한 번에 할 수 있어요.</li><li>☆를 누르면 <a href="/saved/">내 AI 보관함</a>에 모아 둘 수 있어요.</li></ul>'
            + ('<h2>같은 분야 다른 일</h2><div class="tgrid">' + ''.join('<a href="/task/%s/"><b>%s %s</b><small>%d</small></a>' % (k2, v[2], E(v[0]), len([t for t in T if k2 in t['tasks']])) for k2, v in rel) + '</div>' if rel else '')
            + '<p><a class="cta g" href="/tasks/">✅ 할 일 전체 보기</a><a class="cta g" href="/find/">🧭 나한테 맞는 AI 찾기</a><a class="cta g" href="/submit/">➕ AI 서비스 등록 신청</a></p>' + SAVEJS)
    faq = [('%s 중 무료는?' % nm, ('무료로 시작할 수 있는 것: ' + ', '.join(free) + '.') if free else '대부분 무료 맛보기 뒤 유료예요.'),
           ('%s 뭘 써야 해요?' % nm, '한국어가 편하면 “한국어 잘 됨”, 돈을 안 쓰려면 “무료로 시작” 표시를 보고 2~3개를 직접 써 보세요. 같은 요청을 넣어 비교하면 바로 차이가 보여요.')]
    out.append(page('/task/%s/' % k, '%s 추천 %d가지 - 무료·한국어 비교 (2026) | AI만렙' % (nm, len(live)),
                    ('%s %d가지를 무료 여부·한국어 지원·쓰임새로 비교. %s' % (nm, len(live), kw))[:150],
                    '<a href="/tasks/">할 일로 AI 찾기</a> › ' + E(nm), body, faq, '%s 추천' % nm))

# --- 할 일 허브
hub = CSS + '<span class="meta" style="color:var(--brand);font-weight:700">✅ 할 일로 AI 찾기</span><h1>그 일엔 AI가 있어요: 할 일 %d가지로 찾기</h1>' % len(TASKS)
hub += '<p><strong>하고 싶은 일</strong>을 고르면 그 일에 맞는 AI를 무료 여부·한국어 지원과 함께 보여 드려요. 지금 AI <b>%d개</b>, 할 일 <b>%d가지</b>.</p>' % (len([t for t in T if not t['st'].startswith('서비스 종료')]), len(TASKS))
hub += '<div class="dfil" style="margin:10px 0"><input id="tq" type="search" placeholder="예) PPT, 자막, 번역, 노래" style="width:100%;padding:12px 14px;border:1px solid #ccd;border-radius:12px;font-size:16px" aria-label="할 일 찾기"></div>'
for g in GROUPS:
    ks = [(k, v) for k, v in TASKS.items() if v[1] == g]
    hub += '<h2 data-g>%s</h2><div class="tgrid">' % E(g) + ''.join('<a href="/task/%s/" data-t="%s"><b>%s %s</b><small>%d</small></a>' % (k, E((v[0] + ' ' + v[3]).lower()), v[2], E(v[0]), len([t for t in T if k in t['tasks']])) for k, v in ks) + '</div>'
hub += ('<p><a class="cta" href="/find/">🧭 30초 테스트로 찾기</a><a class="cta g" href="/new/">🆕 새로 들어온 AI</a><a class="cta g" href="/saved/">☆ 내 AI 보관함</a><a class="cta g" href="/submit/">➕ AI 등록 신청</a></p>'
        '<script>(function(){var q=document.getElementById("tq"),as=[].slice.call(document.querySelectorAll("[data-t]"));q.oninput=function(){var v=q.value.trim().toLowerCase();as.forEach(function(a){a.style.display=!v||a.dataset.t.indexOf(v)>=0?"":"none"})}})();</script>')
out.append(page('/tasks/', '할 일로 AI 찾기 - PPT·자막·번역·그림·노래 %d가지 일별 AI 추천 | AI만렙' % len(TASKS),
                '하고 싶은 일을 고르면 맞는 AI를 무료 여부·한국어 지원과 함께 추천. 글쓰기, 공부, 이미지, 영상, 목소리, 업무, 코딩, 한국 AI까지 %d가지.' % len(TASKS),
                '할 일로 AI 찾기', hub, [('어떤 AI를 써야 할지 모르겠어요', '하고 싶은 일을 고르면 그 일에 맞는 AI를 무료·한국어 표시와 함께 보여 드려요. 30초 테스트(/find/)도 있어요.')], '할 일로 AI 찾기'))

# --- 새로 들어온 AI
NEW = sorted([t for t in T if not t['st'].startswith('서비스 종료')], key=lambda t: (t['add'], t['n']), reverse=True)
nb = CSS + '<span class="meta" style="color:var(--brand);font-weight:700">🆕 매일 업데이트</span><h1>새로 들어온 AI</h1><p>AI만렙이 새로 확인해 추가한 AI예요. 매일 늘어나요.</p>'
cur = None
for t in NEW:
    if t['add'] != cur:
        if cur:
            nb += '</ul>'
        cur = t['add']
        nb += '<h2>%s</h2><ul class="tl2">' % datetime.date.fromisoformat(cur).strftime('%Y년 %-m월 %-d일')
    nb += row(t)
nb += '</ul><p><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a><a class="cta g" href="/submit/">➕ AI 등록 신청</a></p>' + SAVEJS
out.append(page('/new/', '새로 들어온 AI - 최신 AI 서비스 매일 업데이트 | AI만렙', '새로 나온 AI와 AI만렙에 새로 추가된 AI 서비스를 날짜별로. 무료 여부·한국어 지원·쓰임새까지.', '새로 들어온 AI', nb, [], '새로 들어온 AI'))

# --- 보관함
IDX = {t['s']: [t['n'], t['co'], t['d'], t['fr'], t['ko'], t['nat'], color(t['s'])] for t in T}
json.dump(IDX, open('assets/ai-index.json', 'w'), ensure_ascii=False, separators=(',', ':'))
sv = (CSS + '<h1>☆ 내 AI 보관함</h1><p>AI 이름 옆 ☆를 누르면 여기에 모여요. 이 휴대폰·브라우저에만 저장돼요(가입 필요 없음).</p><ul class="tl2" id="svl"></ul><p id="sve"></p>'
      '<p><a class="cta g" href="/tasks/">✅ 할 일로 AI 찾기</a><a class="cta g" href="/tools/">🧰 AI 도구 모음</a></p>'
      '<script>(function(){var F={Y:["f","무료로 시작"],L:["l","무료 맛보기"],N:["p","유료"]};function e(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
      'var a=[];try{a=JSON.parse(localStorage.getItem("am_saved")||"[]")}catch(x){}if(!a.length){document.getElementById("sve").innerHTML="아직 저장한 AI가 없어요. <a href=\\"/tasks/\\">할 일로 AI 찾기</a>에서 ☆를 눌러 보세요.";return}'
      'fetch("/assets/ai-index.json").then(function(r){return r.json()}).then(function(I){document.getElementById("svl").innerHTML=a.filter(function(s){return I[s]}).map(function(s){var t=I[s],f=F[t[3]];'
      'return "<li><span class=\\"ic\\" style=\\"background:"+t[6]+"\\">"+e(t[0][0])+"</span><div class=\\"bd\\"><a class=\\"nm\\" href=\\"/tool/"+s+"/\\">"+e(t[0])+"</a> <span class=\\"ag\\">"+e(t[1])+"</span><p class=\\"ds\\">"+e(t[2])+"</p><span class=\\"bg "+f[0]+"\\">"+f[1]+"</span></div><button class=\\"sv\\" data-sv=\\""+s+"\\">☆</button></li>"}).join("");'
      'document.dispatchEvent(new Event("svpaint"))})})();</script>' + SAVEJS.replace('paint()})();</script>', 'paint();document.addEventListener("svpaint",paint)})();</script>'))
out.append(page('/saved/', '내 AI 보관함 | AI만렙', '마음에 드는 AI를 ☆로 저장해 두고 한곳에서 보는 내 AI 보관함.', '내 AI 보관함', sv, [], '내 AI 보관함'))

# --- 등록 신청
sb = ('<h1>➕ AI 서비스 등록 신청</h1><p>AI만렙에 소개되길 원하는 AI 서비스를 알려 주세요. <b>지금은 무료로 등록</b>해요. 공식 사이트로 내용을 확인한 뒤 맞는 할 일 페이지에 넣어 드립니다(보통 1~3일).</p>'
      '<form id="sf" class="qz" style="border:1px solid #e3e5f0;border-radius:16px;padding:16px;background:#fff">'
      '<p><label>서비스 이름<br><input name="n" required style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>공식 주소<br><input name="u" type="url" required placeholder="https://" style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>한 줄 소개<br><input name="d" maxlength="80" required style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>무료로 쓸 수 있나요?<br><select name="f" style="padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"><option>무료로 시작 가능</option><option>무료 체험·크레딧</option><option>유료만</option></select></label></p>'
      '<p><label>어떤 일에 쓰나요? (예: PPT 만들기, 자막)<br><input name="t" style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><label>연락받을 이메일<br><input name="e" type="email" required style="width:100%;padding:10px;border:1px solid #ccd;border-radius:10px;font-size:16px"></label></p>'
      '<p><button class="cta" style="border:0;cursor:pointer">메일로 신청하기</button></p><p class="small" style="color:#777">버튼을 누르면 내용이 채워진 메일 창이 열려요. 보내기만 누르면 신청 끝. 사실과 다른 내용은 싣지 않아요.</p></form>'
      '<h2>이렇게 소개돼요</h2><ul><li>AI 상세 페이지(무료·한국어·이럴 때·비슷한 AI)</li><li>맞는 “할 일” 페이지 목록</li><li>「새로 들어온 AI」에 날짜와 함께</li></ul>'
      '<script>document.getElementById("sf").onsubmit=function(ev){ev.preventDefault();var f=this,v=function(k){return f.elements[k].value};var b="서비스 이름: "+v("n")+"\\n공식 주소: "+v("u")+"\\n한 줄 소개: "+v("d")+"\\n무료: "+v("f")+"\\n쓰임새: "+v("t")+"\\n연락처: "+v("e");'
      'location.href="mailto:rnrwndgur124@naver.com?subject="+encodeURIComponent("[AI만렙 등록 신청] "+v("n"))+"&body="+encodeURIComponent(b)};</script>')
out.append(page('/submit/', 'AI 서비스 등록 신청 (무료) | AI만렙', '내 AI 서비스를 AI만렙에 무료로 등록 신청하세요. 확인 후 할 일별 페이지와 새로 들어온 AI에 소개됩니다.', 'AI 등록 신청', sb, [], 'AI 서비스 등록 신청'))

sm = open('sitemap.xml').read()
add = ''.join('<url><loc>https://aimanleb.com%s</loc><lastmod>%s</lastmod></url>\n' % (p, TODAY) for p in out if 'https://aimanleb.com' + p + '<' not in sm and p != '/saved/')
open('sitemap.xml', 'w').write(sm.replace('</urlset>', add + '</urlset>'))
open('/tmp/newurls.txt', 'w').write('\n'.join('https://aimanleb.com' + p for p in out if p != '/saved/'))
print(len(out), 'pages;', len(T), 'tools;', len(TASKS), 'tasks')
