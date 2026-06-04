// Nạp các thư viện Firebase bản Compat dành riêng cho Service Worker
importScripts('https://www.gstatic.com/firebasejs/10.12.0/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.0/firebase-messaging-compat.js');

// DÁN FIREBASE CONFIG CỦA BẠN VÀO ĐÂY
const firebaseConfig = {
    apiKey: "AIzaSyBv9Xkaa9iTitG4kcLZFxI52TvW68FhLXo",
            authDomain: "myrenderapp-9627c.firebaseapp.com",
            projectId: "myrenderapp-9627c",
            storageBucket: "myrenderapp-9627c.firebasestorage.app",
            messagingSenderId: "236613401578",
            appId: "1:236613401578:web:84b3e33a781db4e0069093"
};

firebase.initializeApp(firebaseConfig);
const messaging = firebase.messaging();

// Lắng nghe thông báo đẩy khi ứng dụng chạy nền hoặc bị tắt
messaging.onBackgroundMessage((payload) => {
    console.log('[firebase-messaging-sw.js] Nhận được tin nhắn Push: ', payload);
    
    const notificationTitle = payload.notification.title;
    const notificationOptions = {
        body: payload.notification.body,
        icon: './icon-192.png'
    };

    self.registration.showNotification(notificationTitle, notificationOptions);
});