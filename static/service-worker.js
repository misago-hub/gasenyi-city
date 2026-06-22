self.addEventListener("install", (event) => {
    console.log("SW installé");
    self.skipWaiting();
});

self.addEventListener("activate", (event) => {
    console.log("SW activé");
    event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", (event) => {
    event.respondWith(
        fetch(event.request).catch(() => {
            return new Response("Offline");
        })
    );
});