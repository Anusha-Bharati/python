from app.core.logging_config import logger
from app.core.config import settings

print(settings.ENVIRONMENT)
def generate_responses(user_message: str) -> str:
    logger.info("Received user message : {user_message}")

    assistant_reply = (
        "I am a stateless AI assistant. "
        "Model-based reasoning will be added next."
    )
    logger.info("Generated assistant response")

    return assistant_reply