import firebase_admin
from firebase_admin import credentials, firestore, messaging
from google.cloud.firestore_v1.base_query import FieldFilter
import time
from datetime import datetime
import threading
from flask import Flask
import os

# 1. Khởi tạo Web Server siêu nhẹ
server = Flask(__name__)

@server.route('/')
def keep_alive():
    return "Trạm trung chuyển Push Notification đang hoạt động 24/7!"

# 2. Khởi tạo Firebase
# Trên Render, chúng ta sẽ lưu file JSON vào một thư mục bảo mật bằng biến môi trường
cred_path = os.environ.get('FIREBASE_KEY_PATH', 'firebase-key.json')
cred = credentials.Certificate(cred_path)
firebase_admin.initialize_app(cred)

db = firestore.client()

def check_and_send_notifications():
    print("🚀 Đang chạy vòng lặp ngầm...")
    while True:
        try:
            now_str = datetime.now().strftime("%Y-%m-%dT%H:%M")
            tasks_ref = db.collection("tasks").where(filter=FieldFilter("is_notified", "==", False)).stream()
            
            for task in tasks_ref:
                data = task.to_dict()
                deadline = data.get("deadline")
                
                if not deadline:
                    continue
                    
                if now_str >= deadline:
                    uid = data.get("uid")
                    title = data.get("title")
                    
                    user_doc = db.collection("users").document(uid).get()
                    if user_doc.exists:
                        fcm_token = user_doc.to_dict().get("fcmToken")
                        
                        if fcm_token:
                            message = messaging.Message(
                                notification=messaging.Notification(
                                    title="⏰ Đến giờ rồi!",
                                    body=f"Đừng quên: {title}",
                                ),
                                android=messaging.AndroidConfig(
                                    notification=messaging.AndroidNotification(sound='default')
                                ),
                                apns=messaging.APNSConfig(
                                    payload=messaging.APNSPayload(
                                        aps=messaging.Aps(sound='default')
                                    )
                                ),
                                token=fcm_token,
                            )
                            messaging.send(message)
                            print(f"✅ Đã gửi Push cho việc: {title}")
                            db.collection("tasks").document(task.id).update({"is_notified": True})
        except Exception as e:
            print("❌ Lỗi trong vòng lặp:", e)

        # Nghỉ 60 giây rồi quét tiếp
        time.sleep(60)

if __name__ == '__main__':
    # 3. Chạy vòng lặp quét thông báo ra một luồng (thread) riêng
    threading.Thread(target=check_and_send_notifications, daemon=True).start()
    
    # 4. Mở cổng mạng (Port) do hệ thống Cloud cấp phát
    port = int(os.environ.get('PORT', 10000))
    server.run(host='0.0.0.0', port=port)