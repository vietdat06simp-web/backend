const CACHE_NAME = 'nhac-viec-cache-v3';
const urlsToCache = [
    './',
    './index.html',
    './manifest.json',
    './icon-192.png',
    './icon-512.png',
    './alarm.mp3'
];

self.addEventListener('install', event => {
    self.skipWaiting(); // Ép điện thoại cài đặt bản mới ngay lập tức
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(cache => cache.addAll(urlsToCache))
    );
});

// Xóa bản Cache cũ (v1) đi
self.addEventListener('activate', event => {
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames.map(cacheName => {
                    if (cacheName !== CACHE_NAME) {
                        return caches.delete(cacheName);
                    }
                })
            );
        })
    );
});

// Chiến lược: Ưu tiên lấy từ Internet (để luôn cập nhật UI mới nhất).
// Nếu lỗi (do mất mạng) thì mới lấy từ Cache.
self.addEventListener('fetch', event => {
    event.respondWith(
        fetch(event.request).catch(() => caches.match(event.request))
    );
});