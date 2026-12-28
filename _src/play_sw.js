/* 웹판 저장: 코드는 인터넷 먼저(없으면 저장본), 그림·소리는 저장본 먼저. 저장본은 내려받기 단추나 게임을 하면서 쌓인다 */
const C = 'kkoma-play';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
const cut = async (req, res) => { // 소리·영상의 일부만 달라는 요청
  const m = /bytes=(\d+)-(\d*)/.exec(req.headers.get('range') || ''); if (!m) return res;
  const b = await res.arrayBuffer(), a = +m[1], z = m[2] ? Math.min(+m[2], b.byteLength - 1) : b.byteLength - 1;
  return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': res.headers.get('Content-Type') || 'application/octet-stream', 'Content-Range': `bytes ${a}-${z}/${b.byteLength}`, 'Content-Length': String(z - a + 1), 'Accept-Ranges': 'bytes' } }); };
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url); if (q.method !== 'GET' || u.origin !== location.origin || !u.pathname.startsWith('/play/') || /files\.json$/.test(u.pathname)) return;
  const key = u.origin + (u.pathname === '/play/' ? '/play/index.html' : u.pathname), code = /\.(html|js|css)$/.test(key);
  e.respondWith((async () => {
    const c = await caches.open(C), old = await c.match(key);
    if (old && !code) { if (!/\/play\/(a|fonts)\//.test(key)) e.waitUntil(fetch(key).then(r => r.status === 200 && c.put(key, r)).catch(() => {})); return cut(q, old); }
    try { const r = await fetch(q); if (r.status === 200) e.waitUntil(c.put(key, r.clone()).catch(() => {})); return r; }
    catch (x) { if (old) return cut(q, old); throw x; }
  })());
});
