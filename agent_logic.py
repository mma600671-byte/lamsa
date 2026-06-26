from app.database import SessionLocal, Appointment

def get_available_slots(date_str):
    db = SessionLocal()
    booked = db.query(Appointment).filter(Appointment.date == date_str).all()
    booked_times = [app.appointment_time for app in booked]
    db.close()
    
    # قائمة الأوقات المقترحة للعيادة
    all_slots = ["17:00", "18:00", "19:00", "20:00", "21:00"]
    # فلترة المحجوز
    available = [slot for slot in all_slots if slot not in booked_times]
    return availablefrom google import genai
from app.database import SessionLocal, Company

def ask_lamsa_agent(company_slug, user_question):
    db = SessionLocal()
    company = db.query(Company).filter(Company.slug == company_slug).first()
    system_instruction = company.system_prompt if company else "أنت مساعد ذكي."
    db.close()
    
    # الحل: وضع المفتاح هنا مباشرة أو استخدام os.getenv بشكل صحيح
    client = genai.Client(api_key="AIzaSyArzzzflY-xFzvLbSOZPWcxwCPrNWpsmBo") # <--- ضع مفتاحك هنا بدقة
    
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=user_question,
        config={
            "system_instruction": system_instruction
        }
    )
    return response.text