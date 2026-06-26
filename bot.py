# أضف هذه الدوال داخل ملف bot.py الخاص بك
from app.database import SessionLocal, Appointment

def save_appointment(patient_name, time, date):
    db = SessionLocal()
    new_app = Appointment(patient_name=patient_name, appointment_time=time, date=date)
    db.add(new_app)
    db.commit()
    db.close()

# في دالة callback_query داخل bot.py، عدلها لتكون:
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data.startswith("slot_"):
        slot = call.data.split("_")[1]
        # حفظ الحجز في قاعدة البيانات
        save_appointment("مريض جديد", slot, "2026-06-28") 
        bot.answer_callback_query(call.id, f"تم حجز الساعة {slot} بنجاح في قاعدة البيانات!")
        bot.edit_message_text(f"✅ تم تأكيد حجزك للساعة {slot}.", 
                              call.message.chat.id, call.message.message_id)