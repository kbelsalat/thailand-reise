// Erzeugt von src/offline.py, nicht von Hand ändern.
// Alle Caches heißen "reise-…", weil sich die Projekte unter derselben github.io-Adresse den Speicher teilen.
const V = '1d16f10', CACHE = 'reise-' + V, FONTS = 'reise-schrift-1', TILES = 'reise-karten-1';
const PAGES = ["index.html", "bangkok.html", "hua-hin.html", "khao-sok.html", "krabi.html", "koh-lanta.html", "reservierungen.html"], ASSETS = ["vendor/leaflet.js", "vendor/leaflet.css", "manifest.webmanifest", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png"], FONTCSS = ["https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700&display=swap", "https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700;900&display=swap"];
const SCOPE = self.registration.scope, WAIT = 4000, WEEK = 6048e5, MAXTILES = 1200;
const key = p => new URL(p, SCOPE).href;
const later = ms => new Promise(r => setTimeout(r, ms));
const from = new Map(); // Seite -> Speicherzeit, falls sie zuletzt aus dem Speicher kam

// Neu verpackt: ohne Weiterleitungs-Merker, dafür mit Speicherzeit
async function pack(r) {
  return new Response(await r.blob(), { status: 200, headers: { 'content-type': r.headers.get('content-type') || 'application/octet-stream', 'x-saved': String(Date.now()) } });
}
async function get(p, cache) {
  const r = await fetch(key(p), { cache, credentials: 'same-origin' });
  if (!r.ok || new URL(r.url).origin !== location.origin) throw new Error('nicht geladen: ' + p);
  return pack(r);
}
async function fonts() {
  const c = await caches.open(FONTS);
  await Promise.all(FONTCSS.map(async u => {
    const r = await fetch(u, { mode: 'cors', credentials: 'omit' });
    if (!r.ok) return;
    const css = await r.clone().text();
    await c.put(u, await pack(r));
    await Promise.all([...css.matchAll(/url\((['"]?)(https?:[^)'"]+)\1\)/g)].map(async m => {
      if (await c.match(m[2])) return;
      const f = await fetch(m[2], { mode: 'cors', credentials: 'omit' });
      if (f.ok) await c.put(m[2], await pack(f));
    }));
  }));
}

// Erst wenn alle Seiten da sind, löst die neue Version die alte ab
self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE);
  await Promise.all([...PAGES, ...ASSETS].map(async p => c.put(key(p), await get(p, 'reload'))));
  await Promise.race([fonts().catch(() => {}), later(8000)]);
  await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil((async () => {
  const keep = [CACHE, FONTS, TILES];
  for (const n of await caches.keys()) if (n.startsWith('reise-') && !keep.includes(n)) await caches.delete(n);
  await self.clients.claim();
})()));

// Seiten: Netz zuerst, nach 4 Sekunden ohne Antwort die gespeicherte Version
async function page(p, e) {
  const c = await caches.open(CACHE), hit = await c.match(key(p));
  const net = get(p, 'no-cache').then(async r => { await c.put(key(p), r.clone()); return r; });
  e.waitUntil(net.catch(() => {}));
  if (!hit) return net;
  const r = await Promise.race([net.catch(() => null), later(WAIT).then(() => null)]);
  if (r) { from.delete(p); return r; }
  from.set(p, +hit.headers.get('x-saved'));
  return hit;
}
async function asset(p, req) {
  return (await (await caches.open(CACHE)).match(key(p))) || fetch(req);
}
// Schriften und Kartenbilder: gespeichert zuerst, nach einer Woche im Hintergrund erneuern
async function media(name, req, e, max) {
  const c = await caches.open(name), hit = await c.match(req.url);
  const load = async () => {
    const r = await fetch(req.url, { mode: 'cors', credentials: 'omit' });
    if (!r.ok) throw new Error(String(r.status));
    const s = await pack(r);
    try {
      await c.put(req.url, s.clone());
      if (max && Math.random() < .04) { const k = await c.keys(); for (const x of k.slice(0, Math.max(0, k.length - max))) await c.delete(x); }
    } catch (_) {} // Speicher voll: trotzdem anzeigen
    return s;
  };
  if (hit) {
    if (Date.now() - hit.headers.get('x-saved') > WEEK) e.waitUntil(load().catch(() => {}));
    return hit;
  }
  try { return await load(); } catch (_) { return fetch(req); }
}
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET') return;
  if (r.url.startsWith(SCOPE)) {
    const p = r.url.slice(SCOPE.length).split(/[?#]/)[0] || 'index.html';
    if (PAGES.includes(p)) e.respondWith(page(p, e));
    else if (ASSETS.includes(p)) e.respondWith(asset(p, r));
  } else if (u.host === 'tile.openstreetmap.org') e.respondWith(media(TILES, r, e, MAXTILES));
  else if (u.host === 'fonts.googleapis.com' || u.host === 'fonts.gstatic.com') e.respondWith(media(FONTS, r, e, 0));
});
self.addEventListener('message', e => {
  if (e.data && e.data.q === 'quelle' && e.ports[0]) e.ports[0].postMessage({ saved: from.get(e.data.p) || null });
});
