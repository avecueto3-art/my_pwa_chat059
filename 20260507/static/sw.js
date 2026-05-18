const CACHE_NAME = 'pwa-chat-v1';
const urlsToCache = [
  '/',
  '/static/manifest.json',
  '/templates/base.html'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(urlsToCache))
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request).then(response => response || fetch(event.request))
  );
});