#!/usr/bin/env python3
"""꼬마 검객 키우기 공식 사이트 생성기. python3 build.py <출력 폴더> [클라우드플레어 통계 토큰]"""
import os, sys, json, html
from PIL import Image
OUT = sys.argv[1]; CF = sys.argv[2] if len(sys.argv) > 2 else ''
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(OUT, 'img') if os.path.isdir(os.path.join(OUT, 'img')) else os.path.join(HERE, 'site', 'img')
BASE = 'https://aimanleb.com'; NAME = '꼬마 검객 키우기'; TODAY = '2026-12-28'
# 출시되면 STORE에 구글 플레이 주소를 넣고 다시 만들면 모든 단추가 바뀐다
STORE = 'https://play.google.com/store/apps/details?id=com.tteoksang.kkomageomgaek'
# 원스토어: 상품 번호 0001015987. 원스토어 앱을 여는 주소는 원스토어 개발자 문서의 딥링크다
ONE_INTENT = 'intent://common/product/0001015987#Intent;scheme=onestore;action=android.intent.action.VIEW;category=android.intent.category.BROWSABLE;S.browser_fallback_url=https%3A%2F%2Faimanleb.com%2Fone%2F%3Fno;end'
# 토스가 열리면 여기에 토스 주소를 넣고 다시 만든다(가게 간판의 토스 QR은 /toss/ 로 온다)
TOSS = ''
# 오픈채팅 주소(https://open.kakao.com/o/...)를 넣으면 게시판에 입장 단추가 생긴다
OPENTALK = 'https://open.kakao.com/o/gIbJHs3i'
# 받는 곳: (이름, 상태, 주소). 주소가 생기면 넣는다. 넣으면 누르는 단추가 된다
WHERE = [('구글 플레이','지금 받기',STORE),('웹','설치 없이 바로 하기','/play/'),('원스토어','원스토어 앱에서 하기','/one/'),('토스','곧 열립니다',''),('애플 앱스토어','준비 중입니다','')]
STATUS = '구글 플레이에서 무료로 받을 수 있습니다'

PD = [
 ('gyeonggi','경기도',40,50,'한양 수원 개성 강화 광주 양주 여주 파주','여정의 첫 도입니다. 한양 성문 앞에서 출발해 수원·개성을 거쳐 파주까지 올라갑니다. 여기서 강화와 스킬에 손을 익히고, 궁수 진량화와 법사 문다람을 맞이합니다.'),
 ('chungbuk','충청북도',56,58,'충주 청주 제천 보은 단양 옥천 영동 괴산','바다가 없는 도입니다. 충주의 강과 사과밭, 단양의 절벽처럼 물길과 바위가 이어지는 풍경에서 싸웁니다.'),
 ('chungnam','충청남도',30,61,'공주 홍주 부여 서산 논산 온양 태안 보령','공주와 부여, 옛 백제의 도읍 두 곳이 나란히 들어 있습니다. 뒤로 갈수록 태안·보령의 서해 바닷가로 풍경이 바뀝니다.'),
 ('jeonbuk','전라북도',38,71,'전주 익산 남원 군산 정읍 김제 고창 무주','전주의 기와집 골목과 누렇게 익은 김제 들판이 이어집니다. 마지막 고을 무주에서 산길로 접어듭니다.'),
 ('jeonnam','전라남도',32,82,'나주 광주 순천 목포 여수 담양 해남 진도','나주의 배꽃, 담양의 대숲, 진도의 거센 물살까지 남도 여덟 고을입니다. 땅끝 해남을 지나면 바다를 건널 차례입니다.'),
 ('jeju','제주도',16,94,'제주 조천 성산 정의 서귀 대정 한림 한라산','섬을 한 바퀴 돌고 마지막에 한라산을 오릅니다. 정의와 대정은 조선 시대 제주에 있던 고을 이름입니다.'),
 ('gyeongnam','경상남도',57,78,'진주 동래 김해 통영 밀양 함양 거제 남해','김해의 둥근 고분과 남해안 포구를 지납니다. 동래는 지금의 부산 자리에 있던 고을입니다.'),
 ('gyeongbuk','경상북도',72,66,'경주 안동 대구 상주 영주 문경 포항 울릉도','경주의 첨성대와 돌탑에서 시작해 문경 고갯길을 넘고, 배를 타고 울릉도에서 끝납니다.'),
 ('gangwon','강원도',66,46,'원주 강릉 춘천 삼척 영월 정선 양양 금강산','산이 깊은 도입니다. 솔숲 속 절집과 동해를 지나 금강산에서 마무리합니다.'),
 ('hwanghae','황해도',27,42,'해주 황주 연안 곡산 봉산 재령 안악 장연','서해를 낀 북쪽 길의 입구입니다. 성벽을 두른 해주와 넓은 억새밭이 펼쳐집니다.'),
 ('pyeongnam','평안남도',33,30,'평양 안주 성천 진남포 순천 강동 덕천 양덕','대동강을 내려다보는 평양 누각에서 시작합니다. 마지막 고을 양덕은 예부터 온천으로 알려진 곳입니다.'),
 ('pyeongbuk','평안북도',25,20,'의주 정주 영변 강계 선천 철산 삭주 초산','의주에서 압록강을 만납니다. 조선에서 중국으로 가는 길목이던 고을입니다.'),
 ('hamnam','함경남도',56,24,'함흥 원산 북청 단천 영흥 홍원 갑산 삼수','눈이 쌓이기 시작합니다. 끝 고을 삼수와 갑산은 "삼수갑산"이라는 말이 나온 험한 산골입니다.'),
 ('hambuk','함경북도',78,12,'경성 길주 회령 명천 부령 종성 무산 백두산','두만강을 따라가다 백두산에 닿습니다. 이 여정의 마지막 도입니다.'),
]
NAV = [('/download/','게임 하기'),('/map/','팔도 지도'),('/heroes/','캐릭터'),('/guide/','키우는 법'),('/community/','주막 게시판'),('/news/','소식'),('/story/','제작 일지'),('/faq/','자주 묻는 질문')]

def im(n, alt, cls='', lazy=True, scale=1):
    w, h = Image.open(os.path.join(IMG, n)).size
    return f'<img src="/img/{n}" width="{int(w*scale)}" height="{int(h*scale)}" alt="{html.escape(alt)}"' + (f' class="{cls}"' if cls else '') + (' loading="lazy"' if lazy else '') + '>'

def qr(text, label):
    import segno
    q = segno.make(text, error='m', micro=False); n = q.symbol_size(border=0)[0]; d = []
    for y, row in enumerate(q.matrix):
        x = 0
        while x < n:
            x0 = x
            while x < n and row[x]: x += 1
            if x > x0: d.append(f'M{x0} {y}h{x-x0}v1h-{x-x0}z')
            else: x += 1
    return f'<svg class="qr" viewBox="-3 -3 {n+6} {n+6}" shape-rendering="crispEdges" role="img" aria-label="{label}"><path fill="#fff" d="M-3-3h{n+6}v{n+6}H-3z"/><path fill="#0c1030" d="{"".join(d)}"/></svg>'

def cta(big=True, one=True):
    if STORE: return f'<a class="btn gold" href="{STORE}" rel="noopener">구글 플레이에서 받기</a>' + ('<a class="btn gold" href="/one/">원스토어에서 하기</a>' if one else '') + '<a class="btn gold" href="/play/">웹에서 바로 하기</a>'
    return f'<span class="state"><i></i>{STATUS}</span>'

BUB = '<svg viewBox="0 0 64 60" aria-hidden="true"><path fill="#241a12" d="M32 4C15.400 4 2 14.600 2 27.700c0 8.500 5.700 15.900 14.200 20.100L13 58.500c-.3 1 .9 1.800 1.800 1.200L27.500 51c1.500.2 3 .3 4.500.3 16.600 0 30-10.600 30-23.600S48.600 4 32 4z"/></svg>'
def talk(): return f'<a class="talk" href="{OPENTALK}" target="_blank" rel="noopener">{BUB}<span><b>카카오톡 오픈채팅방</b><small>공략, 질문, 버그 신고를 만든 사람과 바로 이야기하세요</small></span><em>들어가기</em></a>' if OPENTALK else ''
def where(): return '<ul class="where">' + ''.join(f'<li>{"<a href=" + chr(34) + u + chr(34) + ">" if u else "<div>"}<b>{n}</b><span>{t}</span>{"</a>" if u else "</div>"}</li>' for n, t, u in WHERE) + '</ul>'

CSS = open(os.path.join(HERE,'style.css'),encoding='utf-8').read(); JS = open(os.path.join(HERE,'battle.js'),encoding='utf-8').read()

