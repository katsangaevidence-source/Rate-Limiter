from abc import ABC, abstractmethod


class BaseRateLimiter(ABC):
    @abstractmethod
    async def allow_request(self, key: str) -> bool:
        pass
