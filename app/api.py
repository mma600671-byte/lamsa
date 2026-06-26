from fastapi import FastAPI, Request
from agent_logic import ask_lamsa_agent

app = FastAPI()

@app.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):
    data = await request.json()
    # نستخدم slug بدلاً من اسم الشركة العربي
    company_slug = data.get("company_slug") 
    user_question = data.get("message")
    
    ai_reply = ask_lamsa_agent(company_slug, user_question)
    return {"status": "success", "reply": ai_reply}