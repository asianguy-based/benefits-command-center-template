// Lets the installed app open without a connection. It only keeps this page's own public files, never anything you typed.
const CACHE = "benefits-app-v1";
const FILES = ["benefits-dashboard-template.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys()
  .then(keys => Promise.all(keys.filter(k => k.startsWith("benefits-app-") && k !== CACHE).map(k => caches.delete(k))))
  .then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  const mine = FILES.some(f => url.href.split(/[?#]/)[0] === new URL(f, self.registration.scope).href);
  if (e.request.method !== "GET" || !mine) return;   // everything else, like the VA figures, goes straight to the network
  // The newest version when online, the saved one when not
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(url.href.split(/[?#]/)[0], copy))); }
    return r;
  }).catch(() => caches.match(url.href.split(/[?#]/)[0])));
});
