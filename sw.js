const CACHE_NAME = 'tumaula-gp-v1';
const URLS_TO_CACHE = [
  '/',
  '/index.html',
  '/style.css',
  '/schemes.html',
  '/services.html',
  '/funds.html',
  '/news.html',
  '/pradhan.html',
  '/profile.html',
  '/gallery.html',
  '/contact.html',
  '/about.html',
  '/images/logo.png'
];

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(URLS_TO_CACHE))
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k)))
    )
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    fetch(event.request)
      .then(response => {
        const clone = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put(event.request, clone));
        return response;
      })
      .catch(() => caches.match(event.request))
  );
});
