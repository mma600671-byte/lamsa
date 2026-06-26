import os
import sys
from dotenv import load_dotenv
from google import genai

# ضبط الترميز لدعم العربية
sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

try:
    # استخدام النموذج المحدث من قائمتك
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite", 
        contents="أهلاً LamsaAI، هل أنت متصل الآن؟",
    )
    print("--- رد الـ Agent ---")
    print(response.text)
except Exception as e:
    print(f"حدث خطأ أثناء الاتصال: {e}")