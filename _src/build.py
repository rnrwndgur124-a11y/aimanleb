#!/usr/bin/env python3
"""꼬마 검객 키우기 공식 사이트 생성기. python3 build.py <출력 폴더> [클라우드플레어 통계 토큰]"""
import os, sys, json, html
from PIL import Image
OUT = sys.argv[1]; CF = sys.argv[2] if len(sys.argv) > 2 else ''
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(OUT, 'img') if os.path.isdir(os.path.join(OUT, 'img')) else os.path.join(HERE, 'site', 'img')
BASE = 'https://aimanleb.com'; NAME = '꼬마 검객 키우기'; TODAY = '2026-12-23'
# 출시되면 STORE에 구글 플레이 주소를 넣고 다시 만들면 모든 단추가 바뀐다
STORE = ''
STATUS = '구글 플레이 정식 출시 심사 중'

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
NAV = [('/map/','팔도 지도'),('/heroes/','캐릭터'),('/guide/','키우는 법'),('/news/','소식'),('/story/','제작 일지'),('/faq/','자주 묻는 질문')]

def im(n, alt, cls='', lazy=True, scale=1):
    w, h = Image.open(os.path.join(IMG, n)).size
    return f'<img src="/img/{n}" width="{int(w*scale)}" height="{int(h*scale)}" alt="{html.escape(alt)}"' + (f' class="{cls}"' if cls else '') + (' loading="lazy"' if lazy else '') + '>'

def cta(big=True):
    if STORE: return f'<a class="btn gold" href="{STORE}" rel="noopener">구글 플레이에서 받기</a>'
    return f'<span class="state"><i></i>{STATUS}</span>'

