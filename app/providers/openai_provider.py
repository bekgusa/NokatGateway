import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from app.contracts.request import ChatRequest
from app.contracts.response import ChatResponse
from app.providers.provider import AIProvider


load_dotenv(
    dotenv_path=Path(__file__).resolve().parents[2] / ".env"
)


class OpenAIProvider(AIProvider):
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY was not found in .env"
            )

        self.client = OpenAI(
            api_key=api_key,
        )

        self.default_model = os.getenv(
            "OPENAI_MODEL",
            "gpt-5",
        )

    @property
    def name(self) -> str:
        return "openai"

    def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        model = request.model or self.default_model

        response = self.client.responses.create(
            model=model,
            input=request.prompt,
            max_output_tokens=request.max_tokens,
        )

        return ChatResponse(
            provider=self.name,
            content=response.output_text,
            success=True,
        )