import time
from typing import Dict


class TokenBucket:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens: Dict[str, float] = {}
        self.last_refill: Dict[str, float] = {}

    async def allow_request(self, key: str) -> bool:
        now = time.time()

        if key not in self.tokens:
            self.tokens[key] = self.capacity
            self.last_refill[key] = now

        elapsed = now - self.last_refill[key]
        refill_amount = elapsed * self.refill_rate

        self.tokens[key] = min(
            self.capacity,
            self.tokens[key] + refill_amount
        )

        self.last_refill[key] = now

        if self.tokens[key] >= 1:
            self.tokens[key] -= 1
            return True

        return False
