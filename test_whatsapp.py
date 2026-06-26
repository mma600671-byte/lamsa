import requests

# هذا هو عنوان الـ API الذي يعمل الآن على جهازك
url = "http://127.0.0.1:8000/webhook/whatsapp"

# محاكاة لرسالة تصل من واتساب (Webhook Payload)
whatsapp_data = {
    "sender": "07801234567",
    "message": "دكتور، ابني عنده حرارة عالية، شنو أسوي؟",
    "company": "عيادة الدكتور علي"
}

print("جاري إرسال رسالة تجريبية من واتساب...")
response = requests.post(url, json=whatsapp_data)

if response.status_code == 200:
    print("تم استلام الرسالة بنجاح في نظام LamsaAI!")
    print(f"رد النظام: {response.json()}")
else:
    print(f"حدث خطأ: {response.status_code}")