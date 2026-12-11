from collections import deque

class AuthenticationManager:

    def __init__(self, timeToLive: int):
        self.ttl = timeToLive
        self.expires = {}
        self.queue = deque()

    def _expire(self, currentTime):
        while self.queue and self.queue[0][0] <= currentTime:
            expiry, token = self.queue.popleft()
            if self.expires.get(token) == expiry:
                del self.expires[token]

    def generate(self, tokenId: str, currentTime: int) -> None:
        self._expire(currentTime)
        expiry = currentTime + self.ttl
        self.expires[tokenId] = expiry
        self.queue.append((expiry, tokenId))

    def renew(self, tokenId: str, currentTime: int) -> None:
        self._expire(currentTime)
        if tokenId in self.expires:
            self.generate(tokenId, currentTime)

    def countUnexpiredTokens(self, currentTime: int) -> int:
        self._expire(currentTime)
        return len(self.expires)
