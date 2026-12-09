# 앱 v4: 금융 앱 홈 구성을 AI로 옮긴 층 (홈 지수·일정·혜택, 고수 조합 따라하기, 내 AI 지갑, 채팅방 태그, 소식 피드, 더보기 묶음, 떠 있는 탭바)
_ap_v4_css = ('<style>'
 '.ap{--x-card:#fff;--x-ink:#111827;--x-mute:#6b7280;--x-line:#e5e7eb;--x-soft:#f5f6fa;--x-gold:#e07a1f;--x-gold2:#ffb547}'
 'html.apmode .ap{--x-card:#1b1f2b;--x-ink:#f4f5f8;--x-mute:#9aa3b2;--x-line:rgba(255,255,255,.07);--x-soft:#1b1f29;--x-gold:#ffb547;--x-gold2:#ff8a2b}'
 '.x4-hi{margin:2px 0 10px}.x4-hi b{display:block;font-size:22px;letter-spacing:-.03em;color:var(--x-ink)}.x4-hi span{font-size:13px;color:var(--x-mute)}'
 '.x4-tick{display:flex;align-items:center;gap:10px;width:100%;border:1px solid var(--x-line);background:var(--x-card);border-radius:14px;padding:11px 14px;margin:0 0 12px;cursor:pointer;text-align:left;overflow:hidden}'
 '.x4-tick i{font-style:normal}.x4-tick span{flex:1;font-size:14px;color:var(--x-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;transition:opacity .35s}'
 '.x4-tiles{display:flex;gap:10px;overflow-x:auto;padding:2px 2px 12px;margin:0 -2px}.x4-tiles::-webkit-scrollbar{display:none}'
 '.x4-tiles a,.x4-tiles button{flex:0 0 76px;height:84px;border-radius:18px;border:1px solid var(--x-line);background:var(--x-card);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-size:12px;font-weight:700;color:var(--x-ink);text-decoration:none;cursor:pointer;padding:0}'
 '.x4-tiles i{font-style:normal;font-size:24px;line-height:1}'
 '.x4-tiles a,.x4-tiles button{text-align:center;line-height:1.25}.x4-tiles .w{flex:0 0 116px}html.apmode .ap .x4-tiles a{color:var(--x-ink)!important}html.apmode .ap .x4-tiles a.g1{color:#1a1206!important}'
 '.x4-tiles .g1{background:linear-gradient(140deg,#ffd98a,#ff8a2b);border:0;color:#1a1408}'
 '.x4-box{border:1px solid var(--x-line);background:var(--x-card);border-radius:18px;padding:14px 16px;margin:0 0 12px}'
 '.x4-h{display:flex;justify-content:space-between;align-items:baseline;margin:18px 0 8px}.x4-h b{font-size:17px;color:var(--x-ink);letter-spacing:-.02em}.x4-h a,.x4-h em{font-size:12.5px;color:var(--x-mute);font-style:normal;text-decoration:none;cursor:pointer}'
 '.x4-sum div{display:flex;gap:10px;padding:8px 0;cursor:pointer;align-items:flex-start}.x4-sum div+div{border-top:1px solid var(--x-line)}.x4-sum i{font-style:normal;flex:0 0 22px;height:22px;border-radius:7px;background:var(--x-soft);color:var(--x-gold);font-weight:800;font-size:12.5px;display:flex;align-items:center;justify-content:center;margin-top:1px}.x4-sum span{font-size:14.5px;line-height:1.45;color:var(--x-ink)}'
 '.x4-idx{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 0 4px}.x4-idx>div{border:1px solid var(--x-line);background:var(--x-card);border-radius:16px;padding:12px 14px}'
 '.x4-idx small{display:block;font-size:12px;color:var(--x-mute)}.x4-idx b{display:block;font-size:22px;letter-spacing:-.03em;color:var(--x-ink);margin:4px 0 2px}.x4-idx em{font-style:normal;font-size:12px;color:#16a34a;font-weight:700}.x4-idx svg{display:block;width:100%;height:28px;margin-top:6px}'
 '.x4-fx{display:flex;justify-content:space-between;align-items:center;gap:10px}.x4-fx b{font-size:16px;color:var(--x-ink)}.x4-fx small{display:block;font-size:11.5px;color:var(--x-mute);margin-top:2px}.x4-fx span{font-size:13px;color:var(--x-gold);font-weight:700;text-align:right}'
 '.x4-cal>div{display:flex;align-items:center;gap:12px;padding:10px 0;cursor:pointer}.x4-cal>div+div{border-top:1px solid var(--x-line)}'
 '.x4-cal .dt{flex:0 0 46px;text-align:center;border-radius:12px;background:var(--x-soft);padding:6px 0}.x4-cal .dt b{display:block;font-size:16px;color:var(--x-ink)}.x4-cal .dt small{font-size:11px;color:var(--x-mute)}'
 '.x4-cal .tx{flex:1;min-width:0}.x4-cal .tx b{display:block;font-size:14.5px;color:var(--x-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.x4-cal .tx small{font-size:12px;color:var(--x-mute)}'
 '.x4-dd{flex:0 0 auto;font-size:12px;font-weight:800;border-radius:99px;padding:4px 9px;background:var(--x-soft);color:var(--x-ink)}.x4-dd.hot{background:#fde68a;color:#7c2d12}html.apmode .x4-dd.hot{background:rgba(255,181,71,.18);color:#ffb547}'
 '.x4-pills{display:flex;flex-wrap:wrap;gap:8px}.x4-pills a{border-radius:99px;padding:9px 14px;font-size:13.5px;font-weight:700;text-decoration:none;color:#fff}'
 '.x4-pros{display:flex;gap:12px;overflow-x:auto;padding:2px 2px 8px}.x4-pros::-webkit-scrollbar{display:none}.x4-pros div{flex:0 0 82px;text-align:center;cursor:pointer}'
 '.x4-av{width:64px;height:64px;margin:0 auto 6px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;color:#1a1408;background:linear-gradient(140deg,#ffd98a,#ff8a2b);box-shadow:0 0 0 2px var(--x-card),0 0 0 4px #ff8a2b}'
 '.x4-av{overflow:hidden;padding:0}.x4-av svg{display:block;width:100%;height:100%}.x4-h3{display:flex;align-items:center;gap:10px}.x4-avs{display:inline-flex!important;width:44px!important;height:44px!important;margin:0!important;flex:0 0 44px;box-shadow:0 0 0 2px var(--x-card),0 0 0 3.5px #ff8a2b!important}'
 '.x4-lg{display:inline-block;vertical-align:-4px;margin-right:7px;border-radius:5px;background:#fff;padding:1.5px;object-fit:contain;box-sizing:border-box}.amcc b .x4-lg{vertical-align:-5px}#apqr h3 .x4-lg{vertical-align:-5px}.x4-rec .x4-iml{background:#fff!important;position:relative}.x4-rec .x4-iml .x4-lg{width:56px;height:56px;margin:0;padding:4px;border-radius:12px;position:relative;z-index:1}.x4-rec .x4-iml:has(.x4-lg){font-size:0}'
 '.x4-pc{border:1px solid var(--x-line);background:var(--x-card);border-radius:18px;padding:14px 16px;margin:0 0 12px}.x4-pc .hd{display:flex;align-items:center;gap:12px;margin-bottom:8px}.x4-pc .x4-av{width:52px;height:52px;margin:0;flex:0 0 52px}.x4-pc .nm b{display:block;font-size:17px;color:var(--x-ink)}.x4-pc .nm small{font-size:13px;color:var(--x-mute)}'
 '.x4-pc .ds{margin:2px 0 10px;padding:11px 13px;border-radius:12px;background:rgba(255,181,71,.08);border:1px solid rgba(255,181,71,.18);font-size:14.5px;line-height:1.55;color:var(--x-ink)!important}'
 '.x4-pc .it{display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid var(--x-line);cursor:pointer}.x4-pc .it b{flex:0 0 auto;font-size:15.5px;color:var(--x-ink);white-space:nowrap}.x4-pc .it span{flex:1;text-align:right;font-size:14px;color:var(--x-mute);line-height:1.4}'
 '.x4-pc .ft{display:flex;align-items:center;justify-content:space-between;gap:10px;border-top:1px solid var(--x-line);padding-top:10px;margin-top:2px}.x4-pc .ft span{font-size:11.5px;color:var(--x-mute);text-align:right}.x4-pc .ft a{color:var(--x-mute)!important}.x4-fl{border:1px solid rgba(255,138,43,.5);background:none;color:var(--x-gold);border-radius:99px;padding:8px 13px;font-weight:800;font-size:13.5px;cursor:pointer;white-space:nowrap}.x4-fl.on{background:linear-gradient(90deg,#ffd98a,#ff8a2b);color:#1a1206;border:0}'
 'html.apmode #v-box>*:not(h2):not(#x4cal){display:none!important}'
 '#x4cal .c-top{border-radius:22px;padding:18px;background:linear-gradient(150deg,#232838,#151821);border:1px solid rgba(255,181,71,.2);margin:4px 0 14px}#x4cal .c-top span{display:block;font-size:15px;color:#a7aebc}#x4cal .c-top b{display:block;font-size:34px;font-weight:900;color:#fff;letter-spacing:-.03em;margin:4px 0 8px}#x4cal .c-top em{font-style:normal;display:inline-block;background:rgba(255,181,71,.14);color:#ffc773;border-radius:12px;padding:8px 12px;font-size:15px;font-weight:800}'
 '#x4cal .c-box{border:1px solid var(--x-line);background:var(--x-card);border-radius:20px;padding:12px}#x4cal .c-mh{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}#x4cal .c-mh b{font-size:18px;color:var(--x-ink)}#x4cal .c-mh button{width:40px;height:40px;border-radius:12px;border:0;background:var(--x-soft);color:var(--x-ink);font-size:22px;cursor:pointer}'
 '#x4cal .c-g{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}#x4cal .c-g i{font-style:normal;font-size:13px;color:var(--x-mute);padding:4px 0}#x4cal .c-g i.su{color:#f87171}#x4cal .c-g i.sa{color:#60a5fa}'
 '#x4cal .c-d{position:relative;height:50px;border:0;border-radius:12px;background:none;color:var(--x-ink);font-size:16px;font-weight:600;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:6px;gap:3px}#x4cal .c-d.td{box-shadow:inset 0 0 0 2px rgba(255,181,71,.6)}#x4cal .c-d.pay{background:rgba(255,138,43,.16);color:#ffc773;font-weight:900}#x4cal .c-d.sel{background:linear-gradient(140deg,#ffd98a,#ff8a2b);color:#1a1206}'
 '#x4cal .c-d u{display:flex;gap:2px;text-decoration:none}#x4cal .c-d u img{margin:0;width:14px;height:14px;border-radius:4px;padding:0}#x4cal .c-d u em{width:6px;height:6px;border-radius:50%;background:#ff8a2b}'
 '#x4cal .c-h{font-size:17px;font-weight:800;color:var(--x-ink);margin:18px 2px 8px}#x4cal .c-rw{display:flex;gap:8px;align-items:stretch;margin:0 0 8px}#x4cal .c-rw .c-r{margin:0;flex:1;min-width:0}#x4cal .c-x{flex:0 0 64px;border:1px solid rgba(248,113,113,.35);background:rgba(248,113,113,.08);color:#f87171;border-radius:16px;font-size:15px;font-weight:800;cursor:pointer}#x4cal .c-x.ok{background:#dc2626;color:#fff;border-color:#dc2626;flex-basis:84px}#x4cal .c-r{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;text-align:left;border:1px solid var(--x-line);background:var(--x-card);border-radius:16px;padding:14px;margin:0 0 8px;cursor:pointer}'
 '#x4cal .c-r .n{font-size:17px;font-weight:800;color:var(--x-ink)}#x4cal .c-r .n small{display:block;font-size:13.5px;font-weight:500;color:var(--x-mute);margin-top:2px}#x4cal .c-r .a{text-align:right;font-size:16px;font-weight:800;color:var(--x-ink)}#x4cal .c-r .a small{display:block;font-size:13px;color:var(--x-mute);margin-top:2px}#x4cal .c-r .a small.hot{color:#ffb547}#x4cal .c-empty{color:var(--x-mute);font-size:15px;padding:6px 2px}'
 '#x4sh{position:fixed;inset:0;z-index:200;background:rgba(0,0,0,.55);display:flex;align-items:flex-end}#x4sh .sh{width:100%;max-height:86vh;overflow:auto;background:#1b1f2b;border-radius:24px 24px 0 0;padding:18px 18px calc(24px + env(safe-area-inset-bottom));color:#eef0f4}'
 '#x4sh .sh-t{display:flex;justify-content:space-between;align-items:center}#x4sh .sh-t b{font-size:20px}#x4sh .sh-t button{border:0;background:#252a38;color:#eef0f4;width:40px;height:40px;border-radius:12px;font-size:18px;cursor:pointer}#x4sh .sh-l{font-size:16px;font-weight:800;margin:16px 0 8px;color:#ffc773}'
 '#x4sh .sh-c{display:flex;flex-wrap:wrap;gap:8px}#x4sh .sh-c button{border:1px solid rgba(255,255,255,.12);background:#252a38;color:#eef0f4;border-radius:14px;padding:12px 14px;font-size:15.5px;font-weight:700;cursor:pointer}#x4sh .sh-c button small{color:#a7aebc;font-weight:500}#x4sh .sh-c button.on{background:linear-gradient(90deg,#ffd98a,#ff8a2b);color:#1a1206;border-color:transparent}#x4sh .sh-c button.on small{color:#3a2a10}'
 '#x4sh input:focus{outline:2px solid #ff8a2b!important;border-color:transparent!important}#x4sh input{width:100%;box-sizing:border-box;background:#252a38;color:#fff;border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:14px;font-size:17px;margin-bottom:10px}#x4sh .x4-cta{margin-top:18px}#x4sh .sh-del{display:block;width:100%;border:0;background:none;color:#f87171;font-size:15px;font-weight:700;padding:10px;cursor:pointer}'
 'html.apmode #v-job>*:not(h2):not(#x4job){display:none!important}'
 '#x4job .j-q{width:100%;box-sizing:border-box;font-size:18px;padding:16px;border-radius:16px;margin:4px 0 12px}#x4job .j-q:focus{outline:2px solid #ff8a2b!important;outline-offset:0;border-color:transparent!important}'
 '#x4job .j-l{display:flex;flex-direction:column;gap:8px}#x4job .j-r{display:flex;align-items:center;gap:12px;width:100%;text-align:left;border:1px solid var(--x-line);background:var(--x-card);border-radius:16px;padding:16px;font-size:18px;font-weight:800;color:var(--x-ink);cursor:pointer;animation:x4in .35s ease both}#x4job .j-r span{font-size:24px}#x4job .j-r em{margin-left:auto;font-style:normal;color:var(--x-mute);font-size:24px}'
 '@keyframes x4in{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}@media (prefers-reduced-motion:reduce){#x4job .j-r,#x4job .j-ai{animation:none}}'
 '#x4job .j-hd{display:flex;align-items:center;gap:14px;margin:0 0 16px}#x4job .j-hd span{font-size:44px}#x4job .j-hd b{font-size:26px;line-height:1.3;color:var(--x-ink);letter-spacing:-.03em}'
 '#x4job .j-ai{border:1px solid var(--x-line);background:var(--x-card);border-radius:20px;padding:16px 16px 14px;margin:0 0 12px;animation:x4in .4s ease both}#x4job .j-n{display:flex;align-items:center;gap:10px}#x4job .j-n i{font-style:normal;flex:0 0 28px;height:28px;border-radius:9px;background:linear-gradient(140deg,#ffd98a,#ff8a2b);color:#1a1206;font-weight:900;display:grid;place-items:center;font-size:15px}'
 '#x4job .j-n .x4-lg{margin:0;width:30px;height:30px;border-radius:8px}#x4job .j-ini{font-style:normal;width:30px;height:30px;border-radius:8px;background:#2a2f3d;display:grid;place-items:center;font-weight:800;color:#fff}#x4job .j-n b{font-size:21px;color:var(--x-ink);letter-spacing:-.02em}'
 '#x4job .j-ai p{margin:10px 0 12px;font-size:16.5px;line-height:1.6;color:#d4d8e0!important}#x4job .j-f{display:flex;align-items:center;justify-content:space-between;gap:10px}#x4job .j-f span{font-size:14px;color:var(--x-mute)}#x4job .j-go{flex:0 0 auto;background:linear-gradient(90deg,#ffd98a,#ff8a2b);color:#1a1206!important;font-weight:900;border-radius:12px;padding:11px 16px;font-size:15.5px;text-decoration:none}'
 'html.apmode #v-dev>*:not(h2):not(#x4dev){display:none!important}'
 '#x4dev .dv-g{display:grid;grid-template-columns:1fr 1fr;gap:12px}#x4dev .dv{display:block;text-align:left;border:1px solid var(--x-line);background:var(--x-card);border-radius:18px;padding:10px 10px 14px;cursor:pointer;color:var(--x-ink)}'
 '#x4dev .dv .im{border-radius:14px;overflow:hidden;margin-bottom:10px;aspect-ratio:4/3}#x4dev .dv b{display:block;font-size:16px;line-height:1.35;color:var(--x-ink);margin:0 2px}#x4dev .dv em{display:block;font-style:normal;font-size:17px;font-weight:900;color:#ffb547;margin:6px 2px 0}'
 '#x4dev .dv-cp{display:block;margin:10px 2px 0;text-align:center;background:#f7f8fa;color:#e03e2f!important;font-weight:900;font-size:14px;border-radius:10px;padding:9px 6px;text-decoration:none}#x4dev .dv .dx{display:none;margin:10px 2px 0;font-size:14px;line-height:1.55;color:var(--x-mute)}#x4dev .dv .dx p{margin:0 0 6px}#x4dev .dv .dx .k{color:var(--x-ink)}#x4dev .dv.open{grid-column:1/-1}#x4dev .dv.open .dx{display:block}'
 '.x4-pros b{display:block;font-size:12.5px;color:var(--x-ink)}.x4-pros small{font-size:11px;color:var(--x-mute)}'
 '.x4-fab{display:none;position:fixed;right:16px;bottom:96px;z-index:55;width:58px;height:58px;border-radius:50%;border:2px solid #ff8a2b;background:#1b1f2b;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 10px 26px rgba(0,0,0,.45)}'
 'html.apmode .x4-fab{display:flex}html.apmode body:has(#v-onb.on) .x4-fab,html.apmode body:has(#v-find.on) .x4-fab,html.apmode body:has(#v-ai.on) .x4-fab{display:none}'
 'html.apmode .aptab{left:10px!important;right:10px!important;bottom:calc(8px + env(safe-area-inset-bottom))!important;border-radius:26px!important;border:1px solid rgba(255,255,255,.08)!important;background:rgba(21,24,33,.96)!important;padding:8px 2px 7px!important;box-shadow:0 12px 30px rgba(0,0,0,.5)}'
 'html.apmode .aptab button{color:#7b8394!important;font-size:11.5px!important;font-weight:600}html.apmode .aptab button.on{color:#ffb547!important;font-weight:800}'
 '.x4-trk{text-align:center;padding:8px 4px 4px}.x4-trk b{display:block;font-size:23px;line-height:1.3;letter-spacing:-.03em;color:var(--x-ink)}.x4-trk p{margin:8px 0 0;font-size:14px;color:var(--x-mute)}'
 '.x4-feat{border-radius:20px;padding:16px;margin:14px 0;background:linear-gradient(160deg,rgba(255,138,43,.22),rgba(255,138,43,.04));border:1px solid rgba(255,138,43,.4)}'
 '.x4-feat .r{display:flex;align-items:center;gap:12px}.x4-feat .x4-av{margin:0;width:52px;height:52px;font-size:19px}.x4-feat .r b{font-size:16px;color:var(--x-ink)}.x4-feat .r small{display:block;font-size:12.5px;color:var(--x-mute)}'
 '.x4-feat .c{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 4px}.x4-feat .c span{background:var(--x-card);border:1px solid var(--x-line);border-radius:99px;padding:5px 11px;font-size:13px;color:var(--x-ink);font-weight:600}'
 '.x4-feat p{margin:8px 0 0;font-size:13px;color:var(--x-mute);text-align:center}'
 '.x4-cta{display:block;width:100%;border:0;border-radius:16px;padding:15px;font-size:15.5px;font-weight:800;cursor:pointer;background:linear-gradient(90deg,#ffd98a,#ff8a2b);color:#1a1408;margin:8px 0 14px}'
 '.x4-jobs{display:flex;gap:10px;overflow-x:auto;padding:2px 2px 10px}.x4-jobs::-webkit-scrollbar{display:none}.x4-jobs>div{flex:0 0 70%;border:1px solid var(--x-line);background:var(--x-card);border-radius:16px;padding:14px}'
 '.x4-jobs b{color:var(--x-ink);font-size:15px}.x4-jobs p{margin:6px 0 10px;font-size:13px;color:var(--x-mute);line-height:1.5}.x4-jobs button{border:1px solid rgba(255,138,43,.5);background:none;color:var(--x-gold);border-radius:99px;padding:7px 12px;font-weight:700;font-size:13px;cursor:pointer}'
 '.x4-wal{border-radius:22px;padding:18px;margin:6px 0 14px;background:linear-gradient(150deg,#1b1f2b,#0f1218);border:1px solid rgba(255,181,71,.18);color:#e7e9ee}'
 '.x4-wal .t{display:flex;justify-content:space-between;align-items:center}.x4-wal .t span{font-size:13.5px;color:#a7aebc}.x4-wal .t div{display:flex;gap:6px}'
 '.x4-wal .t button{border:1px solid rgba(255,255,255,.1);background:#232836;color:#ffb547;border-radius:99px;padding:5px 10px;font-size:12.5px;font-weight:800;cursor:pointer}'
 '.x4-wal .v{font-size:32px;font-weight:800;letter-spacing:-.03em;color:#fff;margin:10px 0 2px}.x4-wal .s{font-size:13px;color:#a7aebc}'
 '.x4-wal .bar{height:8px;border-radius:9px;background:rgba(255,255,255,.08);margin:14px 0 6px;overflow:hidden}.x4-wal .bar i{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,#ffd98a,#ff8a2b)}'
 '.x4-wal .row{display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,.07);padding:11px 0 0;margin-top:12px;font-size:14px;color:#c9ced8}.x4-wal .row b{color:#fff}'
 '.x4-wal input{width:120px;background:#232836!important;color:#fff!important;border:1px solid rgba(255,255,255,.12)!important;border-radius:10px;padding:6px 8px;font-size:14px}'
 '.x4-tags{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 10px}.x4-tags::-webkit-scrollbar{display:none}.x4-tags button{flex:0 0 auto;border:1px solid var(--x-line);background:var(--x-card);color:var(--x-ink);border-radius:99px;padding:8px 14px;font-size:14px;font-weight:700;cursor:pointer}'
 '.x4-tags button.on{background:linear-gradient(90deg,#ffd98a,#ff8a2b);color:#1a1408;border-color:transparent}'
 '.x4-rec{display:flex;gap:12px;overflow-x:auto;padding:2px 2px 10px}.x4-rec::-webkit-scrollbar{display:none}.x4-rec div{flex:0 0 46%;cursor:pointer}'
 '.x4-rec .im{height:120px;border-radius:18px;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800;color:#fff;margin-bottom:8px}.x4-rec b{display:block;font-size:14.5px;color:var(--x-ink)}.x4-rec small{font-size:12px;color:var(--x-mute)}'
 '.x4-st{display:flex;gap:12px;overflow-x:auto;padding:4px 2px 12px}.x4-st::-webkit-scrollbar{display:none}.x4-st button{flex:0 0 66px;border:0;background:none;cursor:pointer;padding:0;color:var(--x-mute);font-size:12px}'
 '.x4-st i{display:flex;width:60px;height:60px;margin:0 auto 6px;border-radius:50%;align-items:center;justify-content:center;font-style:normal;font-size:24px;background:var(--x-card);border:2px solid var(--x-line)}'
 '.x4-st button.on i{border-color:#ff8a2b;box-shadow:0 0 0 3px rgba(255,138,43,.18)}.x4-st button.on{color:var(--x-ink);font-weight:700}'
 '.x4-fd{border-bottom:1px solid var(--x-line);padding:14px 0 16px}.x4-fd .k{display:inline-block;background:var(--x-soft);color:var(--x-mute);border-radius:99px;padding:4px 11px;font-size:12.5px;font-weight:700}'
 '.x4-fd .w{display:flex;align-items:center;gap:10px;margin:10px 0 8px}.x4-fd .w i{flex:0 0 38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:800;color:#1a1408;background:linear-gradient(140deg,#ffd98a,#ff8a2b);font-size:14px}.x4-fd .w b{display:block;font-size:14px;color:var(--x-ink)}.x4-fd .w small{font-size:12px;color:var(--x-mute)}'
 '.x4-fd h3{margin:4px 0 6px;font-size:16.5px;line-height:1.4;color:var(--x-ink)}.x4-fd p{margin:0;font-size:14.5px;line-height:1.6;color:var(--x-mute)}.x4-fd .cl{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'
 '.x4-fd .mo{border:0;background:none;color:var(--x-mute);font-size:14px;padding:8px 0 0;cursor:pointer}.x4-fd .ex{display:none;margin-top:10px}.x4-fd.open .ex{display:block}.x4-fd.open .cl{display:block}.x4-fd.open .mo{display:none}'
 '.x4-prof{display:flex;align-items:center;gap:14px;border-radius:20px;padding:16px;background:var(--x-card);border:1px solid var(--x-line);cursor:pointer;margin:4px 0 8px}'
 '.x4-prof .x4-av{margin:0;width:58px;height:58px;font-size:26px}.x4-prof b{display:block;font-size:17px;color:var(--x-ink)}.x4-prof small{font-size:13px;color:var(--x-mute)}.x4-prof em{margin-left:auto;font-style:normal;color:var(--x-mute);font-size:20px}'
 '.x4-mg{margin:18px 0 0}.x4-mg>b{display:flex;align-items:center;gap:8px;font-size:17px;color:var(--x-ink);margin:0 0 4px}.x4-mg a,.x4-mg button{display:flex;justify-content:space-between;align-items:center;width:100%;border:0;background:none;padding:13px 2px;font-size:15.5px;color:var(--x-ink);text-decoration:none;cursor:pointer;text-align:left}'
 '.x4-mg a:after,.x4-mg button:after{content:"\\203A";color:var(--x-mute);font-size:22px;line-height:1}.x4-mg+.x4-mg{border-top:1px solid var(--x-line);padding-top:14px}'
 '.x4-new{background:#dc2626;color:#fff;border-radius:6px;padding:1px 6px;font-size:11px;font-weight:800;margin-left:8px}'
 '.x4-tip{display:none;font-size:13px;color:var(--x-mute);padding:0 2px 8px}'
 'html.apmode .ap .apg button{background:#1b1f2b!important;border-color:rgba(255,255,255,.07)!important;color:#a7aebc}html.apmode .ap .apg button b{color:#f4f5f8!important}html.apmode .ap .apg button i{background:rgba(255,138,43,.12)!important;color:#ffb547!important}'
 'html.apmode .ap .apins{background:#1b1f2b!important;border:1px solid rgba(255,255,255,.07)!important}html.apmode .ap .apins b{color:#f4f5f8}'
 'html.apmode #v-pro>.apback,html.apmode #v-box>.apback,html.apmode #v-com>.apback,html.apmode #v-news>.apback,html.apmode #v-more>.apback,html.apmode #v-pro>p.small,html.apmode #v-box>p.small{display:none!important}'
 'html.apmode .ap .x4-mg a{color:var(--x-ink)!important}'
 '</style>')

