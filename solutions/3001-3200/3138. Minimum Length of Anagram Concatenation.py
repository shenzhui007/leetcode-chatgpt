from collections import Counter


class Solution:
    def minAnagramLength(self, s: str) -> int:
        n = len(s)
        for size in range(1, n // 2 + 1):
            if n % size:
                continue
            need = Counter(s[:size])
            if all(Counter(s[i:i + size]) == need for i in range(size, n, size)):
                return size
        return n
