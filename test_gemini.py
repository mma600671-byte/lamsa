import os
import sys
from dotenv import load_dotenv
from google import genai

# ضبط الترميز للغة العربية
sys.stdout.reconfigure(encoding='utf-8')

# تحميل المفتاح
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# تهيئة الـ Client الجديد
client = genai.Client(api_key=api_key)

# إرسال الطلب باستخدام المكتبة المحدثة
try:
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents="أهلاً يا هندسة، أنا جاهز للعمل على مشروع LamsaAI. هل تسمعني بوضوح؟",
    )
    print(response.text)
except Exception as e:
    print(f"حدث خطأ: {e}")