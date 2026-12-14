import asyncio
import time


class Limiter:
    def __init__(self, limit: int, rate: int):
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise ValueError("limit must be a positive integer.")
        if isinstance(rate, bool) or not isinstance(rate, int) or rate < 1:
            raise ValueError("rate must be a positive integer.")
        self.capacity = limit
        self.rate = rate
        self.tokens = limit
        self.updated_at = time.monotonic()
        self.lock = asyncio.Lock()
    async def acquire(self):
        while True:
            async with self.lock:
                now = time.monotonic()
                elapsed = now - self.updated_at
                self.tokens = min(
                    self.capacity,
                    self.tokens + elapsed * self.rate)
                self.updated_at = now
                if self.tokens >= 1:
                    self.tokens -= 1
                    return
                wait_time = (1 - self.tokens) / self.rate
            await asyncio.sleep(wait_time)