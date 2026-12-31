"""Offline-Modus: Service Worker, Web-App-Manifest und ein kleines Skript auf jeder Seite.
Mit Netz kommt immer die neueste Version, ohne Netz die auf dem Handy gespeicherte. Wird von version.py aufgerufen."""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = ["vendor/leaflet.js", "vendor/leaflet.css", "manifest.webmanifest", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png"]

SW = r"""// Erzeugt von src/offline.py, nicht von Hand ändern.
// Alle Caches heißen "reise-…", weil sich die Projekte unter derselben github.io-Adresse den Speicher teilen.
const V = '__V__', CACHE = 'reise-' + V, FONTS = 'reise-schrift-1', TILES = 'reise-karten-1';
const PAGES = __PAGES__, ASSETS = __ASSETS__, FONTCSS = __FONTCSS__;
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
"""

JS = r"""<style>.offbar{background:var(--ink);color:var(--bg);border-radius:10px;padding:8px 12px;margin:0 0 10px;font-size:14px;font-weight:700}.offst{color:var(--mute);font-size:13px;margin:16px 0 0}.offhow{background:var(--panel);border-radius:14px;padding:6px 16px;margin:16px 0 0;font-size:15px}.offhow summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:700}.offhow ol{margin:0 0 10px;padding-left:20px}.offhow li{margin:4px 0}.offbar[hidden],.offhow[hidden]{display:none}</style>
<script>
(()=>{
// Offline-Modus, nur auf der echten Webseite (nicht in der Artifact-Ansicht)
if(!('serviceWorker' in navigator)||!/(^|\.)github\.io$|^localhost$|^127\.0\.0\.1$/.test(location.hostname))return;
const V='__V__',P=location.pathname.split('/').pop()||'index.html',sw=navigator.serviceWorker,main=document.querySelector('main');
const el=(t,c,h)=>{const e=document.createElement(t);e.className=c;e.innerHTML=h;return e};
const bar=el('p','offbar','');bar.hidden=true;bar.setAttribute('role','status');main.prepend(bar);
const st=el('p','offst','Wird für offline gespeichert …');main.append(st);
if(P==='index.html'&&!navigator.standalone&&!matchMedia('(display-mode: standalone)').matches){
  main.insertBefore(el('details','offhow','<summary>Als App aufs Handy, auch ohne Netz</summary><ol><li><b>iPhone:</b> in Safari auf Teilen, dann „Zum Home-Bildschirm“.</li><li><b>Android:</b> in Chrome auf ⋮, dann „Zum Startbildschirm hinzufügen“.</li><li>Einmal über das neue Symbol öffnen, solange ihr Netz habt, und warten, bis ganz unten „✓ Offline gespeichert“ steht.</li></ol>'),st);
}
let reg=null,busy=false;
sw.register('sw.js',{updateViaCache:'none'}).then(r=>{reg=r}).catch(()=>{if(!sw.controller)st.textContent='Offline-Speichern hat nicht geklappt. Mit gutem Netz neu laden.'});
sw.ready.then(()=>{st.textContent='✓ Offline gespeichert';if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{})});
// Kam diese Seite aus dem Speicher? Dann oben anzeigen, von wann sie ist.
const ask=()=>new Promise(res=>{if(!sw.controller)return res(null);const m=new MessageChannel();m.port1.onmessage=e=>res(e.data.saved);sw.controller.postMessage({q:'quelle',p:P},[m.port2]);setTimeout(()=>res(null),2000)});
ask().then(t=>{if(!t)return;const d=new Date(t);bar.textContent='Gespeicherte Version vom '+d.toLocaleDateString('de-DE',{day:'2-digit',month:'2-digit'})+', '+d.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit'})+' Uhr (kein oder langsames Netz)';bar.hidden=false;check()});
// Wieder Netz oder App wieder geöffnet: Gibt es eine neuere Version, einmal neu laden
async function check(){
  if(busy||document.hidden)return;busy=true;
  try{
    const r=await fetch('version.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)return;
    const v=(await r.json()).v;
    if(v===V){bar.hidden=true;return}
    let g=null;try{g=sessionStorage.getItem('neu');sessionStorage.setItem('neu',v)}catch(_){return}
    if(g!==v){if(reg)reg.update().catch(()=>{});location.reload()}
  }catch(_){}finally{busy=false}
}
addEventListener('online',check);
addEventListener('pageshow',e=>{if(e.persisted)check()});
document.addEventListener('visibilitychange',check);
})();
</script>
"""

HEAD = """<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/icon-180.png">
<meta name="apple-mobile-web-app-title" content="Thailand"><meta name="theme-color" content="#e7e4df">
"""


def write(name, text):
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(text)


def build(ver, pages):
    files, fontcss = [p + ".html" for p in pages], set()
    for f in files:
        s = open(os.path.join(ROOT, f), encoding="utf-8").read()
        assert s.count("</head>") == 1 and s.count("</body>") == 1 and "offbar" not in s, f
        fontcss |= set(re.findall(r'href="(https://fonts\.googleapis\.com/[^"]+)"', s))
        s = s.replace("</head>", HEAD + "</head>").replace("</body>", JS.replace("__V__", ver) + "</body>")
        write(f, s)
    for a in ASSETS:
        assert a == "manifest.webmanifest" or os.path.exists(os.path.join(ROOT, a)), a
    write("manifest.webmanifest", json.dumps(dict(
        name="Thailand 2026/27", short_name="Thailand", description="Unser Reiseplan, auch ohne Netz", lang="de",
        start_url="./", scope="./", display="standalone", background_color="#e7e4df", theme_color="#e7e4df",
        icons=[dict(src=f"icons/icon-{n}.png", sizes=f"{n}x{n}", type="image/png", purpose="any maskable") for n in (192, 512)]), ensure_ascii=False, indent=1) + "\n")
    write("version.json", json.dumps(dict(v=ver)) + "\n")
    write("sw.js", SW.replace("__V__", ver).replace("__PAGES__", json.dumps(files)).replace("__ASSETS__", json.dumps(ASSETS)).replace("__FONTCSS__", json.dumps(sorted(fontcss))))
    print("Offline-Modus:", len(files), "Seiten,", len(ASSETS), "Dateien,", len(fontcss), "Schrift-CSS, v=" + ver)
