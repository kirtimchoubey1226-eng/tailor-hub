// Network only, so private order pages are never stored on the phone.
self.addEventListener("fetch", e => e.respondWith(fetch(e.request).catch(() => new Response("You are offline."))));