CSS = '''
@import url("https://fonts.googleapis.com/css2?family=Jua&family=IBM+Plex+Sans+KR:wght@400;600&display=swap");
:root{--navy:#1b2350;--sky:#0f86f0;--pale:#e4f3ff;--gold:#ffc93c;--red:#c4212b;--grass:#4f9d2b;--ink:#232a45;--mut:#56607f}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#fff;color:var(--ink);font:400 17px/1.75 "IBM Plex Sans KR",system-ui,"Malgun Gothic",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
img{max-width:100%;height:auto;display:block}a{color:#0b62b8}h1,h2,h3,.btn,.logo,nav a,.state{font-family:Jua,"IBM Plex Sans KR",sans-serif;font-weight:400}
h1{font-size:clamp(32px,5.4vw,50px);line-height:1.2;margin:0 0 12px;color:var(--navy)}h2{font-size:clamp(25px,3.6vw,34px);line-height:1.28;margin:0 0 12px;color:var(--navy)}h3{font-size:21px;line-height:1.35;margin:0 0 6px;color:var(--navy)}
p{margin:0 0 14px;max-width:44em}.wrap{max-width:1120px;margin:0 auto;padding-inline:20px}.sec{padding-block:clamp(44px,7vw,76px)}
header{background:var(--navy);position:sticky;top:0;z-index:9}header .wrap{display:flex;align-items:center;gap:6px 24px;flex-wrap:wrap;padding-block:10px}.logo{color:var(--gold);font-size:22px;text-decoration:none;margin-right:auto}
nav{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none}nav::-webkit-scrollbar{display:none}nav a{color:#fff;text-decoration:none;padding:7px 11px;border-radius:8px;white-space:nowrap;font-size:17px}nav a:hover,nav a[aria-current]{background:#2f3a78;color:var(--gold)}
a:focus-visible,button:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.hero{background:#7bc4ff}.hero img{width:100%;max-height:74vh;object-fit:cover;object-position:50% 40%}
.ground{background:var(--grass);border-top:8px solid #7fce4d;color:#fff}.ground .wrap{display:flex;gap:16px 28px;align-items:center;flex-wrap:wrap;padding-block:22px}.ground p{margin:0;flex:1 1 380px;font-size:18px;line-height:1.65}
.state{display:inline-flex;align-items:center;gap:10px;background:var(--navy);color:#fff;padding:12px 20px;border-radius:12px;font-size:19px}.state i{width:11px;height:11px;border-radius:50%;background:var(--gold)}
.btn{display:inline-block;text-decoration:none;font-size:19px;padding:11px 20px;border:3px solid var(--navy);border-radius:12px;color:var(--navy);background:#fff;box-shadow:0 4px 0 var(--navy)}.btn:active{transform:translateY(3px);box-shadow:0 1px 0 var(--navy)}.gold{background:var(--gold)}
.row{display:flex;flex-wrap:wrap;gap:14px;margin-top:18px}.two{display:grid;grid-template-columns:1.25fr 1fr;gap:28px 44px;align-items:center}.two>img,.two .pic img{border:4px solid var(--navy);border-radius:14px}
.pale{background:var(--pale)}.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.who{display:flex;flex-direction:column}.who .st{height:200px;display:flex;align-items:flex-end;justify-content:center;border-bottom:8px solid #7fce4d;margin-bottom:14px}.who .st img{image-rendering:pixelated;max-height:190px;width:auto}
.por img{width:100%;max-width:340px;aspect-ratio:1;object-fit:cover;border:4px solid var(--navy);border-radius:14px;margin-bottom:14px}.six{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;text-align:center}.six img{image-rendering:pixelated;height:112px;width:auto;margin:0 auto 6px}.six span{display:block;color:var(--mut);font-size:15px}
.mapw{display:grid;grid-template-columns:minmax(280px,420px) 1fr;gap:24px 40px;align-items:start}.map{position:relative;aspect-ratio:4/5;background:var(--pale);border:4px solid var(--navy);border-radius:14px}.map svg{position:absolute;inset:0;width:100%;height:100%}
.map button{position:absolute;transform:translate(-50%,-50%);font:400 15px/1 Jua,sans-serif;border:2px solid var(--navy);background:#fff;color:var(--navy);border-radius:9px;padding:8px 8px 6px;cursor:pointer;min-height:34px}.map button[aria-pressed=true]{background:var(--gold);z-index:2}
.pv{display:none}.pv.on{display:block}.pv>img,.prov>img{width:100%;border-radius:12px;margin-bottom:14px}.towns{list-style:none;display:flex;flex-wrap:wrap;gap:7px;margin:0 0 14px;padding:0}.towns li{background:var(--pale);border-radius:8px;padding:4px 12px;font-size:16px}
.pale .towns li{background:#fff}.provs{display:grid;grid-template-columns:repeat(2,1fr);gap:44px 32px}.steps{padding:0;margin:0;list-style:none;counter-reset:s}.steps>li{counter-increment:s;display:grid;grid-template-columns:52px 1fr;gap:4px 16px;padding-block:20px;border-bottom:2px solid var(--pale)}.steps>li:before{content:counter(s);font:400 24px/46px Jua;text-align:center;background:var(--red);color:#fff;height:44px;border-radius:12px}.steps p{margin-bottom:6px}
.log{margin:0;padding:0;list-style:none}.log>li{display:grid;grid-template-columns:130px 1fr;gap:6px 24px;padding-block:22px;border-bottom:2px solid var(--pale)}.log time{font:400 20px/1.4 Jua;color:var(--red)}
details{border-bottom:2px solid var(--pale);padding-block:14px}summary{cursor:pointer;font:400 20px/1.45 Jua;color:var(--navy)}details p{margin:10px 0 4px}.note{color:var(--mut);font-size:15px}
footer{background:var(--navy);color:#c9d2f2;font-size:15px}footer .wrap{padding-block:30px}footer a{color:#fff;margin-right:16px;display:inline-block;padding-block:4px}footer p{margin:10px 0 0}
.mobs{display:flex;gap:26px;flex-wrap:wrap;align-items:flex-end;border-bottom:8px solid #7fce4d;padding-bottom:0;margin-top:20px}.mobs img{image-rendering:pixelated}
@media(max-width:820px){body{font-size:16.5px}.two,.mapw,.provs{grid-template-columns:1fr}.trio{grid-template-columns:1fr;gap:34px}.six{grid-template-columns:repeat(3,1fr)}.log>li{grid-template-columns:1fr}header .wrap{padding-block:9px 6px}nav{width:100%;margin-inline:-8px}nav a{padding:6px 9px;font-size:16px}.logo{font-size:20px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

PAGES = {}
def page(path, title, desc, body, index=True, extra=''):
    nav = ''.join(f'<a href="{u}"' + (' aria-current="page"' if u == path else '') + f'>{t}</a>' for u, t in NAV)
    ld = {"@context":"https://schema.org","@type":"VideoGame","name":"꼬마 검객 키우기 : 방치형 RPG","genre":"방치형 RPG","gamePlatform":"Android","inLanguage":"ko","url":BASE+'/',"image":BASE+'/img/hero.jpg',"author":{"@type":"Organization","name":"영상떡상레이더"}} if path == '/' else None
    beacon = f'''<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{CF}"}}'></script>''' if CF else ''
    PAGES[path] = index
    doc = f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{html.escape(desc)}">{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{BASE}{path}"><link rel="icon" href="/favicon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css?v=1223">{'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>' if ld else ''}
