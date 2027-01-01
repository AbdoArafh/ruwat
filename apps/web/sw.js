// Keeps the whole app on the phone. build.py fills in FILES: every file, its fingerprint and size.
const FILES = {}/*FILES*/;
const CACHE = 'mushaf', root = self.registration.scope;
const isOurs = p => p.startsWith("ours/"); // our own mushaf: only for readers who chose it
const isData = p => p.startsWith("mushaf/") || isOurs(p);
const key = p => root + p + '?h=' + FILES[p][0];
const TYPE = {txt: 'text/plain; charset=utf-8', html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json', woff2: 'font/woff2', png: 'image/png', webmanifest: 'application/manifest+json'};
const reply = (p, body) => new Response(body, {headers: {'content-type': TYPE[p.split('.').pop()] || 'application/octet-stream'}});

async function fingerprint(body) {
  const d = new Uint8Array(await crypto.subtle.digest('SHA-256', body));
  return [...d.slice(0, 16)].map(b => b.toString(16).padStart(2, '0')).join('');
}

// From the phone if we have it. Otherwise from the internet, and saved only if the fingerprint is right.
async function get(p, strict) {
  const cache = await caches.open(CACHE), hit = await cache.match(key(p));
  if (hit) return hit;
  const r = await fetch(root + (p === 'index.html' ? '' : p), {cache: 'no-cache'});
  if (!r.ok) { if (strict) throw Error(p); return r; }
  const body = await r.arrayBuffer();
  if (await fingerprint(body) === FILES[p][0]) {
    try { await cache.put(key(p), reply(p, body)); } catch (e) { if (strict) throw e; }
  } else if (strict || isData(p)) {
    if (strict) throw Error('wrong content: ' + p);
    return Response.error();
  }
  return reply(p, body);
}

// A new version takes over only when everything it needs is here. If the reader had the whole
// mushaf offline, that means the whole mushaf again (only changed files are downloaded).
// It then takes over at once and reopens the app on the same page: phones keep an installed
// app in the background for days, so waiting until it is closed could mean never.
self.addEventListener('install', e => e.waitUntil((async () => {
  const whole = await (await caches.open(CACHE)).match(root + 'complete');
  const ours = await (await caches.open(CACHE)).match(root + 'complete-ours');
  const need = Object.keys(FILES).filter(p => isOurs(p) ? ours : whole || !isData(p));
  for (let i = 0; i < need.length; i += 4) await Promise.all(need.slice(i, i + 4).map(p => get(p, true)));
  await self.skipWaiting();
})()));

self.addEventListener('activate', e => e.waitUntil((async () => {
  const cache = await caches.open(CACHE), keep = new Set([root + 'complete', root + 'complete-ours', ...Object.keys(FILES).map(key)]);
  let update = false;
  for (const r of await cache.keys()) if (!keep.has(r.url)) { update = true; await cache.delete(r); }
  await self.clients.claim();
  if (update) for (const c of await self.clients.matchAll({type: 'window'})) c.navigate(c.url).catch(() => {});
})()));

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || !u.href.startsWith(root)) return;
  const p = e.request.mode === 'navigate' ? 'index.html' : (u.origin + u.pathname).slice(root.length) || 'index.html';
  if (p === 'files.json') e.respondWith(reply(p, JSON.stringify(FILES)));
  else if (FILES[p]) e.respondWith(get(p));
});
