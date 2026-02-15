from fastapi import APIRouter
from app.models.chat_models import ChatRequest, ChatResponse
from app.services.chat_services import generate_responses 

router = APIRouter(
    prefix = "/chat",
    tags = ["Chat Assistant"]
)

@router.post("/message", response_model = ChatResponse)
def chat_message(request: ChatRequest):
    assistant_message = generate_responses(request.user_message)
    
    return ChatResponse(
        assistant_message = assistant_message
    )