</head><body><header><div class="wrap"><a class="logo" href="/">꼬마 검객 키우기</a><nav aria-label="주 메뉴">{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><a href="/contact/">문의하기</a><a href="/privacy/">개인정보처리방침</a><a href="/terms/">이용약관</a><p>만든 곳: 영상떡상레이더 (대표 국중혁, 사업자등록번호 348-26-02083)<br>© 2026 영상떡상레이더. 게임 화면과 그림은 「꼬마 검객 키우기」에서 가져왔습니다.</p></div></footer>
{extra}<script>if("serviceWorker"in navigator)navigator.serviceWorker.getRegistrations().then(function(r){{r.forEach(function(x){{x.update()}})}}).catch(function(){{}})</script>{beacon}</body></html>'''
    d = OUT + path if path.endswith('/') else None
    f = os.path.join(d, 'index.html') if d else OUT + path
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(doc)

def towns(s): return '<ul class="towns">' + ''.join(f'<li>{t}</li>' for t in s.split()) + '</ul>'
def mapbox():
    pts = ' '.join(f'{p[2]},{p[3]}' for p in PD)
    b = ''.join(f'<button type="button" style="left:{p[2]}%;top:{p[3]}%" data-p="{i}" aria-pressed="{"true" if i==0 else "false"}">{p[1]}</button>' for i, p in enumerate(PD))
    v = ''.join(f'<div class="pv{" on" if i==0 else ""}" data-v="{i}">{im("bg-"+p[0]+".jpg","게임 속 "+p[1]+" 풍경")}<h3>{i+1}. {p[1]}</h3>{towns(p[4])}<p>{p[5]}</p></div>' for i, p in enumerate(PD))
    return f'<div class="mapw"><div class="map" role="group" aria-label="도를 누르면 고을이 보입니다"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polyline points="{pts}" fill="none" stroke="#0f86f0" stroke-width="2.5" stroke-dasharray="4 4" vector-effect="non-scaling-stroke"/></svg>{b}</div><div aria-live="polite">{v}</div></div>'
MAPJS = '<script>document.querySelectorAll(".map button").forEach(function(b){b.onclick=function(){document.querySelectorAll(".map button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});document.querySelectorAll(".pv").forEach(function(v){v.classList.toggle("on",v.dataset.v===b.dataset.p)})}})</script>'

# ───────── 첫 화면
page('/', '꼬마 검객 키우기 공식 사이트 | 조선팔도 방치형 RPG', '조선팔도 112개 고을의 요괴를 물리치는 방치형 RPG 「꼬마 검객 키우기」 공식 사이트. 팔도 지도, 캐릭터, 키우는 법, 출시 소식.',
f'''<div class="hero"><picture><source media="(max-width:640px)" srcset="/img/hero-m.jpg">{im("hero.jpg","꼬마 검객 키우기 : 방치형 RPG. 활을 든 진량화, 붉은 머리의 국이연, 갓을 쓴 문다람",lazy=False)}</picture></div>
<div class="ground"><div class="wrap"><p>요괴가 들끓는 조선팔도. 꼬마 검객 국이연이 한양에서 백두산까지 걸어갑니다. 싸움은 알아서 하니, 키우는 재미만 챙기세요.</p>{cta()}</div></div>
<section class="sec"><div class="wrap two"><div class="pic">{im("play.jpg","한양 성문 앞에서 문다람, 진량화, 국이연이 요괴와 싸우는 실제 게임 화면")}</div><div><h1>켜 두면 셋이 알아서 싸웁니다</h1><p>국이연이 앞에서 베고, 진량화가 활을 쏘고, 문다람이 부적과 번개로 돕습니다. 걷고 싸우고 엽전과 장비를 줍는 일은 모두 자동입니다.</p><p>자리를 비운 사이에도 성장은 멈추지 않습니다. 돌아와서 강화하고, 새 장비를 끼우고, 스킬 여섯 칸을 채우면 됩니다.</p><div class="row"><a class="btn gold" href="/guide/">키우는 법 보기</a></div></div></div></section>
<section class="sec pale"><div class="wrap"><h2>14개 도, 112개 고을</h2><p>한양에서 출발해 남쪽 바다와 제주를 돌아 백두산까지 갑니다. 도를 눌러 어떤 고을을 지나는지 보세요.</p>{mapbox()}<div class="row"><a class="btn" href="/map/">팔도 전체 보기</a></div></div></section>
<section class="sec"><div class="wrap"><h2>함께 걷는 세 사람</h2><div class="trio">
<div class="who"><div class="por">{im("gukp.jpg","칼을 든 국이연")}</div><h3>국이연</h3><p>붉은 머리의 꼬마 검객이자 주인공입니다. 맨 앞에서 요괴를 막아서며 칼로 벱니다.</p></div>
<div class="who"><div class="por">{im("jin.jpg","활을 든 진량화")}</div><h3>진량화</h3><p>활을 쓰는 동료입니다. 뒤에서 화살을 날려 다가오는 요괴를 먼저 맞힙니다.</p></div>
<div class="who"><div class="por">{im("mun.jpg","갓을 쓰고 지팡이를 든 문다람")}</div><h3>문다람</h3><p>갓을 쓴 법사입니다. 부적과 번개를 다룹니다.</p></div></div><div class="row"><a class="btn" href="/heroes/">캐릭터 모두 보기</a></div></div></section>
<section class="sec pale"><div class="wrap two"><div><h2>출시 소식</h2><p>12월 21일 구글 플레이에 처음 앱을 올렸고, 그날 1.0.15판으로 정식 출시 심사를 넣었습니다. 12월 23일 현재 결과를 기다리고 있습니다. 통과하면 이 자리에 내려받기 단추가 생깁니다.</p><div class="row"><a class="btn" href="/news/">소식 보기</a><a class="btn" href="/story/">제작 일지 읽기</a></div></div><div class="pic">{im("ult.jpg","필살기를 쓰는 국이연")}</div></div></section>''', extra=MAPJS)

# ───────── 지도
provs = ''.join(f'<article class="prov" id="{p[0]}">{im("bg-"+p[0]+".jpg","게임 속 "+p[1]+" 풍경")}<h3>{i+1}. {p[1]}</h3>{towns(p[4])}<p>{p[5]}</p></article>' for i, p in enumerate(PD))
page('/map/', '팔도 지도: 14개 도 112개 고을 순서 | 꼬마 검객 키우기', '꼬마 검객 키우기의 진행 순서. 경기도 한양에서 함경북도 백두산까지 14개 도와 112개 고을, 이지·하드가 열리는 방식.',
f'''<section class="sec"><div class="wrap"><h1>팔도 지도</h1><p>한 도에 고을이 여덟 곳, 한 고을에 단계가 열 개 있습니다. 단계 끝마다 두령이 길을 막습니다. 열 단계를 넘으면 다음 고을로, 여덟 고을을 모두 지나면 그 도는 「퇴치 완료」입니다. 14개 도를 다 합치면 1,120단계입니다.</p>{mapbox()}</div></section>
<section class="sec pale"><div class="wrap two"><div><h2>이지를 깨야 하드가 열립니다</h2><p>같은 지도를 이지와 하드로 나눠 두 번 갑니다. 경기도 이지를 끝내면 경기도 하드가 열리고, 하드까지 밀면 충청북도로 넘어가는 순서입니다. 그래서 앞쪽 도에서 충분히 강해진 뒤 다음 도로 가게 됩니다.</p><p>게임 안 지도에서 깬 곳은 초록, 지금 싸우는 곳은 노랑, 아직 못 간 곳은 회색으로 보입니다.</p></div><div class="pic">{im("bg-tower.jpg","푸른 등불이 켜진 한계탑 안쪽")}</div></div></section>
<section class="sec"><div class="wrap"><h2>지나가는 순서대로 보기</h2><p class="note">고을 이름은 게임 안 순서와 같습니다. 경기도와 전라남도에 광주가, 전라남도와 평안남도에 순천이 한 번씩 나오는데 서로 다른 고을입니다.</p><div class="provs" style="margin-top:28px">{provs}</div></div></section>''', extra=MAPJS)

# ───────── 캐릭터
H6 = [('c9','사냥꾼 범돌','활'),('c4','무희 연화','부채'),('c16','달토끼','절굿공이'),('c1','만신 할머니','방울 지팡이'),('c10','승병 무진','석장'),('c6','대장장이 쇠돌','망치')]
six = ''.join(f'<div>{im(k+".webp",n)}<h3>{n}</h3><span>{w}</span></div>' for k, n, w in H6)
page('/heroes/', '캐릭터: 국이연, 진량화, 문다람과 동료들 | 꼬마 검객 키우기', '꼬마 검객 키우기의 주인공 국이연과 동료 진량화, 문다람, 구미호 스킨, 제작 중인 영웅 동료 여섯 명.',
f'''<section class="sec"><div class="wrap two"><div><h1>국이연</h1><p>이 게임의 주인공, 꼬마 검객입니다. 남자와 여자 모습이 있고 둘 다 앞으로 내려치는 칼질 두 동작을 번갈아 씁니다. 파티의 맨 앞에 서기 때문에 장비를 챙길 때도 먼저 챙기는 편이 좋습니다.</p><p>싸우다 보면 게이지가 찹니다. 가득 차면 국이연, 진량화, 문다람의 필살기가 이어서 터집니다.</p></div><div class="pic">{im("ult.jpg","불꽃 칼을 휘두르는 국이연 필살기 그림",lazy=False)}</div></div>
<div class="wrap" style="margin-top:40px"><div class="trio" style="grid-template-columns:repeat(auto-fit,minmax(210px,1fr))"><div class="who"><div class="st">{im("guk.webp","국이연 남자")}</div><h3>국이연 (남)</h3></div><div class="who"><div class="st">{im("gukf.webp","국이연 여자")}</div><h3>국이연 (여)</h3></div><div class="who"><div class="st">{im("gumim.webp","구미호 스킨 남자")}</div><h3>구미호 스킨 (남)</h3></div><div class="who"><div class="st">{im("gumif.webp","구미호 스킨 여자")}</div><h3>구미호 스킨 (여)</h3></div></div><p class="note" style="margin-top:14px">구미호 스킨은 게임 안에서 미리 입어 볼 수 있습니다.</p></div></section>
<section class="sec pale"><div class="wrap"><h2>함께 걷는 동료</h2><div class="trio" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))"><div class="who"><div class="por">{im("jin.jpg","진량화")}</div><h3>진량화, 궁수</h3><p>머리를 땋아 내린 활잡이입니다. 뒤에 서서 화살을 쏘기 때문에 요괴가 국이연에게 닿기 전에 체력을 깎아 줍니다.</p></div><div class="who"><div class="por">{im("mun.jpg","문다람")}</div><h3>문다람, 법사</h3><p>갓과 푸른 도포 차림입니다. 부적을 던지고 번개를 내립니다. 세 사람 가운데 가장 뒤에 섭니다.</p></div></div></div></section>
<section class="sec"><div class="wrap"><h2>만들고 있는 영웅 동료</h2><p>여섯 명의 도트 그림과 고유 기술을 만들고 있습니다. 앱에 언제 들어가는지는 정해지면 <a href="/news/">소식</a>에 적겠습니다. 이름과 기술은 그때까지 바뀔 수 있습니다.</p><div class="six" style="margin-top:26px">{six}</div></div></section>
<section class="sec pale"><div class="wrap"><h2>길에서 만나는 요괴들</h2><p>칼 든 쥐 도적, 낫을 든 허수아비, 얼굴 없는 귀신, 성벽 돌로 된 거인, 새총을 쏘는 너구리. 고을이 바뀌면 나오는 요괴도 달라집니다.</p><div class="mobs">{"".join(im(f"m{i}.webp",a) for i,a in [(1,"쥐 도적"),(2,"낫을 든 허수아비"),(3,"얼굴 없는 귀신"),(4,"돌 거인"),(5,"새총 너구리")])}</div></div></section>''')

# ───────── 키우는 법
page('/guide/', '키우는 법: 처음 시작하는 분을 위한 순서 | 꼬마 검객 키우기', '꼬마 검객 키우기 초보 안내. 강화, 스킬, 장비 합성, 도전까지 무엇부터 하면 되는지 순서대로 설명합니다.',
'''<section class="sec"><div class="wrap"><h1>키우는 법</h1><p>싸움이 자동이라 할 일은 「번 것을 어디에 쓰느냐」입니다. 처음 켰다면 아래 순서대로 해 보세요. 게임 왼쪽에 뜨는 안내를 따라가도 거의 같은 순서입니다.</p>
<ol class="steps">
<li><div><h3>엽전은 공격력부터</h3><p>화면 아래에 공격력, 방어력, 엽전 획득 강화가 나란히 있습니다. 요괴를 빨리 잡을수록 엽전과 경험치가 빨리 들어오니 처음에는 공격력을 먼저 올리세요. 국이연이 자주 쓰러지기 시작하면 그때 방어력을 섞습니다.</p></div></li>
<li><div><h3>빈 스킬 칸을 남겨 두지 않기</h3><p>스킬 칸은 여섯 개입니다. 「배우기」가 뜬 칸은 바로 채우세요. 비어 있는 칸은 그만큼 손해입니다. 뒤쪽 두 칸은 레벨이 올라야 열립니다.</p></div></li>
<li><div><h3>주운 장비는 끼우고, 남는 것은 합치기</h3><p>요괴를 잡으면 무기와 장신구가 떨어집니다. 단계가 올라갈수록 장비가 나올 확률도 조금씩 오릅니다. 가방에 같은 장비가 쌓이면 합성으로 더 좋은 등급을 만드세요.</p></div></li>
<li><div><h3>막히면 도전으로</h3><p>단계가 잘 안 넘어가면 「도전」을 눌러 보세요. 동료와 함께 1분 안에 바위를 부수는 시험입니다. 깨면 곡옥을 얻고, 곡옥은 장비 뽑기에 씁니다. 시작 전에 예상 시간이 나오니 1분이 안 될 것 같으면 강화를 더 하고 오면 됩니다.</p></div></li>
<li><div><h3>자리를 비울 때는 그대로 두기</h3><p>끄고 나가도 성장은 이어집니다. 다시 켰을 때 쌓인 보상부터 받고, 1번으로 돌아가 엽전을 쓰세요.</p></div></li>
</ol></div></section>
<section class="sec pale"><div class="wrap"><h2>단계가 안 넘어갈 때 살펴볼 것</h2><p>먼저 가방을 여세요. 끼운 것보다 좋은 장비가 들어 있거나 합칠 수 있는 장비가 쌓여 있는 경우가 많습니다. 그다음 스킬 칸이 비었는지, 새로 배울 수 있는 것이 있는지 봅니다. 둘 다 끝났다면 도전에서 곡옥을 모아 장비를 뽑을 차례입니다.</p><p>그래도 안 되면 잠시 두세요. 방치형이라 시간이 지나면 엽전이 쌓이고, 강화 몇 번이면 넘어갑니다.</p></div></section>
<section class="sec"><div class="wrap"><h2>게임에 나오는 말</h2>
<details open><summary>엽전</summary><p>요괴를 잡으면 나오는 기본 돈입니다. 공격력, 방어력, 엽전 획득을 강화할 때 씁니다.</p></details>
<details><summary>곡옥</summary><p>장비를 뽑을 때 쓰는 귀한 재화입니다. 도전 같은 콘텐츠에서 얻습니다. 현금으로 바꿀 수는 없습니다.</p></details>
<details><summary>두령</summary><p>단계 끝에서 길을 막는 강한 요괴입니다. 두령을 쓰러뜨려야 다음 단계로 갑니다.</p></details>
<details><summary>한계탑과 보스 토벌</summary><p>팔도 여정과 따로 즐기는 전투입니다. 어느 정도 강해진 뒤에 도전하도록 만들었습니다.</p></details>
<p class="note" style="margin-top:20px">2026년 12월 23일 개발판을 보고 썼습니다. 출시판에서 수치나 순서가 달라지면 이 글도 고치겠습니다.</p></div></section>''')

# ───────── 소식
page('/news/', '소식: 출시 일정과 업데이트 | 꼬마 검객 키우기', '꼬마 검객 키우기의 구글 플레이 심사 상황과 업데이트 기록.',
f'''<section class="sec"><div class="wrap"><h1>소식</h1><p>출시 상황과 바뀐 점을 날짜순으로 적습니다.</p><div style="margin:18px 0 10px">{cta()}</div>
<ul class="log">
<li><time datetime="2026-12-23">12월 23일</time><div><h3>공식 사이트를 열었습니다</h3><p>팔도 지도와 캐릭터, 키우는 법을 볼 수 있습니다. 1.0.15판은 아직 구글 플레이 심사 중입니다. 활잡이 진량화의 기술 화면을 더 크고 화려하게 바꾸는 일과, 새 영웅 동료 여섯 명을 만드는 일을 함께 하고 있습니다.</p></div></li>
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

