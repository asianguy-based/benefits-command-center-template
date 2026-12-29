// Lets the installed app open without a connection. It only keeps this page's own public files, never anything you typed.
const CACHE = "benefits-app-v2";
const FILES = ["benefits-dashboard-template.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys()
  .then(keys => Promise.all(keys.filter(k => k.startsWith("benefits-app-") && k !== CACHE).map(k => caches.delete(k))))
  .then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  const mine = FILES.some(f => url.href.split(/[?#]/)[0] === new URL(f, self.registration.scope).href);
  if (e.request.method !== "GET" || !mine) return;   // everything else, like the VA figures, goes straight to the network
  // The newest version when online. The saved one when offline, when the site has a problem, or after 4 seconds on a weak signal.
  const key = url.href.split(/[?#]/)[0], saved = caches.match(key);
  const fresh = fetch(e.request).then(async r => {
    if (!r.ok) return (await saved) || r;
    const c = await caches.open(CACHE); await c.put(key, r.clone());
    return r;
  });
  e.waitUntil(fresh.catch(() => {}));
  e.respondWith(Promise.race([
    fresh.catch(async err => { const s = await saved; if (s) return s; throw err; }),
    new Promise(ok => setTimeout(async () => { const s = await saved; if (s) ok(s); }, 4000))
  ]));
});
