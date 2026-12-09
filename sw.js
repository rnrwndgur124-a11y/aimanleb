// AI만렙 서비스 워커: 페이지는 네트워크 우선(끊기면 저장본), 자산은 저장본 우선
const C = 'am-v6';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['/app/', '/assets/app.json']).catch(() => {}))); });
self.addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil(clients.openWindow(e.notification.data || '/app/')); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.startsWith('/assets/') || u.pathname.startsWith('/og/')) {
    // 저장본을 먼저 보여 주고 뒤에서 새 파일로 바꿔 둠(다음 방문에 최신)
    e.respondWith(caches.open(C).then(c => c.match(e.request).then(r => { const f = fetch(e.request).then(n => { if (n.ok) c.put(e.request, n.clone()); return n; }).catch(() => r); return r || f; })));
    return;
  }
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request.url, {cache: 'no-cache', credentials: 'same-origin'}).then(n => { const cp = n.clone(); caches.open(C).then(c => c.put(e.request, cp)); return n; }).catch(() => caches.match(e.request).then(r => r || caches.match('/'))));
  }
});
