/* 게임 내려받기: 파일을 모두 이 기기에 저장하고, 바뀐 것만 다시 받는다. 설치 단추는 브라우저가 허락할 때만 뜬다 */
(() => { const $ = i => document.getElementById(i), b = $('dl'), bar = $('dlb'), msg = $('dlm'), ins = $('ins'), C = 'kkoma-play', K = 'kkoma_files'; let ev = null, on = 0; const MB = n => (n / 1048576).toFixed(0);
  const app = matchMedia('(display-mode: fullscreen),(display-mode: standalone)').matches;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); ev = e; ins.hidden = false; });
  addEventListener('appinstalled', () => { ins.hidden = true; msg.textContent = '설치했습니다. 홈 화면이나 바탕화면의 「꼬마 검객」을 누르면 됩니다.'; });
  ins.onclick = async () => { if (!ev) return; ev.prompt(); await ev.userChoice; ev = null; ins.hidden = true; };
  const old = () => { try { return JSON.parse(localStorage.getItem(K)) || {}; } catch (e) { return {}; } };
  if (!('serviceWorker' in navigator) || !window.caches) { b.disabled = true; msg.textContent = '이 브라우저는 내려받기를 지원하지 않습니다. 「바로 하기」는 됩니다.'; return; }
  const list = fetch('/play/files.json', { cache: 'no-cache' }).then(r => r.json()); list.then(j => { const o = old(); b.textContent = o.v === j.v ? '다 받았습니다' : (o.v ? '새 판 받기' : `게임 내려받기 (${MB(j.size)}MB)`); if (o.v === j.v) b.disabled = true; }).catch(() => {});
  b.onclick = async () => { if (on) return; on = 1; b.disabled = true; bar.parentNode.hidden = false;
    try { await navigator.serviceWorker.register('/play/sw.js', { scope: '/play/' }); try { navigator.storage && navigator.storage.persist && await navigator.storage.persist(); } catch (e) {}
      const j = await list, o = old().f || {}, c = await caches.open(C), have = new Set((await c.keys()).map(r => new URL(r.url).pathname)), Q = []; let done = 0, bad = 0;
      for (const [k, n, h] of j.files) { if (o[k] === h && have.has('/play/' + k)) done += n; else Q.push([k, n]); }
      const show = () => { const p = Math.min(100, done / j.size * 100); bar.style.width = p + '%'; msg.textContent = `${MB(done)} / ${MB(j.size)}MB 받는 중 (${p.toFixed(0)}%)`; }; show();
      const go = async () => { for (let x; x = Q.shift();) { const u = '/play/' + x[0]; let ok = 0; for (let i = 0; i < 3 && !ok; i++) try { const r = await fetch(u, { cache: 'no-cache' }); if (r.status === 200) { await c.put(location.origin + u, r); ok = 1; } } catch (e) { if (e && e.name === 'QuotaExceededError') throw e; await new Promise(z => setTimeout(z, 800)); } if (!ok) bad++; done += x[1]; show(); } };
      await Promise.all([go(), go(), go(), go(), go(), go()]);
      if (bad) { msg.textContent = `파일 ${bad}개를 받지 못했습니다. 다시 눌러 주세요.`; b.disabled = false; b.textContent = '이어서 받기'; on = 0; return; }
      for (const r of await c.keys()) if (!j.files.some(f => '/play/' + f[0] === new URL(r.url).pathname)) await c.delete(r);
      localStorage.setItem(K, JSON.stringify({ v: j.v, f: Object.fromEntries(j.files.map(f => [f[0], f[2]])) })); b.textContent = '다 받았습니다'; msg.textContent = '다 받았습니다. 이제 인터넷이 끊겨도 할 수 있습니다.' + (ev ? ' 「앱으로 설치」를 누르면 바로 가기가 생깁니다.' : '');
    } catch (e) { msg.textContent = e && e.name === 'QuotaExceededError' ? '저장 공간이 모자랍니다. 「바로 하기」로 즐겨 주세요.' : '받다가 끊겼습니다. 다시 눌러 주세요.'; b.disabled = false; on = 0; } }; })();
