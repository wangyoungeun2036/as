const PROD_IMG_CACHE = "toyspop-prod-img-v1";
const PROD_IMG_PREFIX = "https://yvzxpfmymtiartxdqgam.supabase.co/storage/v1/object/public/media/prod/";

self.addEventListener("install", (e) => {
  self.skipWaiting();
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== PROD_IMG_CACHE).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  if (!req.url.startsWith(PROD_IMG_PREFIX)) return;
  e.respondWith(
    caches.open(PROD_IMG_CACHE).then((cache) =>
      cache.match(req).then((cached) => {
        if (cached) return cached;
        return fetch(req).then((res) => {
          if (res && res.ok) {
            try { cache.put(req, res.clone()); } catch (_) {}
          }
          return res;
        });
      })
    )
  );
});
