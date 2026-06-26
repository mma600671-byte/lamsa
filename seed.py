from app.database import engine, SessionLocal, Company, Base

# 1. إنشاء الجداول (تأكد أنك حذفت lamsa_ai.db القديم قبل التشغيل)
Base.metadata.create_all(bind=engine)

# 2. إنشاء الجلسة
db = SessionLocal()

# 3. التأكد من عدم تكرار إضافة الشركة
existing_company = db.query(Company).filter(Company.slug == "dr-ali-clinic").first()

if not existing_company:
    # إنشاء الشركة الجديدة (بدون api_key كما اتفقنا)
    new_company = Company(
        name="عيادة الدكتور علي",
        slug="dr-ali-clinic",
        system_prompt="أنت مساعد ذكي في عيادة الدكتور علي في النجف. تجيب على استفسارات المرضى بلهجة نجفية مهذبة ومساعدة."
    )
    db.add(new_company)
    db.commit()
    print("تم إضافة عيادة الدكتور علي بنجاح إلى قاعدة البيانات!")
else:
    print("الشركة موجودة مسبقاً في قاعدة البيانات.")

db.close()