import os
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

from app.contracts.request import ChatRequest
from app.contracts.response import ChatResponse
from app.providers.provider import AIProvider


load_dotenv(
    dotenv_path=Path(__file__).resolve().parents[2] / ".env"
)


class ClaudeProvider(AIProvider):
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")

        if not api_key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY was not found in .env"
            )

        self.client = Anthropic(
            api_key=api_key,
        )

        self.default_model = os.getenv(
            "CLAUDE_MODEL",
            "claude-sonnet-5",
        )

    @property
    def name(self) -> str:
        return "claude"

    def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        model = request.model or self.default_model

        response = self.client.messages.create(
            model=model,
            max_tokens=request.max_tokens,
            system=request.system,
            messages=[
                {
                    "role": "user",
                    "content": request.prompt,
                }
            ],
        )

        text = ""

        for block in response.content:
            if getattr(block, "type", "") == "text":
                text += block.text

        return ChatResponse(
            provider=self.name,
            content=text,
            success=True,
        )