# ───────── 자주 묻는 질문
FAQ = [('언제 나오나요?','구글 플레이 정식 출시 심사 중입니다. 심사가 언제 끝날지는 구글이 정하기 때문에 날짜를 약속드릴 수 없습니다. 통과하면 이 사이트 첫 화면에 내려받기 단추를 달겠습니다.'),
('아이폰에서도 할 수 있나요?','지금은 안드로이드용만 심사를 받고 있습니다. 아이폰용은 정해진 일정이 없습니다.'),
('무료인가요?','무료로 받아서 할 수 있습니다. 게임 안에는 광고 제거, 꾸러미, 곡옥, 스킨 같은 유료 상품이 있고 결제는 구글 플레이가 처리합니다.'),
('광고가 자꾸 뜨나요?','아닙니다. 「광고 보기」를 직접 눌렀을 때만 나오고, 보면 보상을 받습니다. 「광고 제거」 상품을 사면 광고 없이 보상을 받습니다.'),
('회원 가입을 해야 하나요?','필요 없습니다. 바로 시작할 수 있습니다.'),
('휴대폰을 바꾸면 기록은 어떻게 되나요?','구글 플레이 게임즈에 로그인해 두면 같은 기록이 본인 구글 계정에도 저장돼, 새 기기에서 이어 할 수 있습니다. 로그인하지 않았다면 기록이 기기에만 있어 앱을 지우면 함께 사라집니다.'),
('처음부터 다시 하고 싶어요.','게임 안 설정 → 기타 → 「진행 상황 초기화」를 누르면 됩니다. 지운 기록은 되돌릴 수 없으니 확인하고 누르세요.'),
('몇 살부터 할 수 있나요?','만 13세 이상을 대상으로 만들었습니다. 귀여운 캐릭터가 요괴를 칼과 활로 물리치는 정도이고 피는 나오지 않습니다.'),
('AI로 만든 게임인가요?','네. 코드와 그림, 소리를 모두 AI로 만들었고 방향과 선택은 사람이 했습니다. 자세한 과정은 제작 일지에 있습니다.'),
('예전 AI만렙 사이트는 어디로 갔나요?','이 주소는 2026년 12월 23일부터 「꼬마 검객 키우기」 공식 사이트로 바뀌었습니다. 예전에 로그인했던 계정을 지우고 싶다면 계정 삭제 페이지(aimanleb.com/account-delete/)를 이용해 주세요.')]
page('/faq/', '자주 묻는 질문: 출시, 아이폰, 결제, 기록 옮기기 | 꼬마 검객 키우기', '꼬마 검객 키우기 출시 시기, 아이폰 지원, 광고와 결제, 휴대폰을 바꿀 때 기록 옮기는 법.',
'<section class="sec"><div class="wrap"><h1>자주 묻는 질문</h1>' + ''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ)) + '<p style="margin-top:26px">여기에 없는 것은 <a href="/contact/">문의하기</a>로 보내 주세요.</p></div></section>')