PAGES = {}
BAN = {'/download/':'op_gate','/community/':'bt4','/map/':'bg-gyeongbuk','/heroes/':'op_gate','/guide/':'bt1','/news/':'op_king','/story/':'op_yokai','/faq/':'bg-pyeongnam','/contact/':'bg-pyeongbuk','/privacy/':'bg-gangwon','/terms/':'bg-gangwon'}
def page(path, title, desc, body, index=True, extra=''):
    if path in BAN:
        h = body.find('<h1>'); e = body.find('</h1>') + 5; h1 = body[h:e]
        body = f'<div class="ban" style="background-image:url(/img/{BAN[path]}.jpg)"><div class="wrap">{h1 if path != "/heroes/" else "<h1>캐릭터</h1>"}</div></div>' + (body[:h] + body[e:] if '<h1>' in body else body)
    nav = ''.join(f'<a href="{u}"' + (' aria-current="page"' if u == path else '') + f'>{t}</a>' for u, t in NAV)
    ld = {"@context":"https://schema.org","@type":"VideoGame","name":"꼬마 검객 키우기 : 방치형 RPG","genre":"방치형 RPG","gamePlatform":["Android","Web browser"],"inLanguage":"ko","url":BASE+'/',"image":BASE+'/img/hero.jpg',"author":{"@type":"Organization","name":"영상떡상레이더"}} if path == '/' else None
    beacon = f'''<script>if(self===top){{var b=document.createElement("script");b.defer=true;b.src="https://static.cloudflareinsights.com/beacon.min.js";b.setAttribute("data-cf-beacon",'{{"token": "{CF}"}}');document.body.appendChild(b)}}else document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest("a[href]");if(!a||a.host===location.host&&/^http/.test(a.protocol))return;e.preventDefault();e.stopPropagation();var t=a.href.replace(/^mailto:|\\?.*$/g,""),d=document.createElement("div"),ok=function(y){{d.textContent=y?"주소를 복사했어요. 인터넷 창에 붙여 넣어 주세요":t;d.className="cpy";document.body.appendChild(d);setTimeout(function(){{d.remove()}},3200)}};try{{navigator.clipboard.writeText(t).then(function(){{ok(1)}},function(){{old()}})}}catch(x){{old()}}function old(){{var i=document.createElement("textarea");i.value=t;document.body.appendChild(i);i.select();var y=0;try{{y=document.execCommand("copy")}}catch(x){{}}i.remove();ok(y)}}}},true)</script>''' if CF else ''
    PAGES[path] = index
    doc = f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{html.escape(desc)}">{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="/favicon.png">{'<link rel="manifest" href="/play.webmanifest"><link rel="apple-touch-icon" href="/img/app192.png">' if path == '/download/' else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<script>if(self!==top)document.documentElement.className="inapp"</script><link rel="stylesheet" href="/style.css?v=1229a">{'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>' if ld else ''}
