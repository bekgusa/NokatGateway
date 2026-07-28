from app.providers.provider import AIProvider


class ProviderRegistry:
    def __init__(self):
        self._providers: dict[str, AIProvider] = {}

    def register(
        self,
        provider: AIProvider,
    ) -> None:
        self._providers[provider.name] = provider

    def get(
        self,
        name: str,
    ) -> AIProvider | None:
        return self._providers.get(name)

    def all(
        self,
    ) -> list[AIProvider]:
        return list(self._providers.values())