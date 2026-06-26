from app.database import SessionLocal, Company

db = SessionLocal()
company = db.query(Company).filter(Company.name == "عيادة الدكتور علي").first()
if company:
    company.slug = "dr-ali-clinic" # تعيين المعرف الإنجليزي
    db.commit()
    print("تم تحديث الشركة بنجاح!")
db.close()