</head><body><header><div class="wrap"><a class="logo" href="/">꼬마 검객 키우기</a><nav aria-label="주 메뉴">{nav}</nav></div></header>
<main>{body}</main>
{'<a class="tfab" href="'+OPENTALK+'" target="_blank" rel="noopener">'+BUB+'오픈톡</a>' if OPENTALK and path != '/community/' else ''}
<footer><div class="wrap"><a href="{OPENTALK}" target="_blank" rel="noopener">카카오톡 오픈채팅</a><a href="/contact/">문의하기</a><a href="/privacy/">개인정보처리방침</a><a href="/terms/">이용약관</a><a href="/odds/">뽑기 확률</a><p>만든 곳: 영상떡상레이더 (대표 국중혁, 사업자등록번호 348-26-02083)<br>© 2026 영상떡상레이더. 게임 화면과 그림은 「꼬마 검객 키우기」에서 가져왔습니다.</p></div></footer>
<script src="/game.js?v=1228c" defer></script>{extra}<script>if("serviceWorker"in navigator)navigator.serviceWorker.getRegistrations().then(function(r){{r.forEach(function(x){{x.update()}})}}).catch(function(){{}})</script>{beacon}</body></html>'''
    d = OUT + path if path.endswith('/') else None
    f = os.path.join(d, 'index.html') if d else OUT + path
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(doc)

def towns(s): return '<ul class="towns">' + ''.join(f'<li>{t}</li>' for t in s.split()) + '</ul>'
def mapbox():
    pts = ' '.join(f'{p[2]},{p[3]}' for p in PD)
    b = ''.join(f'<button type="button" style="left:{p[2]}%;top:{p[3]}%" data-p="{i}" aria-pressed="{"true" if i==0 else "false"}">{p[1]}</button>' for i, p in enumerate(PD))
    v = ''.join(f'<div class="pv{" on" if i==0 else ""}" data-v="{i}">{im("bg-"+p[0]+".jpg","게임 속 "+p[1]+" 풍경")}<h3>{i+1}. {p[1]}</h3>{towns(p[4])}<p>{p[5]}</p></div>' for i, p in enumerate(PD))
    return f'<div class="mapw"><div class="map fr" role="group" aria-label="도를 누르면 고을이 보입니다"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polyline points="{pts}" fill="none" stroke="#ffd04a" stroke-width="2.5" stroke-dasharray="4 4" vector-effect="non-scaling-stroke"/></svg>{b}</div><div aria-live="polite">{v}</div></div>'

# 동료 카드 29명. 이름과 한 줄 설명은 게임의 동료 카드 화면(MV.CARDL) 그대로다. 게임이 바뀌면 같이 고친다
GRADE = {'M':'신화','L':'레전드리','U':'유니크','H':'영웅'}
ALLY = [["M", [["c18", "저승사자", "두령도 두려워하는 사자"], ["c19", "청룡", "푸른 용의 기운을 두른 장수"], ["c20", "백호", "흰 호랑이의 기운을 두른 무사"], ["c21", "주작", "붉은 봉황의 기운을 두른 여인"], ["c22", "현무", "거북과 뱀의 기운을 두른 노장"]]],
  ["L", [["c12", "장군신", "붉은 갑옷의 수호신"], ["c14", "산신령", "백호와 함께 산을 지켜요"], ["c30", "바리공주", "저승에서 생명꽃을 가져온 공주"], ["c31", "처용", "춤으로 역귀를 쫓아요"], ["c32", "염라 판관", "명부에 적힌 급소를 짚어요"], ["c33", "치우천왕", "싸움에서 져 본 적 없는 전쟁의 신"], ["c34", "용왕", "바다를 다스리는 늙은 임금"], ["c35", "칠성 선녀", "북두칠성의 별빛을 내려요"]]],
  ["U", [["c11", "여우 아씨", "아홉 꼬리의 홀림"], ["c13", "용왕 왕자", "여의주의 힘"], ["c17", "선녀", "하늘에서 내려온 선녀"], ["c23", "검객 무영", "삿갓 아래 그림자 같은 검"], ["c24", "도사 전우치", "부적 한 장으로 판을 뒤집어요"], ["c25", "화랑 설랑", "눈길을 달리는 꽃 같은 화랑"], ["c26", "인어 아씨", "진주 눈물이 상처를 씻어요"], ["c27", "삼족오 궁사", "해를 쏘아 떨어뜨리는 활"], ["c28", "도깨비 왕자", "방망이 한 방에 뚝딱"], ["c29", "달무녀 항아", "달빛으로 기운을 채워요"]]],
  ["H", [["c1", "만신 할머니", "굿으로 기운을 북돋아요"], ["c4", "무희 연화", "부채춤처럼 날렵하게"], ["c6", "대장장이 쇠돌", "칼날을 더 날카롭게"], ["c9", "사냥꾼 범돌", "호랑이도 잡는 눈썰미"], ["c10", "승병 무진", "염주로 마음을 다잡아요"], ["c16", "달토끼", "절구 찧는 달의 토끼"]]]]
def ally(r, L): return f'<h3 class="gr g{r}">{GRADE[r]} <small>{len(L)}명</small></h3><div class="cards">' + ''.join(f'<figure class="g{r}">{im("h-"+k+".webp", n)}<figcaption><b>{n}</b>{d}</figcaption></figure>' for k, n, d in L) + '</div>'
NEW = [('n-tower.jpg','한계의 탑','한계의 탑에서 요괴 마왕과 싸우는 장면','50층까지 층마다 다른 보스가 기다립니다. 앞 층을 깨야 다음 층이 열리고, 하드 탑도 따로 있습니다.'),('n-raid.jpg','보스 토벌','머리 셋 달린 해태왕이 불덩이를 쏘는 장면','화염 뿔 마귀, 돌장승 거신, 삼두 해태왕. 60초 안에 쓰러뜨리고, 빨리 잡을수록 보상 등급이 오릅니다.'),('n-night.jpg','백귀야행','국이연이 사방에서 몰려오는 요괴를 베는 장면','신수 하나를 데리고 5분을 버팁니다. 직접 움직이며 기술을 고르고, 모두 50단계입니다.')]
def newplay(): return '<div class="tale">' + ''.join(f'<figure class="fr">{im(g,a)}<figcaption><b>{t}</b>{d}</figcaption></figure>' for g, t, a, d in NEW) + '</div>'

# ───────── 첫 화면
import random; random.seed(7)
PET = ''.join(f'<i class="pet" style="left:{random.randint(4,122)}%;animation-duration:{random.randint(9,17)}s;animation-delay:-{random.randint(0,16)}s"></i>' for _ in range(16))
CH = [('guk','국이연','검객','gukp.jpg','맨 앞에서 칼로 길을 엽니다. 필살기를 쓰면 칼이 불길에 휩싸입니다.'),('jin','진량화','궁수','jin.jpg','뒤에서 화살을 쏩니다. 요괴가 닿기도 전에 먼저 맞힙니다.'),('mun','문다람','법사','mun.jpg','부적을 던지고 번개를 내립니다. 갓 아래 푸른 눈이 빛나면 피하세요.'),('gukf','국이연 (여)','검객','ult-gukf.jpg','같은 검객의 다른 모습입니다. 분홍 검기를 두릅니다.')]
def select():
    p = ''.join(f'<button type="button" data-h="{k}" aria-pressed="{"true" if i==0 else "false"}"><img src="/img/{im_}" alt="" width="58" height="58" loading="lazy">{n}</button>' for i,(k,n,j,im_,d) in enumerate(CH))
    v = ''.join(f'<div class="hero-v{" on" if i==0 else ""}" data-h="{k}"><video src="/media/{k}.mp4" poster="/img/ult-{k}.jpg" muted loop playsinline preload="{"metadata" if i==0 else "none"}" aria-label="{n} 필살기 장면"></video><div><h3>{n}</h3><p>{j}. {d}</p></div></div>' for i,(k,n,j,im_,d) in enumerate(CH))
    return f'<div class="select fr"><div class="pick" role="group" aria-label="캐릭터 고르기">{p}</div><div>{v}</div></div>'
UB = ''.join(f'<button type="button" class="ub" data-u="{k}"><img src="/img/ult-{k}.jpg" alt="" width="56" height="56" loading="lazy"><span>{n}<small>필살기 쓰기</small></span></button>' for k,n in [('mun','문다람'),('jin','진량화'),('guk','국이연')])
page('/', '꼬마 검객 키우기 공식 사이트 | 조선팔도 방치형 RPG', '조선팔도 112개 고을의 요괴를 물리치는 방치형 RPG 「꼬마 검객 키우기」 공식 사이트. 동료 29명, 한계의 탑, 보스 토벌, 백귀야행, 팔도 지도와 최신 소식.',
f'''<div class="hero"><picture><source media="(max-width:640px)" srcset="/img/hero-m.jpg">{im("hero.jpg","꼬마 검객 키우기 : 방치형 RPG. 활을 든 진량화, 붉은 머리의 국이연, 갓을 쓴 문다람",lazy=False)}</picture>{PET}<div class="in"><p>요괴가 들끓는 조선팔도, 꼬마 검객이 간다</p><div class="row">{cta()}<a class="btn" href="#battle">맛보기 전투</a></div></div><a class="hqr dl" href="{STORE}" rel="noopener">{qr(STORE,"구글 플레이로 가는 QR")}<b>폰으로 찍으면<br>바로 설치</b></a></div>
<div class="wrap">{talk()}</div>
<section class="sec"><div class="wrap"><h1>붉은 달이 뜬 밤</h1><div class="tale">
<figure class="fr">{im("op_yokai.jpg","붉은 달 아래 구미호가 요괴 떼를 이끌고 마을을 덮치는 장면")}<figcaption><b>요괴가 내려왔다</b>붉은 달 아래 꼬리 아홉 달린 여우가 요괴 떼를 이끌고 마을을 덮칩니다.</figcaption></figure>
<figure class="fr">{im("op_king.jpg","임금이 무릎 꿇은 국이연에게 칼을 내리는 장면")}<figcaption><b>임금이 칼을 내리다</b>모두가 물러설 때 나선 것은 작은 아이였습니다. 임금은 국이연에게 칼을 맡깁니다.</figcaption></figure>
<figure class="fr">{im("op_gate.jpg","백성들의 배웅을 받으며 한양 성문 앞에서 칼을 든 국이연")}<figcaption><b>한양을 나서다</b>백성들의 배웅을 받으며 성문을 나섭니다. 끝은 백두산입니다.</figcaption></figure></div></div></section>
<section class="sec bt-sec"><div class="wrap"><h2>맛보기 전투</h2><p>셋이 알아서 싸웁니다. 요괴를 누르면 번개가 치고, 아래 단추를 누르면 필살기가 터집니다.</p>
<div class="bt fr" id="battle"><canvas role="img" aria-label="문다람, 진량화, 국이연이 요괴와 자동으로 싸우는 맛보기 전투"></canvas><div class="hud"><div><span class="place">경기 · 한양</span><div class="bar"><i></i></div></div><div class="coin">엽전 <b>0</b></div></div><div class="ubs">{UB}</div><div class="cut" aria-hidden="true"><video muted playsinline preload="none"></video><b></b></div></div>
<p class="note" style="margin-top:22px">게임 그림으로 만든 맛보기입니다. 실제 게임의 수치와 규칙은 다릅니다.</p></div></section>
<section class="sec"><div class="wrap"><h2>누구와 떠날까</h2>{select()}<div class="row" style="margin-top:28px"><a class="btn" href="/heroes/">동료와 요괴 더 보기</a></div></div></section>
<section class="sec pale"><div class="wrap"><h2>함께 싸울 동료 29명</h2><p>저승사자부터 달토끼까지, 우리 옛이야기 속 인물들이 동료로 나옵니다. 궁수 자리와 법사 자리에 마음에 드는 동료를 세우세요.</p><div class="strip">{"".join(im("h-"+k+".webp", n) for r, L in ALLY for k, n, d in L)}</div><div class="row"><a class="btn gold" href="/heroes/#ally">동료 29명 모두 보기</a></div></div></section>
<section class="sec"><div class="wrap"><h2>팔도 여정 밖의 싸움 셋</h2>{newplay()}</div></section>
<section class="sec mapsec"><div class="wrap"><h2>팔도 원정, 1,120단계</h2><p>14개 도, 112개 고을. 도를 누르면 지나가는 고을이 보입니다.</p>{mapbox()}<div class="row"><a class="btn" href="/map/">원정길 전체 보기</a></div></div></section>
<section class="sec end"><div class="wrap"><h2>지금 출정하세요</h2><p>구글 플레이와 원스토어에 나와 있고, 설치 없이 웹에서도 할 수 있습니다. 회원 가입은 없습니다.</p><div class="row" style="justify-content:center">{cta()}</div><p style="margin-top:20px">쿠폰 「꼬마검객」을 넣으면 곡옥 300개를 받습니다. 게임 안 설정 → 기타에서 2027년 1월 22일까지 쓸 수 있습니다.</p><div class="row"><a class="btn gold" href="/guide/">키우는 법 미리 보기</a><a class="btn" href="/news/">소식</a><a class="btn" href="/community/">주막 게시판</a><a class="btn" href="{OPENTALK}" target="_blank" rel="noopener">오픈톡 들어가기</a></div></div></section>
<button type="button" id="snd" aria-pressed="false">음악 켜기</button>''')

# ───────── 가게 간판 QR이 오는 쪽(주소를 바꾸지 말 것: 인쇄된 간판이 이 주소를 쓴다)
page('/one/', '원스토어에서 하기 | 꼬마 검객 키우기', '원스토어 앱에서 「꼬마 검객 키우기」를 바로 여는 쪽.',
f'''<section class="sec go"><div class="wrap nar"><h1>원스토어에서 하기</h1><p class="miss" id="no" hidden>이 휴대폰에는 원스토어 앱이 없는 것 같습니다. 아래에서 골라 주세요.</p>
<div id="ob"><p>단추를 누르면 원스토어 앱이 열리고 「꼬마 검객 키우기」가 나옵니다.</p><p><a class="btn gold big" id="og" href="{html.escape(ONE_INTENT)}">원스토어에서 열기</a></p>
<p class="note">안 열리면 원스토어 앱을 켜고 「꼬마 검객 키우기」를 찾아 주세요.</p></div>
<div id="ios" hidden><p>아이폰용 앱은 아직 준비 중입니다. 지금은 웹에서 해 볼 수 있습니다.</p><p><a class="btn gold big" href="/play/">웹에서 바로 하기</a></p></div>
<div class="alt dl" id="alt"><h2>원스토어 앱이 없다면</h2><div class="row">{cta(one=False)}</div></div></div></section>''', index=False,
extra='''<script>(function(){var g=function(i){return document.getElementById(i)},u=navigator.userAgent;if(/iPhone|iPad|iPod/.test(u)){g("ios").hidden=false;g("ob").hidden=true;g("alt").hidden=true}else if(/[?&]no/.test(location.search)){g("no").hidden=false;g("ob").hidden=true}})()</script>''')
page('/toss/', '토스에서 하기 | 꼬마 검객 키우기', '토스 앱에서 「꼬마 검객 키우기」를 여는 쪽.',
(f'''<section class="sec go"><div class="wrap nar"><h1>토스에서 하기</h1><p>단추를 누르면 토스 앱에서 게임이 열립니다.</p><p><a class="btn gold big" href="{html.escape(TOSS)}">토스에서 열기</a></p></div></section>''' if TOSS else
f'''<section class="sec go"><div class="wrap nar"><h1>토스판은 곧 열려요</h1><p>토스 앱 안에서 하는 판을 준비하고 있습니다. 열리면 이 QR 그대로 바로 들어가집니다.</p><div class="alt dl"><h2>지금 하고 싶다면</h2><div class="row">{cta()}</div></div></div></section>'''), index=False)

# ───────── 지도
provs = ''.join(f'<article class="prov" id="{p[0]}">{im("bg-"+p[0]+".jpg","게임 속 "+p[1]+" 풍경")}<h3>{i+1}. {p[1]}</h3>{towns(p[4])}<p>{p[5]}</p></article>' for i, p in enumerate(PD))
page('/map/', '팔도 지도: 14개 도 112개 고을 순서 | 꼬마 검객 키우기', '꼬마 검객 키우기의 진행 순서. 경기도 한양에서 함경북도 백두산까지 14개 도와 112개 고을, 이지·하드가 열리는 방식.',
f'''<section class="sec"><div class="wrap"><h1>팔도 지도</h1><p>한 도에 고을이 여덟 곳, 한 고을에 단계가 열 개 있습니다. 단계 끝마다 두령이 길을 막습니다. 열 단계를 넘으면 다음 고을로, 여덟 고을을 모두 지나면 그 도는 「퇴치 완료」입니다. 14개 도를 다 합치면 1,120단계입니다.</p>{mapbox()}</div></section>
<section class="sec pale"><div class="wrap two"><div><h2>이지를 깨야 하드가 열립니다</h2><p>같은 지도를 이지와 하드로 나눠 두 번 갑니다. 경기도 이지를 끝내면 경기도 하드가 열리고, 하드까지 밀면 충청북도로 넘어가는 순서입니다. 그래서 앞쪽 도에서 충분히 강해진 뒤 다음 도로 가게 됩니다.</p><p>게임 안 지도에서 깬 곳은 초록, 지금 싸우는 곳은 노랑, 아직 못 간 곳은 회색으로 보입니다.</p></div><div class="pic">{im("bg-tower.jpg","푸른 등불이 켜진 한계탑 안쪽")}</div></div></section>
<section class="sec"><div class="wrap"><h2>지나가는 순서대로 보기</h2><p class="note">고을 이름은 게임 안 순서와 같습니다. 경기도와 전라남도에 광주가, 전라남도와 평안남도에 순천이 한 번씩 나오는데 서로 다른 고을입니다.</p><div class="provs" style="margin-top:28px">{provs}</div></div></section>''')

# ───────── 캐릭터
page('/heroes/', '캐릭터: 국이연, 진량화, 문다람과 동료들 | 꼬마 검객 키우기', '꼬마 검객 키우기의 주인공 국이연과 동료 진량화, 문다람, 구미호 스킨, 신화부터 영웅까지 동료 카드 29명의 그림과 소개.',
f'''<section class="sec"><div class="wrap">{select()}</div></section><section class="sec pale"><div class="wrap two"><div><h2>국이연</h2><p>이 게임의 주인공, 꼬마 검객입니다. 남자와 여자 모습이 있고 둘 다 앞으로 내려치는 칼질 두 동작을 번갈아 씁니다. 파티의 맨 앞에 서기 때문에 장비를 챙길 때도 먼저 챙기는 편이 좋습니다.</p><p>싸우다 보면 게이지가 찹니다. 가득 차면 국이연, 진량화, 문다람의 필살기가 이어서 터집니다.</p></div><div class="pic">{im("ult.jpg","불꽃 칼을 휘두르는 국이연 필살기 그림")}</div></div>
<div class="wrap" style="margin-top:40px"><div class="trio" style="grid-template-columns:repeat(auto-fit,minmax(210px,1fr))"><div class="who"><div class="st">{im("guk.webp","국이연 남자")}</div><h3>국이연 (남)</h3></div><div class="who"><div class="st">{im("gukf.webp","국이연 여자")}</div><h3>국이연 (여)</h3></div><div class="who"><div class="st">{im("gumim.webp","구미호 스킨 남자")}</div><h3>구미호 스킨 (남)</h3></div><div class="who"><div class="st">{im("gumif.webp","구미호 스킨 여자")}</div><h3>구미호 스킨 (여)</h3></div></div><p class="note" style="margin-top:14px">구미호 스킨은 게임 안에서 미리 입어 볼 수 있습니다.</p></div></section>
<section class="sec pale"><div class="wrap"><h2>함께 걷는 동료</h2><div class="trio" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))"><div class="who"><div class="por">{im("jin.jpg","진량화")}</div><h3>진량화, 궁수</h3><p>머리를 땋아 내린 활잡이입니다. 뒤에 서서 화살을 쏘기 때문에 요괴가 국이연에게 닿기 전에 체력을 깎아 줍니다.</p></div><div class="who"><div class="por">{im("mun.jpg","문다람")}</div><h3>문다람, 법사</h3><p>갓과 푸른 도포 차림입니다. 부적을 던지고 번개를 내립니다. 세 사람 가운데 가장 뒤에 섭니다.</p></div></div></div></section>
<section class="sec" id="ally"><div class="wrap"><h2>동료 카드 29명</h2><p>진량화가 서는 궁수 자리와 문다람이 서는 법사 자리에 다른 동료를 세울 수 있습니다. 세운 동료는 싸움터에 나와 자기 기술로 싸웁니다. 세우지 않은 카드도 모아 두면 공격력과 체력 같은 능력치가 더해지니 버릴 카드가 없습니다.</p><p>카드는 「동료 뽑기」에서 얻고, 하루 한 번은 무료입니다. 등급은 신화가 가장 높습니다.</p>{"".join(ally(r, L) for r, L in ALLY)}</div></section>
<section class="sec pale"><div class="wrap two"><div><h2>필살기 한 방</h2><p>12월 28일에 필살기 화면을 새로 만들었습니다. 도트 조각이 모였다가 뻗어 나가고, 부딪히는 순간 산산이 흩어집니다. 국이연, 진량화, 문다람의 조각 모양과 색이 모두 다릅니다.</p><p>오른쪽 아래 「필살기 AUTO」를 켜 두면 게이지가 찰 때마다 알아서 씁니다. 두령 앞에서 아껴 두고 싶다면 끄세요.</p></div><div class="pic">{im("n-ult.jpg","진량화가 초록빛 큰 활을 펼치는 필살기 천궁 낙화")}</div></div></section>
<section class="sec"><div class="wrap"><h2>길에서 만나는 요괴들</h2><p>칼 든 쥐 도적, 낫을 든 허수아비, 얼굴 없는 귀신, 성벽 돌로 된 거인, 새총을 쏘는 너구리. 고을이 바뀌면 나오는 요괴도 달라집니다.</p><div class="mobs">{"".join(im(f"m{i}.webp",a) for i,a in [(1,"쥐 도적"),(2,"낫을 든 허수아비"),(3,"얼굴 없는 귀신"),(4,"돌 거인"),(5,"새총 너구리")])}</div></div></section>''')

# ───────── 키우는 법
page('/guide/', '키우는 법: 처음 시작하는 분을 위한 순서 | 꼬마 검객 키우기', '꼬마 검객 키우기 초보 안내. 강화, 스킬, 장비 합성, 동료 카드, 한계의 탑, 보스 토벌, 백귀야행까지 무엇부터 하면 되는지 순서대로 설명합니다.',
f'''<section class="sec"><div class="wrap"><h1>키우는 법</h1><p>싸움이 자동이라 할 일은 「번 것을 어디에 쓰느냐」입니다. 처음 켰다면 아래 순서대로 해 보세요. 게임 왼쪽에 뜨는 안내를 따라가도 거의 같은 순서입니다.</p>
<ol class="steps">
<li><div><h3>엽전은 공격력부터</h3><p>화면 아래에 공격력, 방어력, 엽전 획득 강화가 나란히 있습니다. 요괴를 빨리 잡을수록 엽전과 경험치가 빨리 들어오니 처음에는 공격력을 먼저 올리세요. 국이연이 자주 쓰러지기 시작하면 그때 방어력을 섞습니다.</p></div></li>
<li><div><h3>빈 스킬 칸을 남겨 두지 않기</h3><p>스킬 칸은 여섯 개입니다. 「배우기」가 뜬 칸은 바로 채우세요. 비어 있는 칸은 그만큼 손해입니다. 뒤쪽 두 칸은 레벨이 올라야 열립니다.</p></div></li>
<li><div><h3>주운 장비는 끼우고, 남는 것은 합치기</h3><p>요괴를 잡으면 무기와 장신구가 떨어집니다. 단계가 올라갈수록 장비가 나올 확률도 조금씩 오릅니다. 가방에 같은 장비가 쌓이면 합성으로 더 좋은 등급을 만드세요.</p></div></li>
<li><div><h3>동료 자리 채우기</h3><p>「동료 뽑기」는 하루 한 번 무료입니다. 새 카드가 나오면 궁수 자리나 법사 자리에 세워 보세요. 자리에 안 세워도 카드가 능력치를 올려 줍니다. 누가 있는지는 <a href="/heroes/#ally">동료 29명</a>에서 볼 수 있습니다.</p></div></li>
<li><div><h3>막히면 도전으로</h3><p>단계가 잘 안 넘어가면 「도전」을 눌러 보세요. 동료와 함께 1분 안에 바위를 부수는 시험입니다. 깨면 곡옥을 얻고, 곡옥은 뽑기에 씁니다. 시작 전에 예상 시간이 나오니 1분이 안 될 것 같으면 강화를 더 하고 오면 됩니다.</p></div></li>
<li><div><h3>자리를 비울 때는 그대로 두기</h3><p>끄고 나가도 최대 24시간까지 보상이 쌓입니다. 하루에 한 번은 들어와 받아야 넘치지 않습니다. 다시 켰을 때 쌓인 보상부터 받고, 1번으로 돌아가 엽전을 쓰세요.</p></div></li>
</ol></div></section>
<section class="sec pale"><div class="wrap"><h2>여정 밖의 싸움 셋</h2><p>「메뉴」의 레이드에 모여 있습니다. 세 곳 모두 들어가기 전에 권장 전투력과 내 전투력이 나란히 나오니, 먼저 비교하고 들어가세요.</p>{newplay()}
<h3 style="margin-top:34px">한계의 탑, 막히면 거기까지가 지금 실력</h3><p>한 층의 제한 시간은 1분입니다. 층을 처음 깰 때 곡옥과 엽전을 받고, 이미 깬 층의 보상은 매주 월요일부터 한 번 더 받을 수 있습니다. 주마다 탑 안에서만 듣는 강화 효과가 달라지니, 지난주에 막힌 층도 이번 주에 다시 가 볼 만합니다.</p>
<h3>보스 토벌, 보스마다 하루 한 번</h3><p>보스 셋의 보상을 하루 한 번씩 받을 수 있습니다. 지면 다시 도전할 수 있으니, 이길 수 있는 가장 높은 단계를 고르세요. 빨리 쓰러뜨릴수록 등급이 S에 가까워지고 보상도 커집니다. 보스마다 속성과 특기가 달라서, 바닥에 표시가 뜨면 무엇이 올지 미리 알 수 있습니다. 동료가 살아 있으면 공격력이 더해지니 방어력도 챙기세요.</p>
<h3>백귀야행, 여기만은 손으로</h3><p>신수 하나를 고르면 그 신수가 곁에서 같이 싸웁니다. 왼쪽 아래 막대로 움직이고, 레벨이 오를 때마다 기술을 하나씩 고릅니다. 2분 30초와 4분에 두령이 나옵니다. 1단계 권장 전투력은 3천, 50단계는 5억입니다. 쓰러져도 버틴 시간만큼 엽전과 곡옥을 주니 한 단계 높은 곳에 도전해도 손해가 없습니다. 단계를 깨면 받는 신수 구슬로 신수를 진화시킵니다.</p></div></section>
<section class="sec"><div class="wrap"><h2>단계가 안 넘어갈 때 살펴볼 것</h2><p>먼저 가방을 여세요. 끼운 것보다 좋은 장비가 들어 있거나 합칠 수 있는 장비가 쌓여 있는 경우가 많습니다. 그다음 스킬 칸이 비었는지, 새로 배울 수 있는 것이 있는지 봅니다. 둘 다 끝났다면 도전에서 곡옥을 모아 장비를 뽑을 차례입니다.</p><p>그래도 안 되면 잠시 두세요. 방치형이라 시간이 지나면 엽전이 쌓이고, 강화 몇 번이면 넘어갑니다.</p></div></section>
<section class="sec pale"><div class="wrap"><h2>게임에 나오는 말</h2>
<details open><summary>엽전</summary><p>요괴를 잡으면 나오는 기본 돈입니다. 공격력, 방어력, 엽전 획득을 강화할 때 씁니다.</p></details>
<details><summary>곡옥</summary><p>장비와 동료를 뽑을 때 쓰는 귀한 재화입니다. 도전, 한계의 탑, 보스 토벌에서 얻습니다. 현금으로 바꿀 수는 없습니다.</p></details>
<details><summary>두령</summary><p>단계 끝에서 길을 막는 강한 요괴입니다. 두령을 쓰러뜨려야 다음 단계로 갑니다.</p></details>
<details><summary>신수 구슬</summary><p>백귀야행 단계를 깨면 나옵니다. 신수를 새끼에서 성수, 영수, 각성으로 키울 때 씁니다.</p></details>
<details><summary>장비 강화</summary><p>희귀 등급부터 할 수 있습니다. 일반 등급 장비는 합치기로 등급부터 올리세요.</p></details>
<details><summary>쿠폰</summary><p>게임 안 설정 → 기타에서 넣습니다. 「꼬마검객」을 넣으면 곡옥 300개를 받고, 2027년 1월 22일까지 쓸 수 있습니다.</p></details>
<p class="note" style="margin-top:20px">2026년 12월 28일 최신판을 보고 썼습니다. 웹과 원스토어가 이 판입니다. 구글 플레이는 다음 업데이트에서 같은 내용이 됩니다.</p></div></section>''')

# ───────── 소식
page('/news/', '소식: 업데이트와 출시 기록 | 꼬마 검객 키우기', '꼬마 검객 키우기 업데이트 기록. 신화 영웅 다섯 명의 새 기술, 다섯 나라 말, 새 필살기 연출, 백귀야행 50단계, 새 보스 그림, 원스토어와 구글 플레이 출시.',
f'''<section class="sec"><div class="wrap"><h1>소식</h1><p>출시 상황과 바뀐 점을 날짜순으로 적습니다.</p><div class="row" style="margin:18px 0 10px">{cta()}</div>
<ul class="log">
<li><time datetime="2026-12-30">12월 30일</time><div><h3>신화 영웅 다섯 명이 새로 움직입니다</h3><p>저승사자, 청룡, 백호, 주작, 현무의 기술을 전부 다시 만들었습니다. 용이 숨을 뿜고, 백호가 달려들고, 현무가 땅을 울립니다. 맞는 순간 화면이 잠깐 멈추고, 영웅마다 타격 소리도 다릅니다. 피해량과 다시 쓰는 시간은 그대로입니다. 웹과 원스토어에 먼저 들어갔고, 구글 플레이에는 다음 업데이트로 올라갑니다.</p>{im("n-myth.jpg","신화 영웅 청룡의 기술 「용의 숨결」","np")}</div></li>
<li><time datetime="2026-12-30">12월 30일</time><div><h3>다섯 나라 말로 할 수 있습니다</h3><p>한국어에 더해 영어, 일본어, 중국어(번체), 베트남어가 들어갔습니다. 휴대폰 언어에 맞춰 저절로 바뀌고, 게임 안 설정에서 직접 고를 수도 있습니다.</p></div></li>
<li><time datetime="2026-12-28">12월 28일</time><div><h3>필살기 화면을 새로 만들었습니다</h3><p>도트 조각이 모이고, 뻗어 나가고, 부딪혀 흩어지는 연출로 바꿨습니다. 피해량과 다시 쓰는 시간은 그대로입니다. 게임을 켤 때 나던 여러 소리도 배경음만 남겼습니다.</p>{im("n-ult.jpg","진량화의 새 필살기 화면","np")}</div></li>
<li><time datetime="2026-12-28">12월 28일</time><div><h3>백귀야행이 50단계가 되었습니다</h3><p>권장 전투력 3천부터 5억까지 촘촘하게 나눴습니다. 예전 기록은 같은 전투력 자리로 옮겼습니다. 이제 쓰러져도 버틴 시간만큼 엽전과 곡옥을 줍니다. 자리를 비운 동안 쌓인 보상이 사라지던 문제도 고쳤습니다.</p></div></li>
<li><time datetime="2026-12-28">12월 28일</time><div><h3>웹에서도 할 수 있습니다</h3><p>이 사이트에서 설치 없이 바로 게임을 열 수 있습니다. 컴퓨터나 휴대폰에 내려받아 두면 인터넷이 끊겨도 됩니다. <a href="/download/">게임 하기</a>에서 시작하세요.</p></div></li>
<li><time datetime="2026-12-28">12월 28일</time><div><h3>구글 플레이에 나왔습니다</h3><p>심사를 통과해 누구나 무료로 받을 수 있습니다. 동료 29명, 한계의 탑, 보스 토벌, 새 백귀야행은 웹과 원스토어에 먼저 들어갔습니다. 구글 플레이는 새 판이 심사를 통과하면 이 자리에 알리겠습니다.</p></div></li>
<li><time datetime="2026-12-27">12월 27일</time><div><h3>보스와 요괴를 새로 그렸습니다</h3><p>한계의 탑 보스들과 일반 요괴 104마리의 도트를 새로 그리고 동작을 붙였습니다. 만신 할머니, 무희 연화, 대장장이 쇠돌, 달토끼, 사냥꾼 범돌, 승병 무진도 새 모습입니다.</p>{im("n-tower.jpg","한계의 탑 50층 요괴 마왕","np")}</div></li>
<li><time datetime="2026-12-25">12월 25일</time><div><h3>원스토어에 나왔습니다</h3><p>원스토어 앱에서 「꼬마 검객 키우기」를 찾으면 바로 할 수 있습니다. 새 판이 나오면 따로 받지 않아도 최신판으로 열립니다. <a href="/one/">원스토어에서 하기</a></p></div></li>
<li><time datetime="2026-12-23">12월 23일</time><div><h3>공식 사이트를 열었습니다</h3><p>맛보기 전투를 눌러 보고 팔도 지도와 캐릭터, 키우는 법을 볼 수 있습니다. 가입 없이 글을 쓰는 주막 게시판도 열었습니다. 활잡이 진량화의 기술 화면을 더 크고 화려하게 바꾸는 일과, 새 영웅 동료 여섯 명을 만드는 일을 함께 하고 있습니다.</p></div></li>
<li><time datetime="2026-12-22">12월 22일</time><div><h3>칼질 동작을 새로 그렸습니다</h3><p>국이연이 칼을 앞으로 내려치는 두 동작을 새로 만들었습니다. 남녀 국이연과 구미호 스킨 모두에 들어갑니다. 이날부터 필살기 장면도 움직이는 그림으로 바꾸기 시작했습니다.</p></div></li>
<li><time datetime="2026-12-21">12월 21일</time><div><h3>구글 플레이 정식 출시 심사를 넣었습니다</h3><p>앱을 처음 올린 날입니다. 하루 동안 고치고 다시 올리기를 여섯 번 한 끝에 1.0.15판으로 심사를 넣었습니다.</p></div></li>
<li><time datetime="2026-12-20">12월 20일</time><div><h3>방치형 RPG로 다시 태어났습니다</h3><p>세로 화면 생존 게임이던 것을 옆으로 걸으며 싸우는 방치형으로 바꿨습니다. 14개 도 112개 고을의 팔도 지도와 이지·하드 모드가 이날 들어갔습니다.</p></div></li>
</ul></div></section>''')

# ───────── 제작 일지
page('/story/', '제작 일지: 코딩을 모르는 사람이 AI로 만든 게임 | 꼬마 검객 키우기', '코드 한 줄 모르는 1인 제작자가 AI와 함께 꼬마 검객 키우기를 만든 과정. 두 번 갈아엎고 이름도 두 번 바꿨습니다.',
f'''<section class="sec"><div class="wrap"><h1>제작 일지</h1><p>「꼬마 검객 키우기」는 코딩을 할 줄 모르는 한 사람이 AI에게 말로 시켜서 만들고 있는 게임입니다. 그 과정에서 게임을 두 번 갈아엎었고, 이름도 두 번 바꿨습니다.</p>{im("names.jpg","척살요괴에서 참귀록, 꼬마 검객 키우기로 바뀐 이름",lazy=False)}</div></section>
<section class="sec pale"><div class="wrap"><h2>누가 무엇을 만들었나</h2><p>코드는 클로드가 짰습니다. 배경과 캐릭터 그림은 챗GPT가, 초기의 3D 모형은 트리포가, 움직이는 도트는 픽셀랩이 맡았습니다. 칼 휘두르는 소리나 용이 불을 뿜는 소리도 글로 주문해서 만들었습니다. 사람이 한 일은 「이런 게임 만들어 줘」, 「이건 별로야, 더 멋있게」라고 말하고 고르는 것이었습니다.</p></div></section>
<section class="sec"><div class="wrap"><ul class="log">
<li><time>첫 번째</time><div><h3>「척살요괴」, 몰려오는 요괴를 피하는 게임</h3><p>처음에는 세로 화면에서 요괴 떼를 쓰러뜨리는 생존 게임이었습니다. 청룡, 백호, 주작, 현무를 3D로 만들고 보스도 아홉 마리나 만들었습니다. 처음 나온 백호를 보고 「호랑이가 너무 별론데, 이게 맞나」라고 해서 통째로 다시 만들기도 했습니다.</p></div></li>
<li><time>렉과의 싸움</time><div><h3>요괴 66마리가 삼각형 67만 개</h3><p>요괴가 많아지면 화면이 뚝뚝 끊겼습니다. 찾아보니 요괴 한 마리가 삼각형 약 5천 개짜리 3D 모형이었고, 66마리가 나오면 67만 개를 넘었습니다. 그래서 원귀 한 마리를 3,192개에서 1,344개로 줄였습니다.</p><p>그런데도 끊겼습니다. 진짜 범인은 컴퓨터 쪽이었습니다. 크롬의 그래픽 가속이 꺼져 있어서 그래픽카드 대신 CPU가 그림을 그리고 있었습니다. 설정 하나를 켜니 풀렸습니다.</p></div></li>
<li><time datetime="2026-12-18">12월 18일</time><div><h3>3D를 버리고 도트로</h3><p>정면 그림 한 장으로 3D를 만들면 종이처럼 납작하게 나왔습니다. 고민 끝에 3D 캐릭터를 버렸습니다. 걷는 그림을 한 방향에 여섯 장씩, 캐릭터 하나에 마흔네 장을 뽑았습니다. 처음에는 바닥을 미끄러지듯 걸어서, 시간이 아니라 실제로 움직인 거리만큼 그림이 넘어가게 고쳤습니다. 이때 이름은 「참귀록 : 사신 키우기」였습니다.</p></div></li>
<li><time datetime="2026-12-20">12월 20일</time><div><h3>두 번째로 갈아엎다</h3><p>새벽에 한 번 더 뒤집어, 옆으로 걸으며 알아서 싸우는 방치형이 되었습니다. 이름은 이 무렵 지금의 「꼬마 검객 키우기」가 되었습니다. 칼을 든 모습을 먼저 만들고 거기에 동작을 붙여야 제대로 나온다는 것도 이때 알았습니다.</p></div></li>
<li><time datetime="2026-12-21">12월 21일</time><div><h3>구글 플레이에 올리다</h3><p>앱 파일과 스토어 설명, 아이콘, 등급 설문 답까지 AI가 준비했습니다. AI가 대신 못 하는 일도 있었습니다. 등록비 결제, 신분과 사업자 인증, 비밀번호 입력은 직접 했습니다. 그날 하루에만 여섯 번을 고쳐 올렸습니다.</p></div></li>
</ul></div></section>
<section class="sec pale"><div class="wrap"><h2>해 보고 배운 세 가지</h2><h3>AI는 말한 대로 만듭니다</h3><p>「칼이 날아가게 해 줘」로는 부족했습니다. 칼 다섯 자루가 주인공 곁을 돌다가 하나씩 날아가 찌르고 다시 돌아온다고, 움직임까지 말해야 원하는 것이 나왔습니다.</p><h3>완벽하게 하려다 보면 못 냅니다</h3><p>고칠 것은 끝이 없습니다. 일단 내고 업데이트로 채우기로 했습니다.</p><h3>마지막 단추는 사람이 누릅니다</h3><p>결제와 인증처럼 책임이 따르는 일은 끝까지 직접 했습니다. AI가 아무리 잘해도 책임은 만든 사람 몫이기 때문입니다.</p></div></section>''')

# ───────── 커뮤니티
OT = talk()
page('/community/', '주막 게시판: 자유, 공략, 질문, 버그 신고 | 꼬마 검객 키우기', '꼬마 검객 키우기 커뮤니티. 가입 없이 글과 댓글을 쓸 수 있습니다. 자유, 공략, 질문, 버그·건의.',
f'''<section class="sec"><div class="wrap nar"><h1>주막 게시판</h1><p>원정길에 쉬어 가는 곳입니다. 가입 없이 닉네임만 적고 쓰면 됩니다. 만든 사람도 여기서 글을 읽습니다.</p>{OT}<div id="board"><noscript>게시판을 보려면 자바스크립트를 켜 주세요.</noscript></div></div></section>
<section class="sec pale" id="rule"><div class="wrap nar"><h2>이용 규칙</h2><p>욕설, 비방, 음란한 글, 광고, 도배, 거래 글은 지웁니다. 전화번호, 메신저 아이디, 이름 같은 개인정보는 본인 것도 남의 것도 적지 마세요. 인터넷 주소와 전화번호는 자동으로 막힙니다.</p><p>문제가 있는 글은 「신고」를 눌러 주세요. 세 사람이 신고하면 자동으로 가려지고, 운영자가 확인해 지웁니다. 내 글을 지우고 싶으면 닉네임과 제목을 적어 <a href="/contact/">문의하기</a>로 보내 주세요.</p></div></section>''', extra='<script src="/board.js?v=1" defer></script>')

# ───────── 게임 하기 (웹판·내려받기)
page('/download/', '게임 하기: 웹에서 바로, 내려받기 | 꼬마 검객 키우기', '꼬마 검객 키우기를 설치 없이 웹에서 바로 하거나, 컴퓨터와 휴대폰에 내려받아 인터넷 없이 하는 방법.',
f'''<section class="sec"><div class="wrap two"><div><h1>게임 하기</h1><p>컴퓨터와 휴대폰 브라우저에서 바로 열립니다. 가입도 설치도 필요 없습니다. 휴대폰은 가로로 돌려서 하세요.</p><div class="row"><a class="btn gold" href="/play/">바로 하기</a><button type="button" class="btn" id="dl">게임 내려받기</button><button type="button" class="btn gold" id="ins" hidden>앱으로 설치</button></div>
<div hidden style="margin-top:22px;height:22px;border:3px solid var(--gold);border-radius:12px;overflow:hidden;background:#0c1030"><div id="dlb" style="height:100%;width:0;background:linear-gradient(#fff0a8,#ffc93a)"></div></div><p id="dlm" aria-live="polite" style="margin-top:12px"></p></div><div class="pic">{im("play.jpg","꼬마 검객 키우기 게임 화면",lazy=False)}</div></div></section>
<section class="sec pale"><div class="wrap"><h2>어디서 할 수 있나요</h2><div class="g1 fr dl">{qr(STORE,"구글 플레이로 가는 QR")}<div><h3>구글 플레이</h3><p>안드로이드폰은 여기서 받으세요. 컴퓨터로 보고 있다면 휴대폰 카메라로 QR을 찍으면 설치 화면이 바로 열립니다.</p><a class="btn gold" href="{STORE}" rel="noopener">구글 플레이에서 받기</a></div></div>{where()}</div></section><section class="sec"><div class="wrap"><h2>웹판 내려받는 순서</h2><ol class="steps">
<li><div><h3>「게임 내려받기」를 누릅니다</h3><p>게임 그림과 소리가 이 브라우저에 저장됩니다. 약 100MB라 와이파이에서 받는 편이 좋습니다. 다 받으면 인터넷이 끊겨도 할 수 있습니다.</p></div></li>
<li><div><h3>「앱으로 설치」를 누릅니다</h3><p>크롬과 엣지에서 이 단추가 뜹니다. 누르면 바탕화면이나 홈 화면에 아이콘이 생깁니다. 단추가 안 보이면 브라우저 메뉴의 「앱 설치」나 「홈 화면에 추가」를 고르세요.</p></div></li>
<li><div><h3>아이콘을 눌러 시작합니다</h3><p>주소창 없이 게임만 크게 열립니다.</p></div></li></ol></div></section>
<section class="sec pale"><div class="wrap"><h2>시작하기 전에 알아 두세요</h2><p>웹판 기록은 지금 쓰는 브라우저에만 저장됩니다. 방문 기록과 사이트 데이터를 지우면 게임 기록도 함께 사라지고, 다른 기기나 구글 플레이 앱으로 옮길 수 없습니다. 오래 키울 생각이라면 <a href="{STORE}" rel="noopener">구글 플레이 앱</a>을 권합니다.</p><p>웹판에서는 아직 돈을 내고 사는 상품을 살 수 없습니다.</p><p>막히는 곳이 있으면 <a href="{OPENTALK}" target="_blank" rel="noopener">카카오톡 오픈채팅방</a>에서 물어보세요.</p></div></section>''', extra='<script src="/play-dl.js?v=1" defer></script>')

# ───────── 자주 묻는 질문
FAQ = [('어디서 받나요?','구글 플레이에 나와 있습니다. 이 사이트의 「구글 플레이에서 받기」 단추를 누르거나, 구글 플레이에서 「꼬마 검객 키우기」를 찾아 받으면 됩니다. 컴퓨터에서 하거나 설치 없이 해 보고 싶다면 「게임 하기」에서 웹판을 여세요. 원스토어 앱에도 나와 있고, 토스는 곧 열립니다.'),
('구글 플레이, 원스토어, 웹은 무엇이 다른가요?','같은 게임입니다. 웹과 원스토어에는 새 내용이 먼저 들어가고, 구글 플레이는 새 판이 심사를 통과한 뒤에 들어갑니다. 이 사이트의 웹판에서는 유료 상품을 살 수 없습니다.'),
('쿠폰은 어디에 넣나요?','게임 안 설정 → 기타에서 넣습니다. 지금 쓸 수 있는 쿠폰은 「꼬마검객」이고 곡옥 300개를 줍니다. 2027년 1월 22일까지입니다.'),
('아이폰에서도 할 수 있나요?','애플 앱스토어판을 준비하고 있습니다. 날짜는 정해지면 소식에 적겠습니다. 그 전에는 사파리에서 웹판을 열어 볼 수는 있지만, 모든 아이폰에서 잘 되는지는 아직 확인하지 못했습니다.'),
('무료인가요?','무료로 받아서 할 수 있습니다. 게임 안에는 광고 제거, 꾸러미, 곡옥, 스킨 같은 유료 상품이 있고 결제는 구글 플레이가 처리합니다.'),
('광고가 자꾸 뜨나요?','아닙니다. 「광고 보기」를 직접 눌렀을 때만 나오고, 보면 보상을 받습니다. 「광고 제거」 상품을 사면 광고 없이 보상을 받습니다.'),
('회원 가입을 해야 하나요?','필요 없습니다. 바로 시작할 수 있습니다.'),
('휴대폰을 바꾸면 기록은 어떻게 되나요?','구글 플레이 게임즈에 로그인해 두면 같은 기록이 본인 구글 계정에도 저장돼, 새 기기에서 이어 할 수 있습니다. 로그인하지 않았다면 기록이 기기에만 있어 앱을 지우면 함께 사라집니다.'),
('처음부터 다시 하고 싶어요.','게임 안 설정 → 기타 → 「진행 상황 초기화」를 누르면 됩니다. 지운 기록은 되돌릴 수 없으니 확인하고 누르세요.'),
('몇 살부터 할 수 있나요?','만 13세 이상을 대상으로 만들었습니다. 귀여운 캐릭터가 요괴를 칼과 활로 물리치는 정도이고 피는 나오지 않습니다.'),
('AI로 만든 게임인가요?','네. 코드와 그림, 소리를 모두 AI로 만들었고 방향과 선택은 사람이 했습니다. 자세한 과정은 제작 일지에 있습니다.'),
('예전 AI만렙 사이트는 어디로 갔나요?','이 주소는 2026년 12월 23일부터 「꼬마 검객 키우기」 공식 사이트로 바뀌었습니다. 예전에 로그인했던 계정을 지우고 싶다면 계정 삭제 페이지(aimanleb.com/account-delete/)를 이용해 주세요.')]
# 확률 정보(12-29): 게임 안 「확률 정보」「확률 보기」 창과 똑같은 값만 쓴다. 게임 값이 바뀌면 여기도 바꾼다(출처: index.html RATE()·뽑기 표, card.js B·R·Q)
def tb(h, rows): return '<div class="tb"><table><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</table></div>'
page('/odds/', '뽑기 확률 정보 | 꼬마 검객 키우기', '꼬마 검객 키우기의 모든 뽑기 확률입니다. 동료 뽑기, 장비 뽑기, 레전드리 뽑기, 복주머니 확률을 게임 안과 똑같이 적었습니다.', """<section class="sec"><div class="wrap doc"><h1>뽑기 확률 정보</h1><p>게임 안 「확률 정보」와 같은 내용입니다. 2026년 12월 29일 기준이며, 바뀌면 이 페이지도 함께 고칩니다.</p>
<h2>레전드리 장비 뽑기 · 레전드리 무기 뽑기 (유료)</h2>""" + tb(['나오는 것','확률'], [['레전드리 1개','3%'],['부위 5가지 가운데 하나','각 0.6%'],['그 안에서 전사형 · 궁수형 · 마법형 가운데 하나','품목마다 0.2%'],['장비 없음','97%'],['신화 파편 1개 (위 결과와 상관없이 매번)','100%']]) + """<p>장비 뽑기는 머리 · 갑옷 · 하의 · 신발 · 각반이, 무기 뽑기는 주무기 · 보조무기 · 장갑 · 반지 · 목걸이가 나옵니다. 100번 뽑을 때마다 30번째, 50번째, 70번째에는 레전드리 1개를 확정으로 더 드립니다. 파편 100개와 레전드리 장비 5개를 모으면 원하는 종류와 부위의 신화 1개를 만들 수 있습니다. 주무기(천총운검 등)는 레전드리 주무기 5개가 필요합니다. 파편은 보스 토벌 7단계부터도 나옵니다. 장비 파편과 무기 파편은 따로 모이고 없어지지 않습니다. 10번 뽑기는 1번 뽑기를 10번 하는 것과 확률이 같습니다.</p>
<h2>영웅 이상 장비 뽑기 · 무기 뽑기 (곡옥)</h2>""" + tb(['등급','확률'], [['영웅','90%'],['유니크','8%'],['레전드리','2%'],['신화','0% (나오지 않음)']]) + """<p>등급, 부위(5가지, 각 20%), 종류(전사형 · 궁수형 · 마법형, 각 33.3%) 순서로 따로 정해집니다. 여러 번 뽑기는 값만 싸지고 확률은 같습니다.</p>
<h2>동료 뽑기 (곡옥)</h2><h3>영웅 · 유니크 뽑기</h3>""" + tb(['등급','나올 확률','동료 하나마다','카드 1장이 통째로','조각으로'], [['영웅 (6명)','85%','14.167%','0.850%','84.150%'],['유니크 (10명)','15%','1.500%','0.045%','14.955%']]) + '<h3>레전드리 · 신화 뽑기</h3>' + tb(['등급','나올 확률','동료 하나마다','카드 1장이 통째로','조각으로'], [['레전드리 (8명)','92%','11.500%','0.276%','91.724%'],['신화 (5명)','8%','1.600%','0.008%','7.992%']]) + '<h3>조각이 나올 때 개수</h3>' + tb(['1개','2개','3개','5개','10개'], [['40%','28%','18%','10%','4%']]) + """<p>카드 1장을 만드는 데 드는 조각은 영웅 10개, 유니크 20개, 레전드리 30개, 신화 40개입니다. 레전드리 · 신화 뽑기는 신화 카드가 통째로 나오지 않은 채 100번째가 되면 신화 카드 1장이 반드시 나옵니다. 위 표는 이 확정을 빼고 계산한 확률입니다.</p>
<h2>그 밖의 무작위 보상 (무료 · 광고)</h2>""" + tb(['나오는 것','확률'], [['곡옥 상자: 30~150개, 10개 단위 13가지','각 7.7%'],['복주머니 장비: 희귀','70%'],['복주머니 장비: 영웅','25%'],['복주머니 장비: 유니크','5%']]) + """<p>확률이 궁금하거나 이상한 점이 있으면 <a href="/contact/">문의하기</a>로 알려 주세요.</p></div></section>""")
page('/faq/', '자주 묻는 질문: 출시, 아이폰, 결제, 기록 옮기기 | 꼬마 검객 키우기', '꼬마 검객 키우기 출시 시기, 아이폰 지원, 광고와 결제, 휴대폰을 바꿀 때 기록 옮기는 법.',
'<section class="sec"><div class="wrap"><h1>자주 묻는 질문</h1>' + ''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ)) + '<p style="margin-top:26px">여기에 없는 것은 <a href="/contact/">문의하기</a>로 보내 주세요.</p></div></section>')

page('/contact/', '문의하기 | 꼬마 검객 키우기', '꼬마 검객 키우기 버그 신고, 결제 문의, 제휴 문의 방법.',
'''<section class="sec"><div class="wrap"><h1>문의하기</h1><p>버그, 결제, 제휴 모두 메일로 받습니다. 한 사람이 만들고 있어 답이 늦을 수 있습니다. 가벼운 질문은 <a href="/community/">주막 게시판</a>에 남기셔도 됩니다.</p><p><a class="btn gold" href="mailto:rnrwndgur124@naver.com?subject=%EA%BC%AC%EB%A7%88%20%EA%B2%80%EA%B0%9D%20%ED%82%A4%EC%9A%B0%EA%B8%B0%20%EB%AC%B8%EC%9D%98">rnrwndgur124@naver.com</a></p>
<h2 style="margin-top:34px">버그를 알려 주실 때</h2><p>휴대폰 기종과 안드로이드 버전, 어느 고을 몇 단계였는지, 무엇을 누른 뒤 생겼는지를 적어 주시면 훨씬 빨리 찾습니다. 화면을 찍어 붙여 주시면 더 좋습니다.</p>
<h2 style="margin-top:34px">결제 문의</h2><p>산 물건이 들어오지 않았다면 구글 플레이 영수증의 주문 번호(GPA로 시작)를 함께 보내 주세요. 카드 번호나 비밀번호는 절대 보내지 마세요. 저희는 그런 정보를 묻지 않습니다.</p></div></section>''')
page('/privacy/', '개인정보처리방침 | 꼬마 검객 키우기', '꼬마 검객 키우기 게임과 공식 사이트의 개인정보 처리 안내.',
'''<section class="sec"><div class="wrap"><h1>개인정보처리방침</h1><h2>게임</h2><p>「꼬마 검객 키우기 : 방치형 RPG」 앱의 개인정보 처리는 <a href="/kkoma/privacy/">게임 개인정보처리방침</a>에 적혀 있습니다.</p>
<h2 style="margin-top:30px">이 사이트</h2><p>이 사이트는 회원 가입을 받지 않습니다. 주막 게시판에 쓴 닉네임, 글, 댓글, 쓴 시각과 임의로 만든 네 글자 구분값은 Google Firebase에 저장되어 모두에게 보입니다. 이름이나 연락처는 받지 않으니 적지 마세요. 같은 사람인지 가리는 값과 숨긴 글 목록은 이용자의 브라우저에만 저장됩니다. 신고하면 신고한 시각과 임의 구분값이 함께 저장됩니다. 글은 삭제를 요청하거나 운영자가 지울 때까지 보관합니다. 방문자 수를 세기 위해 쿠키를 쓰지 않는 Cloudflare 웹 분석을 사용합니다. 글꼴을 불러오기 위해 Google Fonts에 접속하며, 이때 IP 주소가 Google에 전달될 수 있습니다. 메일로 문의하시면 보내신 주소와 내용은 답을 드리는 데만 씁니다.</p>
<p>「게임 하기」의 웹판 기록과 내려받은 파일은 이용자의 브라우저에만 저장되고 저희에게 보내지 않습니다.</p>
<h2 style="margin-top:30px">예전 AI만렙 회원</h2><p>이 주소에서 운영하던 AI만렙에 로그인한 적이 있다면 <a href="/account-delete/">계정 삭제 페이지</a>에서 계정 정보를 지울 수 있습니다.</p>
<h2 style="margin-top:30px">책임자와 문의</h2><p>영상떡상레이더 대표 국중혁. 연락처는 <a href="/contact/">문의하기</a>에 있습니다. 내용이 바뀌면 이 페이지에 알립니다.</p><p class="note">시행일 2026년 12월 23일</p></div></section>''')
page('/terms/', '이용약관 | 꼬마 검객 키우기', '꼬마 검객 키우기 공식 사이트 이용약관.',
'''<section class="sec"><div class="wrap"><h1>이용약관</h1><p>이 약관은 「꼬마 검객 키우기」 공식 사이트(aimanleb.com)를 이용할 때 적용됩니다. 게임 앱의 약관은 게임 안 설정 → 기타에서 볼 수 있습니다.</p>
<h2 style="margin-top:28px">사이트의 정보</h2><p>출시 일정, 수치, 화면은 개발 중인 내용이라 바뀔 수 있습니다. 바뀐 것을 알게 되면 고치겠지만, 사이트와 게임 내용이 다르면 게임 안의 표시가 우선합니다.</p>
<h2 style="margin-top:28px">그림과 글의 사용</h2><p>사이트와 게임의 그림, 글, 이름의 권리는 영상떡상레이더에 있습니다. 공략 글이나 리뷰, 방송에서 게임을 소개하려고 화면을 쓰는 것은 자유입니다. 그림을 떼어 상품으로 팔거나 다른 게임에 쓰는 것은 안 됩니다.</p>
<h2 style="margin-top:28px">주막 게시판</h2><p>글의 권리와 책임은 쓴 사람에게 있습니다. <a href="/community/#rule">이용 규칙</a>을 어긴 글은 알리지 않고 지울 수 있습니다. 내 글을 지우고 싶을 때는 문의하기로 요청해 주세요.</p><h2 style="margin-top:28px">바깥 링크</h2><p>구글 플레이처럼 다른 회사가 운영하는 페이지에서는 그 회사의 약관이 적용됩니다.</p><p class="note">시행일 2026년 12월 23일</p></div></section>''')
page('/404.html', '길을 잃었습니다 | 꼬마 검객 키우기', '찾는 페이지가 없습니다.',
f'''<section class="sec"><div class="wrap two"><div><h1>여긴 지도에 없는 고을입니다</h1><p>이 주소는 이제 게임 「꼬마 검객 키우기」 공식 사이트입니다. 예전 AI만렙에 있던 글은 내렸습니다.</p><div class="row"><a class="btn gold" href="/">첫 화면으로</a><a class="btn" href="/map/">팔도 지도 보기</a></div></div><div class="pic">{im("bg-hambuk.jpg","눈 덮인 국경의 망루")}</div></div></section>''', index=False)

open(OUT + '/style.css', 'w').write(CSS.strip()); open(OUT + '/game.js', 'w').write(JS); open(OUT + '/board.js', 'w').write(open(os.path.join(HERE,'board.js'),encoding='utf-8').read())
open(OUT + '/play-dl.js', 'w').write(open(os.path.join(HERE,'play_dl.js'),encoding='utf-8').read())
# 예전 AI만렙 앱(PWA)이 남긴 저장본을 지우고 스스로 사라지는 서비스 워커
open(OUT + '/sw.js', 'w').write("self.addEventListener('install',function(){self.skipWaiting()});self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.map(function(x){return caches.delete(x)}))}).then(function(){return self.registration.unregister()}).then(function(){return self.clients.matchAll({type:'window'})}).then(function(c){c.forEach(function(w){w.navigate(w.url)})}))});\n")
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>' for p, i in PAGES.items() if i) + '</urlset>\n')
print(len(PAGES), 'pages')
