import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from app.contracts.request import ChatRequest
from app.contracts.response import ChatResponse
from app.providers.provider import AIProvider


load_dotenv(
    dotenv_path=Path(__file__).resolve().parents[2] / ".env",
    override=True,
)


class GrokProvider(AIProvider):
    def __init__(self):
        api_key = os.getenv("XAI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "XAI_API_KEY was not found in .env"
            )

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.x.ai/v1",
        )

        self.default_model = os.getenv(
            "GROK_MODEL",
            "grok-4",
        )

    @property
    def name(self) -> str:
        return "grok"

    def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        model = request.model or self.default_model

        response = self.client.responses.create(
            model=model,
            input=request.prompt,
            temperature=request.temperature,
            max_output_tokens=request.max_tokens,
        )

        return ChatResponse(
            provider=self.name,
            content=response.output_text,
            success=True,
        )