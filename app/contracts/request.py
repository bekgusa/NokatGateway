from pydantic import BaseModel


class ChatRequest(BaseModel):
    provider: str
    prompt: str
    system: str = ""
    model: str | None = None
    temperature: float = 0.7
    max_tokens: int = 1024