// Keeps the whole app on the phone. build.py fills in FILES: every file, its fingerprint and size.
const FILES = {}/*FILES*/;
const CACHE = 'mushaf', root = self.registration.scope;
const isData = p => p.startsWith("mushaf-");
const key = p => root + p + '?h=' + FILES[p][0];
const TYPE = {txt: 'text/plain; charset=utf-8', html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json', woff2: 'font/woff2', png: 'image/png', webmanifest: 'application/manifest+json'};
const reply = (p, body) => new Response(body, {headers: {'content-type': TYPE[p.split('.').pop()] || 'application/octet-stream'}});

async function fingerprint(body) {
  const d = new Uint8Array(await crypto.subtle.digest('SHA-256', body));
  return [...d.slice(0, 16)].map(b => b.toString(16).padStart(2, '0')).join('');
}

// The first version kept the pages as text, a third bigger. Turns such a file into the new form, to save downloading it again.
async function older(cache, p) {
  const r = isData(p) && await cache.match(root + p.replace('.bin', '.json'), {ignoreSearch: true});
  if (!r) return null;
  const blocks = (await r.json()).map(s => Uint8Array.from(atob(s), c => c.charCodeAt(0)));
  const head = new Uint8Array(4 + blocks.length * 4), v = new DataView(head.buffer);
  v.setUint32(0, blocks.length, true);
  blocks.forEach((b, i) => v.setUint32(4 + i * 4, b.length, true));
  const body = await new Blob([head, ...blocks]).arrayBuffer();
  return await fingerprint(body) === FILES[p][0] ? body : null;
}

// From the phone if we have it. Otherwise from the internet, and saved only if the fingerprint is right.
async function get(p, strict) {
  const cache = await caches.open(CACHE), hit = await cache.match(key(p));
  if (hit) return hit;
  const old = await older(cache, p).catch(() => null);
  if (old) { await cache.put(key(p), reply(p, old)); return reply(p, old); }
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
self.addEventListener('install', e => e.waitUntil((async () => {
  const whole = await (await caches.open(CACHE)).match(root + 'complete');
  const need = Object.keys(FILES).filter(p => whole || !isData(p));
  for (let i = 0; i < need.length; i += 4) await Promise.all(need.slice(i, i + 4).map(p => get(p, true)));
})()));

self.addEventListener('activate', e => e.waitUntil((async () => {
  const cache = await caches.open(CACHE), keep = new Set([root + 'complete', ...Object.keys(FILES).map(key)]);
  for (const r of await cache.keys()) if (!keep.has(r.url)) await cache.delete(r);
  await self.clients.claim();
})()));

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || !u.href.startsWith(root)) return;
  const p = e.request.mode === 'navigate' ? 'index.html' : (u.origin + u.pathname).slice(root.length) || 'index.html';
  if (p === 'files.json') e.respondWith(reply(p, JSON.stringify(FILES)));
  else if (FILES[p]) e.respondWith(get(p));
});
