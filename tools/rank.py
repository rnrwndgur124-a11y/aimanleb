#!/usr/bin/env python3
"""/rank/ 「한국인이 뽑은 AI 순위」 페이지 생성. 투표 데이터는 브라우저가 파이어베이스(vsv)에서 바로 읽어 계산한다.
python3 tools/rank.py"""
import os, sys, re
import types
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grow.py')).read()
grow = types.SimpleNamespace()
_g = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grow.py')}
exec(_src[:_src.find('def prompt_box')], _g)  # grow.py의 page 템플릿만 가져옴(다른 페이지는 다시 만들지 않음)
grow.page, grow.TODAY = _g['page'], _g['TODAY']

BODY = r'''
<h1>한국인이 뽑은 AI 순위</h1>
<p class="lead">AI만렙 <a href="/vs/">AI 비교</a>에서 같은 질문을 여러 AI에 동시에 보내고, 이용자가 <b>가장 좋은 답 하나</b>에 투표한 결과를 그대로 모았습니다. 가짜 숫자나 회사 광고 없이, 실제 투표만 셉니다.</p>
<div class="box" id="rkSum">%%SUM%%</div>
<div class="chips" id="rkTabs" role="tablist"></div>
<p class="small" style="margin:6px 0"><label><input type="checkbox" id="rkBlind"> 이름 가리고 한 투표(블라인드)만 보기</label> · <label><select id="rkDays"><option value="0">전체 기간</option><option value="30">최근 30일</option><option value="7">최근 7일</option></select></label></p>
<div class="tw"><table id="rkTbl"><thead><tr><th>순위</th><th>AI</th><th>승률</th><th>이긴 판 / 나온 판</th></tr></thead><tbody>%%ROWS%%</tbody></table></div>
<h2>대결에 나오는 AI</h2>
<ul>
<li><b>💬 글</b>: ChatGPT · Claude · Gemini · Grok · DeepSeek</li>
<li><b>🖼️ 이미지</b>: GPT 이미지 · 나노바나나 · Grok Imagine · Seedream · FLUX</li>
<li><b>🎬 영상</b>: Kling · Seedance · Veo · Wan · Hailuo</li>
<li><b>🔊 목소리</b>: ElevenLabs · OpenAI 음성 · Gemini 음성 · Grok 음성 · Amazon Polly</li>
<li><b>🎵 노래</b>: Lyria 3 클립 · Lyria 3.5</li>
</ul>
<p class="small">대결에 넣는 AI는 <a href="/vs/">AI 비교</a> 화면의 목록과 같아요. 모델이 바뀌면 이 목록도 함께 바꿔요.</p>
<p><a class="cta" href="/vs/">🏆 나도 투표하러 가기</a><a class="cta g" href="/stats/">📊 사용자 수로 본 AI 순위</a><a class="cta g" href="/tools/">🧰 분야별 AI 도구</a></p>
<h2>이렇게 셉니다</h2>
<ul>
<li><b>승률</b> = 그 AI가 1등으로 뽑힌 판 ÷ 그 AI가 대결에 나온 판. 많이 나온 AI가 유리하지 않도록 비율로 봅니다.</li>
<li>나온 판이 <b>5판 미만</b>인 AI는 순위 아래에 따로 둡니다. 판이 적으면 한두 표로 순위가 크게 흔들리기 때문입니다.</li>
<li><b>블라인드</b> 투표는 AI 이름을 가린 채 답만 보고 고른 것이라 이름값의 영향이 적습니다.</li>
<li>연습 모드 투표와 질문 내용, 이름·계정 같은 개인 정보는 저장하지 않습니다. 어느 탭(글·이미지·영상·목소리·노래)에서 어떤 AI들이 겨뤄 누가 이겼는지만 저장합니다.</li>
<li>AI만렙 이용자의 투표라 전체 한국인을 대표하는 조사는 아닙니다. 투표가 쌓일수록 정확해집니다.</li>
</ul>
<script>
(function(){
var URL='https://tuzaworld-f5ebf-default-rtdb.asia-southeast1.firebasedatabase.app/vsv.json';
var TN={chat:'💬 글',img:'🖼️ 이미지',vid:'🎬 영상',tts:'🔊 목소리',song:'🎵 노래'};
var NM={gpt:'ChatGPT',claude:'Claude',gemini:'Gemini',grok:'Grok',deepseek:'DeepSeek',gptimg:'GPT 이미지',nano:'나노바나나',grokimg:'Grok Imagine',seedream:'Seedream',flux:'FLUX',kling:'Kling',seedance:'Seedance',veo:'Veo',wan:'Wan',hailuo:'Hailuo',eleven:'ElevenLabs',oaitts:'OpenAI 음성',gemtts:'Gemini 음성',groktts:'Grok 음성',polly:'Amazon Polly',lyriaclip:'Lyria 3 클립',lyria35:'Lyria 3.5'};
var V=[],tab='chat';function $(i){return document.getElementById(i)}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function nm(k){return NM[k]||k}
function draw(){
 var bl=$('rkBlind').checked,days=+$('rkDays').value,since=days?Date.now()-days*864e5:0;
 var L=V.filter(function(v){return v.t===tab&&(!bl||v.b)&&(!since||v.d>=since)});
 var S={};L.forEach(function(v){String(v.n||'').split(',').forEach(function(k){if(!k)return;S[k]=S[k]||{w:0,n:0};S[k].n++});if(S[v.w])S[v.w].w++});
 var ks=Object.keys(S),ok=ks.filter(function(k){return S[k].n>=5}),few=ks.filter(function(k){return S[k].n<5});
 function r(k){return S[k].n?S[k].w/S[k].n:0}
 ok.sort(function(a,b){return r(b)-r(a)||S[b].n-S[a].n});few.sort(function(a,b){return S[b].n-S[a].n});
 var h='',i=0;ok.forEach(function(k){i++;var p=Math.round(r(k)*100);h+='<tr><td><b>'+(i<4?['🥇','🥈','🥉'][i-1]:i)+'</b></td><td><b>'+esc(nm(k))+'</b></td><td><div style="background:#eef;border-radius:6px;overflow:hidden;min-width:90px"><div style="width:'+p+'%;background:#5b4cf0;color:#fff;font-size:12px;padding:2px 6px;white-space:nowrap">'+p+'%</div></div></td><td>'+S[k].w+' / '+S[k].n+'</td></tr>'});
 few.forEach(function(k){h+='<tr style="color:#889"><td>—</td><td>'+esc(nm(k))+'</td><td>판이 적어요</td><td>'+S[k].w+' / '+S[k].n+'</td></tr>'});
 $('rkTbl').tBodies[0].innerHTML=h||'<tr><td colspan="4">아직 이 조건의 투표가 없어요. <a href="/vs/">첫 투표를 남겨 주세요</a>.</td></tr>';
 var tabs='';Object.keys(TN).forEach(function(t){var c=V.filter(function(v){return v.t===t}).length;tabs+='<a href="#'+t+'" data-t="'+t+'" style="'+(t===tab?'background:#5b4cf0;color:#fff;border-color:#5b4cf0':'')+'">'+TN[t]+' '+c+'</a>'});$('rkTabs').innerHTML=tabs;
}
$('rkTabs').addEventListener('click',function(e){var a=e.target.closest('a[data-t]');if(!a)return;e.preventDefault();tab=a.dataset.t;history.replaceState(null,'','#'+tab);draw()});
$('rkBlind').onchange=draw;$('rkDays').onchange=draw;
var h0=(location.hash||'').slice(1);if(TN[h0])tab=h0;
fetch(URL,{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){
 V=j?Object.keys(j).map(function(k){return j[k]}).filter(function(v){return v&&v.t&&v.w}):[];
 var last=V.reduce(function(a,v){return Math.max(a,v.d||0)},0);
 $('rkSum').innerHTML='지금까지 <b>'+V.length.toLocaleString()+'표</b>가 모였어요'+(last?' · 마지막 투표 '+new Date(last).toLocaleString('ko-KR',{month:'long',day:'numeric',hour:'numeric',minute:'2-digit'}):'')+(V.length<50?'<br><span class="small">아직 표가 적어 순위가 자주 바뀝니다. <a href="/vs/">투표</a>가 쌓일수록 정확해져요.</span>':'');
 draw()}).catch(function(){$('rkSum').textContent='투표를 불러오지 못했어요. 잠시 뒤 새로고침해 주세요.';draw()});
})();
</script>'''

