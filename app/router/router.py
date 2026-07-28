from app.contracts.request import ChatRequest
from app.contracts.response import ChatResponse
from app.providers.claude_provider import ClaudeProvider
from app.providers.grok_provider import GrokProvider
from app.providers.openai_provider import OpenAIProvider
from app.registry.provider_registry import ProviderRegistry


class Router:
    def __init__(self):
        self.registry = ProviderRegistry()

        self._register_provider(OpenAIProvider)
        self._register_provider(ClaudeProvider)
        self._register_provider(GrokProvider)

    def _register_provider(
        self,
        provider_class,
    ) -> None:
        try:
            provider = provider_class()
            self.registry.register(provider)
            print(
                f"[Gateway] Registered provider: {provider.name}"
            )
        except Exception as error:
            print(
                f"[Gateway] Provider {provider_class.__name__} disabled: {error}"
            )

    def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        provider = self.registry.get(
            request.provider
        )

        if provider is None:
            return ChatResponse(
                provider=request.provider,
                content=f"Provider '{request.provider}' is not available.",
                success=False,
            )

        try:
            return provider.chat(request)

        except Exception as error:
            return ChatResponse(
                provider=request.provider,
                content=str(error),
                success=False,
            )