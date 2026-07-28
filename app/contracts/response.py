from pydantic import BaseModel


class ChatResponse(BaseModel):
    provider: str
    content: str
    success: bool