FAQ = [
    ('한국인이 뽑은 AI 순위는 어떻게 만들어지나요?', 'AI만렙 AI 비교에서 같은 질문에 여러 AI가 답하면, 이용자가 가장 좋은 답 하나에 투표합니다. 그 투표를 모아 AI마다 나온 판 대비 이긴 판(승률)으로 순위를 매깁니다.'),
    ('블라인드 투표는 무엇인가요?', 'AI 이름을 가린 채 답만 보고 고르는 투표입니다. 투표한 뒤에 어느 AI였는지 공개됩니다. 이름값에 덜 흔들리므로 실력 비교에 더 가깝습니다.'),
    ('내 질문도 저장되나요?', '아니요. 질문과 답, 이름이나 계정 정보는 저장하지 않습니다. 어느 탭에서 어떤 AI들이 겨뤄 누가 이겼는지만 익명으로 저장합니다.'),
    ('순위가 자주 바뀌는 이유는?', '투표가 아직 많지 않아서입니다. 나온 판이 5판 미만인 AI는 순위에서 따로 표시하고, 표가 쌓일수록 순위가 안정됩니다.'),
]

if __name__ == '__main__':
    import json, datetime
    try:
        SNAP = json.load(open('assets/vote-snapshot.json'))
    except Exception:
        SNAP = {'votes': 0, 'checked': ''}
    ck = SNAP.get('checked', '')[:16].replace('T', ' ')
    try:
        d = datetime.datetime.fromisoformat(SNAP['checked'])
        ckk = '%d월 %d일 %d시 %d분' % (d.month, d.day, d.hour, d.minute)
    except Exception:
        ckk = ck
    nv = int(SNAP.get('votes', 0))
    SUM = ('지금까지 모인 표: <b>%s표</b> (%s 확인). ' % (format(nv, ','), ckk)
           + ('아직 표가 적어 순위를 매기지 않았어요. 표가 30표 이상 모이면 승률 순위를 보여 드려요.' if nv < 30 else '이 페이지를 열면 최신 투표로 다시 계산해요.')
           + '<br><span class="small">페이지를 열면 실시간 투표 수로 바뀌어요.</span>')
    ROWS = '<tr><td colspan="4">아직 순위를 매길 만큼 표가 모이지 않았어요. <a href="/vs/">AI 비교</a>에서 첫 투표를 남겨 주세요.</td></tr>' if nv < 30 else ''
    BODY = BODY.replace('%%SUM%%', SUM).replace('%%ROWS%%', ROWS)
    p = grow.page('/rank/', '한국인이 뽑은 AI 순위 - ChatGPT·Claude·Gemini 투표 승률 (표 수 공개) | AI만렙',
                  '같은 질문에 AI 여러 개가 답하고 이용자가 가장 좋은 답에 투표한 결과로 매기는 AI 순위. 표 수와 판 수를 그대로 공개하고, 표가 적을 때는 순위를 매기지 않아요.',
                  '<a href="/vs/">AI 비교</a> › AI 순위', BODY, FAQ, '한국인이 뽑은 AI 순위')
    if nv < 30:  # 표가 적은 동안은 얇은 페이지로 보이지 않게 검색 제외(링크는 따라가게)
        f = 'rank/index.html'; h = open(f).read()
        if 'name="robots"' not in h:
            h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,follow">', 1)
            open(f, 'w').write(h)
        sm = open('sitemap.xml').read()
        sm2 = re.sub(r'<url><loc>https://aimanleb.com/rank/</loc>.*?</url>\n?', '', sm, flags=re.S)
        if sm2 != sm: open('sitemap.xml', 'w').write(sm2)
    sm = open('sitemap.xml').read()
    if nv >= 30 and '/rank/' not in sm:
        sm = sm.replace('</urlset>', '<url><loc>https://aimanleb.com/rank/</loc><lastmod>%s</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>\n</urlset>' % grow.TODAY)
        open('sitemap.xml', 'w').write(sm)
    print('ok', p)