page('/contact/', '문의하기 | 꼬마 검객 키우기', '꼬마 검객 키우기 버그 신고, 결제 문의, 제휴 문의 방법.',
'''<section class="sec"><div class="wrap"><h1>문의하기</h1><p>버그, 결제, 제휴 모두 메일로 받습니다. 한 사람이 만들고 있어 답이 늦을 수 있습니다.</p><p><a class="btn gold" href="mailto:rnrwndgur124@naver.com?subject=%EA%BC%AC%EB%A7%88%20%EA%B2%80%EA%B0%9D%20%ED%82%A4%EC%9A%B0%EA%B8%B0%20%EB%AC%B8%EC%9D%98">rnrwndgur124@naver.com</a></p>
<h2 style="margin-top:34px">버그를 알려 주실 때</h2><p>휴대폰 기종과 안드로이드 버전, 어느 고을 몇 단계였는지, 무엇을 누른 뒤 생겼는지를 적어 주시면 훨씬 빨리 찾습니다. 화면을 찍어 붙여 주시면 더 좋습니다.</p>
<h2 style="margin-top:34px">결제 문의</h2><p>산 물건이 들어오지 않았다면 구글 플레이 영수증의 주문 번호(GPA로 시작)를 함께 보내 주세요. 카드 번호나 비밀번호는 절대 보내지 마세요. 저희는 그런 정보를 묻지 않습니다.</p></div></section>''')
page('/privacy/', '개인정보처리방침 | 꼬마 검객 키우기', '꼬마 검객 키우기 게임과 공식 사이트의 개인정보 처리 안내.',
'''<section class="sec"><div class="wrap"><h1>개인정보처리방침</h1><h2>게임</h2><p>「꼬마 검객 키우기 : 방치형 RPG」 앱의 개인정보 처리는 <a href="/kkoma/privacy/">게임 개인정보처리방침</a>에 적혀 있습니다.</p>
<h2 style="margin-top:30px">이 사이트</h2><p>이 사이트는 회원 가입을 받지 않고, 이름이나 연락처를 입력하는 칸도 없습니다. 방문자 수를 세기 위해 쿠키를 쓰지 않는 Cloudflare 웹 분석을 사용합니다. 글꼴을 불러오기 위해 Google Fonts에 접속하며, 이때 IP 주소가 Google에 전달될 수 있습니다. 메일로 문의하시면 보내신 주소와 내용은 답을 드리는 데만 씁니다.</p>
<h2 style="margin-top:30px">예전 AI만렙 회원</h2><p>이 주소에서 운영하던 AI만렙에 로그인한 적이 있다면 <a href="/account-delete/">계정 삭제 페이지</a>에서 계정 정보를 지울 수 있습니다.</p>
<h2 style="margin-top:30px">책임자와 문의</h2><p>영상떡상레이더 대표 국중혁. 연락처는 <a href="/contact/">문의하기</a>에 있습니다. 내용이 바뀌면 이 페이지에 알립니다.</p><p class="note">시행일 2026년 12월 23일</p></div></section>''')
page('/terms/', '이용약관 | 꼬마 검객 키우기', '꼬마 검객 키우기 공식 사이트 이용약관.',
'''<section class="sec"><div class="wrap"><h1>이용약관</h1><p>이 약관은 「꼬마 검객 키우기」 공식 사이트(aimanleb.com)를 이용할 때 적용됩니다. 게임 앱의 약관은 게임 안 설정 → 기타에서 볼 수 있습니다.</p>
<h2 style="margin-top:28px">사이트의 정보</h2><p>출시 일정, 수치, 화면은 개발 중인 내용이라 바뀔 수 있습니다. 바뀐 것을 알게 되면 고치겠지만, 사이트와 게임 내용이 다르면 게임 안의 표시가 우선합니다.</p>
<h2 style="margin-top:28px">그림과 글의 사용</h2><p>사이트와 게임의 그림, 글, 이름의 권리는 영상떡상레이더에 있습니다. 공략 글이나 리뷰, 방송에서 게임을 소개하려고 화면을 쓰는 것은 자유입니다. 그림을 떼어 상품으로 팔거나 다른 게임에 쓰는 것은 안 됩니다.</p>
<h2 style="margin-top:28px">바깥 링크</h2><p>구글 플레이처럼 다른 회사가 운영하는 페이지에서는 그 회사의 약관이 적용됩니다.</p><p class="note">시행일 2026년 12월 23일</p></div></section>''')
page('/404.html', '길을 잃었습니다 | 꼬마 검객 키우기', '찾는 페이지가 없습니다.',
f'''<section class="sec"><div class="wrap two"><div><h1>여긴 지도에 없는 고을입니다</h1><p>이 주소는 이제 게임 「꼬마 검객 키우기」 공식 사이트입니다. 예전 AI만렙에 있던 글은 내렸습니다.</p><div class="row"><a class="btn gold" href="/">첫 화면으로</a><a class="btn" href="/map/">팔도 지도 보기</a></div></div><div class="pic">{im("bg-hambuk.jpg","눈 덮인 국경의 망루")}</div></div></section>''', index=False)

open(OUT + '/style.css', 'w').write(CSS.strip())
# 예전 AI만렙 앱(PWA)이 남긴 저장본을 지우고 스스로 사라지는 서비스 워커
open(OUT + '/sw.js', 'w').write("self.addEventListener('install',function(){self.skipWaiting()});self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.map(function(x){return caches.delete(x)}))}).then(function(){return self.registration.unregister()}).then(function(){return self.clients.matchAll({type:'window'})}).then(function(c){c.forEach(function(w){w.navigate(w.url)})}))});\n")
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>' for p, i in PAGES.items() if i) + '</urlset>\n')
print(len(PAGES), 'pages')
