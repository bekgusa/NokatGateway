from abc import ABC, abstractmethod

from app.contracts.request import ChatRequest
from app.contracts.response import ChatResponse


class AIProvider(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def chat(
        self,
        request: ChatRequest,
    ) -> ChatResponse:
        ...