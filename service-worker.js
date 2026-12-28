const CACHE_NAME = "qr-generator-v1";

self.addEventListener("install", event => {
    event.waitUntil(
        caches.open(CACHE_NAME).then(cache => {
            return cache.addAll([
                "/",
                "/static/manifest.json",
                "/static/icon-192.png",
                "/static/icon-512.png"
            ]);
        })
    );
});

self.addEventListener("fetch", event => {
    if (event.request.method !== "GET") return;

    event.respondWith(
        fetch(event.request).catch(() => caches.match(event.request))
    );
});