from fastapi import FastAPI
from app.routers.chat_routers import router as chat_router

app = FastAPI(title = "AI Assistant chatbot")

@app.get("/")
def health_check():
    return {"status": "OK", "message":"AI Assistant chatbot running"}

app.include_router(chat_router)