_ap_v4_html = ('<button class="x4-fab" type="button" data-go="find" aria-label="이거 해 주는 AI 찾기">'
 '<svg viewBox="0 0 32 32" width="30" height="30"><path d="M14 5l2.4 6.6L23 14l-6.6 2.4L14 23l-2.4-6.6L5 14l6.6-2.4z" fill="#ffb547"/><path d="M24 3l1 2.6 2.6 1-2.6 1L24 10l-1-2.4-2.6-1 2.6-1z" fill="#ffc24d"/><path d="M8 22l.7 1.8 1.8.7-1.8.7L8 27l-.7-1.8-1.8-.7 1.8-.7z" fill="#fff"/></svg></button>')

_ap_v4_js = r"""<script>(function(){
function A(){return window.AP}function G(i){return document.getElementById(i)}
function E(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
function L(k,v){var a=A();if(a&&a.ls)return v===undefined?a.ls(k):a.ls(k,v);try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
function nm(s){var D=A().D;return D.ai[s]?D.ai[s][0].split(" (")[0]:s}
function box(){try{return JSON.parse(L("am_app_box")||"{}")}catch(e){return{}}}
function won(n){return Math.round(n).toLocaleString("ko-KR")+"원"}
function today(){var t=new Date();t.setHours(0,0,0,0);return t}
function pd(s){var p=String(s).slice(0,10).split("-").map(Number);return new Date(p[0],p[1]-1,p[2])}
function ddv(d){return Math.round((d-today())/864e5)}
function ddt(n){return n==0?"오늘":n<0?"진행 중":"D-"+n}
var WK="일월화수목금토";
function role(){var my=L("am_app_role")||"";return(A().D.roles||[]).filter(function(r){return r[0]==my})[0]}
function money(p){p=p||"";if(/^무료/.test(p)||/^0\s*원/.test(p))return[0,0];var q=p.split(" · ").slice(1).join(" · ")||p,m=q.match(/([\d,]+)\s*원\s*\/\s*월/),m2=q.match(/([\d.]+)\s*달러\s*\/\s*월/);if(m)return[+m[1].replace(/,/g,""),0];if(m2)return[0,+m2[1]];return null}
function tot(){var b=box(),k=0,d=0,n=0,paid=[];Object.keys(b).forEach(function(s){if(!b[s].u)return;n++;var m=money(b[s].p);if(m&&(m[0]||m[1])){k+=m[0];d+=m[1];paid.push(s)}});return{k:k,d:d,n:n,paid:paid,b:b}}
var FX=null;try{FX=JSON.parse(L("am_fx")||"null")}catch(e){}
function fx(cb){if(FX&&Date.now()-FX.t<6*36e5)return cb(FX);var u1="https://api.frankfurter.dev/v1/latest?base=USD&symbols=KRW",u2="https://api.frankfurter.app/latest?from=USD&to=KRW";
function go(u,next){fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){var r=j&&j.rates&&j.rates.KRW;if(!r)throw 0;FX={r:r,d:j.date,t:Date.now()};L("am_fx",JSON.stringify(FX));cb(FX)}).catch(function(){next?go(next):cb(null)})}go(u1,u2)}
var PAL=["linear-gradient(140deg,#6d5efc,#3b2fb5)","linear-gradient(140deg,#14b8a6,#0f766e)","linear-gradient(140deg,#f97316,#b45309)","linear-gradient(140deg,#ec4899,#9d174d)","linear-gradient(140deg,#0ea5e9,#1e40af)","linear-gradient(140deg,#84cc16,#3f6212)","linear-gradient(140deg,#a855f7,#6b21a8)","linear-gradient(140deg,#f43f5e,#9f1239)"];
function pal(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return PAL[Math.abs(h)%PAL.length]}
function ini(t){t=String(t).replace(/^[\s(]+/,"");return t.charAt(0)}
function spark(a){if(!a||!a.length)return"";var mx=Math.max.apply(null,a.concat([1])),w=100/(a.length-1||1);var pts=a.map(function(v,i){return(i*w).toFixed(1)+","+(26-v/mx*22).toFixed(1)}).join(" ");return'<svg viewBox="0 0 100 28" preserveAspectRatio="none"><polyline points="'+pts+'" fill="none" stroke="#ff8a2b" stroke-width="2" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>'}
function bars(a){var mx=Math.max.apply(null,a.concat([1])),w=100/a.length;return'<svg viewBox="0 0 100 28" preserveAspectRatio="none">'+a.map(function(v,i){var h=Math.max(1.5,v/mx*26);return'<rect x="'+(i*w+1).toFixed(1)+'" y="'+(28-h).toFixed(1)+'" width="'+(w-2).toFixed(1)+'" height="'+h.toFixed(1)+'" rx="1" fill="'+(i==a.length-1?"#ffb547":"rgba(255,138,43,.45)")+'"/>'}).join("")+'</svg>'}

function x4av(id){var P={
"jensen-huang":{bg:"#e2483d",sk:"#f1c9a5",h:"swept",hc:"#d9dadc",hs:"#9a9ca0",o:"leather",g:0,b:0},
"andrej-karpathy":{bg:"#3b82f6",sk:"#f3d1b5",h:"messy",hc:"#4a3426",o:"hoodie",oc:"#5b6170",g:0,b:"stubble"},
"ethan-mollick":{bg:"#10b981",sk:"#f3d1b5",h:"short",hc:"#6b4a33",o:"sweater",oc:"#2c4a7a",g:"round",b:"full",bc:"#6b4a33"},
"simon-willison":{bg:"#8b5cf6",sk:"#f3d1b5",h:"short",hc:"#7a5a3c",o:"shirt",oc:"#3f6fb5",g:"square",b:"full",bc:"#8a6a48"},
"satya-nadella":{bg:"#0ea5e9",sk:"#c98d62",h:"bald",o:"suit",oc:"#2b2f3a",g:"rimless",b:"stubble",bc:"#6d6a66"},
"andrew-ng":{bg:"#f59e0b",sk:"#f0c8a0",h:"short",hc:"#1d1b1a",o:"shirt",oc:"#4f7fd1",g:0,b:0},
"sundar-pichai":{bg:"#22c55e",sk:"#c48a5e",h:"short",hc:"#1f1a17",o:"zip",oc:"#30343e",g:"rimless",b:"stubble",bc:"#3a2f28"}}[id];
if(!P)return"";var s='<svg viewBox="0 0 100 100" width="100%" height="100%" aria-hidden="true"><defs><clipPath id="c'+id+'"><circle cx="50" cy="50" r="50"/></clipPath></defs><g clip-path="url(#c'+id+')"><rect width="100" height="100" fill="'+P.bg+'"/>';
var oc=P.o=="leather"?"#18181b":P.oc;
s+='<rect x="43" y="60" width="14" height="14" fill="'+P.sk+'"/>';
s+='<path d="M6 104 Q10 76 50 71 Q90 76 94 104Z" fill="'+oc+'"/>';
if(P.o=="leather")s+='<path d="M41 72 L50 90 L59 72 Z" fill="#2b2b30"/><path d="M38 72 L30 104 M62 72 L70 104" stroke="#3a3a42" stroke-width="2.5"/><path d="M36 73 L44 86 M64 73 L56 86" stroke="#4a4a52" stroke-width="3" stroke-linecap="round"/><path d="M26 82 Q30 80 33 86" stroke="#55555e" stroke-width="1.5" fill="none"/>';
if(P.o=="suit")s+='<path d="M42 72 L50 92 L58 72Z" fill="#f4f4f6"/><path d="M42 72 L50 84 L38 100 Z M58 72 L50 84 L62 100Z" fill="#1f222b"/>';
if(P.o=="hoodie")s+='<path d="M30 76 Q50 92 70 76" stroke="#474c58" stroke-width="5" fill="none"/><path d="M46 84 L45 96 M54 84 L55 96" stroke="#e5e7eb" stroke-width="1.5"/>';
if(P.o=="shirt")s+='<path d="M42 71 L50 82 L58 71 L55 70 L50 76 L45 70Z" fill="#ffffff" opacity=".9"/><circle cx="50" cy="88" r="1.2" fill="#fff"/><circle cx="50" cy="96" r="1.2" fill="#fff"/>';
if(P.o=="sweater")s+='<path d="M42 72 Q50 80 58 72" stroke="#f4f4f6" stroke-width="3" fill="none"/>';
if(P.o=="zip")s+='<path d="M50 74 L50 104" stroke="#9aa0ab" stroke-width="1.6"/><path d="M42 71 L50 76 L58 71" stroke="#4a4f5c" stroke-width="3" fill="none"/>';
s+='<ellipse cx="29.5" cy="46" rx="4" ry="6" fill="'+P.sk+'"/><ellipse cx="70.5" cy="46" rx="4" ry="6" fill="'+P.sk+'"/>';
s+='<ellipse cx="50" cy="44" rx="20.5" ry="24" fill="'+P.sk+'"/>';
if(P.b=="stubble")s+='<path d="M31 46 Q33 66 50 69 Q67 66 69 46 Q66 60 50 62 Q34 60 31 46Z" fill="'+(P.bc||P.hc)+'" opacity=".35"/>';
if(P.b=="full")s+='<path d="M30 44 Q31 70 50 72 Q69 70 70 44 Q67 58 58 58 Q50 54 42 58 Q33 58 30 44Z" fill="'+(P.bc||P.hc)+'"/>';
if(P.h=="swept")s+='<path d="M29 42 Q27 18 48 16 Q70 14 72 36 Q70 26 60 24 Q50 30 34 28 Q31 33 31 44Z" fill="'+P.hc+'"/><path d="M36 26 Q50 22 66 25" stroke="'+P.hs+'" stroke-width="2" fill="none"/><path d="M40 21 Q55 17 68 26" stroke="#ffffff" stroke-width="1.5" fill="none" opacity=".6"/>';
if(P.h=="short")s+='<path d="M29 42 Q28 18 50 17 Q72 18 71 42 Q69 30 62 27 Q50 31 38 27 Q31 30 29 42Z" fill="'+P.hc+'"/>';
if(P.h=="messy")s+='<path d="M28 42 Q25 22 38 17 L42 12 L46 17 L52 11 L56 17 L62 13 L64 19 Q74 24 72 42 Q69 29 60 27 Q50 32 38 28 Q31 31 28 42Z" fill="'+P.hc+'"/>';
if(P.h=="bald")s+='<path d="M30 40 Q30 22 50 20 Q70 22 70 40" stroke="#000" stroke-opacity=".06" stroke-width="3" fill="none"/><ellipse cx="44" cy="27" rx="7" ry="3" fill="#fff" opacity=".22"/>';
s+='<path d="M37 38 Q41 35.5 45 37.5 M55 37.5 Q59 35.5 63 38" stroke="'+(P.hc||"#3a2a20")+'" stroke-width="2.2" stroke-linecap="round" fill="none"/>';
s+='<ellipse cx="41.5" cy="44" rx="2.3" ry="2.6" fill="#1f1a17"/><ellipse cx="58.5" cy="44" rx="2.3" ry="2.6" fill="#1f1a17"/><circle cx="42.3" cy="43.2" r=".7" fill="#fff"/><circle cx="59.3" cy="43.2" r=".7" fill="#fff"/>';
s+='<path d="M50 46 Q48.5 52 50.5 53" stroke="#000" stroke-opacity=".25" stroke-width="1.4" fill="none" stroke-linecap="round"/>';
s+='<path d="M43 58 Q50 '+(P.b=="full"?"62":"63.5")+' 57 58" stroke="#7a3a2a" stroke-width="2" fill="'+(P.b=="full"?"none":"#fff")+'" stroke-linecap="round"/>';
s+='<ellipse cx="37" cy="53" rx="3.5" ry="2" fill="#ff7a7a" opacity=".18"/><ellipse cx="63" cy="53" rx="3.5" ry="2" fill="#ff7a7a" opacity=".18"/>';
if(P.g=="round")s+='<circle cx="41.5" cy="44" r="6.5" fill="none" stroke="#2b2b30" stroke-width="2"/><circle cx="58.5" cy="44" r="6.5" fill="none" stroke="#2b2b30" stroke-width="2"/><path d="M48 44 L52 44" stroke="#2b2b30" stroke-width="2"/>';
if(P.g=="square")s+='<rect x="34" y="38.5" width="15" height="11" rx="3" fill="none" stroke="#1f1f24" stroke-width="2.2"/><rect x="51" y="38.5" width="15" height="11" rx="3" fill="none" stroke="#1f1f24" stroke-width="2.2"/><path d="M49 43 L51 43" stroke="#1f1f24" stroke-width="2"/>';
if(P.g=="rimless")s+='<rect x="34.5" y="39.5" width="14" height="9.5" rx="4" fill="#fff" fill-opacity=".12" stroke="#cfd3da" stroke-width="1.1"/><rect x="51.5" y="39.5" width="14" height="9.5" rx="4" fill="#fff" fill-opacity=".12" stroke="#cfd3da" stroke-width="1.1"/><path d="M48.5 43 L51.5 43" stroke="#cfd3da" stroke-width="1.2"/>';
return s+'</g></svg>'}
function avh(p){var v=x4av(p[0]);return v||E(ini(p[1]))}
function lgh(s,z){var a=A().D.ai[s];if(!a||!/^https?:/.test(a[4])||/apps\.apple\.com/.test(a[4]))return"";var h=a[4].split("/")[2];z=z||20;return'<img class="x4-lg" src="https://www.google.com/s2/favicons?domain='+h+'&sz=64" width="'+z+'" height="'+z+'" alt="" loading="lazy" onload="if(this.naturalWidth<32)this.remove()" onerror="this.remove()">'}
var NM=null;function nmap(){if(NM)return NM;NM={};var D=A().D;Object.keys(D.ai).forEach(function(s){NM[D.ai[s][0].split(" (")[0]]=s});return NM}
function deco(){if(!A()||!A().D)return;var root=document.querySelector(".ap")||document.body;
[].forEach.call(root.querySelectorAll("[data-room]:not([data-lg])"),function(el){el.setAttribute("data-lg","1");var s=el.dataset.room;if(el.closest(".x4-rec")){var im=el.querySelector(".im");var l=lgh(s,56);if(im&&l){im.classList.add("x4-iml");im.insertAdjacentHTML("afterbegin",l)}return}if(el.closest(".x4-pros,.x4-feat"))return;var tg=el.querySelector(":scope>b")||el.querySelector(":scope>span")||(el.children.length==0||el.tagName=="A"?el:null);if(!tg)return;var l2=lgh(s,el.classList.contains("amcc")?22:20);if(l2)tg.insertAdjacentHTML("afterbegin",l2)});
[].forEach.call(root.querySelectorAll("[data-qa]:not([data-lg])"),function(el){el.setAttribute("data-lg","1");var l=lgh(el.dataset.qa,18);if(l)el.insertAdjacentHTML("afterbegin",l)});
[].forEach.call(root.querySelectorAll(".apc h3:not([data-lg])"),function(h){var c=h.closest(".apc"),d=c&&c.querySelector("[data-s]");if(!d)return;h.setAttribute("data-lg","1");var l=lgh(d.dataset.s,24);if(l)h.insertAdjacentHTML("afterbegin",l)});var M=nmap();[].forEach.call(root.querySelectorAll(".apd-hero .chips span:not([data-lg]),.x4-feat .c span:not([data-lg]),.amup .n:not([data-lg]),#apqr h3:not([data-lg]),.x4-jobs p span:not([data-lg])"),function(el){el.setAttribute("data-lg","1");var tx=(el.firstChild&&el.firstChild.nodeType==3?el.firstChild.nodeValue:el.textContent).trim(),s=M[tx];if(s){var l=lgh(s,el.tagName=="H3"?24:18);if(l)el.insertAdjacentHTML("afterbegin",l)}})}
var DT;function decoSoon(){clearTimeout(DT);DT=setTimeout(deco,60)}
if(window.MutationObserver)new MutationObserver(decoSoon).observe(document.documentElement,{childList:true,subtree:true});
/* ---------- 홈 ---------- */
var TK=null;
function home(){var el=G("apdash");if(!el||!A()||!A().D||G("x4hi"))return;var D=A().D,R=role(),t=new Date();
var st=D.st||null,newT=st?st.d[st.d.length-1]:0;
var top='<div class="x4-hi" id="x4hi"><b>반가워요'+(R?", "+E(R[1])+"님":"")+' 👋</b><span>'+(t.getMonth()+1)+'월 '+t.getDate()+'일 ('+WK.charAt(t.getDay())+')'+(newT?' · 오늘 새로 들어온 AI '+newT+'개':'')+'</span></div>';
if(D.news&&D.news.length)top+='<button class="x4-tick" type="button" data-go="news"><i>📢</i><span id="x4tk">'+E(D.news[0].t)+'</span></button>';
var TL=[["👑","부자들의<br>AI 포트폴리오","pro","g1 w"],["🏆","AI 순위","/stats/"],["💼","직업별 AI","job"],["📅","AI 결제<br>캘린더","box"],["⚖️","AI 비교","/compare/"],["🎟️","AI 행사","/events/"],["🎁","AI 혜택","/deals/"],["🆓","무료 AI","/free/"],["🕶️","AI 기기","dev"]];
top+='<div class="x4-tiles">'+TL.map(function(x){var c=x[3]?' class="'+x[3]+'"':"";return x[2].charAt(0)=="/"?'<a href="'+x[2]+'"'+c+'><i>'+x[0]+'</i>'+x[1]+'</a>':'<button type="button" data-go="'+x[2]+'"'+c+'><i>'+x[0]+'</i>'+x[1]+'</button>'}).join("")+'</div>';
el.insertAdjacentHTML("afterbegin",top);
var mid="";
if(D.news&&D.news.length>=3)mid+='<div class="x4-h"><b>오늘의 AI 한눈 요약</b><em>'+E(D.news[0].d)+' 기준</em></div><div class="x4-box x4-sum">'+D.news.slice(0,3).map(function(n,i){return'<div data-go="news"><i>'+(i+1)+'</i><span>'+E(n.t)+'</span></div>'}).join("")+'</div>';
if(st){var wk=st.d.slice(-7).reduce(function(a,b){return a+b},0),cum=[],c=st.n-st.d.reduce(function(a,b){return a+b},0);st.d.forEach(function(v){c+=v;cum.push(c)});
mid+='<div class="x4-h"><b>AI 지수</b><a href="/stats/">AI 통계 →</a></div><div class="x4-idx">'
+'<div><small>AI만렙 등록 AI</small><b>'+st.n.toLocaleString("ko-KR")+'개</b>'+(wk?'<em>▲ '+wk+' (7일)</em>':'<em style="color:var(--x-mute)">이번 주 그대로</em>')+spark(cum)+'</div>'
+'<div><small>최근 14일 새로 들어온 AI</small><b>+'+st.d.reduce(function(a,b){return a+b},0)+'</b><em style="color:var(--x-mute);font-weight:500">하루 단위</em>'+bars(st.d)+'</div>'
+'<div><small>무료로 시작 가능</small><b>'+st.f.toLocaleString("ko-KR")+'개</b><em style="color:var(--x-mute);font-weight:500">전체의 '+Math.round(st.f/st.n*100)+'%</em></div>'
+'<div><small>한국어 지원</small><b>'+st.k.toLocaleString("ko-KR")+'개</b><em style="color:var(--x-mute);font-weight:500">전체의 '+Math.round(st.k/st.n*100)+'%</em></div></div>'}
mid+='<div id="x4fx"></div>';
var hero=el.querySelector(".apd-hero");if(hero)hero.insertAdjacentHTML("afterend",mid);else el.insertAdjacentHTML("beforeend",mid);
fx(function(F){var w=G("x4fx");if(!w||!F)return;var T=tot();w.innerHTML='<div class="x4-h"><b>달러 환율</b><em>'+E(F.d)+' 기준</em></div><div class="x4-box x4-fx"><div><b>1달러 = '+F.r.toLocaleString("ko-KR",{maximumFractionDigits:2})+'원</b><small>유럽중앙은행 고시 환율(frankfurter) · 카드 결제 환율과 조금 달라요</small></div>'+(T.d?'<span>내 달러 구독<br>$'+(Math.round(T.d*100)/100)+' ≈ '+won(T.d*F.r)+'/월</span>':'<span style="color:var(--x-mute);font-weight:500">달러 요금 AI를<br>담으면 원화로 계산</span>')+'</div>'});
/* 주요 일정 */
var ev=[],T=tot(),NP=window.AMROOM&&AMROOM.nextPay;if(NP)T.paid.forEach(function(s){var b=T.b[s];if(!b.d)return;var np=NP(b.d,b.c);if(np)ev.push({d:np.n,n:np.dd,t:"💳 "+nm(s)+" 결제일",s:String(b.p).split(" · ")[0]+(b.c=="y"?" · 1년":" · 매달"),go:"box"})});
(D.ev||[]).forEach(function(e){var s=pd(e[0]),en=pd(e[1]),n=ddv(s);if(ddv(en)<0)return;ev.push({d:n<0?today():s,e:n<0?en:null,n:n,t:(e[3]=="kr"?"🇰🇷 ":e[3]=="launch"?"🚀 ":"🌍 ")+e[2],s:(e[0]==e[1]?"":e[0].slice(5).replace("-","/")+" ~ "+e[1].slice(5).replace("-","/")),href:"/events/"})});
ev.sort(function(a,b){return a.d-b.d});
var low="";if(ev.length)low+='<div class="x4-h"><b>주요 일정</b><a href="/events/">AI 행사 전체 →</a></div><div class="x4-box x4-cal">'+ev.slice(0,5).map(function(x){var d=x.e||x.d;return'<div '+(x.go?'data-go="'+x.go+'"':'data-href="'+x.href+'"')+'><div class="dt"><b>'+(d.getMonth()+1)+'/'+d.getDate()+'</b><small>'+(x.e?"까지":WK.charAt(d.getDay()))+'</small></div><div class="tx"><b>'+E(x.t)+'</b><small>'+E(x.s||"")+'</small></div><span class="x4-dd'+(x.n<=3?" hot":"")+'">'+ddt(x.n)+'</span></div>'}).join("")+'</div>'+(T.paid.length&&!T.paid.some(function(s){return T.b[s].d})?'<p class="small" style="margin:-4px 2px 8px;color:var(--x-mute)">유료 AI 결제일을 넣으면 여기에 함께 떠요 → <a data-go="box" style="cursor:pointer">결제일 넣기</a></p>':"");
var DL=(D.dl||[]).map(function(x){return{t:x[0],w:x[1],n:ddv(pd(x[2]))}}).filter(function(x){return x.n>=0}).sort(function(a,b){return a.n-b.n});
if(DL.length)low+='<div class="x4-h"><b>곧 끝나는 AI 혜택</b><a href="/deals/">혜택 전체 →</a></div><div class="x4-box x4-cal">'+DL.slice(0,3).map(function(x){return'<div data-href="/deals/"><div class="tx"><b>🎁 '+E(x.t)+'</b><small>'+E(x.w)+'</small></div><span class="x4-dd'+(x.n<=7?" hot":"")+'">'+ddt(x.n)+'</span></div>'}).join("")+'</div>';
if(D.pros&&D.pros.length)low+='<div class="x4-h"><b>AI 고수들</b><a data-go="pro">조합 따라하기 →</a></div><div class="x4-pros">'+D.pros.map(function(p){return'<div data-go="pro"><div class="x4-av">'+avh(p)+'</div><b>'+E(p[1])+'</b><small>'+E(String(p[2]).split(" ")[0])+'</small></div>'}).join("")+'</div>';
var secs=[].slice.call(el.querySelectorAll(".apd-sec")),pin=secs.filter(function(s){return/^AI 대가들/.test(s.textContent)})[0];
secs.forEach(function(x){if(/^오늘의 AI 뉴스/.test(x.textContent)&&document.documentElement.classList.contains("apmode")){x.style.display="none";var y=x.nextElementSibling;if(y)y.style.display="none"}});if(pin){var nx=pin.nextElementSibling;pin.style.display="none";if(nx&&nx.classList.contains("apd-row"))nx.style.display="none";pin.insertAdjacentHTML("beforebegin",low)}else el.insertAdjacentHTML("beforeend",low);
var tk=(R?R[4]:Object.keys(D.tasks)).filter(function(k){return D.tasks[k]}).slice(0,10);
if(tk.length)el.insertAdjacentHTML("beforeend",'<div class="x4-h"><b>'+(R?E(R[1])+"에게 맞는 AI 테마":"나에게 맞는 AI 테마")+'</b><a href="/tasks/">전체 →</a></div><div class="x4-pills">'+tk.map(function(k){return'<a href="/task/'+k+'/" style="background:'+pal(k)+'">'+E(D.tasks[k][1]||"")+' '+E(D.tasks[k][0])+'</a>'}).join("")+'</div>');
clearInterval(TK);if(D.news&&D.news.length>1){var ti=0;TK=setInterval(function(){var s=G("x4tk");if(!s){clearInterval(TK);return}ti=(ti+1)%Math.min(5,D.news.length);s.style.opacity=0;setTimeout(function(){s.textContent=D.news[ti].t;s.style.opacity=1},350)},4000)}}

/* ---------- 고수 조합 따라하기 ---------- */
function trk(){var v=G("v-pro");if(!v||!A().D)return;var D=A().D,old=G("x4trk");if(old)old.remove();var h2=v.querySelector("h2");if(h2)h2.style.display="none";var ap=G("appro");if(ap)ap.style.display="none";var cp=G("x4cap");if(cp)cp.remove();
var T=[];try{T=JSON.parse(L("am_trk")||"[]")}catch(e){}
var h='<div id="x4trk"><div class="x4-trk"><b>부자들의 AI 포트폴리오</b><p>누가, 어떤 AI를, 어디에 쓰는지</p></div>'
+D.pros.map(function(p){var on=T.indexOf(p[0])>=0;return'<div class="x4-pc"><div class="hd"><div class="x4-av">'+avh(p)+'</div><div class="nm"><b>'+E(p[1])+'</b><small>'+E(p[2])+'</small></div></div>'
+'<p class="ds">'+E(p[4])+'</p>'
+'<div class="ls">'+p[5].filter(function(it){return!/빠짐|안내서|출처|\d{4}년/.test(it[1])}).map(function(it){return'<div class="it" data-room="'+it[0]+'"><b>'+E(nm(it[0]))+'</b><span>'+E(it[1])+'</span></div>'}).join("")+'</div>'
+'<div class="ft"><button type="button" class="x4-fl'+(on?' on':'')+'" data-x4pk="'+E(p[0])+'">'+(on?"✓ 따라하는 중":"⭐ 이 조합 따라하기")+'</button></div></div>'}).join("")
+'</div>';
var bk=v.querySelector(".apback");(bk||h2||v.firstChild).insertAdjacentHTML("afterend",h)}
document.addEventListener("click",function(e){var k=e.target.closest("[data-x4pk]");if(!k)return;var id=k.dataset.x4pk,D=A().D,p=D.pros.filter(function(x){return x[0]==id})[0];if(!p)return;var b=box();p[5].forEach(function(it){var s=it[0];if(!D.ai[s])return;b[s]=b[s]||{};b[s].l=true;b[s].g=D.ai[s][6]});A().sbox(b);if(A().badge)A().badge();var T=[];try{T=JSON.parse(L("am_trk")||"[]")}catch(x){}if(T.indexOf(id)<0){T.push(id);L("am_trk",JSON.stringify(T))}k.classList.add("on");k.textContent="✓ 따라하는 중 · 내 AI에 담았어요"});
document.addEventListener("click",function(e){var t=e.target.closest("[data-pick]");if(t&&t.dataset.x4id){var T=[];try{T=JSON.parse(L("am_trk")||"[]")}catch(x){}if(T.indexOf(t.dataset.x4id)<0){T.push(t.dataset.x4id);L("am_trk",JSON.stringify(T))}}
var c=e.target.closest("[data-x4trk]");if(c){var b=document.querySelector('#appro [data-x4id="'+c.dataset.x4trk+'"]');if(b){b.click();b.scrollIntoView({block:"center",behavior:"smooth"})}c.textContent="✓ 따라하는 중이에요";return}
var u=e.target.closest("[data-x4use]");if(u){var bx=box(),D=A().D;u.dataset.x4use.split(",").forEach(function(s){if(!D.ai[s])return;bx[s]=bx[s]||{};bx[s].u=true;bx[s].g=D.ai[s][6]});A().sbox(bx);if(A().badge)A().badge();if(window.APS)APS();u.textContent="✓ 담았어요";u.disabled=true}
var hr=e.target.closest("[data-href]");if(hr){location.href=hr.dataset.href}});

/* ---------- 내 AI 지갑 ---------- */
function wal(){var v=G("v-box");if(!v)return;var o=G("x4wal");if(o)o.remove();var T=tot(),hide=L("am_hide")=="1",cur=L("am_cur")=="$"?"$":"₩",bud=+(L("am_budget")||0);
function draw(F){var o=G("x4wal");if(o)o.remove();var r=F&&F.r,krw=T.k+(r?T.d*r:0),usd=r?T.k/r+T.d:null,big;
if(cur=="$"&&usd!=null)big="$"+(Math.round(usd*100)/100).toLocaleString("en-US");else big=r||!T.d?won(krw):(T.k?won(T.k)+" + ":"")+"$"+T.d;
var NP=window.AMROOM&&AMROOM.nextPay,now=new Date(),mo=now.getMonth(),cnt=0,sum=0;T.paid.forEach(function(s){var b=T.b[s],m=money(b.p);if(!m)return;var amt=m[0]+(r?m[1]*r:0);if(b.c=="y"){if(!b.d||!NP)return;var np=NP(b.d,b.c);if(!np||np.n.getMonth()!=mo||np.n.getFullYear()!=now.getFullYear())return;cnt++;sum+=amt*12;return}if(b.d&&NP){var n2=NP(b.d,b.c);if(n2&&(n2.n.getMonth()!=mo||n2.n.getFullYear()!=now.getFullYear()))return}cnt++;sum+=amt});
var H=function(x){return hide?"●●●●":x},pct=bud?Math.min(100,Math.round(krw/bud*100)):0;
var h='<div class="x4-wal" id="x4wal"><div class="t"><span>내 AI 지갑 · 한 달 구독료</span><div><button type="button" data-x4w="hide" aria-label="금액 숨기기">'+(hide?"🔒":"🔓")+'</button>'+(r?'<button type="button" data-x4w="cur">'+(cur=="$"?"$":"₩")+' ⌄</button>':"")+'</div></div>'
+'<div class="v">'+H(T.n?big:"₩0")+'</div><div class="s">'+(T.n?"쓰는 AI "+T.n+"개 · 유료 "+T.paid.length+"개"+(T.d&&r?" · 달러는 "+E(F.d)+" 환율로 계산":""):"아래에서 쓰는 AI를 담으면 바로 계산돼요")+'</div>'
+(bud?'<div class="bar"><i style="width:'+pct+'%"></i></div><div class="s">월 예산 '+H(won(bud))+' 중 '+(hide?"●●":pct+"%")+(krw>bud?' · <b style="color:#fca5a5">예산 초과</b>':'')+' <a data-x4w="bud" style="cursor:pointer;margin-left:6px">바꾸기</a></div>':'<div class="row" style="border:0;margin-top:8px;padding-top:4px"><span>한 달 AI 예산을 정해 두면 넘을 때 알려 드려요</span><button type="button" data-x4w="bud" style="border:1px solid rgba(255,181,71,.4);background:none;color:#ffb547;border-radius:99px;padding:6px 11px;font-weight:800;cursor:pointer;font-size:12.5px;white-space:nowrap">예산 정하기</button></div>')
+'<div id="x4bud" style="display:none;margin-top:10px"><input id="x4budi" inputmode="numeric" placeholder="예: 50000" value="'+(bud||"")+'"> 원 <button type="button" data-x4w="save" style="border:0;background:#ffb547;color:#15110a;border-radius:10px;padding:7px 12px;font-weight:800;cursor:pointer">저장</button></div>'
+'<div class="row"><span>'+(mo+1)+'월 남은 결제 '+cnt+'건</span><b>'+H(won(sum))+'</b></div>'
+'<div class="row"><span>1년이면</span><b>'+H(won(krw*12))+'</b></div></div>';
var h2=v.querySelector("h2");if(h2)h2.insertAdjacentHTML("afterend",h);else v.insertAdjacentHTML("afterbegin",h)}
draw(FX&&Date.now()-FX.t<864e5?FX:null);if(T.d||cur=="$")fx(function(F){if(F&&G("x4wal"))draw(F)});else fx(function(){})}
document.addEventListener("click",function(e){var w=e.target.closest("[data-x4w]");if(!w)return;var k=w.dataset.x4w;
if(k=="hide"){L("am_hide",L("am_hide")=="1"?"0":"1");wal()}
if(k=="cur"){L("am_cur",L("am_cur")=="$"?"₩":"$");wal()}
if(k=="bud"){var b=G("x4bud");if(b){b.style.display="block";G("x4budi").focus()}}
if(k=="save"){var n=+(String(G("x4budi").value).replace(/[^\d]/g,""))||0;L("am_budget",String(n));wal()}});

/* ---------- 채팅방 (모임) ---------- */
var CT="all";
var TAGS=[["all","#인기"],["mine","#내 AI"],["chat","#대화"],["image","#그림"],["video","#영상"],["coding","#코딩"],["writing","#글쓰기"],["music","#음악"],["ppt","#PPT"],["translate","#번역"]];
function comx(){var v=G("v-com"),D=A().D;if(!v||!D)return;var o=G("x4com");if(o)o.remove();var R=role(),bx=box(),mine=Object.keys(bx).filter(function(s){return bx[s].u});
var rec=[];(mine.length?mine:[]).forEach(function(s){if(rec.indexOf(s)<0&&D.ai[s])rec.push(s)});if(R)R[4].forEach(function(k){(D.tt[k]||[]).slice(0,2).forEach(function(s){if(rec.indexOf(s)<0&&D.ai[s])rec.push(s)})});["chatgpt","claude","gemini","perplexity"].forEach(function(s){if(rec.indexOf(s)<0&&D.ai[s])rec.push(s)});rec=rec.slice(0,8);
var tg=TAGS.filter(function(t){return t[0]=="all"||t[0]=="mine"&&mine.length||D.tt[t[0]]});
var h='<div id="x4com"><div class="x4-h" style="margin-top:6px"><b>'+(R?E(R[1])+"님을 위한 추천 채팅방":"추천 채팅방")+'</b></div><div class="x4-rec">'+rec.map(function(s){return'<div data-room="'+s+'"><div class="im" style="background:'+pal(s)+'">'+E(ini(nm(s)))+'</div><b>'+E(nm(s))+'</b><small>'+(mine.indexOf(s)>=0?"내가 쓰는 AI":"써 본 사람한테 묻기")+'</small></div>'}).join("")+'</div>'
+'<div class="x4-h"><b>이런 채팅방은 어때요?</b></div><div class="x4-tags">'+tg.map(function(t){return'<button type="button" data-x4t="'+t[0]+'"'+(CT==t[0]?' class="on"':'')+'>'+t[1]+'</button>'}).join("")+'</div></div>';
var c=G("amcom");if(c)c.insertAdjacentHTML("beforebegin",h);
var p=v.querySelector("p.small");if(p)p.style.display="none";filt()}
function filt(){var D=A().D,bx=box(),set=CT=="all"?null:CT=="mine"?Object.keys(bx).filter(function(s){return bx[s].u}):(D.tt[CT]||[]);var c=G("amcom");if(!c)return;
[].forEach.call(c.querySelectorAll(".amcc"),function(a){a.style.display=!set||set.indexOf(a.dataset.room)>=0?"":"none"});[].forEach.call(c.querySelectorAll(".amc"),function(g){var any=[].some.call(g.querySelectorAll(".amcc"),function(a){return a.style.display!="none"});g.style.display=any?"":"none";var hh=g.previousElementSibling;if(hh&&hh.tagName=="H2")hh.style.display=any?"":"none"});
var em=G("x4ce");if(set&&![].some.call(c.querySelectorAll(".amcc"),function(a){return a.style.display!="none"})){if(!em)c.insertAdjacentHTML("afterend",'<div id="x4ce" class="x4-box" style="text-align:center"><p style="margin:0 0 10px">이 주제 채팅방은 아직 조용해요</p><button class="x4-cta" type="button" data-go="find" style="margin:0">원하는 AI 찾아서 첫 글 남기기</button></div>')}else if(em)em.remove()}
document.addEventListener("click",function(e){var t=e.target.closest("[data-x4t]");if(!t)return;CT=t.dataset.x4t;[].forEach.call(document.querySelectorAll("[data-x4t]"),function(b){b.classList.toggle("on",b==t)});filt()});

/* ---------- 소식 피드 ---------- */
var FC="all",CE={"AI 모델":"🧠","AI 비서":"🤖","업무 AI":"💼","이미지":"🎨","영상":"🎬","음성 AI":"🎙️","코딩":"💻","기기":"🕶️","AI 가전":"🏠","정부 AI":"🏛️","업계":"📈","음악":"🎵"};
function feed(){var v=G("v-news"),D=A().D;if(!v||!D||!D.news)return;var h2=v.querySelector("h2");if(h2)h2.textContent="AI 소식";var p=v.querySelector("p.small");if(p)p.style.display="none";
var cats=[];D.news.forEach(function(n){if(cats.indexOf(n.c)<0)cats.push(n.c)});var o=G("x4st");if(o)o.remove();
var st='<div class="x4-st" id="x4st"><button type="button" data-x4f="all"'+(FC=="all"?' class="on"':'')+'><i>✨</i>전체</button>'+cats.map(function(c){return'<button type="button" data-x4f="'+E(c)+'"'+(FC==c?' class="on"':'')+'><i>'+(CE[c]||"📰")+'</i>'+E(c)+'</button>'}).join("")+'</div>';
var N=G("apnews");if(!N)return;N.insertAdjacentHTML("beforebegin",st);
N.innerHTML=D.news.filter(function(n){return FC=="all"||n.c==FC}).map(function(n){return'<div class="x4-fd"><span class="k">'+E(n.c)+'</span><div class="w"><i>'+E(ini(n.s))+'</i><div><b>'+E(n.s)+'</b><small>'+E(n.d)+'</small></div></div><h3>'+E(n.t)+'</h3><p class="cl">'+E(n.b)+'</p><button type="button" class="mo" data-x4mo>더 보기</button><div class="ex"><p style="margin-bottom:10px"><b style="color:var(--x-gold)">왜 중요해요?</b> '+E(n.w)+'</p><a class="apb g" href="'+E(n.u)+'" target="_blank" rel="noopener">원문 · '+E(n.s)+' ↗</a></div></div>'}).join("")}
document.addEventListener("click",function(e){var f=e.target.closest("[data-x4f]");if(f){FC=f.dataset.x4f;feed();return}var m=e.target.closest("[data-x4mo]");if(m)m.closest(".x4-fd").classList.add("open")});

/* ---------- 더보기 ---------- */
function morex(){var M=G("apmore"),D=A().D;if(!M||!D)return;var R=role(),att={};try{att=JSON.parse(L("am_att")||"{}")}catch(e){}var bx=box(),u=Object.keys(bx).filter(function(s){return bx[s].u}).length;
var G1=[["📲","홈 화면",[["inst","홈 화면에 앱 추가하기",1]]],["🎁","혜택",[["/deals/","AI 혜택 모아보기"],["/free/","무료 AI 모음"],["/compare/","AI 요금 · 기능 비교"]]],["☀️","데일리",[["/newsletter/","뉴스레터 「이번 주 AI 소식」"],["news","AI 소식"],["set","소식 · 결제 알림 설정"],["/events/","AI 행사 캘린더"],["box","내 결제 캘린더"]]],["🎓","배우기",[["/how/","AI 활용법"],["/prompts/","프롬프트 모음"],["job","직업별 AI 추천"]]],["🧪","실험실",[["/find/","나에게 맞는 AI 찾기"],["pop","많이 쓰는 AI 순위"],["dev","AI 기기"]]],["⭐","서비스",[["/submit/","AI 서비스 등록 신청"],["onb","내 직업 바꾸기"],["mailto:rnrwndgur124@naver.com","고객센터 · 문의"]]]];
var h='<div class="x4-prof" data-go="onb"><div class="x4-av">'+(R?E(R[2]):"🙂")+'</div><div><b>'+(R?E(R[1])+" 회원":"AI만렙 회원")+'</b><small>쓰는 AI '+u+'개 · 🔥 '+(att.streak||1)+'일 연속 출석</small></div><em>›</em></div>'
+G1.map(function(g){return'<div class="x4-mg"><b><span>'+g[0]+'</span>'+g[1]+'</b>'+g[2].map(function(x){var nw=x[2]?'<span class="x4-new">NEW</span>':"";var lab='<span>'+x[1]+nw+'</span>';if(x[0]=="inst")return'<button type="button" data-x4inst>'+lab+'</button><div class="x4-tip" id="x4tip">안드로이드 크롬: 오른쪽 위 ⋮ → 「홈 화면에 추가」 · 아이폰 사파리: 아래 공유 버튼 → 「홈 화면에 추가」</div>';return/^(\/|mailto:)/.test(x[0])?'<a href="'+x[0]+'">'+lab+'</a>':'<button type="button" data-go="'+x[0]+'">'+lab+'</button>'}).join("")+'</div>'}).join("")
+'<p class="small" style="margin-top:18px"><a href="/privacy/">개인정보처리방침</a> · <a href="/terms/">이용약관</a> · <a href="/community/#rules">채팅방 이용 규칙</a></p>';
M.innerHTML=h;var h2=G("v-more")&&G("v-more").querySelector("h2");if(h2)h2.style.display="none"}
document.addEventListener("click",function(e){var t=e.target.closest("[data-x4inst]");if(!t)return;var b=G("apinb");if(b&&b.style.display!="none"&&getComputedStyle(b).display!="none"){b.click();return}var tp=G("x4tip");if(tp)tp.style.display=tp.style.display=="block"?"none":"block"});

/* ---------- 직업별 AI: 추천 AI만, 직업 누르면 바로 결과 ---------- */
function x4jobfix(){var R=G("aprr");if(!R||!R.children.length||R.querySelector("#x4jb"))return;
[].forEach.call(R.querySelectorAll(".apc"),function(c){if(/바로 쓰는 요청문|맞는 이유/.test(c.textContent))c.remove()});
[].forEach.call(R.querySelectorAll("h3"),function(h){if(/고른 이유/.test(h.textContent))h.remove()});
[].forEach.call(R.querySelectorAll("p"),function(p){if(p.querySelector('a[href^="/for/"]'))p.remove()});
R.insertAdjacentHTML("afterbegin",'<button type="button" id="x4jb" class="x4-fl" style="margin:4px 0 12px">← 다른 직업 고르기</button>');
var c=G("aprc"),q=G("apr");if(c)c.style.display="none";if(q&&q.parentNode)q.parentNode.style.display="none";var v=G("v-job");if(v)v.scrollIntoView({block:"start"});window.scrollTo(0,0)}
document.addEventListener("click",function(e){if(!e.target.closest("#x4jb"))return;var R=G("aprr"),c=G("aprc"),q=G("apr");if(R)R.innerHTML="";if(c)c.style.display="";if(q&&q.parentNode)q.parentNode.style.display="";window.scrollTo(0,0)});
(function w(){var R=G("aprr");if(!R){setTimeout(w,300);return}if(window.MutationObserver)new MutationObserver(function(){x4jobfix()}).observe(R,{childList:true});x4jobfix()})();
/* ---------- 내 AI = 쉬운 결제 캘린더 ---------- */
var CY,CMo,CSel=null;
function cItems(){var b=box(),NP=window.AMROOM&&AMROOM.nextPay,out=[];Object.keys(b).forEach(function(s){if(!b[s].u)return;var m=money(b[s].p),np=b[s].d&&NP?NP(b[s].d,b[s].c):null;out.push({s:s,p:b[s].p||"",pn:String(b[s].p||"").split(" · ")[0],m:m,d:b[s].d||"",c:b[s].c||"m",np:np})});return out}
function amt(m){if(!m)return"";if(m[0])return won(m[0]);if(m[1]){var r=FX&&FX.r;return m[1]+"달러"+(r?" (약 "+won(m[1]*r)+")":"")}return"무료"}
function payOn(it,y,mo){if(!it.d||!it.m||!(it.m[0]||it.m[1]))return 0;var p=it.d.split("-").map(Number),last=new Date(y,mo+1,0).getDate(),day=Math.min(p[2],last);if(it.c=="y"&&p[1]-1!=mo)return 0;var st=new Date(p[0],p[1]-1,p[2]);if(new Date(y,mo,day)<st)return 0;return day}
function x4cal(){var v=G("v-box");if(!v||!A().D)return;var o=G("x4cal");if(o)o.remove();var t=new Date();if(CY==null){CY=t.getFullYear();CMo=t.getMonth()}
var I=cItems(),r=FX&&FX.r,k=0,dl=0;I.forEach(function(it){if(it.m){k+=it.m[0];dl+=it.m[1]}});var tot=dl&&r?won(k+dl*r):dl?(k?won(k)+" + ":"")+dl+"달러":won(k);
var up=I.filter(function(it){return it.np&&it.m&&(it.m[0]||it.m[1])}).sort(function(a,b){return a.np.n-b.np.n});
var h='<div id="x4cal"><div class="c-top"><span>이번 달 AI 요금</span><b>'+tot+'</b>'+(up.length?'<em>다음 결제 · '+(up[0].np.dd==0?"오늘":up[0].np.dd==1?"내일":up[0].np.f)+' '+E(nm(up[0].s))+' '+amt(up[0].m)+'</em>':'<em>아래에서 쓰는 AI를 추가하세요</em>')+'</div>';
var first=new Date(CY,CMo,1).getDay(),days=new Date(CY,CMo+1,0).getDate(),marks={};I.forEach(function(it){var dd=payOn(it,CY,CMo);if(dd)(marks[dd]=marks[dd]||[]).push(it)});
h+='<div class="c-box"><div class="c-mh"><button type="button" data-cm="-1" aria-label="지난달">‹</button><b>'+CY+'년 '+(CMo+1)+'월</b><button type="button" data-cm="1" aria-label="다음 달">›</button></div><div class="c-g">'+"일월화수목금토".split("").map(function(w,i){return'<i class="'+(i==0?"su":i==6?"sa":"")+'">'+w+'</i>'}).join("");
for(var i=0;i<first;i++)h+='<span></span>';
for(var d=1;d<=days;d++){var isT=CY==t.getFullYear()&&CMo==t.getMonth()&&d==t.getDate(),mk=marks[d];h+='<button type="button" class="c-d'+(isT?" td":"")+(mk?" pay":"")+(CSel==d?" sel":"")+'" data-cd="'+d+'">'+d+(mk?'<u>'+mk.slice(0,2).map(function(it){return lgh(it.s,14)||'<em></em>'}).join("")+'</u>':"")+'</button>'}
h+='</div></div>';
var list=CSel&&marks[CSel]?marks[CSel]:null;
if(list)h+='<div class="c-h">'+(CMo+1)+'월 '+CSel+'일 결제</div>'+list.map(row).join("");
else h+='<div class="c-h">결제 예정</div>'+(up.length?up.map(row).join(""):'<p class="c-empty">아직 없어요. 쓰는 AI를 추가하면 결제일이 달력에 표시돼요.</p>');
var free=I.filter(function(it){return!(it.m&&(it.m[0]||it.m[1]))||!it.d});if(free.length)h+='<div class="c-h">결제일 안 넣은 AI · 무료</div>'+free.map(row).join("");
h+='<button type="button" class="x4-cta" data-cadd>+ 쓰는 AI 추가하기</button></div>';
var h2=v.querySelector("h2");if(h2){h2.textContent="AI 결제 캘린더"}(h2||v.firstChild).insertAdjacentHTML("afterend",h)}
function row(it){var dd=it.np?it.np.dd:null;return'<div class="c-rw"><button type="button" class="c-r" data-ced="'+it.s+'"><span class="n">'+lgh(it.s,22)+E(nm(it.s))+'<small>'+E(it.pn||"요금제 안 고름")+(it.d?" · "+(it.c=="y"?"매년":"매달")+" "+Number(it.d.slice(8))+"일":"")+'</small></span><span class="a">'+(amt(it.m)||"-")+(it.np&&it.m&&(it.m[0]||it.m[1])?'<small class="'+(dd<=3?"hot":"")+'">'+(dd==0?"오늘":dd==1?"내일":"D-"+dd)+'</small>':"")+'</span></button><button type="button" class="c-x" data-cx2="'+it.s+'">삭제</button></div>'}
var IDX=0;function loadIdx(cb){if(IDX==2){cb&&cb();return}if(IDX==1){setTimeout(function(){loadIdx(cb)},150);return}IDX=1;fetch("/assets/ai-index.json").then(function(r){return r.json()}).then(function(X){var D=A().D;Object.keys(X).forEach(function(k){if(!D.ai[k]){var v=X[k];D.ai[k]=[v[0],v[3]=="Y"?"무료로 시작":v[3]=="L"?"무료 맛보기":"유료",v[4]=="Y"?"한국어 잘 됨":"","","",v[2],""]}});NM=null;IDX=2;cb&&cb()}).catch(function(){IDX=2;cb&&cb()})}
function sheet(s){var o=G("x4sh");if(o)o.remove();var D=A().D,b=box(),cur=s&&b[s]||{},pl=s?((D.pl&&D.pl[s])||[]):[];var h='<div id="x4sh"><div class="sh"><div class="sh-t"><b>'+(s?E(nm(s)):"쓰는 AI 추가")+'</b><button type="button" data-cx aria-label="닫기">✕</button></div>';
if(!s){var QA=["chatgpt","gemini","claude","perplexity","wrtn","copilot","grok","midjourney","capcut","canva","cursor","notebooklm"].filter(function(x){return D.ai[x]});h+='<p class="sh-l">① 어떤 AI예요? <small style="color:#a7aebc;font-weight:500">AI <span id="x4sc">'+Object.keys(D.ai).length.toLocaleString("ko-KR")+'</span>개에서 찾기</small></p><input id="x4sq" placeholder="AI 이름 검색 (예: 챗GPT)" autocomplete="off"><div class="sh-c" id="x4sr">'+QA.map(function(x){return'<button type="button" data-cpick="'+x+'">'+lgh(x,18)+E(nm(x))+'</button>'}).join("")+'</div>'}
else{h+='<p class="sh-l">① 요금제</p><div class="sh-c">'+pl.map(function(x){var val=x[0]+" · "+x[1];return'<button type="button" data-cpl="'+E(val)+'" class="'+(cur.p==val?"on":"")+'">'+E(x[0])+' <small>'+E(x[1])+'</small></button>'}).join("")+(pl.length?"":'<button type="button" data-cpl="무료 · 0원" class="'+(/^무료/.test(cur.p||"")?"on":"")+'">무료</button><button type="button" data-cpl="__own" class="'+(/^내가 넣은/.test(cur.p||"")?"on":"")+'">돈 내고 써요</button>')+'</div>'+(pl.length?"":'<div id="x4own" style="display:'+(/^내가 넣은/.test(cur.p||"")?"block":"none")+'"><p class="sh-l">한 번 낼 때 얼마예요?</p><div style="display:flex;gap:8px"><input id="x4oa" inputmode="decimal" placeholder="예: 15000" value="'+E(((cur.p||"").match(/· ([\d.,]+)/)||[])[1]||"")+'" style="flex:1;margin:0"><div class="sh-c" style="flex:0 0 auto"><button type="button" data-cu="원" class="'+(/달러/.test(cur.p||"")?"":"on")+'">원</button><button type="button" data-cu="달러" class="'+(/달러/.test(cur.p||"")?"on":"")+'">달러</button></div></div></div>')
+'<p class="sh-l">② 결제한 날 (아무 달이나)</p><input type="date" id="x4sd" value="'+E(cur.d||"")+'">'
+'<p class="sh-l">③ 얼마마다?</p><div class="sh-c"><button type="button" data-ccy="m" class="'+(cur.c!="y"?"on":"")+'">매달</button><button type="button" data-ccy="y" class="'+(cur.c=="y"?"on":"")+'">매년</button></div>'
+'<button type="button" class="x4-cta" data-csave="'+s+'">저장</button>'+(cur.u?'<button type="button" class="sh-del" data-cdel="'+s+'">이 AI 빼기</button>':"")}
h+='</div></div>';document.body.insertAdjacentHTML("beforeend",h);if(!s)loadIdx(function(){var c=G("x4sc");if(c)c.textContent=Object.keys(A().D.ai).length.toLocaleString("ko-KR")});var q=G("x4sq");if(q)q.oninput=function(){var v=q.value.trim().toLowerCase(),M=nmap(),L=v?Object.keys(M).filter(function(n){return n.toLowerCase().indexOf(v)>=0}).slice(0,12):[];G("x4sr").innerHTML=L.map(function(n){var x=M[n];return'<button type="button" data-cpick="'+x+'">'+lgh(x,18)+E(n)+'</button>'}).join("")||'<p class="c-empty">없어요. 다른 이름으로 찾아보세요.</p>'}}
document.addEventListener("click",function(e){var t;
if(t=e.target.closest("[data-cm]")){CMo+=+t.dataset.cm;if(CMo<0){CMo=11;CY--}if(CMo>11){CMo=0;CY++}CSel=null;x4cal();return}
if(t=e.target.closest("[data-cd]")){var d=+t.dataset.cd;CSel=CSel==d?null:d;x4cal();return}
if(e.target.closest("[data-cadd]")){sheet(null);return}
if(t=e.target.closest("[data-cx2]")){if(!t.classList.contains("ok")){t.classList.add("ok");t.textContent="정말 삭제";setTimeout(function(){if(t.isConnected){t.classList.remove("ok");t.textContent="삭제"}},3000);return}var sx=t.dataset.cx2,bx=box();if(bx[sx]){delete bx[sx].u;if(!bx[sx].l)delete bx[sx]}A().sbox(bx);if(A().badge)A().badge();if(window.APS)APS();x4cal();return}if(t=e.target.closest("[data-ced]")){sheet(t.dataset.ced);return}
if(e.target.closest("[data-cx]")||e.target.id=="x4sh"){var o=G("x4sh");if(o)o.remove();return}
if(t=e.target.closest("[data-cpick]")){var s=t.dataset.cpick,b=box();b[s]=b[s]||{};b[s].u=true;if(A().D.ai[s])b[s].g=A().D.ai[s][6];A().sbox(b);if(A().badge)A().badge();if(window.APS)APS();sheet(s);x4cal();return}
if(t=e.target.closest("[data-cpl]")){[].forEach.call(t.parentNode.children,function(x){x.classList.toggle("on",x==t)});var ow=G("x4own");if(ow)ow.style.display=t.dataset.cpl=="__own"?"block":"none";return}if(t=e.target.closest("[data-cu]")){[].forEach.call(t.parentNode.children,function(x){x.classList.toggle("on",x==t)});return}
if(t=e.target.closest("[data-ccy]")){[].forEach.call(t.parentNode.children,function(x){x.classList.toggle("on",x==t)});return}
if(t=e.target.closest("[data-csave]")){var s2=t.dataset.csave,b2=box(),sh=G("x4sh"),pl=sh.querySelector("[data-cpl].on"),cy=sh.querySelector("[data-ccy].on"),dv=G("x4sd").value;b2[s2]=b2[s2]||{};b2[s2].u=true;if(pl){if(pl.dataset.cpl=="__own"){var av=parseFloat(String((G("x4oa")||{}).value||"").replace(/,/g,"")),un=(sh.querySelector("[data-cu].on")||{dataset:{cu:"원"}}).dataset.cu,yr=cy&&cy.dataset.ccy=="y";if(av>0){var mv=yr?av/12:av;b2[s2].p="내가 넣은 금액"+(yr?"(1년 "+(un=="원"?Math.round(av).toLocaleString("ko-KR")+"원":av+"달러")+")":"")+" · "+(un=="원"?Math.round(mv).toLocaleString("ko-KR")+"원/월":(Math.round(mv*100)/100)+"달러/월")}}else b2[s2].p=pl.dataset.cpl}if(dv)b2[s2].d=dv;b2[s2].c=cy?cy.dataset.ccy:"m";A().sbox(b2);if(window.APS)APS();sh.remove();x4cal();return}
if(t=e.target.closest("[data-cdel]")){var s3=t.dataset.cdel,b3=box();if(b3[s3]){delete b3[s3].u;if(!b3[s3].l)delete b3[s3]}A().sbox(b3);if(A().badge)A().badge();G("x4sh").remove();x4cal();return}});
/* ---------- 직업별 AI: 검색하면 바로 목록, 누르면 큰 글씨 AI 5개 ---------- */
var JSel=null;
function x4job(){var v=G("v-job"),D=A().D;if(!v||!D)return;var o=G("x4job");if(o)o.remove();var h2=v.querySelector("h2");
var my=L("am_app_role");if(JSel==null&&my)JSel=my;var R=D.roles.filter(function(r){return r[0]==JSel})[0];var h='<div id="x4job">';
if(R){h+='<button type="button" class="x4-fl" data-jb style="margin:2px 0 14px">← 다른 직업 고르기</button><div class="j-hd"><span>'+E(R[2])+'</span><b>'+E(R[1])+'에게 필요한<br>AI '+R[7].length+'개</b></div>'
+R[7].map(function(s,i){var a=D.ai[s];if(!a)return"";return'<div class="j-ai" style="animation-delay:'+(i*90)+'ms"><div class="j-n"><i>'+(i+1)+'</i>'+(lgh(s,30)||'<em class="j-ini">'+E(ini(a[0]))+'</em>')+'<b>'+E(a[0].split(" (")[0])+'</b></div><p>'+E(a[5])+'</p><div class="j-f"><span>'+E(a[1])+(a[2]?' · '+E(a[2]):'')+(a[3]?' · '+E(a[3])+'부터':'')+'</span><a class="j-go" href="/go/'+s+'/" target="_blank" rel="nofollow noopener">써 보기</a></div></div>'}).join("")}
else{h+='<input id="x4jq" class="j-q" placeholder="내 직업 검색 (예: 선생님, 사장님)" autocomplete="off"><div id="x4jl" class="j-l">'+jlist("")+'</div>'}
h+='</div>';if(h2)h2.insertAdjacentHTML("afterend",h);var q=G("x4jq");if(q)q.oninput=function(){G("x4jl").innerHTML=jlist(q.value)}}
function jlist(q){var D=A().D;q=String(q||"").trim();var L2=D.roles.filter(function(r){return!q||r[1].indexOf(q)>=0||r[3].indexOf(q)>=0});if(!L2.length)return'<p class="c-empty">찾는 직업이 없어요. 「직장인」이나 「자영업자」처럼 넓게 찾아보세요.</p>';return L2.map(function(r,i){return'<button type="button" class="j-r" data-jr="'+r[0]+'" style="animation-delay:'+Math.min(i,12)*40+'ms"><span>'+E(r[2])+'</span>'+E(r[1])+'<em>›</em></button>'}).join("")}
document.addEventListener("click",function(e){var t;if(t=e.target.closest("[data-jr]")){JSel=t.dataset.jr;L("am_app_role",JSel);x4job();window.scrollTo(0,0);return}if(e.target.closest("[data-jb]")){JSel="";x4job();window.scrollTo(0,0)}});
/* ---------- AI 기기: 그림 · 이름 · 가격, 종류별 ---------- */
var DVC="전체";
function dvImg(k,c){var bg='<rect width="160" height="120" rx="16" fill="#eef1f6"/>',g="";
if(c.indexOf("안경")>=0||c.indexOf("AR")>=0){var ar=c.indexOf("AR")>=0,f=ar?"#111":"#2a2a30";g='<g fill="none" stroke="'+f+'" stroke-width="7" stroke-linejoin="round"><rect x="26" y="44" width="46" height="34" rx="13"/><rect x="88" y="44" width="46" height="34" rx="13"/><path d="M72 56q8-8 16 0M26 52l-14-6M134 52l14-6"/></g><circle cx="38" cy="50" r="2.5" fill="#ff8a2b"/>'+(ar?'<rect x="30" y="48" width="38" height="26" rx="10" fill="#2f3a55" opacity=".85"/><rect x="92" y="48" width="38" height="26" rx="10" fill="#2f3a55" opacity=".85"/>':"")}
else if(c.indexOf("시계")>=0){var sq=k=="apple-watch-12";g='<rect x="66" y="10" width="28" height="100" rx="10" fill="'+(sq?"#c9cdd6":"#2b2f3a")+'"/>'+(sq?'<rect x="50" y="30" width="60" height="62" rx="16" fill="#111"/><rect x="56" y="36" width="48" height="50" rx="11" fill="#1d2a44"/><text x="80" y="66" font-size="15" text-anchor="middle" fill="#9fd1ff" font-family="sans-serif" font-weight="700">10:09</text>':'<circle cx="80" cy="61" r="31" fill="#1a1a1f"/><circle cx="80" cy="61" r="25" fill="#203050"/><text x="80" y="66" font-size="14" text-anchor="middle" fill="#9fd1ff" font-family="sans-serif" font-weight="700">10:09</text>')}
else if(c.indexOf("반지")>=0){var gold=k=="oura-ring-5";g='<ellipse cx="80" cy="62" rx="40" ry="40" fill="none" stroke="'+(gold?"#b9a06a":"#3a3d45")+'" stroke-width="14"/><ellipse cx="80" cy="62" rx="40" ry="40" fill="none" stroke="#8d929c" stroke-width="3" stroke-dasharray="40 220"/>'}
else if(c.indexOf("이어폰")>=0||c.indexOf("번역기")>=0){var w=k=="airpods-pro-3"||k=="timekettle-w4-pro";var col=w?"#fafafa":"#2b2f3a";g='<g fill="'+col+'" stroke="#c9ccd3" stroke-width="2"><path d="M50 34a16 16 0 1 1 6 30v26a6 6 0 0 1-12 0V60a16 16 0 0 1 6-26z"/><path d="M110 34a16 16 0 1 0-6 30v26a6 6 0 0 0 12 0V60a16 16 0 0 0-6-26z"/></g>'}
else if(c.indexOf("녹음기")>=0){g=k.indexOf("pin")>=0?'<circle cx="80" cy="60" r="30" fill="#2b2f3a"/><circle cx="80" cy="60" r="10" fill="#ff8a2b"/><rect x="74" y="20" width="12" height="12" rx="3" fill="#8d929c"/>':'<rect x="46" y="16" width="68" height="90" rx="10" fill="#2b2f3a"/><rect x="54" y="26" width="52" height="40" rx="5" fill="#3a3f4c"/><circle cx="80" cy="84" r="9" fill="#ff8a2b"/>'}
else{g='<rect x="22" y="38" width="116" height="48" rx="22" fill="#1d1f26"/><rect x="34" y="46" width="92" height="30" rx="14" fill="#2f3a55"/><path d="M22 62h-12M138 62h12" stroke="#1d1f26" stroke-width="8" stroke-linecap="round"/>'}
return'<svg viewBox="0 0 160 120" width="100%" height="100%" aria-hidden="true">'+bg+g+'</svg>'}
function x4dev(){var v=G("v-dev"),D=A().D;if(!v||!D||!D.dev)return;var o=G("x4dev");if(o)o.remove();var cats=["전체"];D.dev.forEach(function(d){if(cats.indexOf(d[1])<0)cats.push(d[1])});
var OR=["AI 안경","AR 글래스","XR 헤드셋","AI 반지","AI 녹음기","AI 번역기","AI 기능 시계","AI 기능 이어폰"],oi=function(c){var i=OR.indexOf(c);return i<0?50:i};cats=["전체"].concat(cats.slice(1).sort(function(a,b){return oi(a)-oi(b)}));var L=D.dev.filter(function(d){return DVC=="전체"||d[1]==DVC}).slice().sort(function(a,b){return oi(a[1])-oi(b[1])});
var h='<div id="x4dev"><div class="x4-tags">'+cats.map(function(c){return'<button type="button" data-dvc="'+E(c)+'"'+(c==DVC?' class="on"':'')+'>'+E(c)+'</button>'}).join("")+'</div><div class="dv-g">'
+L.map(function(d){var pr=String(d[7]||"").split(" (")[0];return'<button type="button" class="dv" data-dv="'+d[0]+'"><div class="im">'+dvImg(d[0],d[1])+'</div><b>'+E(d[2])+'</b><em>'+(pr?E(pr):"가격은 공식몰 확인")+'</em><div class="dx"><p>'+E(d[5])+'</p><p class="k">'+E(d[6])+'</p>'+(d[8]?'<p>'+E(d[8])+'</p>':'')+'</div><a class="dv-cp" href="https://www.coupang.com/np/search?q='+encodeURIComponent(String(d[2]).split(" (")[0].split(" · ")[0])+'" target="_blank" rel="nofollow noopener">🛒 쿠팡에서 보기</a></button>'}).join("")+'</div><p class="small" style="color:var(--x-mute);margin-top:10px">그림은 기기 종류를 보여 주는 그림이에요. 가격은 제조사 발표 기준이에요.</p></div>';
var h2=v.querySelector("h2");if(h2)h2.insertAdjacentHTML("afterend",h)}
document.addEventListener("click",function(e){var t;if(t=e.target.closest("[data-dvc]")){DVC=t.dataset.dvc;x4dev();return}if(t=e.target.closest("[data-dv]")){t.classList.toggle("open")}});
/* ---------- 탭바 ---------- */
var TABS=[["home","홈",'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" fill="currentColor" stroke="none"/>'],["pro","따라하기",'<path d="M12 3l2.6 5.6 6 .8-4.4 4.2 1.1 6-5.3-2.9-5.3 2.9 1.1-6L3.4 9.4l6-.8z" fill="currentColor" stroke="none"/>'],["box","내 AI",'<path d="M12 3a9 9 0 1 0 9 9h-9z" fill="currentColor" stroke="none"/><path d="M14 2.2V10h7.8A8 8 0 0 0 14 2.2z" fill="currentColor" stroke="none"/>'],["com","채팅",'<path d="M4 5h11a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z" fill="currentColor" stroke="none"/><path d="M19 9h1a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2v2l-3-2h-5a2 2 0 0 1-2-2" fill="none"/>'],["news","소식",'<rect x="4" y="3" width="16" height="18" rx="3" fill="currentColor" stroke="none"/><path d="M8 9h8M8 13h8M8 17h5" stroke="#1b1f2b"/>'],["more","더보기",'<path d="M4 7h16M4 12h16M4 17h16"/>']];
function tabx(){var n=document.querySelector(".aptab");if(!n||n.dataset.x4)return;n.dataset.x4="1";n.innerHTML=TABS.map(function(t){return'<button type="button" data-tab="'+t[0]+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'+t[2]+'</svg>'+t[1]+'</button>'}).join("")}
function hi(v){var m={home:"home",find:"home",pro:"pro",box:"box",com:"com",ai:"com",news:"news"}[v]||"more";[].forEach.call(document.querySelectorAll(".aptab button"),function(b){b.classList.toggle("on",b.dataset.tab==m)})}

try{if(document.documentElement.classList.contains("apmode"))sessionStorage.setItem("am_app","1")}catch(e){}
var old=window.APV;window.APV=function(v){if(old)old(v);hi(v);if(v=="home")setTimeout(home,0);if(v=="pro")trk();if(v=="box"){wal();x4cal();var bb=box();if(Object.keys(bb).some(function(k){return!A().D.ai[k]}))loadIdx(x4cal)}if(v=="com")comx();if(v=="news")feed();if(v=="more")morex();if(v=="job")x4job();if(v=="dev")x4dev()};
var iv=setInterval(function(){if(!A()||!A().D)return;clearInterval(iv);tabx();var on=document.querySelector(".apv.on"),v=on?on.id.slice(2):"home";hi(v);home();if(v=="pro")trk();if(v=="box"){wal();x4cal();var bb=box();if(Object.keys(bb).some(function(k){return!A().D.ai[k]}))loadIdx(x4cal)}if(v=="com")comx();if(v=="news")feed();if(v=="more")morex();
var d=G("apdash");if(d&&window.MutationObserver)new MutationObserver(function(){if(!G("x4hi"))home()}).observe(d,{childList:true});
var c=G("amcom");if(c&&window.MutationObserver)new MutationObserver(function(){if(CT!="all")filt()}).observe(c,{childList:true})},150);
})();</script>"""

_ap_v4 = _ap_v4_css + _ap_v4_html + _ap_v4_js
